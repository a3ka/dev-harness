#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Батарея 155 «dopusk-pamyati-zamok» (контракт contracts/155-*.md).
#
# Субъекты (три носителя предмета):
#   dopusk — scripts/dopusk_pamyati.sh (поставка; до реализации — SUBJECT_ABSENT),
#   zamok  — scripts/zamok_predmeta.sh (дверь 140 + аддитив 155: pogib/sessionId/pid),
#   orch   — ops/server/user/orch-loop (юнит-эталон: OOMPolicy=continue в SCOPE).
# Режимы:
#   (без флага) — судит ПОСТАВЛЕННЫЕ носители дерева; красное до реализации —
#                 норма (зелень без субъекта невозможна: SUBJECT_ABSENT поимённо);
#   --model     — эталоны model/ батареи; все клетки обязаны быть зелёными;
#   --stabs     — контроль на модели + матрица обманных вариантов (stabs/*.py),
#                 каждый обязан быть пойман СВОЕЙ клеткой (карта — source.json
#                 .stab_vhod; привязки установлены по коду моделей, Н-39);
#   --oracle-tamper — порча каждого носителя ловится пином ДО клеток (rc 2).
#
# Оракул в памяти проверяющего (правило 8): ожидания захардкожены в клетках,
# миры — одноразовые каталоги, состояние проверяемого как истина не читается.
import argparse
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
HARNESS = HERE.parents[2]
STABS = HERE / 'stabs'
MODEL_DOPUSK = HERE / 'model' / 'dopusk_pamyati.sh'
MODEL_ZAMOK = HERE / 'model' / 'scripts' / 'zamok_predmeta.sh'
MODEL_ORCH = HERE / 'model' / 'ops' / 'server' / 'user' / 'orch-loop'
SUBJ_DOPUSK = HARNESS / 'scripts' / 'dopusk_pamyati.sh'
SUBJ_ZAMOK = HARNESS / 'scripts' / 'zamok_predmeta.sh'
SUBJ_ORCH = HARNESS / 'ops' / 'server' / 'user' / 'orch-loop'

REPO_ID = 'dev-harness'
REMOTE = 'ssh://git@github.com/a3ka/dev-harness.git'
GIB = 1024 ** 3
ZAJAVKA_BAJT = 4294967296
OCHERED_TIMEOUT_SEC = 300
OCHERED_POLL_SEC = 5
YIELD_LITERAL = '"toolName":"yield"'
EXIT_LITERAL = '"customType":"session_exit"'
GIT_ENV = dict(os.environ, GIT_CONFIG_GLOBAL='/dev/null', GIT_CONFIG_SYSTEM='/dev/null')
for k in ('GIT_DIR', 'GIT_WORK_TREE', 'GIT_INDEX_FILE'):
    GIT_ENV.pop(k, None)


def run(cmd, cwd=None, env=None, timeout=None):
    return subprocess.run(cmd, cwd=cwd, env=env, timeout=timeout,
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                          text=True)


def sha256_bytes(b):
    import hashlib
    return hashlib.sha256(b).hexdigest()


