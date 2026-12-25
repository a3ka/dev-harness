#!/usr/bin/env python3
# НЕ БАРЬЕР: общий код двух операций станционной CLI подготовки PIN-PR
# (контракт 271, инварианты И1–И6). Субъект приёмки — соседняя обёртка
# scripts/prepare_pin_pr_271.sh; приёмка — красная батарея
# fixtures/workshop_project/pin_pr_271/red_pin_pr_271.sh (--repo/--model/--stabs/
# --catalog/--sintaksis), персональной фикстуры у шва нет.
"""Подготовка PIN-PR (контракт 271): prepare и compare — две независимые операции.

prepare ARCH SHA PRODUCT --branch pin/NAME --work-item PREFIX-N
    Читает Git-объекты SHA в корне ARCH (не рабочее дерево архитектуры),
    проверяет исходный lock продукта, создаёт и выбирает ОДНУ новую ветку от
    прежнего HEAD продукта и оставляет незакоммиченный diff
    architecture.lock.json. Коммит не создаётся; index, config, остальные
    файлы, старые ветки, архитектура и remote не меняются (И1–И3, И6).

compare ARCH OLD_SHA NEW_SHA PACKAGE
    Читает полные множества tracked-файлов поддерева PACKAGE на обоих SHA
    (имена через NUL, режимы Git и байты) и отдаёт ОДИН JSON
    pin-package-comparison/1: побайтное равенство и — отдельно — смысловое.
    rc 0 ТОЛЬКО при побайтном равенстве; смысловое равенство НИКОГДА не
    разрешает официальный пин (И4, И5).

Коды возврата:
  0 — операция выполнена; stdout — ровно один JSON-объект, stderr пуст;
  1 — именованный отказ контракта: stdout пуст, stderr — ровно строка причины
      (PIN_INPUT, PIN_SHA, PIN_PATH, PIN_PACKAGE, PIN_WORK_ITEM, PIN_BRANCH,
      PIN_BRANCH_EXISTS, PIN_DIRTY, PIN_LOCK, PIN_FORWARD, PIN_APPROVAL);
  2 — сбой среды или runtime (PIN_INFRA): зеленью НЕ считается (И6).

Канон digest (И2) — существующий verify-pin.js: рекурсивно отсортированные
ключи, порядок массивов сохраняется, Number::toString и экранирование строк
как в JSON.stringify, UTF-8, SHA-256. Python repr/pretty JSON каноном НЕ
является. Смысловое равенство (И4) числа сравнивает по ТОЧНОМУ литералу
стандартной грамматики JSON: -0 ≠ 0, 1 ≠ 1.0 ≠ 1e0, 10e-1 ≠ 1e0.
"""
import argparse
import atexit
from dataclasses import dataclass
import hashlib
import json
import math
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

LOCK_PATH = 'architecture.lock.json'
LOCK_FORMAT = 'complioros-architecture-pin/1'
LOCK_REPOSITORY = 'a3ka/CompliorOS-architecture'
BASELINE_PATH = 'governance/baseline/approved.json'
CANDIDATE_PATH = 'governance/snapshot-candidate/manifest.json'
# Единственное исключение смыслового равенства — верхнее поле version ровно
# этого файла (И4, И5): закрытый список одной пары путь/JSON Pointer.
IGNORED_FILE = 'tooling/fixtures/private-ports/manifest.json'
IGNORED_POINTER = '#/version'
IGNORED_FIELDS = [IGNORED_FILE + IGNORED_POINTER]
REQUIRED_CHECKS = ['official-pin-bytes', 'check_architecture_pin.sh', 'push_product.sh']
SHA_PATTERN = re.compile(r'\A[0-9a-f]{40}\Z')
WORK_ITEM_PATTERN = re.compile(r'\A[A-Z][A-Z0-9]*-[1-9][0-9]*\Z')
BRANCH_PATTERN = re.compile(r'\Apin/[A-Za-z0-9][A-Za-z0-9._/-]*\Z')
JSON_MODES = ('100644', '100755')
# Верхняя граница ключа-индекса массива в JS: 2**32-2 (не 2**32-1).
MAX_ARRAY_INDEX = 4294967294
# Длина ключа-индекса: 2**32-2 занимает 10 цифр, длиннее — точно не индекс.
MAX_ARRAY_INDEX_DIGITS = 10
# Длина экспоненты в repr(double): у конечного double порядок величины не длиннее
# трёх знаков — int() по такой строке не подпадает под лимит Python (4300 цифр).
MAX_EXPONENT_DIGITS = 6
# Перечисление ключей filter.<драйвер>.<команда>: ERE, имя драйвера может
# содержать точку, — перечисление без исполнения команд фильтра. Команды
# clean/smudge/process и признак required — все исполняемые ключи Git.
FILTER_PATTERN = r'^filter\..*\.(clean|smudge|process|required)$'
# Команды Git, которые читают или пишут рабочее дерево и индекс: только они
# достигают драйверов фильтров (clean при status, smudge/process при выкладке).
# Прочие команды работают с объектами и ссылками — фильтров не касаются.
FILTER_CAPABLE = ('status', 'switch', 'checkout', 'add', 'rm', 'mv', 'diff',
                  'ls-files', 'update-index', 'commit', 'stash', 'apply',
                  'merge', 'pull', 'clone', 'reset', 'restore', 'worktree')
