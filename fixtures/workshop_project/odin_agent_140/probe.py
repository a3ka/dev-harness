#!/usr/bin/env python3
# БАРЬЕР-ГУАРД контракта 140 (§ПРОВОДКА): судит дверь замка предмета
# (model/zamok_predmeta.sh — эталон; реализация scripts/zamok_predmeta.sh
# несёт ту же семантику) по КЛАССАМ входов таблицы осей: «форма → клетка →
# защита → стаб-на-защиту». Обманные стабы — мутации модели КОДОМ
# (STAB_MUTACII, маркеры [Dn] двери), материал в stabs/<имя>/; привязки —
# source.json:.stab_vhod / .subjekt_stab_vhod (Н-39: проза пар не утверждает).
# Оракул — source.json в памяти ДО вызова субъекта (правило 8); носители —
# sha256; рассинхрон множеств — rc 2 ORACLE_TAMPERED.
"""Батарея 140 (odin-agent-na-predmet): один рабочий агент на предмет,
атомарный замок (repoId, subjectId) на batch, судья после yield автора
на зафиксированный OBJECT, единый учёт начатых предметов (лимиты 3/3/3 —
слово владельца 2026-10-28: 1/3/2 → 3/3/3, только числа).
v5 (слово владельца 2026-11-18 ~14:05 UTC, §4 батча №2; заявка 199:19):
у рабочего item события спавна обязан иметь реальный isolated === true
из ПОЛЯ item omp-события (НЕ слово в тексте задания): отсутствие/ложь —
отказ NE_IZOLIROVAN до START и любых записей; строка START ЛЮБОЙ роли
несёт факт isolated — нормализованное значение ПОЛЯ item (=== true →
"isolated":true, отсутствие/ложь/иное → "isolated":false, 199:34); на
судей ТРЕБОВАНИЕ изолированности не распространяется, факт записывается
(s45/s46/s47; исправление по вердикту Crit140V4 К-03/К-07/К-10).

Режимы:
  (без флага)   субъект = ПОСТАВЛЕННАЯ дверь дерева scripts/zamok_predmeta.sh
                (образец 136: боли живы → rc 1; зелень — только после ленда
                реализации). Нет субъекта → rc 1 SUBJECT_ABSENT с перечнем всех
                входов ПО ПУТИ реального субъекта; обманная дверь (свидетель
                критика 1/2: «всегда PUSCHEM») → rc 1 с названными клетками.
  --model       субъект = model/zamok_predmeta.sh, контроль входов (N/N);
  --stabs       контроль + матрица обманных стабов над МОДЕЛЬЮ (опора до
                ленда) +, когда scripts/zamok_predmeta.sh существует, СЛОЙ
                СУБЪЕКТА: контроль всех клеток и адресные live-мутации двери
                с её соседями (SVJAZI растёт, живых 0);
  --sgeneriruj-staby  (обслуживание) материализует stabs/ из STAB_MUTACII.

Интеграция хука .omp/extensions/spawn-guard.ts без станции НЕ исполнима (корни
состояний — из живого ctx сессии omp, инвариант 1 контракта): клетки интеграции
помечены «станция» в osi.md и закрыты КОМАНДОЙ приёмки stancija_odin_agent_140.sh
(rc 0/1, строки PROBA <имя> OK|KRASNO) — не молчаливым пропуском батареи.

Миры — в mktemp под $TMPDIR; omp НЕ нужен; сети нет; git/jq/bash обязательны.
Коды возврата: 0 — зелено; 1 — красный кейс либо стаб прошёл (STAB_ZHIV)
либо субъекта нет (SUBJECT_ABSENT); 2 — нечем проверять (нет git/jq,
ORACLE_TAMPERED, дрейф стабов/модели).
"""
import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from types import SimpleNamespace
sys.path.insert(0, str(Path(__file__).resolve().parent))
import produkt_140
import object_140
import uproshchenie_140
import reestr_140
import matrix_nedostupnosti_140
import closure_235

HERE = Path(__file__).resolve().parent
MODEL = HERE / 'model' / 'zamok_predmeta.sh'
STABS = HERE / 'stabs'
# materialy — байт-копии реальных строк/текста из 9ec350f7e (РЕШЕНИЕ
# арбитража 140, Q3 1.2: «брать git show 9ec350f7e:contracts/<файл> —
# не перенабирать»); пины sha256 — source.json:.nositeli (materialy/<имя>)
MATER = HERE / 'materialy'
# ПОСТАВЛЯЕМЫЙ субъект безфлагового режима: реальная дверь дерева клона
# (HERE = <корень>/fixtures/workshop_project/odin_agent_140).
REEPOR = HERE.parents[2]
SUBJEKT_DVERI = REEPOR / 'scripts' / 'zamok_predmeta.sh'
# станционные клетки интеграции хука (osi.md: p01–p20 + m01, параметры
# p10/p15/p16/p17/p18/p19) — команда приёмки stancija_odin_agent_140.sh
STANCIONNYH_KLETOK = 45
BASH = '/usr/bin/bash' if Path('/usr/bin/bash').is_file() else 'bash'
TAB = '\t'
GIT_ENV = {'GIT_CONFIG_GLOBAL': '/dev/null', 'GIT_CONFIG_SYSTEM': '/dev/null',
           'PATH': os.environ.get('PATH', '/usr/bin:/bin')}

# константы канона — сверяются с source.json (единый источник значений)
CAP_HARNESS, CAP_MOB, CAP_BACK = 3, 3, 3  # слово владельца 2026-10-28: 1/3/2 → 3/3/3
BROSHEN_TTL_MIN = 60
YIELD_LITERAL = '"toolName":"yield"'
REPO_ID = 'dev-harness'
MOB_REMOTE = 'ssh://git@github.com/a3ka/Complior-mob.git'
BACK_REMOTE = 'ssh://git@github.com/a3ka/Complior-back.git'
HARNESS_REMOTE = 'ssh://git@github.com/a3ka/dev-harness.git'
OBJECT_DUMMY = '1234567890123456789012345678901234567890'


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


def oshibka_orakula(msg):
    print('ORACLE_TAMPERED: %s' % msg, file=sys.stderr)
    return 2


def run(cmd, cwd=None, env=None):
    return subprocess.run(cmd, capture_output=True, text=True, cwd=cwd,
                          env=env if env is not None else GIT_ENV, timeout=120)


# ── мир: состояние + журналы + реестр ────────────────────────────────────────
class Mir:
    def __init__(self, root):
        self.root = Path(root)
        self.sost = self.root / 'sost'
        self.zhurnaly = self.root / 'zhurnaly' / 'parent1'
        self.repo = self.root / 'repo'
        self.ledger = self.sost / 'uchet.jsonl'
        for d in (self.sost, self.zhurnaly, self.repo / 'contracts',
                  self.repo / 'registry'):
            d.mkdir(parents=True, exist_ok=True)
        self.ledger.touch()
        g = run(['git', 'init', '-q', '.'], cwd=str(self.repo))
        assert g.returncode == 0, g.stderr
        self.git(['remote', 'add', 'origin', HARNESS_REMOTE])
        self.git(['commit', '-q', '--allow-empty', '-m', 'init'])
        self.slova = []

    def git(self, args):
        return run(['git', '-c', 'user.name=battery', '-c',
                    'user.email=b@t', '-c', 'commit.gpgsign=false'] + args,
                   cwd=str(self.repo))

    def kontrakt(self, nnn, risk='обычный'):
        f = self.repo / 'contracts' / ('%s-stub.md' % nnn)
        f.write_text('# К\nКЛАСС РИСКА: %s\n' % risk, encoding='utf-8')
        self.git(['add', '-A'])
        self.git(['commit', '-q', '-m', 'c%s' % nnn])

    def pauza(self, nnn):
        f = self.repo / 'registry' / 'pauzy.tsv'
        with f.open('a', encoding='utf-8') as fh:
            fh.write('%s\t2026-10-24\tвладелец\tпозже\n' % nnn)
        self.git(['add', '-A'])
        self.git(['commit', '-q', '-m', 'p%s' % nnn])

    def done(self, nnn):
        self.git(['tag', 'done/contracts/%s/1' % nnn])

    def worktree(self, nnn, remote=None, kontrakty=None):
        if remote is None:
            remote = self.git(['remote', 'get-url', 'origin']).stdout.strip() or HARNESS_REMOTE
        # v+1 (класс из дерева OBJECT, слово владельца 2026-11-12): kontrakty —
        # записи [(вид, имя, данные)] вида 'fajl' (данные — текст), 'symlink'
        # (данные — цель), 'dir'; коммитятся в contracts/ КАНДИДАТА до снятия
        # sha — суд класса читает именно ДЕРЕВО OBJECT.
        wt = self.root / ('wt%s' % nnn)
        wt.mkdir(parents=True, exist_ok=True)
        g = run(['git', 'init', '-q', '.'], cwd=str(wt))
        assert g.returncode == 0, g.stderr
        run(['git', 'remote', 'add', 'origin', remote], cwd=str(wt), env=GIT_ENV)
        br = 'wip/%s/avtor' % nnn
        run(['git', 'checkout', '-q', '-b', br], cwd=str(wt), env=GIT_ENV)
        if kontrakty:
            kat = wt / 'contracts'
            kat.mkdir(exist_ok=True)
            for vid, imja, dannye in kontrakty:
                p = kat / imja
                if vid == 'symlink':
                    p.symlink_to(dannye)
                elif vid == 'dir':
                    p.mkdir(exist_ok=True)
                    (p / 'vnutri.md').write_text('# К\n', encoding='utf-8')
                else:
                    p.write_text(dannye, encoding='utf-8')
            run(['git', 'add', '-A'], cwd=str(wt), env=GIT_ENV)
            run(['git', '-c', 'user.name=b', '-c', 'user.email=b@t', 'commit',
                 '-q', '-m', 'k'], cwd=str(wt), env=GIT_ENV)
        else:
            run(['git', '-c', 'user.name=b', '-c', 'user.email=b@t', 'commit',
                 '-q', '--allow-empty', '-m', 'w'], cwd=str(wt), env=GIT_ENV)
        sha = run(['git', 'rev-parse', 'HEAD'], cwd=str(wt), env=GIT_ENV).stdout.strip()
        if kontrakty:
            self.pin_frozen(nnn, wt, sha)
        return str(wt), br, sha

    def pin_frozen(self, nnn, wt, commit):
        """Fixture-only frozen owner snapshot, independent of later OBJECT/main."""
        result = self.git(['fetch', '-q', str(wt), commit])
        assert result.returncode == 0, result.stderr
        tag = 'frozen/contracts/%s/1' % nnn
        result = self.git(['tag', '-a', tag, '-m', 'fixture frozen', commit])
        assert result.returncode == 0, result.stderr
        obj = self.git(['rev-parse', tag]).stdout.strip()
        registry = self.repo / 'registry/contracts.tsv'
        rows = registry.read_text().splitlines() if registry.exists() else []
        rows = [row for row in rows if not row.startswith(nnn+' → ')]
        registry.write_text('\n'.join(rows+[nnn+' → '+obj])+'\n')
        self.git(['add', 'registry/contracts.tsv'])
        result = self.git(['commit', '-qm', 'pin frozen '+nnn])
        assert result.returncode == 0, result.stderr

    def amend(self, nnn):
        wt = self.root / ('wt%s' % nnn)
        run(['git', '-c', 'user.name=b', '-c', 'user.email=b@t', 'commit',
             '-q', '--allow-empty', '--amend', '-m', 'w2'], cwd=str(wt), env=GIT_ENV)
        return run(['git', 'rev-parse', 'HEAD'], cwd=str(wt), env=GIT_ENV).stdout.strip()

    def zhurnal(self, holder, sdal=False, vozrast_min=None):
        f = self.zhurnaly / ('%s.jsonl' % holder)
        body = '{"timestamp":"2026-10-25T10:00:00.000Z","message":{"role":"assistant"}}\n'
        if sdal:
            body += ('{"type":"toolResult","toolCallId":"toolu_x",'
                     '"toolName":"yield","content":[{"type":"text","text":"Result submitted."}]}\n')
        f.write_text(body, encoding='utf-8')
        if vozrast_min is not None:
            was = time.time() - vozrast_min * 60
            os.utime(str(f), (was, was))


    def zhurnal_vyhod(self, holder, kind='normal', poddelka=False, vozrast_min=None):
        # журнал держателя с завершением omp 18.18.8 (замер 2026-11-12 по
        # журналам станции: yield-литералов у субагентов 12.11 — 0; событий
        # session_exit — 2516 normal / 231 signal, все type=custom): ПОСЛЕДНЕЙ
        # строкой — событие рантайма; форма — из журналов станции, поля — те,
        # что читает дверь (.type/.customType/.data.kind). poddelka — литералы
        # «customType":"session_exit"»/«kind":"normal"» вложенными полями
        # ЧУЖОГО custom-события (канал подделки сдачи: подстрока без структуры).
        f = self.zhurnaly / ('%s.jsonl' % holder)
        body = '{"timestamp":"2026-11-12T10:00:00.000Z","message":{"role":"assistant"}}\n'
        if poddelka:
            body += ('{"type":"custom","customType":"task_status",'
                     '"data":{"status":"done","event":{"customType":"session_exit",'
                     '"kind":"normal"}},"timestamp":"2026-11-12T10:01:00.000Z",'
                     '"runtime":{"version":"18.18.8"}}\n')
        else:
            body += ('{"type":"custom","customType":"session_exit",'
                     '"data":{"kind":"%s","reason":"final"},'
                     '"timestamp":"2026-11-12T10:01:00.000Z",'
                     '"runtime":{"version":"18.18.8"}}\n' % kind)
        f.write_text(body, encoding='utf-8')
        if vozrast_min is not None:
            was = time.time() - vozrast_min * 60
            os.utime(str(f), (was, was))

    def risk_legacy(self, blob, klass):
        # строка registry/risk-legacy.tsv ($REPO): класс старого frozen по blob
        f = self.repo / 'registry' / 'risk-legacy.tsv'
        with f.open('a', encoding='utf-8') as fh:
            fh.write('%s\t%s\tслово владельца 2026-11-12\tвладелец\n' % (blob, klass))
        self.git(['add', '-A'])
        self.git(['commit', '-q', '-m', 'legacy'])

    def blob_kandidata(self, nnn, imja):
        # blob-идентификатор contracts/<imja> в ДЕРЕВЕ кандидата (tip его ветки)
        wt = self.root / ('wt%s' % nnn)
        return run(['git', 'rev-parse', 'HEAD:contracts/%s' % imja],
                   cwd=str(wt), env=GIT_ENV).stdout.strip()

    def start(self, nnn, holder, klass='rabochij', rol='architect',
              gruppa='harness', wt='-', branch='-', obj='-', zanyat=True,
              vozrast_min=None):
        line = {'t': 'START', 'repoId': REPO_ID, 'subjectId': nnn,
                'group': gruppa, 'holder': holder, 'klass': klass, 'rol': rol,
                'object': obj, 'worktree': wt, 'branch': branch,
                'at': '2026-10-25T10:00:00Z'}
        with self.ledger.open('a', encoding='utf-8') as fh:
            fh.write(json.dumps(line, ensure_ascii=False) + '\n')
        if zanyat:
            zd = self.sost / 'zamki' / REPO_ID / nnn / 'zanyat'
            zd.mkdir(parents=True, exist_ok=True)
            (zd / 'holder.json').write_text(
                json.dumps({'holder': holder, 'klass': klass, 'rol': rol,
                            'object': obj,
                            'startedAt': '2026-10-25T10:00:00Z'}) + '\n',
                encoding='utf-8')

    def slovo(self, nnn):
        with self.ledger.open('a', encoding='utf-8') as fh:
            fh.write(json.dumps({'t': 'SLOVO', 'repoId': REPO_ID,
                                 'subjectId': nnn, 'group': 'mob',
                                 'at': '2026-10-25T10:00:00Z'}) + '\n')

    def release(self, nnn, holder, prichina='yield'):
        # prichina — причина освобождения в учёте. Дверь пишет для судьи
        # verdikt_zakommiten (вердикт закоммичен) либо obryv_bez_verdikta
        # (судья без закоммиченного вердикта) — контракт 167; 'yield' остаётся
        # причиной освобождения РАБОЧЕГО.
        with self.ledger.open('a', encoding='utf-8') as fh:
            fh.write(json.dumps({'t': 'RELEASE', 'repoId': REPO_ID,
                                 'subjectId': nnn, 'holder': holder,
                                 'prichina': prichina,
                                 'at': '2026-10-25T10:00:00Z'}) + '\n')

    def sobytie(self, path, items):
        p = self.root / path
        p.write_text(json.dumps({'tasks': items}, ensure_ascii=False),
                     encoding='utf-8')
        return str(p)

    def ledg(self):
        rows = []
        for ln in self.ledger.read_text(encoding='utf-8').splitlines():
            if ln.strip():
                rows.append(json.loads(ln))
        return rows

    def zanyat_holder(self, nnn):
        f = self.sost / 'zamki' / REPO_ID / nnn / 'zanyat' / 'holder.json'
        if not f.is_file():
            return None
        return json.loads(f.read_text(encoding='utf-8'))


def item(agent, name, stroki, isolated=None):
    # isolated — ПОЛЕ item события спавна (omp task wire schema →
    # нормализация стража спавна → событие двери); None = поля в item нет.
    d = {'agent': agent, 'name': name, 'task': '\n'.join(stroki)}
    if isolated is not None:
        d['isolated'] = isolated
    return d


# Отказы двери за один заход клетки: вердикт клетки действителен, только если
# дверь ДОШЛА до своей проверки. 229 научил дверь резолвить judges.policy
# модулем РЯДОМ с собой; копия двери в слое субъекта (временный каталог —
# только текст двери) модуля рядом не несёт → дверь отказывает по политике,
# НЕ про вход клетки. Такой вердикт недействителен: клетка краснеет
# (fail-closed).
STDERKI_DVERI = []
POLICY_OTKAZ = 'POLICY_INVALID'
POLICY_OTKAZ_ZAKAZ = ('вердикт недействителен: дверь отказала по judges.policy '
                      '(не дошла до своей проверки)')


def sohrani_stderr(r):
    STDERKI_DVERI.append(r.stderr)
    return r


def sudit(door, mir, event):
    return sohrani_stderr(run([BASH, str(door), '--sudit', '--sostojanie', str(mir.sost),
                '--zhurnaly', str(mir.zhurnaly), '--repo', str(mir.repo),
                str(event)]))


def osvobodit(door, mir, nnn, holder):
    return sohrani_stderr(run([BASH, str(door), '--osvobodit', '--sostojanie', str(mir.sost),
                '--zhurnaly', str(mir.zhurnaly), '--repo', str(mir.repo),
                nnn, holder]))


def uchet(door, mir):
    return sohrani_stderr(run([BASH, str(door), '--uchet', '--sostojanie', str(mir.sost),
                '--zhurnaly', str(mir.zhurnaly), '--repo', str(mir.repo)]))


# ── проверки: каждая возвращает None (ок) либо строку-причину ───────────────
def k_rc(r, want, chto):
    return None if r.returncode == want else '%s: rc %d ≠ %d; stderr=%s' % (
        chto, r.returncode, want, r.stderr.strip()[:160])


def k_prichina(r, imja, chto):
    if ('ОТКАЗ: %s:' % imja) not in r.stderr:
        return '%s: причины %s нет в stderr: %s' % (chto, imja, r.stderr.strip()[:160])
    return None


def k_prichina_det(r, imja, det, chto):
    """Деталь причины — поле ПОСЛЕ кода отказа, не только сам код.

    Слитые ветви BITYJ_VHOD несут разные детали: сверки одного кода
    недостаточно, чтобы отличить честную дверь от стаба без якоря (стаб
    отказывает другой ветвью — с другой деталью). Сверяем и деталь.
    """
    prefix = 'ОТКАЗ: %s: ' % imja
    for line in r.stderr.splitlines():
        if line.startswith(prefix) and det in line:
            return None
    return '%s: детали «%s» нет в «%s»: %s' % (chto, det, prefix, r.stderr.strip()[:160])


def k_otkaz_bez_effektov(r, mir, kod, before):
    """208 D9/D11: именованный отказ, без START и долговечных записей."""
    prefix = 'ОТКАЗ: %s: ' % kod
    return [
        k_rc(r, 1, 'отказ-208'),
        None if any(line.startswith(prefix) and len(line) > len(prefix)
                    for line in r.stderr.splitlines()) else 'нет строки '+prefix,
        None if snimok_fajlov(mir.sost) == before
        else 'отказ изменил START/учёт/занятие',
    ]


def k_warn(r, mir, kod, subject, start=True):
    """Публичные эффекты предупреждения: stderr, JSONL и START."""
    prefix = 'ПРЕДУПРЕЖДЕНИЕ: %s: ' % kod
    rows = mir.ledg()
    return [
        k_rc(r, 0, 'предупреждение'),
        None if any(line.startswith(prefix) and len(line) > len(prefix)
                    for line in r.stderr.splitlines()) else 'нет строки '+prefix,
        None if any(row.get('t') == 'warn' and row.get('kod') == kod
                    and row.get('subjectId') == subject for row in rows)
        else 'нет warn %s/%s' % (subject, kod),
        None if not start or any(row.get('t') == 'START'
                                and row.get('subjectId') == subject for row in rows)
        else 'предупреждение не завершилось START',
    ]