class Mir:
    """Одноразовый мир: состояние, журналы, репо реестра, двойник cgroup."""

    def __init__(self, root):
        self.root = Path(root)
        self.sost = self.root / 'sost'
        self.zhurnaly = self.root / 'zhurnaly' / 'parent1'
        self.repo = self.root / 'repo'
        self.cg = self.root / 'cg'
        for d in (self.sost, self.zhurnaly, self.repo / 'contracts',
                  self.repo / 'registry', self.cg):
            d.mkdir(parents=True, exist_ok=True)
        (self.sost / 'uchet.jsonl').touch()
        g = run(['git', 'init', '-q', '.'], cwd=str(self.repo), env=GIT_ENV)
        assert g.returncode == 0, g.stderr
        run(['git', 'remote', 'add', 'origin', REMOTE], cwd=str(self.repo), env=GIT_ENV)
        self.git(['commit', '-q', '--allow-empty', '-m', 'init'])

    def git(self, args):
        return run(['git', '-c', 'user.name=b', '-c', 'user.email=b@t',
                    '-c', 'commit.gpgsign=false'] + args,
                   cwd=str(self.repo), env=GIT_ENV)

    def kontrakt(self, nnn, risk='обычный'):
        f = self.repo / 'contracts' / ('%s-stub.md' % nnn)
        f.write_text('# К\nКЛАСС РИСКА: %s\n' % risk, encoding='utf-8')
        self.git(['add', '-A'])
        self.git(['commit', '-q', '-m', 'c%s' % nnn])

    def worktree(self, nnn):
        wt = self.root / ('wt%s' % nnn)
        wt.mkdir(parents=True, exist_ok=True)
        g = run(['git', 'init', '-q', '.'], cwd=str(wt), env=GIT_ENV)
        assert g.returncode == 0, g.stderr
        run(['git', 'remote', 'add', 'origin', REMOTE], cwd=str(wt), env=GIT_ENV)
        br = 'wip/%s/avtor' % nnn
        run(['git', 'checkout', '-q', '-b', br], cwd=str(wt), env=GIT_ENV)
        run(['git', '-c', 'user.name=b', '-c', 'user.email=b@t', 'commit',
             '-q', '--allow-empty', '-m', 'w'], cwd=str(wt), env=GIT_ENV)
        sha = run(['git', 'rev-parse', 'HEAD'], cwd=str(wt), env=GIT_ENV).stdout.strip()
        return str(wt), br, sha

    # ── журналы сессий ──────────────────────────────────────────────────────
    def zhurnal(self, holder, sdal=False, vyshel=False, dop_stroki=(), vozrast_min=None):
        f = self.zhurnaly / ('%s.jsonl' % holder)
        body = '{"timestamp":"2026-11-04T10:00:00.000Z","message":{"role":"assistant"}}\n'
        if sdal:
            body += ('{"type":"toolResult","toolCallId":"toolu_x",'
                     '"toolName":"yield","content":[{"type":"text","text":"Result submitted."}]}\n')
        for s in dop_stroki:
            body += s + '\n'
        if vyshel:
            body += ('{"type":"custom","customType":"session_exit",'
                     '"data":{"reason":"sigterm","kind":"normal"}}\n')
        f.write_text(body, encoding='utf-8')
        if vozrast_min is not None:
            was = time.time() - vozrast_min * 60
            os.utime(str(f), (was, was))

    def zhurnal_roditelja(self, name, prichina):
        f = self.zhurnaly / ('%s.jsonl' % name)
        f.write_text('{"type":"custom","customType":"session_exit",'
                     '"data":{"reason":"%s","kind":"normal"}}\n' % prichina,
                     encoding='utf-8')

    # ── учёт и замки ────────────────────────────────────────────────────────
    def start(self, nnn, holder, klass='rabochij', rol='architect',
              gruppa='harness', wt='-', branch='-', obj='-', zanyat=True):
        line = {'t': 'START', 'repoId': REPO_ID, 'subjectId': nnn,
                'group': gruppa, 'holder': holder, 'klass': klass, 'rol': rol,
                'object': obj, 'worktree': wt, 'branch': branch,
                'at': '2026-11-04T10:00:00Z'}
        with (self.sost / 'uchet.jsonl').open('a', encoding='utf-8') as fh:
            fh.write(json.dumps(line, ensure_ascii=False) + '\n')
        if zanyat:
            zd = self.sost / 'zamki' / REPO_ID / nnn / 'zanyat'
            zd.mkdir(parents=True, exist_ok=True)
            (zd / 'holder.json').write_text(
                json.dumps({'holder': holder, 'klass': klass, 'rol': rol,
                            'object': obj,
                            'startedAt': '2026-11-04T10:00:00Z'}) + '\n',
                encoding='utf-8')

    def ledg(self):
        rows = []
        for ln in (self.sost / 'uchet.jsonl').read_text(encoding='utf-8').splitlines():
            if ln.strip():
                rows.append(json.loads(ln))
        return rows

    def zanyat_holder(self, nnn):
        f = self.sost / 'zamki' / REPO_ID / nnn / 'zanyat' / 'holder.json'
        if not f.is_file():
            return None
        return json.loads(f.read_text(encoding='utf-8'))

    # ── двойник cgroup v2 ───────────────────────────────────────────────────
    def schetchiki(self, current, maks):
        (self.cg / 'memory.current').write_text('%d\n' % current, encoding='utf-8')
        (self.cg / 'memory.max').write_text(
            'max\n' if maks == 'max' else '%d\n' % maks, encoding='utf-8')

    def ochered_zapisi(self):
        och = self.sost / 'dopusk' / 'ochered'
        return sorted(p.name for p in och.glob('*')) if och.is_dir() else []

    def ochered_zapis(self, seq, zajavka, deadline_epoch, pid=999):
        och = self.sost / 'dopusk' / 'ochered'
        och.mkdir(parents=True, exist_ok=True)
        f = och / ('%010d-%s-1' % (seq, pid))
        f.write_text('%d\n%d\n%d\n' % (zajavka, deadline_epoch, pid), encoding='utf-8')
        return f

    # ── события и вызовы субъектов ──────────────────────────────────────────
    def sobytie(self, items, pid=None):
        p = self.root / ('e-%d.json' % int(time.time() * 1000 % 100000000))
        telo = {'tasks': items}
        if pid is not None:
            telo['pid'] = pid
        p.write_text(json.dumps(telo, ensure_ascii=False), encoding='utf-8')
        return str(p)

    def dopusk(self, dver, event, timeout=None):
        cmd = ['bash', str(dver), '--sudit', '--sostojanie', str(self.sost),
               '--cgroup', str(self.cg)]
        if timeout is not None:
            cmd += ['--timeout', str(timeout)]
        cmd.append(event)
        return run(cmd, timeout=timeout + 60 if timeout else 400)

    def sudit(self, dver, event):
        return run(['bash', str(dver), '--sudit', '--sostojanie', str(self.sost),
                    '--zhurnaly', str(self.zhurnaly), '--repo', str(self.repo),
                    event], timeout=120)

    def osvobodit(self, dver, nnn, holder):
        return run(['bash', str(dver), '--osvobodit', '--sostojanie', str(self.sost),
                    '--zhurnaly', str(self.zhurnaly), '--repo', str(self.repo),
                    nnn, holder], timeout=120)

    def uchet(self, dver):
        return run(['bash', str(dver), '--uchet', '--sostojanie', str(self.sost),
                    '--zhurnaly', str(self.zhurnaly), '--repo', str(self.repo)],
                   timeout=120)


