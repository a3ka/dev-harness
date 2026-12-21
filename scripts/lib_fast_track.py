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
    перекрывающий импорт, и PYTHONPATH/PYTHONHOME в env workflow/job/шага —
    тоже непроверенный изменяемый импорт, runner не регистрируется;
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
    заметки .review/ регулярной blob.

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
# Теневой импорт runner-а (И7): каталог runner-а стоит первым в sys.path[0]
# запуска, поэтому одноимённый файл в нём перехватывает импорт ДО main().
# Ни такой файл, ни env job/шага/workflow (PYTHONPATH/PYTHONHOME) не совпадают
# с проверенными байтами на I: непроверенный изменяемый импорт исключает
# регистрацию runner-а (И7).
IMPORT_HOOKS = frozenset(('sitecustomize', 'usercustomize'))
IMPORT_ENV = ('PYTHONPATH', 'PYTHONHOME')
# Импортное окружение своей области (И7): любой PYTHON* кроме PYTHONPATH/
# PYTHONHOME (их отсекает прежний предикат), LD_PRELOAD и PATH меняют путь
# импорта или загрузку модулей runner-а.
IMPORT_SCOPE_ENV = ('LD_PRELOAD', 'PATH')
# Каналы, которыми шаг меняет окружение ПОСЛЕДУЮЩИХ шагов того же job:
# GITHUB_ENV/GITHUB_PATH применяются GitHub к следующим шагам, PYTHON* и
# LD_PRELOAD меняют интерпретатор, sitecustomize/usercustomize/.pth — импорт.
IMPORT_CHANNELS = (
    re.compile(r'\bGITHUB_ENV\b'),
    re.compile(r'\bGITHUB_PATH\b'),
    re.compile(r'\bPYTHON[A-Z0-9_]*\b'),
    re.compile(r'\bLD_PRELOAD\b'),
    re.compile(r'\bsitecustomize\b'),
    re.compile(r'\busercustomize\b'),
    re.compile(r'\.pth\b'),
)
# Файлы, в которые шаг дописывает переменные для следующих шагов job.
STEP_ENV_FILES = ('$GITHUB_OUTPUT', '${GITHUB_OUTPUT}', '$GITHUB_STATE', '${GITHUB_STATE}')
# Символы expansions и операторов: в разбираемом literal их быть не должно.
SHELL_OPERATORS = '$`;|&<>()'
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


def qualified_environment(workflow, job, step):
    """env workflow/job/шага не может менять источник импорта runner-а.

    PYTHONPATH/PYTHONHOME переопределяют путь импорта; значение не важно —
    важно само наличие переменной в своей области (workflow, job, шаг).
    """
    for source in (workflow, job, step):
        env = source.get('env', {})
        if not isinstance(env, dict) or any(key in env for key in IMPORT_ENV):
            return False
    return True


def qualified_scope_environment(workflow, job, step):
    """Импортное окружение своей области исключает квалификацию runner-а (И7).

    Ключ PYTHON* меняет интерпретатор, LD_PRELOAD — загрузку библиотек, PATH —
    разрешение исполняемых файлов; значение не важно — важно само наличие ключа
    в своей области (workflow, job, целевой шаг). PYTHONPATH/PYTHONHOME
    отсекает прежний предикат: дублирующая охрана скрыла бы его адресные стабы.
    """
    for source in (workflow, job, step):
        env = source.get('env', {})
        if not isinstance(env, dict):
            return False
        for key in env:
            if not isinstance(key, str):
                return False
            if key.startswith('PYTHON') and key not in IMPORT_ENV:
                return False
            if key in IMPORT_SCOPE_ENV:
                return False
    return True


