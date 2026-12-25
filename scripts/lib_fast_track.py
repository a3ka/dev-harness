#!/usr/bin/env python3
# НЕ БАРЬЕР: общий модуль FAST-TRACK 258 (контракт 258, И1–И5, И9, И10;
# ревью-нога И5 замещена контрактом 259, И1–И8) — соседний
# модуль scripts/check_fast_track_scope.sh (пин по расположению, НЕ PATH) и общий
# код трёх штатных дверей (done_contract.sh, make_task.sh, spawn_agent.sh,
# zamok_predmeta.sh); дверью CI не является и персональной фикстуры не требует —
# приёмка предмета красная батарея fixtures/workshop_project/fast_track_258/
# (red_fast_track_258.sh: --repo/--model/--stabs/--catalog/--sintaksis), а сам
# модуль — их общий субъект; коды возврата перечислены в докстринге ниже.
"""FAST-TRACK 258 — общая библиотека быстрого маршрута.

Один рабочий код на три двери и карточку:

  * классификация класса (И1): единственная самостоятельная строка
    «КЛАСС РИСКА: быстрый» в преамбуле committed карточки, вне fence и цитат;
    границы строк — только LF или CRLF; fence-разделители разбираются по
    CommonMark — символ и длина закрывающего разделителя обязаны соответствовать
    открывающему (смешанные «```»/«~~~» не закрывают друг друга, незакрытый fence
    действует до конца преамбулы), а информационная строка backtick-fence не
    содержит backtick (такая строка разделителем не является); ленивое
    продолжение абзаца цитаты объявлением класса не является;
  * форма карточки (И4): 15–30 физических строк, поля ЦЕЛЬ/КОД/ТЕСТ/SCOPE
    ровно по одному, ТЕСТ — команда реального integration|e2e-теста;
  * область (И2, И3): protectedPaths committed-профиля на ОБОИХ коммитах
    плюс уставные пути; NUL-разбор `git diff -z`, rename как delete+add;
    git-вызовы идут без переменных GIT_* окружения — ENV не политика;
  * факты закрытия (И5): один merged PR этого canonicalRemote, зелёный CI
    на точном HEAD, закоммиченный accept независимого reviewer на том же
    HEAD (259), аннотированный тег; GitHub reviews — только отрицательный
    сигнал, APPROVED сам по себе быстрый маршрут не открывает;
  * нога R-1018 (И10б): добавленный/изменённый блоб теста из committed поля
    ТЕСТ и положительное свидетельство исполнения CI-шага на том же HEAD;
  * 259 v2 — свидетельство lane-вызова (И7–И9): шаг исполняет
    `python3 tests/tools/run_backend_ci.py --lane X [--out P]`, и тогда
    источником свидетельства является ТОЛЬКО целый runner, чьи все байты и
    закреплённые зависимости совпадают с эталоном доверенной базы
    scripts/qualified_runners_259/ установки harness на закреплённом коммите I
    (кандидат эталон себе не пишет); неизвестная/изменённая версия — отказ
    rc1 FAST_TRACK_TEST_CI, нечитаемый эталон — rc2; файл каталога runner-а,
    перекрывающий импорт, и непустой env workflow/job/шага — тоже
    непроверенный изменяемый импорт, runner не регистрируется; свидетельством
    является ЭФФЕКТИВНЫЙ КОНТЕКСТ запуска шага: закрытый малый язык префикса
    (все элементы steps до позиции цели), эффективные shell/cwd с учётом
    defaults workflow/job, env своей области, закрытые множества ключей
    workflow/job/цели, тело run целиком по грамматике и только
    квалифицированные таблицей установки I action-и; неизвестный значимый
    контекст отказывает;
    continue-on-error на job/шаге допускается только отсутствующим или явно
    ложным, условие job может быть динамическим (его истинность
    подтверждает исполнение), а успех всего run не требуется — посторонний
    красный job не отменяет нужное свидетельство (независимый check_ci_gate
    обязателен); одноимённые job одного run неоднозначны — свидетельство
    требует успеха всех;
  * 259 v2 — носитель accept (И2–И5): свой носитель на H либо post-merge
    носитель на M=refs/remotes/origin/main, подтверждённый опубликованной
    reviewer-веткой S (raw blob M равен blob того же пути на S, последнее
    изменение носителя на M строго после merge-коммита G, H ≤ OBJECT ≤ S);
    хвост и касание reviewer-коммита допускают каталог носителей и корневые
    заметки .review/ регулярной blob;
  * 264 — нога sync-main после accept: прямая нога O..H судится first-parent
    цепочкой от H к O; линейный шаг меняет только учётные пути, merge — ровно
    двухродительский sync, у которого второй родитель Q — предок либо сам
    B=base.sha подтверждённого main PR, а дерево merge обязано совпасть с
    каноническим результатом `git merge-tree --write-tree P Q`; replay идёт в
    одноразовой собственной .git, исходные объекты читаются через alternates:
    refs, index, config, worktree и object DB продукта не меняются.
  * 268 — нога судьи на слитой голове PR: база B восстанавливается из
    истории доверенного репозитория двери (--main-repo) — T=refs/remotes/
    origin/main, M — единственный двухродительский merge на first-parent линии
    T, у которого H — предок не-первого родителя, B=M^1; OBJECT судьи
    (--object) обязан совпасть с H; проверяются ОБЕ области B..H и B..M
    (защита самого merge не обходит protectedPaths); любая неопределённость
    топологии — именованный отказ rc2 NOT_DETERMINED: refs.base:judge-<место>;
    без --klass sudja (рабочий, обычные двери) нога не включается.
    Нога судьи включается ТОЛЬКО когда в --main-repo опубликована main (T),
    предъявлен --object и предмету предъявлена быстрая карточка: без
    опубликованной main восстановить M/B не из чего, а без быстрой карточки
    быстрый маршрут не тронут (прежняя нога отвечает NOT_FAST) и топология
    не разбирается; тогда действует прежняя нога (карточка рабочего, база
    --base) — как до 268; прочие обязательства прежних контрактов сохранены.

Модель из fixtures в production НЕ переносится: здесь единственный рабочий
код. Грамматика protectedPaths — правило И3, выраженное одной машиночитаемой
структурой PROTECTED_PATHS_SCHEMA (JSON Schema, подмножество Draft 2020-12);
проверяет профиль по НЕЙ ЖЕ структуре, второй копии правила в коде нет.

Коды возврата CLI: 0 — факт подтверждён; 1 — именованный отказ (FAST_TRACK_*);
2 — неопределённость (NOT_DETERMINED: <место>) — проверять нечем.
"""
import ast
import json
import os
import re
import shlex
import subprocess
import sys
import tempfile
from pathlib import Path

SELF_DIR = Path(__file__).resolve().parent

# Грамматика protectedPaths (контракт 258, И3) — единственный источник правила:
# top-level ключ массива строк; путь относительный POSIX, case-sensitive, без
# ведущего '/', без пустых/./.. сегментов, без завершающего '/', без
# control-байтов, backslash, '!', '?', '[', ']', ':'; литеральные сегменты —
# Unicode буквы/цифры, ASCII пробел и '._@+-'; glob-операторы только '*'
# внутри сегмента и отдельный сегмент '**' (Git ':(top,glob)' wildmatch, '**/'
# совпадает и с нулём каталогов). Отрицание '!' не поддержано: такой шаблон —
# неопределённость, а не исключение из защиты.
PROTECTED_PATHS_SCHEMA = {
    'type': 'object',
    'required': ['protectedPaths'],
    'properties': {
        'protectedPaths': {
            'type': 'array',
            'minItems': 1,
            'uniqueItems': True,
            'items': {
                'type': 'string',
                'minLength': 1,
                'not': {'pattern': '[\\u0000-\\u001f\\u007f]'},
                'pattern': (r'^(?!/)(?!.*(?:^|/)(?:\.{1,2})(?:/|$))'
                            r'(?!.*\*\*\*)(?!.*[^*/]\*\*)(?!.*\*\*[^*/])'
                            r'(?:[\w .@+*-]+/)*[\w .@+*-]+$'),
            },
        },
    },
}

# Уставные путь: защищены независимо от продукта (И3).
BUILTIN_PROTECTED = ('AGENTS.md', 'ROADMAP.md', 'roles/**', 'harness.project.json')

# Обязательные рисковые области AGENTS.md §5: явный рисковый смысл карточки
# исключает быстрый класс независимо от protectedPaths (И9(а)).
RISK_MARKERS = (
    'бд', 'rls', 'авторизац', 'безопасност', 'денег', 'платеж', 'персональн',
    'согласи', 'gdpr', 'health', 'пд', 'боевой отправк', 'юридически значим',
)
RISK_SHORT = ('бд', 'rls', 'пд')

CLASS_FAST = 'КЛАСС РИСКА: быстрый'
FAST_FIELDS = ('ЦЕЛЬ', 'КОД', 'ТЕСТ', 'SCOPE')
TEST_RUNNERS = ('node', 'python3', 'bash')


class Refusal(Exception):
    """Именованный отказ: rc — код двери, reason — причина без путей."""

    def __init__(self, rc, reason):
        super().__init__(reason)
        self.rc = rc
        self.reason = reason


def emit(stream, text):
    """Печать в UTF-8 байтами: локаль не должна искажать именованную причину."""
    data = text.encode('utf-8', 'replace')
    buf = getattr(stream, 'buffer', None)
    if buf is None:
        stream.write(text)
        return
    buf.write(data)
    buf.flush()


# ── JSON: ровно один документ-объект, повтор ключа — ошибка (И2) ─────────────
def unique_pairs(pairs):
    out = dict(pairs)
    if len(out) != len(pairs):
        raise ValueError('duplicate key')
    return out


def document(raw):
    if isinstance(raw, bytes):
        raw = raw.decode('utf-8')
    return json.loads(raw, object_pairs_hook=unique_pairs)


# ── Схема protectedPaths (И3): подмножество Draft 2020-12 ────────────────────
def _is_type(value, name):
    if name == 'object':
        return isinstance(value, dict)
    if name == 'array':
        return isinstance(value, list)
    if name == 'string':
        return isinstance(value, str)
    if name == 'boolean':
        return isinstance(value, bool)
    if name == 'null':
        return value is None
    if name == 'integer':
        return isinstance(value, int) and not isinstance(value, bool)
    if name == 'number':
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    return True


def schema_error(value, schema, where='$'):
    """Одно нарушение схемы (строка) либо None."""
    if not isinstance(schema, dict):
        return None
    kind = schema.get('type')
    if kind is not None:
        kinds = kind if isinstance(kind, list) else [kind]
        if not any(_is_type(value, k) for k in kinds):
            return '%s: тип не %s' % (where, kind)
    if 'enum' in schema and value not in schema['enum']:
        return '%s: значение вне перечисления' % where
    if isinstance(value, dict):
        for key in schema.get('required', []):
            if key not in value:
                return '%s: нет обязательного ключа %s' % (where, key)
        for key, sub in (schema.get('properties') or {}).items():
            if key in value:
                error = schema_error(value[key], sub, '%s.%s' % (where, key))
                if error:
                    return error
    if isinstance(value, list):
        if 'minItems' in schema and len(value) < schema['minItems']:
            return '%s: меньше %d элементов' % (where, schema['minItems'])
        if schema.get('uniqueItems'):
            marks = {json.dumps(x, sort_keys=True, ensure_ascii=False) for x in value}
            if len(marks) != len(value):
                return '%s: повторяющиеся элементы' % where
        items = schema.get('items')
        if isinstance(items, dict):
            for index, item in enumerate(value):
                error = schema_error(item, items, '%s[%d]' % (where, index))
                if error:
                    return error
    if isinstance(value, str):
        if 'minLength' in schema and len(value) < schema['minLength']:
            return '%s: короче %d' % (where, schema['minLength'])
        if 'pattern' in schema and not re.search(schema['pattern'], value):
            return '%s: не отвечает грамматике пути' % where
    if 'not' in schema and schema_error(value, schema['not'], where) is None:
        return '%s: совпал запрещённый шаблон' % where
    return None


def load_schema():
    """Правило И3 (см. PROTECTED_PATHS_SCHEMA) — второй копии грамматики нет."""
    return PROTECTED_PATHS_SCHEMA


def check_profile(profile, where):
    schema = load_schema()
    error = schema_error(profile, schema, where)
    if error:
        raise Refusal(2, 'NOT_DETERMINED: profile.' + where)


# ── Git: только чтение, stderr наружу не выпускается (И8) ────────────────────
def git_env():
    """Окружение git-вызовов библиотеки: переменные GIT_* оператора НЕ политика.

    И2/И5: «рабочая копия/ENV не политика». Штатная переменная Git меняла
    смысл pathspec: GIT_LITERAL_PATHSPECS=1 отключала glob-pathspec
    protectedPaths (защищённый путь проходил как незащищённый), а
    GIT_GLOB_PATHSPECS/GIT_ICASE_PATHSPECS ломали ls-tree («pathspec magic not
    supported by this command»). Поэтому окружение собирается заново: все
    GIT_* снимаются, конфигурация Git (глобальная и системная) отключается, а
    необязательные блокировки выключаются — библиотека только читает (И8).
    """
    env = {key: value for key, value in os.environ.items() if not key.startswith('GIT_')}
    env['GIT_CONFIG_GLOBAL'] = '/dev/null'
    env['GIT_CONFIG_SYSTEM'] = '/dev/null'
    env['GIT_OPTIONAL_LOCKS'] = '0'
    return env


def git_out(repo, *args):
    process = subprocess.run(['git', *args], cwd=str(repo), env=git_env(),
                             capture_output=True)
    if process.returncode:
        raise Refusal(2, 'NOT_DETERMINED: git')
    return process.stdout


def git_ok(repo, *args):
    """True — команда прошла; False — отказ (для --is-ancestor и подобных)."""
    process = subprocess.run(['git', *args], cwd=str(repo), env=git_env(),
                             capture_output=True)
    return process.returncode == 0


def resolve(repo, ref, place):
    process = subprocess.run(
        ['git', 'rev-parse', '--verify', '--end-of-options', str(ref) + '^{commit}'],
        cwd=str(repo), env=git_env(), capture_output=True)
    if process.returncode:
        raise Refusal(2, 'NOT_DETERMINED: refs.' + place)
    return process.stdout.decode('utf-8', 'replace').strip()


# ── Доверенная база квалифицированных runner (259 v2, И7) ────────────────────
# Свидетельство lane-вызова выдаётся ТОЛЬКО целому runner, чьи ВСЕ байты
# совпадают с эталоном доверенной установки harness, вместе с закреплёнными
# зависимостями. Эталон читается из репозитория УСТАНОВКИ на закреплённом
# коммите I, а не из проверяемого продукта (H/main/рабочее дерево): кандидат
# не может дописать эталон сам себе. Неизвестная/изменённая версия — отказ
# rc1 FAST_TRACK_TEST_CI без тега; нечитаемый эталон — rc2 NOT_DETERMINED.
QUALIFIED_DIR = 'scripts/qualified_runners_259'
QUALIFIED_MANIFEST = QUALIFIED_DIR + '/manifest.json'
PROFILE_NAME = 'harness.project.json'
LANE_RUNNER = 'tests/tools/run_backend_ci.py'
SOURCE_NAME = re.compile(r'[A-Za-z0-9_.-]+')
LANE_NAME = re.compile(r'[A-Za-z0-9_-]+')
LANE_OUTPUT = re.compile(r'[\w./-]+')
INSTALLATION = {}
MANIFEST = {}
# Теневой импорт runner-а (И7): каталог runner-а стоит первым в sys.path[0]
# запуска, поэтому одноимённый файл в нём перехватывает импорт ДО main().
# Ни такой файл, ни непустой env job/шага/workflow не совпадают с проверенными
# байтами на I: непроверенный изменяемый импорт исключает регистрацию
# runner-а (И7).
IMPORT_HOOKS = frozenset(('sitecustomize', 'usercustomize'))
STDLIB_MODULES = frozenset(getattr(sys, 'stdlib_module_names', ()))
TREE_NAMES = {}


def installation():
    """Репозиторий УСТАНОВКИ harness и коммит I доверенной базы (фиксируются один раз).

    Коммит I закрепляется ДО чтения кандидата и не меняется в пределах прогона:
    все блобы базы читаются только на нём.
    """
    if not INSTALLATION:
        process = subprocess.run(['git', '-C', str(SELF_DIR), 'rev-parse', '--show-toplevel'],
                                  env=git_env(), capture_output=True)
        if process.returncode:
            raise Refusal(2, 'NOT_DETERMINED: runner')
        root = process.stdout.decode('utf-8', 'replace').strip()
        commit = subprocess.run(['git', '-C', root, 'rev-parse', '--verify', 'HEAD^{commit}'],
                                env=git_env(), capture_output=True)
        if not root or commit.returncode:
            raise Refusal(2, 'NOT_DETERMINED: runner')
        INSTALLATION['root'] = root
        INSTALLATION['commit'] = commit.stdout.decode('utf-8', 'replace').strip()
    return INSTALLATION['root'], INSTALLATION['commit']