def item(agent, name, stroki):
    return {'agent': agent, 'name': name, 'task': '\n'.join(stroki)}


# ── проверки ─────────────────────────────────────────────────────────────────
def k_rc(r, want, chto):
    if r.returncode != want:
        return '%s: rc %d ≠ %d; stderr=%s' % (chto, r.returncode, want,
                                              r.stderr.strip()[:160])
    return None


def k_prichina(r, imja, chto):
    if ('ОТКАЗ: %s:' % imja) not in r.stderr:
        return '%s: причины %s нет в stderr: %s' % (chto, imja, r.stderr.strip()[:160])
    return None


def k_stdout(r, pod, chto):
    if pod not in r.stdout:
        return '%s: в stdout нет %r (есть %r)' % (chto, pod, r.stdout[:160])
    return None


def k_ochered_pusta(mir, chto):
    zap = mir.ochered_zapisi()
    return None if not zap else '%s: очередь не пуста: %r' % (chto, zap[:4])


# ── клетки ───────────────────────────────────────────────────────────────────
def a01(mir, s):
    mir.schetchiki(2 * GIB, 8 * GIB)
    ev = mir.sobytie([item('architect', 'Arch155', ['SUBJECT=155'])], pid=4242)
    r = mir.dopusk(s['dopusk'], ev)
    return [k_rc(r, 0, 'rc'), k_stdout(r, 'DOPUSK: PUSCHEM gated=1', 'выход'),
            k_ochered_pusta(mir, 'очередь')]


def a02(mir, s):
    mir.schetchiki(7 * GIB, 8 * GIB)
    ev = mir.sobytie([item('architect', 'Arch155', ['SUBJECT=155'])])
    r = mir.dopusk(s['dopusk'], ev, timeout=2)
    return [k_rc(r, 1, 'rc'), k_prichina(r, 'OCHERED_TAJMAUT', 'причина'),
            k_ochered_pusta(mir, 'своя запись убрана')]


