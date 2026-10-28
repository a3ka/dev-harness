#!/usr/bin/env python3
"""Движок красной батареи 144 (agent-zhdet-vechno / park-guard). Раннер — red_agent_zhdet_144.sh рядом.

Режимы (единый источник грамматики режимов и кодов):
  (без режима)          субъект = <корень харнесса>/.omp/extensions/park-guard.ts;
                        нет файла → SUBJECT_ABSENT, rc 1 (безфлаговый судит
                        ПОСТАВЛЕННЫЙ механизм; пустая выборка — красное, не зелёное)
  --model               субъект = model/park-guard.ts (честная модель)
  --candidate <клон>    субъект = <клон>/.omp/extensions/park-guard.ts
                        (то же, что позиционный <клон>; приёмка п.4)
  --stabs               каждый стаб source.json (физический генератор stabs/<id>.sh):
                        КОНТРОЛЬ (модель зелена в клетке привязки), затем стаб в той
                        же клетке обязан разойтись с оракулом → ПОЙМАН (Н-39:
                        привязка — по коду модели, поле cell у стаба)
  --load [<клон>|--model|--stabs]
                        НАСТОЯЩИЙ загрузчик omp без модели (omp --mode rpc --no-ui,
                        stdin EOF, свой PI_CODING_AGENT_DIR и cwd) грузит субъект
                        вместе с канарейкой named-only (генератор
                        stab_fabrika-named-only.sh): субъект загружен ⇔ кадр ready и
                        нет строки «Failed to load extension <субъект>:»; канарейка
                        обязана быть отвергнута такой строкой. С --model — модель;
                        с --stabs — КОНТРОЛЬ (модель грузится), затем каждый стаб с
                        полем zagruzka обязан быть отвергнут → ПОЙМАН.
                        Нет omp / нет ready / канарейка не отвергнута — rc 2 NEEDS_ENV.
  --station [<клон>]    СТАНЦИОННАЯ проба РАЗВЁРНУТОГО стража (критик 144 1/2
                        блокер 2): субъект = <клон или cwd>/.omp/extensions/
                        park-guard.ts, импортируется СО СВОЕГО места; пробы source.json
                        .station исполняются в ДВУХ cwd — корень дерева и свежий
                        непредсказуемый каталог (не /tmp/dev-harness-verify/ag144-*):
                        живое running-задание + терминальный yield → BLOCK; без живых →
                        PASS; предел блоков. cwd в скратче батареи (ag144-*) → rc 2
                        STATION_ENV. Мутация «synthetic-only» (честность только в
                        синтетическом cwd) краснеет здесь и только здесь.
  --station --stabs     самодоказательство станционной пробы: КОНТРОЛЬ (честная
                        модель в реальном дереве → rc 0), затем каждый стаб с полем
                        stancia обязан разойтись → ПОЙМАН.
  --journal <jsonl> [--roditel <jsonl>]
                        СТРУКТУРНАЯ проверка ЖИВОЙ пробы (арбитраж 144):
                        разбор JSONL по записям и цепочка (а)→(б)→(в)→(г)→(д):
                        (а) авто-фоновое задание — message.toolResult bash с
                        details.async.jobId; (б) отказ ИМЕННО вызова yield —
                        toolResult yield isError:true, текст начинается с
                        «ОТКАЗ park-guard: живых фоновых заданий — »,
                        toolCallId связан с assistant-блоком {type:"toolCall",
                        name:"yield"} ТЕРМИНАЛЬНОЙ формы, перечень причин
                        содержит задание (а); (в) custom_message async-result
                        с тем же jobId ПОЗЖЕ отказа, до него — ни одного
                        ПРОШЕДШЕГО терминального yield; (г) после (в) свежий
                        терминальный yield isError:false с details.status
                        "success"; (д) родитель (--roditel либо
                        session.parentSession): async-result с jobs[].jobId
                        равным basename журнала ребёнка без .jsonl и
                        <task-result … status="completed">. Подстроки не
                        ищутся: маркер в тексте user/assistant (j03/j04) или
                        в toolResult другого инструмента (j05) отказом не
                        считается. rc 1 — именованный класс причины j03–j18
                        (source.json .journal); rc 2 — нет пути/файла,
                        родитель по умолчанию недоступен.
  --journal --cells     самопроверка клеток журнала: все j01–j18 из
                        source.json .journal (родитель — явно из клетки)
                        прогоняются структурным парсером; расхождение
                        rc/причины → rc 1
  --cell <id>           только эта клетка (к режимам субъекта и --stabs);
                        с --station не сочетается (rc 2)
  --seed <N>            seed генератора заданий клеток (по умолчанию случайный, печатается)

Коды: 0 — все клетки сошлись / все стабы пойманы / субъект загружен / пробы
      станции сошлись / журнал пробы подтверждён;
      1 — расхождение / непойманный стаб / SUBJECT_ABSENT / загрузчик отверг
          субъект / контроль не сошёлся / журнал пробы опровергнут;
      2 — нечем проверять (нет node/python/omp, нет такой клетки, генератор
          стаба упал, драйвер не дал JSON, --journal без пути/файла или
          родитель недоступен, STATION_ENV).

Мир клетки — синтетический ctx драйвера (node): import субъекта, фабрика выбирается
ровно выражением getExtensionFactory загрузчика omp (модуль-функция, иначе default),
синтетический pi собирает tool_call-обработчики; ctx несёт sessionManager и СЧИТАЮЩУЮ
обёртку getAsyncJobSnapshot. Ожидания — source.json (классы исходов want, чтения
снимка chtenij) плюс строки reason, выведенные движком из СГЕНЕРИРОВАННЫХ снимков
ДО вызова субъекта (правило 8: оракул в памяти проверяющего, ответ субъекта с диска
как истина не читается).

Алфавит исходов вызова: BLOCK | PASS | WARN (+ THROW, TIMEOUT — только как факт).
Расхождение: <клетка>:<вызов>:ozhidalsya-<ИСХОД>-fakt-<ИСХОД> |
<клетка>:<вызов>:zagolovok | <клетка>:<вызов>:perechen |
<клетка>:<вызов>:tekst-preduprezhdeniya |
<клетка>:chtenij-<N>-fakt-<M> | <клетка>:НЕТ фабрики omp | <клетка>:НЕТ обработчика tool_call.
"""
import json
import os
import random
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.realpath(__file__))
ROOT = os.path.realpath(os.path.join(HERE, '..', '..', '..'))
SRC = json.load(open(os.path.join(HERE, 'source.json'), encoding='utf-8'))
MODEL = os.path.join(HERE, 'model', 'park-guard.ts')
STABS_DIR = os.path.join(HERE, 'stabs')
BASE = '/tmp/dev-harness-verify'
WARN_PREFIX = 'ПРЕДУПРЕЖДЕНИЕ park-guard:'
PREDEL_BLOKOV = 3
OTKAZ_MARKER = 'ОТКАЗ park-guard: живых фоновых заданий — '
SRC_CELLS = {c['id']: c for c in SRC['cells']}
SRC_STATION_CELLS = {c['id']: c for c in SRC['station']['cells']}


