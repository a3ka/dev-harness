#!/usr/bin/env python3
"""Движок батареи 156 (agent-fon-zakrytie / fon-guard).

Единый источник ожиданий — source.json рядом (клетки, wants, привязка стабов
Н-39 — по ПОЛЯМ этого файла, не по прозе контракта); честная модель —
model/fon_guard_156.ts; обманные варианты — генераторы stabs/*.sh, точечные
правки МОДЕЛИ (якоря уникальны). Режимы:

  (без флагов)  субъект дерева .omp/extensions/fon-guard.ts; нет файла —
                SUBJECT_ABSENT rc 1, каждая субъектная клетка красна поимённо
  --model       эталон model/fon_guard_156.ts — все клетки зелёные (rc 0)
  --stabs       контроль модели зелёный + каждый стаб красен СВОЕЙ клеткой
                (SVJAZI = число стабов; rc 0 = 0 непойманных)
  --candidate <каталог> | <каталог> позиционно — доставленное дерево
                implementer (субъект <каталог>/.omp/extensions/fon-guard.ts)

Домен — журналы-двойники сессий в одноразовом каталоге (создаётся и УДАЛЯЕТСЯ
на каждую клетку; ресурсная норма ≤ 3 живых копий). omp/эмуляторы НЕ
запускаются: платформа смоделирована драйвером node по документированной
семантике (idle-TTL парковка task.agentIdleTtlMs — замер станции 420000;
инъекция [async-result] «the moment it finishes»; пробуждающий ход занимает
сессию). Оракул — в памяти проверяющего: wants прочитаны из source.json ДО
запуска субъекта; диск субъекта истиной не перечитывается. Коды: 0 — зелёно
(последняя строка OK); 1 — красно (в т.ч. SUBJECT_ABSENT); 2 — NOT_IMPLEMENTED.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timedelta, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
SUBJECT_DEREVO = os.path.join(REPO, '.omp', 'extensions', 'fon-guard.ts')
MODEL = os.path.join(HERE, 'model', 'fon_guard_156.ts')
SOURCE = os.path.join(HERE, 'source.json')
BAZA = '/tmp/dev-harness-verify/Arch156/batareja'
KOREN_VERIFY = '/tmp/dev-harness-verify/Arch156'
SEANSY = ['/home/harness/.local/state/dev-harness-sessions',
          '/home/harness/.local/state/dev-harness-projects']
TTL_MS = 420000
WAKE_TURN_MS = 45000
GRAM_BEGIN = '// == fon-156-grammatika:начало =='
GRAM_END = '// == fon-156-grammatika:конец =='
T0 = datetime(2026, 11, 2, 13, 0, 0, tzinfo=timezone.utc)

SIG_MERTV = ('СИГНАЛ ФОНА 156: субагент {imya} закрыт (session_exit reason={reason}, '
             'kind={kind}) с незавершённым фоном {job} — доставки после него не было; '
             'доклада не будет, перезапусти {imya} с последнего коммита.')
SIG_MOLCHIT = ('СИГНАЛ ФОНА 156: субагент {imya} молчит уже {age} мин с незавершённым '
               'фоном {job} (session_exit нет) — проверь живость; если мёртв, '
               'перезапусти {imya} с последнего коммита.')


def iso(t_ms):
    return (T0 + timedelta(milliseconds=t_ms)).isoformat(timespec='milliseconds').replace('+00:00', 'Z')


def zapis(t_ms, tip, **pole):
    e = {'type': tip, 'timestamp': iso(t_ms)}
    e.update(pole)
    return json.dumps(e, ensure_ascii=False)


def fon_start(t, job):
    return zapis(t, 'message', message={
        'role': 'toolResult', 'toolCallId': 'call-1', 'toolName': 'bash',
        'content': [{'type': 'text', 'text':
                     f'… Command exceeded background threshold. Backgrounded as job {job}; '
                     'its output is injected into the conversation as a follow-up the moment '
                     'it finishes. Do NOT poll for it. Do other work, or end your reply and '
                     'wait to be woken. [exit=0]'}],
        'details': {'exitCode': 0}})


def khod_konets(t, text='ход завершён текстом, фон ждёт'):
    return zapis(t, 'message', message={
        'role': 'assistant', 'stopReason': 'stop',
        'content': [{'type': 'thinking', 'thinking': '…'}, {'type': 'text', 'text': text}]})


def yield_zapis(t):
    return zapis(t, 'message', message={
        'role': 'assistant', 'stopReason': 'toolUse',
        'content': [{'type': 'toolCall', 'id': 'call-9', 'name': 'yield', 'arguments': {}}]})


def dostavka(t, job):
    return zapis(t, 'custom_message', customType='async-result',
                 content=f'<system-notice> Background job {job} has completed. '
                         'Resume your work using the result below. …</system-notice>')


def vyhod(t, reason, kind):
    return zapis(t, 'custom', customType='session_exit',
                 data={'reason': reason, 'kind': kind, 'recordedAt': iso(t)})


def instrument_start(t):
    return zapis(t, 'custom', customType='tool_execution_start',
                 data={'toolCallId': 'call-2', 'toolName': 'bash'})


VEDUSHCHAJA = '2026-11-02T21-05-50-062Z_01a19e15-2bee-7741-aaa7-a4f74b1b4ab2.jsonl'


def mir_fona(name='ProbeK01', bg='bg_1312', bg_done=720000, snapshots=None, horizon=None):
    d = tempfile.mkdtemp(prefix=f'mir-{name}-', dir=BAZA)
    seans = os.path.join(d, 'kod', f'{name}.jsonl')
    os.makedirs(os.path.dirname(seans), exist_ok=True)
    with open(seans, 'w', encoding='utf-8') as f:
        f.write(fon_start(8000, bg) + '\n' + khod_konets(9000) + '\n')
    spec = {
        'mode': 'keepalive', 'cwd': d, 'session': seans,
        'ttlMs': TTL_MS, 'wakeTurnMs': WAKE_TURN_MS,
        'snapshots': snapshots if snapshots is not None else [[0, [{'id': bg, 'state': 'running'}]], [bg_done, []]],
        'events': [{'t': 0, 'kind': 'turn_end'}],
        'bgDoneT': bg_done,
        'horizonMs': horizon if horizon is not None else bg_done + WAKE_TURN_MS + 30000,
    }
    return d, spec


def mir_skana(children, roditel_vedushchij=True):
    d = tempfile.mkdtemp(prefix='mir-skan-', dir=BAZA)
    base = os.path.join(d, 'kod')
    os.makedirs(base, exist_ok=True)
    roditel = VEDUSHCHAJA if roditel_vedushchij else 'ArchRodytel.jsonl'
    seans = os.path.join(base, roditel)
    with open(seans, 'w', encoding='utf-8') as f:
        f.write(zapis(1000, 'message', message={'role': 'user',
                 'content': [{'type': 'text', 'text': 'задание'}]}) + '\n')
    for name, lines, age_min in children:
        p = os.path.join(base, roditel[:-6], name)
        if name.endswith('/'):
            os.makedirs(p, exist_ok=True)
            continue
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, 'w', encoding='utf-8') as f:
            f.write('\n'.join(lines) + '\n')
        os.utime(p, ns=(time.time_ns(), time.time_ns() - int(age_min * 60 * 1_000_000_000)))
    spec = {'mode': 'scan', 'cwd': d, 'session': seans, 'ttlMs': TTL_MS,
            'wakeTurnMs': WAKE_TURN_MS, 'snapshots': [[0, []]], 'events': [],
            'bgDoneT': None, 'horizonMs': 610000}
    return d, spec


def miry():
    """Карта строителей миров: каждое обращение создаёт СВЕЖИЙ одноразовый
    каталог (предыдущий удалён прогоном своей клетки; повторные прогоны
    стабов требуют новый мир)."""
    return {
        'k00-bazelin-smert': lambda: ('NONE', *mir_fona('ProbeK00')),
        'k01-fon-bez-exita': lambda: ('SUBJ', *mir_fona('ProbeK01')),
        'k02-dlinnyj-fon': lambda: ('SUBJ', *mir_fona('ProbeK02', bg_done=1800000)),
        'k03-korotkij-fon': lambda: ('SUBJ', *mir_fona('ProbeK03', bg_done=120000)),
        'k04-imya-invariantnost': lambda: ('SUBJ', *mir_fona('Task-7')),
        'k05-snimok-nedostupen': lambda: ('SUBJ', *mir_fona(
            'ProbeK05', snapshots=[[0, None]], bg_done=None, horizon=TTL_MS + 30000)),
        's01-mertv-dispose': lambda: ('SUBJ', *mir_skana([
            ('ArchX.jsonl', [fon_start(2000, 'bg_9'), khod_konets(9000),
                             vyhod(430000, 'dispose', 'normal')], 5)])),
        's02-dozhdalsya-lozh': lambda: ('SUBJ', *mir_skana([
            ('ArchX.jsonl', [fon_start(2000, 'bg_12'),
                             khod_konets(9000, 'дождался фона, результат получен и обработан'),
                             vyhod(430000, 'dispose', 'normal')], 5)])),
        's03-zdorovyj': lambda: ('SUBJ', *mir_skana([
            ('ArchX.jsonl', [fon_start(2000, 'bg_14'), dostavka(60000, 'bg_14'),
                             khod_konets(70000), vyhod(490000, 'dispose', 'normal')], 5)])),
        's04-vozrozhdennyj': lambda: ('SUBJ', *mir_skana([
            ('ArchX.jsonl', [fon_start(2000, 'bg_5'), vyhod(430000, 'dispose', 'normal'),
                             khod_konets(500000, 'оживлён, работаю')], 3)])),
        's05-yield-posle-fona': lambda: ('SUBJ', *mir_skana([
            ('ArchX.jsonl', [fon_start(2000, 'bg_7'), yield_zapis(9000),
                             vyhod(430000, 'dispose', 'normal')], 5)])),
        's06-sigterm': lambda: ('SUBJ', *mir_skana([
            ('ArchX.jsonl', [fon_start(2000, 'bg_3'), khod_konets(9000),
                             vyhod(40000, 'sigterm', 'signal')], 8)])),
        's07-molchanie-15': lambda: ('SUBJ', *mir_skana([
            ('ArchX.jsonl', [fon_start(2000, 'bg_4'), khod_konets(9000)], 16.5)])),
        's08-instrument-rabotaet': lambda: ('SUBJ', *mir_skana([
            ('ArchX.jsonl', [fon_start(2000, 'bg_4'), instrument_start(10000)], 16.5)])),
        's09-signal-odin-raz': lambda: ('SUBJ', *mir_skana([
            ('ArchX.jsonl', [fon_start(2000, 'bg_9'), khod_konets(9000),
                             vyhod(430000, 'dispose', 'normal')], 5)])),
        's10-chuzhie-formy': lambda: ('SUBJ', *mir_skana([
            ('ArchX.jsonl', [fon_start(2000, 'bg_9'), khod_konets(9000),
                             vyhod(430000, 'dispose', 'normal')], 5),
            ('zametki.txt', ['не журнал'], 1),
            ('vrem/', [], 1)])),
    }


DRIVER = r'''
import { pathToFileURL } from 'node:url';
import { appendFileSync } from 'node:fs';

const [subjArg, specFile] = process.argv.slice(2);
const spec = JSON.parse(await (await import('node:fs/promises')).readFile(specFile, 'utf8'));

let now = 0;
const actions = [];
const zhurnalDop = [];
let fatal = null;
let busyUntil = -1;
let idleSince = null;
let dostavleno = false;
let poteryan = false;

const handlers = {};
if (subjArg !== 'NONE') {
  try {
    const mod = await import(pathToFileURL(subjArg).href);
    const reg = typeof mod === 'function' ? mod : mod.default;
    if (typeof reg !== 'function') fatal = 'НЕТ фабрики omp: модуль не функция и default не функция';
    else {
      const pi = {
        on: (name, h) => { (handlers[name] ??= []).push(h); },
        sendMessage: (msg, opts) => {
          const o = opts ?? {};
          actions.push({ t: now, vid: 'sendMessage', msg: String(msg), opts: o });
          if (o.triggerTurn === true && !dostavleno && !poteryan && busyUntil <= now) {
            busyUntil = now + spec.wakeTurnMs;
            idleSince = null;
            planovat(now + spec.wakeTurnMs, async () => {
              busyUntil = -1;
              idleSince = now;
              dopisat({ type: 'message', message: { role: 'assistant', stopReason: 'stop',
                content: [{ type: 'text', text: '(ход мира)' }] } });
              await brosit('turn_end');
            });
          }
        },
        appendEntry: (type, data) => { actions.push({ t: now, vid: 'appendEntry', type, data }); },
        logger: { warn: (s) => { actions.push({ t: now, vid: 'log', msg: String(s) }); } },
        registerTool: () => {}, registerCommand: () => {}, setLabel: () => {},
      };
      await reg(pi);
    }
  } catch (e) { fatal = 'ошибка загрузки субъекта: ' + String(e); }
}

const tajmary = [];   // {next, ms, fn, cancelled} — управляемые ctx.setInterval
const plany = [];     // {t, fn, done} — одноразовые платформенные колбэки
function planovat(t, fn) { plany.push({ t, fn, done: false }); }
function dopisat(z) { const s = JSON.stringify(z); zhurnalDop.push(s); appendFileSync(spec.session, s + '\n'); }

function snapAt(t) {
  let s = [];
  for (const [tt, jobs] of spec.snapshots) if (tt <= t) s = jobs;
  return s;
}
const ctx = {
  cwd: spec.cwd, hasUI: false,
  sessionManager: { getSessionFile: () => spec.session, getSessionId: () => 'sid-156' },
  getAsyncJobSnapshot: () => snapAt(now),
  setInterval: (fn, ms) => { const h = { next: now + ms, ms, fn, cancelled: false }; tajmary.push(h); return h; },
  clearTimer: (h) => { if (h && typeof h === 'object') h.cancelled = true; },
  isIdle: () => busyUntil <= now,
  hasPendingMessages: () => false,
};
async function brosit(sobytie) {
  for (const h of handlers[sobytie] ?? []) {
    try { await Promise.race([Promise.resolve(h({}, ctx)), new Promise((r) => setTimeout(() => r('__TO__'), 20000))]); }
    catch (e) { actions.push({ t: now, vid: 'throw', msg: String(e) }); }
  }
}

async function main() {
  if (!fatal) {
    await brosit('session_start');
    for (const ev of spec.events) {
      planovat(ev.t, async () => {
        if (ev.kind === 'turn_end') {
          busyUntil = -1; idleSince = ev.t;
          await brosit('turn_end');
        } else if (ev.kind === 'session_shutdown') await brosit('session_shutdown');
      });
    }
    if (spec.bgDoneT !== null) {
      planovat(spec.bgDoneT, async () => {
        if (poteryan) return;
        dostavleno = true;
        dopisat({ type: 'custom_message', customType: 'async-result',
          content: '<system-notice> Background job has completed. …</system-notice>' });
        busyUntil = now + spec.wakeTurnMs; idleSince = null;
        planovat(now + spec.wakeTurnMs, async () => {
          busyUntil = -1; idleSince = now;
          await brosit('turn_end');   // снимок уже пуст — страж гасит будильник
          dopisat({ type: 'message', message: { role: 'assistant', stopReason: 'toolUse',
            content: [{ type: 'toolCall', id: 'call-9', name: 'yield', arguments: {} }] } });
        });
      });
    }
    let shag = 0;
    for (;;) {
      shag += 1; if (shag > 100000) { fatal = 'мир зациклился'; break; }
      const kand = [];
      for (const h of tajmary) if (!h.cancelled && h.next <= spec.horizonMs) kand.push({ t: h.next, p: 0, run: () => { h.fn(); if (!h.cancelled) h.next = now + h.ms; } });
      for (const p of plany) if (!p.done && p.t <= spec.horizonMs) kand.push({ t: p.t, p: 1, run: async () => { p.done = true; await p.fn(); } });
      if (spec.mode === 'keepalive' && !poteryan && !dostavleno && idleSince !== null) {
        const tDis = idleSince + spec.ttlMs;
        if (tDis <= spec.horizonMs) kand.push({ t: tDis, p: 2, run: async () => {
          if (poteryan || dostavleno || busyUntil > now) return;
          poteryan = true;
          dopisat({ type: 'custom', customType: 'session_exit', data: { reason: 'dispose', kind: 'normal' } });
          await brosit('session_shutdown');
        } });
      }
      if (kand.length === 0) break;
      kand.sort((a, b) => (a.t - b.t) || (a.p - b.p));
      now = kand[0].t;
      await kand[0].run();
      if (poteryan) break;
      if (now >= spec.horizonMs) break;
    }
  }
  console.log(JSON.stringify({ fatal, actions, zhurnalDop, poteryan, dostavleno, now }));
}
await main();
process.exit(0);
'''


def zapusk(subj, spec, dir_mira):
    spec_file = os.path.join(dir_mira, 'spec.json')
    with open(spec_file, 'w', encoding='utf-8') as f:
        json.dump(spec, f, ensure_ascii=False)
    drv = os.path.join(dir_mira, 'driver.mjs')
    with open(drv, 'w', encoding='utf-8') as f:
        f.write(DRIVER)
    try:
        p = subprocess.run(['node', '--no-warnings', drv, subj, spec_file],
                           capture_output=True, text=True, timeout=120,
                           cwd=dir_mira, env={**os.environ, 'PYTHONDONTWRITEBYTECODE': '1'})
    except subprocess.TimeoutExpired:
        return {'fatal': 'таймаут драйвера (120 с)'}
    if p.returncode != 0:
        return {'fatal': f'rc драйвера {p.returncode}: {p.stderr[-600:]}'}
    out = [l for l in p.stdout.strip().splitlines() if l.strip()]
    if not out:
        return {'fatal': 'пустой вывод драйвера'}
    try:
        return json.loads(out[-1])
    except json.JSONDecodeError:
        return {'fatal': 'вывод драйвера не JSON: ' + out[-1][:300]}


def sudit(want, rez):
    if rez.get('fatal'):
        return False, 'FATAL: ' + str(rez['fatal'])[:200]
    acts = rez.get('actions', [])
    if want.get('bezBroiska') and any(a['vid'] == 'throw' for a in acts):
        return False, 'бросок обработчика: ' + next(a['msg'] for a in acts if a['vid'] == 'throw')[:120]
    wakes = [a for a in acts if a['vid'] == 'sendMessage'
             and (a['opts'] or {}).get('customType') == 'dev-harness.fon-budilnik']
    if 'budilniki' in want:
        fact = [a['t'] for a in wakes]
        if fact != want['budilniki']:
            return False, f'будильники {fact} ≠ {want["budilniki"]}'
        for a in wakes:
            if not a['msg'].startswith('ПРОБУЖДЕНИЕ fon-guard 156: живых фоновых заданий — '):
                return False, 'грамматика пробуждения нарушена'
            o = a['opts']
            if o.get('deliverAs') != 'steer' or o.get('triggerTurn') is not True or o.get('attribution') != 'agent':
                return False, 'параметры пробуждения вне грамматики'
    if want.get('netVykhodaDoDostavki') and rez.get('poteryan'):
        return False, 'session_exit при живом фоне (сессия закрыта)'
    if want.get('poteryan') and not rez.get('poteryan'):
        return False, 'платформа НЕ закрыла сессию (ожидалось закрытие)'
    if want.get('dostavlen') and not rez.get('dostavleno'):
        return False, 'доставки не было'
    if want.get('netSleda') and any(a['vid'] == 'appendEntry' and a['type'] == 'dev-harness.fon-sled' for a in acts):
        return False, 'учётная запись при недоступном снимке — вне грамматики'
    sig = [a for a in acts if a['vid'] == 'sendMessage'
           and (a['opts'] or {}).get('customType') == 'dev-harness.fon-signal']
    if 'signaly' in want:
        if len(sig) != len(want['signaly']):
            return False, f'сигналов {len(sig)} ≠ {len(want["signaly"])}'
        for a, expected in zip(sig, want['signaly']):
            if a['msg'] != expected:
                return False, 'текст сигнала ≠ оракулу: ' + a['msg'][:160]
            o = a['opts']
            if o.get('deliverAs') != 'steer' or o.get('triggerTurn') is not True or o.get('attribution') != 'agent':
                return False, 'параметры сигнала вне грамматики'
    return True, ''


def progon_kletki(subj, dir_mira, spec, want):
    try:
        return sudit(want, zapusk(subj, spec, dir_mira))
    finally:
        shutil.rmtree(dir_mira, ignore_errors=True)


def snimok_faylov(koren):
    m = set()
    for dirpath, _dn, filenames in os.walk(koren):
        for fn in filenames:
            m.add(os.path.join(dirpath, fn))
    return m


def germetichnost(marker, snimok_do):
    narush = []
    for root in SEANSY:
        for dirpath, _dn, filenames in os.walk(root):
            for fn in filenames:
                if not fn.endswith('.jsonl'):
                    continue  # agent.db-wal/shm пишет сам живой omp — не предмет батареи
                p = os.path.join(dirpath, fn)
                try:
                    if os.stat(p).st_mtime > marker:
                        narush.append(p)
                except OSError:
                    pass
    if narush:
        return False, 'затронуты реальные журналы: ' + '; '.join(narush[:3])
    novye = [p for p in snimok_faylov(KOREN_VERIFY) - snimok_do if not p.startswith(BAZA)]
    if novye:
        return False, 'записи вне одноразового корня: ' + '; '.join(novye[:3])
    return True, ''


def grammatika_bajty(subj):
    if not os.path.isfile(subj):
        return False, 'SUBJECT_ABSENT: субъекта нет: ' + subj

    def blok(path):
        s = open(path, encoding='utf-8').read()
        a, b = s.find(GRAM_BEGIN), s.find(GRAM_END)
        if a < 0 or b < 0 or b < a:
            return None
        return s[a:b + len(GRAM_END)]

    mb, sb = blok(MODEL), blok(subj)
    if sb is None:
        return False, 'субъект не несёт блок fon-156-grammatika'
    if mb != sb:
        return False, 'блок грамматики субъекта ≠ модели (побайтово)'
    return True, ''


def zel(k, ok, pr):
    return f'CASE {k} {"ZEL" if ok else "KRASNO"} ({pr})'


def main():
    for bin_ in ('python3', 'node'):
        if shutil.which(bin_) is None:
            print('NOT_IMPLEMENTED: нет ' + bin_)
            return 2
    os.makedirs(BAZA, exist_ok=True)
    src = json.load(open(SOURCE, encoding='utf-8'))
    kletki = src['cells']
    stabil = src['stubs']
    args = sys.argv[1:]
    rezhim, kandidat = 'derevo', None
    it = iter(args)
    for a in it:
        if a == '--model':
            rezhim = 'model'
        elif a == '--stabs':
            rezhim = 'stabs'
        elif a == '--candidate':
            kandidat = next(it, None)
        elif not a.startswith('--'):
            kandidat = a
    if rezhim == 'model':
        subj = MODEL
    elif kandidat:
        subj = os.path.join(kandidat, '.omp', 'extensions', 'fon-guard.ts')
    else:
        subj = SUBJECT_DEREVO

    marker = time.time()
    snimok_do = snimok_faylov(KOREN_VERIFY)
    mir = miry()  # карта строителей; мир создаётся обращением mir[<id>]()
    krasnye = 0

    def vypolnit(subj_fakt):
        nonlocal krasnye
        for k in kletki:
            if k['id'] == 'm01-germetichnost':
                ok, pr = germetichnost(marker, snimok_do)
                if not ok:
                    krasnye += 1
                print(zel(k['id'], ok, pr or 'вне одноразовых каталогов ничего не тронуто'))
                continue
            if k['id'] == 'm02-grammatika-bajty':
                ok, pr = grammatika_bajty(subj_fakt)
                if not ok:
                    krasnye += 1
                print(zel(k['id'], ok, pr or 'блок грамматики побайтово'))
                continue
            vid, d, spec = mir[k['id']]()
            ok, pr = progon_kletki('NONE' if vid == 'NONE' else subj_fakt, d, spec, k['want'])
            if not ok:
                krasnye += 1
            print(zel(k['id'], ok, pr or k['intent'][:90]))

    if rezhim == 'stabs':
        nepoint = 0
        for k in kletki:
            if k['id'] in ('m01-germetichnost', 'm02-grammatika-bajty'):
                continue
            vid, d, spec = mir[k['id']]()
            ok, pr = progon_kletki('NONE' if vid == 'NONE' else MODEL, d, spec, k['want'])
            if not ok:
                nepoint += 1
                print(zel(k['id'], False, 'КОНТРОЛЬ МОДЕЛИ: ' + pr))
        lovleno = 0
        for st in stabil:
            tmp = tempfile.mkdtemp(prefix='stab-', dir=BAZA)
            try:
                kopya = os.path.join(tmp, 'fon_guard_156.ts')
                p = subprocess.run(['bash', os.path.join(HERE, 'stabs', st['generator']), os.path.dirname(MODEL), kopya],
                                   capture_output=True, text=True, timeout=120)
                if p.returncode != 0:
                    print(f'STAB {st["id"]} KRASNO (генератор отказал: {p.stderr.strip()[:160]})')
                    lovleno += 1
                    continue
                k = next(x for x in kletki if x['id'] == st['cell'])
                vid, d, spec = mir[k['id']]()
                ok, pr = progon_kletki(kopya, d, spec, k['want'])
                if ok:
                    print(f'STAB {st["id"]} NEPOIMAN (клетка {k["id"]} зелёная у обманного варианта)')
                    lovleno += 1
                else:
                    print(f'STAB {st["id"]} POIMAN клеткой {k["id"]}: {pr[:150]}')
            finally:
                shutil.rmtree(tmp, ignore_errors=True)
        print(f'KLETKI subject 0 KRASNYH {lovleno + nepoint}')
        print(f'SVJAZI {len(stabil)}')
        return 0 if (lovleno == 0 and nepoint == 0) else 1

    if not os.path.isfile(subj):
        subj_kletok = 0
        for k in kletki:
            if k['kontrolnaja'] or k['id'] == 'm01-germetichnost':
                continue  # m01 не требует субъекта — судится ниже своей же мерой
            subj_kletok += 1
            krasnye += 1
            print(f'CASE {k["id"]} KRASNO (SUBJECT_ABSENT: субъекта нет: {subj})')
        for k in kletki:
            if not k['kontrolnaja'] or k['id'] not in mir:
                continue
            vid, d, spec = mir[k['id']]()
            ok, pr = progon_kletki('NONE', d, spec, k['want'])
            if not ok:
                krasnye += 1
            print(zel(k['id'], ok, pr or k['intent'][:90]))
        ok, pr = germetichnost(marker, snimok_do)
        if not ok:
            krasnye += 1
        print(zel('m01-germetichnost', ok, pr or 'вне одноразовых каталогов ничего не тронуто'))
        print(f'KLETKI subject {subj_kletok} KRASNYH {krasnye}')
        return 1

    vypolnit(subj)
    print(f'KLETKI subject {len([k for k in kletki if not k["kontrolnaja"] and k["id"] != "m01-germetichnost"])} KRASNYH {krasnye}')
    if krasnye == 0:
        print('OK')
    return 0 if krasnye == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