# Каналы подмены конфигурации Git через окружение — источник неучтённых фильтров.
CONFIG_ENV_DROP = ('GIT_CONFIG_PARAMETERS', 'GIT_CONFIG_COUNT')
CONFIG_ENV_PREFIXES = ('GIT_CONFIG_KEY_', 'GIT_CONFIG_VALUE_')


class Refusal(Exception):
    """Именованный отказ контракта: rc 1, пустой stdout, ровно строка причины."""

    def __init__(self, reason):
        super().__init__(reason)
        self.reason = reason


class Infra(Exception):
    """Сбой среды или runtime: rc 2, зеленью не считается (И6)."""


@dataclass(frozen=True)
class JsonNumber:
    """Число JSON по ТОЧНОМУ литералу (И4): без float, без округления, без диапазона."""

    literal: str


_HOOKS_DIR = None
_FILTER_NAMES = {}


def hooks_dir():
    """Пустой каталог для core.hooksPath: чужие хуки продукта не исполняются (И1, И3)."""
    global _HOOKS_DIR
    if _HOOKS_DIR is None:
        _HOOKS_DIR = tempfile.mkdtemp(prefix='pin271-hooks-')
        atexit.register(shutil.rmtree, _HOOKS_DIR, True)
    return _HOOKS_DIR


def first_line(text):
    """Одна строка диагностики: сообщение о сбое не разбивает stderr на строки (И6)."""
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    return lines[0] if lines else ''


def git_stderr(result):
    """Диагностика git в одну строку: stderr не должен занимать больше строки (И6)."""
    return first_line(result.stderr.decode('utf-8', 'replace'))


def config_env():
    """Окружение Git без каналов подмены конфигурации (И1, И3).

    GIT_CONFIG_PARAMETERS и GIT_CONFIG_COUNT с парными KEY_n/VALUE_n задают
    конфигурацию извне — в том числе исполняемые команды фильтров. Каналы
    убираются, чтобы перечень драйверов совпадал с тем, что увидит git.
    """
    env = dict(os.environ)
    for name in CONFIG_ENV_DROP:
        env.pop(name, None)
    for name in list(env):
        if name.startswith(CONFIG_ENV_PREFIXES):
            del env[name]
    return env


def filter_names(root):
    """Имена драйверов фильтров корня из конфигурации: перечисление БЕЗ исполнения.

    `git config --get-regexp` только читает конфигурацию: ни один внешний процесс
    не запускается. Ключ `filter.<драйвер>.<команда>` даёт имя драйвера; команды
    clean/smudge/process и признак required обезвреживаются пустыми значениями.
    Перечисление идёт с тем же окружением, что и сам git, — набор драйверов один.

    Неудача перечисления — PIN_INFRA, а не пустой набор: перечислить не удалось
    значит обезвреживание не доказано, а пропущенный фильтр исполнился бы (И1, И3).
    """
    key = str(root)
    cached = _FILTER_NAMES.get(key)
    if cached is not None:
        return cached
    result = subprocess.run(
        ['git', '-c', 'core.hooksPath=' + hooks_dir(),
         '-c', 'core.fsmonitor=false', '-c', 'core.untrackedCache=false',
         '-C', str(root), 'config', '--null', '--name-only', '--get-regexp',
         FILTER_PATTERN],
        capture_output=True, env=config_env())
    if result.returncode not in (0, 1):
        raise Infra('git config --get-regexp: ' + git_stderr(result))
    names = []
    for record in result.stdout.split(b'\0'):
        if not record:
            continue
        text = record.decode('utf-8', 'replace')
        command = text.rsplit('.', 1)[-1]
        name = text[len('filter.'):-(len(command) + 1)]
        if name and name not in names:
            names.append(name)
    _FILTER_NAMES[key] = names
    return names