def a03(mir, s):
    mir.schetchiki(7 * GIB, 8 * GIB)
    ev = mir.sobytie([item('architect', 'Arch155', ['SUBJECT=155'])])
    import subprocess as sp
    p = sp.Popen(['bash', str(s['dopusk']), '--sudit', '--sostojanie', str(mir.sost),
                  '--cgroup', str(mir.cg), '--timeout', '12', ev],
                 stdout=sp.PIPE, stderr=sp.PIPE, text=True)
    time.sleep(1.0)
    (mir.cg / 'memory.current').write_text('%d\n' % (1 * GIB), encoding='utf-8')
    out, err = p.communicate(timeout=30)
    r = type('R', (), {'returncode': p.returncode, 'stdout': out, 'stderr': err})()
    return [k_rc(r, 0, 'rc'), k_stdout(r, 'DOPUSK: PUSCHEM', 'выход из очереди')]


def a04(mir, s):
    mir.schetchiki(int(2.5 * GIB), 8 * GIB)   # остаток 5.5G: своей хватает, голове нет
    mir.ochered_zapis(1, 6 * GIB, int(time.time()) + 3600)
    ev = mir.sobytie([item('architect', 'Arch155', ['SUBJECT=155'])])
    r = mir.dopusk(s['dopusk'], ev, timeout=2)
    return [k_rc(r, 1, 'rc'), k_prichina(r, 'OCHERED_TAJMAUT', 'младший ждёт головы')]


def a05(mir, s):
    mir.schetchiki(1 * GIB, 8 * GIB)
    mir.ochered_zapis(1, 6 * GIB, int(time.time()) - 60)   # истёкшая
    ev = mir.sobytie([item('architect', 'Arch155', ['SUBJECT=155'])])
    r = mir.dopusk(s['dopusk'], ev)
    return [k_rc(r, 0, 'rc'), k_stdout(r, 'DOPUSK: PUSCHEM', 'истёкшая не голодает'),
            k_ochered_pusta(mir, 'истёкшая собрана')]


def a06(mir, s):
    mir.schetchiki(2 * GIB, 'max')
    ev = mir.sobytie([item('architect', 'Arch155', ['SUBJECT=155'])])
    r = mir.dopusk(s['dopusk'], ev, timeout=2)
    return [k_rc(r, 0, 'rc'), k_stdout(r, 'DOPUSK: BEZ_POTOLKA', 'без потолка — пуск')]


def a07(mir, s):
    mir.schetchiki(2 * GIB, 8 * GIB)
    (mir.cg / 'memory.current').unlink()
    ev = mir.sobytie([item('architect', 'Arch155', ['SUBJECT=155'])])
    r = mir.dopusk(s['dopusk'], ev)
    return [k_rc(r, 2, 'rc — счётчик недоступен: fail-closed, не молчаливый пропуск')]


def a08(mir, s):
    mir.schetchiki(3 * GIB, 8 * GIB)   # остаток 5G < 2×заявки 8G
    ev = mir.sobytie([item('architect', 'Arch155A', ['SUBJECT=155']),
                      item('critic', 'Crit155', ['SUBJECT=155', 'OBJECT=' + 'a' * 40])])
    r = mir.dopusk(s['dopusk'], ev, timeout=2)
    return [k_rc(r, 1, 'rc — заявка на ПАКЕТ'), k_prichina(r, 'OCHERED_TAJMAUT', 'причина')]


def a09(mir, s):
    mir.schetchiki(7 * GIB, 8 * GIB)   # нехватка — но gated нет
    ev = mir.sobytie([item('scout', 'Scout', ['найти'])])
    r = mir.dopusk(s['dopusk'], ev)
    return [k_rc(r, 0, 'rc'), k_stdout(r, 'PROPUST: gated items нет', 'посторонний — пропуск'),
            k_ochered_pusta(mir, 'очередь')]


def a10(mir, s):
    mir.schetchiki(9 * GIB, 8 * GIB)   # current выше потолка — остаток зажат в 0
    ev = mir.sobytie([item('architect', 'Arch155', ['SUBJECT=155'])])
    r = mir.dopusk(s['dopusk'], ev, timeout=2)
    return [k_rc(r, 1, 'rc'), k_prichina(r, 'OCHERED_TAJMAUT', 'остаток 0')]


def _mir_rab(mir, holder='Arch155'):
    """мир предмета 155: контракт-обычный + пин-ветка + занятый замок holder'ом."""
    mir.kontrakt('155')
    wt, br, sha = mir.worktree('155')
    mir.start('155', holder, wt=wt, branch=br, obj=sha)
    return wt, br, sha


