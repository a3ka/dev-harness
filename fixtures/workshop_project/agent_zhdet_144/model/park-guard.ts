// ЧЕСТНАЯ МОДЕЛЬ 144 (park-guard) — образец для батареи red_agent_zhdet_144.sh,
// НЕ предмет. Предмет — .omp/extensions/park-guard.ts (зона implementer);
// грамматика решений — contracts/144-agent-zhdet-vechno.md §Грамматика (единый
// источник), модель несёт её побайтово. Стабы батареи — генераторы stabs/*.sh
// (подстановки якорей этого файла; привязка к клеткам — source.json, Н-39),
// поэтому якорные строки здесь уникальны.
//
// ПРЕДМЕТ (Н-410; причина доказана живой пробой 2026-10-28, журнал
// history://Arch144.Probe144z1): субагент сдаёт терминальный yield при живом
// фоновом задании bash (авто-фон с порога 60 с) → результат инъецируется после
// последнего yield → прогон помечен failed (exit 1) «Background job results
// arrived after the subagent's last yield; it did not submit a refreshed yield
// covering them» → ручное оживление, 30–60 мин простоя. Страж блокирует
// терминальный yield, пока снимок фоновых заданий сессии несёт живое
// (running/queued); инкрементальный yield (type — непустой массив строк)
// прогон не заканчивает и не судится вовсе (платформа принимает его с
// уведомлением «decide now»). Не-yield инструменты не судятся, снимок для них
// не читается. Недоступный/неопознанный снимок — fail-open с именованным
// предупреждением (прецедент wait-guard 128).
//
// ПРЕДЕЛ БЛОКОВ (обратимость, критик 144 1/2 блокер 3): предписанный было
// «антидот» write proc://<id>/kill на станции НЕИСПОЛНИМ — path-guard Н-85
// отвергает proc://-записи закрытым алфавитом URI-схем и ветвью «относительный
// путь» (три живых отказа 2026-10-28, history://Arch144:163–165), а фоновое
// задание bash с timeout 0 не имеет дедлайна. Поэтому блок обратим сам по
// себе: подряд отклоняются не более PREDEL_BLOKOV терминальных yield, далее
// yield проходит с именованным предупреждением (агент не запирается вечно).
// Цена: после PREDEL_BLOKOV игнорированных отказов потеря результата снова
// возможна, как до 144 — след в журнале: строка предупреждения.

const WARN_SNAP = 'ПРЕДУПРЕЖДЕНИЕ park-guard: снимок заданий недоступен';
const WARN_BROKEN = 'ПРЕДУПРЕЖДЕНИЕ park-guard: внутренняя ошибка — yield не судим';
const PREDEL_BLOKOV = 3;

type Block = { block: true; reason: string };
type Note = { additionalContext: string };

function isObject(v: unknown): v is Record<string, unknown> {
  return typeof v === 'object' && v !== null;
}

// Терминальная форма yield: поле input.type НЕ является непустым массивом
// строк (отсутствует | строка | пустой массив | массив с не-строками | input
// не объект). Инкрементальная секция (непустой массив строк) прогон не
// заканчивает — не судится.
function isTerminal(input: unknown): boolean {
  if (!isObject(input)) return true;
  const t = input.type;
  if (Array.isArray(t) && t.length > 0 && t.every((x) => typeof x === 'string')) return false;
  return true;
}

// Ключ записи снимка — закрытый алфавит двух форм платформы: details.async
// несёт jobId, proc:// — id. Сравнение литеральное, без regex/glob (норма 041).
function keyOf(e: Record<string, unknown>): string | null {
  if (typeof e.jobId === 'string') return e.jobId;
  if (typeof e.id === 'string') return e.id;
  return null;
}

// Живая запись — состояние ровно 'running' или 'queued' (литеральное
// равенство); completed/failed/отсутствующее состояние живыми не являются.
function isLive(e: Record<string, unknown>): boolean {
  return e.state === 'running' || e.state === 'queued';
}

// Снимок — массив записей. Непустой массив без НИ ОДНОЙ распознанной записи —
// неопознанная форма (null): fail-open, не тихий пропуск. Записи без ключа
// пропускаются, не роняя форму.
function liveOf(snap: unknown): string[] | null {
  if (!Array.isArray(snap)) return null;
  const rows: string[] = [];
  let recognized = 0;
  for (const e of snap) {
    if (!isObject(e)) continue;
    const key = keyOf(e);
    if (key === null) continue;
    recognized += 1;
    if (isLive(e)) rows.push(`  ${key} (${String(e.state)})`);
  }
  if (snap.length > 0 && recognized === 0) return null;
  return rows;
}

function header(k: number): string {
  return `ОТКАЗ park-guard: живых фоновых заданий — ${k}; терминальный yield при живом фоне делает прогон failed («Background job results arrived after the subagent's last yield») — дождись результата короткими вызовами (wait, если есть у роли) и сдай свежий yield с ним; повторные терминальные yield отклоняются, после ${PREDEL_BLOKOV} отказов подряд yield будет пропущен с предупреждением (живой фон тогда потеряет результат)`;
}

function warnPredel(k: number): string {
  return `ПРЕДУПРЕЖДЕНИЕ park-guard: предел блоков — терминальный yield пропущен после ${PREDEL_BLOKOV} отказов подряд; живых заданий — ${k}`;
}

export default function register(pi: unknown): void {
  if (!isObject(pi) || typeof pi.on !== 'function') return;
  const on = pi.on as (name: string, h: (call: unknown, ctx: unknown) => unknown) => unknown;
  // Счётчик ПОДРЯД отклонённых терминальных yield сессии (предел блоков).
  // Живёт в замыкании модуля на сессию; предупреждения (недоступный снимок)
  // и не-терминальные вызовы счётчик не трогают.
  let blokirovok = 0;
  on.call(pi, 'tool_call', async (call: unknown, ctx: unknown) => {
    try {
      if (!isObject(call) || call.toolName !== 'yield') return undefined;
      if (!isTerminal(call.input)) return undefined;
      const snapFn = isObject(ctx) ? ctx.getAsyncJobSnapshot : undefined;
      let snap: unknown = undefined;
      if (typeof snapFn === 'function') snap = (snapFn as () => unknown).call(ctx);
      if (snap === undefined) return { additionalContext: WARN_SNAP };
      if (snap === null) return { additionalContext: WARN_SNAP };
      const rows = liveOf(snap);
      if (rows === null) return { additionalContext: `${WARN_SNAP} — неопознанная форма снимка` };
      if (rows.length === 0) { blokirovok = 0; return undefined; } // живых нет — сброс счётчика серии
      if (blokirovok >= PREDEL_BLOKOV) {
        return { additionalContext: [warnPredel(rows.length), ...rows].join('\n') };
      }
      blokirovok += 1;
      return { block: true, reason: [header(rows.length), ...rows].join('\n') };
    } catch {
      // Исключение tool_call-обработчика omp превращает в блок (fail-closed,
      // omp://extensions.md) — страж парковки fail-open: именованное
      // предупреждение, yield не судим.
      return { additionalContext: WARN_BROKEN };
    }
  });
}
