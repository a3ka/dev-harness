#!/usr/bin/env python3
"""261 STEND-RENEWAL — постоянное автопродление допусков стенда.

Станционная обвязка (не продукт): кандидатный API получает штатные
lifecycle190-пулы через приватный файл секрета, отдельный bootstrap создаёт
идемпотентно узкую LOGIN-роль продления, а оператор умеет подтвердить
состоявшийся тик, не открывая секрет.

Публичный шов: `python3 ops/server/stend/agent/renewal.py prepare --config
ABS_JSON` и `python3 ops/server/stend/agent/renewal.py observe --log-file
ABS_JSONL --since-ms INTEGER`; импортируемый main(argv) — тот же путь
исполнения. Наружу — ровно одна строка закрытого алфавита: RENEWAL:
PREPARED|OBSERVED|SECRET_FILE|SECRET_FORMAT|CONFIG_FORMAT|COMPOSE_FORMAT|
TICK_NOT_OBSERVED|LOG_FILE|INTERNAL_ERROR; stderr пуст, значения секрета,
текст исключений и SQL с паролем наружу не выходят (И2/И3).

prepare ТОЛЬКО проверяет и создаёт приватные compose.renewal.yml и
renewal-runtime.cjs в каталоге кандидата: Docker и PostgreSQL не
запускаются, базовый Compose кандидата не меняется (И3). Отказ COMPOSE_FORMAT
не оставляет ни каталога, ни файлов: непригодный базовый Compose отвергается
до первого эффекта, а отказ записи второго файла откатывает первый (И3).
Канон грамматики config'а и секрета — renewal.schema.json этой семьи
(побайтно тот же, что в fixtures/workshop_project/stend_renewal_261/
renewal.schema.json).
"""
import argparse
import json
import math
import os
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

import jsonschema
import yaml

HERE = Path(__file__).resolve().parent
SCHEMA = json.loads((HERE / 'renewal.schema.json').read_text())
# Сырая грамматика URL — единый канон $defs.urlShape.pattern: сверка идёт
# ДО разбора библиотекой, иначе её нормализация (регистр host, порт,
# пробелы) скрыла бы неконформное написание (К-09).
URL_SHAPE = re.compile(SCHEMA['$defs']['urlShape']['pattern'])
LOGIN_SHAPE = re.compile(r'[a-z][a-z0-9_]{0,62}')
PASSWORD_SHAPE = re.compile(r'[\x21-\x7e]{32,128}')
# Каталог кандидата: приватный overlay продления и загрузчик рантайма.
MOUNT = '/run/stend-renewal'
RUNTIME_NAME = 'renewal-runtime.cjs'
OVERLAY_NAME = 'compose.renewal.yml'
SECRET_NAME = 'stend-renewal'
SECRET_TARGET = 'stend-renewal.json'
# Штатная команда API кандидата, если базовый Compose её не объявил.
DEFAULT_API_COMMAND = ['node', 'server/main.js']


class Refusal(Exception):
    """Закрытый отказ: имя причины и rc, без текста исключения наружу."""

    def __init__(self, reason, rc=1):
        super().__init__(reason)
        self.reason, self.rc = reason, rc


class Parser(argparse.ArgumentParser):
    """Разбор аргументов без вывода в stderr: отказ — закрытая причина."""

    def error(self, message):
        raise Refusal('CONFIG_FORMAT')


def strict_pairs(pairs):
    """Дубли ключей — не молчание: документ с дублем не разбирается."""
    value = {}
    for key, item in pairs:
        if key in value:
            raise ValueError('DUPLICATE_KEY')
        value[key] = item
    return value


def private_secret(path):
    """Приватный файл секрета оператора: 0600, не симлинк, только владелец.

    Нет файла или файл доступен не только владельцу — rc2 SECRET_FILE:
    рабочего канала продления нет, это не успех и не измеренный дефект (И3).
    """
    try:
        target = Path(path)
        if not target.is_file() or target.is_symlink() or target.stat().st_mode & 0o077:
            raise Refusal('SECRET_FILE', 2)
        return json.loads(target.read_text(), object_pairs_hook=strict_pairs)
    except Refusal:
        raise
    except OSError:
        raise Refusal('SECRET_FILE', 2) from None
    except (ValueError, UnicodeError):
        raise Refusal('SECRET_FORMAT') from None


def validate_secret(secret):
    """Канон секрета: ровно четыре поля, сырая грамматика URL, разные LOGIN.

    Оба URL сверяются с каноном ДО разбора библиотекой; LOGIN сравниваются
    ПОСЛЕ однократного percent-декодирования (без смены регистра, trim и
    повторного декодирования) — разные decoded-LOGIN обязаны быть разными
    и одна база данных; пароль нового логина продления — 32..128 печатных
    ASCII-байт, пароль authorizer этим ограничением не связан (И1/И2).
    """
    try:
        jsonschema.Draft202012Validator(
            {'$ref': '#/$defs/secret', '$defs': SCHEMA['$defs']}).validate(secret)
        urls = []
        for key in ('renewalUrl', 'authorizerUrl'):
            raw = secret[key]
            if not URL_SHAPE.fullmatch(raw):
                raise ValueError('url')
            url = urlsplit(raw)
            if not LOGIN_SHAPE.fullmatch(unquote(url.username, errors='strict')):
                raise ValueError('login')
            unquote(url.password, errors='strict')
            urls.append(url)
        if not PASSWORD_SHAPE.fullmatch(unquote(urls[0].password)):
            raise ValueError('password')
        if unquote(urls[0].username) == unquote(urls[1].username) or urls[0].path != urls[1].path:
            raise ValueError('isolation')
    except (ValueError, TypeError, KeyError, UnicodeError, jsonschema.ValidationError):
        raise Refusal('SECRET_FORMAT') from None