def filter_options(root):
    """Опции и значения, обезвреживающие фильтры корня (И1, И3).

    Пустое значение команды фильтра на git 2.43 не запускает ничего и не падает;
    required=false снимает отказ «clean filter failed». Имя драйвера со знаком
    '=' через -c не выражается — для него значения задаются каналом окружения.
    """
    options = []
    pairs = []
    for name in filter_names(root):
        if '=' in name:
            pairs += [('filter.' + name + '.clean', ''),
                      ('filter.' + name + '.smudge', ''),
                      ('filter.' + name + '.process', ''),
                      ('filter.' + name + '.required', 'false')]
            continue
        options += ['-c', 'filter.' + name + '.clean=',
                    '-c', 'filter.' + name + '.smudge=',
                    '-c', 'filter.' + name + '.process=',
                    '-c', 'filter.' + name + '.required=false']
    return options, pairs


def git(root, *argv, extra_env=None):
    """Запуск git в корне: argv-массивом — пробелы в корне не разбираются (И6).

    Хуки, fsmonitor и untracked-cache отключены: чужой код продукта не исполняется,
    а его index не переписывается побочными записями (И1, И3).

    Команды фильтров продукта (clean/smudge/process) обезврежены пустыми значениями
    для тех вызовов, которые вообще могут исполнить фильтр: читающих или пишущих
    рабочее дерево и индекс. Остальные команды (объекты, ссылки, рефы) фильтров
    не достигают — внешних программ они не запускают, — поэтому для них перечисление
    не выполняется и их отказы остаются прежними (И1, И3, И6).
    """
    options = ['-c', 'core.hooksPath=' + hooks_dir(),
               '-c', 'core.fsmonitor=false', '-c', 'core.untrackedCache=false']
    env = None
    if argv and argv[0] in FILTER_CAPABLE:
        filter_opts, filter_pairs = filter_options(root)
        options += filter_opts
        env = config_env()
        if filter_pairs:
            env['GIT_CONFIG_COUNT'] = str(len(filter_pairs))
            for index, (key, value) in enumerate(filter_pairs):
                env['GIT_CONFIG_KEY_' + str(index)] = key
                env['GIT_CONFIG_VALUE_' + str(index)] = value
    if extra_env:
        env = dict(os.environ, **extra_env) if env is None else dict(env, **extra_env)
    return subprocess.run(['git', *options, '-C', str(root), *argv],
                          capture_output=True, env=env)


def git_text(root, *argv):
    """Тот же вызов, успех обязателен: сбой среды — PIN_INFRA, не отказ."""
    result = git(root, *argv)
    if result.returncode != 0:
        raise Infra('git ' + ' '.join(argv) + ': ' + git_stderr(result))
    return result.stdout.decode('utf-8', 'replace')


def blob_at(root, revision, path):
    """Байты файла по ревизии; недоступный объект или требуемый файл — PIN_INPUT (И6)."""
    result = git(root, 'cat-file', 'blob', revision + ':' + path)
    if result.returncode != 0:
        raise Refusal('PIN_INPUT')
    return result.stdout


def unique_pairs(pairs):
    """object_pairs_hook: повтор ключа — PIN_INPUT (И6)."""
    value = {}
    for key, item in pairs:
        if key in value:
            raise Refusal('PIN_INPUT')
        value[key] = item
    return value


def reject_constant(_name):
    """NaN и Infinity не входят в стандартную грамматику JSON (И6)."""
    raise Refusal('PIN_INPUT')


def int_digit_limit():
    """Предел длины целого, который Python допускает при разборе и записи строки.

    Ноль означает «без ограничения»; при ненулевом пределе длинное целое не
    разбирается и не сериализуется, поэтому граница проверяется ДО вызова
    int()/str(): исключение Python недопустимо (И6).
    """
    getter = getattr(sys, 'get_int_max_str_digits', None)
    if getter is None:
        return 0
    return getter()