def literal_run(body):
    """True — тело run-шага не меняет окружение последующих шагов job.

    Разбирается только literal echo/printf без expansions и операторов либо
    неиспользуемый append в GITHUB_OUTPUT/GITHUB_STATE. Канал, меняющий
    окружение (GITHUB_ENV/GITHUB_PATH, PYTHON*, LD_PRELOAD, sitecustomize,
    usercustomize, .pth), и любое неразобранное тело квалификацию исключают.
    """
    if not isinstance(body, str) or not body.strip():
        return False
    for pattern in IMPORT_CHANNELS:
        if pattern.search(body):
            return False
    try:
        lexer = shlex.shlex(body, posix=True, punctuation_chars=';&|<>()')
        lexer.whitespace_split = True
        tokens = list(lexer)
    except ValueError:
        return False
    if len(tokens) == 4 and tokens[0] == 'echo' and tokens[2] == '>>':
        if tokens[3] in STEP_ENV_FILES:
            return '$' not in tokens[1] and '`' not in tokens[1]
    if (tokens and tokens[0] in ('echo', 'printf') and '\n' not in body and '\r' not in body
            and all(not any(char in word for char in SHELL_OPERATORS) for word in tokens[1:])):
        return True
    return False


def qualified_previous_environment(workflow, job, step):
    """Предыдущие шаги того же job не наследуются целевым шагом (И7).

    GitHub Actions применяет GITHUB_ENV/GITHUB_PATH к последующим шагам того
    же job, поэтому шаг перед целевым может подменить путь импорта runner-а.
    Учитывается только префикс run-шагов того же job до целевого: чужой job,
    последующие шаги и локальное env шага окружение не наследуют.
    """
    steps = job.get('steps')
    if not isinstance(steps, list):
        return False
    for previous in steps:
        if previous is step:
            return True
        if not isinstance(previous, dict):
            return False
        if 'run' in previous and not literal_run(previous['run']):
            return False
    return False


def qualified_manifest():
    """Записи доверенной базы: manifest.json версии 1 на коммите I установки."""
    try:
        data = document(installation_blob(QUALIFIED_MANIFEST))
    except (ValueError, UnicodeDecodeError):
        raise Refusal(2, 'NOT_DETERMINED: runner')
    if not isinstance(data, dict) or data.get('version') != 1:
        raise Refusal(2, 'NOT_DETERMINED: runner')
    runners = data.get('runners')
    if not isinstance(runners, list):
        raise Refusal(2, 'NOT_DETERMINED: runner')
    return runners


def qualified_reference(candidate, repo, head, profile, path):
    """Эталон доверенной базы для байтов кандидата; None — версия не квалифицирована.

    Ключ repo/profile/path сравнивается литерально; совпавшие байты источника
    и закреплённых зависимостей — единственное основание допуска. Нечитаемый
    эталон или зависимость — rc2 NOT_DETERMINED; несовпадение байтов,
    неподтверждённая зависимость, неизвестная версия или теневой импорт
    (файл каталога runner-а в дереве H перекрывает модуль) — отказ rc1.
    """
    runners = qualified_manifest()
    git_section = profile.get('git') if isinstance(profile, dict) else None
    remote = git_section.get('canonicalRemote') if isinstance(git_section, dict) else None
    if not isinstance(remote, str) or not remote:
        return None
    for entry in runners:
        if not isinstance(entry, dict):
            continue
        if entry.get('path') != path or entry.get('profile') != PROFILE_NAME:
            continue
        if entry.get('canonicalRemote') != remote:
            continue
        source = entry.get('source')
        dependencies = entry.get('dependencies', [])
        if not source_name(source) or not isinstance(dependencies, list):
            continue
        reference = installation_blob(QUALIFIED_DIR + '/' + source)
        if reference != candidate:
            continue
        # Теневой импорт: файл каталога runner-а в дереве H перехватывает
        # импорт раньше main() — непроверенный изменяемый импорт (И7).
        if shadowed_import(repo, head, path, candidate):
            return None
        confirmed = True
        for dependency in dependencies:
            if not isinstance(dependency, dict):
                confirmed = False
                break
            path_in_repo = dependency.get('path')
            source_in_base = dependency.get('source')
            if not relative_path(path_in_repo) or not source_name(source_in_base):
                confirmed = False
                break
            content = installation_blob(QUALIFIED_DIR + '/' + source_in_base)
            tree = git_out(repo, 'ls-tree', '-z', head, '--', path_in_repo)
            if not tree.startswith((b'100644 blob ', b'100755 blob ')):
                confirmed = False
                break
            if git_out(repo, 'show', head + ':' + path_in_repo) != content:
                confirmed = False
                break
        if confirmed:
            return reference
    return None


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