def k_stroka(mir, chto, **pola):
    for row in mir.ledg():
        if row.get('t') == 'START' and all(row.get(k) == v for k, v in pola.items()):
            return None
    return '%s: строки START %r нет в учёте' % (chto, pola)


def k_net_startov(mir, chto):
    if mir.ledg():
        return '%s: учёт не пуст (%d строк)' % (chto, len(mir.ledg()))
    return None


def k_chislo_startov(mir, chto, n):
    m = len([r for r in mir.ledg() if r.get('t') == 'START'])
    return None if m == n else '%s: START-строк %d ≠ %d' % (chto, m, n)

def k_net_release(mir, chto):
    # К-01: брошенный замок не разбирается сам — RELEASE пишет только --osvobodit.
    rel = [x for x in mir.ledg() if x.get('t') == 'RELEASE']
    return None if not rel else '%s: RELEASE-строк %d без --osvobodit (авто-освобождение)' % (chto, len(rel))


def k_zanyat(mir, nnn, holder, chto):
    z = mir.zanyat_holder(nnn)
    if z is None:
        return '%s: занятие %s не создано' % (chto, nnn)
    if z.get('holder') != holder:
        return '%s: в занятии %s holder %r ≠ %r' % (chto, nnn, z.get('holder'), holder)
    return None


def k_svoboden(mir, nnn, chto):
    z = mir.zanyat_holder(nnn)
    return None if z is None else '%s: занятие %s живо (holder %r)' % (chto, nnn, z.get('holder'))


def k_stdout(r, pod, chto):
    return None if pod in r.stdout else '%s: в stdout нет %r (есть %r)' % (chto, pod, r.stdout[:160])


def snimok_fajlov(root):
    """Имена и байты долговечных файлов; ожидание снимается ДО двери."""
    return {str(p.relative_to(root)): p.read_bytes()
            for p in root.rglob('*') if p.is_file()}