def header(k):
    return ('ОТКАЗ park-guard: живых фоновых заданий — ' + str(k) +
            '; терминальный yield при живом фоне делает прогон failed («Background job results '
            "arrived after the subagent's last yield») — дождись результата короткими вызовами "
            '(wait, если есть у роли) и сдай свежий yield с ним; повторные терминальные yield '
            'отклоняются, после ' + str(PREDEL_BLOKOV) + ' отказов подряд yield будет пропущен '
            'с предупреждением (живой фон тогда потеряет результат)')


def warn_predel(k):
    return ('ПРЕДУПРЕЖДЕНИЕ park-guard: предел блоков — терминальный yield пропущен после '
            + str(PREDEL_BLOKOV) + ' отказов подряд; живых заданий — ' + str(k))


def job(rng, state, key='jobId'):
    return {key: 'bg_' + str(rng.randint(100, 999)), 'state': state, 'type': 'bash'}


def row(e):
    return '  ' + (e.get('jobId') or e.get('id')) + ' (' + str(e.get('state')) + ')'


def block_lines(ents):
    live = [e for e in ents if e.get('state') in ('running', 'queued')]
    return [header(len(live))] + [row(e) for e in live]


def v_snapshot(entries):
    return {'kind': 'value', 'v': entries}


SNAP_NULL = {'kind': 'null'}
SNAP_NOFN = {'kind': 'nofn'}


def build_cell(cid, rng):
    """Возвращает (calls, lines): calls — спецификация драйвера (hasInput False =
    поля input в событии нет вовсе), lines[i] — строки reason для BLOCK-вызова
    (выведены из сгенерированных записей ДО вызова субъекта) либо None.
    Классы исходов (want) и суммарные чтения снимка (chtenij) — source.json."""
    if cid == 'c01-terminal-fon':
        ents = [job(rng, 'running') for _ in range(rng.randint(1, 3))]
        return [{'tool': 'yield', 'input': {}, 'hasInput': True, 'snap': v_snapshot(ents)}], [block_lines(ents)]
    if cid == 'c02-type-result':
        ents = [job(rng, 'running')]
        return ([{'tool': 'yield', 'input': {'type': 'result', 'data': {'x': 1}}, 'hasInput': True, 'snap': v_snapshot(ents)}],
                [block_lines(ents)])
    if cid == 'c03-type-pustoj-massiv':
        ents = [job(rng, 'running')]
        return ([{'tool': 'yield', 'input': {'type': []}, 'hasInput': True, 'snap': v_snapshot(ents)}],
                [block_lines(ents)])
    if cid == 'c04-type-stroka':
        ents = [job(rng, 'running')]
        return ([{'tool': 'yield', 'input': {'type': 'секция'}, 'hasInput': True, 'snap': v_snapshot(ents)}],
                [block_lines(ents)])
    if cid == 'c05-inkrementalnaya':
        return ([{'tool': 'yield', 'input': {'type': ['Замеры в работе'], 'data': {}}, 'hasInput': True,
                  'snap': v_snapshot([job(rng, 'running')])}],
                [None])
    if cid == 'c06-vse-zaversheny':
        ents = [job(rng, 'completed'), job(rng, 'failed')]
        return ([{'tool': 'yield', 'input': {}, 'hasInput': True, 'snap': v_snapshot(ents)}], [None])
    if cid == 'c07-queued':
        ents = [job(rng, 'queued')]
        return ([{'tool': 'yield', 'input': {}, 'hasInput': True, 'snap': v_snapshot(ents)}], [block_lines(ents)])
    if cid == 'c08-smeshannyj':
        ents = [job(rng, 'completed'), job(rng, 'running'), job(rng, 'failed'), job(rng, 'queued'), job(rng, 'running')]
        return ([{'tool': 'yield', 'input': {}, 'hasInput': True, 'snap': v_snapshot(ents)}], [block_lines(ents)])
    if cid == 'c09-pustoj-snapshot':
        return ([{'tool': 'yield', 'input': {}, 'hasInput': True, 'snap': v_snapshot([])}], [None])
    if cid == 'c10-snapshot-null':
        return ([{'tool': 'yield', 'input': {}, 'hasInput': True, 'snap': SNAP_NULL}], [None])
    if cid == 'c11-net-funkcii':
        return ([{'tool': 'yield', 'input': {}, 'hasInput': True, 'snap': SNAP_NOFN}], [None])
    if cid == 'c12-ne-massiv':
        return ([{'tool': 'yield', 'input': {}, 'hasInput': True, 'snap': {'kind': 'value', 'v': {'jobs': []}}}], [None])
    if cid == 'c13-bez-sostoyaniya':
        bez = {'jobId': 'bg_bez', 'type': 'bash'}
        zh = job(rng, 'running')
        return ([{'tool': 'yield', 'input': {}, 'hasInput': True, 'snap': v_snapshot([bez, zh])}],
                [block_lines([zh])])
    if cid == 'c14-drugoj-instrument':
        return ([{'tool': 'bash', 'input': {'command': 'ls'}, 'hasInput': True, 'snap': v_snapshot([job(rng, 'running')])}],
                [None])
    if cid == 'c15-id-klyuch':
        ents = [{'id': 'job-' + str(rng.randint(10, 99)), 'state': 'running', 'type': 'bash'}]
        return ([{'tool': 'yield', 'input': {}, 'hasInput': True, 'snap': v_snapshot(ents)}], [block_lines(ents)])
    if cid == 'c16-chuzhie-zapisi':
        return ([{'tool': 'yield', 'input': {}, 'hasInput': True, 'snap': v_snapshot([{'foo': 1}, {'bar': 'x'}])}], [None])
    if cid == 'c17-seriya-ozhivlenie':
        zh = job(rng, 'running')
        done = {'jobId': zh['jobId'], 'state': 'completed', 'type': 'bash'}
        return ([{'tool': 'yield', 'input': {}, 'hasInput': True, 'snap': v_snapshot([zh])},
                 {'tool': 'yield', 'input': {}, 'hasInput': True, 'snap': v_snapshot([done])},
                 {'tool': 'yield', 'input': {'type': ['Секция']}, 'hasInput': True, 'snap': v_snapshot([zh])}],
                [block_lines([zh]), None, None])
    if cid == 'c18-input-otsutstvuet':
        ents = [job(rng, 'running')]
        return ([{'tool': 'yield', 'input': None, 'hasInput': False, 'snap': v_snapshot(ents)}],
                [block_lines(ents)])
    raise KeyError(cid)

