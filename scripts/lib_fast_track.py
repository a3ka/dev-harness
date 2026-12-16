#!/usr/bin/env python3
# НЕ БАРЬЕР: общий модуль FAST-TRACK 258 (контракт 258, И1–И5, И9, И10) — соседний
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
    на точном HEAD, независимый APPROVED того же PR/HEAD, аннотированный тег;
  * нога R-1018 (И10б): добавленный/изменённый блоб теста из committed поля
    ТЕСТ и положительное свидетельство исполнения CI-шага на том же HEAD.

Модель из fixtures в production НЕ переносится: здесь единственный рабочий
код. Грамматика protectedPaths — правило И3, выраженное одной машиночитаемой
структурой PROTECTED_PATHS_SCHEMA (JSON Schema, подмножество Draft 2020-12);
проверяет профиль по НЕЙ ЖЕ структуре, второй копии правила в коде нет.

Коды возврата CLI: 0 — факт подтверждён; 1 — именованный отказ (FAST_TRACK_*);
2 — неопределённость (NOT_DETERMINED: <место>) — проверять нечем.
"""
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
def required_test(repo, base, head, text, profile, checks, prefix):
    """Механическая нога: блоб теста изменён и его шаг исполнен на HEAD."""
    value = next(x[6:] for x in split_lines(text) if x.startswith('ТЕСТ: '))
    try:
        argv = shlex.split(value)[1:]
    except ValueError:
        raise Refusal(1, 'FAST_TRACK_TEST_CI')
    if len(argv) != 2 or argv[0] not in TEST_RUNNERS:
        raise Refusal(1, 'FAST_TRACK_TEST_CI')
    path = argv[1]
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
            if job.get('if', True) not in (True, '${{ true }}'):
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
                if step.get('working-directory', defaults.get('working-directory', '.')) != '.':
                    continue
                if step.get('shell', defaults.get('shell', 'bash')) not in ('bash', 'sh'):
                    continue
                run = (step.get('run') or '').strip()
                if '\n' in run:
                    continue
                if shlex.split(run, comments=True) == argv:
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
    """Связка workflow → run → job → check-run → шаг на том же HEAD."""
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
        if not same_head(run) or run.get('event') not in allowed or not complete(run):
            continue
        if type(run.get('id')) is not int:
            continue
        jobs = full(api(prefix + '/actions/runs/' + str(run['id']) + '/jobs?per_page=100'), 'jobs')
        for job in jobs:
            if not isinstance(job, dict):
                continue
            if not same_head(job) or not complete(job):
                continue
            for job_name, step_name in active:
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
    reviews = api(prefix + '/pulls/' + str(pull['number']) + '/reviews?per_page=100')
    try:
        if not isinstance(reviews, list) or len(reviews) >= 100:
            raise Refusal(2, 'NOT_DETERMINED: reviews')
        if len({x['id'] for x in reviews}) != len(reviews):
            raise ValueError('duplicate review')
        latest = {}
        for row in sorted(reviews, key=lambda x: x['id']):
            if (type(row['id']) is not int
                    or row['state'] not in ('APPROVED', 'CHANGES_REQUESTED', 'DISMISSED',
                                            'COMMENTED', 'PENDING')):
                raise ValueError('invalid review')
            if row['state'] not in ('COMMENTED', 'PENDING'):
                latest[row['user']['login']] = row
        author = pull['user']['login']
        approved = any(x['state'] == 'APPROVED' and x['commit_id'] == head and user != author
                        for user, x in latest.items())
        blocked = any(x['state'] == 'CHANGES_REQUESTED' for x in latest.values())
        if not approved or blocked:
            raise Refusal(1, 'FAST_TRACK_REVIEW')
    except Refusal:
        raise
    except (KeyError, TypeError, ValueError):
        raise Refusal(1, 'FAST_TRACK_REVIEW')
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
