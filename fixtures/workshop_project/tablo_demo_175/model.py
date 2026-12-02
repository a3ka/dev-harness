"""Independent honest board control: pre-175 entry point + v1 filter + v2 mob stream.

v1: demo PR filter. v2: the mob stream led by the separate Complior-mob project
session (its live journal in the project session home, 055 И-2) prints a fact
line instead of «СТОИТ ПОТОК mob» and does not count into «стоит без хода».
v3 (Б-1 Rev175): the session home is the UNION of the caller's $HOME and the
passwd home (088 И-1) — the board is invoked under omp where HOME is the zone
directory while the mob journals live in the real station home; a single-root
form is a deceptive stub, not an honest control.
175 v3: backend leadership is mandatory and journal-dependent, symmetrically
with mob. Each search-form control applies to both projects. The historical
base is pinned, so later tags and origin refs cannot change the control.
No model code is shipped to ops/server.
"""
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[3]
BASE = subprocess.run(
    ['git', '-C', str(ROOT), 'show', '24cc7ea9c:ops/server/user/orch-tablo'],
    check=True, capture_output=True, text=True,
).stdout
OLD_QUERY = "'number,headRefName,statusCheckRollup,updatedAt'"
NEW_QUERY = "'number,headRefName,title,statusCheckRollup,updatedAt'"
OLD_LOOP = '    for p in rows:\n        st = [c.get'
FILTER = '''    for p in rows:
        title = p.get('title') or ''
        if (p['headRefName'].casefold().startswith('demo/')
                or re.search(r'\\bDEMO\\b', title, re.IGNORECASE)
                or 'НЕ МЕРЖИТЬ' in title.upper()):
            continue
        st = [c.get'''

# ── v2: поток mob ведёт отдельная сессия проекта (живой журнал) ──────────────
PRS_ANCHOR = 'prs = []   # (репо, номер, ветка, состояние, обновлён)'
MOB_BLOCK = (
    "# Ведущий потока mob — отдельная сессия проекта Complior-mob (125/055): её дом\n"
    "# вне дерева станции, журнал сессия пишет сама. Живой журнал = самый свежий jsonl\n"
    "# (сессия или её субагент) не старше окна табло; мера та же, что у журналов\n"
    "# станции. Наличие состояния проекта (bin/wt/архив) ведущим не считается.\n"
    "# Дом сессии — объединение корней $HOME запускающего и дома из passwd (088 И-1):\n"
    "# табло зовут и из зоны omp, где HOME — каталог зоны, а журналы лежат в доме\n"
    "# станции; совпавшие корни дают один и тот же каталог, дубль не считается.\n"
    "import pwd\n"
    "mob_ses = sorted({p for h in (os.path.expanduser('~'), pwd.getpwuid(os.getuid()).pw_dir)\n"
    "                  for p in glob.glob(h + '/.local/state/dev-harness-projects/complior-mob'\n"
    "                                     '/home/.omp/profiles/dev/agent/sessions'\n"
    "                                     '/--home-harness-projects-Complior-mob--')})\n"
)
MOB_VEDET_LINE = 'mob_vedet = bool(mob_last) and max(mob_last) >= NOW.timestamp() - WINDOW * 60'
MOB_VEDET_LINES = (
    "mob_last = [os.path.getmtime(f) for b in mob_ses\n"
    "            for f in glob.glob(b + '/*.jsonl') + glob.glob(b + '/*/*.jsonl')]\n"
    + MOB_VEDET_LINE + "\n"
)
MOB_MINS_EXPR = 'int((NOW.timestamp() - max(mob_last)) // 60)'
LOOP_OLD = (
    "for s in ('харнесс', 'mob'):\n"
    "    if active.get(s):\n"
    "        print(f'  {s}: в работе предметов — {active[s]}')\n"
    "    else:\n"
)
LOOP_NEW = (
    "for s in ('харнесс', 'mob'):\n"
    "    if active.get(s):\n"
    "        print(f'  {s}: в работе предметов — {active[s]}')\n"
    "    elif s == 'mob' and mob_vedet:\n"
    "        print(f'  mob: ведёт сессия проекта Complior-mob (журнал '\n"
    "              f'{" + MOB_MINS_EXPR + "} мин назад) — станция поток не требует')\n"
    "    else:\n"
)


def replace_once(text, old, new):
    count = text.count(old)
    if count != 1:
        raise ValueError(f'model anchor must be unique, got {count}: {old!r}')
    return text.replace(old, new)