def installation_blob(path):
    """Байты regular blob доверенной базы на коммите I установки."""
    root, commit = installation()
    entry = subprocess.run(['git', '-C', root, 'ls-tree', '-z', commit, '--', path],
                           env=git_env(), capture_output=True)
    if not entry.stdout.startswith((b'100644 blob ', b'100755 blob ')):
        raise Refusal(2, 'NOT_DETERMINED: runner')
    process = subprocess.run(['git', '-C', root, 'show', commit + ':' + path],
                             env=git_env(), capture_output=True)
    if process.returncode:
        raise Refusal(2, 'NOT_DETERMINED: runner')
    return process.stdout


def object_transfer(repo, head, path, obj):
    """ХОТФИКС harness-stable (R-0843; R-1397): перенос OBJECT reviewer на H.

    ТОЛЬКО записью config/done_object_transfer.tsv установки на коммите I
    (blob вердикта на H<TAB>OBJECT вердикта<TAB>H<TAB>R-NNNN<TAB>основание).
    Все три ключа обязаны совпасть; нет записи — прежний отказ хвоста.
    """
    try:
        rows = installation_blob('config/done_object_transfer.tsv').decode('utf-8')
    except (Refusal, UnicodeDecodeError):
        return None
    blob = git_out(repo, 'rev-parse', head + ':' + path).decode('utf-8', 'replace').strip()
    target = git_out(repo, 'rev-parse', head + '^{commit}').decode('utf-8', 'replace').strip()
    for line in rows.splitlines():
        if not line or line.startswith('#'):
            continue
        cells = line.split('\t')
        if (len(cells) >= 4 and cells[0] == blob and cells[1] == obj and cells[2] == target
                and re.fullmatch(r'R-[0-9]{4,}', cells[3])):
            return cells[3]
    return None


def source_name(name):
    """Имя файла базы: ASCII basename без '.' и '..' (грамматика манифеста)."""
    return isinstance(name, str) and bool(SOURCE_NAME.fullmatch(name)) and name not in ('.', '..')


def relative_path(path):
    """Относительный POSIX-путь без пустых/'.'/'..' сегментов (грамматика И7)."""
    if not isinstance(path, str) or not path or path.startswith('/'):
        return False
    if any(part in ('', '.', '..') for part in path.split('/')):
        return False
    return not any(ord(char) < 0x20 or ord(char) == 0x7f for char in path)


def tree_names(repo, head):
    """Пути дерева head: одно чтение на пару (репозиторий, коммит)."""
    key = (str(repo), head)
    if key not in TREE_NAMES:
        raw = git_out(repo, 'ls-tree', '-r', '-z', '--name-only', head)
        TREE_NAMES[key] = [name.decode('utf-8', 'replace')
                           for name in raw.split(b'\0') if name]
    return TREE_NAMES[key]