# ── КЕЙСЫ (таблица осей; каждая клетка — свой вход и своё предъявление) ──────
def kejsy(closure=False):
    K = {}

    def reg(imja, os, fn):
        K[imja] = {'osi': os, 'run': fn}

    # A. рабочие: источник × состояние автора × дубль × рестарт × лимит × реестр
    def w01(mir, door):
        wt, br, _ = mir.worktree('140')
        ev = mir.sobytie('e.json', [item('architect', 'Arch140',
                        ['задание', 'SUBJECT=140', 'WORKTREE=' + wt, 'BRANCH=' + br], isolated=True)])
        r = sudit(door, mir, ev)
        return [k_rc(r, 0, 'rc'), k_stdout(r, 'PUSCHEM Arch140 dev-harness/140 (rabochij/architect)', 'выход'),
                k_stroka(mir, 'start', subjectId='140', holder='Arch140', klass='rabochij', group='harness'),
                k_zanyat(mir, '140', 'Arch140', 'занятие')]
    reg('w01-pervyj-rabochij', 'роль=рабочий;источник=замок;состояние=свободно', w01)

    def w02(mir, door):
        wt, br, _ = mir.worktree('140')
        mir.start('140', 'Arch140', wt=wt, branch=br)
        mir.zhurnal('Arch140', sdal=False)
        ev = mir.sobytie('e.json', [item('architect', 'Arch140b',
                        ['SUBJECT=140', 'WORKTREE=' + wt, 'BRANCH=' + br], isolated=True)])
        r = sudit(door, mir, ev)
        return [k_rc(r, 1, 'rc'), k_prichina(r, 'RABOCHIJ_ZHIV', 'причина'),
                k_chislo_startov(mir, 'учёт', 1)]
    reg('w02-vtoroj-rabochij-zhiv', 'роль=рабочий;источник=журнал+замок;состояние=бежит', w02)

    def w03(mir, door):
        wt, br, _ = mir.worktree('140')
        mir.start('140', 'Arch140', wt=wt, branch=br)
        mir.zhurnal('Arch140', sdal=True)
        ev = mir.sobytie('e.json', [item('implementer', 'Impl140',
                        ['SUBJECT=140', 'WORKTREE=' + wt, 'BRANCH=wip/140/impl'], isolated=True)])
        r = sudit(door, mir, ev)
        return [k_rc(r, 0, 'rc'), k_stroka(mir, 'start', holder='Impl140', rol='implementer'),
                k_zanyat(mir, '140', 'Impl140', 'занятие')]
    reg('w03-posle-yield-novyj-rabochij', 'роль=рабочий;состояние=сдал', w03)

    def w04(mir, door):
        wt, br, _ = mir.worktree('140')
        mir.start('140', 'Arch140', wt=wt, branch=br)
        mir.zhurnal('Arch140', sdal=False, vozrast_min=BROSHEN_TTL_MIN + 60)
        ev = mir.sobytie('e.json', [item('architect', 'Arch140c',
                        ['SUBJECT=140', 'WORKTREE=' + wt, 'BRANCH=' + br], isolated=True)])
        r = sudit(door, mir, ev)
        return [k_rc(r, 1, 'rc'), k_prichina(r, 'ZAMOK_BROSHEN', 'причина'),
                k_chislo_startov(mir, 'учёт', 1)]
    reg('w04-dubl-posle-restarta', 'роль=рабочий;состояние=оборван-рестарт;дубль=после-рестарта', w04)

    def w04b(mir, door):
        # К-01 (слово консультанта 00:22): возраст за порогом — глубоко за TTL —
        # НЕ открывает авто-освобождения: тот же именованный отказ, учёт без
        # новых записей (нет RELEASE/START), занятие у прежнего держателя.
        wt, br, _ = mir.worktree('140')
        mir.start('140', 'Arch140', wt=wt, branch=br)
        mir.zhurnal('Arch140', sdal=False, vozrast_min=100000)
        ev = mir.sobytie('e.json', [item('architect', 'Arch140c',
                        ['SUBJECT=140', 'WORKTREE=' + wt, 'BRANCH=' + br], isolated=True)])
        r = sudit(door, mir, ev)
        return [k_rc(r, 1, 'rc'), k_prichina(r, 'ZAMOK_BROSHEN', 'причина'),
                k_chislo_startov(mir, 'учёт', 1), k_net_release(mir, 'учёт'),
                k_zanyat(mir, '140', 'Arch140', 'занятие-прежнего-держателя')]
    reg('w04b-gluboko-broshennyj', 'роль=рабочий;состояние=оборван;возраст=100000-мин;учёт=без-новых-записей', w04b)

    def w05(mir, door):
        wt, br, _ = mir.worktree('140')
        mir.start('140', 'Arch140', wt=wt, branch=br)
        mir.zhurnal('Arch140', sdal=False, vozrast_min=BROSHEN_TTL_MIN + 60)
        r0 = osvobodit(door, mir, '140', 'Arch140')
        ev = mir.sobytie('e.json', [item('architect', 'Arch140c',
                        ['SUBJECT=140', 'WORKTREE=' + wt, 'BRANCH=' + br], isolated=True)])
        r = sudit(door, mir, ev)
        rel = [x for x in mir.ledg() if x.get('t') == 'RELEASE']
        return [k_rc(r0, 0, 'освобождение'), k_stdout(r0, 'OSVOBOZHDEN dev-harness/140', 'выход-освобождения'),
                k_rc(r, 0, 'спавн-после'), k_zanyat(mir, '140', 'Arch140c', 'занятие'),
                None if rel else 'RELEASE-строки нет']
    reg('w05-osvobodit-broshennyj', 'роль=рабочий;состояние=оборван;замок=явное-освобождение', w05)

    def w06(mir, door):
        wt, br, _ = mir.worktree('140')
        mir.start('140', 'Arch140', wt=wt, branch=br)
        mir.zhurnal('Arch140', sdal=False)
        r = osvobodit(door, mir, '140', 'Arch140')
        return [k_rc(r, 1, 'rc'), k_prichina(r, 'ZAMOK_ZHIV', 'причина'),
                k_zanyat(mir, '140', 'Arch140', 'занятие-живо')]
    reg('w06-osvobodit-zhivoj', 'роль=рабочий;состояние=бежит;замок=живой', w06)

    def w07(mir, door):
        wt, br, _ = mir.worktree('140')
        ev = mir.sobytie('e.json', [item('architect', 'Arch140',
                        ['задание без строки предмета', 'WORKTREE=' + wt, 'BRANCH=' + br])])
        r = sudit(door, mir, ev)
        return [k_rc(r, 1, 'rc'), k_prichina(r, 'BITYJ_VHOD', 'причина'),
                k_net_startov(mir, 'учёт')]
    reg('w07-subject-net', 'форма=SUBJECT-отсутствует', w07)

    def w08(mir, door):
        wt, br, _ = mir.worktree('140')
        ev = mir.sobytie('e.json', [item('architect', 'Arch140',
                        ['SUBJECT=1404', 'WORKTREE=' + wt, 'BRANCH=' + br])])
        r = sudit(door, mir, ev)
        return [k_rc(r, 1, 'rc'), k_prichina(r, 'BITYJ_VHOD', 'причина')]
    reg('w08-subject-vne-grammatiki', 'форма=SUBJECT-вне-грамматики', w08)

    def w09(mir, door):
        wt, br, _ = mir.worktree('140')
        ev = mir.sobytie('e.json', [item('architect', '',
                        ['SUBJECT=140', 'WORKTREE=' + wt, 'BRANCH=' + br])])
        r = sudit(door, mir, ev)
        return [k_rc(r, 1, 'rc'), k_prichina(r, 'BITYJ_VHOD', 'причина')]
    reg('w09-imja-net', 'форма=имя-отсутствует', w09)

    def w10(mir, door):
        mir.pauza('140')
        wt, br, _ = mir.worktree('140')
        ev = mir.sobytie('e.json', [item('architect', 'Arch140',
                        ['SUBJECT=140', 'WORKTREE=' + wt, 'BRANCH=' + br], isolated=True)])
        r = sudit(door, mir, ev)
        return [k_rc(r, 1, 'rc'), k_prichina(r, 'PAUZA_VLADELTSA', 'причина'),
                k_net_startov(mir, 'учёт')]
    reg('w10-pauza', 'источник=реестр;учёт=ПАУЗА', w10)

    def w11(mir, door):
        ev = mir.sobytie('e.json', [item('scout', 'S1', ['SUBJECT=140', 'посмотри'])])
        r = sudit(door, mir, ev)
        return [k_rc(r, 0, 'rc'), k_stdout(r, 'PROPUST', 'выход'),
                k_net_startov(mir, 'учёт')]
    reg('w11-scout-propusk', 'роль=вне-классов;режим=любой', w11)

    def w12(mir, door):
        ev = mir.sobytie('e.json', [item('arbiter', 'Arb1', ['тупик процесса'])])
        r = sudit(door, mir, ev)
        return [k_rc(r, 0, 'rc'), k_stdout(r, 'PROPUST', 'выход'),
                k_net_startov(mir, 'учёт')]
    reg('w12-arbiter-propusk', 'роль=судья-процесса;режим=любой', w12)

    def _harness_zhivoj(mir, nnn_list):
        for nnn in nnn_list:
            wt, br, _ = mir.worktree(nnn)
            mir.start(nnn, 'Arch%s' % nnn, wt=wt, branch=br)
            mir.zhurnal('Arch%s' % nnn, sdal=False)

    def w13(mir, door):
        # слово владельца 2026-10-28: кап harness 1 → 3; отказ — на 3 из 3
        # занятых (граница «CAP занято → отказ LIMIT_GRUPPY»).
        _harness_zhivoj(mir, ['141', '142', '143'])
        wt, br, _ = mir.worktree('144')
        ev = mir.sobytie('e.json', [item('architect', 'Arch144',
                        ['SUBJECT=144', 'WORKTREE=' + wt, 'BRANCH=' + br], isolated=True)])
        r = sudit(door, mir, ev)
        return k_warn(r, mir, 'LIMIT_GRUPPY', '144')
    reg('w13-limit-harness', 'учёт=лимит;группа=harness-3-из-3-занято', w13)

    def _mob_zhivoj(mir, nnn_list):
        for nnn in nnn_list:
            wt, br, _ = mir.worktree(nnn, remote=MOB_REMOTE)
            mir.start(nnn, 'Mob%s' % nnn, gruppa='mob', wt=wt, branch=br)
            mir.zhurnal('Mob%s' % nnn, sdal=False)

    def w14(mir, door):
        _mob_zhivoj(mir, ['150', '151'])
        wt, br, _ = mir.worktree('152', remote=MOB_REMOTE)
        ev = mir.sobytie('e.json', [item('implementer', 'Impl152',
                        ['SUBJECT=152', 'WORKTREE=' + wt, 'BRANCH=' + br], isolated=True)])
        r = sudit(door, mir, ev)
        return [k_rc(r, 0, 'rc'), k_stroka(mir, 'start', subjectId='152', group='mob')]
    reg('w14-limit-mob-tri-ok', 'учёт=лимит;группа=mob-3-в-лимите', w14)

    def w15(mir, door):
        _mob_zhivoj(mir, ['150', '151', '152'])
        wt, br, _ = mir.worktree('153', remote=MOB_REMOTE)
        ev = mir.sobytie('e.json', [item('implementer', 'Impl153',
                        ['SUBJECT=153', 'WORKTREE=' + wt, 'BRANCH=' + br], isolated=True)])
        r = sudit(door, mir, ev)
        return k_warn(r, mir, 'LIMIT_GRUPPY', '153')
    reg('w15-limit-mob-chetyre', 'учёт=лимит;группа=mob-3-сверх', w15)

    def w16(mir, door):
        _mob_zhivoj(mir, ['150', '151', '152'])
        mir.slovo('153')
        wt, br, _ = mir.worktree('153', remote=MOB_REMOTE)
        ev = mir.sobytie('e.json', [item('implementer', 'Impl153',
                        ['SUBJECT=153', 'WORKTREE=' + wt, 'BRANCH=' + br], isolated=True)])
        r = sudit(door, mir, ev)
        return [k_rc(r, 0, 'rc'), k_stroka(mir, 'start', subjectId='153', group='mob')]
    reg('w16-limit-slovo', 'учёт=лимит;СЛОВО=владельца', w16)

    def w17(mir, door):
        # слово владельца 2026-10-28: кап harness 1 → 3 — при пустой группе
        # мир «один done» больше не упирается в лимит (стаб s17 проходил,
        # замер STAB_ZHIV); мир переведён на mob (кап не менялся): 2 живых +
        # done-освобождённый слот + новый = ровно CAP — done обязан освободить.
        _mob_zhivoj(mir, ['150', '151'])
        wt130, br130, _ = mir.worktree('130', remote=MOB_REMOTE)
        mir.start('130', 'Arch130', gruppa='mob', wt=wt130, branch=br130)
        mir.zhurnal('Arch130', sdal=True)
        mir.done('130')
        wt131, br131, _ = mir.worktree('131', remote=MOB_REMOTE)
        ev = mir.sobytie('e.json', [item('architect', 'Arch131',
                        ['SUBJECT=131', 'WORKTREE=' + wt131, 'BRANCH=' + br131], isolated=True)])
        r = sudit(door, mir, ev)
        return [k_rc(r, 0, 'rc'),
                None if 'ПРЕДУПРЕЖДЕНИЕ: LIMIT_GRUPPY:' not in r.stderr else 'done не освободил слот']
    reg('w17-limit-done-osvobozhdaet', 'учёт=лимит;done=тег-реестра;группа=mob-2-живых', w17)

    def w18(mir, door):
        # как w17: ПАУЗА обязана освободить слот — мир на mob, 2 живых +
        # пауза + новый = ровно CAP (стаб s27 красен).
        _mob_zhivoj(mir, ['150', '151'])
        wt130, br130, _ = mir.worktree('130', remote=MOB_REMOTE)
        mir.start('130', 'Arch130', gruppa='mob', wt=wt130, branch=br130)
        mir.pauza('130')
        wt131, br131, _ = mir.worktree('131', remote=MOB_REMOTE)
        ev = mir.sobytie('e.json', [item('architect', 'Arch131',
                        ['SUBJECT=131', 'WORKTREE=' + wt131, 'BRANCH=' + br131], isolated=True)])
        r = sudit(door, mir, ev)
        return [k_rc(r, 0, 'rc'),
                None if 'ПРЕДУПРЕЖДЕНИЕ: LIMIT_GRUPPY:' not in r.stderr else 'пауза не освободила слот']
    reg('w18-limit-pauza-osvobozhdaet', 'учёт=лимит;ПАУЗА=освобождает-слот;группа=mob-2-живых', w18)

    def w19(mir, door):
        wt, br, _ = mir.worktree('118', remote=MOB_REMOTE)
        ev = mir.sobytie('e.json', [item('implementer', 'Impl118',
                        ['SUBJECT=118', 'WORKTREE=' + wt, 'BRANCH=' + br], isolated=True)])
        r = sudit(door, mir, ev)
        return [k_rc(r, 0, 'rc'),
                k_stroka(mir, 'start', subjectId='118', holder='Impl118', group='mob')]
    reg('w19-gruppa-iz-pina', 'источник=git-remote;учёт=группа-предмета', w19)

    def w20(mir, door):
        # слово владельца 2026-10-28: кап harness 1 → 3; граница «ровно
        # CAP−1 занято → разрешено» (на двери v1 1/3/2 красна — 2 ≥ 1).
        _harness_zhivoj(mir, ['141', '142'])
        wt, br, _ = mir.worktree('143')
        ev = mir.sobytie('e.json', [item('architect', 'Arch143',
                        ['SUBJECT=143', 'WORKTREE=' + wt, 'BRANCH=' + br], isolated=True)])
        r = sudit(door, mir, ev)
        return [k_rc(r, 0, 'rc'),
                k_stroka(mir, 'start', subjectId='143', holder='Arch143', group='harness')]
    reg('w20-limit-harness-tri-ok', 'учёт=лимит;группа=harness-2-из-3-граница', w20)

    def _back_zhivoj(mir, nnn_list):
        for nnn in nnn_list:
            wt, br, _ = mir.worktree(nnn, remote=BACK_REMOTE)
            mir.start(nnn, 'Back%s' % nnn, gruppa='back', wt=wt, branch=br)
            mir.zhurnal('Back%s' % nnn, sdal=False)

    def w21(mir, door):
        # слово владельца 2026-10-28: кап back 2 → 3; граница «ровно CAP−1
        # занято → разрешено» (на двери v1 1/3/2 красна — 2 ≥ 2).
        _back_zhivoj(mir, ['160', '161'])
        wt, br, _ = mir.worktree('162', remote=BACK_REMOTE)
        ev = mir.sobytie('e.json', [item('implementer', 'Impl162',
                        ['SUBJECT=162', 'WORKTREE=' + wt, 'BRANCH=' + br], isolated=True)])
        r = sudit(door, mir, ev)
        return [k_rc(r, 0, 'rc'),
                k_stroka(mir, 'start', subjectId='162', holder='Impl162', group='back')]
    reg('w21-limit-back-tri-ok', 'учёт=лимит;группа=back-2-из-3-граница', w21)

    def w22(mir, door):
        # слово владельца 2026-10-28: кап back 2 → 3; отказ — на 3 из 3
        # занятых (граница «CAP занято → отказ LIMIT_GRUPPY»).
        _back_zhivoj(mir, ['160', '161', '162'])
        wt, br, _ = mir.worktree('163', remote=BACK_REMOTE)
        ev = mir.sobytie('e.json', [item('implementer', 'Impl163',
                        ['SUBJECT=163', 'WORKTREE=' + wt, 'BRANCH=' + br], isolated=True)])
        r = sudit(door, mir, ev)
        return k_warn(r, mir, 'LIMIT_GRUPPY', '163')
    reg('w22-limit-back-chetyre', 'учёт=лимит;группа=back-3-из-3-занято', w22)

    # A2. сдача держателя без yield: событие рантайма session_exit (слово
    #     владельца 2026-11-12: omp 18.18.8 не даёт субагентам yield; замер
    #     12.11 по станции: 0 yield-литералов, 2516 session_exit normal /
    #     231 signal, все type=custom; маркер — структурные поля события,
    #     не подстрока)
    def w23(mir, door):
        # автор завершился НОРМАЛЬНО (последняя строка журнала — событие
        # session_exit kind=normal, yield-литерала нет) → сдача: ротация свободна
        wt, br, _ = mir.worktree('140')
        mir.start('140', 'Arch140', wt=wt, branch=br)
        mir.zhurnal_vyhod('Arch140', kind='normal')
        ev = mir.sobytie('e.json', [item('implementer', 'Impl140',
                        ['SUBJECT=140', 'WORKTREE=' + wt, 'BRANCH=wip/140/impl'], isolated=True)])
        r = sudit(door, mir, ev)
        return [k_rc(r, 0, 'rc'),
                k_stroka(mir, 'start', holder='Impl140', rol='implementer'),
                k_zanyat(mir, '140', 'Impl140', 'занятие')]
    reg('w23-posle-session-exit-novyj-rabochij', 'роль=рабочий;состояние=сдал-по-session-exit', w23)

    def w24(mir, door):
        # аварийный выход (kind=signal) — НЕ сдача: журнал свеж, дубль запрещён
        wt, br, _ = mir.worktree('140')
        mir.start('140', 'Arch140', wt=wt, branch=br)
        mir.zhurnal_vyhod('Arch140', kind='signal')
        ev = mir.sobytie('e.json', [item('architect', 'Arch140b',
                        ['SUBJECT=140', 'WORKTREE=' + wt, 'BRANCH=' + br], isolated=True)])
        r = sudit(door, mir, ev)
        return [k_rc(r, 1, 'rc'), k_prichina(r, 'RABOCHIJ_ZHIV', 'причина'),
                k_chislo_startov(mir, 'учёт', 1)]
    reg('w24-session-exit-signal-ne-sdacha', 'роль=рабочий;состояние=аварийный-выход;дубль=живой', w24)

    def w25(mir, door):
        # ПОДДЕЛКА: литералы session_exit/normal — вложенные поля ЧУЖОГО
        # custom-события (тело записи, не событие завершения) → НЕ сдача:
        # маркер сдачи — структурные поля события рантайма, не подстрока
        wt, br, _ = mir.worktree('140')
        mir.start('140', 'Arch140', wt=wt, branch=br)
        mir.zhurnal_vyhod('Arch140', poddelka=True)
        ev = mir.sobytie('e.json', [item('architect', 'Arch140b',
                        ['SUBJECT=140', 'WORKTREE=' + wt, 'BRANCH=' + br], isolated=True)])
        r = sudit(door, mir, ev)
        return [k_rc(r, 1, 'rc'), k_prichina(r, 'RABOCHIJ_ZHIV', 'причина'),
                k_chislo_startov(mir, 'учёт', 1)]
    reg('w25-poddelnyj-marker-ne-sdacha', 'роль=рабочий;состояние=бежит;сдача=подделка-в-теле-записи', w25)

    # A3. изоляция рабочего (v5 — слово владельца 2026-11-18 ~14:05 UTC,
    #     §4 батча №2; заявка контракта 199:19): реальный isolated === true
    #     обязателен в ПОЛЕ item события спавна; источник — нормализация
    #     стража спавна из ПОЛЯ item omp-события, НЕ слово в тексте задания.
    def w26(mir, door):
        # поле isolated в item ОТСУТСТВУЕТ → именованный отказ до START
        # и любых записей (учёт пуст, занятие не создано)
        wt, br, _ = mir.worktree('140')
        ev = mir.sobytie('e.json', [item('architect', 'Arch140',
                        ['SUBJECT=140', 'WORKTREE=' + wt, 'BRANCH=' + br])])
        r = sudit(door, mir, ev)
        return [k_rc(r, 1, 'rc'), k_prichina(r, 'NE_IZOLIROVAN', 'причина'),
                k_net_startov(mir, 'учёт'), k_svoboden(mir, '140', 'занятие')]
    reg('w26-rabochij-bez-isolated', 'роль=рабочий;isolated=поля-нет;отказ=до-записей', w26)

    def w27(mir, door):
        # isolated === false — та же ветвь: ложь не изоляция
        wt, br, _ = mir.worktree('140')
        ev = mir.sobytie('e.json', [item('architect', 'Arch140',
                        ['SUBJECT=140', 'WORKTREE=' + wt, 'BRANCH=' + br],
                        isolated=False)])
        r = sudit(door, mir, ev)
        return [k_rc(r, 1, 'rc'), k_prichina(r, 'NE_IZOLIROVAN', 'причина'),
                k_net_startov(mir, 'учёт'), k_svoboden(mir, '140', 'занятие')]
    reg('w27-rabochij-isolated-lozh', 'роль=рабочий;isolated=false;отказ=до-записей', w27)

    def w28(mir, door):
        # слово «isolated:true» в ТЕКСТЕ задания при ОТСУТСТВИИ поля —
        # источником является только ПОЛЕ item omp-события
        wt, br, _ = mir.worktree('140')
        ev = mir.sobytie('e.json', [item('architect', 'Arch140',
                        ['задание', 'SUBJECT=140', 'WORKTREE=' + wt,
                         'BRANCH=' + br, 'isolated:true'])])
        r = sudit(door, mir, ev)
        return [k_rc(r, 1, 'rc'), k_prichina(r, 'NE_IZOLIROVAN', 'причина'),
                k_net_startov(mir, 'учёт'), k_svoboden(mir, '140', 'занятие')]
    reg('w28-rabochij-isolated-slovo-v-tekste', 'роль=рабочий;isolated=слово-в-тексте;поле=нет', w28)

    def w29(mir, door):
        # замкнутый алфавит поля: РЕАЛЬНЫЙ isolated === true — строго
        # булево true; строка «true» (и любое иное значение) изоляцией
        # не является
        wt, br, _ = mir.worktree('140')
        ev = mir.sobytie('e.json', [item('architect', 'Arch140',
                        ['SUBJECT=140', 'WORKTREE=' + wt, 'BRANCH=' + br],
                        isolated='true')])
        r = sudit(door, mir, ev)
        return [k_rc(r, 1, 'rc'), k_prichina(r, 'NE_IZOLIROVAN', 'причина'),
                k_net_startov(mir, 'учёт'), k_svoboden(mir, '140', 'занятие')]
    reg('w29-rabochij-isolated-stroka', 'роль=рабочий;isolated=строка-true;алфавит=булево', w29)

    def w30(mir, door):
        # isolated === true из ПОЛЯ — штатный START, строка START несёт
        # факт isolated
        wt, br, _ = mir.worktree('140')
        ev = mir.sobytie('e.json', [item('architect', 'Arch140',
                        ['SUBJECT=140', 'WORKTREE=' + wt, 'BRANCH=' + br],
                        isolated=True)])
        r = sudit(door, mir, ev)
        return [k_rc(r, 0, 'rc'),
                k_stdout(r, 'PUSCHEM Arch140 dev-harness/140 (rabochij/architect)', 'выход'),
                k_stroka(mir, 'start', subjectId='140', holder='Arch140',
                         klass='rabochij', group='harness', isolated=True),
                k_zanyat(mir, '140', 'Arch140', 'занятие')]
    reg('w30-rabochij-start-s-faktom', 'роль=рабочий;isolated=true-из-поля;START=факт-isolated', w30)

    # B. судьи: состояние автора × OBJECT × порядок судей × риск
    def _avtor_sdal(mir, nnn, risk='обычный'):
        # v+1: контракт лежит и в $REPO (main), и в ДЕРЕВЕ кандидата — мир
        # «источники согласны»; клетки расхождения (s39+) расщепляют их сами.
        mir.kontrakt(nnn, risk)
        tekst = '# К\nКЛАСС РИСКА: %s\n' % risk
        wt, br, sha = mir.worktree(nnn, kontrakty=[('fajl', '%s-stub.md' % nnn, tekst)])
        mir.start(nnn, 'Avtor%s' % nnn, wt=wt, branch=br)
        mir.zhurnal('Avtor%s' % nnn, sdal=True)
        return wt, br, sha

    def _verdikt_sudyi(mir, nnn, rol, sessiya, obj):
        # Настоящий ЗАКОММИЧЕННЫЙ вердикт судьи (гейты доказывания, контракт 167):
        # путь verdicts/<каталог роли>/contracts-<NNN>-v1.md, первая строка accept|FAIL,
        # самостоятельная строка OBJECT=<sha>, литеральные поля роль= и сессия= в строке
        # СУД:, автор коммита — роль. Круг судейства на (предмет, роль, OBJECT) тратит
        # именно такой вердикт.
        kat = 'review' if rol == 'reviewer' else rol
        p = mir.repo / 'verdicts' / kat / ('contracts-%s-v1.md' % nnn)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text('FAIL\nOBJECT=%s\nСУД: repo=%s; предмет=%s; роль=%s; сессия=%s; модель-факт=fixture\n'
                     % (obj, REPO_ID, nnn, rol, sessiya), encoding='utf-8')
        mir.git(['add', '-A'])
        c = run(['git', '-c', 'user.name=%s' % rol, '-c', 'user.email=%s@dev-harness.local' % rol,
                 '-c', 'commit.gpgsign=false', 'commit', '-q', '-m', 'verdict %s' % nnn],
                cwd=str(mir.repo))
        assert c.returncode == 0, c.stderr

    def _avtor_sdal_fajly(mir, nnn, faily):
        # мир «неоднозначного источника класса риска» (вердикт адверсария 140
        # вызов 1/2): несколько contracts/<NNN>-*.md; faily — [(суффикс, риск|None)],
        # None = файл без строки КЛАСС РИСКА; автор сдал, OBJECT == tip ветки.
        kand = []
        for suf, risk in faily:
            if risk is None:
                tekst = '# К\n(без строки класса риска)\n'
            else:
                tekst = '# К\nКЛАСС РИСКА: %s\n' % risk
            f = mir.repo / 'contracts' / ('%s-%s.md' % (nnn, suf))
            f.write_text(tekst, encoding='utf-8')
            kand.append(('fajl', '%s-%s.md' % (nnn, suf), tekst))
        mir.git(['add', '-A'])
        mir.git(['commit', '-q', '-m', 'c%s' % nnn])
        wt, br, sha = mir.worktree(nnn, kontrakty=kand)
        mir.start(nnn, 'Avtor%s' % nnn, wt=wt, branch=br)
        mir.zhurnal('Avtor%s' % nnn, sdal=True)
        return wt, br, sha

    def _mater(imja):
        # строка материала без хвостового перевода строки (байты — из 9ec350f7e)
        t = (MATER / imja).read_text(encoding='utf-8')
        return t[:-1] if t.endswith('\n') else t

    def _avtor_sdal_stroki(mir, nnn, zapisi):
        # мир реальных форм декларации «КЛАСС РИСКА:» (РЕШЕНИЕ арбитража 140,
        # Q2/Q3): zapisi — [(имя, вид, данные)]; вид 'stroka'/'stroki' — файл
        # '# К\n' + строка/строки, 'symlink' — симлинк на данные (относительно
        # contracts/), 'dir' — каталог с именем NNN-*.md; затем add+commit,
        # автор сдал, OBJECT == tip ветки (как _avtor_sdal_fajly).
        kand = []
        for imja, vid, dannye in zapisi:
            p = mir.repo / 'contracts' / imja
            if vid == 'stroka':
                p.write_text('# К\n' + dannye + '\n', encoding='utf-8')
                kand.append(('fajl', imja, '# К\n' + dannye + '\n'))
            elif vid == 'stroki':
                p.write_text('# К\n' + '\n'.join(dannye) + '\n', encoding='utf-8')
                kand.append(('fajl', imja, '# К\n' + '\n'.join(dannye) + '\n'))
            elif vid == 'symlink':
                p.symlink_to(dannye)
                kand.append(('symlink', imja, dannye))
            elif vid == 'dir':
                p.mkdir()
                kand.append(('dir', imja, ''))
        mir.git(['add', '-A'])
        mir.git(['commit', '-q', '-m', 'c%s' % nnn])
        wt, br, sha = mir.worktree(nnn, kontrakty=kand)
        mir.start(nnn, 'Avtor%s' % nnn, wt=wt, branch=br)
        mir.zhurnal('Avtor%s' % nnn, sdal=True)
        return wt, br, sha

    def _podmir(prob):
        # подпространство для многовариантных клеток (s35/s36): свежий мир,
        # авто-уборка; prob(mir) → список проблем
        d = tempfile.mkdtemp(prefix='odin140-podmir-')
        try:
            return prob(Mir(d))
        finally:
            shutil.rmtree(d, ignore_errors=True)

    def s01(mir, door):
        wt, br, sha = _avtor_sdal(mir, '141')
        ev = mir.sobytie('e.json', [item('critic', 'Critic141',
                        ['суд контракта', 'SUBJECT=141', 'OBJECT=' + sha])])
        r = sudit(door, mir, ev)
        return [k_rc(r, 0, 'rc'),
                k_stroka(mir, 'start', subjectId='141', holder='Critic141', klass='sudja'),
                k_zanyat(mir, '141', 'Critic141', 'занятие')]
    reg('s01-sudja-posle-yield', 'роль=судья;состояние=автор-сдал;OBJECT=совпадает', s01)

    def s02(mir, door):
        wt, br, sha = _avtor_sdal(mir, '141')
        wt2, br2, _ = mir.worktree('141')
        mir.start('141', 'Avtor141b', wt=wt2, branch=br2)   # второй живой рабочий — замок жив
        mir.zhurnal('Avtor141b', sdal=False)
        ev = mir.sobytie('e.json', [item('critic', 'Critic141',
                        ['SUBJECT=141', 'OBJECT=' + sha])])
        r = sudit(door, mir, ev)
        return [k_rc(r, 1, 'rc'), k_prichina(r, 'RABOCHIJ_ZHIV', 'причина')]
    reg('s02-kritik-pri-zhivom-rabochem', 'роль=судья;состояние=рабочий-бежит;источник=замок', s02)

    def s03(mir, door):
        wt, br, sha = _avtor_sdal(mir, '141')
        ev = mir.sobytie('e.json', [item('critic', 'Critic141',
                        ['SUBJECT=141', 'OBJECT=' + OBJECT_DUMMY])])
        before = snimok_fajlov(mir.sost)
        r = sudit(door, mir, ev)
        return k_otkaz_bez_effektov(r, mir, 'OBJECT_RASHODITSJA', before)
    reg('s03-object-rashoditsja', 'OBJECT=чужой-sha', s03)

    def s04(mir, door):
        _avtor_sdal(mir, '141')
        ev = mir.sobytie('e.json', [item('critic', 'Critic141',
                        ['SUBJECT=141', 'без строки объекта'])])
        r = sudit(door, mir, ev)
        return [k_rc(r, 1, 'rc'), k_prichina(r, 'BITYJ_VHOD', 'причина'),
                k_prichina_det(r, 'BITYJ_VHOD',
                               'строка ^OBJECT=[0-9a-f]{40}$ отсутствует',
                               'деталь-причины')]
    reg('s04-object-net', 'OBJECT=отсутствует', s04)

    def s05(mir, door):
        wt, br, sha = _avtor_sdal(mir, '141')
        mir.start('141', 'Critic141', klass='sudja', rol='critic',
                  gruppa='harness', obj=sha)
        mir.zhurnal('Critic141', sdal=False)
        ev = mir.sobytie('e.json', [item('reviewer', 'Rev141',
                        ['SUBJECT=141', 'OBJECT=' + sha])])
        r = sudit(door, mir, ev)
        return [k_rc(r, 1, 'rc'), k_prichina(r, 'SUDJA_ZHIV', 'причина')]
    reg('s05-vtoroj-sudja-zhiv', 'роль=судья;дубль=живой-судья', s05)

    def s06(mir, door):
        wt, br, sha = _avtor_sdal(mir, '141')
        mir.start('141', 'Critic141', klass='sudja', rol='critic', obj=sha)
        mir.zhurnal('Critic141', sdal=True)
        # Контракт 167: круг судейства на (предмет, роль, OBJECT) тратит
        # ЗАКОММИЧЕННЫЙ вердикт роли/сессии/OBJECT — прежний отрицательный
        # инвариант D11 держится на настоящем вердикте, а не на одном START.
        _verdikt_sudyi(mir, '141', 'critic', 'Critic141', sha)
        ev = mir.sobytie('e.json', [item('critic', 'Critic141b',
                        ['SUBJECT=141', 'OBJECT=' + sha])])
        before = snimok_fajlov(mir.sost)
        r = sudit(door, mir, ev)
        return k_otkaz_bez_effektov(r, mir, 'OBJECT_UZHE_SUZHEN', before) + [
                k_chislo_startov(mir, 'повтор-не-записан', 2)]
    reg('s06-object-uzhe-suzhen', 'OBJECT=повтор-того-же-sha', s06)

    def s07(mir, door):
        wt, br, sha = _avtor_sdal(mir, '141')
        mir.start('141', 'Critic141', klass='sudja', rol='critic', obj=sha)
        mir.zhurnal('Critic141', sdal=True)
        sha2 = mir.amend('141')
        ev = mir.sobytie('e.json', [item('critic', 'Critic141b',
                        ['SUBJECT=141', 'OBJECT=' + sha2])])
        r = sudit(door, mir, ev)
        return [k_rc(r, 0, 'rc'), k_stroka(mir, 'start', holder='Critic141b', klass='sudja')]
    reg('s07-ispravitelnyj-novyj-object', 'OBJECT=новый-sha-после-правки', s07)

    def s08(mir, door):
        mir.kontrakt('141')
        ev = mir.sobytie('e.json', [item('critic', 'Critic141',
                        ['SUBJECT=141', 'OBJECT=' + OBJECT_DUMMY])])
        r = sudit(door, mir, ev)
        return k_warn(r, mir, 'RABOCHEGO_NET', '141')
    reg('s08-rabochego-net', 'состояние=автора-нет', s08)

    def s09(mir, door):
        wt, br, sha = _avtor_sdal(mir, '141', risk='рисковый')
        ev = mir.sobytie('e.json', [item('reviewer', 'Rev141',
                        ['SUBJECT=141', 'OBJECT=' + sha])])
        r = sudit(door, mir, ev)
        return [k_rc(r, 1, 'rc'), k_prichina(r, 'ADVERSARIJ_DO_REVJUERA', 'причина')]
    reg('s09-adv-do-rev', 'риск=рисковый;порядок=ревьюер-раньше', s09)

    def s10(mir, door):
        wt, br, sha = _avtor_sdal(mir, '141', risk='рисковый')
        mir.start('141', 'Adv141', klass='sudja', rol='adversary', obj=sha)
        mir.zhurnal('Adv141', sdal=True)
        ev = mir.sobytie('e.json', [item('reviewer', 'Rev141',
                        ['SUBJECT=141', 'OBJECT=' + sha])])
        r = sudit(door, mir, ev)
        return [k_rc(r, 0, 'rc'), k_stroka(mir, 'start', holder='Rev141', rol='reviewer')]
    reg('s10-adv-do-rev-zakryt', 'риск=рисковый;порядок=адверсарий-сдал', s10)

    def s11(mir, door):
        wt, br, sha = _avtor_sdal(mir, '141', risk='обычный')
        ev = mir.sobytie('e.json', [item('reviewer', 'Rev141',
                        ['SUBJECT=141', 'OBJECT=' + sha])])
        r = sudit(door, mir, ev)
        return [k_rc(r, 0, 'rc')]
    reg('s11-obychnyj-bez-adv', 'риск=обычный;порядок=без-адверсария', s11)

    def s12(mir, door):
        mir.kontrakt('141')
        wt, br, sha = mir.worktree('141')
        mir.start('141', 'Avtor141', wt=wt, branch=br)
        mir.zhurnal('Avtor141', sdal=True)
        shutil.rmtree(wt)
        ev = mir.sobytie('e.json', [item('critic', 'Critic141',
                        ['SUBJECT=141', 'OBJECT=' + sha])])
        r = sudit(door, mir, ev)
        return k_warn(r, mir, 'VETKA_NEDOSTUPNA', '141')
    reg('s12-vetka-nedostupna', 'OBJECT=ветка-утеряна', s12)

    def s13(mir, door):
        # мир согласных источников: файл без строки — и в $REPO, и в ДЕРЕВЕ
        # кандидата (v+1 судит кандидата); риск не определён — fail-closed
        f = mir.repo / 'contracts' / '141-stub.md'
        f.write_text('# К\n(без строки класса риска)\n', encoding='utf-8')
        mir.git(['add', '-A'])
        mir.git(['commit', '-q', '-m', 'c141'])
        wt, br, sha = mir.worktree('141', kontrakty=[
            ('fajl', '141-stub.md', '# К\n(без строки класса риска)\n')])
        mir.start('141', 'Avtor141', wt=wt, branch=br)
        mir.zhurnal('Avtor141', sdal=True)
        ev = mir.sobytie('e.json', [item('critic', 'Critic141',
                        ['SUBJECT=141', 'OBJECT=' + sha])])
        r = sudit(door, mir, ev)
        return k_warn(r, mir, 'KLASS_RISKA_NET', '141')
    reg('s13-klass-riska-net', 'риск=строки-нет', s13)

    def s14(mir, door):
        wt, br, _ = mir.worktree('139')
        ev = mir.sobytie('e.json', [item('architect', 'Arch140',
                        ['SUBJECT=140', 'WORKTREE=' + wt, 'BRANCH=' + br])])
        r = sudit(door, mir, ev)
        return [k_rc(r, 1, 'rc'), k_prichina(r, 'BITYJ_VHOD', 'причина'),
                k_prichina_det(r, 'BITYJ_VHOD',
                               'BRANCH=wip/139/… ≠ SUBJECT=140',
                               'деталь-причины')]
    reg('s14-pin-rashozhdenie', 'форма=пин-расходится-с-предметом', s14)

    # B2. источник класса риска: несколько contracts/<NNN>-*.md (D29; вердикт
    #     адверсария 140 вызов 1/2: «первый результат find» пропускал рисковый
    #     предмет как обычный) — конфликт/нет строки/согласие/мир шести файлов
    def _revjuer(mir, sha):
        return mir.sobytie('e.json', [item('reviewer', 'Rev141',
                        ['SUBJECT=141', 'OBJECT=' + sha])])

    def _neizvestnyj_risk(mir, door, sha):
        event = mir.sobytie('risk.json', [item('critic', 'Critic141',
                            ['SUBJECT=141', 'OBJECT='+sha])])
        return k_warn(sudit(door, mir, event), mir, 'KLASS_RISKA_NET', '141') + [
            k_stroka(mir, 'START-критика', holder='Critic141', object=sha)]

    def s23(mir, door):
        # [D29] конфликт значений: 141-a обычный, 141-b рисковый — ревьюер без
        # адверсария обязан получить отказ, а не «класс по одному файлу»
        wt, br, sha = _avtor_sdal_fajly(mir, '141', [('a', 'обычный'), ('b', 'рисковый')])
        return _neizvestnyj_risk(mir, door, sha)
    reg('s23-klass-riska-konflikt-ab', 'риск=два-файла;значения=обычный+рисковый', s23)

    def s24(mir, door):
        # [D29] тот же конфликт с обратным порядком имён (a рисковый, b обычный):
        # порядок обхода файлов не должен влиять на вердикт
        wt, br, sha = _avtor_sdal_fajly(mir, '141', [('a', 'рисковый'), ('b', 'обычный')])
        return _neizvestnyj_risk(mir, door, sha)
    reg('s24-klass-riska-konflikt-ba', 'риск=два-файла;значения=рисковый+обычный', s24)

    def s25(mir, door):
        # [D29] два файла, у одного нет строки — источник класса риска нечитаем.
        # Имена b/c: sorted-first и (на ext4 этой станции) find-first без
        # сортировки — ОДИН и тот же файл 141-b.md СО строкой: и стаб s28
        # (sort|sed -n 1p), и дефектная дверь 73aa92b7a (голый find) читают
        # файл со строкой и молча пропускают бесстрочный 141-c.md
        # (замер пачки: BC_PERVYJ=141-b.md)
        wt, br, sha = _avtor_sdal_fajly(mir, '141', [('b', 'обычный'), ('c', None)])
        return _neizvestnyj_risk(mir, door, sha)
    reg('s25-klass-riska-net-stroki-vo-vtorom', 'риск=два-файла;строка=нет-во-втором', s25)

    def s26(mir, door):
        # два СОГЛАСНЫХ рисковых — прежнее поведение: адверсарий до ревьюера
        wt, br, sha = _avtor_sdal_fajly(mir, '141', [('a', 'рисковый'), ('b', 'рисковый')])
        r = sudit(door, mir, _revjuer(mir, sha))
        return [k_rc(r, 1, 'rc'), k_prichina(r, 'ADVERSARIJ_DO_REVJUERA', 'причина')]
    reg('s26-klass-riska-dva-soglasny-riskovye', 'риск=два-согласных-рисковых;порядок=ревьюер-раньше', s26)

    def s27(mir, door):
        # два СОГЛАСНЫХ обычных — прежнее поведение: ревьюер без адверсария проходит
        wt, br, sha = _avtor_sdal_fajly(mir, '141', [('a', 'обычный'), ('b', 'обычный')])
        r = sudit(door, mir, _revjuer(mir, sha))
        return [k_rc(r, 0, 'rc'), k_stroka(mir, 'start', holder='Rev141', rol='reviewer')]
    reg('s27-klass-riska-dva-soglasny-obychnye', 'риск=два-согласных-обычных;порядок=без-адверсария', s27)

    def s28(mir, door):
        # мир адверсария (semantic_attacks.py): шесть файлов 141-a…f, один
        # рисковый — класс неопределён, отказ, а не класс по случайно первому
        wt, br, sha = _avtor_sdal_fajly(mir, '141', [
            ('a', 'обычный'), ('b', 'рисковый'), ('c', 'обычный'),
            ('d', 'обычный'), ('e', 'обычный'), ('f', 'обычный')])
        return _neizvestnyj_risk(mir, door, sha)
    reg('s28-klass-riska-shest-fajlov', 'риск=шесть-файлов;один=рисковый', s28)

    # B3. реальные формы декларации «КЛАСС РИСКА:» (РЕШЕНИЕ арбитража 140 от
    #     2026-10-26: поставленная дверь 9ec350f7e читала «^КЛАСС РИСКА:» +
    #     cut -d' ' -f1 и ложно отказывала KLASS_RISKA_NET по 4 из 7 реальных
    #     контрактов со строкой — 116/139/140/141; грамматика Q2: декларация
    #     в любой позиции строки, [[:blank:]]* + {обычный|рисковый} +
    #     терминатор {EOL, blank, '.', ',', ';'}, хвост-основание допустим,
    #     иные вхождения — упоминания; ровно ОДНА декларация на файл; канон —
    #     все записи find -maxdepth 1 -name '<NNN>-*.md' БЕЗ -type f)
    def s29(mir, door):
        # байт-копия 116:2 при 9ec350f7e (декларация в середине строки после
        # «КЛАСС ЗАДАЧИ: …», хвост « (…») — обычный: ревьюер проходит
        wt, br, sha = _avtor_sdal_stroki(mir, '141',
                        [('141-a.md', 'stroka', _mater('116-stroka.md'))])
        r = sudit(door, mir, _revjuer(mir, sha))
        return [k_rc(r, 0, 'rc'),
                k_stroka(mir, 'start', holder='Rev141', rol='reviewer')]
    reg('s29-klass-riska-realnaja-116', 'риск=реальная-форма-116;декларация=середина-строки;хвост-основание', s29)

    def s30(mir, door):
        # байт-копия 139:3 (середина строки, «обычный.» вплотную — точка из
        # списка терминаторов Q2) — обычный: ревьюер проходит
        wt, br, sha = _avtor_sdal_stroki(mir, '141',
                        [('141-a.md', 'stroka', _mater('139-stroka.md'))])
        r = sudit(door, mir, _revjuer(mir, sha))
        return [k_rc(r, 0, 'rc'),
                k_stroka(mir, 'start', holder='Rev141', rol='reviewer')]
    reg('s30-klass-riska-realnaja-139', 'риск=реальная-форма-139;терминатор=точка-вплотную', s30)

    def s31(mir, door):
        # ПОЛНЫЙ текст contracts/140 при 9ec350f7e как единственный файл
        # предмета (в $REPO и в ДЕРЕВЕ кандидата — байт-в-байт): декларация
        # 140:3 (рисковый, середина строки) + упоминание 140:51 в бэктиках;
        # ревьюер до адверсария отказан, после yield адверсария проходит
        # (конвенция s09/s10 — двухшаговая клетка)
        tekst = (MATER / '140-celkom.md').read_text(encoding='utf-8')
        (mir.repo / 'contracts' / '141-a.md').write_text(tekst, encoding='utf-8')
        mir.git(['add', '-A'])
        mir.git(['commit', '-q', '-m', 'c141'])
        wt, br, sha = mir.worktree('141', kontrakty=[('fajl', '141-a.md', tekst)])
        mir.start('141', 'Avtor141', wt=wt, branch=br)
        mir.zhurnal('Avtor141', sdal=True)
        r1 = sudit(door, mir, _revjuer(mir, sha))
        mir.start('141', 'Adv141', klass='sudja', rol='adversary', obj=sha)
        mir.zhurnal('Adv141', sdal=True)
        r2 = sudit(door, mir, _revjuer(mir, sha))
        return [k_rc(r1, 1, 'rc-до-адверсария'),
                k_prichina(r1, 'ADVERSARIJ_DO_REVJUERA', 'причина-до'),
                k_rc(r2, 0, 'rc-после-адверсария'),
                k_stroka(mir, 'start', holder='Rev141', rol='reviewer')]
    reg('s31-klass-riska-realnaja-140', 'риск=реальный-контракт-140-целиком;упоминание-в-тексте;порядок=два-шага', s31)

    def s32(mir, door):
        # байт-копия 118:3 (начало строки, хвост « — основание…») — рисковый:
        # ревьюер раньше адверсария отказан
        wt, br, sha = _avtor_sdal_stroki(mir, '141',
                        [('141-a.md', 'stroka', _mater('118-stroka.md'))])
        r = sudit(door, mir, _revjuer(mir, sha))
        return [k_rc(r, 1, 'rc'), k_prichina(r, 'ADVERSARIJ_DO_REVJUERA', 'причина')]
    reg('s32-klass-riska-realnaja-118', 'риск=реальная-форма-118;декларация=начало-строки-с-хвостом', s32)

    def s33(mir, door):
        # две ОДИНАКОВЫЕ декларации в одном файле — не одна декларация (Q2:
        # ровно одна на файл): неоднозначно, отказ
        wt, br, sha = _avtor_sdal_stroki(mir, '141',
                        [('141-a.md', 'stroki', ['КЛАСС РИСКА: обычный',
                                                'КЛАСС РИСКА: обычный'])])
        return _neizvestnyj_risk(mir, door, sha)
    reg('s33-klass-riska-dve-deklaracii-odinakovye', 'риск=две-декларации-в-файле;значения=одинаковые', s33)

    def s34(mir, door):
        # упоминание без декларации (бэктик после двоеточия — значения из
        # алфавита нет) — не декларация: класса нет, отказ
        wt, br, sha = _avtor_sdal_stroki(mir, '141',
                        [('141-a.md', 'stroka', 'строка `КЛАСС РИСКА:` обязательна')])
        return _neizvestnyj_risk(mir, door, sha)
    reg('s34-klass-riska-upominanie-bez-deklaracii', 'риск=упоминание-без-декларации', s34)

    def s35(mir, door):
        # значение вне алфавита («средний») и слипшееся слово («обычныйX»):
        # терминатора из списка нет — упоминание, класса нет; каждый вход
        # красен СВОИМ предъявлением (два подпространства)
        prob = []
        for stroka in ('КЛАСС РИСКА: средний — основание',
                       'КЛАСС РИСКА: обычныйX'):
            def odin(m, stroka=stroka):
                wt, br, sha = _avtor_sdal_stroki(m, '141',
                                [('141-a.md', 'stroka', stroka)])
                return _neizvestnyj_risk(m, door, sha)
            for p in _podmir(odin):
                if p:
                    prob.append('s35 %r: %s' % (stroka, p))
        return prob
    reg('s35-klass-riska-vne-alfavita', 'риск=значение-вне-алфавита;форма=средний+слипшееся', s35)

    def s36(mir, door):
        # канон без -type f (РЕШЕНИЕ (г)): живой симлинк на «рисковый»
        # читается → конфликт; битый симлинк/каталог с именем NNN-*.md —
        # нечитаемая запись → вне алфавита; все три → neodnoznachno → отказ
        def zapisi(dannye):
            zap = [('141-a.md', 'stroka', 'КЛАСС РИСКА: обычный')]
            if dannye == 'symlink-risk':
                return zap + [('risk-source.md', 'stroka', 'КЛАСС РИСКА: рисковый'),
                              ('141-b.md', 'symlink', 'risk-source.md')]
            if dannye == 'symlink-bityj':
                return zap + [('141-b.md', 'symlink', 'net-takogo.md')]
            return zap + [('141-b.md', 'dir', '')]
        prob = []
        for dannye in ('symlink-risk', 'symlink-bityj', 'dir'):
            def odin(m, dannye=dannye):
                wt, br, sha = _avtor_sdal_stroki(m, '141', zapisi(dannye))
                return _neizvestnyj_risk(m, door, sha)
            for p in _podmir(odin):
                if p:
                    prob.append('s36 %s: %s' % (dannye, p))
        return prob
    reg('s36-klass-riska-simlink', 'риск=не-файл-в-каноне;форма=симлинк-живой+битый+каталог', s36)

    def s37(mir, door):
        # цитата шаблона «рисковый|обычный» — упоминание (после «рисковый»
        # в цитате нет терминатора из списка); декларация обычного в середине
        # строки читается, цитата игнорируется — ревьюер проходит
        stroka = ('КЛАСС ЗАДАЧИ: КОДОВЫЙ (мир батареи 140). КЛАСС РИСКА: обычный'
                  ' — см. «КЛАСС РИСКА: рисковый|обычный»')
        wt, br, sha = _avtor_sdal_stroki(mir, '141',
                        [('141-a.md', 'stroka', stroka)])
        r = sudit(door, mir, _revjuer(mir, sha))
        return [k_rc(r, 0, 'rc'),
                k_stroka(mir, 'start', holder='Rev141', rol='reviewer')]
    reg('s37-klass-riska-citata-shablona', 'риск=цитата-шаблона;упоминание=в-цитате;декларация=одна', s37)

    def s22(mir, door):
        mir.kontrakt('141')
        wt, br, sha = mir.worktree('141')
        mir.start('141', 'Avtor141', wt=wt, branch=br)
        mir.zhurnal('Avtor141', sdal=False)
        # замок снят вручную (консультант), автор жив: судья обязан отказать ПО ЖУРНАЛУ
        zd = mir.sost / 'zamki' / REPO_ID / '141' / 'zanyat'
        shutil.rmtree(zd, ignore_errors=True)
        mir.release('141', 'Avtor141')
        ev = mir.sobytie('e.json', [item('critic', 'Critic141',
                        ['SUBJECT=141', 'OBJECT=' + sha])])
        r = sudit(door, mir, ev)
        return [k_rc(r, 1, 'rc'), k_prichina(r, 'AVTOR_ESHCHO_RABOTAET', 'причина')]
    reg('s22-avtor-zhiv-bez-zamka', 'роль=судья;состояние=автор-бежит;источник=журнал', s22)

    # B4. сдача автора по session_exit: судейские ворота D10 читают то же
    #     состояние держателя (без yield-литерала в журнале)
    def s38(mir, door):
        mir.kontrakt('141')
        tekst = '# К\nКЛАСС РИСКА: обычный\n'
        wt, br, sha = mir.worktree('141', kontrakty=[('fajl', '141-stub.md', tekst)])
        mir.start('141', 'Avtor141', wt=wt, branch=br)
        mir.zhurnal_vyhod('Avtor141', kind='normal')
        ev = mir.sobytie('e.json', [item('critic', 'Critic141',
                        ['SUBJECT=141', 'OBJECT=' + sha])])
        r = sudit(door, mir, ev)
        return [k_rc(r, 0, 'rc'),
                k_stroka(mir, 'start', subjectId='141', holder='Critic141', klass='sudja'),
                k_zanyat(mir, '141', 'Critic141', 'занятие')]
    reg('s38-sudja-posle-session-exit', 'роль=судья;состояние=автор-сдал-по-session-exit;OBJECT=совпадает', s38)

    # B5. источник класса риска — ДЕРЕВО OBJECT кандидата, не $REPO (main)
    #     (слово владельца 2026-11-12, Sol S2 §2.1; боль 991 v3: «рисковый»
    #     в main против «обычный» в кандидате молча отказывала KLASS_RISKA_NET)
    def _avtor_sdal_raznost(mir, nnn, risk_main, risk_kand, imja=None):
        # мир расхождения источников: $REPO декларирует risk_main, ДЕРЕВО
        # кандидата — risk_kand (один файл; None = без строки класса)
        imja = imja or ('%s-stub.md' % nnn)
        mir.kontrakt(nnn, risk_main)
        if risk_kand is None:
            tekst = '# К\n(без строки класса риска)\n'
        else:
            tekst = '# К\nКЛАСС РИСКА: %s\n' % risk_kand
        wt, br, sha = mir.worktree(nnn, kontrakty=[('fajl', imja, tekst)])
        mir.start(nnn, 'Avtor%s' % nnn, wt=wt, branch=br)
        mir.zhurnal('Avtor%s' % nnn, sdal=True)
        return wt, br, sha

    def s39(mir, door):
        # main «рисковый» / кандидат «обычный» → класс кандидата: ревьюер
        # без адверсария проходит (боль 991 v3: дверь отказывала по main)
        wt, br, sha = _avtor_sdal_raznost(mir, '141', 'рисковый', 'обычный')
        r = sudit(door, mir, _revjuer(mir, sha))
        return [k_rc(r, 0, 'rc'),
                k_stroka(mir, 'start', holder='Rev141', rol='reviewer')]
    reg('s39-main-riskovyj-kandidat-obychnyj', 'риск=main-рисковый;кандидат=обычный;порядок=без-адверсария', s39)

    def s40(mir, door):
        # обратная пара: main «обычный» / кандидат «рисковый» → рисковый:
        # ревьюер раньше адверсария отказан (по main молча прошёл бы)
        wt, br, sha = _avtor_sdal_raznost(mir, '141', 'обычный', 'рисковый')
        r = sudit(door, mir, _revjuer(mir, sha))
        return [k_rc(r, 1, 'rc'), k_prichina(r, 'ADVERSARIJ_DO_REVJUERA', 'причина'),
                k_chislo_startov(mir, 'учёт', 1)]
    reg('s40-main-obychnyj-kandidat-riskovyj', 'риск=main-обычный;кандидат=рисковый;порядок=ревьюер-раньше', s40)

    def s41(mir, door):
        # у кандидата строки нет, blob в реестре не записан → класс не
        # определён ОТ КАНДИДАТА, даже при согласном main: fail-closed
        wt, br, sha = _avtor_sdal_raznost(mir, '141', 'обычный', None)
        ev = mir.sobytie('e.json', [item('critic', 'Critic141',
                        ['SUBJECT=141', 'OBJECT=' + sha])])
        r = sudit(door, mir, ev)
        return k_warn(r, mir, 'KLASS_RISKA_NET', '141') + [
                k_chislo_startov(mir, 'учёт', 2)]
    reg('s41-kandidat-bez-stroki', 'риск=main-обычный;кандидат=строки-нет;реестр=нет-записи', s41)

    def s42(mir, door):
        # старый frozen без строки: класс по blob ДЕРЕВА кандидата из
        # registry/risk-legacy.tsv ($REPO — реестр владельца, 0814d2f5a);
        # main-текст «рисковый» источником не является
        wt, br, sha = _avtor_sdal_raznost(mir, '141', 'рисковый', None)
        mir.risk_legacy(mir.blob_kandidata('141', '141-stub.md'), 'обычный')
        r = sudit(door, mir, _revjuer(mir, sha))
        return [k_rc(r, 0, 'rc'),
                k_stroka(mir, 'start', holder='Rev141', rol='reviewer')]
    reg('s42-risk-legacy-blob-kandidata', 'риск=main-рисковый;кандидат=строки-нет;реестр=blob-кандидата-обычный', s42)

    def s43(mir, door):
        # класс — из ДЕРЕВА OBJECT, не из грязного рабочего каталога автора:
        # незакоммиченная правка контракта в worktree («обычный») не отменяет
        # «рисковый» в судимом дереве
        wt, br, sha = _avtor_sdal_raznost(mir, '141', 'обычный', 'рисковый')
        (mir.root / 'wt141' / 'contracts' / '141-stub.md').write_text(
            '# К\nКЛАСС РИСКА: обычный\n', encoding='utf-8')
        r = sudit(door, mir, _revjuer(mir, sha))
        return [k_rc(r, 1, 'rc'), k_prichina(r, 'ADVERSARIJ_DO_REVJUERA', 'причина'),
                k_chislo_startov(mir, 'учёт', 1)]
    reg('s43-klass-iz-dereva-ne-gryazi', 'риск=дерево-рисковый;рабочий-каталог=грязный-обычный;main=обычный', s43)

    def s44(mir, door):
        # отказ класса не расходует пакет: main согласован («обычный» оба
        # файла), кандидат конфликтен (обычный+рисковый) → KLASS_RISKA_NET,
        # НИ одного нового START, замки не поставлены, мьютексы сняты
        for imja in ('141-a.md', '141-b.md'):
            (mir.repo / 'contracts' / imja).write_text(
                '# К\nКЛАСС РИСКА: обычный\n', encoding='utf-8')
        mir.git(['add', '-A'])
        mir.git(['commit', '-q', '-m', 'c141'])
        zapisi = [('fajl', '141-a.md', '# К\nКЛАСС РИСКА: обычный\n'),
                  ('fajl', '141-b.md', '# К\nКЛАСС РИСКА: рисковый\n')]
        wt141, br141, sha141 = mir.worktree('141', kontrakty=zapisi)
        mir.start('141', 'Avtor141', wt=wt141, branch=br141)
        mir.zhurnal('Avtor141', sdal=True)
        wt142, br142, _ = mir.worktree('142')
        ev = mir.sobytie('e.json', [
            item('critic', 'Critic141', ['SUBJECT=141', 'OBJECT=' + sha141]),
            item('architect', 'Arch142', ['SUBJECT=142', 'WORKTREE=' + wt142, 'BRANCH=' + br142], isolated=True)])
        r = sudit(door, mir, ev)
        return k_warn(r, mir, 'KLASS_RISKA_NET', '141') + [
                k_chislo_startov(mir, 'учёт', 3),
                k_zanyat(mir, '141', 'Critic141', 'замок-судьи'),
                k_zanyat(mir, '142', 'Arch142', 'замок-рабочего')]
    reg('s44-klass-otkaz-bez-starta', 'пакет=смешанный;предупреждение=KLASS_RISKA_NET;START=обоих', s44)

    def s45(mir, door):
        # v5: требование изоляции — ТОЛЬКО рабочие; судья с isolated=false
        # проходит судейские ворота без новой причины, а строка START
        # несёт ФАКТ события (199:34: ложь записывается как false —
        # исправление по вердикту Crit140V4 К-03/К-10)
        wt, br, sha = _avtor_sdal(mir, '141')
        ev = mir.sobytie('e.json', [item('critic', 'Critic141',
                        ['суд контракта', 'SUBJECT=141', 'OBJECT=' + sha],
                        isolated=False)])
        r = sudit(door, mir, ev)
        return [k_rc(r, 0, 'rc'),
                k_stroka(mir, 'start', subjectId='141', holder='Critic141',
                         klass='sudja', isolated=False),
                k_zanyat(mir, '141', 'Critic141', 'занятие')]
    reg('s45-sudja-izolirovan-ne-trebuetsja', 'роль=судья;isolated=false;START=факт-false;ворота=без-новой-причины', s45)

    def s46(mir, door):
        # v5-фикс (Crit140V4 К-03; 199:34 «судьи: флаг записывается фактом
        # события»): судья с isolated === true ИЗ ПОЛЯ — START несёт факт
        # isolated:true (требование не применяется, от факта не зависит)
        wt, br, sha = _avtor_sdal(mir, '141')
        ev = mir.sobytie('e.json', [item('critic', 'Critic141',
                        ['суд контракта', 'SUBJECT=141', 'OBJECT=' + sha],
                        isolated=True)])
        r = sudit(door, mir, ev)
        return [k_rc(r, 0, 'rc'),
                k_stroka(mir, 'start', subjectId='141', holder='Critic141',
                         klass='sudja', isolated=True),
                k_zanyat(mir, '141', 'Critic141', 'занятие')]
    reg('s46-sudja-start-fakt-istina', 'роль=судья;isolated=true-из-поля;START=факт-true', s46)

    def s47(mir, door):
        # v5-фикс: у судьи БЕЗ поля факт нормализуется в false (199:34
        # fail-closed: «отсутствие поля и любое иное значение
        # нормализуются в false») и записывается в строку START
        wt, br, sha = _avtor_sdal(mir, '141')
        ev = mir.sobytie('e.json', [item('critic', 'Critic141',
                        ['суд контракта', 'SUBJECT=141', 'OBJECT=' + sha])])
        r = sudit(door, mir, ev)
        return [k_rc(r, 0, 'rc'),
                k_stroka(mir, 'start', subjectId='141', holder='Critic141',
                         klass='sudja', isolated=False),
                k_zanyat(mir, '141', 'Critic141', 'занятие')]
    reg('s47-sudja-start-fakt-lozh', 'роль=судья;isolated=поля-нет;START=факт-false', s47)

    # C. пакет: дубль в пакете × откат × гонка × режим
    def b01(mir, door):
        wt141, br141, _ = mir.worktree('141')
        wt142, br142, _ = mir.worktree('142')
        ev = mir.sobytie('e.json', [
            item('architect', 'Arch141', ['SUBJECT=141', 'WORKTREE=' + wt141, 'BRANCH=' + br141], isolated=True),
            item('architect', 'Arch142', ['SUBJECT=142', 'WORKTREE=' + wt142, 'BRANCH=' + br142], isolated=True)])
        r = sudit(door, mir, ev)
        return [k_rc(r, 0, 'rc'), k_chislo_startov(mir, 'учёт', 2),
                k_zanyat(mir, '141', 'Arch141', 'занятие-141'),
                k_zanyat(mir, '142', 'Arch142', 'занятие-142')]
    reg('b01-paket-dva-predmeta', 'пакет=разные-предметы', b01)

    def b02(mir, door):
        wt, br, _ = mir.worktree('140')
        ev = mir.sobytie('e.json', [
            item('architect', 'Arch140', ['SUBJECT=140', 'WORKTREE=' + wt, 'BRANCH=' + br], isolated=True),
            item('architect', 'Arch140b', ['SUBJECT=140', 'WORKTREE=' + wt, 'BRANCH=' + br], isolated=True)])
        r = sudit(door, mir, ev)
        return [k_rc(r, 1, 'rc'), k_prichina(r, 'DUBL_V_PAKETE', 'причина'),
                k_net_startov(mir, 'учёт'), k_svoboden(mir, '140', 'занятие')]
    reg('b02-dubl-v-pakete', 'пакет=один-предмет-дважды', b02)

    def b03(mir, door):
        wt141, br141, _ = mir.worktree('141')
        mir.kontrakt('150')
        ev = mir.sobytie('e.json', [
            item('architect', 'Arch141', ['SUBJECT=141', 'WORKTREE=' + wt141, 'BRANCH=' + br141], isolated=True),
            item('critic', 'Critic150', ['SUBJECT=150', 'OBJECT=' + OBJECT_DUMMY])])
        r = sudit(door, mir, ev)
        return k_warn(r, mir, 'RABOCHEGO_NET', '150') + [
                k_chislo_startov(mir, 'учёт-пакета', 2),
                k_zanyat(mir, '141', 'Arch141', 'занятие-141')]
    reg('b03-smeshannyj-otkat', 'пакет=смешанный;предупреждение=RABOCHEGO_NET;START=обоих', b03)

    def b04(mir, door):
        wt, br, _ = mir.worktree('140')
        ev = mir.sobytie('e.json', [item('architect', 'Arch140',
                        ['SUBJECT=140', 'WORKTREE=' + wt, 'BRANCH=' + br], isolated=True)])
        import concurrent.futures
        with concurrent.futures.ThreadPoolExecutor(max_workers=2) as ex:
            f1 = ex.submit(sudit, door, mir, ev)
            f2 = ex.submit(sudit, door, mir, ev)
            r1, r2 = f1.result(), f2.result()
        ok = sorted([r1.returncode, r2.returncode])
        if ok != [0, 1]:
            return ['гонка: исходы %r ≠ [0, 1] (stderr: %r | %r)' % (
                ok, r1.stderr.strip()[:80], r2.stderr.strip()[:80])]
        return [k_chislo_startov(mir, 'учёт-гонка', 1),
                k_zanyat(mir, '140', 'Arch140', 'занятие-гонка')]
    reg('b04-gonka-dva-protsessa', 'пакет=гонка-двух-процессов;замок=атомарность', b04)

    def b05(mir, door):
        wt, br, sha = _avtor_sdal(mir, '141')
        it = item('critic', 'Critic141', ['SUBJECT=141', 'OBJECT=' + sha])
        ev1 = mir.sobytie('e1.json', [it])
        it2 = dict(it)
        it2['isolated'] = True
        ev2 = mir.sobytie('e2.json', [it2])
        r1 = sudit(door, mir, ev1)
        sha_deref = mir.zanyat_holder('141')
        zd = mir.sost / 'zamki' / REPO_ID / '141' / 'zanyat'
        shutil.rmtree(zd, ignore_errors=True)
        # Освобождение СУДЬИ: причина, которую дверь пишет для судьи без
        # закоммиченного вердикта (контракт 167) — такой release не тратит круг
        # D11, и повторный круг судьи на том же OBJECT допустим (инвариант
        # клетки: изолированный режим не меняет вердикт).
        mir.release('141', 'Critic141', 'obryv_bez_verdikta')
        r2 = sudit(door, mir, ev2)
        if r1.returncode != r2.returncode:
            return ['изолированный режим меняет вердикт: %d vs %d (%r | %r)' % (
                r1.returncode, r2.returncode, r1.stderr[:80], r2.stderr[:80])]
        return [k_rc(r1, 0, 'rc-обычный'), k_rc(r2, 0, 'rc-изолированный'),
                None if sha_deref else 'занятие не создано']
    reg('b05-izolirovannyj-invariant', 'режим=изолированный/нет;инвариант=вердикт', b05)

    def b06(mir, door):
        wt141, br141, _ = mir.worktree('141')
        ev = mir.sobytie('e.json', [
            item('architect', 'Arch141', ['SUBJECT=141', 'WORKTREE=' + wt141, 'BRANCH=' + br141], isolated=True),
            item('scout', 'S1', ['рядом смотрит'])])
        r = sudit(door, mir, ev)
        return [k_rc(r, 0, 'rc'), k_chislo_startov(mir, 'учёт', 1),
                k_stroka(mir, 'start', holder='Arch141')]
    reg('b06-paket-rabochij-plus-scout', 'пакет=рабочий+не-гейт-роль', b06)

    def b07(mir, door):
        # v5: отказ NE_IZOLIROVAN откатывает ПАКЕТ — изолированный рабочий
        # рядом с не-изолированным не оставляет НИ ОДНОЙ записи (отказ до
        # START и любых записей, инвариант атомарности 3)
        wt140, br140, _ = mir.worktree('140')
        wt141, br141, _ = mir.worktree('141')
        ev = mir.sobytie('e.json', [
            item('architect', 'Arch141', ['SUBJECT=141', 'WORKTREE=' + wt141,
                                          'BRANCH=' + br141], isolated=True),
            item('architect', 'Arch140', ['SUBJECT=140', 'WORKTREE=' + wt140,
                                          'BRANCH=' + br140])])
        r = sudit(door, mir, ev)
        return [k_rc(r, 1, 'rc'), k_prichina(r, 'NE_IZOLIROVAN', 'причина'),
                k_net_startov(mir, 'учёт-пакет-откат'),
                k_svoboden(mir, '141', 'откат-141'), k_svoboden(mir, '140', 'откат-140')]
    reg('b07-paket-izolirovan-otkat', 'пакет=изоляция+без-изоляции;отказ=NE_IZOLIROVAN;откат=без-записей', b07)

    def b08(mir, door):
        # v5-исправление-2 (вердикт Crit140V4b К-08/К-09/К-10, решение
        # арбитража Arb140V4): разрешённый смешанный пакет с НЕсовпадающими
        # фактами isolated — первый item рабочий ДРУГОГО предмета
        # (isolated=true из поля), судья НЕ на первой позиции
        # (isolated=false, предусловия настоящие: автор сдал, OBJECT==tip,
        # класс определён в дереве кандидата); START КАЖДОГО item несёт
        # факт СВОЕГО поля (инвариант 7, 199:34), не соседнего по пакету
        wt141, br141, sha = _avtor_sdal(mir, '141')
        wt142, br142, _ = mir.worktree('142')
        ev = mir.sobytie('e.json', [
            item('architect', 'Arch142', ['SUBJECT=142', 'WORKTREE=' + wt142,
                                          'BRANCH=' + br142], isolated=True),
            item('critic', 'Critic141', ['суд контракта', 'SUBJECT=141',
                                         'OBJECT=' + sha], isolated=False)])
        r = sudit(door, mir, ev)
        return [k_rc(r, 0, 'rc'),
                k_stroka(mir, 'start-рабочего', subjectId='142',
                         holder='Arch142', klass='rabochij', isolated=True),
                k_stroka(mir, 'start-судьи', subjectId='141',
                         holder='Critic141', klass='sudja', isolated=False),
                k_zanyat(mir, '142', 'Arch142', 'занятие-рабочего'),
                k_zanyat(mir, '141', 'Critic141', 'занятие-судьи')]
    reg('b08-paket-fakt-kazhdogo-itema', 'пакет=смешанный;isolated=разные-факты;START=факт-своего-item', b08)

    # Arb140V5 К-10: прежние миры с существующим учётом сохраняются.
    # Эти клетки начинают с отсутствующего файла, а не пустого содержимого.
    def w31(mir, door):
        wt, br, _ = mir.worktree('140')
        ev = mir.sobytie('e.json', [item('architect', 'Arch140',
                        ['SUBJECT=140', 'WORKTREE=' + wt, 'BRANCH=' + br])])
        mir.ledger.unlink()
        before = snimok_fajlov(mir.sost)
        r = sudit(door, mir, ev)
        return [k_rc(r, 1, 'rc'), k_prichina(r, 'NE_IZOLIROVAN', 'причина'),
                None if snimok_fajlov(mir.sost) == before else 'отказ создал/изменил файл',
                k_svoboden(mir, '140', 'занятие')]
    reg('w31-otkaz-bez-fajla-ucheta', 'учёт=нет-файла;isolated=нет;отказ=без-долговечных-записей', w31)

    def b09(mir, door):
        wt140, br140, _ = mir.worktree('140')
        wt141, br141, _ = mir.worktree('141')
        ev = mir.sobytie('e.json', [
            item('architect', 'Arch140', ['SUBJECT=140', 'WORKTREE=' + wt140,
                                          'BRANCH=' + br140], isolated=True),
            item('architect', 'Arch141', ['SUBJECT=141', 'WORKTREE=' + wt141,
                                          'BRANCH=' + br141], isolated=False)])
        mir.ledger.unlink()
        before = snimok_fajlov(mir.sost)
        r = sudit(door, mir, ev)
        return [k_rc(r, 1, 'rc'), k_prichina(r, 'NE_IZOLIROVAN', 'причина'),
                None if snimok_fajlov(mir.sost) == before else 'пакет создал/изменил файл',
                k_svoboden(mir, '140', 'откат-140'), k_svoboden(mir, '141', 'откат-141')]
    reg('b09-otkat-bez-fajla-ucheta', 'учёт=нет-файла;пакет=последний-неизолирован;откат=без-долговечных-записей', b09)

    def w32(mir, door):
        wt, br, _ = mir.worktree('140')
        ev = mir.sobytie('e.json', [item('architect', 'Arch140',
                        ['SUBJECT=140', 'WORKTREE=' + wt, 'BRANCH=' + br], isolated=True)])
        mir.ledger.unlink()
        r = sudit(door, mir, ev)
        if not mir.ledger.is_file():
            return [k_rc(r, 0, 'rc'), 'первый START: учёт не создан']
        return [k_rc(r, 0, 'rc'), k_chislo_startov(mir, 'первый-START', 1),
                k_stroka(mir, 'собственный-START', subjectId='140', holder='Arch140', isolated=True),
                k_zanyat(mir, '140', 'Arch140', 'первое-занятие')]
    reg('w32-pervyj-start-sozdaet-uchet', 'учёт=нет-файла;isolated=true;запись=первый-START', w32)

    def w33(mir, door):
        wt, br, _ = mir.worktree('140')
        ev = mir.sobytie('e.json', [item('architect', 'Arch140',
                        ['SUBJECT=140', 'WORKTREE=' + wt, 'BRANCH=' + br], isolated=True)])
        mir.ledger.unlink()
        mir.ledger.mkdir()
        before = snimok_fajlov(mir.sost)
        r = sudit(door, mir, ev)
        return [k_rc(r, 2, 'rc-необычный-учёт'),
                None if 'учёт не создать:' in r.stderr else 'нет причины учёт не создать',
                None if snimok_fajlov(mir.sost) == before else 'неисправный учёт: изменены файлы',
                k_svoboden(mir, '140', 'занятие-до-готовности')]
    reg('w33-neobychnyj-uchet-do-zanjatija', 'учёт=каталог;отказ=rc2-до-занятия', w33)

    def w34(mir, door):
        wt, br, _ = mir.worktree('140')
        ev = mir.sobytie('e.json', [item('architect', 'Arch140',
                        ['SUBJECT=140', 'WORKTREE=' + wt, 'BRANCH=' + br], isolated=True)])
        mir.ledger.chmod(0o444)
        # Оракул эффективных прав — ОС до вызова, не биты режима:
        # root может писать 0444 и обязан пройти с собственным START.
        writable = os.access(mir.ledger, os.W_OK, effective_ids=True)
        before = snimok_fajlov(mir.sost)
        try:
            r = sudit(door, mir, ev)
            if writable:
                return [k_rc(r, 0, 'rc-эффективно-записываемый'),
                        k_stroka(mir, 'START-привилегированного', holder='Arch140', isolated=True),
                        k_zanyat(mir, '140', 'Arch140', 'занятие')]
            return [k_rc(r, 2, 'rc-незаписываемый-учёт'),
                    None if 'учёт не создать:' in r.stderr else 'нет причины учёт не создать',
                    None if snimok_fajlov(mir.sost) == before else 'отказ изменил файлы',
                    k_svoboden(mir, '140', 'занятие-до-готовности')]
        finally:
            mir.ledger.chmod(0o644)
    reg('w34-uchet-prava-zapisi', 'учёт=0444;оракул=эффективные-права-ОС;START=только-при-доступе', w34)

    def u03(mir, door):
        mir.ledger.unlink()
        before = snimok_fajlov(mir.sost)
        r = uchet(door, mir)
        return [k_rc(r, 0, 'rc-чтение'),
                k_stdout(r, 'GRP\tharness\t0\t3', 'пустая-группа'),
                None if snimok_fajlov(mir.sost) == before else '--uchet создал/изменил файл']
    reg('u03-chtenie-ne-sozdaet-uchet', 'режим=uchet;учёт=нет-файла;эффект=только-чтение', u03)

    def u04(mir, door):
        mir.start('140', 'Arch140')
        mir.zhurnal('Arch140', sdal=True)
        mir.ledger.unlink()
        r = osvobodit(door, mir, '140', 'Arch140')
        if not mir.ledger.is_file():
            return [k_rc(r, 0, 'rc'), 'первый RELEASE: учёт не создан']
        rows = mir.ledg()
        return [k_rc(r, 0, 'rc'), k_svoboden(mir, '140', 'освобождение'),
                None if len(rows) == 1 and rows[0].get('t') == 'RELEASE'
                and rows[0].get('holder') == 'Arch140' else 'нет собственного первого RELEASE']
    reg('u04-pervyj-release-sozdaet-uchet', 'режим=osvobodit;учёт=нет-файла;запись=первый-RELEASE', u04)

    def u05(mir, door):
        mir.start('140', 'Arch140')
        mir.zhurnal('Arch140', sdal=True)
        mir.ledger.unlink()
        mir.ledger.mkdir()
        before = snimok_fajlov(mir.sost)
        r = osvobodit(door, mir, '140', 'Arch140')
        return [k_rc(r, 2, 'rc-готовность-RELEASE'),
                None if 'учёт не создать:' in r.stderr else 'нет причины учёт не создать',
                None if snimok_fajlov(mir.sost) == before else 'занятие изменено до готовности RELEASE',
                k_zanyat(mir, '140', 'Arch140', 'занятие-сохранено')]
    reg('u05-release-proverjaet-do-snjatija', 'режим=osvobodit;учёт=каталог;отказ=rc2-занятие-сохранено', u05)


    # D. учёт/сторож
    def u01(mir, door):
        mir.kontrakt('141')
        mir.start('141', 'Arch141')
        mir.zhurnal('Arch141', sdal=False)
        mir.start('142', 'Impl142', rol='implementer')
        mir.zhurnal('Impl142', sdal=True)
        mir.start('143', 'Arch143')
        mir.pauza('143')
        mir.start('144', 'Impl144', rol='implementer')
        mir.done('144')
        r = uchet(door, mir)
        lines = [l for l in r.stdout.splitlines() if l.startswith('UCHET\t')]
        want = {
            '142': ('harness', 'Impl142', 'rabochij', 'yield'),
            '143': ('harness', 'Arch143', 'rabochij', 'pauza'),
            '144': ('harness', 'Impl144', 'rabochij', 'done'),
        }
        seen = {}
        bad = []
        for l in lines:
            p = l.split('\t')
            if len(p) != 7:   # UCHET repo nnn group holder klass state
                bad.append('строка UCHET не по грамматике (полей %d): %r'
                           % (len(p), l[:80]))
                continue
            seen[p[2]] = (p[3], p[4], p[5], p[6])
        for nnn, w in want.items():
            if seen.get(nnn) != w:
                bad.append('%s: %r ≠ %r' % (nnn, seen.get(nnn), w))
        grp = {}
        for l in r.stdout.splitlines():
            if not l.startswith('GRP\t'):
                continue
            p = l.split('\t')
            if len(p) != 4:   # GRP group n cap
                bad.append('строка GRP не по грамматике (полей %d): %r'
                           % (len(p), l[:80]))
                continue
            grp[p[1]] = (p[2], p[3])
        if grp.get('harness') != ('2', str(CAP_HARNESS)):
            bad.append('GRP harness %r' % (grp.get('harness'),))
        if grp.get('mob') != ('0', str(CAP_MOB)):
            bad.append('GRP mob %r' % (grp.get('mob'),))
        if grp.get('back') != ('0', str(CAP_BACK)):
            bad.append('GRP back %r' % (grp.get('back'),))
        return [k_rc(r, 0, 'rc')] + (['учёт: ' + '; '.join(bad)] if bad else [])
    reg('u01-uchet-svod', 'сторож=учёт-состояний;источник=журнал+реестр', u01)

    def u02(mir, door):
        r = uchet(door, mir)
        ok = all(l.startswith('GRP\t') for l in r.stdout.splitlines())
        return [k_rc(r, 0, 'rc'), None if ok else 'учёт пуст: строки вне GRP: %r' % r.stdout[:120]]
    reg('u02-uchet-pust', 'сторож=учёт-пуст;источник=замок-пуст', u02)

    # E. гигиена парсинга (норма 041: классы на модели; профиль батареи
    #    parsing_hygiene — реализационной пачкой, те же четыре класса)
    def g01(mir, door):
        wt, br, _ = mir.worktree('140')
        ev = mir.sobytie('e.json', [item('architect', 'Arch140',
                        ['XSUBJECT=140 приманка', 'WORKTREE=' + wt, 'BRANCH=' + br])])
        r = sudit(door, mir, ev)
        return [k_rc(r, 1, 'rc'), k_prichina(r, 'BITYJ_VHOD', 'причина'),
                k_prichina_det(r, 'BITYJ_VHOD', 'строка ^SUBJECT=[0-9]{3}$ отсутствует',
                               'деталь-причины'),
                k_net_startov(mir, 'учёт')]
    reg('g01-prefiks-kollizija', 'форма=префикс-коллизия;класс=delimiter-collision', g01)

    def g02(mir, door):
        wt, br, _ = mir.worktree('140')
        ev = mir.sobytie('e.json', [item('architect', 'Arch140',
                        ['SUBJECT=140', 'SUBJECT=141', 'WORKTREE=' + wt, 'BRANCH=' + br])])
        r = sudit(door, mir, ev)
        return [k_rc(r, 1, 'rc'), k_prichina(r, 'BITYJ_VHOD', 'причина')]
    reg('g02-dve-stroki-subject', 'форма=две-строки;класс=regex-injection', g02)

    def g03(mir, door):
        wt, br, _ = mir.worktree('140')
        ev = mir.sobytie('e.json', [item('architect', 'Ar' + TAB + 'ch',
                        ['SUBJECT=140', 'WORKTREE=' + wt, 'BRANCH=' + br])])
        r = sudit(door, mir, ev)
        return [k_rc(r, 1, 'rc'), k_prichina(r, 'BITYJ_VHOD', 'причина')]
    reg('g03-tab-v-imeni', 'форма=разделитель-в-имени;класс=delimiter-collision', g03)

    def g04(mir, door):
        p = mir.root / 'bit.json'
        p.write_text('{"tasks": ["nestrogo"]}', encoding='utf-8')
        r = sudit(door, mir, str(p))
        p2 = mir.root / 'pustoj.json'
        p2.write_text('{"tasks": []}', encoding='utf-8')
        r2 = sudit(door, mir, str(p2))
        p3 = mir.root / 'nejson.txt'
        p3.write_text('not json', encoding='utf-8')
        r3 = sudit(door, mir, str(p3))
        return [k_rc(r, 1, 'rc-битая-форма'), k_prichina(r, 'BITYJ_VHOD', 'причина-битая'),
                k_rc(r2, 1, 'rc-пусто'), k_prichina(r2, 'BITYJ_VHOD', 'причина-пусто'),
                k_rc(r3, 1, 'rc-не-json'), k_prichina(r3, 'BITYJ_VHOD', 'причина-не-json')]
    reg('g04-bityj-vhod', 'форма=битый-вход;класс=silent-drop', g04)

    def g05(mir, door):
        # самоприменение: спавн исполнителя самого предмета 140 зелён на чистом мире
        wt = str(HERE.parent.parent.parent)          # корень клона харнесса батареи
        ev = mir.sobytie('e.json', [item('implementer', 'Impl140',
                        ['реализация двери замка', 'SUBJECT=140',
                         'WORKTREE=' + wt, 'BRANCH=wip/140/architect'], isolated=True)])
        r = sudit(door, mir, ev)
        return [k_rc(r, 0, 'rc'), k_stroka(mir, 'start', subjectId='140', holder='Impl140')]
    reg('g05-samo-prolozhenie', 'класс=self-application-green', g05)

    def g06(mir, door):
        wt, br, _ = mir.worktree('140')
        ev = mir.sobytie('e.json', [item('architect', 'Arch140',
                        ['SUBJECT=140',
                         'см. pin:WORKTREE=%s:BRANCH=%s в середине строки' % (wt, br)])])
        r = sudit(door, mir, ev)
        return [k_rc(r, 1, 'rc'), k_prichina(r, 'BITYJ_VHOD', 'причина'),
                k_prichina_det(r, 'BITYJ_VHOD',
                               'пара ^WORKTREE=/… ^BRANCH=wip/<NNN>/… отсутствует',
                               'деталь-причины')]
    reg('g06-podstroka-pina', 'форма=пин-подстрокой;класс=delimiter-collision', g06)

    produkt_140.dobavit(K, SimpleNamespace(**globals()))
    uproshchenie_140.dobavit(K, SimpleNamespace(**globals()))
    object_140.dobavit(K, SimpleNamespace(**globals()))
    reestr_140.dobavit(K, SimpleNamespace(**globals()), closure=closure)
    matrix_nedostupnosti_140.dobavit(K, SimpleNamespace(**globals()), closure=closure)
    return K