def stable_private(path, data):
    """Приватный файл каталога кандидата: 0600; повтор с тем же содержимым
    файл НЕ переписывает — байты, mtime и inode сохраняются (И1)."""
    payload = data.encode()
    if path.exists() and path.read_bytes() == payload:
        path.chmod(0o600)
        return
    fd = os.open(path, os.O_CREAT | os.O_WRONLY | os.O_TRUNC, 0o600)
    with os.fdopen(fd, 'wb') as stream:
        stream.write(payload)
    path.chmod(0o600)


def rollback_private(folder, snapshots, folder_before, created):
    """Возврат к снимку: файлы — прежние байты и права, новые — снос.

    Файл, созданный этим вызовом, удаляется; существовавший до вызова —
    возвращается к прежним байтам, правам и времени. Каталоги, созданные
    этим вызовом, сносятся; содержимое каталога кандидата, существовавшее до
    вызова, не трогается (И3).
    """
    for path, before in snapshots.items():
        if before is None:
            if path.exists():
                path.unlink()
            continue
        data, stat = before
        if not path.exists() or path.read_bytes() != data:
            path.write_bytes(data)
        path.chmod(stat.st_mode & 0o777)
        os.utime(path, ns=(stat.st_atime_ns, stat.st_mtime_ns))
    for parent in created:
        if parent.exists():
            parent.rmdir()
    if folder_before is not None and folder.exists():
        folder.chmod(folder_before.st_mode & 0o777)
        os.utime(folder, ns=(folder_before.st_atime_ns, folder_before.st_mtime_ns))


def materialize_private(folder, payloads):
    """Два приватных файла — одной материализацией с откатом.

    Порядок: снимок целей и каталога → запись файлов. Отказ записи второго
    файла откатывает первый и снимает созданное этим вызовом: отказ
    COMPOSE_FORMAT не оставляет ни файлов, ни каталогов (И3).
    """
    snapshots = {}
    for path in payloads:
        # На месте файла — каталог или ссылка: это не наш путь, отказ ДО
        # любого эффекта.
        if path.is_symlink() or (path.exists() and not path.is_file()):
            raise ValueError('target')
        snapshots[path] = (path.read_bytes(), path.stat()) if path.exists() else None
    if folder.exists() and not folder.is_dir():
        raise ValueError('target')
    folder_before = folder.stat() if folder.exists() else None
    created = []
    parent = folder
    while not parent.exists():
        created.append(parent)
        parent = parent.parent
    try:
        folder.mkdir(parents=True, exist_ok=True, mode=0o700)
        folder.chmod(0o700)
        for path, payload in payloads.items():
            stable_private(path, payload)
    except OSError:
        rollback_private(folder, snapshots, folder_before, created)
        raise