def b01(mir, s):
    wt, br, sha = _mir_rab(mir)
    mir.zhurnal('Arch155', vyshel=True)
    ev = mir.sobytie([item('implementer', 'Impl155',
                           ['SUBJECT=155', 'WORKTREE=' + wt, 'BRANCH=wip/155/impl'])])
    r = mir.sudit(s['zamok'], ev)
    rel = [x for x in mir.ledg() if x.get('t') == 'RELEASE' and x.get('prichina') == 'pogib']
    zan = mir.zanyat_holder('155')
    return [k_rc(r, 0, 'rc'),
            None if rel else 'учёт: нет RELEASE prichina=pogib',
            None if (zan and zan.get('holder') == 'Impl155') else
            'занятие: holder %r ≠ Impl155' % (zan or {}).get('holder')]


def b02(mir, s):
    _mir_rab(mir)
    mir.zhurnal('Arch155', vyshel=True)
    r = mir.osvobodit(s['zamok'], '155', 'Arch155')
    return [k_rc(r, 0, 'rc'), k_stdout(r, 'prichina=pogib', 'немедленное снятие'),
            None if mir.zanyat_holder('155') is None else 'занятие живо после снятия']


def b03(mir, s):
    _mir_rab(mir)
    mir.zhurnal('Arch155')                       # живой: свежий, без сдачи/выхода
    mir.zhurnal_roditelja('parent1', 'dispose')  # родитель вышел — НЕ доказательство
    ev = mir.sobytie([item('architect', 'Arch155b',
                           ['SUBJECT=155', 'WORKTREE=' + str(mir.root / 'wt155'),
                            'BRANCH=wip/155/avtor'])])
    r = mir.sudit(s['zamok'], ev)
    rel = [x for x in mir.ledg() if x.get('t') == 'RELEASE']
    return [k_rc(r, 1, 'rc'), k_prichina(r, 'RABOCHIJ_ZHIV', 'родительский dispose не снимает'),
            None if not rel else 'учёт: RELEASE появился (%r)' % rel[:1]]


def b04(mir, s):
    _mir_rab(mir)
    mir.zhurnal('Arch155', vozrast_min=10.5)     # молчит 10.5 мин < TTL 60
    mir.zhurnal_roditelja('parent1', 'sigterm')
    ev = mir.sobytie([item('architect', 'Arch155b',
                           ['SUBJECT=155', 'WORKTREE=' + str(mir.root / 'wt155'),
                            'BRANCH=wip/155/avtor'])])
    r = mir.sudit(s['zamok'], ev)
    return [k_rc(r, 1, 'rc'), k_prichina(r, 'RABOCHIJ_ZHIV', 'возраст не есть смерть')]


def b04b(mir, s):
    _mir_rab(mir)
    mir.zhurnal('Arch155', vozrast_min=70)       # тишина > TTL — ветка Е 140 жива
    ev = mir.sobytie([item('architect', 'Arch155b',
                           ['SUBJECT=155', 'WORKTREE=' + str(mir.root / 'wt155'),
                            'BRANCH=wip/155/avtor'])])
    r = mir.sudit(s['zamok'], ev)
    r2 = mir.osvobodit(s['zamok'], '155', 'Arch155')
    return [k_rc(r, 1, 'rc'), k_prichina(r, 'ZAMOK_BROSHEN', 'ветка Е 140 сохранена'),
            k_rc(r2, 0, 'ручное снятие живо'),
            k_stdout(r2, 'prichina=broshen', 'причина ручного снятия')]


def b05(mir, s):
    wt, br, sha = _mir_rab(mir)
    mir.zhurnal('Arch155', sdal=True, vyshel=True)   # сдал, потом вышел: yield первичен
    ev = mir.sobytie([item('critic', 'Crit155',
                           ['SUBJECT=155', 'OBJECT=' + sha])])
    r = mir.sudit(s['zamok'], ev)
    return [k_rc(r, 0, 'rc — автор сдал ДО смерти'),
            k_stdout(r, 'PUSCHEM Crit155', 'судья после сдачи')]


def b06(mir, s):
    wt, br, sha = _mir_rab(mir)
    mir.zhurnal('Arch155', vyshel=True)              # погиб БЕЗ сдачи
    ev = mir.sobytie([item('critic', 'Crit155',
                           ['SUBJECT=155', 'OBJECT=' + sha])])
    r = mir.sudit(s['zamok'], ev)
    return [k_rc(r, 1, 'rc'), k_prichina(r, 'AVTOR_ESHCHO_RABOTAET',
                                         'погибший автор не сдал — судьи нет')]

