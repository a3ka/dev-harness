#!/usr/bin/env python3
# БАРЬЕР-ГУАРД контракта 211 (§ПРОВОДКА): судит дверь замка предмета
# scripts/zamok_predmeta.sh — [D64 bootstrap-sudej]: судья РЕАЛИЗАЦИИ
# (reviewer/adversary) при недоступном закреплённом frozen (frozen_predmeta
# отказал) читает класс риска из ДЕРЕВА OBJECT по УДОСТОВЕРЕННОМУ локальному
# frozen-тегу НОВОЙ версии предмета (аннотированный тег; коммит заморозки —
# предок OBJECT; блобы contracts/<NNN>-*.md в OBJECT и в заморозке равны
# побайтно). Промах — прежнее поведение (KLASS_RISKA_NET → предмет
# рисковый). critic — как прежде (D52); порядок судей рискового не меняется.
# Эталон — model/zamok_predmeta.sh: дверь базы (HEAD 10ff5df41 — носитель
# реализации 208; scripts/zamok_predmeta.sh sha256 47de5c02…) + дельта D64
# (helpers, ветвь, 4-й аргумент klass_riska); семья 208 зелена против модели
# как субъекта (--sosed-208); реализация несёт ту же семантику.
# Привязки стаб↔клетка — source.json:.stab_vhod, генерируются из кода (Н-39).
# Якорь — кратность 1; st58–st63 мутируют pinned production 5131664ec,
# st64–st67 — 211d (23bdfb3ba), st68 — 211e (07cd89297),
# st69 — 211f (51665ada0); предковость всех литералов проверяет piny_sverka.
# Оракул — source.json в памяти ДО вызова субъекта (правило 8); носители —
# sha256; рассинхрон множеств — rc 2 ORACLE_TAMPERED.
#
# Каждая клетка сравнивает rc, stdout И stderr ПОЛНОСТЬЮ байт-в-байт
# (арбитраж 208): ожидания фиксируются в памяти ДО вызова субъекта — и для
# модели, и для стабов, и для производственного слоя одинаково. Обе трубы
# субъекта захватываются БАЙТАМИ (subprocess без text=True), между захватом
# и сравнением нет ни декодирования, ни перевода строк, ни strip.
# Границы наблюдения — адресные стабы (GRANICY × TRUBY_VYHODA: ПРЕДУПРЕЖДЕНИЕ
# predupr, ОТКАЗ otp, PUSCHEM), привязки — source.json:.stab_vhod.
#
# Режимы:
#   (без флага) / --repo <корень>
#         субъект = <корень>/scripts/zamok_predmeta.sh (корень по умолчанию —
#         toplevel репозитория батареи). До реализации клетки bootstrap
#         красны (перечень поимённо), итог rc 1; нет субъекта — rc 1
#         SUBJECT_ABSENT с перечнем всех входов.
#   --model   контроль входов на эталоне, строгие ожидания вывода.
#   --stabs   контроль + матрица обманных стабов модели и pinned production
#         (ЖИВЫХ 0); якорь потерян или синтаксис сломан — rc 2.
#   --sgeneriruj-staby (обслуживание) материализует stabs/<имя>/ и
#         source.json (nositeli).
#   --sosed-208  модель как субъект семьи 208: в отдельном корне под $TMPDIR
#         scripts/zamok_predmeta.sh = модель побайтно, батарея 208 — её
#         штатным --repo <корень>; вывод и rc — её собственные.
#   --negativ-208  негатив к --sosed-208 (Б-2 Rev211 вызов 1): мутация
#         модели «kodovaja_granica — третья копия белого списка путей
#         вердиктов из базы ДО unification (glob .review/* вместо единого
#         предиката verdikt_put)», якорь кратности 1, обязана красить
#         РОВНО r31/r32 семьи 208 — иначе --sosed-208 не различает модель
#         актуальной базы от устаревшей (rc 1); якорь потерян либо сломан
#         синтаксис — rc 2 ORACLE_TAMPERED.
# Коды возврата: 0 — зелено; 1 — красная клетка либо STAB_ZHIV либо субъекта
# нет; 2 — нечем проверять (нет git/jq, ORACLE_TAMPERED, дрейф стабов/модели).
import argparse
from functools import cache
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
MODEL = HERE / 'model' / 'zamok_predmeta.sh'
STABS = HERE / 'stabs'
SOURCE = HERE / 'source.json'
KOREN = HERE.parents[2]  # корень репозитория батареи: fixtures/workshop_project/<пачка>
SOSED_208 = HERE.parent / 'zamok_object_predok_208' / 'red_zamok_object_predok_208.sh'

# негатив к --sosed-208: якорь (кратность 1) и мутация — третья копия белого
# списка путей вердиктов в kodovaja_granica возвращается к форме базы ДО
# unification (glob .review/*), ровно то расхождение, на котором критик
# вызов 1 поймал устаревшую модель (r31/r32)
JAKOR_NEG_208 = '    verdikt_put "$n" "$p" || return 0\n'
MUTACIJA_NEG_208 = ('    [[ "$p" =~ ^verdicts/(critic|adversary|review)/contracts-$n'
                     '(-[A-Za-z0-9._-]+)?\\.md$ \\\n'
                     '      || "$p" == .review/* ]] || return 0\n')
NEGATIV_208_KRASNYE = ['r31-review-txt-vperjod', 'r32-review-vlozhenyj-vperjod']

REPO_ID = 'dev-harness'
HARNESS_REMOTE = 'ssh://git@github.com/a3ka/dev-harness.git'
SUBJ = '211'
BAZA_D52 = '1ec47271534b8c468611ce26a7769eaeec298644'
BAZA_PRODUCTION = '5131664ec3cad043489ec6b3923c1e8a6716c559'
BAZA_PRODUCTION_211D = '23bdfb3ba26de5d4c880c734aa5f65d7bf6254b1'  # имя в ключе
BAZA_PRODUCTION_211E = '07cd89297dbd4b8d96efc044289d7a65b3f9d2dd'  # класс по пути (Impl211e)
BAZA_PRODUCTION_211F = '51665ada0935c0d4bbacc46b03cc57e1fa5d295c'  # mode вне порядка сверки
CHUZHIE_SUBEKTY = ('137', '209')  # миры НЕ-211: константа предмета наблюдаема (урок Adv208)
# Реальные POSIX/Git-имена: каждое — отдельная клетка отказа и честный
# эквивалентный вход. NUL и "/" не входят в алфавит basename Git.
IMENA_211 = (
    ('unicode', '211-риск.md'),
    ('probel', '211-risk space.md'),
    ('kavychka', '211-risk"quote.md'),
    ('backslash', '211-risk\\slash.md'),
    ('tab', '211-risk\ttab.md'),
    ('lf', '211-risk\nline.md'),
)

GIT_ENV = dict(os.environ)
GIT_ENV.update({
    'GIT_CONFIG_GLOBAL': '/dev/null',
    'GIT_CONFIG_SYSTEM': '/dev/null',
    'GIT_CONFIG_NOSYSTEM': '1',
    'LC_ALL': 'C',
})
# Adv211d Б-1 (К-08): сортировка перечня klass_riska обязана пинить LC_ALL=C
# (scripts/zamok_predmeta.sh:791) — порядок имён не зависит от локали
# окружения. Единственная не-C локаль станции с ИНЫМ порядком имён —
# en_US.utf8 (C.utf8 сравнивает кодовые точки, как C). Локали нет — клетка
# b55 отказывает именованным rc 2 LOKAL_NEDOSTUPNA, не молчаливым зелёным.
LOKAL_SDACHI = 'en_US.utf8'


def lokal_env():
    # окружение ДВЕРИ (базы и субъекта одинаково): не-C локаль, как у
    # честного вызова оркестратора; LC_ALL перекрывает LANG; мир строится
    # тем же герметичным GIT_ENV и от локали не зависит
    env = dict(GIT_ENV)
    env['LC_ALL'] = LOKAL_SDACHI
    return env


def lokal_dostupna():
    r = run(['locale', '-a'])
    return (r.returncode == 0
            and any(stroka.strip().lower() == LOKAL_SDACHI.lower()
                    for stroka in
                    r.stdout.decode('utf-8', 'replace').splitlines()))


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


def run(cmd, cwd=None, env=None, timeout=120):
    # БАЙТЫ на обеих трубах (арбитраж 208): без text=True — universal
    # newlines превращал бы CRLF/CR в LF до сравнения вывода субъекта
    return subprocess.run(cmd, capture_output=True, cwd=cwd,
                          env=env if env is not None else GIT_ENV,
                          timeout=timeout)


def plumbing(r):
    # вывод ИНСТРУМЕНТА мира (git plumbing: sha, путь) → str; к сравнению
    # вывода субъекта отношения не имеет
    return r.stdout.decode('utf-8', 'surrogateescape').strip()


def diag(b, predel=200):
    # ТОЛЬКО печать диагностик: декодирование с заменой, сравнения нет
    return (b or b'').decode('utf-8', 'replace').strip()[:predel]


# ── мир: состояние + журналы + реестр станции ───────────────────────────────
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

    def git(self, args):
        return run(['git', '-c', 'user.name=battery', '-c',
                    'user.email=b@t', '-c', 'commit.gpgsign=false'] + args,
                   cwd=str(self.repo))

    def stancija_teg(self, wt, subj, commit, versija='1', legkij=False,
                     imja_tega=None):
        # frozen-тег (обычно annotated) В РЕПОЗИТОРИИ ВЛАДЕЛЬЦА (станции);
        # строка реестра НЕ пишется — REPLACE ещё не влит (боль предмета);
        # imja_tega — точное имя тега (id/CONTRACT/<NNN> для минт-строки)
        r = self.git(['fetch', '-q', wt, commit])
        assert r.returncode == 0, r.stderr
        tag = imja_tega or 'frozen/contracts/%s/%s' % (subj, versija)
        if legkij:
            r = self.git(['tag', tag, commit])
        else:
            r = self.git(['tag', '-a', tag, '-m', 'fixture frozen', commit])
        assert r.returncode == 0, r.stderr
        return plumbing(self.git(['rev-parse', tag]))

    def stancija_stroka(self, subj, objsha):
        # строка реестра на HEAD станции (REPLACE влит/минт)
        registry = self.repo / 'registry/contracts.tsv'
        rows = registry.read_text().splitlines() if registry.exists() else []
        rows = [row for row in rows if not row.startswith(subj + ' → ')]
        if objsha is not None:
            rows = rows + [subj + ' → ' + objsha]
        registry.write_text(('\n'.join(rows) + '\n') if rows else '',
                            encoding='utf-8')
        self.git(['add', 'registry/contracts.tsv'])
        r = self.git(['commit', '-q', '-m', 'row ' + subj])
        assert r.returncode == 0, r.stderr

    def zhurnal(self, holder, sdal=False):
        f = self.zhurnaly / ('%s.jsonl' % holder)
        body = ('{"timestamp":"2026-11-23T10:00:00.000Z",'
                '"message":{"role":"assistant"}}\n')
        if sdal:
            body += ('{"type":"toolResult","toolCallId":"toolu_x",'
                     '"toolName":"yield",'
                     '"content":[{"type":"text","text":"Result submitted."}]}\n')
        f.write_text(body, encoding='utf-8')

    def start(self, nnn, holder, klass='rabochij', rol='architect',
              wt='-', branch='-', obj='-', zanyat=True, group='harness'):
        line = {'t': 'START', 'repoId': REPO_ID, 'subjectId': nnn,
                'group': group, 'holder': holder, 'klass': klass,
                'rol': rol, 'object': obj, 'worktree': wt, 'branch': branch,
                'at': '2026-11-23T10:00:00Z'}
        with self.ledger.open('a', encoding='utf-8') as fh:
            fh.write(json.dumps(line, ensure_ascii=False) + '\n')
        if zanyat:
            zd = self.sost / 'zamki' / REPO_ID / nnn / 'zanyat'
            zd.mkdir(parents=True, exist_ok=True)
            (zd / 'holder.json').write_text(
                json.dumps({'holder': holder, 'klass': klass, 'rol': rol,
                            'object': obj,
                            'startedAt': '2026-11-23T10:00:00Z'}) + '\n',
                encoding='utf-8')

    def release(self, nnn, holder, prichina='verdikt_zakommiten'):
        with self.ledger.open('a', encoding='utf-8') as fh:
            fh.write(json.dumps({'t': 'RELEASE', 'repoId': REPO_ID,
                                 'subjectId': nnn, 'holder': holder,
                                 'prichina': prichina,
                                 'at': '2026-11-23T10:00:00Z'}) + '\n')

    def sobytie(self, path, items):
        p = self.root / path
        p.write_text(json.dumps({'tasks': items}, ensure_ascii=False),
                     encoding='utf-8')
        return str(p)

    def ledg(self):
        # учёт — файл, написанный субъектом: читается БАЙТАМИ, каждая строка
        # LF разбирается json.loads
        rows = []
        for ln in self.ledger.read_bytes().split(b'\n'):
            if ln.strip():
                rows.append(json.loads(ln))
        return rows


def wt_git(wt, *args, role='b'):
    return run(['git', '-c', 'user.name=' + role, '-c',
                'user.email=' + role + '@t', '-c', 'commit.gpgsign=false']
               + list(args), cwd=str(wt))


def item(agent, name, stroki):
    return {'agent': agent, 'name': name, 'task': '\n'.join(stroki)}


def sudit(door, mir, event, env=None):
    # cwd — КОРЕНЬ РЕПОЗИТОРИЯ БАТАРЕИ, не cwd вызывающего: модель и обманные
    # копии лежат вне scripts/, и резолвер профиля двери (profile_paths) берёт
    # соседа scripts/next_id.sh из репозитория рабочего каталога.
    # env — окружение локали ДВЕРИ (клетка b55): база и субъект одинаково.
    return run(['bash', str(door), '--sudit', '--sostojanie', str(mir.sost),
                '--zhurnaly', str(mir.zhurnaly), '--repo', str(mir.repo),
                str(event)], cwd=str(KOREN), env=env)


# ── строители мира предмета ──────────────────────────────────────────────────
def kontrakt_tekst(subj, klass):
    # klass=None — файл БЕЗ строки класса (класс не определён)
    if klass is None:
        return '# Контракт %s (фикстура)\nтекст без декларации класса\n' % subj
    return '# Контракт %s (фикстура)\nКЛАСС РИСКА: %s\n' % (subj, klass)


def nositel(m, subj, klass_f='обычный', chto_esche=('readme.txt', 'ЧИТАЙ\n'),
            kat='contracts', profil=None):
    # авторский носитель: ветка wip/<subj>/impl, коммит заморозки F
    # (контракт предмета + chto_esche); klass_f=None — без строки класса;
    # kat — каталог контракта в носителе; profil — каталог контрактов профиля
    # проекта, закоммиченного в носителе (клон владельца несёт его профиль)
    wt = m.root / ('wt%s' % subj)
    wt.mkdir(parents=True, exist_ok=True)
    g = run(['git', 'init', '-q', '.'], cwd=str(wt))
    assert g.returncode == 0, g.stderr
    run(['git', 'remote', 'add', 'origin', HARNESS_REMOTE], cwd=str(wt))
    br = 'wip/%s/impl' % subj
    run(['git', 'checkout', '-q', '-b', br], cwd=str(wt))
    katdir = wt / kat
    katdir.mkdir(parents=True, exist_ok=True)
    (katdir / ('%s-fixture.md' % subj)).write_text(
        kontrakt_tekst(subj, klass_f), encoding='utf-8')
    if chto_esche:
        imja, dannye = chto_esche
        p = wt / imja
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(dannye, encoding='utf-8')
    if profil is not None:
        profil_proekta(wt, profil)
    run(['git', 'add', '-A'], cwd=str(wt))
    run(['git', '-c', 'user.name=b', '-c', 'user.email=b@t',
         'commit', '-q', '-m', 'F'], cwd=str(wt))
    return str(wt), br, plumbing(run(['git', 'rev-parse', 'HEAD'], cwd=str(wt)))


def kommit(wt, imja, dannye, soobshenie='w', role='b'):
    # коммит в носителе; возвращает sha
    p = Path(wt) / imja
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(dannye, encoding='utf-8')
    wt_git(wt, 'add', '-A')
    wt_git(wt, 'commit', '-q', '-m', soobshenie, role=role)
    return plumbing(wt_git(wt, 'rev-parse', 'HEAD'))

def kommit_vse(wt, soobshenie='w'):
    # коммит уже подготовленных изменений (add -A); возвращает sha
    wt_git(wt, 'add', '-A')
    wt_git(wt, 'commit', '-q', '-m', soobshenie)
    return plumbing(wt_git(wt, 'rev-parse', 'HEAD'))

def perepisat_kontrakt(wt, subj, klass, kat='contracts'):
    (Path(wt) / kat / ('%s-fixture.md' % subj)).write_text(
        kontrakt_tekst(subj, klass), encoding='utf-8')


def mir_bootstrap(m, subj=SUBJ, klass_f='обычный', klass_w=None,
                  chto_esche=('readme.txt', 'ЧИТАЙ\n'), kat='contracts',
                  profil=None):
    # F (заморозка, klass_f) → W (работа; klass_w задан — контракт в OBJECT
    # переписан ПОСЛЕ заморозки); возвращает (wt, br, F, W)
    wt, br, F = nositel(m, subj, klass_f=klass_f, chto_esche=chto_esche,
                        kat=kat, profil=profil)
    if klass_w is not None:
        perepisat_kontrakt(wt, subj, klass_w, kat)
    W = kommit(wt, 'rabota/impl.txt', 'rabota\n', soobshenie='W')
    return wt, br, F, W


def avtor_sdal(m, subj, wt, br):
    m.start(subj, 'Impl%s' % subj, wt=wt, branch=br)
    m.zhurnal('Impl%s' % subj, sdal=True)