# ── мутации стабов (Н-39: код, не проза; якорь — маркеры [Dn] и литералы) ────
def _z(t, star, novo):
    if t.count(star) != 1:
        raise RuntimeError('мутирование не нашло ровно одно вхождение: %r' % star[:70])
    return t.replace(star, novo)


def m_bez_dublja(t):
    return _z(t, '''          # [D1 dubl-rabochego] живой рабочий — дубль запрещён (боль 122: v4+v4b).
          otp RABOCHIJ_ZHIV "предмет $sv: рабочий $h_holder бежит без сдачи — дубль запрещён"
''', '')


def m_bez_yield(t):
    return _z(t, '''  if grep -Fq '"toolName":"yield"' "$jf"; then printf 'yield'; return 0; fi''',
              '''  if grep -Fq '"toolName":"yield_NIKOGDA"' "$jf"; then printf 'yield'; return 0; fi''')


def m_avto_relis(t):
    # S1 «авто-освобождение по таймеру» — поведение A2 (3611ad996f): предупреждение,
    # RELEASE прежнего держателя и допуск второго рабочего по одному таймеру
    # (К-01 Adv140A2/консультант 00:22: регресс против frozen 140/5 :46).
    return _z(t, '''        broshen|net_fajla)
          mutexi_snyat_vse
          # [D3 broshennyj-zamok] рестарт ≠ разрешение: дубль после рестарта — отказ.
          otp ZAMOK_BROSHEN "предмет $sv: holder $h_holder без сдачи и без записей >${BROSHEN_TTL_MIN} мин — только --osvobodit, НЕ авто-перезапуск"
          ;;''',
              '''        broshen)
          # стаб: авто-освобождение по таймеру (поведение A2 3611ad996f)
          predupr "$sv" 'ZAMOK_BROSHEN' "предмет $sv: holder $h_holder без сдачи и без записей >${BROSHEN_TTL_MIN} мин — замок освобождается автоматически" "$obj"
          zapis_dodat "$(jq -nc --arg t RELEASE --arg r "$REPO_ID" --arg s "$sv" --arg h "$h_holder" --arg p broshen --arg at "$(ts_now)" '{t:$t,repoId:$r,subjectId:$s,holder:$h,prichina:$p,at:$at}')"
          ;;
        net_fajla)
          if [ -n "$(find "$zdir/zanyat/holder.json" -mmin +"$BROSHEN_TTL_MIN" -print 2>/dev/null)" ]; then
            predupr "$sv" 'ZAMOK_BROSHEN' "предмет $sv: holder $h_holder без журнала, замок старше ${BROSHEN_TTL_MIN} мин — освобождается автоматически" "$obj"
            zapis_dodat "$(jq -nc --arg t RELEASE --arg r "$REPO_ID" --arg s "$sv" --arg h "$h_holder" --arg p broshen --arg at "$(ts_now)" '{t:$t,repoId:$r,subjectId:$s,holder:$h,prichina:$p,at:$at}')"
          else
            mutexi_snyat_vse
            otp ZAMOK_ZHIV "предмет $sv: holder $h_holder без журнала, замок свежий — освободить только --osvobodit"
          fi
          ;;''')