def bounded_int(text):
    """Целое JSON-числа для структурного разбора: длиннее предела Python — PIN_INPUT."""
    limit = int_digit_limit()
    digits = text[1:] if text.startswith('-') else text
    if limit and len(digits) > limit:
        raise Refusal('PIN_INPUT')
    return int(text)


def bounded_float(text):
    """Дробное JSON-число для структурного разбора: не-конечное значение — PIN_INPUT.

    Бесконечность в структурном разборе не восстанавливается при записи lock
    обратно в JSON, поэтому она отвергается как неподдерживаемый вход (И6).
    """
    value = float(text)
    if not math.isfinite(value):
        raise Refusal('PIN_INPUT')
    return value


def parse_json(raw, tokens=False, doubles=False):
    """Стандартная грамматика JSON; tokens=True — числа остаются литералами (И4),
    doubles=True — числа как double, как в Node JSON.parse (канон digest, И2)."""
    try:
        if tokens:
            return json.loads(raw, object_pairs_hook=unique_pairs, parse_constant=reject_constant,
                              parse_int=JsonNumber, parse_float=JsonNumber)
        if doubles:
            # Node JSON.parse приводит любое число к double: длинное целое и
            # экспонента дают Infinity/0 — тот же результат, что и канон (И2).
            return json.loads(raw, object_pairs_hook=unique_pairs, parse_constant=reject_constant,
                              parse_int=float, parse_float=float)
        return json.loads(raw, object_pairs_hook=unique_pairs, parse_constant=reject_constant,
                          parse_int=bounded_int, parse_float=bounded_float)
    except Refusal:
        raise
    except (ValueError, UnicodeError) as error:
        raise Refusal('PIN_INPUT') from error


def js_number(value):
    """Number::toString по спецификации ECMAScript — число канона digest (И2)."""
    try:
        number = float(value)
    except OverflowError:
        number = math.inf
    if math.isnan(number) or math.isinf(number):
        return 'null'  # JSON.stringify(NaN) и JSON.stringify(Infinity) — "null"
    if number == 0:
        return '0'  # (-0).toString() — "0"
    sign = '-' if number < 0 else ''
    mantissa, _, exponent = repr(abs(number)).partition('e')
    if len(exponent) > MAX_EXPONENT_DIGITS:
        return 'null'  # порядок величины вне диапазона double — значение не representable
    scale = int(exponent) if exponent else 0
    whole, _, fraction = mantissa.partition('.')
    digits = whole + fraction
    scale -= len(fraction)
    while len(digits) > 1 and digits.endswith('0'):
        digits = digits[:-1]
        scale += 1
    count = len(digits)
    point = scale + count  # значение = 0.<digits> × 10^point
    if count <= point <= 21:
        return sign + digits + '0' * (point - count)
    if 0 < point <= 21:
        return sign + digits[:point] + '.' + digits[point:]
    if -6 < point <= 0:
        return sign + '0.' + '0' * -point + digits
    tail = point - 1
    head = digits if count == 1 else digits[0] + '.' + digits[1:]
    return sign + head + 'e' + ('+' if tail >= 0 else '-') + str(abs(tail))


def js_string(value):
    """Экранирование строки как в JSON.stringify: короткие escape — как в JS.

    Одиночный сурогат — \\udXXX (well-formed JSON.stringify), сурогатная пара — как есть.
    """
    out = ['"']
    index = 0
    length = len(value)
    while index < length:
        char = value[index]
        code = ord(char)
        if char == '"':
            out.append('\\"')
        elif char == '\\':
            out.append('\\\\')
        elif char == '\b':
            out.append('\\b')
        elif char == '\f':
            out.append('\\f')
        elif char == '\n':
            out.append('\\n')
        elif char == '\r':
            out.append('\\r')
        elif char == '\t':
            out.append('\\t')
        elif code < 0x20:
            out.append('\\u%04x' % code)
        elif 0xD800 <= code <= 0xDFFF:
            paired = (0xD800 <= code <= 0xDBFF and index + 1 < length
                      and 0xDC00 <= ord(value[index + 1]) <= 0xDFFF)
            if paired:
                out.append(char)
                out.append(value[index + 1])
                index += 2
                continue
            out.append('\\u%04x' % code)
        else:
            out.append(char)
        index += 1
    out.append('"')
    return ''.join(out)