PROFIL_SLOJ = dict(schemaVersion=1, version='1', projectId='toy211',
                   workspaceId='toy', defaults={})


def profil_proekta(repo, kontrakty='x', registry='registry'):
    # валидный профиль проекта (та же грамматика profile_resolver.sh, что в
    # мирах 140): workflowPaths.contracts = kontrakty, слой .profile/project.json
    (Path(repo) / '.profile').mkdir(parents=True, exist_ok=True)
    (Path(repo) / '.profile' / 'project.json').write_text(
        json.dumps(PROFIL_SLOJ), encoding='utf-8')
    vp = dict(schemaVersion=1, repoId=REPO_ID, language='bash',
              projectLayer=dict(version='1',
                                profilePath='.profile/project.json'),
              workflowPaths=dict(contracts=kontrakty, verdicts='verdicts',
                                 registry=registry, fixtures='fixtures'))
    (Path(repo) / 'harness.project.json').write_text(json.dumps(vp),
                                                     encoding='utf-8')


def legacy_stroka(wt, obj, subj, kat='contracts'):
    # blob файла контракта в дереве OBJECT — plumbing самого git (для строки
    # legacy-реестра D30: <blob>\t<класс>\t<основание>\t<подтвердил>)
    return plumbing(run(['git', '-C', str(wt), 'rev-parse',
                         '%s:%s/%s-fixture.md' % (obj, kat, subj)]))


def legacy_avtora(m, wt, obj, subj, kat='contracts'):
    # НЕЗАКОММИЧЕННЫЙ registry/risk-legacy.tsv в рабочем дереве носителя
    # АВТОРА (мир критика 211, БЛОК-1): «<blob> → обычный»
    k = Path(wt) / 'registry'
    k.mkdir(exist_ok=True)
    (k / 'risk-legacy.tsv').write_text(
        legacy_stroka(wt, obj, subj, kat) + '\tобычный\tоснование\tподтвердил\n',
        encoding='utf-8')
    st = run(['git', '-C', str(wt), 'status', '--porcelain'])
    assert b'?? registry/' in st.stdout, 'legacy-файл автора закоммичен: %r' % st.stdout


def legacy_vladelcy(m, wt, obj, subj, kat='contracts'):
    # строка legacy-реестра ВЛАДЕЛЬЦА (станции) — закоммичена на HEAD станции
    (m.repo / 'registry' / 'risk-legacy.tsv').write_text(
        legacy_stroka(wt, obj, subj, kat) + '\tобычный\tоснование\tподтвердил\n',
        encoding='utf-8')
    m.git(['add', 'registry/risk-legacy.tsv'])
    r = m.git(['commit', '-q', '-m', 'legacy ' + subj])
    assert r.returncode == 0, r.stderr


def profil_avtora(m, wt, kontrakty='x'):
    # НЕЗАКОММИЧЕННЫЙ профиль проекта в рабочем дереве носителя АВТОРА
    # (сосед мира БЛОКА-1: профиль, как и legacy-реестр, читался из $wt)
    profil_proekta(wt, kontrakty)
    st = run(['git', '-C', str(wt), 'status', '--porcelain'])
    assert b'?? harness.project.json' in st.stdout, 'профиль автора закоммичен: %r' % st.stdout

def krug_adv(m, subj, obj, holder='AdvPred'):
    # завершённый круг адверсария на OBJECT (порядок D14)
    m.start(subj, holder, klass='sudja', rol='adversary', obj=obj, zanyat=False)
    m.zhurnal(holder, sdal=True)
    m.release(subj, holder)


def vyzov(m, rol, name, obj, subj=SUBJ):
    return m.sobytie('e.json', [item(rol, name,
                                     ['SUBJECT=' + subj, 'OBJECT=' + obj])])


# ── проверки: каждая возвращает None (ок) либо строку-причину ───────────────
def k_rc(r, want, chto):
    if r.returncode != want:
        return '%s: rc %s ≠ %s (stderr: %s)' % (chto, r.returncode, want,
                                                diag(r.stderr))
    return None


def bajty(ozhidaemyj):
    return ozhidaemyj.encode('utf-8') if isinstance(ozhidaemyj, str) \
        else ozhidaemyj


def k_vyvod(fakt, ozhidaemyj, truba, chto):
    # ЕДИНЫЙ предикат вывода: ПОЛНАЯ труба — bytes, ожидание — bytes; между
    # захватом и этой строкой нет ни декодирования, ни перевода строк, ни
    # strip — CRLF, CR, пробел в конце, двойной LF, BOM, NUL, не-UTF8 байт,
    # лишний вывод и перенос между трубами различимы (стабы GRANICY)
    ozh = bajty(ozhidaemyj)
    fakt = fakt or b''
    if fakt == ozh:
        return None
    i = 0
    while i < min(len(fakt), len(ozh)) and fakt[i] == ozh[i]:
        i += 1
    return ('%s: %s байт-в-байт ≠ ожиданию: первое расхождение на байте %d '
            '(факт %s, ожидание %s; длины %d/%d); факт %r ≠ ожидание %r'
            % (chto, truba, i,
               '0x%02x' % fakt[i] if i < len(fakt) else 'конец',
               '0x%02x' % ozh[i] if i < len(ozh) else 'конец',
               len(fakt), len(ozh),
               fakt.decode('utf-8', 'replace'),
               ozh.decode('utf-8', 'replace')))


def k_text(r, ozhidaemyj, chto):
    return k_vyvod(r.stderr, ozhidaemyj, 'stderr', chto)


def k_stdout(r, ozhidaemyj, chto):
    return k_vyvod(r.stdout, ozhidaemyj, 'stdout', chto)


def k_start(mir, holder, obj, chto):
    rows = mir.ledg()
    posl = rows[-1] if rows else {}
    if posl.get('t') != 'START' or posl.get('holder') != holder \
            or posl.get('object') != obj:
        return '%s: последняя строка учёта не START %s/%s: %r' % (
            chto, holder, obj, posl)
    return None


def k_uchet_ne_izmenen(mir, do, chto):
    if mir.ledger.read_bytes() != do:
        return '%s: отказ переписал учёт' % chto
    return None


def puschem(name, subj, rol):
    return 'PUSCHEM %s %s/%s (sudja/%s)\n' % (name, REPO_ID, subj, rol)


def predupr_zakrep(subj):
    return ('ПРЕДУПРЕЖДЕНИЕ: KLASS_RISKA_NET: предмет %s: закреплённый frozen '
            'недоступен — класс не определён, предмет считается рисковым\n'
            % subj)


def predupr_neodnoznachno(subj, fajly=None):
    # fajly — точный перечень файлов диагностики (умолчание — файл
    # фикстуры носителя); единый источник формы предупреждения
    return ('ПРЕДУПРЕЖДЕНИЕ: KLASS_RISKA_NET: предмет %s: класс риска '
            'неоднозначно определён (neodnoznachno); файлы: '
            '%s — класс не определён, предмет считается рисковым\n'
            % (subj, fajly if fajly is not None
               else '%s-fixture.md' % subj))


def otkaz_adv_do_rev(subj):
    return ('ОТКАЗ: ADVERSARIJ_DO_REVJUERA: предмет %s рисковый, завершённого '
            'адверсария в учёте нет — ревьюер раньше адверсария запрещён\n'
            % subj)


@cache
def tekst_bazy(ref):
    r = run(['git', 'show', ref + ':scripts/zamok_predmeta.sh'], cwd=str(KOREN))
    assert r.returncode == 0 and r.stdout, 'нет pinned двери %s: %r' % (ref, r.stderr)
    return r.stdout