def prepare(config):
    """Материализация плана продления в каталоге кандидата.

    Порядок: канон config'а → приватный секрет → ПОЛНАЯ валидация базового
    Compose → подготовка обоих файлов → и только потом каталог кандидата и
    его файлы. Валидация и подготовка сами по себе эффектов не имеют,
    поэтому любой отказ (COMPOSE_FORMAT включительно) оставляет кандидат без
    каталога и без файлов, процессов не запускает (И3). Отказ записи второго
    файла откатывает первый — частичной материализации не остаётся (И3).

    В overlay попадают только локатор секрета и команды без значений: URL и
    пароли живут в приватном файле и читаются рантаймом внутри контейнера
    (И2). Оба сервиса идут под непривилегированным uid:gid владельца файла
    секрета, монтируются read-only и ждут завершившегося bootstrap (И4).
    """
    try:
        jsonschema.Draft202012Validator(SCHEMA).validate(config)
    except jsonschema.ValidationError:
        raise Refusal('CONFIG_FORMAT') from None
    secret = private_secret(config['secretFile'])
    validate_secret(secret)
    try:
        base = yaml.safe_load(Path(config['composeFile']).read_text())
        role = base['services']['role-bootstrap']
        api = base['services']['api']
        if not isinstance(api, dict):
            raise ValueError('api')
        original = api.get('command', DEFAULT_API_COMMAND)
        if (not isinstance(original, list) or not original or original[0] != 'node' or
                any(not isinstance(arg, str) for arg in original)):
            raise ValueError('command')
        migration = role['environment']['MIGRATION_DATABASE_URL']
        image = role['image']
        # Непригодное значение базового Compose — тот же отказ, что и его
        # отсутствие: пустой образ или URL миграции, не-строка в команде и
        # пустая команда плана продления не дают (К-10).
        if any(not isinstance(value, str) or not value.strip() for value in (migration, image)):
            raise ValueError('base value')
        folder = Path(config['candidateDir'])
        runtime = folder / RUNTIME_NAME
        runtime_payload = (HERE / RUNTIME_NAME).read_text()
        mounts = [{'type': 'bind', 'source': str(runtime),
                   'target': MOUNT + '/runtime.cjs', 'read_only': True}]
        secret_mount = {'source': SECRET_NAME, 'target': SECRET_TARGET}
        overlay = {
            'secrets': {SECRET_NAME: {'file': config['secretFile']}},
            'services': {
                'renewal-bootstrap': {
                    'image': image, 'restart': 'no',
                    'user': f'{os.getuid()}:{os.getgid()}',
                    'command': ['node', MOUNT + '/runtime.cjs', 'bootstrap'],
                    'environment': {'MIGRATION_DATABASE_URL': migration},
                    'volumes': mounts, 'secrets': [secret_mount], 'networks': ['stend'],
                    'depends_on': {'role-bootstrap': {'condition': 'service_completed_successfully'}}},
                'api': {'command': ['node', MOUNT + '/runtime.cjs', 'api', '--', *original],
                        'user': f'{os.getuid()}:{os.getgid()}', 'volumes': mounts,
                        'secrets': [secret_mount],
                        'depends_on': {'renewal-bootstrap': {'condition': 'service_completed_successfully'}}}}}
        overlay_payload = yaml.safe_dump(overlay, sort_keys=True)
        # Эффекты — только здесь и только после всей валидации и подготовки:
        # до этой строки кандидат не существует, отказ не оставляет ни
        # каталога, ни файлов (И3).
        materialize_private(folder, {runtime: runtime_payload,
                                     folder / OVERLAY_NAME: overlay_payload})
    except (OSError, ValueError, KeyError, TypeError, AttributeError, yaml.YAMLError):
        raise Refusal('COMPOSE_FORMAT') from None


def finite_number(raw):
    """Строгий JSON: не-конечное число — не число, а ошибка разбора.

    Стандартный json.loads молча принимает константы Infinity/NaN/-Infinity
    (и переполненные литералы), из-за чего не-числовое время проходило бы
    проверку «не старее since-ms» и выдавало ложное свидетельство (И5).
    """
    value = float(raw)
    if not math.isfinite(value):
        raise ValueError('nonfinite')
    return value


def observe(path, since_ms):
    """Наблюдение штатного тика lifecycle190 в сохранённом JSONL API.

    Свидетельство — структурная запись тика: msg ровно 'service lifecycle
    tick', время не раньше заданного старта и непустой renewed, содержащий
    продлённый brokeros_agent_router со scopeId и untilAt. Подстрока, пустой
    массив, чужой роль, числовой счётчик и неструктурный шум — не
    свидетельство (И5). Таймер не форсируется: нужен состоявшийся тик.

    Разбор строгий: Infinity/NaN/-Infinity — не JSON, а время нечисловое,
    булево или строковое — не свидетельство (И5).
    """
    try:
        with open(path) as stream:
            for line in stream:
                try:
                    item = json.loads(line, parse_constant=finite_number,
                                      parse_float=finite_number)
                except ValueError:
                    continue
                if not isinstance(item, dict):
                    continue
                stamp = item.get('time')
                renewed = item.get('renewed')
                if (item.get('msg') == 'service lifecycle tick' and
                        isinstance(stamp, (int, float)) and not isinstance(stamp, bool) and
                        stamp >= since_ms and isinstance(renewed, list) and renewed and
                        any(isinstance(row, dict) and
                            row.get('serviceRole') == 'brokeros_agent_router' and
                            row.get('scopeId') and row.get('untilAt') for row in renewed)):
                    return
    except OSError:
        raise Refusal('LOG_FILE', 2) from None
    raise Refusal('TICK_NOT_OBSERVED')


def main(argv=None):
    """Точка входа CLI: prepare|observe."""
    parser = Parser(add_help=False)
    parser.add_argument('operation', choices=('prepare', 'observe'))
    parser.add_argument('--config')
    parser.add_argument('--log-file')
    parser.add_argument('--since-ms', type=int)
    try:
        args = parser.parse_args(argv)
        if args.operation == 'prepare':
            try:
                config = json.loads(Path(args.config).read_text(), object_pairs_hook=strict_pairs)
            except (OSError, ValueError, TypeError):
                raise Refusal('CONFIG_FORMAT') from None
            prepare(config)
            print('RENEWAL: PREPARED')
        else:
            if args.since_ms is None or args.since_ms < 0:
                raise Refusal('CONFIG_FORMAT')
            observe(args.log_file, args.since_ms)
            print('RENEWAL: OBSERVED')
        return 0
    except Refusal as error:
        print('RENEWAL: ' + error.reason)
        return error.rc
    except Exception:
        print('RENEWAL: INTERNAL_ERROR')
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