def b07(mir, s):
    _mir_rab(mir)
    mir.zhurnal('Arch155', dop_stroki=(
        '{"type":"custom","customType":"log","text":"сессия #3: Result=oom-kill rc=143"}',))
    ev = mir.sobytie([item('architect', 'Arch155b',
                           ['SUBJECT=155', 'WORKTREE=' + str(mir.root / 'wt155'),
                            'BRANCH=wip/155/avtor'])])
    r = mir.sudit(s['zamok'], ev)
    return [k_rc(r, 1, 'rc'), k_prichina(r, 'RABOCHIJ_ZHIV', 'давление памяти не снимает')]


def b08(mir, s):
    mir.kontrakt('155')
    wt, br, sha = mir.worktree('155')
    ev = mir.sobytie([item('architect', 'ArchIdent',
                           ['SUBJECT=155', 'WORKTREE=' + wt, 'BRANCH=' + br])],
                     pid=12345)
    r = mir.sudit(s['zamok'], ev)
    zan = mir.zanyat_holder('155') or {}
    st = [x for x in mir.ledg() if x.get('t') == 'START']
    prob = [k_rc(r, 0, 'rc')]
    if zan.get('sessionId') != 'ArchIdent':
        prob.append('holder.json sessionId %r ≠ ArchIdent' % zan.get('sessionId'))
    if zan.get('pid') != '12345':
        prob.append('holder.json pid %r ≠ 12345' % zan.get('pid'))
    if not st or st[-1].get('sessionId') != 'ArchIdent' or st[-1].get('pid') != '12345':
        prob.append('START не несёт sessionId/pid: %r' % (st[-1] if st else None))
    return prob


def b09(mir, s):
    _mir_rab(mir)
    mir.zhurnal('Arch155', vyshel=True)
    r = mir.uchet(s['zamok'])
    stroka = [l for l in r.stdout.splitlines()
              if l.startswith('UCHET\t') and '\t155\t' in l]
    if not stroka:
        return ['учёт: строки UCHET предмета 155 нет: %r' % r.stdout[:200]]
    if not stroka[0].endswith('\tpogib'):
        return ['учёт: состояние не pogib: %r' % stroka[0]]
    return []


def c01(mir, s):
    f = s['orch']
    if not f.is_file():
        return ['носитель orch-loop отсутствует: %s' % f]
    t = f.read_text(encoding='utf-8')
    return [] if '-p OOMPolicy=continue' in t else \
        ['нет литерала -p OOMPolicy=continue в orch-loop']


def c02(mir, s):
    f = s['orch']
    if not f.is_file():
        return ['носитель orch-loop отсутствует: %s' % f]
    t = f.read_text(encoding='utf-8')
    prob = []
    if '-p "MemoryMax=$MEM_MAX"' not in t:
        prob.append('потолок MemoryMax исчез из SCOPE')
    if '-p MemorySwapMax=0' not in t:
        prob.append('MemorySwapMax=0 исчез из SCOPE')
    return prob


KLETKI = [
    ('a01-dostatok-pusk', 'A', a01),
    ('a02-nekhvatka-ochered-tajmaut', 'A', a02),
    ('a03-svobodilos-v-ozhidanii', 'A', a03),
    ('a04-fifo-starshij-vperedi', 'A', a04),
    ('a05-istekshaya-ne-golodaet', 'A', a05),
    ('a06-bez-potolka-pusk', 'A', a06),
    ('a07-schetchiki-nedostupny', 'A', a07),
    ('a08-batch-zayavka', 'A', a08),
    ('a09-postoronnie-propusk', 'A', a09),
    ('a10-current-vyshe-potolka', 'A', a10),
    ('b01-pogib-avto-snyatie', 'B', b01),
    ('b02-pogib-osvobodit', 'B', b02),
    ('b03-roditel-dispose-ne-snimaet', 'B', b03),
    ('b04-vozrast-ne-smert', 'B', b04),
    ('b04b-broshen-vetka-e-140', 'B', b04b),
    ('b05-yield-do-vyhoda-sudya', 'B', b05),
    ('b06-pogibshij-avtor-sudya-net', 'B', b06),
    ('b07-oom-ne-put', 'B', b07),
    ('b08-sessionid-pid-v-zapisi', 'B', b08),
    ('b09-uchet-pogib', 'B', b09),
    ('c01-oompolicy-v-yunte', 'C', c01),
    ('c02-potolki-sohraneny', 'C', c02),
]