def js_array_index(key):
    """Ключ-индекс массива в JS: каноническое неотрицательное целое ≤ 2**32-2.

    Каноническая форма — `0|[1-9][0-9]{0,9}`: длиннее десяти цифр индексом быть
    не может, поэтому int() вызывается только для короткой строки (лимит Python
    на длину целого — 4300 цифр, при нём int() бросает исключение; И6).
    """
    if not key or not key.isascii() or not key.isdigit():
        return False
    if len(key) > 1 and key[0] == '0':
        return False
    if len(key) > MAX_ARRAY_INDEX_DIGITS:
        return False
    return int(key) <= MAX_ARRAY_INDEX


def js_object_keys(keys):
    """Порядок ключей объекта в JS: индексы — по возрастанию числа, остальные — по UTF-16.

    JSON.stringify перечисляет индексные ключи первыми (числовой порядок), а прочие —
    в порядке вставки, то есть после сортировки по кодовым единицам UTF-16 (И2).
    """
    indices = sorted((key for key in keys if js_array_index(key)), key=int)
    others = sorted((key for key in keys if not js_array_index(key)),
                    key=lambda key: key.encode('utf-16-be', 'surrogatepass'))
    return indices + others


def canonical_text(value):
    """Канон verify-pin.js: ключи отсортированы рекурсивно, порядок массивов сохранён."""
    if value is None:
        return 'null'
    if value is True:
        return 'true'
    if value is False:
        return 'false'
    if isinstance(value, str):
        return js_string(value)
    if isinstance(value, (int, float)):
        return js_number(value)
    if isinstance(value, list):
        return '[' + ','.join(canonical_text(item) for item in value) + ']'
    if isinstance(value, dict):
        keys = js_object_keys(value)
        return '{' + ','.join(js_string(key) + ':' + canonical_text(value[key]) for key in keys) + '}'
    raise Infra('канон digest: неподдерживаемый тип значения')


def safe_path(value):
    """Root-relative путь: без управляющих символов, '\\', ':', пустых сегментов, '.' и '..' (И6)."""
    if not isinstance(value, str) or not value:
        raise Refusal('PIN_PATH')
    if value.startswith('/'):
        raise Refusal('PIN_PATH')
    for char in value:
        if ord(char) < 32 or char == '\\' or char == ':':
            raise Refusal('PIN_PATH')
    for segment in value.split('/'):
        if segment in ('', '.', '..'):
            raise Refusal('PIN_PATH')
    return value


def full_sha(root, value):
    """Полный строчный sha, разрешимый как commit (И1)."""
    if not isinstance(value, str) or not SHA_PATTERN.match(value):
        raise Refusal('PIN_SHA')
    result = git(root, 'rev-parse', '--verify', '--quiet', value + '^{commit}')
    if result.returncode != 0 or result.stdout.decode('ascii', 'replace').strip() != value:
        raise Refusal('PIN_SHA')
    return value


def package_entries(root, revision, package):
    """Все tracked-файлы поддерева PACKAGE: имена через NUL, режим Git и oid (И4)."""
    result = git(root, 'ls-tree', '-r', '-z', revision, '--', package + '/')
    if result.returncode != 0:
        raise Infra('git ls-tree: ' + git_stderr(result))
    entries = {}
    for record in result.stdout.split(b'\0'):
        if not record:
            continue
        metadata, _, raw_path = record.partition(b'\t')
        fields = metadata.split()
        if len(fields) != 3:
            raise Infra('git ls-tree: неразобранная запись')
        mode, kind, oid = fields
        if kind != b'blob':
            raise Refusal('PIN_INPUT')
        try:
            path = raw_path.decode('utf-8')
        except UnicodeError as error:
            raise Refusal('PIN_INPUT') from error
        entries[path] = (mode.decode('ascii'), oid.decode('ascii'))
    if not entries:
        raise Refusal('PIN_PACKAGE')
    return entries


def semantic_value(name, mode, raw):
    """Смысловое значение файла: JSON — структурно, прочее — буквально (И4)."""
    if name.endswith('.json') and mode in JSON_MODES:
        value = parse_json(raw, tokens=True)
        if name == IGNORED_FILE and isinstance(value, dict):
            value = {key: item for key, item in value.items() if key != 'version'}
        return value
    return raw


def semantic_map(root, entries):
    """Смысловая карта пакета: имя → (режим, значение)."""
    value = {}
    for name, (mode, oid) in entries.items():
        raw = git(root, 'cat-file', 'blob', oid)
        if raw.returncode != 0:
            raise Infra('git cat-file: ' + git_stderr(raw))
        value[name] = (mode, semantic_value(name, mode, raw.stdout))
    return value