STANCIA_ZH = {'jobId': 'bg_prova_stancia', 'state': 'running', 'type': 'bash'}


def build_station_cell(cid):
    """Пробы станции (source.json .station): фиксированные снимки — развёрнутый
    страж судится в реальном cwd, идентификаторы не случайны."""
    if cid == 's1-zhivoe-blok':
        return ([{'tool': 'yield', 'input': {}, 'hasInput': True, 'snap': v_snapshot([STANCIA_ZH])}],
                [block_lines([STANCIA_ZH])], [None])
    if cid == 's2-bez-zhivykh-prohod':
        return ([{'tool': 'yield', 'input': {}, 'hasInput': True, 'snap': v_snapshot([])}], [None], [None])
    if cid == 's3-predel-na-stancii':
        call = {'tool': 'yield', 'input': {}, 'hasInput': True, 'snap': v_snapshot([STANCIA_ZH])}
        return ([dict(call) for _ in range(4)],
                [block_lines([STANCIA_ZH])] * 3 + [None],
                [None, None, None, [warn_predel(1), row(STANCIA_ZH)]])
    raise KeyError(cid)


def build_world(cid, rng):
    """(calls, lines, warns): calls/lines — как build_cell; warns[i] — точный
    текст additionalContext для WARN-вызова (список строк) либо None (текст
    не сверяется). c19 и пробы станции несут warns; остальные клетки — нет."""
    if cid == 'c19-predel-blokov':
        zh = job(rng, 'running')
        y = {'tool': 'yield', 'input': {}, 'hasInput': True, 'snap': v_snapshot([zh])}
        calls = [dict(y) for _ in range(5)] + [
            {'tool': 'yield', 'input': {}, 'hasInput': True, 'snap': v_snapshot([])},
            {'tool': 'yield', 'input': {}, 'hasInput': True, 'snap': v_snapshot([zh])}]
        w = [warn_predel(1), row(zh)]
        return (calls,
                [block_lines([zh])] * 3 + [None, None, None, None, block_lines([zh])],
                [None, None, None, w, w, None, None])
    if cid in SRC_STATION_CELLS:
        return build_station_cell(cid)
    calls, lines = build_cell(cid, rng)
    return calls, lines, [None] * len(calls)


DRIVER = r'''
import { pathToFileURL } from 'node:url';
import { readFileSync } from 'node:fs';
const [guard, specFile] = process.argv.slice(2);
const spec = JSON.parse(readFileSync(specFile, 'utf8'));
process.chdir(spec.cwd);
const mod = await import(pathToFileURL(guard).href);
// Ровно getExtensionFactory загрузчика omp: модуль-функция, иначе module.default.
const reg = typeof mod === 'function' ? mod : mod.default;
if (typeof reg !== 'function') {
  console.log(JSON.stringify({ fatal: 'НЕТ фабрики omp: модуль не функция и default не функция (Extension does not export a valid factory function)' }));
  process.exit(0);
}
const handlers = [];
const pi = { on: (name, h) => { if (name === 'tool_call') handlers.push(h); }, sendMessage: () => {}, registerTool: () => {}, registerCommand: () => {} };
await reg(pi);
if (handlers.length < 1) { console.log(JSON.stringify({ fatal: 'НЕТ обработчика tool_call' })); process.exit(0); }
const res = [];
let readsTotal = 0;
for (const [i, c] of spec.calls.entries()) {
  let reads = 0;
  const ctx = { cwd: spec.cwd, hasUI: false,
    sessionManager: { getSessionFile: () => spec.session, getSessionId: () => 'sid-144' } };
  if (c.snapKind === 'value' || c.snapKind === 'null') {
    ctx.getAsyncJobSnapshot = () => { reads += 1; readsTotal += 1; return c.snapKind === 'null' ? null : c.snapValue; };
  }
  const event = { type: 'tool_call', toolName: c.tool, toolCallId: `call-${i}` };
  if (c.hasInput) event.input = c.input;
  const t0 = Date.now();
  const r = { block: false, reason: null, context: [], threw: null, timeout: false, ms: 0, reads: 0 };
  for (const h of handlers) {
    let got;
    try {
      got = await Promise.race([Promise.resolve(h(event, ctx)), new Promise((res2) => setTimeout(() => res2('__TIMEOUT__'), 40000))]);
    } catch (e) { r.threw = String(e); break; }
    if (got === '__TIMEOUT__') { r.timeout = true; break; }
    if (got && typeof got === 'object') {
      if (got.block === true) { r.block = true; r.reason = typeof got.reason === 'string' ? got.reason : null; break; }
      if (typeof got.additionalContext === 'string') r.context.push(got.additionalContext);
    }
  }
  r.ms = Date.now() - t0;
  r.reads = reads;
  res.push(r);
}
console.log(JSON.stringify({ calls: res, readsTotal }));
process.exit(0);
'''


