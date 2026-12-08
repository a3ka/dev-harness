// Страж простоя — контракт 128 (v2): вызов инструмента `wait` ВЕДУЩЕЙ сессии
// оркестратора получает отказ, пока на табло установки есть строки СТОИТ не моложе
// порога, принадлежащие СВОЕМУ репо; перечень этих строк едет в reason отказа, чтобы
// ход был виден сразу. Чужой PR (`PR <repo>#<N>` другого репо) в перечень и в счёт
// не попадает и ожиданию своих агентов не мешает.
//
// ПИН ТАБЛО И ORIGIN — РАСПОЛОЖЕНИЕ расширения (<каталог расширения>/../.. — прецедент
// spawn-guard.ts, §Существующее п.2), не cwd сессии и не переменная окружения:
// у сессии может быть свой ops/server/user/orch-tablo (клетка c20-ustanovka) и свой
// .git с другим origin (клетка c29-origin-ustanovki), и читать их — значит судить
// чужой мир.
//
// «СВОЁ» (И4/И5) — короткое имя репо из `git -C <установка> remote get-url origin`
// (локально, без сети, 2 с), заново на КАЖДОМ судимом wait с пригодным табло (при
// непригодном — fail-open ниже, origin НЕ читается): кэша нет, смена origin между
// wait видна сразу (клетка c30). Предметная строка (без маркера PR) — своя всегда.
// PR-строка — своя при БУКВАЛЬНОМ равенстве её <repo> и имени из origin (не подстрока,
// не регистр), иначе чужая. Неопределимое — не молчаливый проход, а БЛОК с именованной
// причиной в заголовке: PR_REPO_UNPARSEABLE (начало `PR <repo>#<N> ` не разобрано) и
// REPO_UNKNOWN (origin не прочитан/не разобран). Принадлежность порог не отменяет:
// строка моложе порога не судится вовсе.
//
// ЛИЧНОСТЬ вызова — форма имени файла сессии (контракт 037 §Существующее п.3):
// верхний уровень `<время>Z_<uuid>.jsonl` — ведущая сессия; иной basename с
// суффиксом `.jsonl` — субагент (omp://tools/task.md), его wait не судим.
// ctx.hasUI и переменные окружения — не различение: hasUI — свойство режима
// запуска (RPC/print), env наследуется субагентами.
//
// FAIL-OPEN по табло, но не молча: недоступное/упавшее/пустое/оборванное табло и
// неопознанный ctx — проход с ИМЕНОВАННЫМ предупреждением в additionalContext
// (прецедент fail-open gate-draft.ts). Исключение обработчика tool_call omp
// превращает в блок (omp://extensions.md), поэтому ловец — именованная строка.
import { execFile } from 'node:child_process';
import { basename, dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const HERE = dirname(fileURLToPath(import.meta.url));
const INSTALL = join(HERE, '..', '..');
const TABLO = join(INSTALL, 'ops', 'server', 'user', 'orch-tablo');
const DEFAULT_MIN = 8;
const TIMEOUT_MS = 20000;
const MAX_BUFFER = 8 * 1024 * 1024;
const ORIGIN_TIMEOUT_MS = 2000;
const ORIGIN_MAX_BUFFER = 64 * 1024;
// Грамматика порога: WAIT_GUARD_MIN читается на КАЖДЫЙ вызов, вне грамматики — 8
// (ручка владельца без правки кода; «≥» — паритет с правилом сторожа).
const MIN_ENV = /^[1-9][0-9]{0,3}$/;
const TOP_SESSION = /^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}-[0-9]{2}-[0-9]{2}-[0-9]{3}Z_[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\.jsonl$/;
// Судимая строка — предметная и PR-форма (`СТОИТ <N> мин …`); «СТОИТ ПОТОК»
// несёт не минуты у строки, а простой потока (Frontier А) — не судится.
const STOIT_ROW = /^ *СТОИТ ([0-9]+) мин /;
// Принадлежность судимой строки (И5) — по тексту после `СТОИТ <N> мин `. Маркер
// PR-строки — `PR ` (в том числе оборванное `PR` в конце); её начало — `PR <repo>#<номер> `
// с обязательным ASCII-пробелом после номера, остальное — непрозрачный хвост табло.
const PR_MARK = /^PR(?: |$)/;
const PR_HEAD = /^PR ([A-Za-z0-9_.-]+)#[1-9][0-9]* /;
// Пригодность табло: последняя непустая строка — итог с цифрой. Хвост «→ сделай
// следующий шаг…» печатается тем же print — судим по началу строки.
const ITOG_ROW = /^итог: стоит без хода — [0-9]+/;
// Origin установки (И4): ровно три GitHub-формы, owner и repo — ASCII [A-Za-z0-9_.-]+.
// Ленивая группа с необязательным суффиксом снимает транспортный `.git` один раз;
// owner в короткое имя не входит, регистр сохраняется.
const ORIGIN_FORM = /^(?:https:\/\/github\.com\/|ssh:\/\/git@github\.com\/|git@github\.com:)[A-Za-z0-9_.-]+\/([A-Za-z0-9_.-]+?)(?:\.git)?$/;
// Git routing env, которое переадресовало бы чтение origin из установки в другой репо.
const GIT_ROUTING_ENV = ['GIT_DIR', 'GIT_WORK_TREE', 'GIT_COMMON_DIR', 'GIT_CONFIG', 'GIT_CONFIG_COUNT'];

const WARN_TABLO = 'ПРЕДУПРЕЖДЕНИЕ wait-guard: табло недоступно';
const WARN_SESSION = 'ПРЕДУПРЕЖДЕНИЕ wait-guard: сессия не опознана';
const WARN_BROKEN = 'ПРЕДУПРЕЖДЕНИЕ wait-guard: внутренняя ошибка — wait не судим';

type Block = { block: true; reason: string };
type Note = { additionalContext: string };
type Verdict = Block | Note | undefined;
type Tablo = { usable: true; stdout: string } | { usable: false; why: string };
type Caller = 'lead' | 'subagent' | 'unknown';
type Reason = 'PR_REPO_UNPARSEABLE' | 'REPO_UNKNOWN';
type Scope = 'own' | 'foreign' | Reason;

function isObject(v: unknown): v is Record<string, unknown> {
  return typeof v === 'object' && v !== null;
}

function warn(prefix: string, why: string): Note {
  return { additionalContext: `${prefix} — ${why}; wait не судим` };
}

// Личность вызова по имени файла сессии: верхний уровень — ведущая, иной
// basename с .jsonl — субагент (молчаливый проход, табло не запускается), всё
// прочее (нет sessionManager/getSessionFile, значение не строка или не .jsonl) —
// не опознано: проход с предупреждением, тоже без запуска табло.
function callerOf(ctx: unknown): Caller {
  if (!isObject(ctx)) return 'unknown';
  const sm = ctx.sessionManager;
  if (!isObject(sm) || typeof sm.getSessionFile !== 'function') return 'unknown';
  const file: unknown = sm.getSessionFile();
  if (typeof file !== 'string' || !file.endsWith('.jsonl')) return 'unknown';
  return TOP_SESSION.test(basename(file)) ? 'lead' : 'subagent';
}

// Табло заново на КАЖДЫЙ судимый wait: без кэша и без паузы после отказа —
// после хода по строке следующий wait судится по свежему табло. Пригодно (И2) только
// rc 0 с непустым выводом, чья последняя непустая строка — итог с цифрой: лишь такое
// табло допускается до чтения origin и до суда, прочее — проход с предупреждением,
// его строки не судятся.
function readTablo(): Promise<Tablo> {
  const { promise, resolve } = Promise.withResolvers<Tablo>();
  execFile('python3', [TABLO], { timeout: TIMEOUT_MS, maxBuffer: MAX_BUFFER }, (err, stdout) => {
    if (err) {
      resolve({ usable: false, why: err.killed ? `таймаут ${TIMEOUT_MS} мс` : `rc ${String(err.code)}` });
      return;
    }
    const out = String(stdout);
    const rows = out.split('\n').filter((l) => l.trim() !== '');
    if (rows.length === 0) resolve({ usable: false, why: 'пустой вывод' });
    else if (!ITOG_ROW.test(rows[rows.length - 1])) resolve({ usable: false, why: 'вывод без строки итога' });
    else resolve({ usable: true, stdout: out });
  });
  return promise;
}

// Своё имя репо из origin; не GitHub-форма, пустота, `.`/`..` — имя не определено.
function repoOfOrigin(origin: string): string | null {
  const m = ORIGIN_FORM.exec(origin.trim());
  return m !== null && m[1] !== '.' && m[1] !== '..' ? m[1] : null;
}

// Origin УСТАНОВКИ заново на каждый вызов (И4): `git -C <установка> remote get-url
// origin` — локально, без сети, таймаут 2 с; Git routing env сняты, чтобы они не
// переадресовали чтение в проект сессии. Любой отказ (Git, таймаут, пустота, иная
// форма или хост) — null: имя не определено, И5/И6 дают именованный блок, а не
// ошибку. Не бросает и не отклоняется никогда.
function readOwnRepo(): Promise<string | null> {
  const { promise, resolve } = Promise.withResolvers<string | null>();
  const env = { ...process.env };
  for (const key of GIT_ROUTING_ENV) delete env[key];
  try {
    execFile('git', ['-C', INSTALL, 'remote', 'get-url', 'origin'],
      { timeout: ORIGIN_TIMEOUT_MS, maxBuffer: ORIGIN_MAX_BUFFER, env },
      (err, stdout) => resolve(err ? null : repoOfOrigin(String(stdout))));
  } catch {
    resolve(null);
  }
  return promise;
}

// Принадлежность строки СТОИТ ≥ порога (И5); rest — текст после `СТОИТ <N> мин `.
// Без PR-маркера — предметная, своя даже при неизвестном origin. Далее по порядку:
// начало PR не разобрано (или repo `.`/`..`) — PR_REPO_UNPARSEABLE; своё имя
// неизвестно — REPO_UNKNOWN; иначе буквальное равенство (не regex/glob из данных,
// не подстрока, не регистр): своя либо чужая.
function scopeOf(rest: string, own: string | null): Scope {
  if (!PR_MARK.test(rest)) return 'own';
  const head = PR_HEAD.exec(rest);
  if (head === null || head[1] === '.' || head[1] === '..') return 'PR_REPO_UNPARSEABLE';
  if (own === null) return 'REPO_UNKNOWN';
  return head[1] === own ? 'own' : 'foreign';
}

// Перечень СВОИХ строк СТОИТ ≥ порога и заголовок §Грамматика; число — длина этого
// перечня, не итог табло и не число всех PR. Причины в заголовке — уникальные,
// по алфавиту, только от включённых строк с неопределимым repo. Своих нет — проход.
export function judgeTablo(stdout: string, min: number, own: string | null): Block | undefined {
  const included: string[] = [];
  const reasons = new Set<Reason>();
  for (const row of stdout.split('\n')) {
    const m = STOIT_ROW.exec(row);
    if (m === null || Number(m[1]) < min) continue;
    const scope = scopeOf(row.slice(m[0].length), own);
    if (scope === 'foreign') continue;
    if (scope !== 'own') reasons.add(scope);
    included.push(row.replace(/^ +/, ''));
  }
  if (included.length === 0) return undefined;
  const because = reasons.size === 0 ? '' : `; причины: ${[...reasons].sort().join(', ')}`;
  const header = `ОТКАЗ wait-guard: на табло строк СТОИТ ≥ ${min} мин — ${included.length}; сделай ход по каждой до wait${because}`;
  return { block: true, reason: [header, ...included].join('\n') };
}

// Один вызов wait ведущей сессии. Не бросает никогда.
async function judgeWait(call: unknown, ctx: unknown): Promise<Verdict> {
  try {
    if (!isObject(call) || call.toolName !== 'wait') return undefined;
    const caller = callerOf(ctx);
    if (caller === 'subagent') return undefined;
    if (caller === 'unknown') return warn(WARN_SESSION, 'нет файла сессии оркестратора');
    const t = await readTablo();
    if (!t.usable) return warn(WARN_TABLO, t.why);
    // Origin — только после пригодного табло (отказ табло выше — без чтения origin)
    // и заново на каждом wait: без кэша.
    const own = await readOwnRepo();
    // Порог читается на этом вызове: ручка владельца без перезапуска.
    const envMin = process.env.WAIT_GUARD_MIN;
    const min = typeof envMin === 'string' && MIN_ENV.test(envMin) ? Number(envMin) : DEFAULT_MIN;
    return judgeTablo(t.stdout, min, own);
  } catch {
    return { additionalContext: WARN_BROKEN };
  }
}

type PiLike = { on?: (name: string, handler: (...args: unknown[]) => unknown) => unknown };

export default function register(pi: unknown): void {
  if (!isObject(pi)) return;
  const p = pi as PiLike;
  if (typeof p.on !== 'function') return;
  p.on('tool_call', (call: unknown, ctx: unknown) => judgeWait(call, ctx));
}