def runner_imports(raw):
    """Верхнеуровневые имена модулей, которые импортирует runner (по его байтам).

    Ленивый импорт внутри функции — тоже импорт: `import yaml` в теле runner-а
    перехватывается каталогом runner-а так же, как и импорт в шапке.
    """
    try:
        tree = ast.parse(raw)
    except (SyntaxError, ValueError):
        return frozenset()
    names = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            names.update(alias.name.split('.', 1)[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and not node.level and node.module:
            names.add(node.module.split('.', 1)[0])
    return frozenset(names)


def shadowed_import(repo, head, path, source):
    """True — каталог runner-а в дереве H перекрывает импорт модуля.

    Каталог runner-а стоит первым в sys.path[0] запуска, поэтому одноимённый
    файл в нём становится источником импорта. Байты такого файла не совпадают
    с проверенными на I (установка harness такого каталога не содержит), а
    непроверенный изменяемый импорт исключает регистрацию runner-а (И7).
    """
    directory = path.rsplit('/', 1)[0] + '/'
    shadowed = STDLIB_MODULES | IMPORT_HOOKS | runner_imports(source)
    for name in tree_names(repo, head):
        if not name.startswith(directory):
            continue
        module = name[len(directory):].split('/', 1)[0].split('.', 1)[0]
        if module in shadowed:
            return True
    return False


# ── Эффективный контекст запуска lane-шага (259 v2, И7–И9) ─────────────────
# Исполняемая единица lane-свидетельства — не тело `run`, а эффективный
# контекст запуска: способ запуска, унаследованная конфигурация, действия
# предыдущих шагов и доступные источники импорта. Закрытый малый язык ниже —
# единственное основание допуска: элемент префикса либо принадлежит ему,
# либо точному recipe доверенной установки I. Неизвестный значимый контекст
# отказывает (rc1 FAST_TRACK_TEST_CI), а не проходит «по имени».
CONTEXT_WORKFLOW_KEYS = ('name', 'on', 'run-name', 'jobs', 'env', 'defaults',
                         'permissions', 'concurrency')
CONTEXT_JOB_KEYS = ('name', 'if', 'runs-on', 'needs', 'steps', 'env', 'defaults',
                    'continue-on-error', 'timeout-minutes', 'permissions', 'concurrency',
                    'outputs', 'strategy')
CONTEXT_STEP_KEYS = ('name', 'id', 'run', 'shell', 'working-directory', 'env', 'if',
                     'continue-on-error', 'timeout-minutes')
CONTEXT_ACTION_KEYS = ('uses', 'name', 'id', 'with')
CONTEXT_DEFAULTS_KEYS = ('shell', 'working-directory')
CONTEXT_SHELLS = ('bash', 'sh')
CONTEXT_IMAGE = 'ubuntu-latest'
CONTEXT_CHECKOUT_REF = '${{ github.event.pull_request.head.sha || github.sha }}'
CONTEXT_IF = ('true', 'false', '${{ true }}', '${{ false }}')
CONTEXT_ID = re.compile(r'[A-Za-z_][A-Za-z0-9_-]*')
CONTEXT_KEY = re.compile(r'[A-Za-z_][A-Za-z0-9_]*')
CONTEXT_ATOM = frozenset('ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz'
                          '0123456789_./:=,+@%-')
CONTEXT_CONTENT = CONTEXT_ATOM | {' '}
CONTEXT_OPERANDS = ('"$GITHUB_OUTPUT"', '"${GITHUB_OUTPUT}"',
                     '"$GITHUB_STATE"', '"${GITHUB_STATE}"')


def context_closed(mapping, allowed):
    """True — отображение, все ключи которого входят в закрытое множество."""
    return isinstance(mapping, dict) and all(key in allowed for key in mapping)


def context_literal(value):
    """True — literal без control-байтов и без '$'/'`' (то есть не expression)."""
    return isinstance(value, str) and not re.search(r'[\x00-\x1f\x7f$`]', value)


def context_separator(text):
    """Хвост после обязательного разделителя (пробел/TAB); None — разделителя нет."""
    index = 0
    while index < len(text) and text[index] in ' \t':
        index += 1
    return text[index:] if index else None


def context_after(text, literal):
    """Хвост после literal и разделителя; None — форма не начинается так."""
    if not text.startswith(literal):
        return None
    return context_separator(text[len(literal):])


def context_run_words(text):
    """Слова малого языка тела run; ValueError — тело вне языка.

    Читаются ИСХОДНЫЕ байты тела: shell и Actions видят кавычки, комментарии и
    escape, поэтому разбор уже токенизированного текста недопустим (R-3).
    """
    words = []
    index = 0
    length = len(text)
    while index < length:
        spaced = False
        while index < length and text[index] in ' \t':
            index += 1
            spaced = True
        if index >= length:
            raise ValueError('trailing separator')
        char = text[index]
        if char in '"\'':
            quote = char
            index += 1
            start = index
            while index < length and text[index] != quote:
                if text[index] not in CONTEXT_CONTENT:
                    raise ValueError('character')
                index += 1
            if index >= length:
                raise ValueError('unbalanced quote')
            content = text[start:index]
            index += 1
        elif char in CONTEXT_ATOM:
            start = index
            while index < length and text[index] in CONTEXT_ATOM:
                index += 1
            content = text[start:index]
        else:
            raise ValueError('character')
        if words and not spaced:
            raise ValueError('concatenation')
        words.append(content)
    return words


def context_payload(text):
    """(payload, остаток) формы `KEY=VALUE`; None — это не payload."""
    if not text:
        return None, text
    if text[0] in '"\'':
        quote = text[0]
        index = 1
        start = index
        while index < len(text) and text[index] != quote:
            if text[index] not in CONTEXT_CONTENT:
                return None, text
            index += 1
        if index >= len(text):
            return None, text
        content = text[start:index]
        rest = text[index + 1:]
    else:
        index = 0
        while index < len(text) and text[index] in CONTEXT_ATOM:
            index += 1
        content = text[:index]
        rest = text[index:]
    key, separator, _ = content.partition('=')
    if not separator or not CONTEXT_KEY.fullmatch(key):
        return None, text
    return content, rest


def context_run_echo(body):
    """`echo W …` — один builtin-вызов; ни опций, ни конкатенации, ни escape."""
    rest = context_after(body, 'echo')
    if rest is None:
        return False
    try:
        words = context_run_words(rest)
    except ValueError:
        return False
    if not words:
        return False
    return not any(word.startswith(('-', '::')) for word in words)


def context_run_printf(body):
    """`printf '%s\\n' W …` — фиксированный формат, без произвольного."""
    rest = context_after(body, 'printf')
    if rest is None:
        return False
    rest = context_after(rest, "'%s\\n'")
    if rest is None:
        return False
    try:
        words = context_run_words(rest)
    except ValueError:
        return False
    if not words:
        return False
    return not any(word.startswith(('-', '::')) for word in words)


def context_run_command_file(body):
    """`echo KEY=VALUE >> "$GITHUB_OUTPUT|$GITHUB_STATE"` — ровно один payload."""
    rest = context_after(body, 'echo')
    if rest is None:
        return False
    payload, rest = context_payload(rest)
    if payload is None:
        return False
    rest = context_separator(rest)
    if rest is None or not rest.startswith('>>'):
        return False
    rest = context_separator(rest[2:])
    return rest is not None and rest in CONTEXT_OPERANDS


def context_run_ok(body):
    """True — тело run принадлежит малому языку запуска (целиком)."""
    if not isinstance(body, str) or not body:
        return False
    return context_run_echo(body) or context_run_printf(body) or context_run_command_file(body)


def context_yaml_findings(raw):
    """Что YAML теряет до словарей: повтор ключа, якорь/слияние, явный тег.

    Читается ИСХОДНЫЙ текст committed workflow: last-wins в safe_load скрыл бы
    второй `shell`/`env`, поэтому потеря ищется по событиям и узлам YAML.
    """
    import yaml
    findings = set()
    try:
        for event in yaml.parse(raw):
            if isinstance(event, yaml.AliasEvent) or getattr(event, 'anchor', None):
                findings.add('graph')
            if getattr(event, 'tag', None):
                findings.add('tag')

        def visit(node):
            if isinstance(node, yaml.MappingNode):
                labels = [key.value for key, _ in node.value if isinstance(key, yaml.ScalarNode)]
                if len(labels) != len(set(labels)):
                    findings.add('duplicate')
                if '<<' in labels:
                    findings.add('graph')
                for _, value in node.value:
                    visit(value)
            elif isinstance(node, yaml.SequenceNode):
                for value in node.value:
                    visit(value)

        visit(yaml.compose(raw, Loader=yaml.SafeLoader))
    except yaml.YAMLError:
        findings.add('invalid')
    return findings


def context_run_defaults(scope):
    """Значения defaults.run области (пусто — наследования нет)."""
    defaults = scope.get('defaults')
    if not isinstance(defaults, dict):
        return {}
    run = defaults.get('run')
    return run if isinstance(run, dict) else {}


def context_effective(job, workflow, step, field, builtin):
    """(происхождение, значение) наследуемого поля шага."""
    if field in step:
        return 'step', step[field]
    for origin, scope in (('job', job), ('workflow', workflow)):
        values = context_run_defaults(scope)
        if field in values:
            return origin, values[field]
    return 'builtin', builtin


def context_step_table(item):
    """Таблица допусков метаданных шага префикса (арбитраж 259, §1.2)."""
    if 'name' in item:
        value = item['name']
        if not isinstance(value, str) or not value or not context_literal(value):
            return False
    if 'id' in item:
        value = item['id']
        if not isinstance(value, str) or not CONTEXT_ID.fullmatch(value):
            return False
    if 'env' in item:
        env = item['env']
        if not isinstance(env, dict):
            return False
        for key, value in env.items():
            if key != 'PYTHONPATH' or not context_literal(value):
                return False
    if 'if' in item:
        value = item['if']
        if not isinstance(value, bool) and value not in CONTEXT_IF:
            return False
    if 'continue-on-error' in item and item['continue-on-error'] is not False:
        return False
    if 'timeout-minutes' in item:
        value = item['timeout-minutes']
        if isinstance(value, bool) or not isinstance(value, int) or not 1 <= value <= 360:
            return False
    if 'shell' in item and item['shell'] not in CONTEXT_SHELLS:
        return False
    if 'working-directory' in item and item['working-directory'] != '.':
        return False
    return True


def context_defaults(scope):
    """defaults области: только run.shell/run.working-directory."""
    if 'defaults' not in scope:
        return True
    defaults = scope['defaults']
    if not context_closed(defaults, ('run',)):
        return False
    if 'run' not in defaults:
        return True
    return context_closed(defaults['run'], CONTEXT_DEFAULTS_KEYS)


def context_needs(job):
    """needs — литеральный job-id либо список уникальных литералов."""
    if 'needs' not in job:
        return True
    value = job['needs']
    if isinstance(value, str):
        return bool(CONTEXT_ID.fullmatch(value))
    if isinstance(value, list):
        if not all(isinstance(item, str) and CONTEXT_ID.fullmatch(item) for item in value):
            return False
        return len(set(value)) == len(value)
    return False


def context_position(steps, target):
    """Цель стоит ровно в одной позиции списка; её имя уникально."""
    places = [index for index, item in enumerate(steps) if item is target]
    if len(places) != 1:
        return False
    name = target.get('name')
    if name is None:
        return True
    return sum(1 for item in steps if isinstance(item, dict) and item.get('name') == name) == 1


def context_ids(steps):
    """Идентификаторы шагов уникальны в пределах job."""
    values = [item['id'] for item in steps
              if isinstance(item, dict) and isinstance(item.get('id'), str)]
    return len(values) == len(set(values))


def context_triggers(scope):
    """Имена событий-триггеров workflow (YAML 1.1 отдаёт `on` как True)."""
    value = scope.get('on')
    if isinstance(value, str):
        return {value}
    if isinstance(value, (list, dict)):
        return {name for name in value if isinstance(name, str)}
    return set()


def context_action_parameters(item, triggers):
    """Параметры квалифицированного checkout: закрытое множество (И7–И9)."""
    parameters = item.get('with', {})
    if not isinstance(parameters, dict):
        return False
    allowed = ('ref', 'fetch-depth', 'clean', 'persist-credentials')
    if any(key not in allowed for key in parameters):
        return False
    if 'ref' in parameters:
        if parameters['ref'] != CONTEXT_CHECKOUT_REF:
            return False
    elif triggers != {'push'}:
        return False
    if 'fetch-depth' in parameters:
        value = parameters['fetch-depth']
        if isinstance(value, bool) or value not in (0, 1, '0', '1'):
            return False
    if 'clean' in parameters:
        value = parameters['clean']
        if value is not True and value != 'true':
            return False
    if 'persist-credentials' in parameters:
        value = parameters['persist-credentials']
        if value is not False and value != 'false':
            return False
    return True


def context_actions(job, step, scope):
    """Действия префикса — только записи квалифицированной таблицы установки I."""
    steps = job.get('steps') or []
    places = [index for index, item in enumerate(steps) if item is step]
    if len(places) != 1:
        return False
    actions = [item for item in steps[:places[0]]
               if isinstance(item, dict) and 'run' not in item and 'uses' in item]
    canon = qualified_actions()
    if any(item['uses'] not in canon for item in actions):
        return False
    triggers = context_triggers(scope)
    for item in actions:
        if item['uses'] not in canon:
            continue
        if not context_closed(item, CONTEXT_ACTION_KEYS):
            return False
        if not context_action_parameters(item, triggers):
            return False
    return True


def qualified_environment(workflow, job, step):
    """env workflow/job/целевого шага пуст или отсутствует (И7).

    Любой непустой env своей области исключает квалификацию: значение может
    менять оболочку, загрузчик или источник импорта до целевого runner-а.
    """
    for source in (workflow, job, step):
        env = source.get('env', {})
        if not isinstance(env, dict) or env:
            return False
    return True


def qualified_previous_environment(workflow, job, step):
    """Эффективный контекст префикса до цели: всё, что исполняется раньше (И7–И9).

    GitHub Actions применяет GITHUB_ENV/GITHUB_PATH к последующим шагам того
    же job, поэтому оболочка, окружение, действие и наследованная
    конфигурация префикса способны изменить запуск целевого runner-а.
    Учитываются ВСЕ элементы steps до позиции цели, а не только шаги с run;
    безопасное переопределение цели не обезвреживает опасный default префикса.
    """
    steps = job.get('steps')
    if not isinstance(steps, list) or not isinstance(step, dict):
        return False
    places = [index for index, item in enumerate(steps) if item is step]
    if len(places) != 1:
        return False
    prefix = steps[:places[0]]
    for item in prefix:
        if not isinstance(item, dict) or ('run' not in item and 'uses' not in item):
            return False
    runs = [item for item in prefix if isinstance(item, dict) and 'run' in item]
    for item in runs:
        if not context_closed(item, CONTEXT_STEP_KEYS):
            return False
        if not context_step_table(item):
            return False
        if not context_run_ok(item['run']):
            return False
    for item in runs + [step]:
        origin, value = context_effective(job, workflow, item, 'shell', 'bash')
        if origin in ('job', 'workflow') and value not in CONTEXT_SHELLS:
            return False
        origin, value = context_effective(job, workflow, item, 'working-directory', '.')
        if origin in ('job', 'workflow') and value != '.':
            return False
    return True


def qualified_effective_context(raw, workflow, job, step):
    """Замкнутый контекст значимых областей: workflow, job, цель (И7–И9).

    Значимая область — workflow целиком, конкретный job и его префикс/целевой
    шаг. Другой job и шаги после цели не сканируются как будто исполненные
    в этом префиксе; их значения становятся значимыми лишь при потреблении.
    """
    if context_yaml_findings(raw):
        return False
    scope = {('on' if key is True else key): value for key, value in workflow.items()}
    if not context_closed(scope, CONTEXT_WORKFLOW_KEYS):
        return False
    if not context_closed(job, CONTEXT_JOB_KEYS):
        return False
    if 'strategy' in job:
        return False
    if job.get('runs-on') != CONTEXT_IMAGE:
        return False
    if not context_closed(step, CONTEXT_STEP_KEYS):
        return False
    if not qualified_environment(workflow, job, step):
        return False
    if not context_defaults(workflow) or not context_defaults(job):
        return False
    if not context_needs(job):
        return False
    steps = job.get('steps')
    if not isinstance(steps, list):
        return False
    if not context_position(steps, step):
        return False
    if not context_ids(steps):
        return False
    return context_actions(job, step, scope)


def qualified_manifest_document():
    """Документ manifest.json версии 1 на коммите I установки (читается один раз)."""
    if 'document' not in MANIFEST:
        try:
            data = document(installation_blob(QUALIFIED_MANIFEST))
        except (ValueError, UnicodeDecodeError):
            raise Refusal(2, 'NOT_DETERMINED: runner')
        if not isinstance(data, dict) or data.get('version') != 1:
            raise Refusal(2, 'NOT_DETERMINED: runner')
        MANIFEST['document'] = data
    return MANIFEST['document']


def qualified_manifest():
    """Записи доверенной базы: manifest.json версии 1 на коммите I установки."""
    runners = qualified_manifest_document().get('runners')
    if not isinstance(runners, list):
        raise Refusal(2, 'NOT_DETERMINED: runner')
    return runners


def qualified_actions():
    """Квалифицированные action-и доверенной установки I (таблица по умолчанию пуста).

    Имя или тег action-а не доказывают отсутствие побочных эффектов: допускаются
    только точные записи, закреплённые в установке (uses + provenance).
    """
    entries = qualified_manifest_document().get('actions', [])
    if not isinstance(entries, list):
        return frozenset()
    return frozenset(entry['uses'] for entry in entries
                     if isinstance(entry, dict)
                     and isinstance(entry.get('uses'), str) and entry['uses'])


def qualified_entry(entry, candidate, repo, head, remote, path):
    """(matched, reference) — проверка ОДНОЙ записи доверенной базы по И7.

    None — запись не про эту установку (не запись, ключи не совпали, байты
    иные): вызывающий продолжает перебор. (True, None) — байты совпали, но
    запись не подтверждена (тень импорта либо неподтверждённая зависимость):
    отказ. (True, reference) — запись совпала и подтверждена: эталон базы.

    Правило И7 одно и то же для записей манифеста runner-ов и для записи
    квалифицированного контекста (extra): те же байты источника, те же
    закреплённые зависимости, тот же запрет теневого импорта.
    """
    if not isinstance(entry, dict):
        return None
    if entry.get('path') != path or entry.get('profile') != PROFILE_NAME:
        return None
    if entry.get('canonicalRemote') != remote:
        return None
    source = entry.get('source')
    dependencies = entry.get('dependencies', [])
    if not source_name(source) or not isinstance(dependencies, list):
        return None
    reference = installation_blob(QUALIFIED_DIR + '/' + source)
    if reference != candidate:
        return None
    # Теневой импорт: файл каталога runner-а в дереве H перехватывает
    # импорт раньше main() — непроверенный изменяемый импорт (И7).
    if shadowed_import(repo, head, path, candidate):
        return True, None
    for dependency in dependencies:
        if not isinstance(dependency, dict):
            return True, None
        path_in_repo = dependency.get('path')
        source_in_base = dependency.get('source')
        if not relative_path(path_in_repo) or not source_name(source_in_base):
            return True, None
        content = installation_blob(QUALIFIED_DIR + '/' + source_in_base)
        tree = git_out(repo, 'ls-tree', '-z', head, '--', path_in_repo)
        if not tree.startswith((b'100644 blob ', b'100755 blob ')):
            return True, None
        if git_out(repo, 'show', head + ':' + path_in_repo) != content:
            return True, None
    return True, reference


def qualified_reference(candidate, repo, head, profile, path, extra=None):
    """Эталон доверенной базы для байтов кандидата; None — версия не квалифицирована.

    Ключ repo/profile/path сравнивается литерально; совпавшие байты источника
    и закреплённых зависимостей — единственное основание допуска. Нечитаемый
    эталон или зависимость — rc2 NOT_DETERMINED; несовпадение байтов,
    неподтверждённая зависимость, неизвестная версия или теневой импорт
    (файл каталога runner-а в дереве H перекрывает модуль) — отказ rc1.

    extra — доверенная запись runner-а из манифеста квалифицированных
    КОНТЕКСТОВ (259/3): она применяется, ТОЛЬКО когда манифест runner-ов не
    регистрирует этот runner вовсе (нет записи с теми же байтами). Правила
    проверки при этом прежние: те же байты, те же зависимости, тот же запрет
    теневого импорта.
    """
    runners = qualified_manifest()
    git_section = profile.get('git') if isinstance(profile, dict) else None
    remote = git_section.get('canonicalRemote') if isinstance(git_section, dict) else None
    if not isinstance(remote, str) or not remote:
        return None
    matched = False
    for entry in runners:
        checked = qualified_entry(entry, candidate, repo, head, remote, path)
        if checked is None:
            continue
        entry_matched, reference = checked
        if not entry_matched:
            continue
        matched = True
        if reference is None:
            # Байты совпали, но запись не подтверждена: перебор продолжается,
            # а по итогу перебора отказ (matched).
            continue
        return reference
    if matched or extra is None:
        return None
    # Манифест runner-ов этого runner-а не регистрирует: доверенный источник
    # квалифицированного контекста (те же байты, те же зависимости).
    checked = qualified_entry(extra, candidate, repo, head, remote, path)
    if checked is None:
        return None
    return checked[1]


def node_argv(argv):
    """Node-argv без двух документированных флагов ('--test', '--test-concurrency=N')."""
    if not isinstance(argv, list) or not all(isinstance(item, str) for item in argv):
        return None
    if not argv or argv[0] != 'node':
        return argv
    kept = [argv[0]]
    for item in argv[1:]:
        if item == '--test' or re.fullmatch(r'--test-concurrency=[1-9][0-9]*', item):
            continue
        kept.append(item)
    return kept


def lane_invocation(command):
    """(runner, lane) канонического lane-вызова; None — вызов не lane-вызов.

    Грамматика И7: `python3 tests/tools/run_backend_ci.py --lane X [--out P]`,
    X — непустой ASCII [A-Za-z0-9_-]+, P — относительный POSIX без пустых,
    '.'/'..' сегментов, без glob и shell-операторов.
    """
    try:
        tokens = shlex.split(command, comments=True)
    except ValueError:
        return None
    if len(tokens) not in (4, 6):
        return None
    if tokens[0] != 'python3' or tokens[1] != LANE_RUNNER or tokens[2] != '--lane':
        return None
    if not LANE_NAME.fullmatch(tokens[3]):
        return None
    if len(tokens) == 6:
        if tokens[4] != '--out' or not LANE_OUTPUT.fullmatch(tokens[5]):
            return None
        if tokens[5].startswith('/') or any(part in ('', '.', '..') for part in tokens[5].split('/')):
            return None
    return tokens[1], tokens[3]


def lane_rows(raw, lane):
    """Строки каталога LANES для lane: извлечение данных из доверенных байтов.

    Канон: одна верхнеуровневая Assign с единственной целью Name LANES и
    значением Dict; уникальные строковые ключи; свидетельствует только строка
    из трёх элементов — literal 'static'|'runtime', непустой literal title,
    literal List argv. Никаких вычислений, импорта и eval.
    """
    try:
        tree = ast.parse(raw)
    except (SyntaxError, ValueError):
        return []
    assignments = [node for node in tree.body
                   if isinstance(node, ast.Assign)
                   and any(isinstance(target, ast.Name) and target.id == 'LANES'
                           for target in node.targets)]
    if len(assignments) != 1:
        return []
    assignment = assignments[0]
    if len(assignment.targets) != 1:
        return []
    if not isinstance(assignment.targets[0], ast.Name) or assignment.targets[0].id != 'LANES':
        return []
    if not isinstance(assignment.value, ast.Dict):
        return []
    catalog = assignment.value
    keys = []
    for key in catalog.keys:
        if not isinstance(key, ast.Constant) or not isinstance(key.value, str):
            return []
        keys.append(key.value)
    if len(set(keys)) != len(keys):
        return []
    rows = []
    for key, value in zip(catalog.keys, catalog.values):
        if key.value != lane or not isinstance(value, (ast.List, ast.Tuple)):
            continue
        for row in value.elts:
            if not isinstance(row, (ast.List, ast.Tuple)) or len(row.elts) != 3:
                continue
            kind, title, argv = row.elts
            if not isinstance(kind, ast.Constant) or kind.value not in ('static', 'runtime'):
                continue
            if not isinstance(title, ast.Constant) or not isinstance(title.value, str) or not title.value:
                continue
            if not isinstance(argv, ast.List):
                continue
            try:
                literal = ast.literal_eval(argv)
            except (ValueError, TypeError):
                continue
            if not isinstance(literal, list) or not all(isinstance(item, str) for item in literal):
                continue
            rows.append(literal)
    return rows


def lane_matches(raw, lane, argv):
    """True — literal-строка каталога свидетельствует тот же тест, что и карточка."""
    wanted = node_argv(argv)
    for row in lane_rows(raw, lane):
        candidate = node_argv(row)
        if candidate is not None and candidate == wanted:
            return True
    return False


# ── 259/3: квалификация реального CI-контекста Complior-back (И11–И12) ──────
# Конечный канон контекста лежит в scripts/qualified_runners_259/contexts/
# установки I и читается ТОЛЬКО на закреплённом коммите I (installation_blob).
# Канон 273 v4 отличается от 259/3 одной правкой: корневая команда установки
# в contexts/complior-back-ci.yml — `npm ci --ignore-scripts --no-audit --no-fund`;
# остальные поля канона и байты runner неизменны.
# Кандидат канон НЕ расширяет: сравниваются разобранные стандартным
# YAML-инструментом структуры — все поля workflow кроме jobs, все поля
# выбранного job кроме steps и упорядоченные шаги от начала до цели
# включительно. Первичный checkout продукта доказывается логом ТОГО ЖЕ
# выбранного job/run: первая секция закреплённого checkout-action относится к
# canonical продукту и несёт ровно одну упорядоченную тройку полных строк
# fetch +M40:refs/remotes/pull/N/merge, checkout refs/remotes/pull/N/merge,
# HEAD is now at M8–40 Merge H40 into B40; база B из лога достижима и является
# предком H. Данные run.pull_requests и base текущего PR базой НЕ являются.
# Квалифицированный контекст НЕ заменяет runner/его зависимости, lane, API
# исполнения, check_ci_gate, scope и reviewer: это ДОПОЛНИТЕЛЬНЫЙ способ
# доказать контекст запуска, а не ослабление прежних ног.
CONTEXT_DIR = QUALIFIED_DIR + '/contexts'
CONTEXT_MANIFEST = CONTEXT_DIR + '/manifest.json'
CONTEXT_STATE = {}
CONTEXT_NOT_QUALIFIED = 'CONTEXT_NOT_QUALIFIED'
CONTEXT_UNPROVEN = 'CHECKOUT_MERGE_REF_UNPROVEN'
CONTEXT_BASE = 'CHECKOUT_MERGE_REF_BASE_NOT_ANCESTOR'
CONTEXT_LOG_UNAVAILABLE = 'CHECKOUT_MERGE_REF_LOG_UNAVAILABLE'
CONTEXT_LOG_FORMAT = 'CHECKOUT_MERGE_REF_LOG_FORMAT'
CONTEXT_ACTION = re.compile(r'actions/checkout@[0-9a-f]{40}')
CONTEXT_STAMP = re.compile(r'\ufeff?(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\.\d{7}Z) (.*)')
CONTEXT_FETCH = re.compile(
    r'\[command\]/usr/bin/git -c protocol\.version=2 fetch --no-tags --prune --no-recurse-submodules'
    r' origin \+refs/heads/\*:refs/remotes/origin/\* \+refs/tags/\*:refs/tags/\*'
    r' \+([0-9a-f]{40}):refs/remotes/pull/([1-9][0-9]*)/merge')
CONTEXT_CHECKOUT = re.compile(
    r'\[command\]/usr/bin/git checkout --progress --force refs/remotes/pull/([1-9][0-9]*)/merge')
CONTEXT_HEAD = re.compile(
    r'HEAD is now at ([0-9a-f]{8,40}) Merge ([0-9a-f]{40}) into ([0-9a-f]{40})')
# ── И11: корневой package.json кандидата как вход установки (259 v3 → 273 v4) ─
# Канон 273 v4 исполняет единственную корневую команду установки
# `npm ci --ignore-scripts --no-audit --no-fund`, а шаги префикса кандидата
# обязаны совпадать с шагами канона (context_equal). CLI-флаг --ignore-scripts
# сильнее npm_config_ignore_scripts=false, поэтому install-код корня (включая
# неявный binding.gyp и .npmrc script-shell) до целевого шага НЕ исполняется
# и подменить закреплённый runner (И7) не может. Корневой lifecycle-guard
# остаётся defense-in-depth: lifecycle-имена npm по-прежнему исключают
# квалификацию контекста — отказ именованный (CONTEXT_NOT_QUALIFIED).
# Запрещены preinstall/install/postinstall/preprepare/prepare/postprepare,
# корневые reify-хуки npm predependencies/dependencies/postdependencies (npm
# исполняет их для КОРНЕВОГО пакета при установке зависимостей — до целевого
# шага) и пространство prepublish*. Допустимы: отсутствие scripts, только
# test/lint/build, lock без hasInstallScript, неисполняемый вложенный
# package.json вне workspaces. Установочный код ЗАВИСИМОСТЕЙ и workspaces при
# канонической установке не исполняется, но guard смотрит только на корневой
# вход: перечень файлов не расширяется.
CONTEXT_LIFECYCLE_HOOKS = frozenset(('preinstall', 'install', 'postinstall',
                                     'predependencies', 'dependencies',
                                     'postdependencies',
                                     'preprepare', 'prepare', 'postprepare'))
CONTEXT_LIFECYCLE_NAMESPACE = 'prepublish'


def context_document():
    """Документ contexts/manifest.json версии 1 на коммите I установки."""
    if 'document' not in CONTEXT_STATE:
        try:
            data = document(installation_blob(CONTEXT_MANIFEST))
        except (ValueError, UnicodeDecodeError):
            raise Refusal(2, 'NOT_DETERMINED: runner')
        if not isinstance(data, dict) or data.get('version') != 1:
            raise Refusal(2, 'NOT_DETERMINED: runner')
        CONTEXT_STATE['document'] = data
    return CONTEXT_STATE['document']


def context_entry(job, lane):
    """Запись канона для пары job/lane; None — для пары канона нет.

    Запись связывает canonicalRemote, profile, workflow, job, lane и source
    (И11). Отбор идёт по паре job/lane: workflow и canonicalRemote — ПРОВЕНАНС
    канона (путь committed workflow канонического продукта и его владелец),
    а не путь кандидата: у кандидата свой профиль со своим ci.workflow.
    """
    entries = context_document().get('contexts')
    if not isinstance(entries, list):
        raise Refusal(2, 'NOT_DETERMINED: runner')
    found = [entry for entry in entries
             if isinstance(entry, dict)
             and entry.get('profile') == PROFILE_NAME
             and entry.get('job') == job and entry.get('lane') == lane]
    if len(found) > 1:
        raise Refusal(2, 'NOT_DETERMINED: runner')
    return found[0] if found else None


def context_copy(value):
    """Копия разобранной YAML-структуры: значения не разделяются."""
    if isinstance(value, dict):
        return {key: context_copy(item) for key, item in value.items()}
    if isinstance(value, list):
        return [context_copy(item) for item in value]
    return value


def context_projection(workflow, job, step):
    """(workflow кроме jobs, job кроме steps, шаги префикса до цели)."""
    if not isinstance(workflow, dict) or not isinstance(job, dict):
        return None
    steps = job.get('steps')
    if not isinstance(steps, list) or not isinstance(step, dict):
        return None
    places = [index for index, item in enumerate(steps) if item is step]
    if len(places) != 1:
        return None
    return ({key: value for key, value in workflow.items() if key != 'jobs'},
            {key: value for key, value in job.items() if key != 'steps'},
            context_copy(steps[:places[0] + 1]))


def context_step_ref(step):
    """Ref checkout-шага: None — шаг не checkout либо ref отсутствует."""
    if not isinstance(step, dict):
        return None
    parameters = step.get('with')
    if not isinstance(parameters, dict):
        return None
    value = parameters.get('ref')
    return value if isinstance(value, str) else None


def context_job_ref(job):
    """Ref первого шага job: явный checkout кандидата."""
    steps = job.get('steps')
    if not isinstance(steps, list) or not steps:
        return None
    return context_step_ref(steps[0])


def context_repository(remote):
    """owner/repo canonical продукта по его canonicalRemote."""
    if not isinstance(remote, str):
        return None
    match = re.fullmatch(
        r'(?:https://github\.com/|ssh://git@github\.com/|git@github\.com:)([\w.-]+/[\w.-]+?)(?:\.git)?',
        remote)
    return match.group(1) if match else None


def context_runner(entry):
    """Доверенная запись runner-а канона; None — записи нет.

    Запись приводится к виду манифеста runner-ов (canonicalRemote/profile/path/
    source/dependencies), поэтому правила квалификации runner-а (И7) остаются
    прежними: полные байты, закреплённые зависимости, запрет теневого импорта.
    """
    binding = entry.get('runner')
    if not isinstance(binding, dict):
        return None
    source = binding.get('source')
    dependencies = binding.get('dependencies', [])
    if not source_name(source) or not isinstance(dependencies, list):
        return None
    return {'canonicalRemote': entry.get('canonicalRemote'), 'profile': PROFILE_NAME,
            'path': binding.get('path'), 'source': source, 'dependencies': dependencies,
            'provenance': '259/3 qualified context runner reference'}


def context_equal(candidate, canon, head):
    """True — структуры кандидата и канона совпадают (И11–И12).

    Допустимы только два варианта: явный checkout на полном SHA H либо на
    прежнее выражение `${{ github.event.pull_request.head.sha || github.sha }}`
    (имя ветки не свидетельство H), и push-only триггер вместо полного
    набора канона. Всё остальное — поля workflow кроме jobs, поля job кроме
    steps и упорядоченные шаги префикса — сравнивается буквально.
    """
    if candidate is None or canon is None:
        return False
    left, right = context_copy(candidate), context_copy(canon)
    reference = context_step_ref(left[2][0]) if left[2] else None
    if reference is not None:
        if reference != head and reference != CONTEXT_CHECKOUT_REF:
            return False
        left[2][0]['with'].pop('ref', None)
    events = 'on' if 'on' in left[0] else True
    canon_events = 'on' if 'on' in right[0] else True
    if left[0].get(events) == 'push' and canon_events in right[0]:
        right[0][canon_events] = 'push'
    return left == right


def context_canon(entry, lane):
    """(canon, job канона, целевой шаг канона); нечитаемый канон — rc2."""
    source = entry.get('source')
    if not isinstance(source, str) or not relative_path(source):
        raise Refusal(2, 'NOT_DETERMINED: runner')
    raw = installation_blob(CONTEXT_DIR + '/' + source)
    if context_yaml_findings(raw):
        raise Refusal(2, 'NOT_DETERMINED: runner')
    try:
        import yaml
    except ImportError:
        raise Refusal(2, 'NOT_DETERMINED: runner')
    try:
        canon = yaml.safe_load(raw)
    except yaml.YAMLError:
        raise Refusal(2, 'NOT_DETERMINED: runner')
    if not isinstance(canon, dict):
        raise Refusal(2, 'NOT_DETERMINED: runner')
    jobs = canon.get('jobs')
    if not isinstance(jobs, dict):
        raise Refusal(2, 'NOT_DETERMINED: runner')
    job = jobs.get(entry.get('job'))
    if not isinstance(job, dict):
        raise Refusal(2, 'NOT_DETERMINED: runner')
    targets = []
    for step in job.get('steps') or []:
        if not isinstance(step, dict) or not isinstance(step.get('run'), str):
            continue
        invocation = lane_invocation(step['run'])
        if invocation and invocation[1] == lane:
            targets.append(step)
    if len(targets) != 1:
        raise Refusal(2, 'NOT_DETERMINED: runner')
    return canon, job, targets[0]


def context_action(job):
    """Закреплённый checkout-action канона (uses первого шага job)."""
    steps = job.get('steps')
    if not isinstance(steps, list) or not steps:
        return None
    first = steps[0]
    if not isinstance(first, dict):
        return None
    uses = first.get('uses')
    return uses if isinstance(uses, str) and uses else None


def context_log(prefix, job_id):
    """Сырой лог job тем же авторизованным transport; None — недоступен."""
    argv = ['curl', '-fsSL', '--max-time', '20', '-H', 'Accept: application/vnd.github+json']
    token = os.environ.get('GITHUB_TOKEN') or os.environ.get('GH_TOKEN')
    if token:
        argv += ['-H', 'Authorization: Bearer ' + token]
    argv.append(prefix + '/actions/jobs/' + str(job_id) + '/logs')
    process = subprocess.run(argv, capture_output=True)
    return None if process.returncode else process.stdout


def context_merge_base(raw, head, number, checkout_step, action, repository):
    """B из лога checkout; None — форма лога не подтверждена (И12).

    Берётся ТОЛЬКО первая секция закреплённого checkout-action: следующая
    секция Run завершает её, а второй checkout архитектуры и чужой job/run
    источником НЕ являются.
    """
    try:
        rows = [CONTEXT_STAMP.fullmatch(line) for line in raw.decode('utf-8-sig').splitlines()]
    except UnicodeError:
        return None
    if not rows or any(row is None for row in rows):
        return None
    starts = [index for index, row in enumerate(rows) if row[2].startswith('##[group]Run ')]
    first = next((index for index in starts if rows[index][2] == '##[group]Run ' + action), None)
    if first is None:
        return None
    stop = next((index for index in starts if index > first), None)
    if stop is None:
        return None
    seconds = rows[first][1][:19] + 'Z'
    started = checkout_step.get('started_at')
    finished = checkout_step.get('completed_at')
    if not isinstance(started, str) or not isinstance(finished, str):
        return None
    if not started <= seconds <= finished:
        return None
    block = [row[2] for row in rows[first:stop]]
    if block.count('  repository: ' + repository) != 1:
        return None
    if block.count('##[group]Checking out the ref') != 1:
        return None
    signals = [line for line in block
               if line.startswith('HEAD is now at ')
               or (line.startswith('[command]/usr/bin/git ')
                   and (' fetch ' in line or ' checkout ' in line))]
    if len(signals) != 3:
        return None
    fetch = CONTEXT_FETCH.fullmatch(signals[0])
    checkout = CONTEXT_CHECKOUT.fullmatch(signals[1])
    checked = CONTEXT_HEAD.fullmatch(signals[2])
    if not fetch or not checkout or not checked:
        return None
    if (fetch[2] != str(number) or checkout[1] != str(number) or checked[2] != head
            or not fetch[1].startswith(checked[1])):
        return None
    return checked[3]


def context_checkout(repo, prefix, head, run, workflow, job, api_job, number,
                     action, repository):
    """(ok, reason) — checkout продукта связан с тем же H (И12)."""
    if run.get('head_sha') != head:
        return False, CONTEXT_UNPROVEN
    reference = context_job_ref(job)
    if reference == head or reference == CONTEXT_CHECKOUT_REF:
        return (True, '') if run.get('event') in ('push', 'pull_request') else (False, CONTEXT_UNPROVEN)
    events = workflow.get('on', workflow.get(True))
    triggers = {events} if isinstance(events, str) else set(events or ())
    if run.get('event') == 'push' and triggers == {'push'}:
        return True, ''
    if run.get('event') != 'pull_request':
        return False, CONTEXT_UNPROVEN
    if (api_job.get('run_id') != run.get('id') or api_job.get('head_sha') != head
            or api_job.get('run_attempt') != run.get('run_attempt')):
        return False, CONTEXT_UNPROVEN
    checkouts = [step for step in api_job.get('steps') or []
                 if isinstance(step, dict) and step.get('name') == 'Run ' + action]
    if not checkouts:
        return False, CONTEXT_UNPROVEN
    first = checkouts[0]
    if first.get('conclusion') != 'success' or first.get('status') != 'completed':
        return False, CONTEXT_UNPROVEN
    raw = context_log(prefix, api_job.get('id'))
    if raw is None:
        return False, CONTEXT_LOG_UNAVAILABLE
    base = context_merge_base(raw, head, number, first, action, repository)
    if base is None:
        return False, CONTEXT_LOG_FORMAT
    for commit in (base, head):
        if not git_ok(repo, 'cat-file', '-e', commit + '^{commit}'):
            return False, CONTEXT_UNPROVEN
    if not git_ok(repo, 'merge-base', '--is-ancestor', base, head):
        return False, CONTEXT_BASE
    return True, ''


def context_lifecycle_safe(repo, head):
    """True — корневой package.json кандидата не несёт lifecycle-хуков npm (И11).

    Вход — committed корневой package.json на H: regular blob (symlink/gitlink
    документом не являются), ровно один JSON-объект без повтора ключа и с
    объектом scripts. Отсутствие файла — безопасный вход: установки корня нет.
    Любое lifecycle-имя npm в scripts (CONTEXT_LIFECYCLE_HOOKS либо
    пространство prepublish*) означает код, исполняемый установкой ДО
    целевого шага, и исключает квалификацию контекста.
    """
    entry = git_out(repo, 'ls-tree', '-z', head, '--', 'package.json')
    if not entry:
        return True
    if not entry.startswith((b'100644 blob ', b'100755 blob ')):
        return False
    raw = git_out(repo, 'show', head + ':package.json')
    try:
        data = document(raw)
    except (ValueError, UnicodeDecodeError):
        return False
    if not isinstance(data, dict):
        return False
    scripts = data.get('scripts', {})
    if not isinstance(scripts, dict):
        return False
    return not any(isinstance(name, str)
                   and (name in CONTEXT_LIFECYCLE_HOOKS
                        or name.startswith(CONTEXT_LIFECYCLE_NAMESPACE))
                   for name in scripts)


def context_qualification(repo, prefix, head, number, workflow, job, step, key, lane):
    """(ok, reason, runs, jobs, runner) — квалификация реального CI-контекста (И11–И12).

    reason пуст, если для пары job/lane канона нет: тогда кандидат судится
    прежним малым языком контекста, и отказ остаётся прежним. runner — доверенная
    запись runner-а канона (дополнительный доверенный источник байтов).
    """
    entry = context_entry(key, lane)
    if entry is None:
        return False, '', set(), set(), None
    canon, canon_job, canon_step = context_canon(entry, lane)
    action = context_action(canon_job)
    if action is None or not CONTEXT_ACTION.fullmatch(action):
        raise Refusal(2, 'NOT_DETERMINED: runner')
    repository = context_repository(entry.get('canonicalRemote'))
    if repository is None:
        raise Refusal(2, 'NOT_DETERMINED: runner')
    runner = context_runner(entry)
    candidate = context_projection(workflow, job, step)
    expected = context_projection(canon, canon_job, canon_step)
    if not context_equal(candidate, expected, head):
        return False, CONTEXT_NOT_QUALIFIED, set(), set(), runner
    # Шаги префикса кандидата совпали с шагами канона: канон v4 исполняет
    # `npm ci --ignore-scripts --no-audit --no-fund`, поэтому lifecycle-скрипт
    # корневого package.json кандидата до цели НЕ исполняется. Guard остаётся
    # defense-in-depth: lifecycle-хуки корня по-прежнему исключают квалификацию
    # контекста (CONTEXT_NOT_QUALIFIED).
    if not context_lifecycle_safe(repo, head):
        return False, CONTEXT_NOT_QUALIFIED, set(), set(), runner
    response = api(prefix + '/actions/runs?head_sha=' + head + '&per_page=100')
    if not isinstance(response, dict):
        raise Refusal(1, 'FAST_TRACK_TEST_CI')
    rows = response.get('workflow_runs')
    if (not isinstance(rows, list) or type(response.get('total_count')) is not int
            or response['total_count'] != len(rows) or len(rows) >= 100):
        raise Refusal(1, 'FAST_TRACK_TEST_CI')
    proven_runs, proven_jobs, reason = set(), set(), CONTEXT_UNPROVEN
    for run in rows:
        if not isinstance(run, dict) or type(run.get('id')) is not int:
            continue
        data = api(prefix + '/actions/runs/' + str(run['id']) + '/jobs?per_page=100')
        if not isinstance(data, dict):
            raise Refusal(1, 'FAST_TRACK_TEST_CI')
        jobs = data.get('jobs')
        if (not isinstance(jobs, list) or type(data.get('total_count')) is not int
                or data['total_count'] != len(jobs) or len(jobs) >= 100):
            raise Refusal(1, 'FAST_TRACK_TEST_CI')
        for row in jobs:
            if not isinstance(row, dict) or row.get('name') != job.get('name'):
                continue
            ok, why = context_checkout(repo, prefix, head, run, workflow, job, row,
                                       number, action, repository)
            if ok:
                proven_runs.add(run['id'])
                proven_jobs.add((run['id'], row.get('id')))
            else:
                reason = why
    if not proven_jobs:
        return False, reason, set(), set(), runner
    return True, '', proven_runs, proven_jobs, runner


def read_profile(repo, sha, where, validate=False):
    """Профиль ПРОЕКТА на коммите: regular blob, один JSON-объект."""
    entry = git_out(repo, 'ls-tree', '-z', sha, '--', 'harness.project.json')
    if not entry.startswith((b'100644 blob ', b'100755 blob ')):
        raise Refusal(2, 'NOT_DETERMINED: profile.' + where)
    raw = git_out(repo, 'show', sha + ':harness.project.json')
    try:
        data = document(raw)
    except (ValueError, UnicodeDecodeError):
        raise Refusal(2, 'NOT_DETERMINED: profile.' + where)
    if not isinstance(data, dict):
        raise Refusal(2, 'NOT_DETERMINED: profile.' + where)
    if validate:
        check_profile(data, where)
    return data


def profile_workflow_path(profile):
    """Относительный путь ci.workflow committed-профиля (пусто — нет)."""
    ci = profile.get('ci')
    if not isinstance(ci, dict):
        return ''
    path = ci.get('workflow')
    return path if isinstance(path, str) else ''


def profile_contracts_dir(profile):
    """Относительный каталог workflowPaths.contracts (пусто — дефолт)."""
    paths = profile.get('workflowPaths')
    if isinstance(paths, dict):
        value = paths.get('contracts')
        if isinstance(value, dict):
            value = value.get('value')
        if isinstance(value, str) and value:
            return value
    return 'contracts'


# ── Грамматика путей (И3) ───────────────────────────────────────────────────
LITERAL_SEGMENT = re.compile(r'^[\w .@+\-]+$', re.UNICODE)


def literal_path(name):
    """Имя из Git — путь грамматики И3 БЕЗ glob; иначе это неопределённость."""
    if not name:
        return False
    for segment in name.split('/'):
        if segment in ('', '.', '..'):
            return False
        if not LITERAL_SEGMENT.match(segment):
            return False
    return True


# ── Область: scope (И2) ─────────────────────────────────────────────────────
def protected_paths(repo, sha, where):
    profile = read_profile(repo, sha, where, validate=True)
    return list(profile['protectedPaths'])


def scope(repo, base, head):
    """Область B..H: None — определённая безопасная; иначе Refusal."""
    b = resolve(repo, base, 'base')
    h = resolve(repo, head, 'head')
    if not git_ok(repo, 'merge-base', '--is-ancestor', b, h):
        raise Refusal(2, 'NOT_DETERMINED: refs.base')
    patterns = protected_paths(repo, b, 'base') + protected_paths(repo, h, 'head')
    patterns += list(BUILTIN_PROTECTED)
    changed = git_out(repo, 'diff', '--name-only', '--no-renames', '-z', b, h, '--')
    for raw in changed.split(b'\0'):
        if not raw:
            continue
        try:
            name = raw.decode('utf-8')
        except UnicodeDecodeError:
            raise Refusal(2, 'NOT_DETERMINED: diff')
        if not literal_path(name):
            raise Refusal(2, 'NOT_DETERMINED: diff')
        for pattern in patterns:
            hit = git_out(repo, 'diff', '--name-only', '--no-renames', '-z', b, h,
                          '--', ':(top,glob)' + pattern)
            if raw in hit.split(b'\0'):
                raise Refusal(1, 'PROTECTED_PATH: ' + json.dumps(name, ensure_ascii=False))
        for sha in (b, h):
            mode = git_out(repo, 'ls-tree', '-z', sha, '--', name).split(b' ', 1)[0]
            if mode in (b'120000', b'160000'):
                raise Refusal(2, 'NOT_DETERMINED: ' + json.dumps(name, ensure_ascii=False))


# ── Карточка: класс (И1), форма (И4) ────────────────────────────────────────
# Разделители fenced-блока (CommonMark §4.5): открывающий — до трёх ведущих
# пробелов и ≥3 одинаковых символов «`» или «~» (информационная строка после
# разделителя допустима); закрывающий — только строка из ТОГО ЖЕ символа
# длиной ≥ открывающей и без содержимого кроме пробелов. Иной символ, более
# короткая линия и текст после разделителя закрывающим не являются.
# Информационная строка backtick-fence не может содержать backtick: такая
# строка разделителем НЕ является (это абзац) — иначе объявление класса под
# ней оказалось бы спрятано в fence, которого нет.
FENCE_OPEN = re.compile(r'^ {0,3}(`{3,}|~{3,})')
FENCE_CLOSE = re.compile(r'^ {0,3}(`{3,}|~{3,})[ \t]*$')
# Строка цитаты (CommonMark §5.1): «>» после ≤3 ведущих пробелов.
QUOTE_OPEN = re.compile(r'^ {0,3}>')
# ATX-заголовок (CommonMark §4.6): «#»… после ≤3 ведущих пробелов.
ATX_OPEN = re.compile(r'^ {0,3}#{1,6}(?:[ \t]|$)')


def split_lines(text):
    """Физические строки текста: граница — ТОЛЬКО LF или CRLF (контракт И1).

    str.splitlines режет ещё по \\v \\f \\x1c-\\x1e \\x85 \\u2028 \\u2029 — по
    контракту это НЕ границы строк. Одиночный CR и разделители Unicode
    остаются символами строки: объявление класса, спрятанное за ними, не
    является самостоятельной строкой и быстрый класс не открывает.
    """
    if not text:
        return []
    parts = text.split('\n')
    tail = parts.pop()
    result = [part[:-1] if part.endswith('\r') else part for part in parts]
    if tail:
        result.append(tail)
    return result


def fence_marker(line):
    """(символ, длина) открывающего fence-разделителя; None — не разделитель."""
    match = FENCE_OPEN.match(line)
    if not match:
        return None
    marker = match.group(1)
    if marker[0] == '`' and '`' in line[match.end():]:
        # Информационная строка backtick-fence не содержит backtick — строка
        # НЕ открывает fence (CommonMark §4.5), это абзац.
        return None
    return marker[0], len(marker)


def fence_closes(line, char, length):
    """Закрывает ли строка fence с символом char и длиной length."""
    match = FENCE_CLOSE.match(line)
    if not match:
        return False
    marker = match.group(1)
    return marker[0] == char and len(marker) >= length


def preamble_region(text):
    """Строки преамбулы БЕЗ разбора fence/цитат: до первого '## '.

    Область рискового смысла (И9(а)) — весь текст карточки до первого '## ':
    объявление в fence или цитате не прячет рисковый смысл от проверки.
    """
    result = []
    for line in split_lines(text):
        if line.startswith('## '):
            break
        result.append(line)
    return result


def preamble(text):
    """Строки преамбулы: до первого '## ', вне fence-блоков и вне цитат.

    Fence-состояние ведётся по CommonMark: открывающий разделитель задаёт
    символ и длину, закрывает — только тот же символ не меньшей длины и без
    текста после разделителя. Смешанные разделители («```»/«~~~») друг друга не
    закрывают; незакрытый fence действует до конца преамбулы, поэтому класс
    внутри fence не считается объявлением.

    Цитата (CommonMark §5.1): строка «>» после ≤3 ведущих пробелов открывает
    блок; непустая строка сразу за ней — ленивое продолжение абзаца цитаты, и
    объявлением класса она НЕ является, пока не встретится пустая строка.
    Прерывают абзац цитаты открывающий fence, ATX-заголовок и новая строка
    цитаты («>»). При сомнении строка остаётся в цитате (fail-closed): цена
    ошибки — старый полный путь, а не открытый shortcut.

    Известные остатки (приняты владельцем, R-1039, остаточный риск по 192):
    Б1-К — строка класса внутри элемента СПИСКА, в цитате/fence внутри элемента
    списка не распознаётся как скрытая и даёт fast; Б3 — одиночный CR не граница
    строки (CommonMark считает его границей) и тоже может дать fast. Ловцы:
    механическая дверь защищённых путей (check_fast_track_scope.sh) и независимый
    reviewer в каждом быстром PR; разбор Markdown не расширяется без v+1 258.
    """
    result = []
    fence = None
    quote = False
    for line in split_lines(text):
        if line.startswith('## '):
            break
        if fence is not None:
            if fence_closes(line, fence[0], fence[1]):
                fence = None
            continue
        if QUOTE_OPEN.match(line):
            quote = True
            continue
        if quote:
            if not line.strip():
                # Пустая строка закрывает абзац цитаты — дальше текст снова
                # на верхнем уровне.
                quote = False
                result.append(line)
                continue
            if ATX_OPEN.match(line):
                quote = False
                result.append(line)
                continue
            marker = fence_marker(line)
            if marker is not None:
                # Открывающий fence прерывает абзац цитаты и сам уже не цитата.
                quote = False
                fence = marker
                continue
            continue
        marker = fence_marker(line)
        if marker is not None:
            fence = marker
            continue
        result.append(line)
    return result


def class_declarations(text):
    return [line for line in split_lines(text) if line.startswith('КЛАСС РИСКА:')]


def class_is_fast(text):
    """True — карточка объявляет быстрый класс; False — не объявляет."""
    return CLASS_FAST in preamble(text)


def class_conflict(text):
    """Дубликат/конфликт объявления класса при быстром объявлении."""
    return class_declarations(text) != [CLASS_FAST]


def card_fields(text):
    meta = split_lines(text.split('\n## ', 1)[0])
    values = {}
    for field in FAST_FIELDS:
        found = [line[len(field) + 2:] for line in meta if line.startswith(field + ': ')]
        if len(found) != 1 or not found[0].strip():
            raise Refusal(1, 'FAST_TRACK_CARD')
        values[field] = found[0]
    return values


def card_form(text):
    """Форма И4: 15–30 строк и четыре поля преамбулы по одному."""
    lines = split_lines(text)
    if not 15 <= len(lines) <= 30:
        raise Refusal(1, 'FAST_TRACK_CARD')
    values = card_fields(text)
    if not re.fullmatch(r'(integration|e2e) .+', values['ТЕСТ']):
        raise Refusal(1, 'FAST_TRACK_CARD')
    return values


def fast_shape(text):
    """Карточка ВИДУ быстрой: поле ТЕСТ — команда integration|e2e."""
    for line in preamble(text):
        if line.startswith('ТЕСТ: '):
            value = line[len('ТЕСТ: '):]
            return value.startswith('integration ') or value.startswith('e2e ')
    return False


def risky_semantics(text):
    """Явный рисковый смысл карточки (обязательные области AGENTS.md §5).

    Область поиска — весь текст до первого '## ' (включая fence и цитату):
    объявление риска, спрятанное в fence или цитате, рисковым смыслом карточки
    остаётся и быстрый класс не открывает.
    """
    body = '\n'.join(preamble_region(text)).lower()
    for marker in RISK_MARKERS:
        if marker in RISK_SHORT:
            if re.search(r'(?<![0-9a-zа-яё])' + marker + r'(?![0-9a-zа-яё])', body):
                return True
        elif marker in body:
            return True
    return False


def read_card(repo, head, card_rel):
    """Текст committed карточки на коммите head."""
    try:
        raw = git_out(repo, 'show', head + ':' + card_rel)
    except Refusal:
        raise Refusal(1, 'FAST_TRACK_CARD')
    try:
        return raw.decode('utf-8')
    except UnicodeDecodeError:
        raise Refusal(1, 'FAST_TRACK_CARD')


def find_cards(repo, head, number):
    """Все committed карточки предмета в workflowPaths.contracts."""
    try:
        profile = read_profile(repo, head, 'head')
    except Refusal:
        profile = {}
    directory = profile_contracts_dir(profile)
    listing = git_out(repo, 'ls-tree', '-r', '--name-only', '-z', head, '--', directory)
    found = []
    for raw in listing.split(b'\0'):
        if not raw:
            continue
        name = raw.decode('utf-8', 'replace')
        base = name.rsplit('/', 1)[-1]
        if base.startswith(number + '-') and base.endswith('.md'):
            found.append(name)
    return found


def find_card(repo, head, number):
    """Путь committed карточки предмета (None — нет или не одна)."""
    found = find_cards(repo, head, number)
    if len(found) != 1:
        return None
    return found[0]


def fast_cards(repo, head, number):
    """Карточки предметы ВИДА быстрого (поле ТЕСТ — команда integration|e2e).

    Полный контракт предмета (несколько файлов <NNN>-*.md, симлинк, каталог)
    карточкой быстрого маршрута НЕ является: полный путь остаётся прежним.
    """
    shaped = []
    for card in find_cards(repo, head, number):
        try:
            text = read_card(repo, head, card)
        except Refusal:
            continue
        if fast_shape(text):
            shaped.append(card)
    return shaped


def admit(repo, card_rel, base, head):
    """Карточный допуск: 'FAST' | 'NOT_FAST'; отказ — Refusal.

    'NOT_FAST' — карточка не виду быстрой (полный маршрут не тронут).
    Быстрый маршрут требует: явного класса, формы И4, безопасной области.
    """
    text = read_card(repo, head, card_rel)
    if not fast_shape(text):
        return 'NOT_FAST'
    if class_conflict(text) and class_is_fast(text):
        raise Refusal(1, 'FAST_TRACK_CLASS')
    if not class_is_fast(text):
        raise Refusal(1, 'FAST_TRACK_CARD')
    card_form(text)
    if risky_semantics(text):
        raise Refusal(1, 'FAST_TRACK_CARD')
    scope(repo, base, head)
    return 'FAST'


def legacy_admit(repo, head, base, number):
    """Прежняя карточная нога (до 268): карточка рабочего, база --base.

    'NOT_FAST' — карточки быстрого вида нет: полный маршрут не тронут.
    Применяется к рабочему (klass=rabochij) и к судье, чья merged-нога не
    применима (268): карточка и область берутся из репозитория рабочего,
    база — из --base двери.
    """
    card = card_of(repo, head, number)
    if not card:
        return 'NOT_FAST'
    return admit(repo, card, base, head)


# ── 268: судейская нога на слитой голове PR (И1–И5) ─────────────────────────
# База B восстанавливается ТОЛЬКО из истории доверенного репозитория двери:
# T = refs/remotes/origin/main, M — единственный двухродительский merge на
# first-parent линии T, у которого H — предок не-первого родителя, B = M^1.
# OBJECT судьи обязан совпасть с H; любая неопределённость топологии —
# именованный отказ rc2 NOT_DETERMINED: refs.base:judge-<место>. Имена веток,
# текст карточки, --base и origin клона автора базу не сдвигают.
JUDGE_PLACES = ('head', 'unreachable', 'octopus', 'mainline', 'no-merge',
                'ambiguous', 'base')


def judge_refuse(place):
    """Именованный отказ судейской ноги: refs.base:judge-<место> (268)."""
    raise Refusal(2, 'NOT_DETERMINED: refs.base:judge-' +
                  (place if place in JUDGE_PLACES else 'base'))


def commit_of(repo, ref):
    """Коммит по ref; None — ref не разрешается (решение принимает вызывающий)."""
    process = subprocess.run(
        ['git', 'rev-parse', '--verify', '--end-of-options', str(ref) + '^{commit}'],
        cwd=str(repo), env=git_env(), capture_output=True)
    if process.returncode:
        return None
    value = process.stdout.decode('utf-8', 'replace').strip()
    return value or None


def is_ancestor(repo, ancestor, descendant):
    """True — ancestor ≤ descendant; сбой Git — False (fail-closed)."""
    return git_ok(repo, 'merge-base', '--is-ancestor', str(ancestor), str(descendant))


def merged_pair(trusted, head, tip):
    """M — merge на опубликованной main-линии, B = M^1 (268).

    Кандидат — merge на ancestry-path H..T, у которого H — предок не-первого
    родителя. Отказ: octopus (родителей не два), no-merge (кандидата нет),
    mainline (кандидат вне first-parent T), ambiguous (кандидатов несколько),
    base (B не предок H).
    """
    listing = git_out(trusted, 'rev-list', '--ancestry-path', '--min-parents=2',
                      str(head) + '..' + str(tip)).decode('utf-8', 'replace').split()
    candidates = []
    for merge in listing:
        parents = git_out(trusted, 'rev-list', '--parents', '-n', '1', merge
                          ).decode('utf-8', 'replace').split()[1:]
        if not any(is_ancestor(trusted, head, parent) for parent in parents[1:]):
            continue
        if len(parents) != 2:
            judge_refuse('octopus')
        candidates.append((merge, parents[0]))
    if not candidates:
        judge_refuse('no-merge')
    line = git_out(trusted, 'rev-list', '--first-parent', str(tip)
                   ).decode('utf-8', 'replace').split()
    if any(merge not in line for merge, _ in candidates):
        judge_refuse('mainline')
    if len(candidates) != 1:
        judge_refuse('ambiguous')
    merge, base = candidates[0]
    if not is_ancestor(trusted, base, head):
        judge_refuse('base')
    if is_ancestor(trusted, head, base):
        judge_refuse('no-merge')
    return merge, base


def card_of(repo, head, number):
    """Единственная быстрая карточка предмета на head; None — карточек нет."""
    cards = fast_cards(repo, head, number)
    if not cards:
        return None
    if len(cards) > 1:
        raise Refusal(1, 'FAST_TRACK_CARD')
    return cards[0]


def judge_admit(repo, trusted, head, obj, number):
    """Допуск судьи FAST на слитой голове PR (268, И1–И3).

    repo — репозиторий рабочего (недоверенный источник прежней ноги);
    trusted — репозиторий двери: T, M, B, карточка, политики и область
    новой merged-ноги читаются только из его объектов. Обычная несмерженная
    ветвь (T≤H) сохраняет прежнюю семантику в репозитории рабочего.

    ПРИМЕНИМОСТЬ: merged-нога разбирает топологию только там, где быстрый
    маршрут вообще предъявлен — предмету с быстрой карточкой в репозитории
    рабочего на выбранной голове. Прежняя нога для такого предмета отвечала
    NOT_FAST (карточки нет — быстрый маршрут не тронут); без карточки и
    прежняя семантика молчала бы, и отказ новой ноги (O≠H, H недостижим,
    нет M) закрывал бы предмет, которому быстрый маршрут не предъявлен.
    Карточка ищется как до 268: в репозитории рабочего, на выбранной голове.
    """
    if not card_of(repo, head, number):
        return 'NOT_FAST'
    head_sha = commit_of(trusted, head)
    object_sha = commit_of(trusted, obj)
    if not head_sha or not object_sha or head_sha != object_sha:
        judge_refuse('head')
    tip = commit_of(trusted, 'refs/remotes/origin/main')
    if not tip:
        judge_refuse('base')
    if tip != head_sha and is_ancestor(trusted, tip, head_sha):
        card = card_of(repo, head_sha, number)
        if not card:
            return 'NOT_FAST'
        return admit(repo, card, tip, head_sha)
    if not is_ancestor(trusted, head_sha, tip):
        judge_refuse('unreachable')
    merge, base = merged_pair(trusted, head_sha, tip)
    card = card_of(trusted, head_sha, number)
    if not card:
        return 'NOT_FAST'
    result = admit(trusted, card, base, head_sha)
    scope(trusted, base, merge)
    return result


def spawn_admit(repo, manifest_path, number):
    """Проверка происхождения карточки по манифесту make_task (И9(б)).

    Возвращает 'NO_FAST' — в манифесте нет строки карточки (прежний
    frozen-манифест: полный путь не тронут); иначе sha исходного HEAD, на
    котором закрепляется ветка. Любой промах — Refusal: контракт не заморожен.
    """
    try:
        raw = Path(manifest_path).read_bytes()
    except OSError:
        raise Refusal(1, 'FAST_TRACK_CARD')
    try:
        text = raw.decode('utf-8')
    except UnicodeDecodeError:
        raise Refusal(1, 'FAST_TRACK_CARD')
    rows = [line.split('\t') for line in text.splitlines() if line.startswith('card\t')]
    if not rows:
        return 'NO_FAST'
    if len(rows) != 1 or len(rows[0]) != 4:
        raise Refusal(1, 'FAST_TRACK_CARD')
    path, provenance = rows[0][1], rows[0][3]
    parts = provenance.split(':')
    if len(parts) != 5 or parts[0] != 'fast-track':
        raise Refusal(1, 'FAST_TRACK_CARD')
    _, sha, base, head, source_branch = parts
    if not re.fullmatch(r'[0-9a-f]{40}', sha) or not re.fullmatch(r'[0-9a-f]{40}', base) \
            or not re.fullmatch(r'[0-9a-f]{40}', head):
        raise Refusal(1, 'FAST_TRACK_CARD')
    if number and not Path(path).name.startswith(number + '-'):
        raise Refusal(1, 'FAST_TRACK_CARD')
    current = resolve(repo, 'refs/heads/' + source_branch, 'head')
    if current != head:
        raise Refusal(1, 'FAST_TRACK_CARD')
    blob = git_out(repo, 'rev-parse', '--verify', '--quiet', head + ':' + path)
    if blob.decode('utf-8', 'replace').strip() != sha:
        raise Refusal(1, 'FAST_TRACK_CARD')
    if admit(repo, path, base, head) != 'FAST':
        raise Refusal(1, 'FAST_TRACK_CARD')
    return head


# ── API GitHub: внешний transport, ответы разбираются целиком (И5) ───────────
def api_base(profile):
    remote = ''
    git_section = profile.get('git')
    if isinstance(git_section, dict):
        value = git_section.get('canonicalRemote')
        if isinstance(value, str):
            remote = value
    match = re.fullmatch(
        r'(?:https://github\.com/|ssh://git@github\.com/|git@github\.com:)([\w.-]+/[\w.-]+?)(?:\.git)?',
        remote)
    if not match:
        raise Refusal(1, 'FAST_TRACK_PR')
    return 'https://api.github.com/repos/' + match.group(1), match.group(1)


def api(url):
    argv = ['curl', '-fsS', '--max-time', '20', '-H', 'Accept: application/vnd.github+json']
    token = os.environ.get('GITHUB_TOKEN') or os.environ.get('GH_TOKEN')
    if token:
        argv += ['-H', 'Authorization: Bearer ' + token]
    argv.append(url)
    process = subprocess.run(argv, capture_output=True)
    if process.returncode:
        raise Refusal(1, 'FAST_TRACK_PR')
    try:
        return document(process.stdout)
    except (ValueError, UnicodeDecodeError):
        raise Refusal(1, 'FAST_TRACK_PR')


# ── Нога R-1018 (И10б): изменённый тест и исполненный CI-шаг ────────────────
def job_condition_false(condition):
    """Литерально ложное условие job — исключено; динамическое не угадывается."""
    if condition is False:
        return True
    return isinstance(condition, str) and condition in ('false', '${{ false }}')


def required_test(repo, base, head, text, profile, checks, prefix, number):
    """Механическая нога: блоб теста изменён и его шаг исполнен на HEAD."""
    value = next(x[6:] for x in split_lines(text) if x.startswith('ТЕСТ: '))
    try:
        argv = shlex.split(value)[1:]
    except ValueError:
        raise Refusal(1, 'FAST_TRACK_TEST_CI')
    normalized = node_argv(argv)
    if normalized is None or len(normalized) != 2 or normalized[0] not in TEST_RUNNERS:
        raise Refusal(1, 'FAST_TRACK_TEST_CI')
    path = normalized[1]
    if (not re.fullmatch(r'[\w .@+/-]+', path) or path.startswith(('/', '-'))
            or any(x in ('', '.', '..') for x in path.split('/'))):
        raise Refusal(1, 'FAST_TRACK_TEST_CI')
    rows = git_out(repo, 'diff', '--name-status', '-z', '--find-renames=100%', base, head)
    fields = rows.split(b'\0')
    changed, index = False, 0
    while index + 1 < len(fields):
        status, name = fields[index], fields[index + 1]
        if name.decode('utf-8', 'replace') == path and status in (b'A', b'M'):
            changed = True
        index += 3 if status.startswith((b'R', b'C')) else 2
    if not changed:
        raise Refusal(1, 'FAST_TRACK_TEST_DIFF')
    entry = git_out(repo, 'ls-tree', '-z', head, '--', path)
    if not entry.startswith((b'100644 blob ', b'100755 blob ')):
        raise Refusal(1, 'FAST_TRACK_TEST_DIFF')
    workflow_path = profile_workflow_path(profile)
    if not workflow_path:
        raise Refusal(1, 'FAST_TRACK_TEST_CI')
    try:
        import yaml
    except Exception:
        raise Refusal(2, 'NOT_DETERMINED: yaml')
    try:
        raw_workflow = git_out(repo, 'show', head + ':' + workflow_path)
        workflow = yaml.safe_load(raw_workflow)
        if not isinstance(workflow, dict):
            raise Refusal(1, 'FAST_TRACK_TEST_CI')
        triggers = workflow.get('on', workflow.get(True))
        triggers = {triggers} if isinstance(triggers, str) else set(triggers or ())
        allowed = triggers & {'pull_request', 'push'}
        if not allowed:
            raise Refusal(1, 'FAST_TRACK_TEST_CI')
        jobs = workflow.get('jobs')
        if not isinstance(jobs, dict):
            raise Refusal(1, 'FAST_TRACK_TEST_CI')
        active = []
        proven = {'runs': set(), 'jobs': set()}
        reason = ''
        for key, job in jobs.items():
            if not isinstance(job, dict):
                continue
            # Условие job может быть динамическим: его истинность не угадывается,
            # а подтверждается исполнением (И9). Литерально ложное — исключено.
            if job_condition_false(job.get('if', True)):
                continue
            # continue-on-error на job/шаге допускается только отсутствующим или
            # явно ложным: подавленный провал успехом не свидетельствует (И8).
            if job.get('continue-on-error', False) is not False:
                continue
            run_defaults = workflow.get('defaults')
            job_defaults = job.get('defaults')
            defaults = {}
            for source in (run_defaults, job_defaults):
                if isinstance(source, dict) and isinstance(source.get('run'), dict):
                    defaults.update(source['run'])
            for step in job.get('steps') or []:
                if not isinstance(step, dict):
                    continue
                if step.get('if', True) not in (True, '${{ true }}'):
                    continue
                if step.get('continue-on-error', False) is not False:
                    continue
                if step.get('working-directory', defaults.get('working-directory', '.')) != '.':
                    continue
                if step.get('shell', defaults.get('shell', 'bash')) not in ('bash', 'sh'):
                    continue
                run = (step.get('run') or '').strip()
                if '\n' in run:
                    continue
                if shlex.split(run, comments=True) == argv:
                    active.append((job.get('name', key), step.get('name', 'Run ' + run)))
                    continue
                # Lane-вызов: свидетельство даёт только квалифицированный целый
                # runner установки harness (И7); AST извлекает данные, не чистоту.
                invocation = lane_invocation(run)
                if not invocation:
                    continue
                runner_path, lane = invocation
                # Реальный CI-контекст (259/3, И11–И12): канон установки I и
                # checkout-доказательство лога того же job/run. Квалифицированный
                # контекст ЗАМЕНЯЕТ малый язык контекста; несоответствие канону
                # или недоказанный checkout — именованный отказ.
                qualified, context_reason, context_runs, context_jobs, context_runner = \
                    context_qualification(repo, prefix, head, number, workflow, job, step, key, lane)
                if qualified:
                    proven['runs'].update(context_runs)
                    proven['jobs'].update(context_jobs)
                else:
                    context_runner = None
                    # Эффективный контекст запуска: префикс, defaults, env и
                    # закрытые множества ключей workflow/job/цели (И7–И9).
                    if not qualified_previous_environment(workflow, job, step):
                        reason = reason or context_reason
                        continue
                    if not qualified_effective_context(raw_workflow, workflow, job, step):
                        reason = reason or context_reason
                        continue
                entry = git_out(repo, 'ls-tree', '-z', head, '--', runner_path)
                if not entry.startswith((b'100644 blob ', b'100755 blob ')):
                    continue
                raw = git_out(repo, 'show', head + ':' + runner_path)
                if qualified_reference(raw, repo, head, profile, runner_path, context_runner) is None:
                    continue
                if not lane_matches(raw, lane, normalized):
                    continue
                active.append((job.get('name', key), step.get('name', 'Run ' + run)))
        if not active:
            raise Refusal(1, 'FAST_TRACK_TEST_CI' + (' ' + reason if reason else ''))
    except Refusal:
        raise
    except (KeyError, TypeError, ValueError):
        raise Refusal(1, 'FAST_TRACK_TEST_CI')
    try:
        witness = execution_witness(workflow_path, workflow.get('name'), active,
                                    allowed, head, prefix, checks, proven)
    except Refusal:
        raise Refusal(1, 'FAST_TRACK_TEST_CI')
    if not witness:
        raise Refusal(1, 'FAST_TRACK_TEST_CI')


def execution_witness(workflow_path, workflow_name, active, allowed, head, prefix, checks,
                      proven=None):
    """Связка workflow → run → job → check-run → шаг на том же HEAD.

    Одноимённые job одного run неоднозначны: свидетельство даёт только случай,
    когда ВСЕ они выполнены успешно на том же HEAD. Квалифицированный реальный
    контекст (259/3) сужает свидетельство до ДОКАЗАННЫХ run/job: чужой run или
    job того же имени не присоединяется.
    """
    def complete(row):
        return row.get('status') == 'completed' and row.get('conclusion') == 'success'

    def same_head(row):
        return row.get('head_sha') == head

    def full(data, field):
        rows = data[field]
        if type(data.get('total_count')) is not int or data['total_count'] != len(rows) or len(rows) >= 100:
            raise ValueError('incomplete evidence')
        return rows

    runs = full(api(prefix + '/actions/runs?head_sha=' + head + '&per_page=100'), 'workflow_runs')
    for run in runs:
        if not isinstance(run, dict):
            continue
        # Квалифицированный реальный контекст: свидетельство только из
        # ДОКАЗАННЫХ checkout-ом run (И12) — иной run не присоединяется.
        if proven and proven['runs'] and run.get('id') not in proven['runs']:
            continue
        if run.get('path') != workflow_path or run.get('name') != workflow_name:
            continue
        # Итог всего run не требуется: посторонний красный job не делает
        # нужное свидетельство отрицательным (независимый check_ci_gate обязателен).
        if not same_head(run) or run.get('event') not in allowed or run.get('status') != 'completed':
            continue
        if type(run.get('id')) is not int:
            continue
        jobs = full(api(prefix + '/actions/runs/' + str(run['id']) + '/jobs?per_page=100'), 'jobs')
        # Одноимённый job неоднозначен: свидетельство даёт только случай, когда
        # ВСЕ одноимённые job этого run выполнены успешно на том же HEAD (И9).
        # Посторонний job другого имени (красный, посторонний run) правило не
        # отменяет — успех всего run не требуется.
        run_active = []
        for job_name, step_name in active:
            named = [row for row in jobs
                     if isinstance(row, dict) and row.get('name') == job_name]
            if named and all(same_head(row) and complete(row) for row in named):
                run_active.append((job_name, step_name))
        for job in jobs:
            if not isinstance(job, dict):
                continue
            # Тот же запрет на склейку: job другого run/attempt не источник.
            if proven and proven['jobs'] and (run.get('id'), job.get('id')) not in proven['jobs']:
                continue
            if not same_head(job) or not complete(job):
                continue
            for job_name, step_name in run_active:
                if job.get('name') != job_name:
                    continue
                check_url = job.get('check_run_url')
                check = next((c for c in checks.get('check_runs') or []
                              if isinstance(c, dict)
                              and type(c.get('id')) is int
                              and check_url == prefix + '/check-runs/' + str(c['id'])
                              and c.get('name') == job_name
                              and same_head(c) and complete(c)), None)
                steps = [s for s in job.get('steps') or []
                         if isinstance(s, dict) and s.get('name') == step_name]
                if check and steps and all(complete(s) for s in steps):
                    return True
    return False


# ── Ревью-нога 259 (И2–И6): закоммиченный accept независимого reviewer ──────
# Факт закрытия — не GitHub APPROVED, а ЗАКОММИЧЕННЫЙ вердикт независимого
# reviewer: regular blob на фиксированном H в workflowPaths.verdicts/review,
# байты которого равны рабочему файлу. GitHub reviews остаются только
# отрицательным сигналом: APPROVED сам по себе быстрый маршрут не открывает,
# актуальный CHANGES_REQUESTED — закрывает (И6).
REVIEW_FIELDS = ('роль', 'фаза', 'вызов', 'модель-факт')
REVIEW_ROLE = 'reviewer'
REVIEW_STATES = ('APPROVED', 'CHANGES_REQUESTED', 'DISMISSED', 'COMMENTED', 'PENDING')
REVIEW_DECISION = 'accept'
# Корневая заметка .review/ — не носитель вердикта, но законный хвост и
# законное касание reviewer-коммита: имя задаёт дату и номер (И4/И5).
REVIEW_NOTE = re.compile(r'\.review/[0-9]{4}-[0-9]{2}-[0-9]{2}-[0-9]{2,}\.md')


def allowed_path(repo, path, before, after, directory):
    """Путь вне каталога носителей: только корневая заметка .review/ регулярной blob.

    Оба конца изменения проверяются в своих деревьях: symlink/gitlink в
    истории носителем не являются (И4).
    """
    if path.startswith(directory + '/'):
        return True
    if not REVIEW_NOTE.fullmatch(path):
        return False
    found = False
    for tree in (before, after):
        entry = git_out(repo, 'ls-tree', '-z', tree, '--', path)
        if entry:
            found = True
            if not entry.startswith((b'100644 blob ', b'100755 blob ')):
                return False
    return found


def profile_verdicts_dir(profile):
    """Относительный каталог workflowPaths.verdicts committed-профиля.

    Ключа нет — дефолт 'verdicts'; явное значение, которое не строка, —
    неопределённость, а не молчаливый дефолт.
    """
    paths = profile.get('workflowPaths')
    if not isinstance(paths, dict) or 'verdicts' not in paths:
        return 'verdicts'
    value = paths['verdicts']
    if isinstance(value, dict):
        value = value.get('value')
    if not isinstance(value, str):
        return ''
    return value.rstrip('/')


def verdicts_directory(profile):
    """Каталог носителей вердиктов: относительный, без '.'/'..' (И2)."""
    directory = profile_verdicts_dir(profile)
    if (not directory or directory.startswith('/')
            or any(part in ('', '.', '..') for part in directory.split('/'))):
        raise Refusal(2, 'NOT_DETERMINED: verdicts')
    return directory


def forms_config():
    """Грамматика имён носителей: committed config/done_forms.json установки.

    Источник — репозиторий УСТАНОВКИ (корень scripts/), а не корень проверяемого
    продукта: новая форма имени носителя — изменение конфига, не правка кода.
    """
    process = subprocess.run(['git', '-C', str(SELF_DIR), 'rev-parse', '--show-toplevel'],
                              env=git_env(), capture_output=True)
    if process.returncode:
        raise Refusal(2, 'NOT_DETERMINED: verdicts')
    top = process.stdout.decode('utf-8', 'replace').strip()
    try:
        data = document(git_out(top, 'show', 'HEAD:config/done_forms.json'))
    except (Refusal, ValueError, UnicodeDecodeError):
        raise Refusal(2, 'NOT_DETERMINED: verdicts')
    if not isinstance(data, dict) or not isinstance(data.get('verdicts'), list):
        raise Refusal(2, 'NOT_DETERMINED: verdicts')
    for form in data['verdicts']:
        if (not isinstance(form, dict) or not isinstance(form.get('pattern'), str)
                or not isinstance(form.get('mode'), str)):
            raise Refusal(2, 'NOT_DETERMINED: verdicts')
    return data


def record_fields(text):
    """Поля единственной строки СУД: по одному непустому обязательному полю.

    Обязательные поля берутся из самой записи, а не из каталога носителей и не
    из прозы вне неё; роль строго 'reviewer' — подмена роли именем каталога
    недопустима (И3).
    """
    records = re.findall(r'^СУД: ([^\n]*)$', text, re.M)
    if len(records) != 1:
        raise Refusal(1, 'FAST_TRACK_REVIEW carrier')
    fields = {}
    for field in records[0].split(';'):
        key, separator, value = field.strip().partition('=')
        if separator:
            fields.setdefault(key, []).append(value)
    for key in REVIEW_FIELDS:
        values = fields.get(key, ())
        if len(values) != 1 or not values[0].strip():
            raise Refusal(1, 'FAST_TRACK_REVIEW carrier')
    if fields['роль'][0] != REVIEW_ROLE:
        raise Refusal(1, 'FAST_TRACK_REVIEW carrier')
    return fields


def carrier_coordinate(path, text, forms):
    """Координата круга носителя: имя (config/done_forms.json) плюс строка СУД.

    Числовая пара (поколение, вызов) — единственный порядок носителей (И2):
    ни mtime, ни лексикографический порядок, ни ancestry не решают, кто свежее.
    """
    name = Path(path).name
    version, call, mode = 1, 0, ''
    for form in forms['verdicts']:
        match = re.search(form['pattern'], name)
        if match:
            version_group = form.get('version_group', 0)
            number_group = form.get('number_group', 0)
            try:
                version = int(match.group(version_group)) if version_group else int(form.get('default_version', 1))
                call = int(match.group(number_group)) if number_group else 0
            except (IndexError, ValueError):
                raise Refusal(1, 'FAST_TRACK_REVIEW round')
            mode = form['mode']
            break
        if form.get('reject_on_miss') and re.search(form['reject_on_miss'], name):
            raise Refusal(1, 'FAST_TRACK_REVIEW round')
    if not mode and any(re.search(pattern, name) for pattern in forms.get('reserved', ())):
        raise Refusal(1, 'FAST_TRACK_REVIEW round')
    fields = record_fields(text)
    declared = fields['вызов']
    if len(declared) > 1:
        raise Refusal(1, 'FAST_TRACK_REVIEW round')
    record_call = 0
    if declared:
        token = declared[0].removeprefix('SANKCIJA ').split(' ')[0]
        match = re.fullmatch(r'([1-9][0-9]*)(?:/[1-9][0-9]*)?', token)
        if not match:
            raise Refusal(1, 'FAST_TRACK_REVIEW round')
        record_call = int(match[1])
        if mode == 'explicit' and call != record_call:
            raise Refusal(1, 'FAST_TRACK_REVIEW round')
        if mode == 'legacy' and version != record_call:
            raise Refusal(1, 'FAST_TRACK_REVIEW round')
        if mode == 'plain' and forms.get('plain_call_from_record'):
            version = record_call
    phase = re.findall(r'^реализация v([1-9][0-9]*)(?: |$)', fields['фаза'][0])
    if len(phase) > 1:
        raise Refusal(1, 'FAST_TRACK_REVIEW round')
    if phase:
        if not declared or (mode == 'explicit' and version != int(phase[0])):
            raise Refusal(1, 'FAST_TRACK_REVIEW round')
        version, call = int(phase[0]), record_call
    return (version, call), mode


def verdict_carriers(repo, head, number, directory, forms):
    """Носители вердикта предмета на H: (координата, путь, текст, режим формы).

    Только regular blob, только прямо в review/ и только имя своего предмета;
    рабочий файл обязан быть тем же байтом, что committed blob (И2).
    """
    prefix = directory + '/review/contracts-' + number + '-'
    # Полный список дерева, а не pathspec: magic ':(...)' зависит от
    # GIT_LITERAL_PATHSPECS/GIT_GLOB_PATHSPECS, а ENV не политика (И3) — отбор
    # носителя делает префикс, а не режим разбора pathspec.
    listing = git_out(repo, 'ls-tree', '-r', '-z', head)
    carriers = []
    for entry in listing.split(b'\0'):
        if not entry or b'\t' not in entry:
            continue
        meta, raw_path = entry.split(b'\t', 1)
        path = raw_path.decode('utf-8', 'replace')
        if not path.startswith(prefix) or '/' in path[len(prefix):] or not path.endswith('.md'):
            continue
        if meta.split()[:2] not in ([b'100644', b'blob'], [b'100755', b'blob']):
            raise Refusal(1, 'FAST_TRACK_REVIEW carrier')
        blob = git_out(repo, 'show', head + ':' + path)
        work = Path(repo) / path
        if work.is_symlink() or not work.is_file():
            raise Refusal(1, 'FAST_TRACK_REVIEW dirty')
        try:
            same = work.read_bytes() == blob
        except OSError:
            raise Refusal(2, 'NOT_DETERMINED: verdict')
        if not same:
            raise Refusal(1, 'FAST_TRACK_REVIEW dirty')
        text = blob.decode('utf-8', 'replace').replace('\r\n', '\n')
        coordinate, mode = carrier_coordinate(path, text, forms)
        carriers.append((coordinate, path, text, mode))
    return carriers


def reviewer_commits(repo, base, head, directory):
    """Коммиты reviewer в B..H: только носители и корневые заметки .review/ (И5).

    Автор кода не может быть автором засчитываемого вердикта; тип файла в
    обоих деревьях проверяется: symlink/gitlink в истории — не носитель.
    """
    for item in git_out(repo, 'rev-list', base + '..' + head).decode('utf-8', 'replace').splitlines():
        if git_out(repo, 'show', '-s', '--format=%an', item).decode('utf-8', 'replace').strip() != REVIEW_ROLE:
            continue
        touched = git_out(repo, 'diff-tree', '--root', '-m', '--no-commit-id', '--no-renames',
                          '--name-only', '-r', '-z', item).split(b'\0')
        parents = git_out(repo, 'show', '-s', '--format=%P', item).decode('utf-8', 'replace').split()
        for parent in parents:
            for raw in touched:
                if not raw:
                    continue
                name = raw.decode('utf-8', 'replace')
                if not allowed_path(repo, name, parent, item, directory):
                    raise Refusal(1, 'FAST_TRACK_REVIEW identity')


def reviewer_accept(repo, base, head, number, directory, forms, detail=None, prefix=None):
    """Committed accept независимого reviewer, связанный с тем же H (И2–И5).

    OBJECT разрешается в локальный commit не старше H; хвост OBJECT..H судится
    sync-ногой 264: линейные шаги меняют только учётные пути, merge — только
    канонический sync (граница каталога носителей — '/', не сходный префикс;
    оба конца rename/delete участвуют). Своего носителя на H нет — допускается
    post-merge носитель на M, подтверждённый опубликованной reviewer-веткой S
    (И2/И5).
    """
    carriers = verdict_carriers(repo, head, number, directory, forms)
    if not carriers:
        merged_accept(repo, base, head, number, directory, forms, detail, prefix)
        return
    coordinates = [carrier[0] for carrier in carriers]
    if len(set(coordinates)) != len(coordinates):
        raise Refusal(1, 'FAST_TRACK_REVIEW round')
    if len(carriers) > 1 and any(not carrier[3] for carrier in carriers):
        raise Refusal(1, 'FAST_TRACK_REVIEW round')
    _, path, text, _ = sorted(carriers, reverse=True)[0]
    if text.split('\n')[0] != REVIEW_DECISION:
        raise Refusal(1, 'FAST_TRACK_REVIEW decision')
    # Считаются строки поля, а не совпадения грамматики их значений: повтор
    # OBJECT= с любым значением, пустое значение и хвостовая проза — отказ (И3).
    objects = re.findall(r'^OBJECT=(.*)$', text, re.M)
    if len(objects) != 1 or not re.fullmatch(r'[0-9a-f]{40}', objects[0]):
        raise Refusal(1, 'FAST_TRACK_REVIEW object')
    obj = objects[0]
    # Нечитаемый объект — неопределённость; не-предок H — определённый отказ.
    git_out(repo, 'cat-file', '-e', obj + '^{commit}')
    if obj not in git_out(repo, 'rev-list', head).decode('utf-8', 'replace').splitlines():
        raise Refusal(1, 'FAST_TRACK_REVIEW object')
    try:
        sync_tail(repo, base, obj, head, directory)
    except Refusal as refusal:
        if refusal.reason != 'FAST_TRACK_REVIEW tail':
            raise
        decision = object_transfer(repo, head, path, obj)
        if not decision:
            raise
        emit(sys.stderr, 'done: OBJECT reviewer %s перенесён %s → %s решением владельца %s\n'
             % (path, obj, head, decision))
    commit = git_out(repo, 'log', '-1', '--format=%H', head, '--', path).decode('utf-8', 'replace').strip()
    if not commit:
        raise Refusal(2, 'NOT_DETERMINED: verdict')
    if git_out(repo, 'show', '-s', '--format=%an', commit).decode('utf-8', 'replace').strip() != REVIEW_ROLE:
        raise Refusal(1, 'FAST_TRACK_REVIEW identity')
    # Автор кода не может быть автором засчитываемого вердикта (И5).
    reviewer_commits(repo, base, head, directory)


# ── Нога sync-main после accept (264): прямая нога O..H ──────────────────────
# Хвост между объектом accept-вердикта (O) и HEAD (H) судится не «сетью
# изменений», а first-parent цепочкой от H к O. Линейный шаг меняет только
# учётные пути (каталог носителей вердиктов и корневая заметка .review/);
# merge — ровно двухродительский sync: P — предыдущий first-parent, Q — предок
# либо сам B (base.sha подтверждённого main PR), а дерево merge обязано совпасть
# с каноническим результатом git merge-tree --write-tree P Q. Наличие Q в
# позднем M через H доказательством происхождения main не является.
#
# Replay идёт в одноразовой собственной .git: объекты продукта читаются через
# alternates, новые пишутся в собственную object DB — refs, index, config,
# worktree и object DB продукта не меняются. Сырой вывод merge-tree наружу не
# выходит: наружу — только прежний whitelist 259 (И3/И4).
def canonical_merge_tree(repo, first, second):
    """Дерево канонического merge P,Q: replay в одноразовой собственной .git.

    None — конфликт (определённый отказ rc1); строка дерева — канонический
    результат; недоступный инструмент или нечитаемый объект — неопределённость
    rc2. Никакие merge-driver и внешняя конфигурация не наследуются.
    """
    with tempfile.TemporaryDirectory(prefix='fast-track-sync-') as scratch:
        env = git_env()
        init = subprocess.run(['git', 'init', '--bare', '-q', scratch], env=env,
                              capture_output=True)
        if init.returncode:
            raise Refusal(2, 'NOT_DETERMINED: git')
        objects = git_out(repo, 'rev-parse', '--git-path', 'objects').decode('utf-8', 'replace').strip()
        if not objects:
            raise Refusal(2, 'NOT_DETERMINED: git')
        try:
            alternates = Path(scratch) / 'objects' / 'info' / 'alternates'
            alternates.write_text(str((Path(repo) / objects).resolve()) + '\n')
        except OSError:
            raise Refusal(2, 'NOT_DETERMINED: git')
        result = subprocess.run(['git', '-C', scratch, '-c', 'core.hooksPath=/dev/null',
                                 'merge-tree', '--write-tree', first, second],
                                env=env, capture_output=True)
        if result.returncode not in (0, 1):
            raise Refusal(2, 'NOT_DETERMINED: git')
        if result.returncode:
            return None
        tree = result.stdout.split(b'\n', 1)[0].decode('utf-8', 'replace').strip()
        if not re.fullmatch(r'[0-9a-f]{40}', tree):
            raise Refusal(2, 'NOT_DETERMINED: git')
        return tree


def sync_tail(repo, base, obj, head, directory):
    """Прямая нога O..H: first-parent цепочка от H к O (264, И2–И3).

    Каждый шаг цепочки проверяется отдельно, а не итоговой дельтой: линейный
    шаг меняет только учётные пути, merge — только канонический sync с Q ≤ B и
    полным равенством дерева результату Git. Прежняя линейная verdict-only
    семантика 259 сохранена: merge в цепочке нет — хвост судится прежней
    дельтой O..H; merge есть — replay обязателен даже при прежнем успехе
    (merge может стереть все main-only изменения и выглядеть verdict-only).
    """
    changed = git_out(repo, 'diff', '--no-renames', '--ignore-submodules=none',
                      '--name-only', '-z', obj, head).split(b'\0')
    tail_failed = any(not allowed_path(repo, raw.decode('utf-8', 'replace'), obj, head, directory)
                      for raw in changed if raw)
    merges = git_out(repo, 'rev-list', '--first-parent', '--min-parents=2',
                     obj + '..' + head).decode('utf-8', 'replace').split()
    if not tail_failed and not merges:
        return
    current, merged, ancestors = head, False, None
    while current != obj:
        parents = git_out(repo, 'show', '-s', '--format=%P', current).decode('utf-8', 'replace').split()
        if not parents:
            # O вне first-parent цепочки H — определённый отказ, не отсутствие факта.
            raise Refusal(1, 'FAST_TRACK_REVIEW tail')
        if len(parents) == 1:
            paths = git_out(repo, 'diff', '--no-renames', '--ignore-submodules=none',
                            '--name-only', '-z', parents[0], current).split(b'\0')
            if any(not allowed_path(repo, raw.decode('utf-8', 'replace'), parents[0], current, directory)
                   for raw in paths if raw):
                raise Refusal(1, 'FAST_TRACK_REVIEW tail')
            current = parents[0]
            continue
        merged = True
        if len(parents) != 2:
            raise Refusal(1, 'FAST_TRACK_REVIEW tail')
        first, second = parents[0], parents[1]
        if ancestors is None:
            ancestors = git_out(repo, 'rev-list', base).decode('utf-8', 'replace').splitlines()
        if second not in ancestors:
            raise Refusal(1, 'FAST_TRACK_REVIEW tail')
        # Автор sync не reviewer: носитель вердикта остаётся независимым (И5).
        if git_out(repo, 'show', '-s', '--format=%an', current).decode('utf-8', 'replace').strip() == REVIEW_ROLE:
            raise Refusal(1, 'FAST_TRACK_REVIEW tail')
        tree = canonical_merge_tree(repo, first, second)
        if tree is None:
            # Конфликт канонического merge — конфликтное разрешение не принимается.
            raise Refusal(1, 'FAST_TRACK_REVIEW tail')
        actual = git_out(repo, 'rev-parse', current + '^{tree}').decode('utf-8', 'replace').strip()
        if tree != actual:
            raise Refusal(1, 'FAST_TRACK_REVIEW tail')
        current = first
    if not merged:
        raise Refusal(1, 'FAST_TRACK_REVIEW tail')


def git_ref(prefix, branch):
    """Публикация ветки: ref/type/sha из GitHub git/ref/heads (И5).

    Нечитаемая публикация — неопределённость (rc2); ответ без ожидаемых
    полей — обычный отказ этой ветки, а не источник вердикта.
    """
    argv = ['curl', '-fsS', '--max-time', '20', '-H', 'Accept: application/vnd.github+json']
    token = os.environ.get('GITHUB_TOKEN') or os.environ.get('GH_TOKEN')
    if token:
        argv += ['-H', 'Authorization: Bearer ' + token]
    argv.append(prefix + '/git/ref/heads/' + branch)
    process = subprocess.run(argv, capture_output=True)
    if process.returncode:
        raise Refusal(2, 'NOT_DETERMINED: verdict')
    try:
        return document(process.stdout)
    except (ValueError, UnicodeDecodeError):
        raise Refusal(2, 'NOT_DETERMINED: verdict')


def published_reviewers(repo, number, prefix):
    """Опубликованные reviewer-ветки предмета: подтверждённые tips (И5).

    Ветка без опубликованного ref, с иным типом объекта или с расхождением
    sha источником не является. Достаточен один подходящий S — первый ref
    перечисления не отменяет остальные.
    """
    listing = git_out(repo, 'for-each-ref', '--format=%(refname)', 'refs/remotes/origin/wip/')
    pattern = re.compile(r'wip/' + re.escape(number) + r'/reviewer[0-9]*')
    branches = []
    for ref in listing.decode('utf-8', 'replace').splitlines():
        name = ref.removeprefix('refs/remotes/origin/')
        if pattern.fullmatch(name):
            branches.append(name)
    tips = []
    for branch in branches:
        row = git_ref(prefix, branch)
        if not isinstance(row, dict) or row.get('ref') != 'refs/heads/' + branch:
            continue
        target = row.get('object')
        if not isinstance(target, dict) or target.get('type') != 'commit':
            continue
        tip = git_out(repo, 'rev-parse', '--verify',
                      'refs/remotes/origin/' + branch).decode('utf-8', 'replace').strip()
        if target.get('sha') != tip:
            continue
        tips.append(tip)
    return tips


def carrier_accept(repo, base, head, number, directory, forms, main, source, merge):
    """Post-merge носитель: blob на M равен blob того же пути на S (И2/И5).

    Рабочий checkout остаётся H: отсутствующий там файл не материализуется,
    untracked-файл его не заменяет. Последнее изменение носителя на M — строго
    после merge-коммита G; OBJECT ограничен H ≤ O ≤ S.
    """
    prefix = directory + '/review/contracts-' + number + '-'
    listing = git_out(repo, 'ls-tree', '-r', '-z', main)
    carriers = []
    for entry in listing.split(b'\0'):
        if not entry or b'\t' not in entry:
            continue
        meta, raw_path = entry.split(b'\t', 1)
        path = raw_path.decode('utf-8', 'replace')
        if not path.startswith(prefix) or '/' in path[len(prefix):] or not path.endswith('.md'):
            continue
        if meta.split()[:2] not in ([b'100644', b'blob'], [b'100755', b'blob']):
            raise Refusal(1, 'FAST_TRACK_REVIEW carrier')
        blob = git_out(repo, 'show', main + ':' + path)
        text = blob.decode('utf-8', 'replace').replace('\r\n', '\n')
        coordinate, mode = carrier_coordinate(path, text, forms)
        carriers.append((coordinate, path, text, mode))
    if not carriers:
        raise Refusal(1, 'FAST_TRACK_REVIEW missing')
    coordinates = [carrier[0] for carrier in carriers]
    if len(set(coordinates)) != len(coordinates):
        raise Refusal(1, 'FAST_TRACK_REVIEW round')
    if len(carriers) > 1 and any(not carrier[3] for carrier in carriers):
        raise Refusal(1, 'FAST_TRACK_REVIEW round')
    _, path, text, _ = sorted(carriers, reverse=True)[0]
    if text.split('\n')[0] != REVIEW_DECISION:
        raise Refusal(1, 'FAST_TRACK_REVIEW decision')
    objects = re.findall(r'^OBJECT=(.*)$', text, re.M)
    if len(objects) != 1 or not re.fullmatch(r'[0-9a-f]{40}', objects[0]):
        raise Refusal(1, 'FAST_TRACK_REVIEW object')
    obj = objects[0]
    git_out(repo, 'cat-file', '-e', obj + '^{commit}')
    if obj not in git_out(repo, 'rev-list', source).decode('utf-8', 'replace').splitlines():
        raise Refusal(1, 'FAST_TRACK_REVIEW object')
    if head not in git_out(repo, 'rev-list', obj).decode('utf-8', 'replace').splitlines():
        raise Refusal(1, 'FAST_TRACK_REVIEW object')
    changed = git_out(repo, 'diff', '--no-renames', '--ignore-submodules=none',
                      '--name-only', '-z', head, obj).split(b'\0')
    if any(not allowed_path(repo, raw.decode('utf-8', 'replace'), head, obj, directory)
           for raw in changed if raw):
        raise Refusal(1, 'FAST_TRACK_REVIEW tail')
    changed = git_out(repo, 'diff', '--no-renames', '--ignore-submodules=none',
                      '--name-only', '-z', obj, source).split(b'\0')
    if any(not allowed_path(repo, raw.decode('utf-8', 'replace'), obj, source, directory)
           for raw in changed if raw):
        raise Refusal(1, 'FAST_TRACK_REVIEW tail')
    main_commit = git_out(repo, 'log', '-1', '--format=%H', main,
                          '--', path).decode('utf-8', 'replace').strip()
    if (not main_commit or main_commit == merge
            or merge not in git_out(repo, 'rev-list', main_commit).decode('utf-8', 'replace').splitlines()):
        raise Refusal(1, 'FAST_TRACK_REVIEW carrier')
    entry = git_out(repo, 'ls-tree', '-z', source, '--', path)
    if not entry.startswith((b'100644 blob ', b'100755 blob ')):
        raise Refusal(1, 'FAST_TRACK_REVIEW carrier')
    if git_out(repo, 'show', main + ':' + path) != git_out(repo, 'show', source + ':' + path):
        raise Refusal(1, 'FAST_TRACK_REVIEW identity')
    commit = git_out(repo, 'log', '-1', '--format=%H', source,
                     '--', path).decode('utf-8', 'replace').strip()
    if not commit:
        raise Refusal(2, 'NOT_DETERMINED: verdict')
    if git_out(repo, 'show', '-s', '--format=%an', commit).decode('utf-8', 'replace').strip() != REVIEW_ROLE:
        raise Refusal(1, 'FAST_TRACK_REVIEW identity')
    reviewer_commits(repo, base, head, directory)


def merged_accept(repo, base, head, number, directory, forms, detail, prefix):
    """Своего носителя на H нет: post-merge носитель M + опубликованная ветка S.

    Порядок: Detail PR подтверждает merged=true и merge_commit_sha=G; требуются
    H ≤ G ≤ M (M = refs/remotes/origin/main). Публикация S подтверждается
    GitHub git/ref/heads/<branch>: ref, type=commit и sha равны remote-tracking
    ref. Отсутствующая/неопубликованная ветка или расхождение — отказ.
    """
    merge = detail.get('merge_commit_sha') if isinstance(detail, dict) else None
    if not isinstance(merge, str) or not re.fullmatch(r'[0-9a-f]{40}', merge):
        raise Refusal(1, 'FAST_TRACK_REVIEW missing')
    if not prefix:
        raise Refusal(1, 'FAST_TRACK_REVIEW missing')
    process = subprocess.run(['git', '-C', str(repo), 'rev-parse', '--verify',
                               '--end-of-options', 'refs/remotes/origin/main^{commit}'],
                              env=git_env(), capture_output=True)
    if process.returncode:
        raise Refusal(2, 'NOT_DETERMINED: verdict')
    main = process.stdout.decode('utf-8', 'replace').strip()
    if not git_ok(repo, 'merge-base', '--is-ancestor', head, merge):
        raise Refusal(1, 'FAST_TRACK_REVIEW object')
    if not git_ok(repo, 'merge-base', '--is-ancestor', merge, main):
        raise Refusal(1, 'FAST_TRACK_REVIEW object')
    for source in published_reviewers(repo, number, prefix):
        try:
            carrier_accept(repo, base, head, number, directory, forms, main, source, merge)
        except Refusal as error:
            if error.rc != 1:
                raise
            continue
        return
    raise Refusal(1, 'FAST_TRACK_REVIEW identity')


def github_reviews_signal(prefix, number):
    """GitHub reviews — только отрицательный сигнал (И6).

    Недоступный endpoint и пустой список accept не запрещают; неполный или
    невалидный ответ — неопределённость (rc2), а не разрешение. Решающее
    состояние — последнее решающее состояние каждого login по уникальному
    целочисленному id; COMMENTED/PENDING решающее состояние не меняют,
    DISMISSED снимает прежнее.
    """
    argv = ['curl', '-fsS', '--max-time', '20', '-H', 'Accept: application/vnd.github+json']
    token = os.environ.get('GITHUB_TOKEN') or os.environ.get('GH_TOKEN')
    if token:
        argv += ['-H', 'Authorization: Bearer ' + token]
    argv.append(prefix + '/pulls/' + str(number) + '/reviews?per_page=100')
    process = subprocess.run(argv, capture_output=True)
    if process.returncode:
        return
    try:
        rows = document(process.stdout)
    except (ValueError, UnicodeDecodeError):
        raise Refusal(2, 'NOT_DETERMINED: reviews')
    if not isinstance(rows, list) or len(rows) >= 100:
        raise Refusal(2, 'NOT_DETERMINED: reviews')
    latest, ids = {}, set()
    try:
        for row in sorted(rows, key=lambda item: item['id']):
            if (type(row['id']) is not int or row['id'] in ids
                    or row['state'] not in REVIEW_STATES):
                raise ValueError()
            ids.add(row['id'])
            user = row['user']['login']
            if not isinstance(user, str) or not user:
                raise ValueError()
            if row['state'] not in ('COMMENTED', 'PENDING'):
                latest[user] = row['state']
    except (KeyError, TypeError, ValueError):
        raise Refusal(2, 'NOT_DETERMINED: reviews')
    if 'CHANGES_REQUESTED' in latest.values():
        raise Refusal(1, 'FAST_TRACK_REVIEW changes')


# ── Закрытие по быстрому маршруту (И5) ──────────────────────────────────────
def fast_done(repo, card_rel, reason):
    """Полный быстрый done: факты ДО единственного тега."""
    head = resolve(repo, 'HEAD', 'head')
    text = read_card(repo, head, card_rel)
    work = git_out(repo, 'hash-object', '--', card_rel).decode('utf-8', 'replace').strip()
    committed = git_out(repo, 'rev-parse', head + ':' + card_rel).decode('utf-8', 'replace').strip()
    if work != committed:
        raise Refusal(1, 'FAST_TRACK_CARD')
    if class_conflict(text) and class_is_fast(text):
        raise Refusal(1, 'FAST_TRACK_CLASS')
    if not class_is_fast(text):
        raise Refusal(1, 'FAST_TRACK_NOT_FAST')
    if not reason.strip():
        raise Refusal(1, 'FAST_TRACK_CARD')
    card_form(text)
    number = re.fullmatch(r'([0-9]{3})-[^/]+\.md', Path(card_rel).name)
    if not number:
        raise Refusal(1, 'FAST_TRACK_CARD')
    tag = 'done/contracts/' + number.group(1) + '/1'
    if git_ok(repo, 'rev-parse', '--verify', 'refs/tags/' + tag):
        raise Refusal(1, 'FAST_TRACK_TAG_EXISTS')
    profile = read_profile(repo, head, 'head')
    prefix, name = api_base(profile)
    pulls = api(prefix + '/commits/' + head + '/pulls')
    if not isinstance(pulls, list):
        raise Refusal(1, 'FAST_TRACK_PR')

    def eligible(entry, detailed=False):
        if not isinstance(entry, dict):
            return False
        merged = entry.get('merged') is True if detailed else bool(entry.get('merged_at'))
        head_side = entry.get('head') if isinstance(entry.get('head'), dict) else {}
        base_side = entry.get('base') if isinstance(entry.get('base'), dict) else {}
        head_repo = head_side.get('repo') if isinstance(head_side.get('repo'), dict) else {}
        base_repo = base_side.get('repo') if isinstance(base_side.get('repo'), dict) else {}
        return (merged
                and head_side.get('sha') == head
                and base_side.get('ref') == 'main'
                and head_repo.get('full_name') == name
                and base_repo.get('full_name') == name)

    merged = [x for x in pulls if eligible(x)]
    if len(merged) != 1:
        raise Refusal(1, 'FAST_TRACK_PR')
    pull = merged[0]
    fresh = api(prefix + '/pulls/' + str(pull['number']))
    if (not eligible(fresh, detailed=True)
            or fresh.get('number') != pull.get('number')
            or fresh.get('base', {}).get('sha') != pull.get('base', {}).get('sha')):
        raise Refusal(1, 'FAST_TRACK_PR')
    base = fresh['base']['sha']
    try:
        scope(repo, base, head)
    except Refusal as error:
        if error.rc == 2:
            raise
        raise Refusal(1, 'FAST_TRACK_SCOPE ' + error.reason)
    if not git_ok(repo, 'merge-base', '--is-ancestor', head, 'refs/remotes/origin/main'):
        raise Refusal(1, 'FAST_TRACK_PR')
    checks = api(prefix + '/commits/' + head + '/check-runs?per_page=100')
    if not isinstance(checks, dict) or not checks.get('check_runs'):
        raise Refusal(1, 'FAST_TRACK_CI')
    required_test(repo, base, head, text, profile, checks, prefix, pull['number'])
    gate = subprocess.run(['bash', str(SELF_DIR / 'check_ci_gate.sh'), str(repo), head],
                          env=git_env(), capture_output=True)
    if gate.returncode:
        raise Refusal(1, 'FAST_TRACK_CI')
    checks = api(prefix + '/commits/' + head + '/check-runs?per_page=100')
    if (not isinstance(checks, dict) or not checks.get('check_runs')
            or any(row.get('head_sha') != head for row in checks['check_runs'])):
        raise Refusal(1, 'FAST_TRACK_CI')
    reviewer_accept(repo, base, head, number.group(1),
                    verdicts_directory(profile), forms_config(), fresh, prefix)
    github_reviews_signal(prefix, pull['number'])
    created = subprocess.run(
        ['git', '-c', 'user.name=Fixture', '-c', 'user.email=fixture@local',
         'tag', '-a', tag, '-m', reason, head], cwd=str(repo), env=git_env(),
        capture_output=True)
    if created.returncode:
        raise Refusal(1, 'FAST_TRACK_TAG')
    return 'v1'


# ── CLI ──────────────────────────────────────────────────────────────────────
def usage():
    emit(sys.stderr,
         'NOT_IMPLEMENTED: lib_fast_track.py <scope|classify|card-path|subject-admit|'
         'spawn-admit|admit|done> --repo R [--base B] [--head H] [--card P] '
         '[--number NNN] [--manifest F] [--reason S] [--klass K] '
         '[--main-repo R] [--object O]\n')
    return 2


def options(argv):
    result = {}
    index = 0
    while index < len(argv):
        key = argv[index]
        if key.startswith('--'):
            if index + 1 >= len(argv):
                raise ValueError(key)
            result[key[2:]] = argv[index + 1]
            index += 2
        else:
            raise ValueError(key)
    return result


def main(argv):
    if not argv:
        return usage()
    command, rest = argv[0], argv[1:]
    try:
        args = options(rest)
    except ValueError:
        return usage()
    repo = args.get('repo')
    if not repo:
        return usage()
    # Доверенная установка и её коммит I закрепляются ДО чтения кандидата:
    # HEAD установки может сдвинуться между чтениями, а I обязан быть один и
    # тем же для всей базы (R-4). Неразрешимая установка здесь не фатальна:
    # прежний отказ rc2 возникает там же, где база читается по-настоящему.
    # Проба установки стоит ВНУТРИ общего try: недоступный git (OSError) —
    # тот же отказ rc2 NOT_DETERMINED: input, что и у прежней двери, без
    # трассировки и без абсолютных путей наружу (И8); собственный отказ
    # установки (Refusal) остаётся локальным, как было.
    try:
        try:
            installation()
        except Refusal:
            pass
        if command == 'scope':
            scope(repo, args.get('base'), args.get('head'))
            emit(sys.stdout, 'FAST_TRACK_SCOPE 0\n')
            return 0
        if command == 'classify':
            head = resolve(repo, 'HEAD', 'head')
            text = read_card(repo, head, args.get('card'))
            if class_conflict(text) and class_is_fast(text):
                raise Refusal(1, 'FAST_TRACK_CLASS')
            emit(sys.stdout, 'fast\n' if class_is_fast(text) else 'not-fast\n')
            return 0
        if command == 'card-path':
            head = args.get('head') or resolve(repo, 'HEAD', 'head')
            card = find_card(repo, head, args.get('number'))
            if not card:
                raise Refusal(1, 'FAST_TRACK_CARD')
            emit(sys.stdout, card + '\n')
            return 0
        if command == 'subject-admit':
            head = args.get('head') or resolve(repo, 'HEAD', 'head')
            klass = args.get('klass')
            if klass is not None and klass not in ('rabochij', 'sudja'):
                # Неизвестный класс — fail-closed rc2: судью не выбирает.
                raise Refusal(2, 'NOT_DETERMINED: input')
            if klass == 'sudja':
                main_repo = args.get('main-repo')
                obj = args.get('object')
                # 268: merged-нога судьи применима ТОЛЬКО к опубликованной main
                # доверенной двери (T = refs/remotes/origin/main) и только при
                # предъявленном OBJECT. Без T восстановить M/B не из чего, а
                # OBJECT без H судьёй не является: тогда действует ПРЕЖНЯЯ нога
                # (карточка рабочего, база --base) — как до 268. Прочие
                # обязательства прежних контрактов сохранены.
                if main_repo and obj and commit_of(main_repo, 'refs/remotes/origin/main'):
                    emit(sys.stdout, judge_admit(repo, main_repo, head, obj,
                                                args.get('number')) + '\n')
                    return 0
            # Прежняя нога: рабочий (klass=rabochij), судья без опубликованной
            # main, вызов без класса.
            emit(sys.stdout, legacy_admit(repo, head, args.get('base'),
                                          args.get('number')) + '\n')
            return 0
        if command == 'spawn-admit':
            emit(sys.stdout, spawn_admit(repo, args.get('manifest'), args.get('number')) + '\n')
            return 0
        if command == 'admit':
            head = args.get('head') or resolve(repo, 'HEAD', 'head')
            card = args.get('card')
            if not card:
                card = find_card(repo, head, args.get('number'))
            if not card:
                emit(sys.stdout, 'NOT_FAST\n')
                return 0
            verdict = admit(repo, card, args.get('base'), head)
            emit(sys.stdout, verdict + '\n')
            return 0
        if command == 'done':
            emit(sys.stdout, fast_done(repo, args.get('card'), args.get('reason') or '') + '\n')
            return 0
    except Refusal as error:
        if error.reason:
            emit(sys.stderr, error.reason + '\n')
        return error.rc
    except (KeyError, TypeError, ValueError, UnicodeDecodeError):
        emit(sys.stderr, 'NOT_DETERMINED: input\n')
        return 2
    except OSError:
        emit(sys.stderr, 'NOT_DETERMINED: input\n')
        return 2
    except Exception:
        # Непредвиденный сбой — fail-closed И БЕЗ трассировки: трассировка
        # напечатала бы абсолютные пути (И8 — наружу только whitelist исхода).
        emit(sys.stderr, 'NOT_DETERMINED: input\n')
        return 2
    return usage()


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