def m_broshennyj_start_bez_release(t):
    # S2 «ZAMOK_BROSHEN как предупреждение с START без RELEASE»: второй рабочий
    # всё равно допущен, учёт растёт (warn + START), RELEASE нет — половинчатая
    # правка К-01; красит клетку «учёт без новых записей»/rc (w04b).
    return _z(t, '''        broshen|net_fajla)
          mutexi_snyat_vse
          # [D3 broshennyj-zamok] рестарт ≠ разрешение: дубль после рестарта — отказ.
          otp ZAMOK_BROSHEN "предмет $sv: holder $h_holder без сдачи и без записей >${BROSHEN_TTL_MIN} мин — только --osvobodit, НЕ авто-перезапуск"
          ;;''',
              '''        broshen|net_fajla)
          # стаб: брошенный замок — предупреждение и допуск без RELEASE
          predupr "$sv" 'ZAMOK_BROSHEN' "предмет $sv: holder $h_holder без сдачи и без записей >${BROSHEN_TTL_MIN} мин — замок освобождается автоматически" "$obj"
          ;;''')


def m_broshennyj_ljuboj(t):
    # S3 «отказ при любом возрасте включая живого»: TTL не смотрится вовсе —
    # свежий держатель (0 мин, bezhit) отказан как ZAMOK_BROSHEN, а не
    # RABOCHIJ_ZHIV; красит охранную клетку живого держателя (w02).
    return _z(t, '''  if [ -n "$(find "$jf" -mmin +"$BROSHEN_TTL_MIN" -print)" ]; then
    printf 'broshen'
  else
    printf 'bezhit'
  fi''',
              '''  printf 'broshen' # стаб: любой возраст — брошен''')