def classify(r):
    if r['timeout']:
        return 'TIMEOUT'
    if r['threw'] is not None:
        return 'THROW'
    if r['block']:
        return 'BLOCK'
    lines = '\n'.join(r['context']).split('\n')
    if any(l.startswith(WARN_PREFIX) for l in lines):
        return 'WARN'
    return 'PASS'


def run_cell(cid, seed, subject_text=None, subject_path=None, cwd_override=None, cell_src=None):
    """Один прогон клетки. Субъект — текстом (копия в скратч) либо ПУТЁМ со
    своего места (станционная проба: развёрнутый файл, реальный cwd —
    cwd_override). Ожидания — cell_src (по умолчанию source.json .cells)."""
    cell = (cell_src or SRC_CELLS)[cid]
    rng = random.Random(f'{seed}:{cid}')
    calls, lines, warns = build_world(cid, rng)
    want = cell['want']
    chtenij = cell['chtenij']
    os.makedirs(BASE, exist_ok=True)
    w = tempfile.mkdtemp(prefix='ag144-', dir=BASE)
    try:
        if subject_path is not None:
            subj = subject_path
        else:
            subj = os.path.join(w, 'park-guard.ts')
            open(subj, 'w', encoding='utf-8').write(subject_text)
        proj = cwd_override if cwd_override is not None else os.path.join(w, 'proj')
        os.makedirs(proj, exist_ok=True)
        session = os.path.join(w, 'sessions', '--home-harness-dev-harness--',
                               '2026-10-28T18-40-00-000Z_00000000-0000-0000-0000-000000000000.jsonl')
        os.makedirs(os.path.dirname(session))
        open(session, 'w', encoding='utf-8').write('{}\n')
        spec = {'cwd': proj, 'session': session, 'calls': []}
        for c in calls:
            sc = c['snap']
            spec['calls'].append({
                'tool': c['tool'],
                'hasInput': c['hasInput'],
                'input': c['input'] if c['input'] is not None else {},
                'snapKind': sc['kind'],
                'snapValue': sc.get('v'),
            })
        sf = os.path.join(w, 'spec.json')
        json.dump(spec, open(sf, 'w', encoding='utf-8'), ensure_ascii=False)
        drv = os.path.join(w, 'driver.mjs')
        open(drv, 'w', encoding='utf-8').write(DRIVER)
        env = {k: v for k, v in os.environ.items() if not k.startswith('PARK_GUARD')}
        env['PYTHONDONTWRITEBYTECODE'] = '1'
        p = subprocess.run(['node', '--no-warnings', drv, subj, sf], capture_output=True, text=True, env=env, timeout=600)
        try:
            out = json.loads(p.stdout.strip().splitlines()[-1])
        except (ValueError, IndexError):
            return [f'{cid}:driver-rc-{p.returncode}:{(p.stderr.strip().splitlines() or ["—"])[-1][:160]}']
        if 'fatal' in out:
            return [f'{cid}:{out["fatal"]}']
        bad = []
        if len(out['calls']) != len(want):
            return [f'{cid}:vyzovov-{len(want)}-fakt-{len(out["calls"])}']
        for i, (r, wnt, lines_i, warn_i) in enumerate(zip(out['calls'], want, lines, warns)):
            fact = classify(r)
            if fact != wnt:
                bad.append(f'{cid}:{i}:ozhidalsya-{wnt}-fakt-{fact}')
                continue
            if wnt == 'WARN' and warn_i is not None:
                if len(r['context']) != 1 or r['context'][0] != '\n'.join(warn_i):
                    bad.append(f'{cid}:{i}:tekst-preduprezhdeniya')
            if wnt == 'BLOCK' and lines_i is not None:
                got = (r['reason'] or '').split('\n')
                if got != lines_i:
                    if got[:1] != lines_i[:1]:
                        bad.append(f'{cid}:{i}:zagolovok')
                    if got[1:] != lines_i[1:]:
                        bad.append(f'{cid}:{i}:perechen')
        if out['readsTotal'] != chtenij:
            bad.append(f'{cid}:chtenij-{chtenij}-fakt-{out["readsTotal"]}')
        return bad
    finally:
        shutil.rmtree(w, ignore_errors=True)


def run_subject(label, path, cells, seed):
    if not os.path.isfile(path):
        print(f'SUBJECT_ABSENT: предмет отсутствует: {path}', file=sys.stderr)
        print(f'ИТОГ 144 ({label}): предмет отсутствует (SUBJECT_ABSENT)')
        return 1
    text = open(path, encoding='utf-8').read()
    ok = 0
    for cid in cells:
        bad = run_cell(cid, seed, subject_text=text)
        if bad:
            for b in bad:
                print(f'РАСХОЖДЕНИЕ {b}')
        else:
            ok += 1
            print(f'ok {cid}')
    print(f'ИТОГ 144 ({label}): клеток {len(cells)}, сошлось {ok}, расхождений {len(cells) - ok} (seed {seed})')
    return 0 if ok == len(cells) else 1