def required_test(repo, base, head, text, profile, checks, prefix):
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
        workflow = yaml.safe_load(git_out(repo, 'show', head + ':' + workflow_path))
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
                # env своей области меняет путь импорта runner-а: значение
                # PYTHONPATH/PYTHONHOME не важно, важно само наличие (И7).
                if not qualified_environment(workflow, job, step):
                    continue
                # Прочие импортные ключи своей области и окружение, оставленное
                # предыдущими шагами того же job, также исключают runner-а (И7).
                if not qualified_scope_environment(workflow, job, step):
                    continue
                if not qualified_previous_environment(workflow, job, step):
                    continue
                runner_path, lane = invocation
                entry = git_out(repo, 'ls-tree', '-z', head, '--', runner_path)
                if not entry.startswith((b'100644 blob ', b'100755 blob ')):
                    continue
                raw = git_out(repo, 'show', head + ':' + runner_path)
                if qualified_reference(raw, repo, head, profile, runner_path) is None:
                    continue
                if not lane_matches(raw, lane, normalized):
                    continue
                active.append((job.get('name', key), step.get('name', 'Run ' + run)))
        if not active:
            raise Refusal(1, 'FAST_TRACK_TEST_CI')
    except Refusal:
        raise
    except (KeyError, TypeError, ValueError):
        raise Refusal(1, 'FAST_TRACK_TEST_CI')
    try:
        witness = execution_witness(workflow_path, workflow.get('name'), active,
                                    allowed, head, prefix, checks)
    except Refusal:
        raise Refusal(1, 'FAST_TRACK_TEST_CI')
    if not witness:
        raise Refusal(1, 'FAST_TRACK_TEST_CI')


def execution_witness(workflow_path, workflow_name, active, allowed, head, prefix, checks):
    """Связка workflow → run → job → check-run → шаг на том же HEAD.

    Одноимённые job одного run неоднозначны: свидетельство даёт только случай,
    когда ВСЕ они выполнены успешно на том же HEAD.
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

    OBJECT разрешается в локальный commit не старше H; итоговая дельта OBJECT..H
    обязана лежать целиком в workflowPaths.verdicts (граница каталога — '/',
    не сходный префикс): оба конца rename/delete участвуют. Своего носителя на
    H нет — допускается post-merge носитель на M, подтверждённый опубликованной
    reviewer-веткой S (И2/И5).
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
    changed = git_out(repo, 'diff', '--no-renames', '--ignore-submodules=none',
                      '--name-only', '-z', obj, head).split(b'\0')
    if any(not allowed_path(repo, raw.decode('utf-8', 'replace'), obj, head, directory)
           for raw in changed if raw):
        raise Refusal(1, 'FAST_TRACK_REVIEW tail')
    commit = git_out(repo, 'log', '-1', '--format=%H', head, '--', path).decode('utf-8', 'replace').strip()
    if not commit:
        raise Refusal(2, 'NOT_DETERMINED: verdict')
    if git_out(repo, 'show', '-s', '--format=%an', commit).decode('utf-8', 'replace').strip() != REVIEW_ROLE:
        raise Refusal(1, 'FAST_TRACK_REVIEW identity')
    # Автор кода не может быть автором засчитываемого вердикта (И5).
    reviewer_commits(repo, base, head, directory)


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
    required_test(repo, base, head, text, profile, checks, prefix)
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
         '[--number NNN] [--manifest F] [--reason S]\n')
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
    try:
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
            cards = fast_cards(repo, head, args.get('number'))
            if not cards:
                emit(sys.stdout, 'NOT_FAST\n')
                return 0
            if len(cards) > 1:
                raise Refusal(1, 'FAST_TRACK_CARD')
            emit(sys.stdout, admit(repo, cards[0], args.get('base'), head) + '\n')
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