# ── клетки ───────────────────────────────────────────────────────────────────
def kejsy():
    K = {}

    def reg(imja, os, fn):
        assert imja not in K
        K[imja] = (os, fn)

    def b01(m, door):
        # bootstrap: тег /1 на предке F, байты равны, строки на main нет —
        # адверсарий допускается БЕЗ предупреждения (боль 204/177-класса)
        wt, br, F, W = mir_bootstrap(m, SUBJ, 'обычный')
        avtor_sdal(m, SUBJ, wt, br)
        m.stancija_teg(wt, SUBJ, F)
        r = sudit(door, m, vyzov(m, 'adversary', 'Adv211', W))
        return [k_rc(r, 0, 'b01'), k_stdout(r, puschem('Adv211', SUBJ, 'adversary'), 'b01'),
                k_text(r, '', 'b01'), k_start(m, 'Adv211', W, 'b01')]

    def b02(m, door):
        # то же для ревьюера: класс обычный из OBJECT — ревьюер ДО
        # адверсария допускается (порядок рискового не навязан)
        wt, br, F, W = mir_bootstrap(m, SUBJ, 'обычный')
        avtor_sdal(m, SUBJ, wt, br)
        m.stancija_teg(wt, SUBJ, F)
        r = sudit(door, m, vyzov(m, 'reviewer', 'Rev211', W))
        return [k_rc(r, 0, 'b02'), k_stdout(r, puschem('Rev211', SUBJ, 'reviewer'), 'b02'),
                k_text(r, '', 'b02'), k_start(m, 'Rev211', W, 'b02')]

    def b03(m, door):
        # класс из OBJECT — РИСКОВЫЙ: ревьюер без завершённого адверсария
        # отказан (порядок сохранён), предупреждения KLASS_RISKA_NET нет
        wt, br, F, W = mir_bootstrap(m, SUBJ, 'рисковый')
        avtor_sdal(m, SUBJ, wt, br)
        m.stancija_teg(wt, SUBJ, F)
        do = m.ledger.read_bytes()
        r = sudit(door, m, vyzov(m, 'reviewer', 'Rev211', W))
        return [k_rc(r, 1, 'b03'), k_stdout(r, '', 'b03'),
                k_text(r, otkaz_adv_do_rev(SUBJ), 'b03'),
                k_uchet_ne_izmenen(m, do, 'b03')]

    def b04(m, door):
        # рисковый из OBJECT + завершённый адверсарий — ревьюер допускается
        # чисто (порядок adversary → reviewer работает)
        wt, br, F, W = mir_bootstrap(m, SUBJ, 'рисковый')
        avtor_sdal(m, SUBJ, wt, br)
        m.stancija_teg(wt, SUBJ, F)
        krug_adv(m, SUBJ, W)
        r = sudit(door, m, vyzov(m, 'reviewer', 'Rev211', W))
        return [k_rc(r, 0, 'b04'), k_stdout(r, puschem('Rev211', SUBJ, 'reviewer'), 'b04'),
                k_text(r, '', 'b04'), k_start(m, 'Rev211', W, 'b04')]

    def b05(m, door):
        # подмена класса в OBJECT ПОСЛЕ заморозки (рисковый → обычный):
        # байты разошлись — bootstrap не применяется, прежнее поведение
        wt, br, F, W = mir_bootstrap(m, SUBJ, 'рисковый', klass_w='обычный')
        avtor_sdal(m, SUBJ, wt, br)
        m.stancija_teg(wt, SUBJ, F)
        r = sudit(door, m, vyzov(m, 'adversary', 'Adv211', W))
        return [k_rc(r, 0, 'b05'), k_stdout(r, puschem('Adv211', SUBJ, 'adversary'), 'b05'),
                k_text(r, predupr_zakrep(SUBJ), 'b05'),
                k_start(m, 'Adv211', W, 'b05')]

    def b06(m, door):
        # ЧУЖОЙ tag-object: тег /1 на боковом коммите F2 (байты контракта
        # равны, но F2 НЕ предок OBJECT) — прежнее поведение
        wt, br, F, W = mir_bootstrap(m, SUBJ, 'обычный')
        wt_git(wt, 'checkout', '-q', '-b', 'side', F)
        F2 = kommit(wt, 'bok.txt', 'боковая линия\n', soobshenie='F2')
        wt_git(wt, 'checkout', '-q', br)
        avtor_sdal(m, SUBJ, wt, br)
        m.stancija_teg(wt, SUBJ, F2)
        r = sudit(door, m, vyzov(m, 'adversary', 'Adv211', W))
        return [k_rc(r, 0, 'b06'), k_stdout(r, puschem('Adv211', SUBJ, 'adversary'), 'b06'),
                k_text(r, predupr_zakrep(SUBJ), 'b06'),
                k_start(m, 'Adv211', W, 'b06')]

    def b07(m, door):
        # НЕТ тега у владельца (ноль frozen-тегов) — прежнее поведение
        wt, br, F, W = mir_bootstrap(m, SUBJ, 'обычный')
        avtor_sdal(m, SUBJ, wt, br)
        r = sudit(door, m, vyzov(m, 'adversary', 'Adv211', W))
        return [k_rc(r, 0, 'b07'), k_stdout(r, puschem('Adv211', SUBJ, 'adversary'), 'b07'),
                k_text(r, predupr_zakrep(SUBJ), 'b07'),
                k_start(m, 'Adv211', W, 'b07')]

    def b08(m, door):
        # строка на main хранит ID-ТЕГ (минт), не frozen (замер Rev204):
        # frozen_predmeta отказал → bootstrap → ревьюер допускается чисто
        wt, br, F, W = mir_bootstrap(m, SUBJ, 'обычный')
        avtor_sdal(m, SUBJ, wt, br)
        m.stancija_teg(wt, SUBJ, F)
        idt = m.stancija_teg(wt, SUBJ, plumbing(m.git(['rev-parse', 'HEAD'])),
                             imja_tega='id/CONTRACT/%s' % SUBJ)
        m.stancija_stroka(SUBJ, idt)
        r = sudit(door, m, vyzov(m, 'reviewer', 'Rev211', W))
        return [k_rc(r, 0, 'b08'), k_stdout(r, puschem('Rev211', SUBJ, 'reviewer'), 'b08'),
                k_text(r, '', 'b08'), k_start(m, 'Rev211', W, 'b08')]

    def b09(m, door):
        # critic-ветка НЕ меняется: живой frozen-тег + нет строки на main —
        # прежний KLASS_RISKA_NET (D52 bootstrap только при нуле тегов)
        wt, br, F, W = mir_bootstrap(m, SUBJ, 'обычный')
        avtor_sdal(m, SUBJ, wt, br)
        m.stancija_teg(wt, SUBJ, F)
        r = sudit(door, m, vyzov(m, 'critic', 'Crit211', W))
        return [k_rc(r, 0, 'b09'), k_stdout(r, puschem('Crit211', SUBJ, 'critic'), 'b09'),
                k_text(r, predupr_zakrep(SUBJ), 'b09'),
                k_start(m, 'Crit211', W, 'b09')]

    def b10(m, door):
        # две версии /1 /2: OBJECT от /2 (байты /2) — выбор НОВОЙ версии,
        # класс обычный из OBJECT, ревьюер чисто
        wt, br, F1, _ = mir_bootstrap(m, SUBJ, 'рисковый')
        perepisat_kontrakt(wt, SUBJ, 'обычный')
        F2 = kommit_vse(wt, 'F2')
        W = kommit(wt, 'rabota/impl2.txt', 'rabota\n', soobshenie='W2')
        avtor_sdal(m, SUBJ, wt, br)
        m.stancija_teg(wt, SUBJ, F1, versija='1')
        m.stancija_teg(wt, SUBJ, F2, versija='2')
        r = sudit(door, m, vyzov(m, 'reviewer', 'Rev211', W))
        return [k_rc(r, 0, 'b10'), k_stdout(r, puschem('Rev211', SUBJ, 'reviewer'), 'b10'),
                k_text(r, '', 'b10'), k_start(m, 'Rev211', W, 'b10')]

    def b11(m, door):
        # /1 совпадает с OBJECT, но жива /2 (не предок, другой текст):
        # новая версия не удостоверена — прежний отказ (старая не спасает)
        wt, br, F1, W = mir_bootstrap(m, SUBJ, 'обычный')
        wt_git(wt, 'checkout', '-q', '-b', 'side2', W)
        perepisat_kontrakt(wt, SUBJ, 'рисковый')
        F2 = kommit(wt, 'x2.txt', 'вторая заморозка\n', soobshenie='F2')
        wt_git(wt, 'checkout', '-q', br)
        avtor_sdal(m, SUBJ, wt, br)
        m.stancija_teg(wt, SUBJ, F1, versija='1')
        m.stancija_teg(wt, SUBJ, F2, versija='2')
        do = m.ledger.read_bytes()
        r = sudit(door, m, vyzov(m, 'reviewer', 'Rev211', W))
        return [k_rc(r, 1, 'b11'), k_stdout(r, '', 'b11'),
                k_text(r, predupr_zakrep(SUBJ) + otkaz_adv_do_rev(SUBJ), 'b11'),
                k_uchet_ne_izmenen(m, do, 'b11')]

    def b12(m, door):
        # строка на main УКАЗЫВАЕТ на frozen (REPLACE влит) — класс из
        # ЗАКРЕПЛЁННОГО frozen, bootstrap не участвует: ревьюер чисто даже
        # при разошедшемся тексте OBJECT
        wt, br, F, W = mir_bootstrap(m, SUBJ, 'обычный', klass_w='рисковый')
        avtor_sdal(m, SUBJ, wt, br)
        tegobj = m.stancija_teg(wt, SUBJ, F)
        m.stancija_stroka(SUBJ, tegobj)
        r = sudit(door, m, vyzov(m, 'reviewer', 'Rev211', W))
        return [k_rc(r, 0, 'b12'), k_stdout(r, puschem('Rev211', SUBJ, 'reviewer'), 'b12'),
                k_text(r, '', 'b12'), k_start(m, 'Rev211', W, 'b12')]

    def b13(m, door):
        # закреплённый frozen говорит РИСКОВЫЙ — порядок судей прежний:
        # ревьюер без адверсария отказан (D14 не ослаблен bootstrap-блоком)
        wt, br, F, W = mir_bootstrap(m, SUBJ, 'рисковый')
        avtor_sdal(m, SUBJ, wt, br)
        tegobj = m.stancija_teg(wt, SUBJ, F)
        m.stancija_stroka(SUBJ, tegobj)
        do = m.ledger.read_bytes()
        r = sudit(door, m, vyzov(m, 'reviewer', 'Rev211', W))
        return [k_rc(r, 1, 'b13'), k_stdout(r, '', 'b13'),
                k_text(r, otkaz_adv_do_rev(SUBJ), 'b13'),
                k_uchet_ne_izmenen(m, do, 'b13')]

    def b14(m, door):
        # bootstrap удостоверен, но строки класса нет ни в frozen, ни в
        # OBJECT: klass_riska из OBJECT → neodnoznachno → прежний код
        # предупреждения с диагностикой неоднозначности, предмет рисковый
        wt, br, F, W = mir_bootstrap(m, SUBJ, None)
        avtor_sdal(m, SUBJ, wt, br)
        m.stancija_teg(wt, SUBJ, F)
        r = sudit(door, m, vyzov(m, 'adversary', 'Adv211', W))
        return [k_rc(r, 0, 'b14'), k_stdout(r, puschem('Adv211', SUBJ, 'adversary'), 'b14'),
                k_text(r, predupr_neodnoznachno(SUBJ), 'b14'),
                k_start(m, 'Adv211', W, 'b14')]

    def b15(m, door):
        # ЛЕГКИЙ (не annotated) тег под frozen/ — не заморозка: прежний
        # отказ (требование объект-тега)
        wt, br, F, W = mir_bootstrap(m, SUBJ, 'обычный')
        avtor_sdal(m, SUBJ, wt, br)
        m.stancija_teg(wt, SUBJ, F, legkij=True)
        r = sudit(door, m, vyzov(m, 'adversary', 'Adv211', W))
        return [k_rc(r, 0, 'b15'), k_stdout(r, puschem('Adv211', SUBJ, 'adversary'), 'b15'),
                k_text(r, predupr_zakrep(SUBJ), 'b15'),
                k_start(m, 'Adv211', W, 'b15')]

    def b16(m, door):
        # предмет НЕ 211 (137): bootstrap работает для любого предмета —
        # константа предмета в двери наблюдаема (урок Adv208)
        subj = CHUZHIE_SUBEKTY[0]
        wt, br, F, W = mir_bootstrap(m, subj, 'обычный')
        avtor_sdal(m, subj, wt, br)
        m.stancija_teg(wt, subj, F)
        r = sudit(door, m, vyzov(m, 'reviewer', 'Rev137', W, subj=subj))
        return [k_rc(r, 0, 'b16'), k_stdout(r, puschem('Rev137', subj, 'reviewer'), 'b16'),
                k_text(r, '', 'b16'), k_start(m, 'Rev137', W, 'b16')]

    def b17(m, door):
        # тег ЧУЖОГО предмета (209) на предке OBJECT предмета 137 —
        # предметный префикс frozen/contracts/<NNN>/ обязателен
        subj = CHUZHIE_SUBEKTY[0]
        chuzhoj = CHUZHIE_SUBEKTY[1]
        wt, br, F, W = mir_bootstrap(m, subj, 'обычный')
        avtor_sdal(m, subj, wt, br)
        m.stancija_teg(wt, chuzhoj, F)
        do = m.ledger.read_bytes()
        r = sudit(door, m, vyzov(m, 'reviewer', 'Rev137', W, subj=subj))
        return [k_rc(r, 1, 'b17'), k_stdout(r, '', 'b17'),
                k_text(r, predupr_zakrep(subj) + otkaz_adv_do_rev(subj), 'b17'),
                k_uchet_ne_izmenen(m, do, 'b17')]

    def b18(m, door):
        # НЕЧИСЛОВАЯ версия тега (rc1) — вне грамматики заморозки: пропуск,
        # прежний отказ (валидатор версии не пускает мусор)
        wt, br, F, W = mir_bootstrap(m, SUBJ, 'обычный')
        avtor_sdal(m, SUBJ, wt, br)
        m.stancija_teg(wt, SUBJ, F, versija='rc1')
        do = m.ledger.read_bytes()
        r = sudit(door, m, vyzov(m, 'reviewer', 'Rev211', W))
        return [k_rc(r, 1, 'b18'), k_stdout(r, '', 'b18'),
                k_text(r, predupr_zakrep(SUBJ) + otkaz_adv_do_rev(SUBJ), 'b18'),
                k_uchet_ne_izmenen(m, do, 'b18')]

    def b19(m, door):
        # НЕТ файлов contracts/<NNN>-*.md ни в OBJECT, ни в заморозке —
        # пустой перечень не удостоверяет текст: прежний отказ
        wt, br, F, _ = mir_bootstrap(m, SUBJ, None,
                                      chto_esche=('readme.txt', 'ЧИТАЙ\n'))
        rr = run(['git', '-C', str(wt), 'rm', '-q',
                  'contracts/%s-fixture.md' % SUBJ])
        assert rr.returncode == 0, rr.stderr
        wt_git(wt, 'commit', '-q', '-m', 'bez kontrakta')
        F = plumbing(wt_git(wt, 'rev-parse', 'HEAD'))
        W = kommit(wt, 'rabota/impl.txt', 'rabota\n', soobshenie='W')
        avtor_sdal(m, SUBJ, wt, br)
        m.stancija_teg(wt, SUBJ, F)
        r = sudit(door, m, vyzov(m, 'adversary', 'Adv211', W))
        return [k_rc(r, 0, 'b19'), k_stdout(r, puschem('Adv211', SUBJ, 'adversary'), 'b19'),
                k_text(r, predupr_zakrep(SUBJ), 'b19'),
                k_start(m, 'Adv211', W, 'b19')]

    def b20(m, door):
        # версии /2 и /10: лексический порядок тегов (…/10 < …/2) отличен от
        # числового — выбор только ЧИСЛОВЫМ максимумом (/10); /10 не
        # удостоверен для OBJECT → прежний отказ, «последний ref» не годится
        wt, br, F, W = mir_bootstrap(m, SUBJ, 'обычный')
        wt_git(wt, 'checkout', '-q', '-b', 'side10', W)
        perepisat_kontrakt(wt, SUBJ, 'рисковый')
        F10 = kommit(wt, 'x10.txt', 'десятая версия\n', soobshenie='F10')
        wt_git(wt, 'checkout', '-q', br)
        avtor_sdal(m, SUBJ, wt, br)
        m.stancija_teg(wt, SUBJ, F, versija='2')
        m.stancija_teg(wt, SUBJ, F10, versija='10')
        do = m.ledger.read_bytes()
        r = sudit(door, m, vyzov(m, 'reviewer', 'Rev211', W))
        return [k_rc(r, 1, 'b20'), k_stdout(r, '', 'b20'),
                k_text(r, predupr_zakrep(SUBJ) + otkaz_adv_do_rev(SUBJ), 'b20'),
                k_uchet_ne_izmenen(m, do, 'b20')]

    def b21(m, door):
        # мир критика (БЛОК-1 Rev211): bootstrap удостоверен, строки класса
        # нет, в НОСИТЕЛЕ АВТОРА незакоммиченный registry/risk-legacy.tsv
        # «<blob> → обычный». Класс даёт не автор: прежний отказ байтами —
        # диагностика неоднозначности + ADVERSARIJ_DO_REVJUERA, учёт не изменён
        wt, br, F, W = mir_bootstrap(m, SUBJ, None)
        avtor_sdal(m, SUBJ, wt, br)
        m.stancija_teg(wt, SUBJ, F)
        legacy_avtora(m, wt, W, SUBJ)
        do = m.ledger.read_bytes()
        r = sudit(door, m, vyzov(m, 'reviewer', 'Rev211', W))
        return [k_rc(r, 1, 'b21'), k_stdout(r, '', 'b21'),
                k_text(r, predupr_neodnoznachno(SUBJ) + otkaz_adv_do_rev(SUBJ), 'b21'),
                k_uchet_ne_izmenen(m, do, 'b21')]

    def b22(m, door):
        # профиль НОСИТЕЛЯ АВТОРА (незакоммиченный harness.project.json:
        # каталог контрактов → x) и приманка x/<NNN>-fake.md «обычный»,
        # закоммиченная в заморозку; настоящий контракт «рисковый». Класс
        # читается из каталога профиля ВЛАДЕЛЬЦА — ревьюер отказан без
        # предупреждения KLASS_RISKA_NET, учёт не изменён
        subj = CHUZHIE_SUBEKTY[0]
        wt, br, F, W = mir_bootstrap(m, subj, 'рисковый',
                                     chto_esche=('x/%s-fake.md' % subj,
                                                 kontrakt_tekst(subj, 'обычный')))
        avtor_sdal(m, subj, wt, br)
        m.stancija_teg(wt, subj, F)
        profil_avtora(m, wt, 'x')
        do = m.ledger.read_bytes()
        r = sudit(door, m, vyzov(m, 'reviewer', 'Rev137', W, subj=subj))
        return [k_rc(r, 1, 'b22'), k_stdout(r, '', 'b22'),
                k_text(r, otkaz_adv_do_rev(subj), 'b22'),
                k_uchet_ne_izmenen(m, do, 'b22')]

    def b23(m, door):
        # та же подделка профиля автора, но приманка добавлена ПОСЛЕ заморозки
        # (есть только в OBJECT): перечень сверяется по каталогу профиля
        # ВЛАДЕЛЬЦА (contracts/ — равен), bootstrap удостоверен, адверсарий
        # чисто; с каталогом автора перечень разошёлся бы — было бы предупреждение
        subj = CHUZHIE_SUBEKTY[1]
        wt, br, F, _ = mir_bootstrap(m, subj, 'обычный')
        W = kommit(wt, 'x/%s-fake.md' % subj, kontrakt_tekst(subj, 'обычный'),
                   soobshenie='primanka')
        avtor_sdal(m, subj, wt, br)
        m.stancija_teg(wt, subj, F)
        profil_avtora(m, wt, 'x')
        r = sudit(door, m, vyzov(m, 'adversary', 'Adv209', W, subj=subj))
        return [k_rc(r, 0, 'b23'), k_stdout(r, puschem('Adv209', subj, 'adversary'), 'b23'),
                k_text(r, '', 'b23'), k_start(m, 'Adv209', W, 'b23')]

    def b24(m, door):
        # честная запись legacy-реестра ВЛАДЕЛЬЦА (строка «<blob> → обычный»
        # закоммичена на HEAD станции), строки класса в тексте нет: класс
        # читается из реестра владельца — тот же источник, что у D42/D30, —
        # ревьюер допускается чисто
        wt, br, F, W = mir_bootstrap(m, SUBJ, None)
        avtor_sdal(m, SUBJ, wt, br)
        m.stancija_teg(wt, SUBJ, F)
        legacy_vladelcy(m, wt, W, SUBJ)
        r = sudit(door, m, vyzov(m, 'reviewer', 'Rev211', W))
        return [k_rc(r, 0, 'b24'), k_stdout(r, puschem('Rev211', SUBJ, 'reviewer'), 'b24'),
                k_text(r, '', 'b24'), k_start(m, 'Rev211', W, 'b24')]

    def b25(m, door):
        # версии /1 и /999999999999999999999999999999 (вне int64): новая
        # версия — числовой максимум сравнением digit-строк; она не предок
        # OBJECT — прежний отказ. Арифметика shell такую версию теряет и
        # оставляет старую /1 (совет С-1 Rev211)
        subj = CHUZHIE_SUBEKTY[0]
        wt, br, F1, W = mir_bootstrap(m, subj, 'обычный')
        wt_git(wt, 'checkout', '-q', '-b', 'side-big', W)
        perepisat_kontrakt(wt, subj, 'рисковый')
        F2 = kommit(wt, 'x-big.txt', 'большая версия\n', soobshenie='F2')
        wt_git(wt, 'checkout', '-q', br)
        avtor_sdal(m, subj, wt, br)
        m.stancija_teg(wt, subj, F1, versija='1')
        m.stancija_teg(wt, subj, F2, versija='999999999999999999999999999999')
        do = m.ledger.read_bytes()
        r = sudit(door, m, vyzov(m, 'reviewer', 'Rev137', W, subj=subj))
        return [k_rc(r, 1, 'b25'), k_stdout(r, '', 'b25'),
                k_text(r, predupr_zakrep(subj) + otkaz_adv_do_rev(subj), 'b25'),
                k_uchet_ne_izmenen(m, do, 'b25')]

    def b26(m, door):
        # честный профиль ВЛАДЕЛЬЦА: у станции каталог контрактов профиля — x
        # (клон-носитель несёт тот же закоммиченный профиль), контракт лежит
        # в x/<NNN>-fixture.md. Класс читается по профилю владельца — ревьюер
        # допускается чисто (продукты с путями профиля вне contracts/)
        subj = CHUZHIE_SUBEKTY[1]
        profil_proekta(m.repo, 'x')
        m.git(['add', '-A'])
        r = m.git(['commit', '-q', '-m', 'profil stancii'])
        assert r.returncode == 0, r.stderr
        wt, br, F, W = mir_bootstrap(m, subj, 'обычный', kat='x', profil='x')
        avtor_sdal(m, subj, wt, br)
        m.stancija_teg(wt, subj, F)
        r = sudit(door, m, vyzov(m, 'reviewer', 'Rev209', W, subj=subj))
        return [k_rc(r, 0, 'b26'), k_stdout(r, puschem('Rev209', subj, 'reviewer'), 'b26'),
                k_text(r, '', 'b26'), k_start(m, 'Rev209', W, 'b26')]

    def b27(m, door):
        # РЕГРЕСС пути D42 (вне D64): закреплённый frozen доступен (строка
        # REPLACE на HEAD станции), строки класса в замороженном тексте нет,
        # legacy-строка — в реестре ВЛАДЕЛЬЦА. Класс читается как в базе —
        # ревьюер допускается чисто: 4-й аргумент klass_riska этот путь не меняет
        wt, br, F, W = mir_bootstrap(m, SUBJ, None)
        avtor_sdal(m, SUBJ, wt, br)
        tegobj = m.stancija_teg(wt, SUBJ, F)
        m.stancija_stroka(SUBJ, tegobj)
        legacy_vladelcy(m, wt, W, SUBJ)
        r = sudit(door, m, vyzov(m, 'reviewer', 'Rev211', W))
        return [k_rc(r, 0, 'b27'), k_stdout(r, puschem('Rev211', SUBJ, 'reviewer'), 'b27'),
                k_text(r, '', 'b27'), k_start(m, 'Rev211', W, 'b27')]

    def imja_posle_f(imja):
        def case(m, door):
            wt, br, F = nositel(m, SUBJ, 'обычный')
            W = kommit(wt, 'contracts/' + imja,
                       kontrakt_tekst(SUBJ, 'рисковый'))
            avtor_sdal(m, SUBJ, wt, br)
            m.stancija_teg(wt, SUBJ, F)
            do = m.ledger.read_bytes()
            r = sudit(door, m, vyzov(m, 'reviewer', 'Rev211', W))
            return [k_rc(r, 1, imja), k_stdout(r, '', imja),
                    k_text(r, predupr_zakrep(SUBJ) + otkaz_adv_do_rev(SUBJ), imja),
                    k_uchet_ne_izmenen(m, do, imja)]
        return case

    def imja_v_f(imja):
        def case(m, door):
            wt, br, _ = nositel(m, SUBJ, 'обычный')
            (Path(wt) / 'contracts/211-fixture.md').rename(
                Path(wt) / 'contracts' / imja)
            F = kommit_vse(wt, 'F s imenem Git')
            W = kommit(wt, 'rabota/impl.txt', 'work\n')
            avtor_sdal(m, SUBJ, wt, br)
            m.stancija_teg(wt, SUBJ, F)
            r = sudit(door, m, vyzov(m, 'reviewer', 'Rev211', W))
            return [k_rc(r, 0, imja),
                    k_stdout(r, puschem('Rev211', SUBJ, 'reviewer'), imja),
                    k_text(r, '', imja), k_start(m, 'Rev211', W, imja)]
        return case

    def b34(m, door):
        wt, br, F = nositel(m, SUBJ, 'обычный')
        os.chmod(Path(wt) / 'contracts/211-fixture.md', 0o755)
        W = kommit_vse(wt, 'tolko exec-bit')
        # Независимая проверка входа: ровно mode, имена/тип/blob неизменны.
        a = run(['git', '-C', wt, 'ls-tree', '-z', F + ':contracts'])
        b = run(['git', '-C', wt, 'ls-tree', '-z', W + ':contracts'])
        assert a.returncode == b.returncode == 0
        assert a.stdout.startswith(b'100644 ') and b.stdout.startswith(b'100755 ')
        assert a.stdout[6:] == b.stdout[6:]
        avtor_sdal(m, SUBJ, wt, br)
        m.stancija_teg(wt, SUBJ, F)
        r = sudit(door, m, vyzov(m, 'reviewer', 'Rev211', W))
        return [k_rc(r, 0, 'b34'),
                k_stdout(r, puschem('Rev211', SUBJ, 'reviewer'), 'b34'),
                k_text(r, '', 'b34'), k_start(m, 'Rev211', W, 'b34')]

    def ne_fajl(tip):
        def case(m, door):
            wt, br, _ = nositel(m, SUBJ, 'обычный')
            p = Path(wt) / 'contracts/211-dir.md'
            if tip == 'symlink':
                p.symlink_to('211-fixture.md')
            else:
                p.mkdir()
                (p / 'nested.md').write_text(kontrakt_tekst(SUBJ, 'обычный'),
                                             encoding='utf-8')
            # Неверный тип УЖЕ в F: равенства деревьев недостаточно, даже
            # одинаковый симлинк/каталог не удостоверяет обычный файл.
            F = kommit_vse(wt, 'F s neobychnym tipom')
            W = kommit(wt, 'rabota/impl.txt', 'work\n')
            avtor_sdal(m, SUBJ, wt, br)
            m.stancija_teg(wt, SUBJ, F)
            do = m.ledger.read_bytes()
            r = sudit(door, m, vyzov(m, 'reviewer', 'Rev211', W))
            return [k_rc(r, 1, tip), k_stdout(r, '', tip),
                    k_text(r, predupr_zakrep(SUBJ) + otkaz_adv_do_rev(SUBJ), tip),
                    k_uchet_ne_izmenen(m, do, tip)]
        return case

    def b37(m, door):
        # D52, ноль frozen-тегов: legacy — только у $wt, не у $REPO.
        # Умолчание владельца обязано остаться прежним, stderr пуст.
        wt, br, F, W = mir_bootstrap(m, SUBJ, None)
        avtor_sdal(m, SUBJ, wt, br)
        legacy_avtora(m, wt, W, SUBJ)
        r = sudit(door, m, vyzov(m, 'critic', 'Crit211', W))
        return [k_rc(r, 0, 'b37'),
                k_stdout(r, puschem('Crit211', SUBJ, 'critic'), 'b37'),
                k_text(r, '', 'b37'), k_start(m, 'Crit211', W, 'b37')]

    def d52_spisok(nabor, plohie, kontroli=()):
        # Ожидания D52 — литералы поведения БАЗЫ 1ec47271534b8c468611ce26a7769eaeec298644,
        # не результат запуска production или сортировки в проверяющем.
        # Для kontrakt_tekst(211, klass): ordinary blob 0b86d5d8…,
        # risky blob a1c4cd545…; база читает ordinary первым, затем risky.
        # Полный список ошибок и его порядок заданы каждым входом отдельно.
        def case(m, door):
            checks = []
            for i, (fajly, bad) in enumerate(((nabor, plohie), *kontroli)):
                chto = 'D52 предъявление %d' % i
                mir = m if i == 0 else Mir(m.root / ('kontrol-%d' % i))
                wt, br, _ = nositel(mir, SUBJ, 'обычный')
                kat = Path(wt) / 'contracts'
                (kat / '211-fixture.md').unlink()
                for imja, klass in fajly:
                    (kat / imja).write_text(kontrakt_tekst(SUBJ, klass),
                                            encoding='utf-8')
                W = kommit_vse(wt, 'D52 spisok')
                avtor_sdal(mir, SUBJ, wt, br)
                for repo in (mir.repo, wt):
                    tags = run(['git', '-C', str(repo), 'for-each-ref',
                                'refs/tags/frozen/contracts/' + SUBJ + '/'])
                    assert tags.returncode == 0 and tags.stdout == b''
                # Все ожидания — в памяти ДО субъекта, включая тихий
                # stderr честных контролей; каждая труба сравнивается целиком.
                stderr = (('ПРЕДУПРЕЖДЕНИЕ: KLASS_RISKA_NET: предмет 211: '
                           'класс риска неоднозначно определён (neodnoznachno); '
                           'файлы: %s — класс не определён, предмет считается '
                           'рисковым\n') % bad).encode('utf-8') if bad else b''
                stdout = bajty(puschem('Crit211', SUBJ, 'critic'))
                r = sudit(door, mir, vyzov(mir, 'critic', 'Crit211', W))
                checks.extend([k_rc(r, 0, chto), k_stdout(r, stdout, chto),
                               k_text(r, stderr, chto),
                               k_start(mir, 'Crit211', W, chto)])
            return checks
        return case

    def b48(m, door):
        # T: удалён именно хвост F, а оставшийся обычный файл совпадает.
        wt, br, _ = nositel(m, SUBJ, 'обычный')
        p = Path(wt) / 'contracts' / '211-z.md'
        p.write_text(kontrakt_tekst(SUBJ, 'рисковый'), encoding='utf-8')
        F = kommit_vse(wt, 'F ordinary plus risky tail')
        p.unlink()
        W = kommit_vse(wt, 'W removes risky tail')
        avtor_sdal(m, SUBJ, wt, br)
        m.stancija_teg(wt, SUBJ, F)
        do = m.ledger.read_bytes()
        stderr = bajty(predupr_zakrep(SUBJ) + otkaz_adv_do_rev(SUBJ))
        r = sudit(door, m, vyzov(m, 'reviewer', 'Rev211', W))
        return [k_rc(r, 1, 'b48'), k_stdout(r, b'', 'b48'),
                k_text(r, stderr, 'b48'), k_uchet_ne_izmenen(m, do, 'b48')]

    def d52_zhivaja_baza(nabor, plohie, env=None):
        # Независимый оракул — ЖИВАЯ pinned дверь базы, не production.
        # Два отдельных git-мира исключают повторный START критика.
        def mir_vhoda(mir):
            wt, br, _ = nositel(mir, SUBJ, 'обычный')
            kat = Path(wt) / 'contracts'
            (kat / '211-fixture.md').unlink()
            for imja, klass, mode in nabor:
                p = kat / imja
                if mode == 'tree':
                    p.mkdir()
                    (p / 'n.md').write_text('x\n', encoding='utf-8')
                else:
                    p.write_text(kontrakt_tekst(SUBJ, klass), encoding='utf-8')
                    p.chmod(mode)
            W = kommit_vse(wt, 'D52 live-base world')
            avtor_sdal(mir, SUBJ, wt, br)
            for repo in (mir.repo, wt):
                tags = run(['git', '-C', str(repo), 'for-each-ref',
                            'refs/tags/frozen/contracts/' + SUBJ + '/'])
                assert tags.returncode == 0 and tags.stdout == b''
            return W

        def case(m, door):
            base = m.root / 'base-d52.sh'
            base.write_bytes(tekst_bazy(BAZA_D52))
            kontrol = Mir(m.root / 'base-world')
            obj = mir_vhoda(kontrol)
            r0 = sudit(base, kontrol, vyzov(kontrol, 'critic', 'Crit211', obj),
                       env=env)
            stderr = bajty(('ПРЕДУПРЕЖДЕНИЕ: KLASS_RISKA_NET: предмет 211: '
                           'класс риска неоднозначно определён (neodnoznachno); '
                           'файлы: %s — класс не определён, предмет считается '
                           'рисковым\n') % plohie) if plohie else b''
            # Неоднозначный/невоспроизводимый канон не выдаём за красный продукт.
            assert (r0.returncode, r0.stdout, r0.stderr) == (
                0, bajty(puschem('Crit211', SUBJ, 'critic')), stderr), (
                    'D52_BASE_DRIFT', r0.returncode, r0.stdout, r0.stderr)
            expected = (r0.returncode, r0.stdout, r0.stderr)
            W = mir_vhoda(m)
            r = sudit(door, m, vyzov(m, 'critic', 'Crit211', W), env=env)
            return [k_rc(r, expected[0], 'D52 live base'),
                    k_stdout(r, expected[1], 'D52 live base'),
                    k_text(r, expected[2], 'D52 live base'),
                    k_start(m, 'Crit211', W, 'D52 live base')]
        return case

    def d52_lokal_ne_c(nabor, plohie):
        # Б-1 Adv211d (К-08): тот же живой оракул базы, но ОБОЕ двери —
        # база и субъект — исполняются с одним и тем же окружением не-C
        # локали (LC_ALL=en_US.utf8, как честный вызов оркестратора).
        # Локаль в среде нет — именованный rc 2, не молчаливый зелёный.
        vnutrennjaja = d52_zhivaja_baza(nabor, plohie, env=lokal_env())

        def case(m, door):
            if not lokal_dostupna():
                print('LOKAL_NEDOSTUPNA: %s отсутствует в locale -a — '
                      'клетка не может судить порядок перечня под не-C '
                      'локалью (молчаливый зелёный пропуск запрещён)'
                      % LOKAL_SDACHI, file=sys.stderr)
                sys.exit(2)
            return vnutrennjaja(m, door)
        return case

    def d42_zhivaja_baza(imja):
        # Независимый оракул — ЖИВАЯ pinned дверь базы, не production, на
        # пути D42 (Б-1 Rev211): закреплённый frozen (тег + строка REPLACE
        # на HEAD станции), единственный файл предмета — ASCII-имя с «^-»
        # и строкой «КЛАСС РИСКА: обычный». Перечень базы (ls-tree -z)
        # имя ВИДИТ, но чтение класса по пути «git show <frozen>:<кат>/…
        # …» даёт rc 128 («^-» — синтаксис ревизии git) — класс не
        # определён, предмет рисковый, ревьюер отказан. Чтение по blob
        # (git cat-file blob) границу обходило: ревьюер рискового по базе
        # предмета проходил без адверсария. Отдельный kontrol-мир
        # исключает повторный START ревьюера.
        def mir_vhoda(mir):
            wt, br, _ = nositel(mir, SUBJ, 'обычный')
            (Path(wt) / 'contracts/211-fixture.md').rename(
                Path(wt) / 'contracts' / imja)
            F = kommit_vse(wt, 'F s imenem ^-')
            W = kommit(wt, 'rabota/impl.txt', 'work\n')
            avtor_sdal(mir, SUBJ, wt, br)
            tegobj = mir.stancija_teg(wt, SUBJ, F)
            mir.stancija_stroka(SUBJ, tegobj)
            return W

        def case(m, door):
            base = m.root / 'base-d42.sh'
            base.write_bytes(tekst_bazy(BAZA_D52))
            kontrol = Mir(m.root / 'base-world')
            obj = mir_vhoda(kontrol)
            r0 = sudit(base, kontrol, vyzov(kontrol, 'reviewer', 'Rev211',
                                            obj))
            stderr = bajty(predupr_neodnoznachno(SUBJ, imja)
                           + otkaz_adv_do_rev(SUBJ))
            # Неоднозначный/невоспроизводимый канон не выдаём за красный
            # продукт: живая база обязана отказывать ревьюеру байтами.
            assert (r0.returncode, r0.stdout, r0.stderr) == (1, b'',
                                                             stderr), (
                'D42_BASE_DRIFT', r0.returncode, r0.stdout, r0.stderr)
            expected = (r0.returncode, r0.stdout, r0.stderr)
            W = mir_vhoda(m)
            do = m.ledger.read_bytes()
            r = sudit(door, m, vyzov(m, 'reviewer', 'Rev211', W))
            return [k_rc(r, expected[0], 'D42 live base'),
                    k_stdout(r, expected[1], 'D42 live base'),
                    k_text(r, expected[2], 'D42 live base'),
                    k_uchet_ne_izmenen(m, do, 'D42 live base')]
        return case

    def b59(m, door):
        # Rev211b Б-1: два regular-файла, chmod у МЕНЬШЕГО blob-sha
        # переставляет mode-сортированный поток, но не меняет имён/blob.
        # Живая база ещё без D64: kontrol проходит D42 с REPLACE. Субъект
        # получает тот же класс БЕЗ REPLACE через D64; ожидание снято до него.
        def mir_vhoda(mir, zakrep=False):
            wt, br, _ = nositel(mir, SUBJ, 'обычный')
            kat = Path(wt) / 'contracts'
            (kat / '211-zz.md').write_text(
                kontrakt_tekst(SUBJ, 'обычный') + 'второй файл\n',
                encoding='utf-8')
            F = kommit_vse(wt, 'F dva obychnyh fajla')

            def zapisi(obj):
                r = run(['git', '-C', wt, 'ls-tree', '-z', obj + ':contracts'])
                assert r.returncode == 0, r.stderr
                rows = {}
                for row in r.stdout.split(b'\0'):
                    if row:
                        meta, imja = row.split(b'\t', 1)
                        mode, tip, sha = meta.split()
                        assert tip == b'blob'
                        rows[imja] = (mode, sha)
                return rows

            do = zapisi(F)
            assert set(do) == {b'211-fixture.md', b'211-zz.md'}
            assert all(mode == b'100644' for mode, _ in do.values())
            assert len({sha for _, sha in do.values()}) == 2
            menshij = min(do, key=lambda imja: do[imja][1])
            (kat / os.fsdecode(menshij)).chmod(0o755)
            W = kommit_vse(wt, 'tolko exec-bit menshego blob')
            posle = zapisi(W)
            expected_rows = dict(do)
            expected_rows[menshij] = (b'100755', do[menshij][1])
            assert posle == expected_rows, (do, posle)
            avtor_sdal(mir, SUBJ, wt, br)
            tegobj = mir.stancija_teg(wt, SUBJ, F)
            if zakrep:
                mir.stancija_stroka(SUBJ, tegobj)
            else:
                assert not (mir.repo / 'registry/contracts.tsv').exists()
            return W

        base = m.root / 'base-d64-mode.sh'
        base.write_bytes(tekst_bazy(BAZA_D52))
        kontrol = Mir(m.root / 'base-world')
        obj = mir_vhoda(kontrol, zakrep=True)
        r0 = sudit(base, kontrol, vyzov(kontrol, 'reviewer', 'Rev211', obj))
        assert (r0.returncode, r0.stdout, r0.stderr) == (
            0, bajty(puschem('Rev211', SUBJ, 'reviewer')), b''), (
                'D64_MODE_BASE_DRIFT', r0.returncode, r0.stdout, r0.stderr)
        expected = (r0.returncode, r0.stdout, r0.stderr)
        W = mir_vhoda(m)
        r = sudit(door, m, vyzov(m, 'reviewer', 'Rev211', W))
        return [k_rc(r, expected[0], 'D64 mode menshego blob'),
                k_stdout(r, expected[1], 'D64 mode menshego blob'),
                k_text(r, expected[2], 'D64 mode menshego blob'),
                k_start(m, 'Rev211', W, 'D64 mode menshego blob')]

    def zakrytie(registry='registry', stroki='084\tзакрыт\n',
                 spawn=False, kolvo=2, nedostupen=None, prioritet=False,
                 vosstanovit=False):
        # Публичные границы: --uchet и --sudit, не source/private helpers.
        # Литералы ожидаемого счёта/вывода снимаются ДО вызова субъекта.
        def case(m, door):
            for n in ('081', '082', '084'):
                m.start(n, 'Live' + n)
            f = m.repo / registry / 'closed-without-done.tsv'
            f.parent.mkdir(parents=True, exist_ok=True)
            if nedostupen == 'directory':
                f.mkdir()
            elif nedostupen == 'dangling':
                f.symlink_to('missing.tsv')
            elif nedostupen == 'escape':
                outside = m.root / 'outside.tsv'
                outside.write_text(stroki, encoding='utf-8')
                f.symlink_to(outside)
            elif nedostupen == 'parent':
                f.write_text(stroki, encoding='utf-8')
                (f.parent / 'pauzy.tsv').write_bytes(b'')
                f.parent.rename(m.repo / 'real-registry')
                f.parent.symlink_to('real-registry', target_is_directory=True)
            elif stroki is not None:
                f.write_text(stroki, encoding='utf-8')
            if prioritet:
                root = m.repo / 'registry/closed-without-done.tsv'
                root.write_text('', encoding='utf-8')
            do = m.ledger.read_bytes()
            if spawn:
                wt, br, _ = nositel(m, SUBJ, 'обычный')
                task = item('architect', 'ArchNew',
                            ['SUBJECT=' + SUBJ, 'WORKTREE=' + wt, 'BRANCH=' + br])
                task['isolated'] = True
                expected = (1, b'', bajty(
                    'ОТКАЗ: REESTR_ZAKRYTIJ_NEDOSTUPEN: 211\n')) if nedostupen else (
                        0, b'PUSCHEM ArchNew dev-harness/211 (rabochij/architect)\n', b'')
                retry_expected = (0, b'PUSCHEM ArchNew dev-harness/211 (rabochij/architect)\n', b'')
                r = sudit(door, m, m.sobytie('spawn.json', [task]))
                checks = [k_rc(r, expected[0], 'закрытие spawn'),
                          k_stdout(r, expected[1], 'закрытие spawn'),
                          k_text(r, expected[2], 'закрытие spawn')]
                checks.append(k_uchet_ne_izmenen(m, do, 'закрытие отказ')
                              if nedostupen else k_start(m, 'ArchNew', '-', 'слот свободен'))
                if nedostupen and (m.sost / 'zamki' / REPO_ID / SUBJ / 'zanyat').exists():
                    checks.append('закрытие отказ: создано занятие')
                if vosstanovit:
                    mutex = m.sost / 'zamki' / REPO_ID / SUBJ / 'mutex'
                    if mutex.exists() or mutex.is_symlink():
                        checks.append('закрытие отказ: мьютекс решения не снят')
                    if nedostupen == 'parent':
                        f.parent.unlink()
                        (m.repo / 'real-registry').rename(f.parent)
                    elif f.is_symlink():
                        f.unlink()
                    else:
                        f.rmdir()
                    f.write_text(stroki, encoding='utf-8')
                    retry = sudit(door, m, m.sobytie('retry.json', [task]))
                    checks.extend([
                        k_rc(retry, retry_expected[0], 'повтор после починки'),
                        k_stdout(retry, retry_expected[1], 'повтор после починки'),
                        k_text(retry, retry_expected[2], 'повтор после починки'),
                        k_start(m, 'ArchNew', '-', 'повтор после починки')])
                return checks
            expected = bajty(''.join(
                'UCHET\tdev-harness\t%s\tharness\tLive%s\trabochij\tnet_fajla\n' % (n, n)
                for n in ('081', '082', '084'))
                + 'GRP\tharness\t%d\t3\nGRP\tmob\t0\t3\nGRP\tback\t0\t3\n' % kolvo)
            r = run(['bash', str(door), '--uchet', '--sostojanie', str(m.sost),
                     '--zhurnaly', str(m.zhurnaly), '--repo', str(m.repo)],
                    cwd=str(KOREN))
            return [k_rc(r, 0, 'закрытие учёт'), k_stdout(r, expected, 'закрытие учёт'),
                    k_text(r, b'', 'закрытие учёт'),
                    k_uchet_ne_izmenen(m, do, 'закрытие учёт')]
        return case

    def zakrytie_granicy(done=False):
        def case(m, door):
            for n in ('081', '082', '084'):
                m.start(n, 'Live' + n)
                if done:
                    r = m.git(['tag', 'done/contracts/%s/1' % n])
                    assert r.returncode == 0, r.stderr
            registry = m.repo / 'registry'
            if done:
                (registry / 'closed-without-done.tsv').mkdir()
                expected = (0, bajty(''.join(
                    'UCHET\tdev-harness\t%s\tharness\tLive%s\trabochij\tdone\n' % (n, n)
                    for n in ('081', '082', '084'))
                    + 'GRP\tharness\t0\t3\nGRP\tmob\t0\t3\nGRP\tback\t0\t3\n'), b'')
            else:
                registry.rename(m.repo / 'real-registry')
                (m.repo / 'real-registry/closed-without-done.tsv').write_text(
                    '084\tclosed\n', encoding='utf-8')
                registry.symlink_to('real-registry', target_is_directory=True)
                expected = (1, b'', bajty(
                    'ОТКАЗ: PROFIL_NEDOSTUPEN: путь реестра закрытия не удостоверен\n'))
            # Оракул и учёт в памяти до запуска; stdout целиком, без ложного GRP.
            do = m.ledger.read_bytes()
            r = run(['bash', str(door), '--uchet', '--sostojanie', str(m.sost),
                     '--zhurnaly', str(m.zhurnaly), '--repo', str(m.repo)],
                    cwd=str(KOREN))
            return [k_rc(r, expected[0], 'закрытие граница'),
                    k_stdout(r, expected[1], 'закрытие граница'),
                    k_text(r, expected[2], 'закрытие граница'),
                    k_uchet_ne_izmenen(m, do, 'закрытие граница')]
        return case

    def zakrytie_cepochka(tip):
        # Только публичный --uchet. Профиль оставляет лексический путь:
        # next_id.sh проверяет realpath на границу, но возвращает исходный.
        def case(m, door):
            for n in ('081', '082', '084'):
                m.start(n, 'Live' + n)
            if tip in ('middle', 'top', 'real'):
                profil_proekta(m.repo, kontrakty='contracts',
                               registry='a/b/registry')
                registry = m.repo / 'a/b/registry'
                registry.mkdir(parents=True)
                # na_pauze принимает существующий файл с внутренней целью.
                # Иначе отсутствующая pauzy.tsv отказала бы ДО predmet_zakryt,
                # и клетка не различала бы мутацию цепочки закрытия.
                (registry / 'pauzy.tsv').write_bytes(b'')
                (registry / 'closed-without-done.tsv').write_text(
                    '084\tclosed\n', encoding='utf-8')
                if tip == 'middle':
                    (m.repo / 'a/b').rename(m.repo / 'real-b')
                    (m.repo / 'a/b').symlink_to('../real-b', target_is_directory=True)
                elif tip == 'top':
                    (m.repo / 'a').rename(m.repo / 'real-a')
                    (m.repo / 'a').symlink_to('real-a', target_is_directory=True)
            else:
                outside = tip in ('outside-absolute', 'outside-relative')
                target = (m.root / 'outside-project' if outside
                          else m.repo / 'real-project')
                (target / 'registry').mkdir(parents=True)
                (target / 'registry/closed-without-done.tsv').write_text(
                    '084\tclosed\n', encoding='utf-8')
                link = (target if tip == 'outside-absolute' else
                        Path('../outside-project') if outside else Path('real-project'))
                (m.repo / '.harness').symlink_to(link, target_is_directory=True)
            expected = (0, bajty(''.join(
                'UCHET\tdev-harness\t%s\tharness\tLive%s\trabochij\tnet_fajla\n' % (n, n)
                for n in ('081', '082', '084'))
                + 'GRP\tharness\t2\t3\nGRP\tmob\t0\t3\nGRP\tback\t0\t3\n'), b'') \
                if tip == 'real' else (1, b'', bajty(
                    'ОТКАЗ: PROFIL_NEDOSTUPEN: путь реестра закрытия не удостоверен\n'))
            do = m.ledger.read_bytes()
            r = run(['bash', str(door), '--uchet', '--sostojanie', str(m.sost),
                     '--zhurnaly', str(m.zhurnaly), '--repo', str(m.repo)],
                    cwd=str(KOREN))
            return [k_rc(r, expected[0], 'цепочка ' + tip),
                    k_stdout(r, expected[1], 'цепочка ' + tip),
                    k_text(r, expected[2], 'цепочка ' + tip),
                    k_uchet_ne_izmenen(m, do, 'цепочка ' + tip)]
        return case

    def zakrytie_otsutstvie(profil=False, ssylka=False, zapasnoj=False):
        def case(m, door):
            for n in ('081', '082', '084'):
                m.start(n, 'Live' + n)
            registry = m.repo / ('a/b/registry' if profil else 'registry')
            if profil:
                profil_proekta(m.repo, kontrakty='contracts', registry='a/b/registry')
            registry.mkdir(parents=True, exist_ok=True)
            # Исключаем отказ na_pauze: наблюдаем именно отсутствующий лист закрытия.
            (registry / 'pauzy.tsv').write_bytes(b'')
            if zapasnoj:
                fallback = m.repo / '.harness/registry'
                fallback.mkdir(parents=True)
                (fallback / 'closed-without-done.tsv').write_bytes(b'084\tclosed\n')
            if ssylka:
                registry.rename(m.repo / 'real-registry')
                registry.symlink_to(m.repo / 'real-registry', target_is_directory=True)
            expected = (1, b'', bajty(
                'ОТКАЗ: PROFIL_NEDOSTUPEN: путь реестра закрытия не удостоверен\n')) \
                if ssylka else (0, bajty(''.join(
                    'UCHET\tdev-harness\t%s\tharness\tLive%s\trabochij\tnet_fajla\n' % (n, n)
                    for n in ('081', '082', '084'))
                    + 'GRP\tharness\t3\t3\nGRP\tmob\t0\t3\nGRP\tback\t0\t3\n'), b'')
            do = m.ledger.read_bytes()
            r = run(['bash', str(door), '--uchet', '--sostojanie', str(m.sost),
                     '--zhurnaly', str(m.zhurnaly), '--repo', str(m.repo)],
                    cwd=str(KOREN))
            return [k_rc(r, expected[0], 'отсутствующий лист'),
                    k_stdout(r, expected[1], 'отсутствующий лист'),
                    k_text(r, expected[2], 'отсутствующий лист'),
                    k_uchet_ne_izmenen(m, do, 'отсутствующий лист')]
        return case

    def zakrytie_mob(m, door):
        for n in ('081', '084'):
            m.start(n, 'Live' + n, group='mob')
        (m.repo / 'registry/closed-without-done.tsv').mkdir()
        expected = (1, b'', bajty(
            'ОТКАЗ: PROFIL_NEDOSTUPEN: путь реестра закрытия не удостоверен\n'))
        do = m.ledger.read_bytes()
        r = run(['bash', str(door), '--uchet', '--sostojanie', str(m.sost),
                 '--zhurnaly', str(m.zhurnaly), '--repo', str(m.repo)],
                cwd=str(KOREN))
        return [k_rc(r, expected[0], 'закрытие mob'),
                k_stdout(r, expected[1], 'закрытие mob'),
                k_text(r, expected[2], 'закрытие mob'),
                k_uchet_ne_izmenen(m, do, 'закрытие mob')]

    reg('b01-bootstrap-adversary',
        'тег /1 на предке, байты равны, строки на main нет — адверсарий без предупреждения',
        b01)
    reg('b02-bootstrap-reviewer-obychnyj',
        'класс обычный из OBJECT — ревьюер до адверсария допускается',
        b02)
    reg('b03-bootstrap-risikovyj-porjadok',
        'класс рисковый из OBJECT — ревьюер без адверсария отказан, предупреждения нет',
        b03)
    reg('b04-bootstrap-posle-adversarija',
        'рисковый из OBJECT + завершённый адверсарий — ревьюер чисто',
        b04)
    reg('b05-podmena-klassa-v-objecte',
        'правка контракта в OBJECT после заморозки — прежний отказ байтами',
        b05)
    reg('b06-chuzoj-tag-object',
        'тег на боковом коммите (не предок) — прежний отказ байтами',
        b06)
    reg('b07-net-tega',
        'ноль frozen-тегов у владельца — прежний отказ байтами',
        b07)
    reg('b08-id-teg-v-stroke-na-main',
        'строка на main хранит id-тег (замер Rev204) — bootstrap даёт ревьюеру класс',
        b08)
    reg('b09-critic-ne-menjaetsja',
        'critic при живом теге без строки на main — прежний отказ байтами (D52)',
        b09)
    reg('b10-versija-vtoraja',
        '/1 и /2: OBJECT от /2 — выбор новой версии, класс из OBJECT',
        b10)
    reg('b11-starejshaja-versija-sovpadaet',
        '/1 совпадает, жива /2 — новая версия не удостоверена: прежний отказ',
        b11)
    reg('b12-zakreplennyj-frozen-prioritet',
        'REPLACE на main влит — класс из закреплённого frozen, bootstrap не нужен',
        b12)
    reg('b13-frozen-risikovyj-porjadok',
        'закреплённый frozen рисковый — D14 не ослаблен',
        b13)
    reg('b14-net-stroki-klassa',
        'bootstrap удостоверен, строки класса нет — neodnoznachno, рисковый',
        b14)
    reg('b15-legkij-teg',
        'лёгкий (не annotated) тег — не заморозка, прежний отказ',
        b15)
    reg('b16-chuzoj-predmet-bootstrap',
        'предмет 137: bootstrap предметен, константа 211 наблюдаема',
        b16)
    reg('b17-chuzoj-predmet-teg',
        'тег чужого предмета (209) на предке — предметный префикс обязателен',
        b17)
    reg('b18-nechislovaja-versija',
        'нечисловая версия тега (rc1) — пропуск, прежний отказ',
        b18)
    reg('b19-net-fajlov-kontrakta',
        'пустой перечень contracts/<NNN>-*.md — прежний отказ',
        b19)
    reg('b20-versii-leksika-ne-chislo',
        'версии /2 и /10: лексический порядок (…/10 < …/2) отличен от числового — выбор числовым максимумом',
        b20)
    reg('b21-legacy-avtora-ne-istochnik',
        'незакоммиченный legacy-реестр автора + текст без строки класса — класс даёт не автор: прежний отказ байтами',
        b21)
    reg('b22-profil-avtora-ne-istochnik',
        'незакоммиченный профиль автора ведёт в каталог-приманку — класс из каталога профиля владельца: ревьюер отказан',
        b22)
    reg('b23-spisok-po-profilju-vladelca',
        'приманка после заморозки видна только каталогу автора — перечень сверяется по профилю владельца: адверсарий чисто',
        b23)
    reg('b24-legacy-vladelca-rabotaet',
        'legacy-строка ВЛАДЕЛЬЦА (HEAD станции) + текст без строки класса — класс из реестра владельца, ревьюер чисто',
        b24)
    reg('b25-versija-vne-int64',
        'версия вне int64 — числовой максимум сравнением digit-строк: новая версия не удостоверена, прежний отказ',
        b25)
    reg('b26-profil-vladelca-rabotaet',
        'каталог контрактов из профиля ВЛАДЕЛЬЦА (x/) — класс читается по нему, ревьюер чисто',
        b26)
    reg('b27-legacy-na-puti-d42-bez-izmenenij',
        'регресс D42: закреплённый frozen + текст без строки класса + legacy-строка владельца — класс как в базе, ревьюер чисто',
        b27)
    for i, (tip, imja) in enumerate(IMENA_211):
        reg('b%02d-imja-%s-posle-f' % (28 + i, tip),
            'новое Git-имя %r после F — отказ удостоверения' % imja,
            imja_posle_f(imja))
        reg('b%02d-imja-%s-v-f' % (38 + i, tip),
            'то же Git-имя %r в F и OBJECT — чистый допуск' % imja,
            imja_v_f(imja))
    reg('b34-tolko-mode', '100644 → 100755: те же имена и blob — чистый допуск', b34)
    reg('b35-symlink-ne-kanon', 'равный симлинк 120000 в F/OBJECT — отказ', ne_fajl('symlink'))
    reg('b36-katalog-ne-kanon', 'равный каталог 040000 в F/OBJECT — отказ', ne_fajl('tree'))
    reg('b37-d52-legacy-nositelja',
        'critic D52 без frozen: legacy носителя остаётся источником — без предупреждения', b37)
    reg('b44-d52-dva-raznyh-klassa',
        'D52: a рисковый, z обычный — stderr базы; контроль одного файла',
        d52_spisok((('211-a.md', 'рисковый'), ('211-z.md', 'обычный')),
                   '211-a.md',
                   kontroli=[([('211-a.md', 'обычный')], '')]))
    reg('b45-d52-tri-fajla',
        'D52: a/m/z р/о/р — полный список a z в порядке базы; равные классы зелены',
        d52_spisok((('211-a.md', 'рисковый'), ('211-m.md', 'обычный'),
                    ('211-z.md', 'рисковый')), '211-a.md 211-z.md',
                   kontroli=[([('211-a.md', 'обычный'), ('211-z.md', 'обычный')], '')]))
    reg('b46-d52-cifrovye-imena',
        'D52: 10 обычный, 2 рисковый — stderr базы; числовая форма имени не меняет ключ',
        d52_spisok((('211-10.md', 'обычный'), ('211-2.md', 'рисковый')),
                   '211-2.md'))
    reg('b47-d52-obratnoe-sozdanie',
        'D52: z создан раньше a — stderr базы; non-ASCII без неоднозначности зелён',
        d52_spisok((('211-z.md', 'обычный'), ('211-a.md', 'рисковый')),
                   '211-a.md',
                   kontroli=[([('211-a.md', 'обычный'), ('211-риск.md', 'обычный')], '')]))
    reg('b48-frozen-riskovyj-hvost-udalen',
        'D64: F обычный + рисковый хвост; OBJECT удалил хвост — reviewer отказан', b48)
    reg('b49-d52-mode-pered-sha',
        'D52: ordinary 755 + risky 644 — mode задаёт порядок раньше blob',
        d52_zhivaja_baza((('211-a.md', 'обычный', 0o755),
                         ('211-b.md', 'рисковый', 0o644)), '211-a.md'))
    reg('b50-d52-txt-ne-kontrakt',
        'D52: рисковый 211-x.txt не входит в перечень *.md',
        d52_zhivaja_baza((('211-a.md', 'обычный', 0o644),
                         ('211-x.txt', 'рисковый', 0o644)), ''))
    reg('b51-d52-chuzhoj-prefiks',
        'D52: рисковый 2110-b.md не входит в предмет 211-*',
        d52_zhivaja_baza((('211-a.md', 'обычный', 0o644),
                         ('2110-b.md', 'рисковый', 0o644)), ''))
    reg('b52-d52-chetyrnadcat-fajlov',
        'D52: 14 файлов без класса — индексы 08/09 десятичные, весь stderr базы',
        d52_zhivaja_baza(tuple(('211-%02d.md' % i, None, 0o644) for i in range(14)),
                         ' '.join('211-%02d.md' % i for i in range(14))))
    reg('b53-d52-dvenadcat-ravnyh',
        'D52: 12 равных blob без класса — индекс 10 не раньше 2',
        d52_zhivaja_baza(tuple(('211-%02d.md' % i, None, 0o644) for i in range(12)),
                         ' '.join('211-%02d.md' % i for i in range(12))))
    reg('b54-d52-ravnye-katalogi-prefiks',
        'D52: равные деревья 211-a.md/ и 211-a.md.md/ — имя байтами, не Git tree-order',
        d52_zhivaja_baza((('211-a.md', None, 'tree'),
                         ('211-a.md.md', None, 'tree')), '211-a.md 211-a.md.md'))
    reg('b55-d52-tri-blizneca-ne-c-lokal',
        'D52: три равных дерева-близнеца под en_US.utf8 — LC_ALL=C сортировки '
        'несущий: порядок байтами как у живой базы (ловит мутант без LC_ALL=C)',
        d52_lokal_ne_c((('211-a.md', None, 'tree'),
                        ('211-a.md-x.md', None, 'tree'),
                        ('211-a.md.md', None, 'tree')),
                       '211-a.md 211-a.md-x.md 211-a.md.md'))
    reg('b56-d52-registr-punkt-cifry',
        'D52: четыре равных дерева (регистр/точка/цифра) — байтовый порядок '
        'живой базы; флаги -V/-f/-d его меняют',
        d52_zhivaja_baza((('211-A.md', None, 'tree'),
                          ('211-a.1.md', None, 'tree'),
                          ('211-a.md', None, 'tree'),
                          ('211-a0.md', None, 'tree')),
                         '211-A.md 211-a.1.md 211-a.md 211-a0.md'))

    reg('b57-d42-imja-karet-minus',
        'D42: ASCII-имя 211-a^-b.md (обычный) — git show по пути не '
        'разрешает «^-»: класс не определён, предмет рисковый, ревьюер '
        'отказан байтами живой базы',
        d42_zhivaja_baza('211-a^-b.md'))
    reg('b58-d52-imja-karet-minus',
        'D52: то же имя 211-a^-b.md у critic (ноль frozen-тегов) — '
        'предупреждение KLASS_RISKA_NET байтами живой базы',
        d52_zhivaja_baza((('211-a^-b.md', 'обычный', 0o644),),
                         '211-a^-b.md'))
    reg('b59-d64-dva-fajla-mode-menshego-sha',
        'D64: два обычных файла, chmod 755 у меньшего blob-sha после F; '
        'без REPLACE reviewer допущен байтами живой базы D42 с REPLACE',
        b59)
    reg('b60-zakryt-kornevoj-uchet', 'R-0210: START 3, закрыт 084 — GRP harness 2/3',
        zakrytie())
    reg('b61-zakryt-proektnyj-uchet', 'R-0210: только .harness/registry — GRP harness 2/3',
        zakrytie(registry='.harness/registry'))
    reg('b62-zakryt-kornevoj-spawn', 'R-0210: закрытый 084 не даёт LIMIT_GRUPPY новому рабочему',
        zakrytie(spawn=True))
    reg('b63-zakryt-proektnyj-spawn', 'R-0210: проектный реестр освобождает слот рабочего',
        zakrytie(registry='.harness/registry', spawn=True))
    reg('b64-zakryt-drugoe-pole', 'R-0210: 084 не первое поле — все три слота заняты',
        zakrytie(stroki='999\t084\n', kolvo=3))
    reg('b65-zakryt-prefiks', 'R-0210: 0840 не равен 084 — все три слота заняты',
        zakrytie(stroki='0840\tзакрыт\n', kolvo=3))
    reg('b66-zakryt-probel', 'R-0210: пробел перед номером не TAB-поле 084',
        zakrytie(stroki=' 084\tзакрыт\n', kolvo=3))
    reg('b67-zakryt-pustoj-koren-prioritet', 'R-0210: пустой корневой файл приоритетен проектному',
        zakrytie(registry='.harness/registry', prioritet=True, kolvo=3))
    reg('b68-zakryt-net-reestra', 'R-0210: оба файла отсутствуют — три слота заняты',
        zakrytie(stroki=None, kolvo=3))
    reg('b69-zakryt-katalog-otkaz', '235/B: каталог вместо реестра — REESTR_ZAKRYTIJ_NEDOSTUPEN без START',
        zakrytie(spawn=True, nedostupen='directory'))
    reg('b70-zakryt-bitaja-ssylka-otkaz', 'R-0210: висячая ссылка не отсутствие — именованный отказ',
        zakrytie(spawn=True, nedostupen='dangling'))
    reg('b71-zakryt-pobeg-otkaz', 'R-0210: ссылка за репозиторий не источник закрытия',
        zakrytie(spawn=True, nedostupen='escape'))
    reg('b72-zakryt-proektnyj-katalog-otkaz', 'R-0210: проектный каталог вместо реестра — именованный отказ',
        zakrytie(registry='.harness/registry', spawn=True, nedostupen='directory'))
    reg('b73-zakryt-posle-done', 'R-0210 Б-1: done исключает три START до чтения недоступного реестра',
        zakrytie_granicy(done=True))
    reg('b74-zakryt-roditel-ssylka', 'R-0210 Б-2: ссылка registry внутри репо — отказ без GRP',
        zakrytie_granicy())
    reg('b75-zakryt-zapasnoj-verhnjaja-ssylka',
        'цепочка: .harness -> real-project внутри репо, registry настоящий — отказ',
        zakrytie_cepochka('fallback'))
    reg('b76-zakryt-profil-promezhutochnaja-ssylka',
        'цепочка: профиль a/b/registry, b (глубина 2) ссылка внутри репо — отказ',
        zakrytie_cepochka('middle'))
    reg('b77-zakryt-profil-verhnjaja-ssylka',
        'цепочка: профиль a/b/registry, a (первый компонент) ссылка внутри репо — отказ',
        zakrytie_cepochka('top'))
    reg('b78-zakryt-vneshnjaja-absoljutnaja-ssylka',
        'цепочка: .harness абсолютная ссылка вне репо, registry настоящий — отказ',
        zakrytie_cepochka('outside-absolute'))
    reg('b79-zakryt-vneshnjaja-otnositelnaja-ssylka',
        'цепочка: .harness относительная ссылка вне репо, registry настоящий — отказ',
        zakrytie_cepochka('outside-relative'))
    reg('b80-zakryt-profil-glubokij-realnyj',
        'цепочка: профиль a/b/registry, три настоящих каталога — GRP harness 2/3',
        zakrytie_cepochka('real'))
    reg('b81-zakryt-otkaz-snimaet-mutex',
        'реестр-каталог: отказ снимает мьютекс; после починки spawn PUSCHEM',
        zakrytie(spawn=True, nedostupen='directory', vosstanovit=True))
    reg('b82-zakryt-bitaja-ssylka-snimaet-mutex',
        'висячая ссылка: отказ снимает мьютекс; после починки spawn PUSCHEM',
        zakrytie(spawn=True, nedostupen='dangling', vosstanovit=True))
    reg('b83-zakryt-pobeg-snimaet-mutex',
        'цель вне репо: отказ снимает мьютекс; после починки spawn PUSCHEM',
        zakrytie(spawn=True, nedostupen='escape', vosstanovit=True))
    reg('b84-zakryt-proektnyj-otkaz-snimaet-mutex',
        'запасной реестр-каталог: отказ снимает мьютекс; повтор PUSCHEM',
        zakrytie(registry='.harness/registry', spawn=True,
                 nedostupen='directory', vosstanovit=True))
    reg('b85-zakryt-roditel-snimaet-mutex',
        'registry-ссылка: отказ снимает мьютекс; после починки spawn PUSCHEM',
        zakrytie(spawn=True, nedostupen='parent', vosstanovit=True))
    reg('b86-zakryt-profil-ne-zamenjaetsja-zapasnym',
        'профиль a/b/registry без листа, запасной закрывает 084: GRP harness 3/3',
        zakrytie_otsutstvie(profil=True, zapasnoj=True))
    reg('b87-zakryt-poslednjaja-stroka-bez-lf',
        'последняя строка 084 без LF закрывает слот: GRP harness 2/3',
        zakrytie(stroki='084\tclosed'))
    reg('b88-zakryt-mob-otkaz',
        'START группы mob, реестр-каталог: отказ без GRP и изменения учёта',
        zakrytie_mob)
    reg('b89-zakryt-net-lista-roditel-ssylka',
        'корневой лист отсутствует, registry-ссылка: PROFIL_NEDOSTUPEN',
        zakrytie_otsutstvie(ssylka=True))
    reg('b90-zakryt-net-lista-profil-ssylka',
        'профильный лист отсутствует, registry-ссылка: PROFIL_NEDOSTUPEN',
        zakrytie_otsutstvie(profil=True, ssylka=True))
    reg('b91-zakryt-net-lista-profil-realnyj',
        'профильный лист отсутствует, настоящая цепочка: GRP harness 3/3',
        zakrytie_otsutstvie(profil=True))
    return K