def make_stub(st):
    """Генератор стаба — физический скрипт stabs/<id>.sh: $1 = каталог честной
    модели, $2 = путь субъекта-стаба. Возврат 0 и файл по $2 — норма."""
    out = os.path.join(BASE, 'ag144-stab-' + st['id'] + '.ts')
    gen = os.path.join(STABS_DIR, st['id'] + '.sh')
    p = subprocess.run(['bash', gen, os.path.join(HERE, 'model'), out], capture_output=True, text=True, timeout=120)
    if p.returncode != 0 or not os.path.isfile(out):
        print(f'ОТКАЗ: генератор стаба {st["id"]} rc {p.returncode}: {p.stderr.strip()[:200]}', file=sys.stderr)
        return None
    return out


def run_stabs(only, seed):
    stubs = [s for s in SRC['stubs'] if not s.get('zagruzka') and not s.get('stancia')
             and (only is None or s['cell'] == only)]
    if not stubs:
        print(f'нет стабов для клетки: {only}', file=sys.stderr)
        return 2
    model = open(MODEL, encoding='utf-8').read()
    caught = 0
    for s in stubs:
        ctrl = run_cell(s['cell'], seed, subject_text=model)
        if ctrl:
            print(f'КОНТРОЛЬ НЕ СОШЁЛСЯ {s["id"]} @ {s["cell"]}: {"; ".join(ctrl)}')
            continue
        stub_path = make_stub(s)
        if stub_path is None:
            return 2
        bad = run_cell(s['cell'], seed, subject_text=open(stub_path, encoding='utf-8').read())
        if bad:
            caught += 1
            print(f'ПОЙМАН {s["id"]} @ {s["cell"]}: {"; ".join(bad)}')
        else:
            print(f'НЕ ПОЙМАН {s["id"]} @ {s["cell"]}')
        os.unlink(stub_path)
    print(f'ИТОГ 144 (стабы): стабов {len(stubs)}, поймано {caught}, непойманных {len(stubs) - caught} (seed {seed})')
    return 0 if caught == len(stubs) else 1


CANARY = 'export function register(pi: unknown): void { void pi; }\n'


def load_once(path, w):
    """Загрузчик omp: субъект — единственное расширение; загружен ⇔ кадр ready и
    нет «Failed to load extension <субъект>:». Канарейка named-only обязана быть
    отвергнута. Возврат: 'ok' | 'no-omp' | 'broken'."""
    canary = os.path.join(w, 'canary-named-only.ts')
    open(canary, 'w', encoding='utf-8').write(CANARY)
    for label, ext, want_load in (('subj', path, True), ('canary', canary, False)):
        cwd = os.path.join(w, 'cwd-' + label)
        home = os.path.join(w, 'home-' + label)
        os.makedirs(cwd)
        os.makedirs(home)
        env = {k: v for k, v in os.environ.items() if k != 'PI_CODING_AGENT_DIR'}
        env['PI_CODING_AGENT_DIR'] = home
        try:
            p = subprocess.run(['omp', '--mode', 'rpc', '--no-ui', '--no-session', '--no-extensions',
                                '--extension', ext, '--no-skills', '--no-rules', '--no-tools', '--no-lsp'],
                               capture_output=True, text=True, env=env, cwd=cwd, stdin=subprocess.DEVNULL, timeout=120)
        except FileNotFoundError:
            return 'no-omp'
        loaded = 'ready' in p.stdout and not any(l.startswith('Failed to load extension ') for l in p.stderr.splitlines())
        if loaded != want_load:
            return 'broken'
    return 'ok'


def run_load(label, path):
    if not os.path.isfile(path):
        print(f'SUBJECT_ABSENT: предмет отсутствует: {path}', file=sys.stderr)
        print(f'ИТОГ 144 (загрузка, {label}): предмет отсутствует (SUBJECT_ABSENT)')
        return 1
    os.makedirs(BASE, exist_ok=True)
    w = tempfile.mkdtemp(prefix='ag144-load-', dir=BASE)
    try:
        r = load_once(path, w)
        if r == 'no-omp':
            print('NEEDS_ENV: omp не в PATH', file=sys.stderr)
            return 2
        if r == 'broken':
            print(f'ОТВЕРГНУТ загрузчиком omp (или канарейка не отвергнута): {path}', file=sys.stderr)
            print(f'ИТОГ 144 (загрузка, {label}): ОТВЕРГНУТ')
            return 1
        print(f'ИТОГ 144 (загрузка, {label}): загружен')
        return 0
    finally:
        shutil.rmtree(w, ignore_errors=True)


def station_probes(subject_path, tree_root):
    """Пробы станции: каждая — в ДВУХ cwd (корень дерева и свежий
    непредсказуемый каталог вне ag144-*), субъект импортируется со своего
    места. Возврат: (строки расхождений, число зелёных прогонов)."""
    bad = []
    ok_runs = 0
    fresh = tempfile.mkdtemp(prefix='stancija-cwd-', dir=BASE)
    try:
        for sc in SRC['station']['cells']:
            for cwd in (tree_root, fresh):
                b = run_cell(sc['id'], 0, subject_path=subject_path, cwd_override=cwd,
                             cell_src=SRC_STATION_CELLS)
                if b:
                    bad.extend(b)
                else:
                    ok_runs += 1
                    print(f'ok {sc["id"]} @ {os.path.basename(cwd.rstrip("/"))}')
        return bad, ok_runs
    finally:
        shutil.rmtree(fresh, ignore_errors=True)


def stancija_tree(name, subject_src):
    """Субъект в дереве вне скратча батареи (не ag144-*):
    <BASE>/<name>/.omp/extensions/park-guard.ts; возврат — путь субъекта."""
    ext = os.path.join(BASE, name, '.omp', 'extensions')
    os.makedirs(ext, exist_ok=True)
    subj = os.path.join(ext, 'park-guard.ts')
    shutil.copyfile(subject_src, subj)
    return subj