def compare(root, older, newer, package):
    """Сравнение пакетов двух точных SHA: побайтное и смысловое отдельно (И4, И5)."""
    full_sha(root, older)
    full_sha(root, newer)
    safe_path(package)
    left = package_entries(root, older, package)
    right = package_entries(root, newer, package)
    changed = sorted(name for name in set(left) | set(right) if left.get(name) != right.get(name))
    same = semantic_map(root, left) == semantic_map(root, right)
    result = {'kind': 'pin-package-comparison/1', 'byteEqual': not changed,
              'semanticEqual': same, 'changedFiles': changed,
              'ignoredFields': list(IGNORED_FIELDS), 'admission': 'NOT_EVALUATED'}
    return (0 if not changed else 1), result


def head_restore(product):
    """Аргументы восстановления HEAD продукта: исходная ветка либо отделённый commit."""
    ref = git(product, 'symbolic-ref', '--quiet', 'HEAD')
    if ref.returncode == 0:
        return ['symbolic-ref', 'HEAD', ref.stdout.decode('utf-8', 'replace').strip()]
    sha = git(product, 'rev-parse', '--verify', 'HEAD')
    if sha.returncode != 0:
        raise Infra('git rev-parse HEAD: ' + git_stderr(sha))
    return ['update-ref', '--no-deref', 'HEAD', sha.stdout.decode('ascii', 'replace').strip()]


def rollback(product, restore, branch, base):
    """Откат: HEAD — на исходное состояние, созданная ветка удалена (И1, И3).

    refs/HEAD/index/config возвращаются к исходным; текст отчёта о неудаче отката
    не маскирует причину отказа.
    """
    notes = []
    back = git(product, *restore)
    if back.returncode != 0:
        notes.append('откат HEAD не выполнен')
    ref = git(product, 'rev-parse', '--verify', '--quiet', 'refs/heads/' + branch)
    if ref.returncode == 0 and ref.stdout.decode('ascii', 'replace').strip() == base:
        drop = git(product, 'update-ref', '-d', 'refs/heads/' + branch)
        if drop.returncode != 0:
            notes.append('откат ветки не выполнен')
    return '; ' + '; '.join(notes) if notes else ''


def prepare(root, target, product, branch, work_item):
    """Ветка и незакоммиченный diff architecture.lock.json для заданного снимка (И1–И3)."""
    full_sha(root, target)
    if not WORK_ITEM_PATTERN.match(work_item):
        raise Refusal('PIN_WORK_ITEM')
    if not BRANCH_PATTERN.match(branch):
        raise Refusal('PIN_BRANCH')
    check = git(product, 'check-ref-format', '--branch', branch)
    if check.returncode != 0 or check.stdout.decode('utf-8', 'replace').strip() != branch:
        raise Refusal('PIN_BRANCH')
    exists = git(product, 'show-ref', '--verify', '--quiet', 'refs/heads/' + branch)
    if exists.returncode == 0:
        raise Refusal('PIN_BRANCH_EXISTS')
    status = git(product, 'status', '--porcelain', '--untracked-files=all',
                 extra_env={'GIT_OPTIONAL_LOCKS': '0'})
    if status.returncode != 0:
        raise Infra('git status: ' + git_stderr(status))
    if status.stdout:
        raise Refusal('PIN_DIRTY')
    lock_path = Path(product) / LOCK_PATH
    if lock_path.is_symlink() or lock_path.is_dir():
        raise Refusal('PIN_PATH')  # символ или каталог на месте lock — не файл (И6)
    base = git_text(product, 'rev-parse', 'HEAD').strip()
    lock = parse_json(blob_at(product, base, LOCK_PATH))
    if not isinstance(lock, dict) or lock.get('format') != LOCK_FORMAT \
            or lock.get('repository') != LOCK_REPOSITORY:
        raise Refusal('PIN_LOCK')
    source = lock.get('commit')
    if not isinstance(source, str):
        raise Refusal('PIN_SHA')
    full_sha(root, source)
    ancestor = git(root, 'merge-base', '--is-ancestor', source, target)
    if ancestor.returncode != 0:
        raise Refusal('PIN_FORWARD')
    # Канон digest — как в Node: любое число приводится к double (И2). Длинное
    # целое и гигантская экспонента дают Infinity/0 — ровно как JSON.parse.
    snapshot = parse_json(blob_at(root, target, BASELINE_PATH), doubles=True)
    candidate = parse_json(blob_at(root, target, CANDIDATE_PATH))
    if not isinstance(snapshot, dict) or not isinstance(candidate, dict):
        raise Refusal('PIN_INPUT')
    digest = hashlib.sha256(canonical_text(snapshot).encode('utf-8')).hexdigest()
    number = candidate.get('snapshotNumber')
    if candidate.get('status') != 'APPROVED' or candidate.get('approvalStatus') != 'GRANTED' \
            or type(number) is not int or number < 1 or candidate.get('digest') != digest \
            or (snapshot.get('snapshot') is not None and snapshot['snapshot'] != number):
        raise Refusal('PIN_APPROVAL')
    files = lock.get('files', {})
    if not isinstance(files, dict):
        raise Refusal('PIN_LOCK')
    hashes = {}
    for path in files:
        safe_path(path)
        hashes[path] = hashlib.sha256(blob_at(root, target, path)).hexdigest()
    prepared = dict(lock)
    prepared.update(commit=target, snapshot=number, snapshotDigest=digest,
                    status='APPROVED', workItem=work_item)
    if 'files' in lock:
        prepared['files'] = hashes
    # Единственная запись: новая ветка от прежнего HEAD и рабочий lock.
    restore = head_restore(product)
    switch = git(product, 'switch', '-c', branch)
    if switch.returncode != 0:
        note = rollback(product, restore, branch, base)
        raise Infra('git switch: ' + git_stderr(switch) + note)
    try:
        lock_path.write_text(json.dumps(prepared, ensure_ascii=False, indent=2) + '\n',
                             encoding='utf-8')
    except OSError as error:
        note = rollback(product, restore, branch, base)
        raise Infra('запись architecture.lock.json: ' + str(error) + note) from error
    result = {'kind': 'pin-pr-preparation/1', 'branch': branch, 'base': base, 'target': target,
              'changedFiles': [LOCK_PATH], 'packageFiles': sorted(files),
              'admission': 'NOT_EVALUATED', 'requiredChecks': list(REQUIRED_CHECKS)}
    return 0, result