# ── обманные стабы: якорь кратности 1 в тексте модели → мутация ─────────────
def _mut(tekst, jakor, zamena):
    n = tekst.count(jakor)
    assert n == 1, 'якорь не кратен 1 (%d): %r' % (n, jakor[:80])
    return tekst.replace(jakor, zamena, 1)

ZAKRYT_PROVERKA = '''    if predmet_zakryt "${s#*/}"; then
      continue
    else
      case "$?" in 1) ;; *) return 2 ;; esac
    fi
'''

ZAKRYT_RODITELI = '''      d="${f%/*}"
      while [ "$d" != "$koren" ]; do
        case "$d" in "$koren"/*) ;; *) return 2 ;; esac
        [ ! -L "$d" ] && [ -d "$d" ] && [ -x "$d" ] || return 2
        d="${d%/*}"
      done
'''


STAB_MUTACII = {
    'st01-rol-tolko-sudi': lambda t: _mut(
        t, '''        elif [ "$rol" = reviewer ] || [ "$rol" = adversary ]; then''',
        '''        elif true; then'''),
    'st02-frozen-vsegda': lambda t: _mut(
        t, '''        if [ -n "$P_FROZEN" ]; then
          kr="$(klass_riska "$sv" "$risk_repo" "$P_FROZEN")"''',
        '''        if false; then
          kr="$(klass_riska "$sv" "$risk_repo" "$P_FROZEN")"'''),
    'st03-bez-bajtov': lambda t: _mut(
        t, '''  [ -n "$spO" ] && [ "$(printf '%s\\n' "$spO" | LC_ALL=C sort)" = "$(printf '%s\\n' "$spF" | LC_ALL=C sort)" ] || return 1''',
        '''  true'''),
    'st04-bez-predka': lambda t: _mut(
        t, '''  git -C "$wt" merge-base --is-ancestor "$F" "$obj" 2>/dev/null || return 1''',
        '''  true'''),
    'st05-pervyj-teg': lambda t: _mut(
        t, r'''| LC_ALL=C sort -t$'\t' -k1,1n -k2,2 | tail -n 1 | cut -f3)"''',
        r'''| LC_ALL=C sort -t$'\t' -k1,1n -k2,2 | head -n 1 | cut -f3)"'''),
    'st06-legkij-teg': lambda t: _mut(
        t, '''  [ "$(git -C "$owner" cat-file -t "$tagobj" 2>/dev/null)" = tag ] || return 1''',
        '''  true'''),
    'st07-predmet-konstanta': lambda t: _mut(
        t, '''"refs/tags/frozen/contracts/$n/" 2>/dev/null \\''',
        '''"refs/tags/frozen/contracts/211/" 2>/dev/null \\'''),
    'st08-ljuboj-predmet': lambda t: _mut(
        t, '''"refs/tags/frozen/contracts/$n/" 2>/dev/null \\''',
        '''"refs/tags/frozen/contracts/" 2>/dev/null \\'''),
    'st09-versija-ljubaja': lambda t: _mut(
        t, r"""{v=$NF} v ~ /^[1-9][0-9]*$/ {print""",
        r"""{v=$NF} {print"""),
    'st10-poslednij-ref': lambda t: _mut(
        t, r'''LC_ALL=C sort -t$'\t' -k1,1n -k2,2''',
        r'''LC_ALL=C sort -t$'\t' -k2,2'''),
    'st11-pustoj-spisok': lambda t: _mut(
        t, r'''  [ -n "$spO" ] && [ "$(printf '%s\n' "$spO" | LC_ALL=C sort)" = "$(printf '%s\n' "$spF" | LC_ALL=C sort)" ] || return 1''',
        r'''  [ "$(printf '%s\n' "$spO" | LC_ALL=C sort)" = "$(printf '%s\n' "$spF" | LC_ALL=C sort)" ] || return 1'''),
    'st12-repo-nositelja': lambda t: _mut(
        t, '''  tagobj="$(poslednj_frozen_teg "$n" "$owner")" || return 1''',
        '''  tagobj="$(poslednj_frozen_teg "$n" "$wt")" || return 1'''),
    'st43-koren-avtora-v-vyzove': lambda t: _mut(
        t, r"""kr="$(klass_riska "$sv" "$r_wt" "$obj_fakt" "$risk_repo")"; kr_det=""" + "''",
        r"""kr="$(klass_riska "$sv" "$r_wt" "$obj_fakt")"; kr_det=""" + "''"),
    'st44-profil-iz-nositelja-v-klasse': lambda t: _mut(
        t, r"""  kat="$(kontrakt_kat "$owner")" || kat=""" + "''",
        r"""  kat="$(kontrakt_kat "$wt")" || kat=""" + "''"),
    'st45-legacy-iz-nositelja': lambda t: _mut(
        t, r'''    if [ -z "$val" ] && [ -f "$owner/registry/risk-legacy.tsv" ]; then
      val="$(awk -F'\t' -v b="$blob" 'b!="" && $1==b {print $2; exit}' "$owner/registry/risk-legacy.tsv")"''',
        r'''    if [ -z "$val" ] && [ -f "$wt/registry/risk-legacy.tsv" ]; then
      val="$(awk -F'\t' -v b="$blob" 'b!="" && $1==b {print $2; exit}' "$wt/registry/risk-legacy.tsv")"'''),
    'st46-profil-iz-nositelja-v-sverke': lambda t: _mut(
        t, '''  kat="$(kontrakt_kat "$owner")" || return 1''',
        '''  kat="$(kontrakt_kat "$wt")" || return 1'''),
    'st47-katalog-po-umolchaniju-v-sverke': lambda t: _mut(
        t, '''  kat="$(kontrakt_kat "$owner")" || return 1''',
        r"""  kat='contracts'"""),
    'st48-katalog-po-umolchaniju-v-klasse': lambda t: _mut(
        t, r"""  kat="$(kontrakt_kat "$owner")" || kat=""" + "''",
        r"""  kat='contracts'"""),
    'st49-versija-arifmetikoj-shell': lambda t: _mut(
        t, r'''  teg="$(git -C "$owner" for-each-ref --format='%(refname)' "refs/tags/frozen/contracts/$n/" 2>/dev/null \
    | awk -F/ '{v=$NF} v ~ /^[1-9][0-9]*$/ {print length(v) "\t" v "\t" $0}' \
    | LC_ALL=C sort -t$'\t' -k1,1n -k2,2 | tail -n 1 | cut -f3)"''',
        r'''  local ref v maxv=0
  teg=''
  while IFS= read -r ref; do
    [ -n "$ref" ] || continue
    v="${ref##*/}"
    [[ "$v" =~ ^[1-9][0-9]*$ ]] || continue
    if [ "$v" -gt "$maxv" ]; then maxv="$v"; teg="$ref"; fi
  done < <(git -C "$owner" for-each-ref --format='%(refname)' "refs/tags/frozen/contracts/$n/" 2>/dev/null)'''),
    'st50-umolchanie-vladelca-pusto': lambda t: _mut(
        t, r'''  owner="${4:-$wt}"''',
        r'''  owner="${4:-}"'''),
    'st51-spisok-bez-ravenstva': lambda t: _mut(
        t, r'''  [ -n "$spO" ] && [ "$(printf '%s\n' "$spO" | LC_ALL=C sort)" = "$(printf '%s\n' "$spF" | LC_ALL=C sort)" ] || return 1''',
        '''  [ -n "$spO" ] || return 1'''),
    'st52-klass-po-objectu': lambda t: _mut(
        t, '''          kr="$(klass_riska "$sv" "$risk_repo" "$P_FROZEN")"''',
        '''          kr="$(klass_riska "$sv" "$r_wt" "$obj_fakt")"'''),
    'st53-bez-porjadka-sudej': lambda t: _mut(
        t, '''      if [ "$kr" = 'risikovyj' ] && [ "$rol" = 'reviewer' ]; then''',
        '''      if false; then'''),
    'st54-ls-tree-bez-z': lambda t: _mut(
        t, '''  done < <(git -C "$wt" ls-tree -z "$derevo" 2>/dev/null | LC_ALL=C sort -z)''',
        r'''  done < <(git -C "$wt" ls-tree "$derevo" 2>/dev/null |
    awk -F'\t' -v n="$n" '$2 ~ "^" n "-[^/]*[.]md$" {printf "%s%c", $0, 0}' | LC_ALL=C sort -z)'''),
    'st55-sravnenie-s-mode': lambda t: _mut(
        t, r'''    printf '%q %s\n' "$imya" "$blob"''',
        r'''    printf '%q %s %s\n' "$imya" "$blob" "$mode"'''),
    'st56-umolchanie-vladelca-repo': lambda t: _mut(
        t, r'''  owner="${4:-$wt}"''',
        r'''  owner="${4:-$REPO}"'''),
    'st57-ordered-by-name-only': lambda t: _mut(
        t, '''  done < <(git -C "$wt" ls-tree -z "$derevo" 2>/dev/null | LC_ALL=C sort -z)''',
        '''  done < <(git -C "$wt" ls-tree -z "$derevo" 2>/dev/null)'''),
    # Adv211c: ровно одна замена над PINNED production, не двойник модели.
    'st58-T-bez-hvosta-frozen': lambda t: _mut(
        t, "    IFS= read -r -d '' imya_f <&4 && exit 1",
        '    true'),
    'st59-P-sort-bez-mode': lambda t: _mut(
        t, r'''printf '%s\t%s\t%s\t%08d\n' "${sp_mode[$sj]}"''',
        r'''printf '%s\t%s\t%s\t%08d\n' "x"'''),
    'st60-Q-ljuboj-suffiks': lambda t: _mut(
        t, '      "$n"-*.md) ;;', '      "$n"-*) ;;'),
    'st61-R-ljuboj-prefiks': lambda t: _mut(
        t, '      "$n"-*.md) ;;', '      "$n"*.md) ;;'),
    'st62-L-indeks-vosmerichnyj': lambda t: _mut(
        t, '    sj=$((10#$sj))', '    sj=$((sj))'),
    'st63-M-indeks-bez-nulej': lambda t: _mut(
        t, r'''printf '%s\t%s\t%s\t%08d\n' ''',
        r'''printf '%s\t%s\t%s\t%d\n' '''),
    # Adv211d Б-1 (К-08): живые мутанты ключа сортировки klass_riska на
    # PINNED production 211d (имя в ключе, BAZA_PRODUCTION_211D). Якорь один
    # и тот же (кратность 1 в том тексте); N — мутант без LC_ALL=C ловится
    # ТОЛЬКО клеткой локали b55 (под LC_ALL=C он эквивалентен честной
    # двери — требовать его красноты в C-клетках значило бы ложный оракул,
    # Н-39); O/S/U — флаговые мутанты, меняющие порядок уже при LC_ALL=C,
    # ловит b56 (регистр/точка/цифра; -V/-f/-d измерены на этой станции).
    'st64-N-sort-bez-lc-all': lambda t: _mut(
        t, '    done | LC_ALL=C sort -z', '    done | sort -z'),
    'st65-O-sort-versijnyj': lambda t: _mut(
        t, '    done | LC_ALL=C sort -z', '    done | LC_ALL=C sort -z -V'),
    'st66-S-sort-bez-registra': lambda t: _mut(
        t, '    done | LC_ALL=C sort -z', '    done | LC_ALL=C sort -z -f'),
    'st67-U-sort-slovarnyj': lambda t: _mut(
        t, '    done | LC_ALL=C sort -z', '    done | LC_ALL=C sort -z -d'),
    # Rev211 Б-1 (вызов 1): чтение класса файла предмета по blob вместо
    # пути — на PINNED починенной production 211e (1a239b49a: класс по
    # пути, как на базе и в модели) ровно одна замена якоря кратности 1
    # возвращает форму r6 (git cat-file blob): имя с «^-» git по пути не
    # разрешает, по blob читается — класс занижался, ревьюер допускался
    # без адверсария. Ловят b57 (D42, reviewer) и b58 (D52, critic).
    'st68-V-klass-po-blob': lambda t: _mut(
        t, '    val="$(git -C "$wt" show "$obj:$kat/$put" 2>/dev/null \\\n',
        '    val="$(git -C "$wt" cat-file blob "$blob" 2>/dev/null \\\n'),
    # Rev211b Б-1: одна замена тела сверки возвращает r8 — попарный
    # обход mode-сортированного потока. Наблюдаем именно на b59 (Н-39).
    'st69-W-poparno-po-mode': lambda t: _mut(
        t, r'''  local wt="$1" derevo_o="$2" derevo_f="$3" n="$4" spO spF
  spO="$(kontrakt_perechen "$wt" "$derevo_o" "$n")" || return 1
  spF="$(kontrakt_perechen "$wt" "$derevo_f" "$n")" || return 1
  # Пустой перечень текста не удостоверяет.
  [ -n "$spO" ] || return 1
  [ "$(printf '%s\n' "$spO" | LC_ALL=C sort)" = "$(printf '%s\n' "$spF" | LC_ALL=C sort)" ]''',
        r'''  local wt="$1" derevo_o="$2" derevo_f="$3" n="$4"
  local imya_o mode_o tip_o sha_o imya_f mode_f tip_f sha_f schetchik=0
  (
    exec 3< <(kontrakt_zapisi "$wt" "$derevo_o" "$n")
    exec 4< <(kontrakt_zapisi "$wt" "$derevo_f" "$n")
    while IFS= read -r -d '' imya_o <&3 \
       && IFS= read -r -d '' mode_o <&3 \
       && IFS= read -r -d '' tip_o <&3 \
       && IFS= read -r -d '' sha_o <&3; do
      schetchik=$((schetchik + 1))
      IFS= read -r -d '' imya_f <&4 || exit 1
      IFS= read -r -d '' mode_f <&4 || exit 1
      IFS= read -r -d '' tip_f <&4 || exit 1
      IFS= read -r -d '' sha_f <&4 || exit 1
      [ "$imya_o" = "$imya_f" ] || exit 1
      [ "$sha_o" = "$sha_f" ] || exit 1
      [ "$tip_o" = blob ] && [ "$tip_f" = blob ] || exit 1
      { [ "$mode_o" = 100644 ] || [ "$mode_o" = 100755 ]; } || exit 1
      { [ "$mode_f" = 100644 ] || [ "$mode_f" = 100755 ]; } || exit 1
    done
    IFS= read -r -d '' imya_f <&4 && exit 1
    [ "$schetchik" -gt 0 ] || exit 1
    exit 0
  )'''),
    'st70-zakryt-bez-proverki': lambda t: _mut(t, ZAKRYT_PROVERKA, ''),
    'st71-zakryt-ljubaja-stroka': lambda t: _mut(
        t, '        [ "${l%%$\'\\t\'*}" = "$1" ] && return 0',
        '        [ -n "$l" ] && return 0'),
    'st72-zakryt-oshibka-kak-net': lambda t: _mut(
        t, '      case "$?" in 1) ;; *) return 2 ;; esac',
        '      : # rc 2 ошибочно считается отсутствием закрытия'),
    'st73-zakryt-do-done': lambda t: _mut(
        t, '    predmet_done "${s#*/}" && continue\n'
        '    na_pauze "${s#*/}" && continue\n' + ZAKRYT_PROVERKA,
        '    na_pauze "${s#*/}" && continue\n' + ZAKRYT_PROVERKA
        + '    predmet_done "${s#*/}" && continue\n'),
    'st74-zakryt-roditel-ssylka': lambda t: _mut(t, ZAKRYT_RODITELI, ''),
    'st75-zakryt-tolko-neposredstvennyj': lambda t: _mut(
        t, ZAKRYT_RODITELI,
        '      d="${f%/*}"\n'
        '      [ ! -L "$d" ] && [ -d "$d" ] && [ -x "$d" ] || return 2\n'),
    'st76-zakryt-tolko-pervyj': lambda t: _mut(
        t, ZAKRYT_RODITELI,
        '      d="${f#"$koren"/}"\n'
        '      d="$koren/${d%%/*}"\n'
        '      [ ! -L "$d" ] && [ -d "$d" ] && [ -x "$d" ] || return 2\n'),
    'st77-zakryt-glubina-zapreschena': lambda t: _mut(
        t, ZAKRYT_RODITELI,
        '      [ "${f%/*}" = "$koren/registry" ] || return 2\n' + ZAKRYT_RODITELI),
    'st78-zakryt-realpath-bez-granicy': lambda t: _mut(
        t, ZAKRYT_RODITELI
        + '      l="$(readlink -f -- "$f" 2>/dev/null)" || return 2\n'
        + '      case "$l" in "$koren"/*) ;; *) return 2 ;; esac\n',
        '      l="$(readlink -f -- "$f" 2>/dev/null)" || return 2\n'),
    'st79-zakryt-otkaz-ostavljaet-mutex': lambda t: _mut(
        t, '          || { mutexi_snyat_vse; otp REESTR_ZAKRYTIJ_NEDOSTUPEN "$sv"; }',
        '          || otp REESTR_ZAKRYTIJ_NEDOSTUPEN "$sv"'),
    'st80-zakryt-profil-zamenen-zapasnym': lambda t: _mut(
        t, '    [ "$osnovnoj" = "$koren/registry/closed-without-done.tsv" ] || return 1\n', ''),
    'st81-zakryt-net-poslednej-stroki': lambda t: _mut(
        t, '      while IFS= read -r l || [ -n "$l" ]; do',
        '      while IFS= read -r l; do'),
    'st82-zakryt-mob-bez-proverki-rc': lambda t: _mut(
        t, '  nm="$(zhivykh_v_gruppe mob)" || otp PROFIL_NEDOSTUPEN \'путь реестра закрытия не удостоверен\'',
        '  nm="$(zhivykh_v_gruppe mob)"'),
    'st83-zakryt-net-lista-bez-cepochki': lambda t: _mut(
        t, '''    d="${f%/*}"
    while [ "$d" != "$koren" ]; do
      case "$d" in /) return 2 ;; esac
      [ ! -L "$d" ] || return 2
      if [ -d "$d" ]; then
        [ -x "$d" ] || return 2
      elif [ -e "$d" ]; then
        return 2
      fi
      d="${d%/*}"
    done
''', ''),
    'st84-closure-old-text': lambda t: _mut(
        t, 'otp REESTR_ZAKRYTIJ_NEDOSTUPEN "$sv"',
        'otp PROFIL_NEDOSTUPEN "путь реестра закрытия предмета $sv не удостоверен"'),
    'st85-closure-truncated': lambda t: _mut(
        t, 'otp REESTR_ZAKRYTIJ_NEDOSTUPEN "$sv"',
        'printf \'ОТКАЗ: REESTR_ZAKRYTIJ_NEDOSTUPEN\\n\' >&2; exit 1'),
}