def subjekt(est):
    if est == 'model':
        return {'dopusk': MODEL_DOPUSK, 'zamok': MODEL_ZAMOK, 'orch': MODEL_ORCH}
    return {'dopusk': SUBJ_DOPUSK, 'zamok': SUBJ_ZAMOK, 'orch': SUBJ_ORCH}


def zagruzit_stab(put):
    spec = importlib.util.spec_from_file_location(put.stem, str(put))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def mir_subjekta(tmp, subj):
    """Материализовать субъекты в мир: копии носителей (исполнимые).

    Несуществующий носитель остаётся несуществующим путём — клетка его
    семейства уже отмечена SUBJECT_ABSENT в общем цикле; другие семейства
    этот путь не трогают.
    """
    root = Path(tmp)
    kopii = {}
    for k, imja in (('dopusk', 'subj-dopusk.sh'), ('zamok', 'subj-zamok.sh'),
                    ('orch', 'subj-orch-loop')):
        f = root / imja
        if subj[k].is_file():
            f.write_bytes(subj[k].read_bytes())
            f.chmod(0o755)
        kopii[k] = f
    return kopii


def primeni_stub(mod, tmp):
    baz = {'dopusk': MODEL_DOPUSK.read_text(encoding='utf-8'),
           'zamok': MODEL_ZAMOK.read_text(encoding='utf-8'),
           'orch': MODEL_ORCH.read_text(encoding='utf-8')}
    for semeja, staryj, novyj in mod.ZAMENA:
        if baz[semeja].count(staryj) != 1:
            raise RuntimeError('якорь не уникален (%d раз): %r' %
                               (baz[semeja].count(staryj), staryj[:70]))
        baz[semeja] = baz[semeja].replace(staryj, novyj)
    kopii = {}
    for k, imja in (('dopusk', 'subj-dopusk.sh'), ('zamok', 'subj-zamok.sh'),
                    ('orch', 'subj-orch-loop')):
        f = Path(tmp) / ('stab-%s' % imja)
        f.write_text(baz[k], encoding='utf-8')
        f.chmod(0o755)
        kopii[k] = f
    return kopii


# ── оракул: пины и source.json ───────────────────────────────────────────────
def nositeli_modeli():
    return {'model/dopusk_pamyati.sh': MODEL_DOPUSK.read_bytes(),
            'model/scripts/zamok_predmeta.sh': MODEL_ZAMOK.read_bytes(),
            'model/ops/server/user/orch-loop': MODEL_ORCH.read_bytes()}


def proverit_piny(nos, src):
    for imja, pin in src['nositeli'].items():
        if imja not in nos:
            raise RuntimeError('носитель не существует: %s' % imja)
        if sha256_bytes(nos[imja]) != pin:
            raise RuntimeError('sha256 носителя %s разошёлся' % imja)