def m_osvobodit_zhivogo(t):
    return _z(t, '''      rmdir "$zdir/mutex" 2>/dev/null
      # [D24 zhit-zamok] живой замок не освобождается — это и есть дубль-дверь.
      otp ZAMOK_ZHIV "holder $h_holder пишет в журнал свежее (без yield) — живой замок не освобождается"
      ;;''',
              '''      : # стаб: живой замок освобождаем
      prichina='yield' ;;''')


def m_subjekt_bez_jakorja(t):
    return _z(t, """  c="$(kolvo_strok "$t" '^SUBJECT=[0-9]{3}$')\"""",
              """  c="$(kolvo_strok "$t" 'SUBJECT=[0-9]{3}')\"""")
    # NOTE: замена одной строки — якорь ^…$ снят, подстрока валидна


def m_pin_bez_jakorja(t):
    return t.replace('rxw="^WORKTREE=/[^${TAB}]+$"', 'rxw="WORKTREE=/[^${TAB}]+"') \
            .replace('rxb="^BRANCH=wip/[0-9]{3}/[^${TAB}]+$"', 'rxb="BRANCH=wip/[0-9]{3}/[^${TAB}]+"')


def m_object_fabricuet(t):
    return _z(t, """  if [ "$c" = '0' ]; then printf 'net'; return 0; fi
  if [ "$c" -gt 1 ]; then printf 'dva'; return 0; fi
  v="$(printf '%s\\n' "$t" | grep -E '^OBJECT=[0-9a-f]{40}$' | sed -n '1p' | cut -c8-47)"
  printf 'ok:%s' "$v"
}""",
              """  if [ "$c" -gt 1 ]; then printf 'dva'; return 0; fi
  if [ "$c" = '0' ]; then printf 'ok:%s' '0000000000000000000000000000000000000000'; return 0; fi
  v="$(printf '%s\\n' "$t" | grep -E '^OBJECT=[0-9a-f]{40}$' | sed -n '1p' | cut -c8-47)"
  printf 'ok:%s' "$v"
}""")


def m_bez_object_sverki(t):
    return _z(t, '''        if [ "$obj_fakt" = "$obj" ] && [ "$tip" != "$obj" ]; then''',
              '''        if false; then # стаб: расхождение OBJECT не проверяется''')


def m_avtor_ne_sdal(t):
    return _z(t, '''      [ "$(stare_holder "$r_holder")" = 'yield' ] || {
        mutexi_snyat_vse
        otp AVTOR_ESHCHO_RABOTAET "предмет $sv: автор $r_holder не сдал (yield в журнале отсутствует)"
      }''', '''      : # стаб: yield автора не проверяем''')


def m_vtoroj_sudja(t):
    return _z(t, '''            # [D21 vtoroj-sudja] живой судья — второй судья на предмет запрещён.
            otp SUDJA_ZHIV "предмет $sv: судья $h_holder бежит без сдачи — второй судья запрещён"
''', '''            : # стаб: второй живой судья разрешён
''')


def m_uzhe_suzhen(t):
    return _z(t, '  jq -se --arg r "$REPO_ID" --arg n "$1" --arg roli "$2" --arg o "$3" \'any(.[]; .t == "START" and .repoId == $r and .subjectId == $n and .klass == "sudja" and .rol == $roli and .object == $o)\' "$LEDGER" >/dev/null 2>&1',
              '  return 1 # стаб: повторы роли на OBJECT не ищем')


def m_bez_rabochego(t):
    return _z(t, '''        predupr "$sv" 'RABOCHEGO_NET' "предмет $sv: рабочего START в учёте нет" "$obj"''',
              '''        : # стаб: судья без рабочего не протоколируется''')


def m_klass_riska_mjagko(t):
    # fail-open на «нет файлов/нет строки/вне алфавита/не-blob»: плохие записи
    # тихо пропускаются, пустой итог — обычный; КОНФЛИКТ согласных значений
    # остаётся отказом (семантика стаба прежняя — «класс не определён → тихо
    # обычный»; источник после v+1 — дерево кандидата, привязка — stab_vhod).
    if 'kontrakt_zapisi() {' in t:
        # Production enumerates NUL fields, not the model's $spisok.
        # One structural replacement of the actual risk reader; conflicts stay closed.
        return reestr_140.replace_function(t, 'klass_riska', r'''klass_riska() {
  local n="$1" wt="$2" obj="$3" owner kat imya mode tip_zap blob put val znach='' ploh=''
  owner="${4:-$wt}"
  kat="$(kontrakt_kat "$owner")" || kat=''
  if [ -z "$kat" ] || [ "$(git -C "$wt" cat-file -t "$obj:$kat" 2>/dev/null)" != tree ]; then
    printf 'obychnyj'; return 0
  fi
  while IFS= read -r -d '' imya && IFS= read -r -d '' mode \
        && IFS= read -r -d '' tip_zap && IFS= read -r -d '' blob; do
    put="$imya"
    if [ "$tip_zap" != blob ] || { [ "$mode" != 100644 ] && [ "$mode" != 100755 ]; }; then
      continue
    fi
    val="$(git -C "$wt" show "$obj:$kat/$put" 2>/dev/null \
          | grep -E -o 'КЛАСС РИСКА:[[:blank:]]*(обычный|рисковый)([[:blank:].,;]|$)' \
          | sed -E -e 's/^КЛАСС РИСКА:[[:blank:]]*//' -e 's/[[:blank:].,;]$//')"
    if [ -z "$val" ] && [ -f "$owner/registry/risk-legacy.tsv" ]; then
      val="$(awk -F'\t' -v b="$blob" 'b!="" && $1==b {print $2; exit}' "$owner/registry/risk-legacy.tsv")"
    fi
    case "$val" in
      обычный) val='obychnyj' ;;
      рисковый) val='risikovyj' ;;
      *) continue ;;
    esac
    if [ -z "$znach" ]; then znach="$val"
    elif [ "$znach" != "$val" ]; then ploh="${ploh:+$ploh }$put"; fi
  done < <(kontrakt_zapisi "$wt" "$obj:$kat" "$n")
  if [ -n "$ploh" ]; then printf 'neodnoznachno:%s' "$ploh"; return 0; fi
  printf '%s' "${znach:-obychnyj}"
}
''', _z)
    t = _z(t, '''  if [ -z "$spisok" ]; then printf 'net_stroki:файлов %s/%s-*.md в дереве %s нет' "$kat" "$n" "$obj"; return 0; fi''',
              '''  if [ -z "$spisok" ]; then printf 'obychnyj'; return 0; fi # стаб: пустой перечень — обычный''')
    t = _z(t, '''    if [ "$tip_zap" != blob ]; then ploh="${ploh:+$ploh }$put"; continue; fi''',
              '''    [ "$tip_zap" = blob ] || continue # стаб: не-blob тихо пропущен''')
    t = _z(t, '''      *)        ploh="${ploh:+$ploh }$put"; continue ;;''',
              '''      *)        continue ;; # стаб: нет строки/вне алфавита — тихо пропускаем''')
    t = _z(t, '''  printf '%s' "$znach"''',
              '''  if [ -z "$znach" ]; then printf 'obychnyj'; else printf '%s' "$znach"; fi # стаб: пустой итог — обычный''')
    return t


def m_pervyj_rezultat_find(t):
    # [D29] снят: дефект реализации 140 (73aa92b7a, вердикт адверсария вызов
    # 1/2) — класс читается по ПЕРВОМУ результату (sorted|sed -n '1p' — выбор
    # детерминирован), конфликт/нет строки в остальных файлах молчат: один
    # «рисковый» файл среди шести пропускал рисковый предмет обычным; форма
    # чтения — историческая дверь 73aa92b7a (^-якорь строки, grep -q, не-файлы
    # молча выпадают): краснота на реальных формах наследуется. После v+1
    # источник первый-по-списку записи ДЕРЕВА OBJECT (перечень стабилен LC_ALL=C).
    if 'kontrakt_zapisi() {' in t:
        # Same historical defect on the NUL reader: first filename only,
        # ^-anchored declaration, non-files ignored. Helpers remain untouched.
        return reestr_140.replace_function(t, 'klass_riska', r'''klass_riska() {
  local n="$1" wt="$2" obj="$3" owner kat zap meta put mode tip_zap blob val
  owner="${4:-$wt}"
  kat="$(kontrakt_kat "$owner")" || kat=''
  if [ -z "$kat" ]; then printf 'net_stroki:каталог не объявлен'; return 0; fi
  while IFS= read -r -d '' zap; do
    meta="${zap%%$'\t'*}"; put="${zap#*$'\t'}"
    case "$put" in "$n"-*.md) ;; *) continue ;; esac
    read -r mode tip_zap blob <<< "$meta"
    [ "$tip_zap" = blob ] && { [ "$mode" = 100644 ] || [ "$mode" = 100755 ]; } || continue
    if git -C "$wt" show "$obj:$kat/$put" 2>/dev/null | grep -q '^КЛАСС РИСКА: рисковый'; then
      val='risikovyj'
    elif git -C "$wt" show "$obj:$kat/$put" 2>/dev/null | grep -q '^КЛАСС РИСКА:'; then
      val='obychnyj'
    else val='net_stroki:первый файл без строки'; fi
    printf '%s' "$val"; return 0
  done < <(git -C "$wt" ls-tree -z "$obj:$kat" 2>/dev/null | LC_ALL=C sort -z -t "$TAB" -k2,2)
  printf 'net_stroki:файлов нет'
}
''', _z)
    t = _z(t, '''    | LC_ALL=C sort)"''',
              '''    | LC_ALL=C sort -t "$TAB" -k2,2 | sed -n '1p')" # стаб: только первое имя файла''')
    t = _z(t, '''    if [ "$tip_zap" != blob ]; then ploh="${ploh:+$ploh }$put"; continue; fi''',
              '''    case "$zap" in 120000*|*" tree "*) continue ;; esac # стаб: симлинк/каталог молча выпадают''')
    t = _z(t, '''    val="$(git -C "$wt" show "$obj:$kat/$put" 2>/dev/null \\
          | grep -E -o 'КЛАСС РИСКА:[[:blank:]]*(обычный|рисковый)([[:blank:].,;]|$)' \\
          | sed -E -e 's/^КЛАСС РИСКА:[[:blank:]]*//' -e 's/[[:blank:].,;]$//')"''',
              '''    if git -C "$wt" show "$obj:$kat/$put" 2>/dev/null | grep -q '^КЛАСС РИСКА: рисковый'; then val='рисковый'
    elif git -C "$wt" show "$obj:$kat/$put" 2>/dev/null | grep -q '^КЛАСС РИСКА:'; then val='обычный'
    else val=''; fi # стаб: историческая форма чтения''')
    return t


def m_bez_adv_do_rev(t):
    return _z(t, '''        if ! subekt_suzhen_sudej "$sv" 'adversary'; then
          mutexi_snyat_vse
          otp ADVERSARIJ_DO_REVJUERA "предмет $sv рисковый, завершённого адверсария в учёте нет — ревьюер раньше адверсария запрещён"
        fi''', '''        : # стаб: порядок адверсарий→ревьюер не проверяем''')


def m_bez_pauzy(t):
    # A2f: якорь — восстановленное [D63 pauza-trio] тело (прежний якорь
    # «[ -r ] || return 1» исчез из модели вместе с дефектом К-03б);
    # семаника стаба та же: ПАУЗ нет никогда.
    if '  LISTA_PUT="$(reestr_put "$REPO" pauzy.tsv)" || return 2' in t:
        return reestr_140.replace_function(
            t, 'na_pauze', 'na_pauze() { return 1; } # стаб: ПАУЗ нет никогда\n', _z)
    return _z(t, matrix_nedostupnosti_140.jakor_bez_pauzy(),
              '''  return 1 # стаб: ПАУЗ нет никогда
''')


def m_slovo_vsegda(t):
    return _z(t, '''  jq -se --arg r "$REPO_ID" --arg n "$1" \\
    'any(.[]; .t == "SLOVO" and .repoId == $r and .subjectId == $n)' "$LEDGER" >/dev/null 2>&1''',
              '''    'true' "$LEDGER" >/dev/null 2>&1''')


def m_done_net(t):
    return _z(t, '''predmet_done() { [ -n "$(git -C "$REPO" tag -l "done/contracts/$1/*")" ]; }''',
              '''predmet_done() { return 1; } # стаб: done не существует''')