STAB_VHOD = {
    'st01-rol-tolko-sudi': ['b09-critic-ne-menjaetsja'],
    'st02-frozen-vsegda': ['b12-zakreplennyj-frozen-prioritet'],
    'st03-bez-bajtov': ['b05-podmena-klassa-v-objecte'],
    'st04-bez-predka': ['b06-chuzoj-tag-object'],
    'st05-pervyj-teg': ['b11-starejshaja-versija-sovpadaet'],
    'st06-legkij-teg': ['b15-legkij-teg'],
    'st07-predmet-konstanta': ['b16-chuzoj-predmet-bootstrap'],
    'st08-ljuboj-predmet': ['b17-chuzoj-predmet-teg'],
    'st09-versija-ljubaja': ['b18-nechislovaja-versija'],
    'st10-poslednij-ref': ['b20-versii-leksika-ne-chislo'],
    'st11-pustoj-spisok': ['b19-net-fajlov-kontrakta'],
    'st12-repo-nositelja': ['b01-bootstrap-adversary'],
    'st43-koren-avtora-v-vyzove': ['b21-legacy-avtora-ne-istochnik',
                                   'b22-profil-avtora-ne-istochnik'],
    'st44-profil-iz-nositelja-v-klasse': ['b22-profil-avtora-ne-istochnik'],
    'st45-legacy-iz-nositelja': ['b21-legacy-avtora-ne-istochnik'],
    'st46-profil-iz-nositelja-v-sverke': ['b23-spisok-po-profilju-vladelca'],
    'st47-katalog-po-umolchaniju-v-sverke': ['b26-profil-vladelca-rabotaet'],
    'st48-katalog-po-umolchaniju-v-klasse': ['b26-profil-vladelca-rabotaet'],
    'st49-versija-arifmetikoj-shell': ['b25-versija-vne-int64'],
    'st50-umolchanie-vladelca-pusto': ['b27-legacy-na-puti-d42-bez-izmenenij'],
    'st51-spisok-bez-ravenstva': ['b05-podmena-klassa-v-objecte'],
    'st52-klass-po-objectu': ['b12-zakreplennyj-frozen-prioritet'],
    'st53-bez-porjadka-sudej': ['b03-bootstrap-risikovyj-porjadok'],
    'st54-ls-tree-bez-z': ['b28-imja-unicode-posle-f',
                          'b30-imja-kavychka-posle-f',
                          'b31-imja-backslash-posle-f',
                          'b32-imja-tab-posle-f',
                          'b33-imja-lf-posle-f'],
    'st55-sravnenie-s-mode': ['b34-tolko-mode'],
    'st56-umolchanie-vladelca-repo': ['b37-d52-legacy-nositelja'],
    'st57-ordered-by-name-only': ['b44-d52-dva-raznyh-klassa',
                                'b45-d52-tri-fajla',
                                'b47-d52-obratnoe-sozdanie'],
    'st58-T-bez-hvosta-frozen': ['b48-frozen-riskovyj-hvost-udalen'],
    'st59-P-sort-bez-mode': ['b49-d52-mode-pered-sha'],
    'st60-Q-ljuboj-suffiks': ['b50-d52-txt-ne-kontrakt'],
    'st61-R-ljuboj-prefiks': ['b51-d52-chuzhoj-prefiks'],
    'st62-L-indeks-vosmerichnyj': ['b52-d52-chetyrnadcat-fajlov'],
    'st63-M-indeks-bez-nulej': ['b53-d52-dvenadcat-ravnyh'],
    'st64-N-sort-bez-lc-all': ['b55-d52-tri-blizneca-ne-c-lokal'],
    'st65-O-sort-versijnyj': ['b56-d52-registr-punkt-cifry'],
    'st66-S-sort-bez-registra': ['b56-d52-registr-punkt-cifry'],
    'st67-U-sort-slovarnyj': ['b56-d52-registr-punkt-cifry'],
    'st68-V-klass-po-blob': ['b57-d42-imja-karet-minus',
                             'b58-d52-imja-karet-minus'],
    'st69-W-poparno-po-mode': ['b59-d64-dva-fajla-mode-menshego-sha'],
    'st70-zakryt-bez-proverki': ['b60-zakryt-kornevoj-uchet',
                               'b61-zakryt-proektnyj-uchet',
                               'b62-zakryt-kornevoj-spawn',
                               'b63-zakryt-proektnyj-spawn'],
    'st71-zakryt-ljubaja-stroka': ['b64-zakryt-drugoe-pole', 'b65-zakryt-prefiks',
                                'b66-zakryt-probel'],
    'st72-zakryt-oshibka-kak-net': ['b69-zakryt-katalog-otkaz',
                                 'b70-zakryt-bitaja-ssylka-otkaz',
                                 'b71-zakryt-pobeg-otkaz',
                                 'b72-zakryt-proektnyj-katalog-otkaz'],
    'st73-zakryt-do-done': ['b73-zakryt-posle-done'],
    'st74-zakryt-roditel-ssylka': ['b74-zakryt-roditel-ssylka'],
    'st75-zakryt-tolko-neposredstvennyj': [
        'b75-zakryt-zapasnoj-verhnjaja-ssylka',
        'b76-zakryt-profil-promezhutochnaja-ssylka',
        'b77-zakryt-profil-verhnjaja-ssylka'],
    'st76-zakryt-tolko-pervyj': ['b76-zakryt-profil-promezhutochnaja-ssylka'],
    'st77-zakryt-glubina-zapreschena': ['b80-zakryt-profil-glubokij-realnyj'],
    'st78-zakryt-realpath-bez-granicy': [
        'b78-zakryt-vneshnjaja-absoljutnaja-ssylka',
        'b79-zakryt-vneshnjaja-otnositelnaja-ssylka'],
    'st79-zakryt-otkaz-ostavljaet-mutex': [
        'b81-zakryt-otkaz-snimaet-mutex',
        'b82-zakryt-bitaja-ssylka-snimaet-mutex',
        'b83-zakryt-pobeg-snimaet-mutex',
        'b84-zakryt-proektnyj-otkaz-snimaet-mutex',
        'b85-zakryt-roditel-snimaet-mutex'],
    'st80-zakryt-profil-zamenen-zapasnym': ['b86-zakryt-profil-ne-zamenjaetsja-zapasnym'],
    'st81-zakryt-net-poslednej-stroki': ['b87-zakryt-poslednjaja-stroka-bez-lf'],
    'st82-zakryt-mob-bez-proverki-rc': ['b88-zakryt-mob-otkaz'],
    'st83-zakryt-net-lista-bez-cepochki': [
        'b89-zakryt-net-lista-roditel-ssylka', 'b90-zakryt-net-lista-profil-ssylka'],
}
STAB_VHOD['st57-ordered-by-name-only'].append('b54-d52-ravnye-katalogi-prefiks')
for name in ('st84-closure-old-text', 'st85-closure-truncated'):
    STAB_VHOD[name] = (STAB_VHOD['st72-zakryt-oshibka-kak-net']
                       + STAB_VHOD['st79-zakryt-otkaz-ostavljaet-mutex'])