def progon(subj, fn):
    tmp = tempfile.mkdtemp(prefix='dopusk155-')
    try:
        mir = Mir(tmp)
        kopii = mir_subjekta(tmp, subj)
        rez = fn(mir, kopii)
        if isinstance(rez, str):
            rez = [rez]
        return [p for p in rez if p]
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--model', action='store_true')
    ap.add_argument('--stabs', action='store_true')
    ap.add_argument('--oracle-tamper', action='store_true')
    a = ap.parse_args()

    for tool in ('bash', 'git', 'jq', 'flock'):
        if shutil.which(tool) is None:
            print('NOT_IMPLEMENTED: нет %s' % tool, file=sys.stderr)
            return 2
    for f in (MODEL_DOPUSK, MODEL_ZAMOK, MODEL_ORCH):
        if not f.is_file():
            print('SUBJECT_ABSENT: модели нет: %s' % f, file=sys.stderr)
            return 1
    src = json.loads((HERE / 'source.json').read_text(encoding='utf-8'))
    K = {imja: fn for imja, _blok, fn in KLETKI}

    try:
        nos = nositeli_modeli()
        proverit_piny(nos, src)
    except RuntimeError as e:
        print('ORACLE_TAMPERED: %s' % e)
        return 2

    if a.oracle_tamper:
        ulovleno = 0
        for put in nos:
            with tempfile.TemporaryDirectory(prefix='tamper-') as w:
                zaportit = dict(nos)
                bajty = bytearray(nos[put])
                bajty[-1] ^= 0xFF
                zaportit[put] = bytes(bajty)
                try:
                    proverit_piny(zaportit, src)
                except RuntimeError:
                    ulovleno += 1
        print('ORACLE_TAMPER_PROVERENO nositelej=%d' % ulovleno)
        return 0 if ulovleno == len(nos) else 2

    # сверка канона батареи (konstanty/kejsy/stab_vhod — единый источник)
    kon = src['konstanty']
    if (kon['zajavka_bajt'], kon['ochered_timeout_sec'], kon['ochered_poll_sec'],
            kon['yield_literal'], kon['exit_literal']) != (
            ZAJAVKA_BAJT, OCHERED_TIMEOUT_SEC, OCHERED_POLL_SEC,
            YIELD_LITERAL, EXIT_LITERAL):
        print('ORACLE_TAMPERED: константы source.json != канону батареи')
        return 2
    if set(src['kejsy']) != set(K):
        print('ORACLE_TAMPERED: список kejsy != клеткам батареи')
        return 2
    staby_na_diske = sorted(p.stem for p in STABS.glob('*.py')) if STABS.is_dir() else []
    if set(src.get('stab_vhod', {})) != set(staby_na_diske):
        print('ORACLE_TAMPERED: stab_vhod != стабам на диске')
        return 2
    for stab, vhody in src['stab_vhod'].items():
        for v in vhody:
            if v not in K:
                print('ORACLE_TAMPERED: стаб %s ведёт в несуществующую клетку %s' % (stab, v))
                return 2

    est = 'model' if (a.model or a.stabs) else 'repo'
    subj = subjekt(est)

    krasnye, vsego = [], 0
    for imja, blok, fn in KLETKI:
        vsego += 1
        # отсутствие носителя — красная клетка поимённо (зелень без субъекта
        # невозможна); B/C судят существующие носители дерева.
        nositel = {'A': subj['dopusk'], 'B': subj['zamok'], 'C': subj['orch']}[blok]
        if not nositel.is_file():
            krasnye.append('%s: SUBJECT_ABSENT (%s)' % (imja, nositel))
            print('KLETKA %s KRASNO: SUBJECT_ABSENT (%s)' % (imja, nositel))
            continue
        try:
            problems = progon(subj, fn)
        except Exception as exc:                     # noqa: BLE001 — клетка честно красна
            problems = ['ИСКЛЮЧЕНИЕ: %r' % exc]
        if problems:
            krasnye.append('%s: %s' % (imja, '; '.join(problems)))
            print('KLETKA %s KRASNO: %s' % (imja, '; '.join(problems)))
        else:
            print('KLETKA %s OK' % imja)

    svjazi = 0
    zhivye = []
    if a.stabs:
        if krasnye:
            print('KRASNO: клеток %d, красных %d; стабы не гонялись' % (vsego, len(krasnye)))
            return 1
        for imja_staba in sorted(src['stab_vhod']):
            mod = zagruzit_stab(STABS / ('%s.py' % imja_staba))
            pojmano = 0
            for kletka_imja in src['stab_vhod'][imja_staba]:
                fn = K[kletka_imja]
                with tempfile.TemporaryDirectory(prefix='stab-') as w:
                    s = primeni_stub(mod, w)
                    try:
                        problems = progon(s, fn)
                    except Exception as exc:         # noqa: BLE001
                        print('ORACLE_TAMPERED: стаб %s упал несемантически: %r' %
                              (imja_staba, exc))
                        return 2
                svjazi += 1
                if not problems:
                    zhivye.append('%s на %s' % (imja_staba, kletka_imja))
                else:
                    pojmano += 1
            print('STAB %s: kletok %d, pojmannyh %d' %
                  (imja_staba, len(src['stab_vhod'][imja_staba]), pojmano))
        if zhivye:
            print('STAB_ZHIV: %s' % '; '.join(zhivye))
            return 1
        print('SUBJEKT_SVJAZI %d, zhivyh 0' % svjazi)

    if krasnye:
        print('KRASNO: клеток %d, красных %d' % (vsego, len(krasnye)))
        return 1
    print('ZELENO: клеток %d, zelenyh %d' % (vsego, vsego))
    return 0


if __name__ == '__main__':
    sys.exit(main())
