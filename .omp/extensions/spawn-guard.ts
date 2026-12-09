// Спавн-страж — точка перехвата РЕАЛЬНОГО запроса спавна (контракт 104
// Решение 1 — перенос 099 с пином установки; З-7/Н-270; граница арбитража
// verdicts/arbitration/contracts-099-spawn-trust-v1.md).
//
// Замеры арбитража 099 (дословно из вердикта):
//   Замер 1: scripts/spawn_agent.sh НЕ лежит на пути реального запроса спавна
//            судьи (за историю ни одной ветки wip/*/critic|adversary|arbiter;
//            судьи спавнятся изолированными сессиями _task, omp/task/<id>).
//   Замер 2: omp излучает tool_call для toolName 'task' ДО исполнения;
//            {block:true} → вызов обрывается; расширение родителя судит и
//            вложенные спавны детей; исключение в обработчике = fail-closed.
//   Замер 3: omp резолвит дефолт agent:"task" ДО хука — «agent опущен» и
//            agent:"task" в событии НЕРАЗЛИЧИМЫ. Потому предикат один:
//            РЕЗОЛВНУТЫЙ agent ∈ замкнутого алфавита; "task" (тихий дефолт)
//            в алфавит НЕ входит — Н-270-дефект ловится только так.
//
// ПИН УСТАНОВКИ — РАСПОЛОЖЕНИЕ РАСШИРЕНИЯ (Решение 104, отличие от 099):
// алфавит читается из <dirname этого файла>/../../config/agent_models.json
// УСТАНОВЛЕННОГО харнеса (прецедент gate-draft.ts/startup-digest.ts).
// process.cwd() — это ПРОЕКТ: внешний проект подменяет алфавит своим
// config/agent_models.json (И-2) либо не имеет файла вовсе. HARNESS_TOOLS_ROOT
// и любой другой env наследуется и подделывается ребёнком (workshop 060
// экспортирует его в каждую сессию проекта) — НЕ первичный источник и НЕ
// фолбэк. Файла нет / не читается / без roles → именованный отказ КАЖДОГО
// task-вызова (fail-closed, НЕ bootstrap-пропуск и НЕ подхват cwd/env, И-5).
//
// Алфавит — ЕДИНСТВЕННОЕ место перечисления: РОЛИ config/agent_models.json +
// явно перечисленные харнесные типы (scout, AGENTS.md). Сравнение —
// литальное равенство строк (норма 041), без regex/glob из чужого значения.
//
// СЛОЙ ПРЕДМЕТА (контракт 140, инвариант 1) — ПОСЛЕ алфавита 104: алфавит не
// прошёл — вызова двери нет (семантика 104 переносится дословно и не
// ослабляется). Дверь — scripts/zamok_predmeta.sh рядом с расширением (пин по
// расположению, НЕ env); вся логика предмета (замок, единый учёт, порядок
// судейства) живёт в двери, расширение только вызывает её
// АСИНХРОННО (контракт 245: event-loop не блокируется, бюджет ожидания
// 1800 с, по исчерпании — группа TERM→KILL и блок) и разбирает код возврата:
// rc 0 — пропуск, rc 1/2 — блок с первой самостоятельной терминальной строкой
// stderr (`ОТКАЗ: `/`NOT_IMPLEMENTED: `, не предшествующее предупреждение);
// нет терминальной строки, процесс не исполнился, сигнал — «страж замка
// сломан» (fail-closed). При rc2 голая строка без префикса причиной не
// служит (245 v2, V2-г): результат ровно ZAMOK_BROKEN; голая именованная
// причина rc1 сохраняется (157).
//
// ИЗОЛЯЦИЯ РАБОЧЕГО (контракт 199, инвариант 1) — слой нормализации item:
// событие двери несёт items {agent, name, task, isolated}; флаг изоляции
// берётся ИЗ ПОЛЯ item (omp task wire schema), НЕ из текста задания, и
// нормализуется в булево (`=== true`; всё прочее — false, fail-closed).
// Расширение не решает, изолирован ли рабочий, — оно лишь доносит факт до
// двери, которая отказывает рабочему без реального isolated:true
// (NE_IZOLIROVAN, до START и любых записей). Требование на судей НЕ
// распространяется.
//
// СПЕЦИАЛЬНЫЙ КОНТЕКСТ PROCESS-EKRANY (контракт 140, инвариант 1а; R0191) —
// ИСКЛЮЧЕНИЕ к вызову двери: аутентифицированный экранный reviewer
// PROCESS-EKRANY проходит БЕЗ вызова общего замка и БЕЗ записей его учёта;
// обычное событие идёт через прежнюю дверь без изменения D9/D11/208,
// изоляции, порядка и счёта. Запрос — самостоятельная строка `PROCESS=` в
// задании (слово «Ф0»/цитата запросом НЕ являются); подлинность —
// КОНЪЮНКЦИЯ ФАКТОВ, а не название: origin cwd = канонический Complior-mob,
// fetched refs/remotes/origin/f0/<LINE> и HEAD cwd ОБА равны запрошенному
// OBJECT, в дереве OBJECT ровно mode100644 blob опубликованных R-0136/R-0139
// с точным pin POLICY, SESSION = basename живого ctx.sessionFile без .jsonl,
// первый нетитульный runtime-record — session с cwd, realpath которого равен
// cwd процесса и WORKTREE. Проверка идёт ПОСЛЕ алфавита 104 и проверки живых
// корней, ДО создания event/state. Пакет со специальным запросом и числом
// items ≠ 1 — PROCESS_EKRANY_PAKET целиком, без вызова двери и записей.
// Реализация живёт здесь (расширение — единая точка перехвата
// tool_call('task')); источник констант — эталон R0191
// fixtures/workshop_project/odin_agent_140/model/process_ekrany_140.ts
// (материал R-0136/R-0139: materialy/owner-decisions-f0-r0191.md).
//
// КОРНИ состояний — из ЖИВОГО контекста сессии omp (ctx.sessionManager.
// getSessionFile(), прецедент wait-guard.ts): корень журналов — каталог
// agent/sessions над файлом сессии; корень состояний (формула 028) — префикс
// пути до /zones/, --sostojanie = <корень состояний>/zamok; --repo — cwd
// процесса. Ничего из env не читается (env наследуется и подделывается
// ребёнком — тот же довод, что у алфавита 104).
//
// ОГОВОРКА (противоречие контракта и дерева, измерено): инвариант 1 требует
// «нет ctx → блок “страж сломан”», а замороженная батарея 104 зовёт
// обработчик БЕЗ ctx и ждёт «pass» для валидных ролей
// (fixtures/zashchita_main_104/_mir.sh:89, red_huk_task_spavna.sh клетки
// 6-*, red_huk_alfavit_ustanovki.sh клетки 2–4). Оба текста заморожены.
// Разведено так: предметный слой развёрнут тогда, когда в установке есть
// дверь; дверь есть, а живого контекста сессии нет — fail-closed (инвариант
// 1); двери в установке нет — предметного слоя в этой установке нет и вердикт
// алфавита 104 остаётся в силе. Без этой оговорки `bash fixtures/_krasnye_104.sh`
// → rc 1 (красны red_huk_task_spavna и red_huk_alfavit_ustanovki).
import { existsSync, mkdirSync, readFileSync, realpathSync, rmSync, writeFileSync } from 'node:fs';
import { spawn, spawnSync } from 'node:child_process';
import { basename, dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

// Харнесные типы, не являющиеся ролями config/agent_models.json — замкнутый
// список, ЕДИНСТВЕННОЕ место явного перечисления.
const HARNESS_TYPES: readonly string[] = ['scout'];

export const NO_AGENT = 'ОТКАЗ: спавн без явного agent';
export const OUT_OF_ALPHABET = 'ОТКАЗ: тип агента вне алфавита';
export const NOCFG = 'ОТКАЗ: конфиг установленного харнеса не читается';
const BROKEN = 'ОТКАЗ: спавн-страж сломан (fail-closed, Н-270)';

// Страж ПРЕДМЕТА (контракт 140, инвариант 1) — слой ПОСЛЕ алфавита 104.
// Логика предмета живёт в двери scripts/zamok_predmeta.sh; здесь только вызов
// и разбор кода возврата: rc 0 — пропуск, rc 1 — именованный отказ двери
// (первая строка stderr), rc 2 — страж сломан (fail-closed).
export const ZAMOK_BROKEN = 'ОТКАЗ: страж замка сломан (fail-closed)';

// Установка = где лежит расширение: <ext>/../../config/agent_models.json.
const HERE = dirname(fileURLToPath(import.meta.url));
const CFG_PATH = join(HERE, '..', '..', 'config', 'agent_models.json');
// Дверь предмета — ТОЖЕ по расположению расширения (инвариант 1), не по env.
const DOOR_PATH = join(HERE, '..', '..', 'scripts', 'zamok_predmeta.sh');
// Дверь closure-слоя (контракт 235 «ZAKRYT-SPAWN») — ТОЖЕ по расположению
// расширения (тот же пин, что у двери предмета): closure-слой развёрнут ТОГДА,
// когда дверь в установке есть. Двери в установке нет — closure-слоя в этой
// установке нет (ровно как предметного слоя, чья дверь тоже смотрится по
// расположению), вердикт алфавита 104 и предметный суд остаются в силе.
// Дверь ЕСТЬ, но не отвечает — fail-closed блок стража, не тихий пропуск.
const CLOSED_DOOR_PATH = join(HERE, '..', '..', 'scripts', 'check_closed_subject.sh');

type Block = { block: true; reason: string };

function isObject(v: unknown): v is Record<string, unknown> {
  return typeof v === 'object' && v !== null;
}

// Единый источник алфавита: роли УСТАНОВОЧНОГО config/agent_models.json
// (по расположению этого файла, не по cwd/env) + HARNESS_TYPES. Бросает при
// нечитаемом/битом конфиге — регистратор превращает это в именованный
// fail-closed блок каждого task-вызова, не в молчаливый пропуск.
function loadAlphabet(): ReadonlySet<string> {
  const raw = readFileSync(CFG_PATH, 'utf8');
  const cfg = JSON.parse(raw) as unknown;
  if (!isObject(cfg) || !isObject(cfg.roles)) throw new Error('agent_models.json: нет секции roles');
  const set = new Set<string>(Object.keys(cfg.roles));
  for (const t of HARNESS_TYPES) set.add(t);
  // Тихий дефолт "task" не входит в алфавит НИ ПРИ КАКИХ ролях конфига
  // (замер 3 арбитража) — защищено явно, а не только отсутствием в конфиге.
  set.delete('task');
  return set;
}

// Суд входа задачи: КАЖДЫЙ элемент input.tasks[] (batch) и input целиком
// (flat, omp://tools/task.md:50). Первый блок обрывает вызов — один плохой
// элемент заражает весь batch. Битый вход бросает → fail-closed наверху.
export function judgeTaskInput(input: unknown, alphabet: ReadonlySet<string>): Block | undefined {
  let items: unknown[];
  if (isObject(input) && 'tasks' in input) {
    // ключ tasks присутствует, но не массив — битый вход, не flat-форма
    if (!Array.isArray(input.tasks)) throw new Error('tasks не массив');
    items = input.tasks;
  } else {
    items = [input];
  }
  for (const item of items) {
    if (!isObject(item)) throw new Error('битый элемент tasks');
    const agent = item.agent;
    if (agent === undefined) {
      // omp всегда резолвит дефолт ДО хука (замер 3); отсутствие ключа в
      // событии означает «явного агента нет» — тот же отказ, что agent:"task".
      return { block: true, reason: `${NO_AGENT}: task` };
    }
    if (typeof agent !== 'string') throw new Error('agent не строка');
    if (agent === 'task') return { block: true, reason: `${NO_AGENT}: ${agent}` };
    if (!alphabet.has(agent)) return { block: true, reason: `${OUT_OF_ALPHABET}: ${agent}` };
  }
  return undefined; // все элементы — валидные роли алфавита
}

// ── слой предмета 140 (инвариант 1) ─────────────────────────────────────────
// ЖИВОЙ контекст сессии omp — единственный источник корней (прецедент
// wait-guard.ts): ctx.sessionManager.getSessionFile(). Файл сессии даёт:
//   корень журналов  — каталог agent/sessions НАД файлом сессии (дверь ищет
//                      журналы holder рекурсивно);
//   корень состояний — префикс пути до /zones/ (формула 028); --sostojanie
//                      = <корень состояний>/zamok.
// --repo — cwd процесса (проект сессии). Ничего из env не читается: env
// наследуется и подделывается ребёнком (тот же довод, что у алфавита 104).
function sessionFileOf(ctx: unknown): string | null {
  if (!isObject(ctx)) return null;
  const sm = ctx.sessionManager;
  if (!isObject(sm)) return null;
  const get = sm.getSessionFile;
  if (typeof get !== 'function') return null;
  const file = (get as () => unknown).call(sm);
  return typeof file === 'string' && file.length > 0 ? file : null;
}

type Roots = { sost: string; zhurnaly: string };

function stateRoots(sessionFile: string): Roots | null {
  // корень журналов: последний каталог agent/sessions над файлом сессии
  const m = /^(.*\/agent\/sessions)\//.exec(sessionFile);
  if (m === null) return null;
  // Раскладка дев-зоны (028): корень состояний — префикс пути до /zones/.
  const z = sessionFile.indexOf('/zones/');
  if (z > 0) return { sost: sessionFile.slice(0, z), zhurnaly: m[1] };
  // Раскладка СЕССИИ ПРОЕКТА (055 И-2): дом сессии — `<PSTATE>/home`, сегмента
  // /zones/ в нём нет НИКОГДА, и прежняя грамматика блокировала здесь ВСЕ
  // спавны (измерено 02.11: бэкенд Complior-back не мог поднять ни одного
  // агента; страж не защищал, а запрещал). Корень состояний — `<PSTATE>/state`,
  // сосед дома, как и задумано профилем проекта.
  const h = sessionFile.indexOf('/home/.omp/profiles/');
  if (h > 0) return { sost: sessionFile.slice(0, h) + '/state', zhurnaly: m[1] };
  // Любая третья раскладка — по-прежнему fail-closed.
  return null;
}

// Событие двери — items {agent, name, task, isolated}; та же нормализация 104
// (batch разворачивается в список, flat — один элемент). Значения задания в
// дверь попадают байт-в-байт: дверь разбирает их своими замкнутыми алфавитами.
//
// ИНВАРИАНТ 199: нормализация item ОБЯЗАНА проносить РЕАЛЬНЫЙ флаг изоляции
// в событие двери — из ПОЛЯ item (omp task wire schema), а не из текста task.
// Значение нормализуется в булево: `isolated === true` — истина, ВСЁ остальное
// (отсутствие поля, «true» строкой, 1, null) — false (fail-closed у двери:
// рабочий без реального isolated:true отклоняется NE_IZOLIROVAN).
type TaskItem = { agent: string; name: string; task: string; isolated: boolean };

function taskItems(input: unknown): TaskItem[] {
  const raw: unknown[] =
    isObject(input) && 'tasks' in input && Array.isArray(input.tasks)
      ? (input.tasks as unknown[])
      : [input];
  const out: TaskItem[] = [];
  for (const item of raw) {
    const o = isObject(item) ? item : {};
    out.push({
      agent: typeof o.agent === 'string' ? o.agent : '',
      name: typeof o.name === 'string' ? o.name : '',
      task: typeof o.task === 'string' ? o.task : '',
      isolated: o.isolated === true,
    });
  }
  return out;
}

// ── R0191/234: специальный контекст PROCESS-EKRANY (инвариант 1а) ───────────
// Политика экрана — КОНФИГУРАЦИЯ доверенной установки: раздел processEkrany
// профиля harness.project.json рядом с этим расширением (по расположению
// расширения, не по cwd/env). Версия модели — только в config/agent_models.json
// (ключ models[modelFamily]); здесь литералов нет. Исходные значения —
// эталон R0191 (fixtures/workshop_project/odin_agent_140/model/
// process_ekrany_140.ts:POLICY); материал опубликованных решений R-0136/R-0139
// с точным pin — fixtures/workshop_project/odin_agent_140/materialy/
// owner-decisions-f0-r0191.md. Три транспортные записи origin — сам канон
// подлинности: слово «Ф0»/цитата подлинность не удостоверяют.
const EK_PROFILE_PATH = join(HERE, '..', '..', 'harness.project.json');

type EkPolicy = {
  remotes: string[];
  policyPath: string;
  policyBlob: string;
  model: string;
};

// policyPath — относительный путь без компонента «..», без TAB/CR/LF.
const EK_POLICY_PATH_RE = /^(?!\/)(?!.*(?:^|\/)\.\.(?:\/|$))[^\t\r\n]+$/;

// Читает актуальные данные экрана. Бросает при отсутствии/битом источнике —
// вызывающий превращает это в именованный отказ, без обычного fallback.
// Данные читаются на КАЖДЫЙ специальный запрос: смена конфигурации без смены
// кода меняет решение.
function ekPolicy(): EkPolicy {
  const cfg = JSON.parse(readFileSync(EK_PROFILE_PATH, 'utf8')) as unknown;
  if (!isObject(cfg)) throw new Error('processEkrany: профиль не объект');
  const p = cfg.processEkrany;
  if (!isObject(p)) throw new Error('processEkrany: раздел отсутствует');
  const remotes = p.remotes;
  if (
    !Array.isArray(remotes) ||
    remotes.length === 0 ||
    remotes.some((v: unknown) => typeof v !== 'string' || v.length === 0)
  ) {
    throw new Error('processEkrany.remotes');
  }
  const policyPath = p.policyPath;
  if (typeof policyPath !== 'string' || !EK_POLICY_PATH_RE.test(policyPath)) {
    throw new Error('processEkrany.policyPath');
  }
  const policyBlob = p.policyBlob;
  if (typeof policyBlob !== 'string' || !/^[0-9a-f]{40}$/.test(policyBlob)) {
    throw new Error('processEkrany.policyBlob');
  }
  const modelFamily = p.modelFamily;
  if (typeof modelFamily !== 'string' || modelFamily.length === 0) {
    throw new Error('processEkrany.modelFamily');
  }
  const modelsRaw = JSON.parse(readFileSync(CFG_PATH, 'utf8')) as unknown;
  if (!isObject(modelsRaw) || !isObject(modelsRaw.models)) {
    throw new Error('agent_models.json: нет секции models');
  }
  const model = modelsRaw.models[modelFamily];
  if (typeof model !== 'string' || model.length === 0) {
    throw new Error('processEkrany.modelFamily: модели нет в models');
  }
  return {
    remotes: remotes as string[],
    policyPath,
    policyBlob,
    model,
  };
}

type EkranyDecision =
  | { kind: 'ordinary' | 'pass' }
  | { kind: 'block'; reason: string };

// Решение по специальному контексту: 'ordinary' — обычное событие (дверь
// дальше), 'pass' — подлинный экранный reviewer (пропуск без вызова двери и
// без записей учёта), 'block' — именованный отказ.
function processEkranyGate(input: unknown, sessionFile: string): EkranyDecision {
  const raw: unknown[] =
    isObject(input) && Array.isArray(input.tasks) ? input.tasks : [input];
  // Запрос — самостоятельная строка `PROCESS=`; цитата и слово «Ф0» запросом
  // не являются. Любая строка `PROCESS=` выбирает проверку специального
  // контекста (не молчаливый fallback при ошибке). Признак относится к
  // ЗАДАНИЮ СВОЕГО item (в batch запрос особого контекста относится к своему
  // item, а не ко всему событию) — так же и closure-проход ниже.
  const requested = raw.filter((item) => {
    if (!isObject(item)) return false;
    const task = item.task;
    if (typeof task !== 'string') return false;
    return task.split('\n').some((line) => line.startsWith('PROCESS='));
  });
  if (requested.length === 0) return { kind: 'ordinary' };
  const refuse = (code: string): EkranyDecision => ({
    kind: 'block',
    reason: `ОТКАЗ: ${code}`,
  });
  // Данные экрана — из доверенной установки, на КАЖДЫЙ специальный запрос.
  // Отсутствие/битый источник — именованный отказ, НЕ обычный fallback:
  // молчаливый «pass» подменил бы отсутствие источника пропуском.
  let policy: EkPolicy;
  try {
    policy = ekPolicy();
  } catch {
    return refuse('PROCESS_EKRANY_CONFIG');
  }
  // Пакет со специальным запросом и числом items ≠ 1 — отказ целиком,
  // независимо от позиции специального item; одноэлементные batch/flat
  // эквивалентны.
  if (raw.length !== 1) return refuse('PROCESS_EKRANY_PAKET');
  const item = raw[0];
  if (!isObject(item)) return refuse('PROCESS_EKRANY_KONTEKST');
  const task = item.task;
  if (typeof task !== 'string') return refuse('PROCESS_EKRANY_KONTEKST');
  // Поле задания — РОВНО ОДНА самостоятельная строка `NAME=значение`;
  // сравнения литеральные, LF — разделитель, TAB/CR/LF внутри значений
  // исключены.
  const field = (name: string, pattern: RegExp): string | null => {
    const rows = task.split('\n').filter((line) => line.startsWith(`${name}=`));
    if (rows.length !== 1) return null;
    const value = rows[0].slice(name.length + 1);
    return pattern.test(value) ? value : null;
  };
  if (field('PROCESS', /^PROCESS-EKRANY$/) === null) {
    return refuse('PROCESS_EKRANY_KONTEKST');
  }
  // Роль и модель — из РЕАЛЬНОГО ПОЛЯ item (omp task wire schema), не из
  // текста задания; модель R-0139 — из закреплённого POLICY.
  const agent = item.agent;
  const model = item.model;
  if (agent !== 'reviewer' || model !== policy.model) {
    return refuse('PROCESS_EKRANY_MODEL');
  }
  const itemName = item.name;
  if (typeof itemName !== 'string' || !/^[A-Za-z0-9._-]+$/.test(itemName)) {
    return refuse('PROCESS_EKRANY_KONTEKST');
  }
  const object = field('OBJECT', /^[0-9a-f]{40}$/);
  const line = field('LINE', /^L[0-9]+[a-z]?$/);
  const branch = field('BRANCH', /^f0\/L[0-9]+[a-z]?$/);
  const worktree = field('WORKTREE', /^\/[^\t\r\n]+$/);
  const session = field('SESSION', /^[A-Za-z0-9._-]+$/);
  if (
    object === null ||
    line === null ||
    branch !== `f0/${line}` ||
    worktree === null ||
    session === null
  ) {
    return refuse('PROCESS_EKRANY_PIN');
  }
  try {
    // Живой файл сессии — источник факта; заголовок session внутри сообщения
    // свидетельством не является.
    const records: unknown[] = readFileSync(sessionFile, 'utf8')
      .trim()
      .split('\n')
      .map((line) => JSON.parse(line));
    const header = records.find((value) => !isObject(value) || value.type !== 'title');
    if (!isObject(header)) return refuse('PROCESS_EKRANY_SESSION');
    const headerCwd = header.cwd;
    const headerId = header.id;
    if (
      header.type !== 'session' ||
      typeof headerId !== 'string' ||
      basename(sessionFile) !== `${session}.jsonl` ||
      typeof headerCwd !== 'string' ||
      realpathSync(headerCwd) !== realpathSync(process.cwd()) ||
      realpathSync(worktree) !== realpathSync(process.cwd())
    ) {
      return refuse('PROCESS_EKRANY_SESSION');
    }
    const git = (...args: string[]): string => {
      const r = spawnSync('git', ['-C', process.cwd(), ...args], {
        encoding: 'utf8',
        timeout: 5000,
      });
      if (r.status !== 0) throw new Error('git unavailable');
      return r.stdout.trim();
    };
    const remote = git('remote', 'get-url', 'origin');
    if (!policy.remotes.includes(remote)) {
      return refuse('PROCESS_EKRANY_REMOTE');
    }
    // Та же граница доверия, что у D9: FETCHED origin-view (никакого fetch,
    // никакого wip-псевдонима); точный tip исключает старый опубликованный
    // OBJECT. HEAD cwd — тот же OBJECT: носитель и канон сходятся.
    if (
      git('rev-parse', '--verify', `refs/remotes/origin/${branch}^{commit}`) !== object ||
      git('rev-parse', '--verify', 'HEAD^{commit}') !== object
    ) {
      return refuse('PROCESS_EKRANY_OBJECT');
    }
    // Опубликованный policy-blob в ДЕРЕВЕ OBJECT: грязный checkout не
    // источник, mode — ровно 100644.
    if (
      git('ls-tree', object, '--', policy.policyPath) !==
      `100644 blob ${policy.policyBlob}\t${policy.policyPath}`
    ) {
      return refuse('PROCESS_EKRANY_POLICY');
    }
    return { kind: 'pass' };
  } catch {
    // Отсутствие/битый источник — отказ, не пропуск.
    return refuse('PROCESS_EKRANY_NEDOSTUPEN');
  }
}

// Именованная причина двери — первая непустая строка её stderr.
function firstLine(text: string): string {
  for (const line of text.split('\n')) {
    const t = line.trim();
    if (t.length > 0) return t;
  }
  return '';
}

// [245, И4/И5] Бюджет ожидания двери --sudit. Общий предел 1800 с (покрывает
// предъявленный холодный прогрев карты 1226 с; бюджет одной карты — 1500 с в
// lib_klass_nahodki.py). Шов ODIN_KLASS_SPAWN_TIMEOUT_MS ТОЛЬКО СНИЖАЕТ бюджет:
// десятичное целое 100…1800000; любое иное значение — fail-closed
// ODIN_KLASS_TIMEOUT_CONFIG, не бесконечность и не пропуск.
const SPAWN_BUDGET_MS = 1800000;
const SPAWN_BUDGET_MIN_MS = 100;
const SPAWN_KILL_GRACE_MS = 1000;
const SPAWN_REAP_WAIT_MS = 2000;

function spawnBudget(): number | null {
  const raw = process.env.ODIN_KLASS_SPAWN_TIMEOUT_MS;
  if (raw === undefined) return SPAWN_BUDGET_MS;
  if (!/^[0-9]+$/.test(raw)) return null;
  const ms = Number(raw);
  return ms >= SPAWN_BUDGET_MIN_MS && ms <= SPAWN_BUDGET_MS ? ms : null;
}

// Причина отказа двери (контракт 245, И4): первая САМОСТОЯТЕЛЬНАЯ терминальная
// строка stderr — `ОТКАЗ: ` либо `NOT_IMPLEMENTED: `. Предшествующее
// ПРЕДУПРЕЖДЕНИЕ (например, о пропущенной исторической карте) причиной отказа
// не является и её не маскирует. [245 v2, V2-г/С-1 Rev245] Голая строка без
// терминального префикса при rc2 причиной двери НЕ является: сломанная дверь
// (её «использование:» — usage-мусор) закрывается ровно ZAMOK_BROKEN, а не
// первой попавшейся строкой. При rc1 прежняя семантика сохранена для дверей
// без префикса (прежнее «первая непустая строка», батарея 157): при отсутствии
// терминальной строки причиной служит первая непустая строка, НЕ являющаяся
// предупреждением; ни её, ни иной — пустая причина, и вызывающий закрывает
// допуск именованным ZAMOK_BROKEN.
function terminalReason(text: string, bareReason: boolean): string {
  let other = '';
  for (const line of text.split('\n')) {
    const t = line.trim();
    if (t.startsWith('ОТКАЗ: ') || t.startsWith('NOT_IMPLEMENTED: ')) return t;
    if (bareReason && other === '' && t.length > 0 && !t.startsWith('ПРЕДУПРЕЖДЕНИЕ: ')) other = t;
  }
  return other;
}

// Асинхронный вызов двери предмета: дочерний процесс — в своей группе, ожидание
// ограничено, по исчерпании бюджета вся группа TERM → KILL (ни отложенного
// блок с терминальной причиной; нет терминальной строки / процесс не исполнился
// / сигнал — именованный fail-closed. При rc2 голая строка причиной не служит:
// ровно ZAMOK_BROKEN (245 v2, V2-г), при rc1 наследие 157 сохранено.
// Promise никогда не отклоняется.
function judgeAsync(args: string[]): Promise<Block | undefined> {
  const budget = spawnBudget();
  if (budget === null) {
    return Promise.resolve({ block: true, reason: 'NOT_IMPLEMENTED: ODIN_KLASS_TIMEOUT_CONFIG' });
  }
  const { promise, resolve } = Promise.withResolvers<Block | undefined>();
  let settled = false;
  let timedOut = false;
  let stderr = '';
  let killer: NodeJS.Timeout | undefined;
  let reaper: NodeJS.Timeout | undefined;
  const finish = (value: Block | undefined): void => {
    if (settled) return;
    settled = true;
    clearTimeout(timer);
    clearTimeout(killer);
    clearTimeout(reaper);
    resolve(value);
  };
  const child = spawn('bash', args, { detached: true, stdio: ['ignore', 'pipe', 'pipe'] });
  const killGroup = (signal: NodeJS.Signals): void => {
    try {
      if (child.pid !== undefined) process.kill(-child.pid, signal);
    } catch {
      /* группа уже завершена */
    }
  };
  child.stdout?.resume();
  child.stderr?.setEncoding('utf8');
  child.stderr?.on('data', (data: string) => {
    stderr += data;
  });
  child.on('error', () => finish({ block: true, reason: `${ZAMOK_BROKEN}: дверь не исполнена` }));
  const timer = setTimeout(() => {
    timedOut = true;
    killGroup('SIGTERM');
    killer = setTimeout(() => {
      killGroup('SIGKILL');
      // Трубы удерживает чужой потомок вне группы — не ждём их бесконечно.
      reaper = setTimeout(
        () => finish({ block: true, reason: 'NOT_IMPLEMENTED: ODIN_KLASS_SPAWN_TIMEOUT' }),
        SPAWN_REAP_WAIT_MS,
      );
    }, SPAWN_KILL_GRACE_MS);
  }, budget);
  child.on('close', (status: number | null, signal: NodeJS.Signals | null) => {
    if (timedOut) {
      // Добить группу, даже если лидер уже вышел: ни живого внука после возврата.
      killGroup('SIGKILL');
      finish({ block: true, reason: 'NOT_IMPLEMENTED: ODIN_KLASS_SPAWN_TIMEOUT' });
    } else if (status === 0 && signal === null) {
      finish(undefined);
    } else if (status === null || signal !== null) {
      finish({ block: true, reason: `${ZAMOK_BROKEN}: дверь не исполнена` });
    } else if (status === 1 || status === 2) {
      finish({ block: true, reason: terminalReason(stderr, status === 1) || ZAMOK_BROKEN });
    } else {
      finish({ block: true, reason: ZAMOK_BROKEN });
    }
  });
  return promise;
}

type PiLike = { on?: (name: string, handler: (...args: unknown[]) => unknown) => unknown };

export default function register(pi: unknown): void {
  if (!isObject(pi)) return;
  const p = pi as PiLike;
  if (typeof p.on !== 'function') return;
  p.on('tool_call', (call: unknown, ctx: unknown): Block | undefined | Promise<Block | undefined> => {
    try {
      if (!isObject(call)) return undefined;
      // Хук не вмешивается в чужие инструменты: судится только task.
      if (call.toolName !== 'task') return undefined;
      let alphabet: ReadonlySet<string>;
      try {
        alphabet = loadAlphabet();
      } catch {
        // Нет/бит установочный конфиг — именованный отказ КАЖДОГО спавна
        // (И-5): не bootstrap по cwd, не env-фолбэк, не «страж сломан».
        return { block: true, reason: `${NOCFG}: ${CFG_PATH}` };
      }
      const verdict = judgeTaskInput(call.input, alphabet);
      if (verdict !== undefined) return verdict;
      // [ZAMOK140] начало блока вызова двери
      // [235] ДОПУСК ЗАКРЫТИЯ (контракт 235 «ZAKRYT-SPAWN», И3): предмет,
      // адресованный закрытому номеру, не начинается ни одной ролью — ни
      // рабочим, ни судьёй, ни особым процессом. Проверка идёт ПЕРВОЙ: до
      // создания event/state и до особого прохода PROCESS-EKRANY, поэтому
      // отказ одного закрытого item закрывает весь batch и не оставляет
      // частичного START. Общая дверь — установочная (scripts/
      // check_closed_subject.sh рядом с расширением — тот же пин по
      // расположению, что у алфавита 104 и у двери предмета); сведения о
      // закрытии берутся из СВОЕГО проекта (каталог вызова), а не из
      // установки и не из чужого проекта. Строка SUBJECT вне грамматики
      // [0-9]{3} — не адресация закрытого предмета: прежние отказы грамматики
      // остаются в силе (шаг continue), обходом они не становятся.
      // closure-слой развёрнут ТОГДА, когда дверь в установке есть (пин по
      // расположению, как у двери предмета); двери нет — слоя в этой
      // установке нет, остальные слои остаются в силе; ОСОБЫЙ процесс без
      // closure-прохода ушёл бы в обход проверки закрытия — fail-closed.
      for (const item of taskItems(call.input)) {
        const subjects = item.task.match(/^SUBJECT=[0-9]{3}$/gm) ?? [];
        // [235] Кардинальность SUBJECT: item с несколькими строками SUBJECT=
        // не адресует предмет однозначно — именованный отказ ВСЕХ ролей
        // (арбитр и особый процесс — не исключение): «строки задания,
        // отменяющей закрытие», не существует (И5).
        if (subjects.length > 1)
          return { block: true, reason: 'ОТКАЗ: BITYJ_VHOD: строк SUBJECT= больше одной' };
        if (subjects.length !== 1) continue;
        if (!existsSync(CLOSED_DOOR_PATH)) {
          // Признак особого контекста — по ЗАДАНИЮ ЭТОГО item (как в особом
          // проходе): запрос PROCESS= в другом item не делает этот item
          // особым — он судится обычным порядком.
          if (item.task.split('\n').some((line) => line.startsWith('PROCESS=')))
            return { block: true, reason: 'ОТКАЗ: страж закрытия сломан (fail-closed)' };
          continue;
        }
        const subject = subjects[0].slice(8);
        const closed = spawnSync('bash', [CLOSED_DOOR_PATH,
          '--repo', process.cwd(), '--subject', subject], { encoding: 'utf8' });
        if (closed.error || closed.signal || closed.status === null || (closed.status !== 0 && closed.status !== 1))
          return { block: true, reason: 'ОТКАЗ: страж закрытия сломан (fail-closed)' };
        if (closed.status !== 0) return { block: true, reason: firstLine(closed.stderr ?? '') };
      }
      // Предметный суд (контракт 140, инвариант 1) — ПОСЛЕ алфавита 104:
      // алфавит не прошёл — вызова двери нет (семантика 104 не ослаблена).
      // Корни состояний — из ЖИВОГО ctx сессии omp; дверь — по расположению
      // расширения; логика предмета живёт в двери, здесь только вызов.
      const sessionFile = sessionFileOf(ctx);
      if (sessionFile === null) {
        // ЖИВОГО контекста сессии нет — корни состояний вывести не из чего.
        // Предметный слой развёрнут ТОГДА, когда в установке есть дверь
        // (scripts/zamok_predmeta.sh рядом с расширением — тот же пин по
        // расположению, что и алфавит 104): дверь есть, живого контекста нет —
        // страж предметов сломан (fail-closed, инвариант 1); двери в установке
        // нет — предметного слоя в этой установке нет, вердикт алфавита 104
        // остаётся в силе (семантика 104 переносится дословно).
        // Противоречие зафиксировано: контракт 140 инв. 1 требует «нет ctx →
        // блок», а замороженная батарея 104 зовёт обработчик БЕЗ ctx и ждёт
        // «pass» для валидных ролей (fixtures/zashchita_main_104/_mir.sh:89).
        // Измерение: без этой оговорки `bash fixtures/_krasnye_104.sh` → rc 1
        // (клетки red_huk_task_spavna и red_huk_alfavit_ustanovki красные).
        if (existsSync(DOOR_PATH)) {
          return { block: true, reason: `${ZAMOK_BROKEN}: нет живого контекста сессии` };
        }
        return undefined;
      }
      const roots = stateRoots(sessionFile);
      if (roots === null) {
        return { block: true, reason: `${ZAMOK_BROKEN}: файл сессии вне грамматики` };
      }
      // Событие — во временный файл ВНУТРИ корня состояний: писатель —
      // процесс расширения (сессия вне null-allowlist на диск не пишет,
      // Н-85/Н-212). Файл удаляется сразу после суда.
      //
      // [R0191] Специальный контекст PROCESS-EKRANY (инвариант 1а) — слот
      // ПОСЛЕ алфавита 104 и проверки живых корней, ДО создания event/state:
      // подлинный экранный reviewer проходит БЕЗ вызова общего замка и без
      // записей его учёта; обычное событие — обычное событие (дверь ниже).
      const ekranyDecision = processEkranyGate(call.input, sessionFile);
      if (ekranyDecision.kind === 'block') {
        return { block: true, reason: ekranyDecision.reason };
      }
      if (ekranyDecision.kind === 'pass') return undefined;
      const eventFile = join(
        roots.sost,
        `.zamok140-event-${process.pid}-${Math.random().toString(36).slice(2)}.json`,
      );
      // [245, И4/И5] Тяжёлая дверь (class-check при холодной карте — минуты)
      // ждётся АСИНХРОННО: event-loop TUI не блокируется, а допуск task
      // выдаётся только по завершении двери (optimistic pass запрещён). Все
      // исходы — внутри async-обёртки: event-файл убирается всегда, сбой
      // записи/каталога — прежний BROKEN, а не отклонённый Promise.
      return (async (): Promise<Block | undefined> => {
        try {
          // Каталог состояния замка создаёт РАСШИРЕНИЕ — оно и есть писатель
          // состояния (Н-85/Н-212: сессия вне null-allowlist на диск не пишет).
          // Дверь требует существующий --sostojanie (иначе rc 2 «состояния нет»),
          // а на живой станции каталога ещё нет — значит, его создаёт тот, кто
          // состоянием владеет.
          mkdirSync(join(roots.sost, 'zamok'), { recursive: true });
          writeFileSync(eventFile, JSON.stringify({ tasks: taskItems(call.input) }), 'utf8');
          // Дверь вызывается РОВНО ОДИН раз, с прежними аргументами и корнями.
          return await judgeAsync([
            DOOR_PATH,
            '--sudit',
            '--sostojanie',
            join(roots.sost, 'zamok'),
            '--zhurnaly',
            roots.zhurnaly,
            '--repo',
            process.cwd(),
            eventFile,
          ]);
        } catch {
          return { block: true, reason: BROKEN };
        } finally {
          rmSync(eventFile, { force: true });
        }
      })();
      // [ZAMOK140] конец блока вызова двери
    } catch {
      return { block: true, reason: BROKEN };
    }
  });
}