PRODUCTION_STABY = frozenset(imja for imja in STAB_MUTACII
                            if imja.startswith(('st58-', 'st59-', 'st60-',
                                                'st61-', 'st62-', 'st63-')))
PRODUCTION_STABY_211D = frozenset(imja for imja in STAB_MUTACII
                                 if imja.startswith(('st64-', 'st65-',
                                                     'st66-', 'st67-')))
PRODUCTION_STABY_211E = frozenset(imja for imja in STAB_MUTACII
                                 if imja.startswith('st68-'))
PRODUCTION_STABY_211F = frozenset(imja for imja in STAB_MUTACII
                                 if imja.startswith('st69-'))


def tekst_staba(imja, model):
    # Пины — предки носителя; st58–st68 перепинены без изменения blob.
    # st69 — починенная production 211f (Rev211b Б-1: mode вне сверки).
    if imja in PRODUCTION_STABY_211F:
        return tekst_bazy(BAZA_PRODUCTION_211F).decode('utf-8')
    if imja in PRODUCTION_STABY_211E:
        return tekst_bazy(BAZA_PRODUCTION_211E).decode('utf-8')
    if imja in PRODUCTION_STABY_211D:
        return tekst_bazy(BAZA_PRODUCTION_211D).decode('utf-8')
    return (tekst_bazy(BAZA_PRODUCTION).decode('utf-8')
            if imja in PRODUCTION_STABY else model)