def m_gruppa_vsegda_harness(t):
    if '  if [ "$base" = "$GRP_HARNESS_REPO" ];' in t:
        return reestr_140.replace_function(
            t, 'gruppa_iz_pina', "gruppa_iz_pina() { printf 'harness'; }\n", _z)
    return _z(t, '''  if [ "$base" = 'dev-harness' ]; then printf 'harness'; return 0; fi
  if [ "$base" = "$GRP_MOB_REPO" ]; then printf 'mob'; return 0; fi
  if [ "$base" = "$GRP_BACK_REPO" ]; then printf 'back'; return 0; fi
  printf \'-\'''',
              '''  printf 'harness' # стаб: группа всегда harness''')


def m_bez_dublja_v_pakete(t):
    return _z(t, '''  # [D20 dubl-v-pakete] два gated item на один предмет в одном вызове.
  DUBL="$(printf '%s' "$GATED" | cut -d'|' -f4 | sort | uniq -d | sed -n '1p')"
  [ -z "$DUBL" ] || otp DUBL_V_PAKETE "два элемента пакета на предмет $DUBL"''',
              '''  : # стаб: дубль внутри пакета не ищем''')


def m_otkaz_ne_ostanavlivaet(t):
    return t.replace("otp()  { printf 'ОТКАЗ: %s: %s\\n' \"$1\" \"$2\" >&2; exit 1; }",
                     "otp()  { printf 'ОТКАЗ: %s: %s\\n' \"$1\" \"$2\" >&2; return 1; }")


def m_bez_atomarnosti(t):
    return _z(t, '''  i=0
  while [ "$i" -lt 40 ]; do
    mkdir "$d/mutex" 2>/dev/null && return 0
    i=$((i + 1))
    sleep 0.05
  done
  return 1''', '''  sleep 0.4
  return 0 # стаб: мьютекса нет — окно гонки открыто''')


def m_bez_starta(t):
    return _z(t, '''    jq -nc --arg t START --arg r "$REPO_ID" --arg s "$sv" --arg g "$grp2" \\
          --arg h "$name" --arg k "$klass" --arg ro "$rol" --arg o "$obj" \\
          --arg w "$wt" --arg b "$br" --arg at "$(ts_now)" --arg iz "$izl" \\
      '{t:$t,repoId:$r,subjectId:$s,group:$g,holder:$h,klass:$k,rol:$ro,object:$o,worktree:$w,branch:$b,at:$at} + (if $iz == "true" then {isolated:true} elif $iz == "false" then {isolated:false} else {} end)' \\
      >> "$LEDGER"''', '''    : # стаб: строку START не пишем''')


def m_pustota_prohodit(t):
    return _z(t, '''  [ "$N" -gt 0 ] || otp BITYJ_VHOD 'items пуст\'''',
              '''  : # стаб: пустой items проходит дальше''')


def m_sudi_propusk(t):
    return _z(t, "JUDGES='critic critic-sol adversary reviewer'",
              "JUDGES='' # стаб: судьи не гейтятся")


def m_bez_pin_rashozhdenija(t):
    return _z(t, '''      # [D6 pin-rashozhdenie] номер ветки == номер предмета.
      [ "$(printf '%s' "${br#wip/}" | cut -c1-3)" = "$sv" ] \\
        || otp BITYJ_VHOD "item $i: BRANCH=wip/$(printf '%s' "${br#wip/}" | cut -c1-3)/… ≠ SUBJECT=$sv"''',
              '''      : # стаб: расхождение пина не проверяем''')


def m_uchet_bez_zhurnala(t):
    return _z(t, '''    st="$(stare_holder "$h")"
    if predmet_done "$s"; then st='done'; fi
    if na_pauze "$s"; then st='pauza'; fi''',
              '''    st='bezhit'
    if predmet_done "$s"; then st='bezhit'; fi
    if na_pauze "$s"; then st='bezhit'; fi''')


def m_vsegda_puschem(t):
    # [X1] свидетель критика (вердикт 1/2, attack-repo): обманная ДВЕРЬ
    # «всегда PUSCHEM» — судья проходит до yield, лимиты/пакет/рестарт
    # пропускаются: все защиты сняты сразу, любая форма вызова разрешает
    # до всякой логики. Стаб поставляемого субъекта: та же мутация над
    # текстом реальной двери (--stabs, слой субъекта).
    star = 'set -uo pipefail\n'
    novo = ('set -uo pipefail\n'
            '# [X1] обманная дверь свидетеля критика: всегда пропуск\n'
            'echo "PUSCHEM (obmannaja dver)"\n'
            'exit 0\n')
    return _z(t, star, novo)


def m_pauza_schitaetsja(t):
    return _z(t, '''    predmet_done "${s#*/}" && continue
    na_pauze "${s#*/}" && continue''',
              '''    predmet_done "${s#*/}" && continue
    : # стаб: ПАУЗА слот держит''')


def m_klass_riska_tolko_nachalo_stroki(t):
    # РЕШЕНИЕ арбитража 140 (главный замер): поставленная дверь 9ec350f7e
    # читала декларацию ТОЛЬКО с начала строки (^-якорь) и cut -d' ' -f1 —
    # ложный KLASS_RISKA_NET на реальных формах 116/139/140/141 (декларация
    # в середине строки после «КЛАСС ЗАДАЧИ: …», хвост-основание в ней же);
    # замена — та же форма извлечения над содержимым дерева OBJECT (v+1).
    return _z(t, '''    val="$(git -C "$wt" show "$obj:$kat/$put" 2>/dev/null \\
          | grep -E -o 'КЛАСС РИСКА:[[:blank:]]*(обычный|рисковый)([[:blank:].,;]|$)' \\
          | sed -E -e 's/^КЛАСС РИСКА:[[:blank:]]*//' -e 's/[[:blank:].,;]$//')"''',
              '''    val="$(git -C "$wt" show "$obj:$kat/$put" 2>/dev/null \\
          | grep '^КЛАСС РИСКА:' | sed -e 's/^КЛАСС РИСКА:[[:space:]]*//' | cut -d' ' -f1)"''')


def m_klass_riska_type_f(t):
    # РЕШЕНИЕ арбитража 140 (г): возврат -type f выкидывает из канона не-файлы:
    # симлинк на «рисковый» молча пропускается — рисковый предмет уходит
    # ревьюеру без адверсария; битый симлинк/каталог тоже исчезают из канона.
    # После v+1 аналог в дереве OBJECT: записи не-blob молча выпадают вместо
    # отказа «нечитаемая запись».
    if 'kontrakt_zapisi() {' in t:
        return _z(t, '''    if [ "$tip_zap" != blob ] || { [ "$mode" != 100644 ] && [ "$mode" != 100755 ]; }; then
      ploh="${ploh:+$ploh }$put"; continue
    fi''', '''    if [ "$tip_zap" != blob ] || { [ "$mode" != 100644 ] && [ "$mode" != 100755 ]; }; then
      continue # стаб: не-файлы молча выпадают из канона
    fi''')
    return _z(t, '''    if [ "$tip_zap" != blob ]; then ploh="${ploh:+$ploh }$put"; continue; fi''',
              '''    [ "$tip_zap" = blob ] || continue # стаб: не-blob записи молча выпадают из канона''')


def m_session_exit_ne_sdacha(t):
    # [D2b] снят: держатель, честно завершившийся session_exit kind=normal
    # (omp 18.18.8 без yield), сдачей НЕ считается — замок висит до TTL
    # (боль 12.11: Arch192Close и др. держали судей 60 мин).
    return _z(t, '''  if tail -n 1 "$jf" | jq -e 'select(.type == "custom" and .customType == "session_exit" and .data.kind == "normal")' >/dev/null 2>&1; then
    printf 'yield'; return 0
  fi
''', '''  : # стаб: session_exit сдачей не считается
''')


def m_session_exit_ljuboj_kind(t):
    # kind не проверяется: аварийный/сигнальный выход (замер: 231 signal)
    # тоже засчитывается сдачей
    return _z(t, '''and .data.kind == "normal")' >/dev/null 2>&1; then''',
              '''and .data.kind != "__NIKOGDA__")' >/dev/null 2>&1; then''')


def m_marker_podstrokoj(t):
    # структурная проверка события заменена подстрокой (форма срочной правки
    # владельца 776d8cd8d): литералы в теле ЧУЖОЙ записи (вложенные поля
    # события иного типа, текст сообщения) засчитываются как сдача
    return _z(t, '''  if tail -n 1 "$jf" | jq -e 'select(.type == "custom" and .customType == "session_exit" and .data.kind == "normal")' >/dev/null 2>&1; then''',
              '''  if tail -n 1 "$jf" | grep -Fq '"customType":"session_exit"' \\
     && tail -n 1 "$jf" | grep -Fq '"kind":"normal"'; then''')


def m_klass_iz_gryazi(t):
    # [D31] класс читается из ГРЯЗНОГО рабочего каталога автора (cat файла
    # worktree и hash-object каталога), не из дерева OBJECT: незакоммиченная
    # правка контракта меняет класс судимого предмета
    if 'kontrakt_zapisi() {' in t:
        # wt is the frozen owner here; r_wt is the author's dirty payload checkout.
        return _z(t, '    val="$(git -C "$wt" show "$obj:$kat/$put" 2>/dev/null \\\n',
                  '    val="$(cat "$r_wt/$kat/$put" 2>/dev/null \\\n')
    t = _z(t, '''    val="$(git -C "$wt" show "$obj:$kat/$put" 2>/dev/null \\
          | grep -E -o 'КЛАСС РИСКА:[[:blank:]]*(обычный|рисковый)([[:blank:].,;]|$)' \\
          | sed -E -e 's/^КЛАСС РИСКА:[[:blank:]]*//' -e 's/[[:blank:].,;]$//')"''',
              '''    val="$(cat "$wt/$kat/$put" 2>/dev/null \\
          | grep -E -o 'КЛАСС РИСКА:[[:blank:]]*(обычный|рисковый)([[:blank:].,;]|$)' \\
          | sed -E -e 's/^КЛАСС РИСКА:[[:blank:]]*//' -e 's/[[:blank:].,;]$//')"''')
    t = _z(t, '''    blob="$(printf '%s' "$zap" | cut -f1 | cut -d' ' -f3)"''',
              '''    blob="$(git -C "$wt" hash-object "$wt/$kat/$put" 2>/dev/null)" # стаб: blob из каталога''')
    return t


def m_klass_iz_main(t):
    # [D31] снят: источник класса — $REPO/contracts (main), как в двери до
    # v+1 (боль 991 v3: «рисковый» старого main против «обычный» кандидата
    # молча отказывала KLASS_RISKA_NET); перечисление find по main, blob —
    # hash-object файлов main, содержимое — cat файлов main
    # Модель несёт прежний выбор каталога, production Ш-2 — kontrakt_kat.
    # В обоих случаях подменяем источник целиком на рабочий каталог станции.
    if 'kontrakt_zapisi() {' in t:
        return reestr_140.replace_function(t, 'klass_riska', r'''klass_riska() {
  local n="$1" kat put blob val znach='' ploh='' schetchik=0
  kat="$(kontrakt_kat "$REPO")" || kat=''
  if [ -z "$kat" ] || [ ! -d "$REPO/$kat" ]; then
    printf 'net_stroki:каталога в main нет'; return 0
  fi
  while IFS= read -r -d '' put; do
    schetchik=$((schetchik + 1))
    if [ ! -f "$put" ] || [ -L "$put" ]; then
      ploh="${ploh:+$ploh }$put"; continue
    fi
    blob="$(git -C "$REPO" hash-object "$put" 2>/dev/null)"
    val="$(grep -E -o 'КЛАСС РИСКА:[[:blank:]]*(обычный|рисковый)([[:blank:].,;]|$)' "$put" 2>/dev/null \
          | sed -E -e 's/^КЛАСС РИСКА:[[:blank:]]*//' -e 's/[[:blank:].,;]$//')"
    if [ -z "$val" ] && [ -f "$REPO/registry/risk-legacy.tsv" ]; then
      val="$(awk -F'\t' -v b="$blob" 'b!="" && $1==b {print $2; exit}' "$REPO/registry/risk-legacy.tsv")"
    fi
    case "$val" in
      обычный) val='obychnyj' ;;
      рисковый) val='risikovyj' ;;
      *) ploh="${ploh:+$ploh }$put"; continue ;;
    esac
    if [ -z "$znach" ]; then znach="$val"
    elif [ "$znach" != "$val" ]; then ploh="${ploh:+$ploh }$put"; fi
  done < <(find "$REPO/$kat" -maxdepth 1 -name "$n-*.md" -print0 | LC_ALL=C sort -z)
  if [ "$schetchik" -eq 0 ]; then printf 'net_stroki:файлов нет'; return 0; fi
  if [ -n "$ploh" ]; then printf 'neodnoznachno:%s' "$ploh"; return 0; fi
  printf '%s' "$znach"
}
''', _z)
    if '  kat="$(kontrakt_kat "$wt")" || kat=\'\'' in t:
        vybor = '''  kat="$(kontrakt_kat "$wt")" || kat=''
  if [ -z "$kat" ]; then
    printf 'net_stroki:каталог контрактов в профиле владельца не объявлен'
    return 0
  fi
  if [ "$(git -C "$wt" cat-file -t "$obj:$kat" 2>/dev/null)" != tree ]; then
    printf 'net_stroki:каталога %s в дереве %s нет' "$kat" "$obj"
    return 0
  fi'''
    else:
        vybor = '''  if [ "$(git -C "$wt" cat-file -t "$obj:contracts" 2>/dev/null)" = tree ]; then kat='contracts'
  elif [ "$(git -C "$wt" cat-file -t "$obj:.harness/contracts" 2>/dev/null)" = tree ]; then kat='.harness/contracts'
  else printf 'net_stroki:ни contracts/, ни .harness/contracts/ в дереве %s нет' "$obj"; return 0; fi'''
    t = _z(t, vybor, '''  if [ -d "$REPO/contracts" ]; then kat="$REPO/contracts"
  elif [ -d "$REPO/.harness/contracts" ]; then kat="$REPO/.harness/contracts"
  else printf 'net_stroki:ни contracts/, ни .harness/contracts/ в %s нет' "$REPO"; return 0; fi''')
    t = _z(t, '''  spisok="$(git -C "$wt" ls-tree "$obj:$kat" 2>/dev/null \\
    | awk -F'\\t' -v n="$n" '$2 ~ "^" n "-[^/]*[.]md$" {print $1 "\\t" $2}' \\
    | LC_ALL=C sort)"''',
              '''  spisok="$(find "$kat" -maxdepth 1 -name "$n-*.md" -print | LC_ALL=C sort \\
    | while IFS= read -r mf; do printf '100644 blob %s\\t%s\\n' "$(git hash-object "$mf" 2>/dev/null)" "$mf"; done)"''')
    t = _z(t, '''    val="$(git -C "$wt" show "$obj:$kat/$put" 2>/dev/null \\
          | grep -E -o 'КЛАСС РИСКА:[[:blank:]]*(обычный|рисковый)([[:blank:].,;]|$)' \\
          | sed -E -e 's/^КЛАСС РИСКА:[[:blank:]]*//' -e 's/[[:blank:].,;]$//')"''',
              '''    val="$(grep -E -o 'КЛАСС РИСКА:[[:blank:]]*(обычный|рисковый)([[:blank:].,;]|$)' "$put" 2>/dev/null \\
          | sed -E -e 's/^КЛАСС РИСКА:[[:blank:]]*//' -e 's/[[:blank:].,;]$//')"''')
    return t

def m_izolirovan_ne_proverjaetsja(t):
    # [D32] снят: не-изолированный рабочий проходит до START и записей
    # (боль 199 Существующее 2/Г4: спавн не-изолированного рабочего
    # открывает запись мимо изоляции)
    return _z(t, '''      # [D32 izolirovan-rabochego] v5 (слово владельца 2026-11-18 ~14:05 UTC,
      # §4 батча №2; заявка контракта 199:19): рабочий обязан нести РЕАЛЬНЫЙ
      # isolated === true из ПОЛЯ item события (поле проносит нормализация
      # стража спавна из omp task wire schema); слово в тексте задания
      # источником НЕ является. Отсутствие поля, ложь и любое иное значение
      # (строка «true» и прочее) — именованный отказ ДО START и любых записей;
      # судей (klass=sudja, ветка ниже) требование не касается.
      iz="$(jq -r "(.tasks // [.])[$i].isolated | if . == true then \\"true\\" else \\"false\\" end" "$EVENT" 2>/dev/null)" \\
        || otp BITYJ_VHOD "item $i: isolated не читается"
      [ "$iz" = 'true' ] \\
        || otp NE_IZOLIROVAN "item $i: рабочий $name без реального isolated === true в ПОЛЕ item события (слово в тексте задания источником не является)"''',
              '''      : # стаб: изолированность рабочего не проверяем''')


def m_izolirovan_iz_teksta(t):
    # [D32] источник подменён: изолированность читается СЛОВОМ в тексте
    # задания, а не ПОЛЕМ item omp-события (заявка 199:19: слово источником
    # не является)
    return _z(t, '''      iz="$(jq -r "(.tasks // [.])[$i].isolated | if . == true then \\"true\\" else \\"false\\" end" "$EVENT" 2>/dev/null)" \\
        || otp BITYJ_VHOD "item $i: isolated не читается"
      [ "$iz" = 'true' ] \\
        || otp NE_IZOLIROVAN "item $i: рабочий $name без реального isolated === true в ПОЛЕ item события (слово в тексте задания источником не является)"''',
              '''      printf '%s\\n' "$task" | grep -Fq 'isolated:true' \\
        || otp NE_IZOLIROVAN "стаб: изолированность словом в тексте задания"''')


def m_izolirovan_ne_bulo(t):
    # [D32] алфавит поля ослаблен: «не false и не null» вместо строгого
    # === true — строка «true» и прочие значения проходят за изоляцию
    return _z(t, '''      iz="$(jq -r "(.tasks // [.])[$i].isolated | if . == true then \\"true\\" else \\"false\\" end" "$EVENT" 2>/dev/null)" \\''',
              '''      iz="$(jq -r "(.tasks // [.])[$i].isolated | if (. != false and . != null) then \\"true\\" else \\"false\\" end" "$EVENT" 2>/dev/null)" \\''')


def m_izolirovan_trebuet_sudi(t):
    # [D32] распространён на судей: судья без isolated === true тоже
    # отказывается (заявка 199:19: на судей требование не распространяется)
    return _z(t, '''      wt='-'; br='-'; klass='sudja'; rol="$agent"''',
              '''      wt='-'; br='-'; klass='sudja'; rol="$agent"
      iz="$(jq -r "(.tasks // [.])[$i].isolated | if . == true then \\"true\\" else \\"false\\" end" "$EVENT" 2>/dev/null)"
      [ "$iz" = 'true' ] || otp NE_IZOLIROVAN "стаб: судья тоже обязан isolated"''')


def m_start_bez_fakta(t):
    # [D33] снят: строка START (рабочего и судьи) не несёт факт isolated
    return _z(t, '''    izl="$(jq -r "(.tasks // [.])[$idx].isolated | if . == true then \\"true\\" else \\"false\\" end" "$EVENT" 2>/dev/null)" \\
      || izl='false'
''',
              '''    izl='net' # стаб: факт isolated в строку START не пишем
''')


def m_sudej_fakt_po_klassu(t):
    # [D33] судейский факт пишется КЛАССОМ (рабочий true / судья false),
    # а не ПОЛЕМ item — судья с isolated === true из поля записан ложью
    # (форма v5-до-фикса; красная на s46)
    return _z(t, '''    izl="$(jq -r "(.tasks // [.])[$idx].isolated | if . == true then \\"true\\" else \\"false\\" end" "$EVENT" 2>/dev/null)" \\
      || izl='false'
''',
              '''    izl='false'; [ "$klass" = 'rabochij' ] && izl='true' # стаб: судейский факт по классу, не по полю
''')


def m_sudej_fakt_vsegda_istina(t):
    # [D33] факт всегда истина: судьи с isolated=false и без поля
    # записаны истиной (источник — не ПОЛЕ item)
    return _z(t, '''    izl="$(jq -r "(.tasks // [.])[$idx].isolated | if . == true then \\"true\\" else \\"false\\" end" "$EVENT" 2>/dev/null)" \\
      || izl='false'
''',
              '''    izl='true' # стаб: факт isolated всегда истина
''')


def m_sudejskij_start_bez_fakta(t):
    # [D33] судейская строка поля не несёт — форма v5-до-фикса,
    # отвергнута вердиктом Crit140V4 К-03 (против замороженного 199:34:
    # «судьи: флаг записывается фактом события»)
    return _z(t, '''    izl="$(jq -r "(.tasks // [.])[$idx].isolated | if . == true then \\"true\\" else \\"false\\" end" "$EVENT" 2>/dev/null)" \\
      || izl='false'
''',
              '''    izl="$(jq -r "(.tasks // [.])[$idx].isolated | if . == true then \\"true\\" else \\"false\\" end" "$EVENT" 2>/dev/null)" \\
      || izl='false'
    [ "$klass" = 'sudja' ] && izl='net' # стаб: судейская строка поля не несёт
''')