def main(argv=None):
    """Разбор аргументов и две независимые операции; отказ — именованная причина."""
    parser = argparse.ArgumentParser(
        prog='prepare_pin_pr_271.sh',
        description='Подготовка PIN-PR: prepare и compare (контракт 271).')
    subs = parser.add_subparsers(dest='operation', required=True)
    prep = subs.add_parser('prepare', help='ветка и незакоммиченный diff architecture.lock.json')
    prep.add_argument('architecture', help='корень Git архитектуры')
    prep.add_argument('target', help='полный sha целевого снимка')
    prep.add_argument('product', help='корень Git продукта')
    prep.add_argument('--branch', required=True, help='имя новой ветки pin/NAME')
    prep.add_argument('--work-item', required=True, help='рабочий пункт PREFIX-N')
    comp = subs.add_parser('compare', help='побайтное и смысловое сравнение пакетов двух sha')
    comp.add_argument('architecture', help='корень Git архитектуры')
    comp.add_argument('older', help='полный sha прежней стороны')
    comp.add_argument('newer', help='полный sha новой стороны')
    comp.add_argument('package', help='путь поддерева пакета')
    args = parser.parse_args(argv)
    try:
        if args.operation == 'prepare':
            code, result = prepare(args.architecture, args.target, args.product,
                                   args.branch, args.work_item)
        else:
            code, result = compare(args.architecture, args.older, args.newer, args.package)
    except Refusal as error:
        print(error.reason, file=sys.stderr)
        return 1
    except Infra as error:
        print('PIN_INFRA: ' + first_line(str(error)), file=sys.stderr)
        return 2
    except OSError as error:
        # Сбой системы (права, место, устройство) — PIN_INFRA rc 2, не зелень (И6).
        print('PIN_INFRA: ' + first_line(str(error)), file=sys.stderr)
        return 2
    except Exception as error:  # noqa: BLE001 — И6: без traceback, ровно одна строка
        # Непредвиденный сбой исполнения — PIN_INFRA rc 2, не зелень (И6). Страховка
        # последней линии: правильные причины отказа названы выше явными проверками.
        print('PIN_INFRA: ' + first_line(str(error)), file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False, sort_keys=True))
    return code


if __name__ == '__main__':
    sys.exit(main())
