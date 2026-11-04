// ЧЕСТНАЯ МОДЕЛЬ 156 (fon-guard) — эталон грамматики для батареи
// red_agent_fon_156.sh, НЕ предмет. Предмет — .omp/extensions/fon-guard.ts
// (зона implementer); реализация несёт блок «fon-156-grammatika» ПОБАЙТОВО
// (клетка m02-grammatika-bajty). Стабы батареи — генераторы stabs/*.sh
// (точечные подстановки якорей ЭТОГО файла; привязка к клеткам — source.json,
// Н-39), поэтому якорные строки здесь уникальны.
//
// ПРЕДМЕТ (боль, docs/owner/2026-11-02-smert-agenta-s-fonom.md, ~100 агентов
// за 18.10–02.11; замер журнала Architect147.jsonl): субагент завершает ход
// текстом при живом фоновом задании bash («Backgrounded as job bg_N …») →
// сессия простаивает → платформа паркует её по idle-TTL
// (omp config task.agentIdleTtlMs = 420000 мс = 7 мин; замер: конец хода
// 13:03:59.339Z → session_exit 13:10:59.373Z) → результат фона доставлять
// некому, прогон не завершается, родитель не получает НИЧЕГО (2 ч 28 мин
// тишины, пока не сверил консультант). Два класса: (1) закрытие с фоном;
// (2) молчание без session_exit.
//
// Страж держит две роли по форме ИМЕНИ ФАЙЛА сессии (прецедент wait-guard
// 128: верхний уровень <время>Z_<uuid>.jsonl — ведущая, НИКОГДА не паркуется;
// иной basename — субагент):
//   РОЛЬ А (субагент): не дать сессии простоять до TTL при живом фоне —
//     пробуждающие ходы (budilnik) чаще TTL; при shutdown с живым фоном —
//     учётная запись в своём журнале (ускоритель, не опора).
//   РОЛЬ Б (любая сессия с детьми): сканер журналов детей — мёртвый/молчащий
//     ребёнок с недоставленным фоном → ОДИН машинный сигнал в СВОЮ сессию.
//
// FAIL-OPEN везде: исключение обработчика не роняет сессию (управляемые
// таймеры omp изолируют броски); неизвестные формы — тихий пропуск. Страж
// НИКОГДА не пишет файлы: наблюдаемые действия — pi.sendMessage (пробуждение
// себе / сигнал себе) и appendEntry себе в журнал. Чтение детей и часы —
// через шов `shov` (по умолчанию реальные node:fs и Date.now; драйвер батареи
// подменяет шов виртуальными часами — тот же байт-блок в реализации).

import { readFileSync, readdirSync, statSync } from 'node:fs';

// == fon-156-grammatika:начало ==
export const HEARTBEAT_MS = 300000; // < TTL 420000 с запасом ≥ 60000 (инвариант 4)
export const SCAN_MS = 300000;
export const SILENCE_MIN = 15;      // норма владельца: тишина > 15 мин = мёртв (HANDOFF #26)
export const TTL_PLATFORMY_MS = 420000; // вход платформы, НЕ параметр стража