def honest():
    return replace_once(replace_once(BASE, OLD_QUERY, NEW_QUERY), OLD_LOOP, FILTER)


def honest_v2():
    src = replace_once(honest(), PRS_ANCHOR, MOB_BLOCK + MOB_VEDET_LINES + PRS_ANCHOR)
    src = replace_once(src, LOOP_OLD, LOOP_NEW)
    return replace_once(src, BACK_PRINT, BACK_CURRENT)

# ── v2: равноправные честные формы поиска журналов (блок 3 критика) ─────────
# Инвариант один и тот же — прямые *.jsonl и вложенные */*.jsonl в доме
# сессии; форма обращения к файловой системе не предписана: glob составного
# пути (honest_v2), glob полного пути, find, обход каталога — каждый контроль
# обязан быть зелёным на всех мирах; батарея судит поведение, не синтаксис.
# v3 (Б-1): полный путь тоже идёт по объединению корней $HOME ∪ passwd.
ALT_FULLPATH_SEARCH = (
    "mob_last = [os.path.getmtime(f) for h in (os.path.expanduser('~'), pwd.getpwuid(os.getuid()).pw_dir)\n"
    "            for p in ('*.jsonl', '*/*.jsonl')\n"
    "            for f in glob.glob(h + '/.local/state/dev-harness-projects/complior-mob/home/.omp'\n"
    "                               '/profiles/dev/agent/sessions/--home-harness-projects-Complior-mob--/' + p)]\n"
)
ALT_FIND_SEARCH = (
    "mob_last = [os.path.getmtime(f) for b in mob_ses for f in sh(\n"
    "    'find', b, '-name', '*.jsonl', '-maxdepth', '2').splitlines() if f]\n"
)
ALT_WALK_SEARCH = (
    "mob_last = [os.path.getmtime(os.path.join(r, f))\n"
    "            for b in mob_ses for r, _d, fs in os.walk(b)\n"
    "            for f in fs if f.endswith('.jsonl')]\n"
)


def _v2_alt(search_lines):
    src = replace_once(honest_v2(), MOB_VEDET_LINES, search_lines + MOB_VEDET_LINE + '\n')
    return replace_once(src, BACK_VEDET_LINES,
                        backend_names(search_lines) + BACK_VEDET_LINE + '\n')


def honest_v2_fullpath():
    return _v2_alt(ALT_FULLPATH_SEARCH)


def honest_v2_find():
    return _v2_alt(ALT_FIND_SEARCH)


def honest_v2_walk():
    return _v2_alt(ALT_WALK_SEARCH)


BACK_PRINT = "print('  бэкенд: ведёт сессия проекта Complior-back — станция его предметы НЕ исполняет')"


def backend_names(text):
    """Same lookup grammar, distinct project and mutation anchors."""
    return text.replace('mob', 'back').replace('Complior-mob', 'Complior-back').replace(
        "(os.path.expanduser('~'), pwd.getpwuid(os.getuid()).pw_dir)",
        "(pwd.getpwuid(os.getuid()).pw_dir, os.path.expanduser('~'))")


BACK_BLOCK = backend_names(MOB_BLOCK)
BACK_VEDET_LINE = backend_names(MOB_VEDET_LINE)
BACK_VEDET_LINES = backend_names(MOB_VEDET_LINES)
BACK_MINS_EXPR = backend_names(MOB_MINS_EXPR)
BACK_REPO_EXPR = "back_repo.rsplit('/', 1)[-1]"
BACK_CURRENT = (
    BACK_BLOCK + BACK_VEDET_LINES
    + "with open(os.environ['ORCH_TABLO_CONFIG']) as back_profile:\n"
      "    back_repo = json.load(back_profile)['opsDashboard']['projects']['back']['repo']\n"
      "if back_vedet:\n"
      "    print(f'  бэкенд: ведёт сессия проекта {" + BACK_REPO_EXPR + "} (журнал '\n"
      "          f'{" + BACK_MINS_EXPR + "} мин назад) — станция поток не требует')\n"
      "else:\n"
      "    stoit += 1\n"
      "    back_idle = f\"{mins(last['бэкенд'])} мин\" if 'бэкенд' in last else f'больше {WINDOW} мин'\n"
      "    print(f'  СТОИТ ПОТОК бэкенд: ни один предмет не в работе — {back_idle}; возьми следующую задачу потока')"
)