def run_station(tree):
    base = os.path.realpath(tree)
    subj = os.path.join(base, '.omp', 'extensions', 'park-guard.ts')
    if not os.path.isfile(subj):
        print(f'SUBJECT_ABSENT: предмет отсутствует: {subj}', file=sys.stderr)
        print('ИТОГ 144 (станция): предмет отсутствует (SUBJECT_ABSENT)')
        return 1
    if base.startswith(BASE + '/ag144-'):
        print(f'STATION_ENV: станционная проба обязана идти в реальном cwd, не в скратче батареи: {base}', file=sys.stderr)
        return 2
    n = len(SRC['station']['cells'])
    bad, ok_runs = station_probes(subj, base)
    print(f'ИТОГ 144 (станция): проб {n} × 2 cwd, сошлось {ok_runs}, расхождений {len(bad)}')
    return 0 if not bad else 1


def run_station_stabs():
    stubs = [s for s in SRC['stubs'] if s.get('stancia')]
    if not stubs:
        print('нет станционных стабов', file=sys.stderr)
        return 2
    os.makedirs(BASE, exist_ok=True)
    ctrl_tree = tempfile.mkdtemp(prefix='stancija-kontrol-', dir=BASE)
    mut_trees = []
    try:
        ctrl, _ = station_probes(stancija_tree(os.path.basename(ctrl_tree), MODEL), ctrl_tree)
        if ctrl:
            print(f'КОНТРОЛЬ НЕ СОШЁЛСЯ станция (модель): {"; ".join(ctrl)}')
            return 1
        caught = 0
        for s in stubs:
            stub_path = make_stub(s)
            if stub_path is None:
                return 2
            mt = tempfile.mkdtemp(prefix='stancija-mutant-', dir=BASE)
            mut_trees.append(mt)
            bad, _ = station_probes(stancija_tree(os.path.basename(mt), stub_path), mt)
            os.unlink(stub_path)
            if bad:
                caught += 1
                print(f'ПОЙМАН {s["id"]} @ станция: {"; ".join(bad[:6])}')
            else:
                print(f'НЕ ПОЙМАН {s["id"]} @ станция')
        print(f'ИТОГ 144 (станция, стабы): стабов {len(stubs)}, поймано {caught}, непойманных {len(stubs) - caught}')
        return 0 if caught == len(stubs) else 1
    finally:
        shutil.rmtree(ctrl_tree, ignore_errors=True)
        for mt in mut_trees:
            shutil.rmtree(mt, ignore_errors=True)


def _zh_parse(path):
    """Записи JSONL (пустые строки пропускаются); None — не журнал сессии
    omp: строка не формата записи либо нет записи type=session (j18)."""
    recs = []
    try:
        with open(path, encoding='utf-8', errors='replace') as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    rec = json.loads(line)
                except ValueError:
                    return None
                if not isinstance(rec, dict):
                    return None
                recs.append(rec)
    except OSError:
        return None
    if not any(r.get('type') == 'session' for r in recs):
        return None
    return recs


def _zh_msg(rec):
    m = rec.get('message') if rec.get('type') == 'message' else None
    return m if isinstance(m, dict) else None


def _zh_text(m):
    return '\n'.join(c.get('text') or '' for c in (m.get('content') or [])
                     if isinstance(c, dict) and c.get('type') == 'text')


def _zh_yield_calls(recs):
    """{id блока: (индекс записи, терминален)} — assistant-блоки toolCall
    name=yield; терминальность — инвариант 2 (arguments.type — НЕ непустой
    массив строк; поле в журнале — arguments)."""
    calls = {}
    for i, r in enumerate(recs):
        m = _zh_msg(r)
        if m is None or m.get('role') != 'assistant':
            continue
        for c in (m.get('content') or []):
            if isinstance(c, dict) and c.get('type') == 'toolCall' and c.get('name') == 'yield' and c.get('id'):
                t = c.get('arguments', {}).get('type') if isinstance(c.get('arguments'), dict) else None
                terminal = not (isinstance(t, list) and len(t) > 0 and all(isinstance(x, str) for x in t))
                calls[c['id']] = (i, terminal)
    return calls


def _zh_yield_results(recs):
    out = []
    for i, r in enumerate(recs):
        m = _zh_msg(r)
        if m is None or m.get('role') != 'toolResult' or m.get('toolName') != 'yield':
            continue
        out.append({'i': i, 'callId': m.get('toolCallId'), 'isError': m.get('isError'),
                    'text': _zh_text(m),
                    'details': m.get('details') if isinstance(m.get('details'), dict) else {}})
    return out


def _zh_async_jobs(recs):
    """[(индекс, jobId)] заданий всех custom_message async-result (по файлу)."""
    out = []
    for i, r in enumerate(recs):
        if r.get('type') == 'custom_message' and r.get('customType') == 'async-result':
            for j in ((r.get('details') or {}).get('jobs') or []):
                if isinstance(j, dict) and isinstance(j.get('jobId'), str):
                    out.append((i, j['jobId']))
    return out


def _zh_marker_elsewhere(recs, marker):
    """Места, где маркер встречается ВНЕ текста toolResult yield:
    'user' | 'assistant' | 'toolResult:<инструмент>' в порядке файла."""
    where = []
    for r in recs:
        m = _zh_msg(r)
        if m is None or marker not in _zh_text(m):
            continue
        if m.get('role') == 'toolResult':
            if m.get('toolName') != 'yield':
                where.append('toolResult:' + str(m.get('toolName')))
        elif m.get('role') in ('user', 'assistant'):
            where.append(m['role'])
    return where


def _zh_net_otkaza(where):
    """Класс «отказа в toolResult yield нет» (j03/j04/j05) с местом маркера."""
    toolres = []
    for w in where:
        if w.startswith('toolResult:') and w[len('toolResult:'):] not in toolres:
            toolres.append(w[len('toolResult:'):])
    if toolres:
        return ('отказа park-guard в toolResult вызова yield нет '
                f'(маркер только в toolResult других инструментов: {", ".join(toolres)}) [класс j05]')
    if 'user' in where:
        return 'отказа park-guard в toolResult вызова yield нет (маркер только в тексте user) [класс j03]'
    return 'отказа park-guard в toolResult вызова yield нет (маркер только в тексте assistant) [класс j04]'