// Форма ведущей сессии — побайтово прецедент wait-guard.ts (контракт 128).
export const TOP_SESSION = /^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}-[0-9]{2}-[0-9]{2}-[0-9]{3}Z_[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\.jsonl$/;

export function sessionForm(file: unknown): 'vedushchaja' | 'subagent' | 'neizvestno' {
  if (typeof file !== 'string' || !file.endsWith('.jsonl')) return 'neizvestno';
  const b = file.slice(file.lastIndexOf('/') + 1);
  if (TOP_SESSION.test(b)) return 'vedushchaja';
  return 'subagent';
}

// Дети сессии — dirname(F)/<basename без .jsonl>/ (замер раскладки станции:
// .../--home-harness-dev-harness--/<ведущая>.jsonl и рядом каталог
// <ведущая>/<AgentId>.jsonl; вложенность <id>/<id>.<child>.jsonl).
export function childrenDirOf(file: unknown): string | null {
  if (typeof file !== 'string' || !file.endsWith('.jsonl')) return null;
  const i = file.lastIndexOf('/');
  const dir = i < 0 ? '' : file.slice(0, i);
  const stem = file.slice(i + 1, -'.jsonl'.length);
  if (!stem) return null;
  return (dir ? dir + '/' : '') + stem;
}

// Снимок фоновых заданий — закрытый алфавит двух форм платформы (144):
// details.async несёт jobId, proc:// — id; живое состояние — ровно
// 'running' | 'queued' (литеральное равенство).
export function keyOf(e: Record<string, unknown>): string | null {
  if (typeof e.jobId === 'string') return e.jobId;
  if (typeof e.id === 'string') return e.id;
  return null;
}
export function isLive(e: Record<string, unknown>): boolean {
  return e.state === 'running' || e.state === 'queued';
}
export function liveOf(snap: unknown): string[] | null {
  if (!Array.isArray(snap)) return null;
  const rows: string[] = [];
  let recognized = 0;
  for (const e of snap) {
    if (typeof e !== 'object' || e === null) continue;
    const key = keyOf(e as Record<string, unknown>);
    if (key === null) continue;
    recognized += 1;
    if (isLive(e as Record<string, unknown>)) rows.push(key);
  }
  if (snap.length > 0 && recognized === 0) return null;
  return rows;
}

// Хвостовая грамматика журнала (двойники сняты с живых журналов станции,
// пробелы после ':' в записях — как в живых файлах, поэтому РАЗБОР JSON, а не
// подстрока по сырому байту):
//   фон-старт  — message.toolResult, текст содержит «Backgrounded as job »
//                или «Backgrounded early»; ключ — токен после маркера
//                закрытого алфавита [A-Za-z0-9_.-]+;
//   доставка   — custom_message customType «async-result», содержимое несёт
//                «Background job <ключ> has completed»;
//   yield      — message.toolResult toolName «yield» ИЛИ ассистентный блок
//                toolCall name «yield» (байтовый якорь 140);
//   выход      — custom customType «session_exit» с data.reason/data.kind.
export const BG_START_A = 'Backgrounded as job ';
export const BG_START_B = 'Backgrounded early';
export const DELIVERY_PREFIX = 'Background job ';
export const DELIVERY_SUFFIX = ' has completed';

type ZhurnalZapis = Record<string, unknown>;

function razobrat(line: string): ZhurnalZapis | null {
  try {
    const o: unknown = JSON.parse(line);
    if (typeof o === 'object' && o !== null) return o as ZhurnalZapis;
  } catch { /* не-JSON строка журнала пропускается */ }
  return null;
}

function tekstBloka(content: unknown): string {
  if (!Array.isArray(content)) return '';
  let s = '';
  for (const b of content) {
    if (typeof b === 'object' && b !== null && 'text' in b) {
      const t = (b as ZhurnalZapis)['text'];
      if (typeof t === 'string') s += t;
    }
  }
  return s;
}

function tokenPosle(text: string, marker: string): string | null {
  const at = text.indexOf(marker);
  if (at < 0) return null;
  let tok = '';
  for (let j = at + marker.length; j < text.length; j += 1) {
    const c = text[j];
    if ((c >= 'A' && c <= 'Z') || (c >= 'a' && c <= 'z') || (c >= '0' && c <= '9') || c === '_' || c === '-' || c === '.') tok += c;
    else break;
  }
  return tok || null;
}

type Khvost = {
  bgJob: string | null;        // ключ последнего фон-старта
  delivered: boolean;          // доставка ИМЕННО последнего фона после его старта
  yieldedAfterBg: boolean;     // yield позже последнего фон-старта
  exitLast: boolean;           // session_exit — последняя запись журнала
  exitInfo: { reason: string; kind: string } | null;
  lastIsToolStart: boolean;    // последняя запись — tool_execution_start (инструмент работает)
  lines: number;
};

export function skanKhvosta(rawLines: string[]): Khvost {
  let bgJob: string | null = null;
  let bgIdx = -1;
  let yieldIdx = -1;
  let exitIdx = -1;
  let exitInfo: { reason: string; kind: string } | null = null;
  let lastIsToolStart = false;
  let last = -1;
  const dostavki: string[] = []; // содержимое всех async-result по порядку
  for (let i = 0; i < rawLines.length; i += 1) {
    const o = razobrat(rawLines[i]);
    if (o === null) continue;
    last = i;
    const t = o['type'];
    if (t === 'custom' && o['customType'] === 'session_exit') {
      exitIdx = i;
      const d = typeof o['data'] === 'object' && o['data'] !== null ? o['data'] as ZhurnalZapis : {};
      exitInfo = { reason: String(d['reason']), kind: String(d['kind']) };
      lastIsToolStart = false;
      continue;
    }
    if (t === 'custom' && o['customType'] === 'tool_execution_start') { lastIsToolStart = true; continue; }
    lastIsToolStart = false;
    if (t === 'custom_message' && o['customType'] === 'async-result') {
      if (typeof o['content'] === 'string') dostavki.push(o['content']);
      continue;
    }
    const m = o['message'];
    if (typeof m !== 'object' || m === null) continue;
    const zapis = m as ZhurnalZapis;
    if (zapis['role'] === 'toolResult') {
      if (zapis['toolName'] === 'yield') { yieldIdx = i; continue; }
      const text = tekstBloka(zapis['content']);
      const tok = text.includes(BG_START_A)
        ? tokenPosle(text, BG_START_A)
        : tokenPosle(text, BG_START_B);
      if (tok !== null) { bgJob = tok; bgIdx = i; }
    } else if (zapis['role'] === 'assistant' && Array.isArray(zapis['content'])) {
      for (const b of zapis['content']) {
        if (typeof b === 'object' && b !== null && (b as ZhurnalZapis)['type'] === 'toolCall'
          && (b as ZhurnalZapis)['name'] === 'yield') { yieldIdx = i; break; }
      }
    }
  }
  let delivered = false;
  if (bgJob !== null) {
    // Доставка именно этого фона — структурная: тот же ключ в async-result.
    const needle = DELIVERY_PREFIX + bgJob + DELIVERY_SUFFIX;
    delivered = dostavki.some((c) => c.includes(needle));
  }
  return {
    bgJob,
    delivered,
    yieldedAfterBg: bgIdx >= 0 && yieldIdx > bgIdx,
    exitLast: exitIdx >= 0 && exitIdx === last,
    exitInfo,
    lastIsToolStart,
    lines: rawLines.length,
  };
}

// Вердикт по ребёнку: МЁРТВ (закрытие с недоставленным фоном) / МОЛЧИТ
// (тишина с недоставленным фоном без выхода) / null (не предмет).
export type Verdikt = { state: 'MERTV'; job: string; reason: string; kind: string }
  | { state: 'MOLCHIT'; job: string; ageMin: number } | null;

export function verdiktRebyonka(h: Khvost, ageMin: number): Verdikt {
  if (h.bgJob === null || h.delivered || h.yieldedAfterBg) return null;
  if (h.exitLast && h.exitInfo !== null) {
    return { state: 'MERTV', job: h.bgJob, reason: h.exitInfo.reason, kind: h.exitInfo.kind };
  }
  if (!h.exitLast && !h.lastIsToolStart && ageMin >= SILENCE_MIN) {
    return { state: 'MOLCHIT', job: h.bgJob, ageMin };
  }
  return null;
}

// Грамматика сообщений — литеральные шаблоны (побайтово в реализации).
export function budilnikSoobshchenie(rows: string[]): string {
  const per = rows.map((k) => `${k} (running)`).join(', ');
  return `ПРОБУЖДЕНИЕ fon-guard 156: живых фоновых заданий — ${rows.length}: ${per}; не завершай ход и не сдавай yield — дождись [async-result] этого задания короткими вызовами (или wait, если есть у роли); сообщение повторяется, пока доставки нет.`;
}
export function signalMertv(imya: string, v: { job: string; reason: string; kind: string }): string {
  return `СИГНАЛ ФОНА 156: субагент ${imya} закрыт (session_exit reason=${v.reason}, kind=${v.kind}) с незавершённым фоном ${v.job} — доставки после него не было; доклада не будет, перезапусти ${imya} с последнего коммита.`;
}
export function signalMolchit(imya: string, v: { job: string; ageMin: number }): string {
  return `СИГНАЛ ФОНА 156: субагент ${imya} молчит уже ${v.ageMin} мин с незавершённым фоном ${v.job} (session_exit нет) — проверь живость; если мёртв, перезапусти ${imya} с последнего коммита.`;
}
// == fon-156-grammatika:конец ==

// Шов чтения/часов: по умолчанию реальные node:fs и Date.now; драйвер батареи
// подменяет поля шва ДО вызова фабрики (виртуальные часы мира). Реализация
// предмета несёт шов побайтово — в бою он указывает на реальные функции.
export const shov: {
  read: (p: string) => string;
  list: (p: string) => string[];
  mtimeMs: (p: string) => number;
  nowMs: () => number;
} = {
  read: (p) => readFileSync(p, 'utf8'),
  list: (p) => readdirSync(p),
  mtimeMs: (p) => statSync(p).mtimeMs,
  nowMs: () => Date.now(),
};

type PiLike = {
  on?: (name: string, h: (event: unknown, ctx: unknown) => unknown) => unknown;
  sendMessage?: (msg: unknown, opts?: unknown) => unknown;
  appendEntry?: (type: string, data: unknown) => unknown;
};
type CtxLike = {
  sessionManager?: { getSessionFile?: () => unknown };
  getAsyncJobSnapshot?: () => unknown;
  setInterval?: (fn: () => void, ms: number) => unknown;
  clearTimer?: (h: unknown) => void;
};

function isObject(v: unknown): v is Record<string, unknown> {
  return typeof v === 'object' && v !== null;
}

// Читает хвост журнала (последние 64 КиБ) — журналы детей бывают мегабайтными.
export function chitatKhvostFaila(path: string): string[] {
  const s = shov.read(path);
  const tail = s.length > 65536 ? s.slice(-65536) : s;
  const lines = tail.split('\n');
  if (s.length > 65536 && lines.length > 1) lines.shift(); // оборванная первая строка
  return lines.filter((l) => l.length > 0);
}

export default function register(pi: unknown): void {
  if (!isObject(pi) || typeof pi['on'] !== 'function') return;
  const on = pi['on'] as PiLike['on'];
  const pi2 = pi as PiLike;
  let budilnik: unknown = null;            // таймер роли А
  let skaner: unknown = null;              // таймер роли Б
  const signalen = new Set<string>();      // дедуп в процессе: <имя>|<state>|<метка>

  function peresuditFon(ctx: CtxLike): void {
    try {
      const snap = typeof ctx.getAsyncJobSnapshot === 'function' ? ctx.getAsyncJobSnapshot() : undefined;
      const rows = liveOf(snap);
      if (rows === null || rows.length === 0) {
        if (budilnik !== null && typeof ctx.clearTimer === 'function') { ctx.clearTimer(budilnik); budilnik = null; }
        return; // недоступен/пуст/не опознан — не будим (fail-open)
      }
      if (budilnik !== null) return; // уже тикает — второго таймера не заводим
      if (typeof ctx.setInterval !== 'function') return;
      budilnik = ctx.setInterval(() => {
        try {
          const snap2 = typeof ctx.getAsyncJobSnapshot === 'function' ? ctx.getAsyncJobSnapshot() : undefined;
          const r2 = liveOf(snap2);
          if (r2 === null || r2.length === 0) {
            if (typeof ctx.clearTimer === 'function') { ctx.clearTimer(budilnik); }
            budilnik = null;
            return;
          }
          if (typeof pi2.sendMessage === 'function') {
            pi2.sendMessage(budilnikSoobshchenie(r2), {
              deliverAs: 'steer', triggerTurn: true, attribution: 'agent',
              customType: 'dev-harness.fon-budilnik',
            });
          }
        } catch { /* управляемый таймер изолирует бросок; повтор на следующем тике */ }
      }, HEARTBEAT_MS);
    } catch { /* fail-open: без пробуждения; потерю ловит роль Б */ }
  }

  function skanDetey(ctx: CtxLike): void {
    try {
      const f = typeof ctx.sessionManager?.getSessionFile === 'function' ? ctx.sessionManager.getSessionFile() : undefined;
      const dir = childrenDirOf(f);
      if (dir === null) return;
      for (const imya of shov.list(dir)) {
        try {
          if (!imya.endsWith('.jsonl')) continue; // чужие формы — тихий пропуск
          const p = dir + '/' + imya;
          const h = skanKhvosta(chitatKhvostFaila(p));
          const ageMin = Math.max(0, Math.floor((shov.nowMs() - shov.mtimeMs(p)) / 60000));
          const v = verdiktRebyonka(h, ageMin);
          if (v === null) continue;
          const metka = v.state === 'MERTV' ? `${v.reason}/${v.kind}` : `molchit-${v.ageMin}`;
          const klyuch = `${imya}|${v.state}|${metka}`;
          if (signalen.has(klyuch)) continue; // один сигнал на ребёнка и состояние в процессе
          signalen.add(klyuch);
          if (typeof pi2.sendMessage === 'function') {
            const text = v.state === 'MERTV'
              ? signalMertv(imya.slice(0, -'.jsonl'.length), v)
              : signalMolchit(imya.slice(0, -'.jsonl'.length), v);
            pi2.sendMessage(text, {
              deliverAs: 'steer', triggerTurn: true, attribution: 'agent',
              customType: 'dev-harness.fon-signal',
            });
          }
        } catch { /* один битый ребёнок не роняет скан остальных */ }
      }
    } catch { /* fail-open: следующий тик сканера повторит */ }
  }

  on!.call(pi, 'session_start', async (_e: unknown, ctx: unknown) => {
    const c = (ctx ?? {}) as CtxLike;
    try {
      const f = typeof c.sessionManager?.getSessionFile === 'function' ? c.sessionManager.getSessionFile() : undefined;
      if (sessionForm(f) === 'subagent') peresuditFon(c); // оживлённый с живым фоном
      if (childrenDirOf(f) !== null && typeof c.setInterval === 'function') {
        skanDetey(c); // первый проход сразу
        skaner = c.setInterval(() => skanDetey(c), SCAN_MS);
      }
    } catch { /* fail-open */ }
  });

  on!.call(pi, 'turn_end', async (_e: unknown, ctx: unknown) => {
    const c = (ctx ?? {}) as CtxLike;
    try {
      const f = typeof c.sessionManager?.getSessionFile === 'function' ? c.sessionManager.getSessionFile() : undefined;
      if (sessionForm(f) === 'subagent') peresuditFon(c);
    } catch { /* fail-open */ }
  });

  on!.call(pi, 'session_shutdown', async (_e: unknown, ctx: unknown) => {
    const c = (ctx ?? {}) as CtxLike;
    try {
      if (budilnik !== null && typeof c.clearTimer === 'function') { c.clearTimer(budilnik); budilnik = null; }
      if (skaner !== null && typeof c.clearTimer === 'function') { c.clearTimer(skaner); skaner = null; }
      const f = typeof c.sessionManager?.getSessionFile === 'function' ? c.sessionManager.getSessionFile() : undefined;
      if (sessionForm(f) !== 'subagent') return;
      const snap = typeof c.getAsyncJobSnapshot === 'function' ? c.getAsyncJobSnapshot() : undefined;
      const rows = liveOf(snap);
      if (rows !== null && rows.length > 0 && typeof pi2.appendEntry === 'function') {
        pi2.appendEntry('dev-harness.fon-sled', { fon: rows });
      }
    } catch { /* лучший результат: запись может не выйти — не опора */ }
  });
}