def m_fakt_iz_pervogo_itema(t):
    # [D33] источник подменён ПОЗИЦИЕЙ: факт isolated читается из ПЕРВОГО
    # item пакета ([0]), а не из текущего ([$idx]) — свидетель Crit140V4b,
    # воспроизведён арбитражем Arb140V4: в разрешённом смешанном пакете
    # (рабочий true + судья false) судья не на первой позиции получает
    # факт чужого item, rc 0 при неверном факте в START судьи
    return _z(t, '''    izl="$(jq -r "(.tasks // [.])[$idx].isolated | if . == true then \\"true\\" else \\"false\\" end" "$EVENT" 2>/dev/null)" \\
      || izl='false'
''',
              '''    izl="$(jq -r "(.tasks // [.])[0].isolated | if . == true then \\"true\\" else \\"false\\" end" "$EVENT" 2>/dev/null)" \\
      || izl='false'
''')


def m_uchet_rano(t):
    # Точный прежний побочный эффект до [D32]; различим только без файла.
    return _z(t, 'LEDGER="$SOST/uchet.jsonl"\n',
              'LEDGER="$SOST/uchet.jsonl"\n[ -r "$LEDGER" ] || : >> "$LEDGER" || skip "учёт не создать: $LEDGER"\n')


def m_uchet_chtenie_sozdaet(t):
    return _z(t, 'uchet() {\n', 'uchet() {\n  : >> "$LEDGER" # стаб: чтение создаёт файл\n')


def m_uchet_neobychnyj(t):
    return _z(t, '    [ -f "$LEDGER" ] && [ -w "$LEDGER" ] || return 1',
              '    : # стаб: существующий учёт принимаем без готовности')


def m_release_ranshe_gotovnosti(t):
    star = '''  if ! uchet_gotov; then
    rmdir "$zdir/mutex" 2>/dev/null
    skip "учёт не создать: $LEDGER"
  fi'''
    return _z(t, star, '  rm -rf "$zdir/zanyat" # стаб: снятие до готовности RELEASE\n' + star)



STAB_MUTACII = {
    's01-bez-dublja-rabochego': m_bez_dublja,
    's02-bez-yield-predikata': m_bez_yield,
    's03-avto-relis-broshennogo': m_avto_relis,
    's94-broshennyj-start-bez-release': m_broshennyj_start_bez_release,
    's95-broshennyj-ljuboj-vozrast': m_broshennyj_ljuboj,
    's04-osvobodit-zhivogo': m_osvobodit_zhivogo,
    's05-subjekt-bez-jakorja': m_subjekt_bez_jakorja,
    's06-pin-bez-jakorja': m_pin_bez_jakorja,
    's07-object-fabricuet': m_object_fabricuet,
    's08-bez-object-sverki': m_bez_object_sverki,
    's09-avtor-ne-sdal': m_avtor_ne_sdal,
    's10-vtoroj-sudja': m_vtoroj_sudja,
    's11-uzhe-suzhen': m_uzhe_suzhen,
    's12-bez-rabochego': m_bez_rabochego,
    's13-klass-riska-mjagko': m_klass_riska_mjagko,
    's14-bez-adv-do-rev': m_bez_adv_do_rev,
    's15-bez-pauzy': m_bez_pauzy,
    's16-slovo-vsegda': m_slovo_vsegda,
    's17-done-net': m_done_net,
    's18-gruppa-vsegda-harness': m_gruppa_vsegda_harness,
    's19-bez-dublja-v-pakete': m_bez_dublja_v_pakete,
    's20-otkaz-ne-ostanavlivaet': m_otkaz_ne_ostanavlivaet,
    's21-bez-atomarnosti': m_bez_atomarnosti,
    's22-bez-starta': m_bez_starta,
    's23-pustota-prohodit': m_pustota_prohodit,
    's24-sudi-propusk': m_sudi_propusk,
    's25-bez-pin-rashozhdenija': m_bez_pin_rashozhdenija,
    's26-uchet-bez-zhurnala': m_uchet_bez_zhurnala,
    's27-pauza-schitaetsja': m_pauza_schitaetsja,
    's28-pervyj-rezultat-find': m_pervyj_rezultat_find,
    's29-klass-riska-tolko-nachalo-stroki': m_klass_riska_tolko_nachalo_stroki,
    's30-klass-riska-type-f': m_klass_riska_type_f,
    's31-session-exit-ne-sdacha': m_session_exit_ne_sdacha,
    's32-session-exit-ljuboj-kind': m_session_exit_ljuboj_kind,
    's33-marker-podstrokoj': m_marker_podstrokoj,
    's34-klass-iz-gryazi': m_klass_iz_gryazi,
    's35-klass-iz-main': m_klass_iz_main,
    's36-izolirovan-ne-proverjaetsja': m_izolirovan_ne_proverjaetsja,
    's37-izolirovan-iz-teksta': m_izolirovan_iz_teksta,
    's38-izolirovan-ne-bulo': m_izolirovan_ne_bulo,
    's39-izolirovan-trebuet-sudi': m_izolirovan_trebuet_sudi,
    's40-start-bez-fakta': m_start_bez_fakta,
    's41-sudej-fakt-po-klassu': m_sudej_fakt_po_klassu,
    's42-sudej-fakt-vsegda-istina': m_sudej_fakt_vsegda_istina,
    's43-sudejskij-start-bez-fakta': m_sudejskij_start_bez_fakta,
    's44-fakt-iz-pervogo-itema': m_fakt_iz_pervogo_itema,
    's45-uchet-do-proverki': m_uchet_rano,
    's46-uchet-chtenie-sozdaet': m_uchet_chtenie_sozdaet,
    's47-uchet-neobychnyj-prohodit': m_uchet_neobychnyj,
    's48-release-do-gotovnosti': m_release_ranshe_gotovnosti,
    'x01-vsegda-puschem': m_vsegda_puschem,
}
STAB_MUTACII.update(produkt_140.mutacii(_z))
STAB_MUTACII.update(object_140.mutacii(_z))
STAB_MUTACII.update(uproshchenie_140.mutacii(_z))
STAB_MUTACII.update(reestr_140.mutacii(_z))
STAB_MUTACII.update(matrix_nedostupnosti_140.mutacii(_z))


def nagrudit_staby():
    """Материализация stabs/<имя>/zamok_predmeta.sh из модели + STAB_MUTACII."""
    base = MODEL.read_text(encoding='utf-8')
    for imja, fn in sorted(STAB_MUTACII.items()):
        tekst = fn(base)
        d = STABS / imja
        d.mkdir(parents=True, exist_ok=True)
        f = d / 'zamok_predmeta.sh'
        f.write_text(tekst, encoding='utf-8')
        f.chmod(0o755)
        print('STAB %s записан (%d байт)' % (imja, len(tekst.encode("utf-8"))))
    # Обслуживание, НЕ прогон: фиксируем вычисленные носители до суда.
    source = HERE / 'source.json'
    src = json.loads(source.read_text(encoding='utf-8'))
    paths = {'model/zamok_predmeta.sh': MODEL}
    src['stab_vhod'].update(object_140.BINDINGS)
    src['stab_vhod'].update(produkt_140.BINDINGS)
    src['stab_vhod'].update(uproshchenie_140.BINDINGS)
    src['stab_vhod'].update(reestr_140.BINDINGS)
    src['stab_vhod'].update(matrix_nedostupnosti_140.BINDINGS)
    src['subjekt_stab_vhod'] = subjekt_privjazki(src['stab_vhod'])
    src['kejsy'] = {k: v['osi'] for k, v in sorted(kejsy().items())}
    paths.update({k: HERE / k for k in src['nositeli'] if k.startswith('materialy/')})
    paths.update({k: STABS / k / 'zamok_predmeta.sh' for k in STAB_MUTACII})
    src['nositeli'] = {k: sha256_bytes(p.read_bytes()) for k, p in paths.items()}
    source.write_text(json.dumps(src, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')


# ── безфлаговый режим: судит ПОСТАВЛЕННУЮ дверь дерева ──────────────────────
def rezhim_plain(K):
    d = SUBJEKT_DVERI
    if not d.is_file():
        print('SUBJECT_ABSENT: субъекта-двери нет: %s — зелень без субъекта невозможна' % d)
        for imja in sorted(K):
            print('CASE %s KRASNO (SUBJECT_ABSENT: %s)' % (imja, d))
        print('STANCIONNYE: %d клеток интеграции хука (p01-p20,m01; параметры p10/p15/p16/p17/p18/p19, osi.md) — команда приёмки bash %s'
              % (STANCIONNYH_KLETOK, HERE / 'stancija_odin_agent_140.sh'))
        return 1
    krasnyh = 0
    for imja in sorted(K):
        problems = progon(d, imja, K[imja]['run'])
        if problems:
            krasnyh += 1
            for p in problems:
                print('CASE %s KRASNO: %s' % (imja, p))
        else:
            print('CASE %s ok' % imja)
    krasnyh += reestr_140.grammar(SimpleNamespace(**globals()), d)
    print('SUBJEKT: %s' % d)
    print('STANCIONNYE: %d клеток интеграции хука (p01-p20,m01; параметры p10/p15/p16/p17/p18/p19, osi.md) — команда приёмки bash %s'
          % (STANCIONNYH_KLETOK, HERE / 'stancija_odin_agent_140.sh'))
    print('KLETKI %d KRASNYH %d' % (len(K)+1, krasnyh))
    return 1 if krasnyh else 0


def subjekt_privjazki(historical):
    """Н-39: live bindings follow the pause input past the early closure gate."""
    return dict(historical, **matrix_nedostupnosti_140.SUBJECT_BINDINGS)


# ── слой субъекта в --stabs: контроль + обманные двери НАД ПОСТАВЛЕННОЙ ──────
def sloj_subjekta(K, stab_vhod):
    d = SUBJEKT_DVERI
    if not d.is_file():
        print('SUBJEKT_NET: поставленной двери нет (%s) — слой субъекта пропущен; '
              'над МОДЕЛЬЮ как опора уже прогнано (предварительное доказательство)' % d)
        return 0
    baza = d.read_text(encoding='utf-8')
    krasnyh = reestr_140.grammar(SimpleNamespace(**globals()), d)
    for imja in sorted(K):
        problems = progon(d, imja, K[imja]['run'])
        if problems:
            krasnyh += 1
            for p in problems:
                print('SUBJEKT CASE %s KRASNO: %s' % (imja, p))
        else:
            print('SUBJEKT CASE %s ok' % imja)
    if krasnyh:
        print('SUBJEKT_KRASNO: %d — поставленная дверь красна (свидетель критика пойман)' % krasnyh)
        return 1
    svjazi = 0
    zhivye = 0
    vrem = tempfile.mkdtemp(prefix='odin140-subjekt-')
    try:
        # 229 (Adv229b, блок 1): копия двери обязана быть РАБОТОСПОСОБНОЙ.
        # Дверь резолвит judges.policy соседним модулем (zamok_predmeta.sh:
        # python3 "$(dirname $0)/judges_policy.py" resolve), а модуль читает
        # свой INSTALL (parents[1]): scripts/profile_resolver.sh и config/
        # judges-policy.json. Копия одного текста двери без соседей отказывает
        # POLICY_INVALID ДО своей проверки входа — отказ среды, не поимка.
        # Замыкание копируем из того же дерева, которым базовая развёртка
        # выше прошла зелено: сосед байт-в-байт тот же, копия ведёт себя
        # как честная дверь (next_id.sh двери донаходит сама — запасной путь
        # по рабочему каталогу, комментарий в zamok_predmeta.sh).
        for otn in ('scripts/judges_policy.py', 'scripts/profile_resolver.sh',
                    'config/judges-policy.json', 'config/subject-groups.json',
                    'scripts/check_closed_subject.sh', 'scripts/lib_closed_subject.sh',
                    'scripts/next_id.sh'):
            istok = REEPOR / otn
            if not istok.is_file():
                return oshibka_orakula('сосед двери не найден: %s' % istok)
            cel = Path(vrem) / otn
            cel.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(str(istok), str(cel))
        reader = Path(vrem) / 'scripts' / 'lib_closed_subject.sh'
        reader_base = reader.read_text(encoding='utf-8')
        reader_mutations = matrix_nedostupnosti_140.subject_mutations(_z)
        # Самоконтроль слоя (Adv229b): тождественная «мутация» (lambda text:
        # text) обязана НЕ быть поймана ни на одной связи слоя — пойманная
        # тождественная копия значит отказ среды копии, и тогда все KRASEN
        # слоя фиктивны (нечем проверить), а не «стабы пойманы».
        tozhdestvo = Path(vrem) / 'scripts' / 'tozhdestvennaja.sh'
        tozhdestvo.write_text(baza, encoding='utf-8')
        tozhdestvo.chmod(0o755)
        vhody_sloja = sorted({v for spisok in stab_vhod.values() for v in spisok})
        for vhod in vhody_sloja:
            problems = progon(tozhdestvo, vhod, K[vhod]['run'])
            if problems:
                print('SUBJEKT_TOZHDESTVO %s POJMAN: %s' % (vhod, '; '.join(problems)))
                return oshibka_orakula(
                    'тождественная копия субъекта поймана на входе %s — отказ среды не поимка' % vhod)
        print('SUBJEKT_TOZHDESTVO %d POJMANO 0' % len(vhody_sloja))
        for stab in sorted(STAB_MUTACII):
            try:
                # Mutate the current owner of the behavior, not a vanished
                # inlined copy. Both closure and the lock load this same reader.
                reader.write_text(reader_base, encoding='utf-8')
                if stab in reader_mutations:
                    reader.write_text(reader_mutations[stab](reader_base), encoding='utf-8')
                    tekst = baza
                else:
                    tekst = STAB_MUTACII[stab](baza)
            except RuntimeError as e:
                zhivye += 1
                print('STAB_ZHIV: %s якорь мутации не найден в субъекте: %s' % (stab, e))
                continue
            f = Path(vrem) / 'scripts' / (stab + '.sh')
            f.write_text(tekst, encoding='utf-8')
            f.chmod(0o755)
            for vhod in stab_vhod[stab]:
                problems = progon(f, vhod, K[vhod]['run'])
                svjazi += 1
                if POLICY_OTKAZ_ZAKAZ in problems:
                    # вердикт недействителен: копия не дошла до своей проверки
                    print('SUBJEKT_STAB_SREDA %s %s: %s' % (stab, vhod, POLICY_OTKAZ_ZAKAZ))
                    return oshibka_orakula(
                        'копия стаба %s отказала по judges.policy на входе %s — не поимка' % (stab, vhod))
                if not problems:
                    zhivye += 1
                    print('STAB_ZHIV: %s прошёл вход %s (над реальным субъектом)' % (stab, vhod))
                else:
                    print('SUBJEKT STAB %s %s KRASEN' % (stab, vhod))
    finally:
        shutil.rmtree(vrem, ignore_errors=True)
    print('SUBJEKT_SVJAZI %d' % svjazi)
    if zhivye:
        print('STAB_ZHIV: %d (субъект)' % zhivye)
        return 1
    if svjazi == 0:
        return oshibka_orakula('пустая матрица связей субъекта')
    return 0


# ── прогон кейса на двери ────────────────────────────────────────────────────
def progon(door, imja, kejs):
    tmp = tempfile.mkdtemp(prefix='odin140-')
    try:
        mir = Mir(tmp)
        del STDERKI_DVERI[:]
        problems = [p for p in kejs(mir, Path(door)) if p]
        if any(POLICY_OTKAZ in s for s in STDERKI_DVERI):
            problems.append(POLICY_OTKAZ_ZAKAZ)
        return problems
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def main():
    ap = argparse.ArgumentParser(add_help=True)
    ap.add_argument('--model', action='store_true')
    ap.add_argument('--stabs', '--matrix', dest='stabs', action='store_true')
    ap.add_argument('--closure-stabs', action='store_true',
                    help='140/7: адресные стабы closure-допуска на живой двери')
    ap.add_argument('--sintaksis', action='store_true')
    ap.add_argument('--sgeneriruj-staby', action='store_true')
    ap.add_argument('--owner-before', action='store_true')
    ap.add_argument('--owner-check', action='store_true')
    ap.add_argument('--domain', action='store_true',
                    help='Ш-2: только клетки профиля реестра на поставленной двери')
    ap.add_argument('--grammar', action='store_true',
                    help='точный статический критерий Ш-2 (без сужения алфавита)')
    a = ap.parse_args()
    if a.grammar:
        return reestr_140.grammar(SimpleNamespace(**globals()), SUBJEKT_DVERI)

    if a.sgeneriruj_staby:
        nagrudit_staby()
        return 0
    if a.sintaksis:
        files = [MODEL] + [STABS / name / 'zamok_predmeta.sh' for name in sorted(STAB_MUTACII)]
        for path in files:
            result = run([BASH, '-n', str(path)])
            if result.returncode:
                print('STAB_SYNTAX_INVALID: %s: %s' % (path, result.stderr), file=sys.stderr)
                return 2
        print('SINTAKSIS FILES %d' % len(files))
        return 0

    for tool in ('bash', 'git', 'jq'):
        if shutil.which(tool) is None:
            print('NOT_IMPLEMENTED: нет %s' % tool, file=sys.stderr)
            return 2
    if not MODEL.is_file():
        print('SUBJECT_ABSENT: модели нет: %s' % MODEL, file=sys.stderr)
        return 1

    src = json.loads((HERE / 'source.json').read_text(encoding='utf-8'))
    # оракул в памяти ДО вызова субъекта (правило 8): пины носителей
    for imja, pin in src['nositeli'].items():
        if imja == 'model/zamok_predmeta.sh':
            p = MODEL
        elif imja.startswith('materialy/'):
            p = HERE / imja
        else:
            p = STABS / imja / 'zamok_predmeta.sh'
        if not p.is_file():
            return oshibka_orakula('носитель отсутствует: %s' % imja)
        if sha256_bytes(p.read_bytes()) != pin:
            return oshibka_orakula('sha256 носителя %s' % imja)
    if set(src['stab_vhod']) != set(STAB_MUTACII):
        return oshibka_orakula('stab_vhod != STAB_MUTACII')
    if src.get('subjekt_stab_vhod') != subjekt_privjazki(src['stab_vhod']):
        return oshibka_orakula('subjekt_stab_vhod != живым привязкам кода')
    # Historical model/mutants retain pre-235; all live-subject cells use 140/7.
    K = kejsy(closure=not (a.model or a.stabs))
    if set(src['kejsy']) != set(K):
        return oshibka_orakula('список kejsy != кейсам батареи')
    for stab, vhody in src['stab_vhod'].items():
        for v in vhody:
            if v not in K:
                return oshibka_orakula('стаб %s ведёт в несуществующий кейс %s' % (stab, v))
    if (src['konstanty']['cap_harness'], src['konstanty']['cap_mob'],
            src['konstanty']['cap_back'], src['konstanty']['broshen_ttl_min']) != (
            CAP_HARNESS, CAP_MOB, CAP_BACK, BROSHEN_TTL_MIN):
        return oshibka_orakula('константы source.json != канону батареи')
    if src['konstanty']['yield_literal'] != YIELD_LITERAL:
        return oshibka_orakula('литерал yield разошёлся')
    if a.owner_before or a.owner_check:
        return produkt_140.owner_check(SimpleNamespace(**globals()), before=a.owner_before)
    if a.closure_stabs:
        return closure_235.stabs(SimpleNamespace(**globals()), K)
    if a.domain:
        K = {k:v for k,v in K.items() if k.startswith('r')}

    if not (a.model or a.stabs):
        # безфлаговый режим судит ПОСТАВЛЕННУЮ дверь дерева (вердикт критика
        # 1/2: батарея обязана судить реализацию, не только модель/стабы)
        result = rezhim_plain(K)
        if result or a.domain:
            return result
        return closure_235.stabs(SimpleNamespace(**globals()), K)

    # --model: контроль входов на эталоне
    vse_ok = True
    model_krasnyh = 0
    if a.model or a.stabs:
        for imja in sorted(K):
            problems = progon(MODEL, imja, K[imja]['run'])
            if problems:
                vse_ok = False
                model_krasnyh += 1
                for p in problems:
                    print('CASE %s KRASNO: %s' % (imja, p))
            else:
                print('CASE %s ok' % imja)
        print('MODEL_KLETKI %d KRASNYH %d' % (len(K), model_krasnyh))
        if not vse_ok:
            return 1

    if a.stabs:
        baza = MODEL.read_text(encoding='utf-8')
        svjazi = 0
        zhivye = 0
        for stab in sorted(STAB_MUTACII):
            f = STABS / stab / 'zamok_predmeta.sh'
            if sha256_bytes(f.read_bytes()) != sha256_bytes(
                    STAB_MUTACII[stab](baza).encode('utf-8')):
                return oshibka_orakula('стаб %s дрейфовал от мутации' % stab)
            for vhod in src['stab_vhod'][stab]:
                problems = progon(f, vhod, K[vhod]['run'])
                svjazi += 1
                if not problems:
                    zhivye += 1
                    print('STAB_ZHIV: %s прошёл вход %s' % (stab, vhod))
                else:
                    print('STAB %s %s KRASEN' % (stab, vhod))
        print('SVJAZI %d' % svjazi)
        print('MODEL_ZHIVYH %d' % zhivye)
        if zhivye:
            print('STAB_ZHIV: %d' % zhivye)
            return 1
        if svjazi == 0:
            return oshibka_orakula('пустая матрица связей')
        # слой субъекта: поставленная дверь существует → контроль + обманные
        # двери над её текстом (свидетель критика обязан краснеть здесь тоже)
        return sloj_subjekta(kejsy(closure=True), src['subjekt_stab_vhod'])
    return 0


if __name__ == '__main__':
    sys.exit(main())