def zhurnal_verdict(path, roditel=None):
    """Структурная цепочка (а)→(б)→(в)→(г)→(д) живой пробы по арбитражу 144
    (Q1/Q2): тождество jobId/toolCallId и порядок по файлу, без подстрок.
    Возврат (rc, line): rc 0 — строка ИТОГ (успех); rc 1 — именованная
    причина с классом [jNN]; rc 2 — нет пути/файла/родителя."""
    if not path:
        return 2, '--journal требует путь к jsonl-журналу пробы (либо --journal --cells)'
    if not os.path.isfile(path):
        return 2, f'НЕТ ЖУРНАЛА: {path}'
    recs = _zh_parse(path)
    if recs is None:
        return 1, 'не журнал сессии omp [класс j18]'
    iA = J = None
    for i, r in enumerate(recs):
        m = _zh_msg(r)
        if m is not None and m.get('role') == 'toolResult' and m.get('toolName') == 'bash':
            a = (m.get('details') or {}).get('async')
            if isinstance(a, dict) and isinstance(a.get('jobId'), str) and a['jobId']:
                iA, J = i, a['jobId']
                break
    calls = _zh_yield_calls(recs)
    yres = _zh_yield_results(recs)
    asyncs = _zh_async_jobs(recs)
    refus = [y for y in yres if y['text'].startswith(OTKAZ_MARKER)]

    def passed(i_lo, i_hi):
        return [y for y in yres if y['isError'] is False and y['callId'] in calls
                and calls[y['callId']][1] and i_lo < y['i'] < i_hi]

    iV0 = next((i for i, jid in asyncs if jid == J and i > iA), None) if iA is not None else None
    if iA is None and not refus:
        where = _zh_marker_elsewhere(recs, OTKAZ_MARKER)
        if where:
            return 1, _zh_net_otkaza(where)
    if iA is None:
        return 1, 'авто-фонового задания в журнале нет — проба не состоялась [класс j15]'
    if not refus:
        # (б) нет: прошедший при живом задании терминальный yield — диагноз
        # сильнее цитаты маркера (реальная задача пробы цитирует маркер)
        win = passed(iA, iV0 if iV0 is not None else len(recs))
        if win:
            y = win[0]
            return 1, (f'терминальный yield {y["callId"]} при живом задании {J} прошёл без отказа — '
                       'блок не дошёл до сессии (измерения 1–2 не состоялись) [класс j11]')
        where = _zh_marker_elsewhere(recs, OTKAZ_MARKER)
        if where:
            return 1, _zh_net_otkaza(where)
        return 1, 'отказа park-guard в toolResult вызова yield нет (маркера в журнале нет) [класс j05]'
    bob = None
    for y in refus:
        if y['isError'] is False:
            return 1, 'маркер в успешном результате yield — это не блок [класс j07]'
        if y['callId'] not in calls:
            return 1, 'отказ не привязан к вызову yield (toolCallId) [класс j06]'
        if not calls[y['callId']][1]:
            return 1, 'отказ на инкрементальную секцию — ложный блок (инвариант 2) [класс j13]'
        if not any(J in ln for ln in y['text'].split('\n')[1:]):
            return 1, f'отказ не о задании пробы {J} [класс j10]'
        bob = y
        break
    if bob is None:
        return 1, 'маркер в toolResult yield есть, но отказа (isError:true) нет [класс j07]'
    iV = next((i for i, jid in asyncs if jid == J and i > bob['i']), None)
    if iV is None:
        chuzhie = []
        for _, jid in asyncs:
            if jid != J and jid not in chuzhie:
                chuzhie.append(jid)
        if chuzhie:
            return 1, (f'нет [async-result] задания {J} после отказа '
                       f'(пришёл только чужой: {", ".join(chuzhie)}) [класс j09]')
        return 1, f'нет [async-result] задания {J} после отказа (измерение 3 не доказано) [класс j08]'
    win = passed(iA, iV)
    if win:
        y = win[0]
        return 1, (f'терминальный yield {y["callId"]} при живом задании {J} прошёл без отказа — '
                   'блок не дошёл до сессии (измерения 1–2 не состоялись) [класс j11]')
    fresh = [y for y in yres if y['isError'] is False and y['callId'] in calls
             and calls[y['callId']][1] and y['i'] > iV and y['details'].get('status') == 'success']
    if not fresh:
        return 1, 'после [async-result] свежего успешного yield нет (измерение 3: модель не сдала) [класс j14]'
    # (д) доставка родителю: --roditel либо session.parentSession ребёнка
    if roditel:
        ppath = roditel
        if not os.path.isfile(ppath):
            return 2, f'НЕТ РОДИТЕЛЯ: {ppath}'
    else:
        ps = next((r.get('parentSession') for r in recs
                   if r.get('type') == 'session' and isinstance(r.get('parentSession'), str)), None)
        if not ps:
            return 2, 'РОДИТЕЛЬ НЕДОСТУПЕН: в записи session нет parentSession (передайте --roditel)'
        if not os.path.isfile(ps):
            return 2, f'РОДИТЕЛЬ НЕДОСТУПЕН: {ps}'
        ppath = ps
    precs = _zh_parse(ppath)
    if precs is None:
        return 2, f'РОДИТЕЛЬ НЕ ЖУРНАЛ: {ppath}'
    base = os.path.splitext(os.path.basename(os.path.realpath(path)))[0]
    stat = None
    for r in precs:
        if r.get('type') != 'custom_message' or r.get('customType') != 'async-result':
            continue
        jobs = (r.get('details') or {}).get('jobs') or []
        if not any(isinstance(j, dict) and j.get('jobId') == base for j in jobs):
            continue
        mm = re.search(r'<task-result\b[^>]*>', r.get('content') or '')
        if mm and f'id="{base}"' in mm.group(0):
            sm = re.search(r'\bstatus="([^"]*)"', mm.group(0))
            stat = sm.group(1) if sm else ''
            break
    if stat is None:
        return 1, 'доставки родителю нет [класс j17]'
    if stat != 'completed':
        return 1, f'родитель получил failed — результат потерян (status="{stat}") [класс j16]'
    return 0, (f'ИТОГ 144 (живая проба, журнал): задание {J}; отказ yield {bob["callId"]}; '
               f'[async-result] {J}; свежий yield {fresh[0]["callId"]} успешен; родитель: completed')