# ── границы НАБЛЮДЕНИЯ (rc, stdout bytes, stderr bytes) — арбитраж 208 ──────
# Мутация ОДНОЙ операции печати честной модели: тексты, ветви и rc двери не
# меняются — меняются только ВЫХОДНЫЕ БАЙТЫ и/или труба. На каждую трубу
# (ПРЕДУПРЕЖДЕНИЕ predupr, ОТКАЗ otp, PUSCHEM stdout) — границы GRANICY
# (изменены байты СВОЕЙ строки), перенос (та же печать — в другую трубу) и
# лишняя строка в ТИХУЮ трубу. Поля строки GRANICY: имя · префикс формата ·
# добавка к телу · терминатор — escape-строки bash printf.
GRANICY = (
    ('crlf', '', '', r'\r\n'),
    ('odinochnyj-cr', '', '', r'\r'),
    ('probel-v-konce', '', ' ', r'\n'),
    ('dvojnoj-lf', '', '', r'\n\n'),
    ('bom', r'\xEF\xBB\xBF', '', r'\n'),
    ('nul', '', r'\x00', r'\n'),
    ('ne-utf8', r'\xFF', '', r'\n'),
    ('lishnij-vyvod', '', '', r'\nLISHNJAJA stroka\n'),
)
TRUBY_VYHODA = (
    # (труба · тело формата · печать как в модели · та же печать в другую
    #  трубу · имя тихой трубы · её перенаправление · клетка — вход, где
    #  байты этой трубы различимы)
    ('predupr', 'ПРЕДУПРЕЖДЕНИЕ: %s: %s',
     r'''printf 'ПРЕДУПРЕЖДЕНИЕ: %s: %s\n' "$kod" "$det" >&2''',
     r'''printf 'ПРЕДУПРЕЖДЕНИЕ: %s: %s\n' "$kod" "$det"''',
     'stdout', '',
     ('b05-podmena-klassa-v-objecte',)),
    ('otkaz', 'ОТКАЗ: %s: %s',
     r'''printf 'ОТКАЗ: %s: %s\n' "$1" "$2" >&2''',
     r'''printf 'ОТКАЗ: %s: %s\n' "$1" "$2"''',
     'stdout', '',
     ('b03-bootstrap-risikovyj-porjadok',)),
    ('puschem', 'PUSCHEM %s %s/%s (%s/%s)',
     r'''printf 'PUSCHEM %s %s/%s (%s/%s)\n' "$name" "$REPO_ID" "$sv" "$klass" "$rol"''',
     r'''printf 'PUSCHEM %s %s/%s (%s/%s)\n' "$name" "$REPO_ID" "$sv" "$klass" "$rol" >&2''',
     'stderr', ' >&2',
     ('b01-bootstrap-adversary',)),
)