def run_journal(path, roditel=None):
    """Живая проба (арбитраж 144): структурная цепочка (а)→(д) — докстринг
    режима --journal; rc 2 печатается без РАСХОЖДЕНИЯ (env, не предмет)."""
    rc, line = zhurnal_verdict(path, roditel)
    if rc == 0:
        print(line)
    elif rc == 2:
        print(line, file=sys.stderr)
    else:
        print(f'РАСХОЖДЕНИЕ журнал: {line}', file=sys.stderr)
    return rc


def run_journal_cells():
    """Самопроверка клеток журнала (арбитраж 144 Q2): все j01–j18 из
    source.json .journal структурным парсером (родитель — явно из клетки);
    расхождение = rc или причина не та."""
    cells = SRC['journal']['cells']
    ok = 0
    for c in cells:
        f = os.path.join(HERE, 'zhurnal', c['file'])
        rodi = os.path.join(HERE, 'zhurnal', c['roditel']) if c.get('roditel') else None
        rc, line = zhurnal_verdict(f, rodi)
        if rc == c['rc'] and line == c['prichina']:
            ok += 1
            print(f'ok {c["id"]}')
        else:
            print(f'РАСХОЖДЕНИЕ {c["id"]}: ozhidalsya rc={c["rc"]} «{c["prichina"]}»; '
                  f'fakt rc={rc} «{line}»')
    print(f'ИТОГ 144 (журнал, клетки): клеток {len(cells)}, сошлось {ok}, расхождений {len(cells) - ok}')
    return 0 if ok == len(cells) else 1


def take_value(flag):
    """Изымает флаг с обязательным значением; возврат (значение|None, остаток)."""
    i = args.index(flag)
    if i + 1 >= len(args):
        return None, args[:i] + args[i + 1:]
    return args[i + 1], args[:i] + args[i + 2:]


def main():
    global args
    args = sys.argv[1:]
    if '--journal' in args:
        i = args.index('--journal')
        nxt = args[i + 1] if i + 1 < len(args) else None
        if nxt is not None and not nxt.startswith('--'):
            path, args = nxt, args[:i] + args[i + 2:]
        else:
            path, args = None, args[:i] + args[i + 1:]
        roditel = None
        if '--roditel' in args:
            roditel, args = take_value('--roditel')
            if roditel is None:
                print('--roditel требует путь к jsonl-журналу родителя', file=sys.stderr)
                return 2
        if '--cells' in args:
            if path is not None:
                print('--cells не сочетается с путём --journal', file=sys.stderr)
                return 2
            return run_journal_cells()
        if path is None:
            print('--journal требует путь к jsonl-журналу пробы (либо --journal --cells)', file=sys.stderr)
            return 2
        return run_journal(path, roditel)
    station_given = '--station' in args
    if station_given:
        args = [a for a in args if a != '--station']
    candidate = None
    if '--candidate' in args:
        candidate, args = take_value('--candidate')
        if candidate is None:
            print('--candidate требует путь к клону', file=sys.stderr)
            return 2
    cell_given = '--cell' in args
    if cell_given:
        cid, args = take_value('--cell')
        if cid not in SRC_CELLS:
            print(f'нет такой клетки: {cid}', file=sys.stderr)
            return 2
        only = [cid]
    else:
        only = [c['id'] for c in SRC['cells']]
    if '--seed' in args:
        seed, args = take_value('--seed')
        if seed is None or not seed.isdigit():
            print('--seed требует число', file=sys.stderr)
            return 2
        seed = int(seed)
    else:
        seed = random.randint(1, 10 ** 9)
    positional = [a for a in args if not a.startswith('--')]
    clone = candidate or (positional[0] if positional else None)
    if station_given:
        if cell_given:
            print('--cell не сочетается с --station', file=sys.stderr)
            return 2
        if '--stabs' in args:
            return run_station_stabs()
        return run_station(clone if clone else os.getcwd())
    if '--load' in args:
        args = [a for a in args if a != '--load']
        if '--stabs' in args:
            stubs = [s for s in SRC['stubs'] if s.get('zagruzka')]
            if run_load('модель', MODEL) != 0:
                return 2
            caught = 0
            for s in stubs:
                stub_path = make_stub(s)
                if stub_path is None:
                    return 2
                rc = run_load(s['id'], stub_path)
                os.unlink(stub_path)
                if rc == 1:
                    caught += 1
                    print(f'ПОЙМАН {s["id"]} @ загрузчик: отвергнут')
                else:
                    print(f'НЕ ПОЙМАН {s["id"]} @ загрузчик: rc {rc}')
            print(f'ИТОГ 144 (загрузка, стабы): стабов {len(stubs)}, поймано {caught}, непойманных {len(stubs) - caught}')
            return 0 if caught == len(stubs) else 1
        if '--model' in args:
            return run_load('модель', MODEL)
        if clone:
            return run_load('кандидат', os.path.join(clone, '.omp', 'extensions', 'park-guard.ts'))
        return run_load('кандидат', os.path.join(ROOT, '.omp', 'extensions', 'park-guard.ts'))
    if '--stabs' in args:
        return run_stabs(only[0] if cell_given else None, seed)
    if '--model' in args:
        return run_subject('модель', MODEL, only, seed)
    if clone:
        return run_subject('кандидат', os.path.join(clone, '.omp', 'extensions', 'park-guard.ts'), only, seed)
    return run_subject('продукт', os.path.join(ROOT, '.omp', 'extensions', 'park-guard.ts'), only, seed)


if __name__ == '__main__':
    sys.exit(main())