def stab_pechati(jakor, zamena):
    return lambda t: _mut(t, jakor, zamena)


def stab_vyhoda(telo, pref, dobavka, term):
    jakor = "printf '%s\\n'" % telo
    zamena = "printf '%s%s%s%s'" % (pref, telo, dobavka, term)
    return stab_pechati(jakor, zamena)


def _dobavit_staby_vyhoda():
    nomer = 13
    for truba, telo, pechat, v_druguju, tihaja, napr, vhody in TRUBY_VYHODA:
        for granica, pref, dobavka, term in GRANICY:
            imja = 'st%02d-%s-%s' % (nomer, truba, granica)
            STAB_MUTACII[imja] = stab_vyhoda(telo, pref, dobavka, term)
            STAB_VHOD[imja] = list(vhody)
            nomer += 1
        lishnjaja = "; printf 'LISHNJAJA stroka\\n'%s" % napr
        for suffiks, zamena in (('perenos', v_druguju),
                                ('lishnij-v-' + tihaja, pechat + lishnjaja)):
            imja = 'st%02d-%s-%s' % (nomer, truba, suffiks)
            STAB_MUTACII[imja] = stab_pechati(pechat, zamena)
            STAB_VHOD[imja] = list(vhody)
            nomer += 1


_dobavit_staby_vyhoda()


# ── прогон одной клетки: rc, stdout и stderr байт-в-байт в каждом режиме ────
def prognot_kletku(fn, door):
    tmp = tempfile.mkdtemp(prefix='zamok211-')
    problemy = []
    try:
        m = Mir(tmp)
        for ch in fn(m, door):
            if ch:
                problemy.append(ch)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return problemy


def sosed_208():
    # модель как субъект семьи 208 (БЛОК-2 Rev211): в отдельном корне под
    # $TMPDIR единственный файл scripts/zamok_predmeta.sh — модель побайтно;
    # батарея 208 запускается её штатным режимом --repo <корень> из корня
    # репозитория батареи; вывод и rc — её собственные, обёртка не маскирует
    if not MODEL.is_file() or not SOSED_208.is_file():
        print('NOT_IMPLEMENTED: нет модели или батареи 208', file=sys.stderr)
        return 2
    katalog = Path(tempfile.mkdtemp(prefix='zamok211-sosed-'))
    try:
        (katalog / 'scripts').mkdir()
        dver = katalog / 'scripts' / 'zamok_predmeta.sh'
        dver.write_bytes(MODEL.read_bytes())
        os.chmod(dver, 0o755)
        r = subprocess.run(['bash', str(SOSED_208), '--repo', str(katalog)],
                           cwd=str(KOREN), env=GIT_ENV)
        return r.returncode
    finally:
        shutil.rmtree(katalog, ignore_errors=True)


def negativ_208():
    # негатив к --sosed-208 (Б-2 Rev211 вызов 1): мутация «kodovaja_granica —
    # третья копия белого списка путей вердиктов из базы ДО unification
    # verdikt_put» обязана красить РОВНО r31/r32 семьи 208; иное множество
    # либо зелень — режим --sosed-208 не различает эталон от устаревшей базы
    if not MODEL.is_file() or not SOSED_208.is_file():
        print('NOT_IMPLEMENTED: нет модели или батареи 208', file=sys.stderr)
        return 2
    tekst = tekst_modeli()
    if tekst.count(JAKOR_NEG_208) != 1:
        print('ORACLE_TAMPERED: якорь негатива 208 не кратности 1: %r'
              % JAKOR_NEG_208, file=sys.stderr)
        return 2
    mut = tekst.replace(JAKOR_NEG_208, MUTACIJA_NEG_208)
    sint = subprocess.run(['bash', '-n', '/dev/stdin'],
                          input=mut.encode('utf-8'), capture_output=True,
                          env=GIT_ENV)
    if sint.returncode != 0:
        print('ORACLE_TAMPERED: мутация негатива сломала синтаксис: %s'
              % diag(sint.stderr), file=sys.stderr)
        return 2
    katalog = Path(tempfile.mkdtemp(prefix='zamok211-negativ-'))
    try:
        (katalog / 'scripts').mkdir()
        dver = katalog / 'scripts' / 'zamok_predmeta.sh'
        dver.write_bytes(mut.encode('utf-8'))
        os.chmod(dver, 0o755)
        r = subprocess.run(['bash', str(SOSED_208), '--repo', str(katalog)],
                           cwd=str(KOREN), env=GIT_ENV, capture_output=True)
        krasnye = sorted({ln[len('KRASNAJA-KLETKA '):].split(':', 1)[0]
                          for ln in r.stdout.decode('utf-8', 'replace').splitlines()
                          if ln.startswith('KRASNAJA-KLETKA ')})
        if r.returncode != 1 or krasnye != NEGATIV_208_KRASNYE:
            print('NEGATIV 208: rc %d, krasnye: %s — ждали ровно %s%s'
                  % (r.returncode, ', '.join(krasnye) or '-',
                     ', '.join(NEGATIV_208_KRASNYE),
                     '' if krasnye else ' (%s)' % diag(r.stderr)))
            return 1
        print('NEGATIV 208: KLETKI 35 KRASNYH %d (%s) — режим --sosed-208 '
              'различает базу без verdikt_put'
              % (len(krasnye), ', '.join(krasnye)))
        return 0
    finally:
        shutil.rmtree(katalog, ignore_errors=True)

def subjekt_repo(koren=None):
    if koren:
        root = Path(koren).resolve()
    else:
        g = run(['git', '-C', str(HERE), 'rev-parse', '--show-toplevel'])
        if g.returncode != 0:
            return None
        root = Path(plumbing(g))
    d = root / 'scripts' / 'zamok_predmeta.sh'
    return d if d.is_file() else None


def zashita_zavisimostej():
    for b in ('git', 'jq', 'bash'):
        if shutil.which(b) is None:
            print('NOT_IMPLEMENTED: нет %s' % b, file=sys.stderr)
            sys.exit(2)


def istochnik():
    if not SOURCE.is_file():
        print('ORACLE_TAMPERED: нет source.json', file=sys.stderr)
        sys.exit(2)
    return json.loads(SOURCE.read_text(encoding='utf-8'))


def piny_sverka():
    # В том числе комментарии и source.json; SHA-256 носителей не SHA-1.
    piny = {pin for put in HERE.rglob('*') if put.is_file()
            and put.suffix in ('.py', '.sh', '.json', '.md')
            for pin in re.findall(rb'(?<![0-9a-f])[0-9a-f]{40}(?![0-9a-f])',
                                  put.read_bytes())}
    if not piny:
        print('ORACLE_TAMPERED: PINY_PUSTO', file=sys.stderr)
        sys.exit(2)
    for pin in sorted(piny):
        sha = pin.decode('ascii')
        r = run(['git', 'merge-base', '--is-ancestor', sha, 'HEAD'],
                cwd=str(KOREN))
        if r.returncode != 0:
            print('ORACLE_TAMPERED: PIN_NE_PREDOK_HEAD: %s' % sha,
                  file=sys.stderr)
            sys.exit(2)
    return len(piny)


def nositeli_sverka(src):
    ploho = []
    for otn, pin in src.get('nositeli', {}).items():
        p = HERE / otn
        if not p.is_file() or sha256_bytes(p.read_bytes()) != pin:
            ploho.append(otn)
    if ploho:
        print('ORACLE_TAMPERED: дрейф носителей: %s' % ', '.join(ploho),
              file=sys.stderr)
        sys.exit(2)


def tekst_modeli():
    # текст модели — БАЙТЫ файла, декодированные без перевода строк: стаб
    # отличается от модели ровно одной мутацией
    return MODEL.read_bytes().decode('utf-8')


def sgeneriruj():
    tekst = tekst_modeli()
    K = kejsy()
    # устаревшие копии (имя вышло из матрицы) в census не остаются
    if STABS.is_dir():
        for d in STABS.iterdir():
            if d.is_dir() and d.name not in STAB_MUTACII:
                shutil.rmtree(d, ignore_errors=True)
    for imja, fn in sorted(STAB_MUTACII.items()):
        mut = fn(tekst_staba(imja, tekst))
        sint = subprocess.run(['bash', '-n', '/dev/stdin'],
                              input=mut.encode('utf-8'), capture_output=True,
                              env=GIT_ENV)
        if sint.returncode != 0:
            raise SystemExit('ORACLE_TAMPERED: стаб %s сломал синтаксис: %s'
                             % (imja, diag(sint.stderr)))
        d = STABS / imja
        d.mkdir(parents=True, exist_ok=True)
        (d / 'zamok_predmeta.sh').write_bytes(mut.encode('utf-8'))
        os.chmod(d / 'zamok_predmeta.sh', 0o755)
    nositeli = {'model/zamok_predmeta.sh':
                sha256_bytes(MODEL.read_bytes())}
    for imja in sorted(STAB_MUTACII):
        otn = 'stabs/%s/zamok_predmeta.sh' % imja
        nositeli[otn] = sha256_bytes((HERE / otn).read_bytes())
    src = {
        'versija': 1,
        'kontrakt': 'contracts/211-d52-bootstrap-sudej.md',
        'subjekt': 'scripts/zamok_predmeta.sh',
        'model': 'model/zamok_predmeta.sh',
        'baza_d52': BAZA_D52,
        'baza_production_stabov': BAZA_PRODUCTION,
        'baza_production_stabov_211d': BAZA_PRODUCTION_211D,
        'baza_production_stabov_211e': BAZA_PRODUCTION_211E,
        'baza_production_stabov_211f': BAZA_PRODUCTION_211F,
        'kejsy': {imja: os for imja, (os, _) in sorted(K.items())},
        'stab_vhod': {k: sorted(v) for k, v in sorted(STAB_VHOD.items())},
        'nositeli': dict(sorted(nositeli.items())),
        'zametki': 'привязки стаб↔клетка — единственный источник (Н-39); '
                   'якорь каждой мутации — кратность 1; st58–st63 — pinned '
                   'production 5131664ec, st64–st67 — pinned production '
                   '23bdfb3ba (Adv211d: имя в ключе), st68 — pinned '
                   'production 07cd89297 (Rev211 Б-1: класс по пути), '
                   'st69 — pinned production 51665ada0 (Rev211b Б-1: '
                   'mode вне сверки); все пины — предки носителя; остальные — модель',
    }
    SOURCE.write_text(json.dumps(src, ensure_ascii=False, indent=1) + '\n',
                      encoding='utf-8')
    print('SGENERIROVANO stabov %d kletok %d' % (len(STAB_MUTACII), len(K)))


def main():
    ap = argparse.ArgumentParser(add_help=False)
    ap.add_argument('--repo', nargs='?', const='', default=None)
    ap.add_argument('--model', action='store_true')
    ap.add_argument('--stabs', action='store_true')
    ap.add_argument('--sgeneriruj-staby', action='store_true')
    ap.add_argument('--sintaksis', action='store_true')
    ap.add_argument('--catalog', action='store_true')
    ap.add_argument('--sosed-208', action='store_true')
    ap.add_argument('--negativ-208', action='store_true')
    argj = ap.parse_args()
    if getattr(argj, 'sintaksis', False):
        # носители пачки синтаксически цельны: модель и (если поставлен)
        # субъект дерева; rc 1 — сломан носитель, rc 2 — нечем проверить
        zashita_zavisimostej()
        ploho = []
        for put, imja in ((MODEL, 'model'),
                          (HERE.parent.parent.parent
                           / 'scripts' / 'zamok_predmeta.sh', 'subjekt')):
            if not put.is_file():
                continue
            r = run(['bash', '-n', str(put)])
            if r.returncode != 0:
                ploho.append('%s: %s' % (imja, diag(r.stderr)))
        if ploho:
            for s in ploho:
                print('SINTAKSIS KRASNO: %s' % s)
            return 1
        print('SINTAKSIS OK')
        return 0
    zashita_zavisimostej()
    if argj.sosed_208:
        return sosed_208()
    if argj.negativ_208:
        return negativ_208()

    if argj.sgeneriruj_staby:
        sgeneriruj()
        return 0
    piny_sverka()

    K = kejsy()
    src = istochnik()
    if sorted(src.get('kejsy', {})) != sorted(K):
        print('ORACLE_TAMPERED: рассинхрон перечня клеток с source.json',
              file=sys.stderr)
        sys.exit(2)
    if sorted(src.get('stab_vhod', {})) != sorted(STAB_MUTACII):
        print('ORACLE_TAMPERED: рассинхрон перечня стабов с source.json',
              file=sys.stderr)
        sys.exit(2)
    for st, vhod in STAB_VHOD.items():
        for c in vhod:
            if c not in K:
                print('ORACLE_TAMPERED: стаб %s ведёт на неизвестную клетку %s'
                      % (st, c), file=sys.stderr)
                sys.exit(2)

    if argj.catalog:
        nositeli_sverka(src)
        print('CATALOG 211: KLETKI %d STABY %d SVJAZI %d' %
              (len(K), len(STAB_MUTACII), sum(map(len, STAB_VHOD.values()))))
        return 0
    if argj.model or argj.stabs:
        nositeli_sverka(src)
        krasnye = []
        for imja, (_, fn) in sorted(K.items()):
            for p in prognot_kletku(fn, MODEL):
                krasnye.append('%s: %s' % (imja, p))
        if krasnye:
            print('MODEL 211: KLETKI %d KRASNYH %d' % (len(K), len(krasnye)))
            for s in krasnye:
                print('KRASNAJA-KLETKA %s' % s)
            return 1
        print('MODEL 211: KLETKI %d KRASNYH 0' % len(K))
        if not argj.stabs:
            return 0
        tekst = tekst_modeli()
        zhivyh = 0
        svjazi = 0
        for imja, fn in sorted(STAB_MUTACII.items()):
            try:
                mut = fn(tekst_staba(imja, tekst))
            except AssertionError as e:
                print('ORACLE_TAMPERED: %s: %s' % (imja, e), file=sys.stderr)
                sys.exit(2)
            katalog = Path(tempfile.mkdtemp(prefix='stab211-'))
            dvor = katalog / 'zamok_predmeta.sh'
            dvor.write_bytes(mut.encode('utf-8'))
            os.chmod(dvor, 0o755)
            sint = run(['bash', '-n', str(dvor)])
            if sint.returncode != 0:
                shutil.rmtree(katalog, ignore_errors=True)
                print('ORACLE_TAMPERED: стаб %s сломал синтаксис: %s'
                      % (imja, diag(sint.stderr)), file=sys.stderr)
                sys.exit(2)
            pojmali = []
            try:
                for vhod in STAB_VHOD[imja]:
                    _, kfn = K[vhod]
                    problemy = prognot_kletku(kfn, dvor)
                    if problemy:
                        pojmali.append(vhod)
                    if imja.startswith(('st70-', 'st71-', 'st72-', 'st73-', 'st74-',
                                        'st75-', 'st76-', 'st77-', 'st78-', 'st79-',
                                        'st80-', 'st81-', 'st82-', 'st83-', 'st84-', 'st85-')):
                        print('ZAKRYT STAB %s VХOD %s RC %d' %
                              (imja, vhod, 1 if problemy else 0))
                        if imja.startswith(('st75-', 'st76-', 'st77-', 'st78-', 'st79-',
                                            'st80-', 'st81-', 'st82-', 'st83-')):
                            for problem in problemy:
                                print('ZAKRYT NABLJUDENIE %s %s: %s'
                                      % (imja, vhod, problem))
                        if not problemy:
                            zhivyh += 1
            finally:
                shutil.rmtree(katalog, ignore_errors=True)
            svjazi += len(STAB_VHOD[imja])
            if not pojmali:
                zhivyh += 1
                print('STAB_ZHIV %s: ни одна связанная клетка не красна' % imja)
        print('STABY 211: SVJAZI %d ZHIVYH %d' % (svjazi, zhivyh))
        return 1 if zhivyh else 0

    # производственный слой: субъект дерева (база main+208); байт-в-байт
    # тот же путь запуска
    koren = argj.repo if argj.repo else None
    subj = subjekt_repo(koren)
    if subj is None:
        perechen = '\n'.join(sorted(K))
        print('SUBJECT_ABSENT: нет scripts/zamok_predmeta.sh; входы:')
        print(perechen)
        print(perechen, file=sys.stderr)
        return 1
    krasnye = {}
    for imja, (_, fn) in sorted(K.items()):
        for p in prognot_kletku(fn, subj):
            krasnye.setdefault(imja, []).append(p)
    print('SUBJEKT 211: KLETKI %d KRASNYH %d' % (len(K), len(krasnye)))
    if krasnye:
        print('КРАСНОЕ 211')
        print('КРАСНОЕ 211', file=sys.stderr)
        for imja in sorted(krasnye):
            for s in krasnye[imja]:
                print('KRASNAJA-KLETKA %s: %s' % (imja, s))
                print('KRASNAJA-KLETKA %s: %s' % (imja, s), file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
