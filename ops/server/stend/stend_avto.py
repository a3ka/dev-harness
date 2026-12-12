#!/usr/bin/env python3
"""254 STEND-AVTO — reconcile пары main (back/mob) в проверенный preview.

Публичный шов (И7 контракта 254):
    bash ops/server/user/stend-avto reconcile --config ABS_JSON

Грамматика config/response — ops/server/stend/protocol.schema.json (побайтная
копия канона фикстуры 254; второй словарь не заводится). Закрытые строки
наружу: SKIP / BUSY / BUILT / RED: <причина> / UNMEASURABLE: NEEDS_ENV.
Причины RED: SOURCE_FAILED (источник/состояние не дали доверимой пары),
FORMAT_CHANGED (грамматика нарушена), фаза <PHASE>_FAILED.

Порядок (И1–И5): fetch origin main обоих репо → сверка принятой пары с
first-parent историей → append-only журнал изменений → резервирование записи
checkpoint → фазы build→stage→ready→login→home→promote через доверенный
adapter → атомарная публикация preview.json → продвижение checkpoint.json.
Один межпроцессный flock на stateDir покрывает весь проход (И2); занятый —
BUSY без чужих записей. Публикация — транзакция «всё или ничего»: ДО promote
проверяются ВСЕ записи публикации (preview, checkpoint, attempt — временный
путь каждой записи тот же, что у самой публикации), а отказ ЛЮБОЙ записи
после promote возвращает прежние байты приватных файлов и прежний
опубликованный контур (прежняя пара публикуется тем же доверенным
протоколом). При любом RED/NEEDS_ENV пишется приватный attempt.json, а
preview, checkpoint и прежний контур остаются побайтно прежними (И3/И5).
"""
import datetime
import fcntl
import json
import os
import subprocess
import sys
from pathlib import Path

try:
    import jsonschema
except ImportError:  # среда без валидатора грамматики — измерять нечем
    jsonschema = None

# Пустой кортеж — «исключений этого типа не бывает» (нет jsonschema в среде).
VALIDATION_ERRORS = (jsonschema.ValidationError,) if jsonschema is not None else ()

HERE = Path(__file__).resolve().parent
SCHEMA_PATH = HERE / 'protocol.schema.json'
# Фазы публикации (И3). Порядок закрыт: следующая фаза не начинается, пока
# предыдущая не ответила зелёным response.
PHASES = ('build', 'stage', 'ready', 'login', 'home', 'promote')
# Таймауты внешних вызовов: git — сеть, adapter — сборка/браузер (юнит
# stend-avto.service ограничен TimeoutStartSec=900).
GIT_TIMEOUT = 120
ADAPTER_TIMEOUT = 600


class FormatChanged(Exception):
    """Грамматика config/response нарушена (И7)."""


class SourceFailed(Exception):
    """Источник или состояние не дали доверимой пары (И1)."""


class NeedsEnv(Exception):
    """Среды измерения нет (И3/И4) — rc 2, не успех и не пойманный дефект."""


class AdapterFailure(Exception):
    """Adapter ответил отказом или нарушил грамматику — закрытая причина."""

    def __init__(self, reason):
        super().__init__(reason)
        self.reason = reason


def strict_pairs(items):
    """object_pairs_hook: дубль ключа — нарушение грамматики, не «последний»."""
    result = {}
    for key, value in items:
        if key in result:
            raise FormatChanged('дубль ключа')
        result[key] = value
    return result


def load_json(text):
    """JSON без мусора после объекта и без тихой подмены дублей."""
    try:
        return json.loads(text, object_pairs_hook=strict_pairs)
    except ValueError as error:
        raise FormatChanged(str(error)) from error


def validate(value, kind):
    """Проверка по $defs/<kind> канонической схемы."""
    if jsonschema is None:
        raise NeedsEnv('нет jsonschema')
    document = json.loads(SCHEMA_PATH.read_text())
    validator = jsonschema.Draft202012Validator(
        {'$schema': document['$schema'], '$defs': document['$defs'], '$ref': '#/$defs/' + kind})
    validator.validate(value)
    return value


def save(path, data):
    """Атомарная запись приватного файла (0600) — И5."""
    temp = path.with_suffix('.tmp')
    fd = os.open(temp, os.O_CREAT | os.O_TRUNC | os.O_WRONLY, 0o600)
    try:
        os.fchmod(fd, 0o600)
        with os.fdopen(fd, 'w') as stream:
            json.dump(data, stream)
            stream.write('\n')
    except BaseException:
        os.unlink(temp)
        raise
    os.replace(temp, path)


def read_bytes(path):
    """Прежние байты приватного файла (None — файла нет)."""
    try:
        return path.read_bytes()
    except OSError:
        return None


def restore_bytes(path, data):
    """Возврат прежних байтов атомарным rename — откат публикации (И3/И5)."""
    if data is None:
        try:
            path.unlink()
        except OSError:
            pass
        return
    temp = path.with_name(path.name + '.rollback')
    try:
        fd = os.open(temp, os.O_CREAT | os.O_TRUNC | os.O_WRONLY, 0o600)
        with os.fdopen(fd, 'wb') as stream:
            stream.write(data)
        os.replace(temp, path)
    except OSError:
        try:
            os.unlink(temp)
        except OSError:
            pass


def write_attempt(state, target, rc, reason):
    """Приватная запись попытки (И5): target, at, rc, закрытая причина."""
    save(state / 'attempt.json', {
        'target': target,
        'at': datetime.datetime.now(datetime.timezone.utc).isoformat(),
        'rc': rc,
        'reason': reason,
    })


def write_attempt_safe(state, target, rc, reason):
    """Запись попытки, не маскирующая исходную причину отказа."""
    try:
        write_attempt(state, target, rc, reason)
    except OSError:
        pass


def preflight_publication(state, target):
    """Предполётная проверка ВСЕХ записей публикации (И3/И5).

    Временный путь каждой записи — тот же, что у самой публикации
    (preview.tmp/checkpoint.tmp/attempt.tmp): отказ любой записи виден ДО
    promote, опубликованный контур не трогается.
    """
    for name in ('checkpoint', 'preview', 'attempt'):
        probe = state / (name + '.preflight')
        try:
            save(probe, target)
        except OSError:
            return False
        try:
            probe.unlink()
        except OSError:
            pass
    return True


def discard_candidate(config, config_path, target):
    """Кандидат снимается адресовно: только его проект, сеть, том и web."""
    try:
        call_adapter(config, config_path,
                     {'version': 1, 'operation': 'discard', 'target': target})
    except AdapterFailure:
        pass


def rollback_publication(state, config, config_path, accepted, previous):
    """Откат публикации: прежние байты приватных файлов и прежний
    опубликованный контур — внешний эффект promote (И3/И5).

    Прежняя пара публикуется тем же доверенным протоколом: опубликованный
    upstream и публичный контур возвращаются к прежнему выпуску.
    """
    restore_bytes(state / 'preview.json', previous['preview'])
    restore_bytes(state / 'checkpoint.json', previous['checkpoint'])
    try:
        call_adapter(config, config_path,
                     {'version': 1, 'operation': 'promote', 'target': accepted})
    except AdapterFailure:
        pass


def git(repo, *args):
    """Настоящий git: fetch origin main и first-parent диапазон (И1)."""
    result = subprocess.run(['git', '-C', repo, *args],
                            capture_output=True, text=True, timeout=GIT_TIMEOUT)
    if result.returncode:
        raise SourceFailed(result.returncode)
    return result.stdout.strip()


def call_adapter(config, config_path, request):
    """Доверенный adapter: JSON в stdin, проверенный response из stdout.

    stderr adapter'а НИКОГДА не попадает в наш вывод: там может быть мусор и
    секреты (И3/И5).
    """
    environment = dict(os.environ)
    environment['STEND_AVTO_CONFIG'] = str(config_path)
    try:
        result = subprocess.run([config['adapter']], input=json.dumps(request),
                                capture_output=True, text=True,
                                timeout=ADAPTER_TIMEOUT, env=environment)
    except subprocess.TimeoutExpired as error:
        raise AdapterFailure(request['operation'].upper() + '_FAILED') from error
    except OSError as error:
        raise AdapterFailure('NEEDS_ENV') from error
    try:
        response = validate(load_json(result.stdout), 'response')
    except NeedsEnv as error:
        raise AdapterFailure('NEEDS_ENV') from error
    except (FormatChanged,) + VALIDATION_ERRORS as error:
        raise AdapterFailure('FORMAT_CHANGED') from error
    if result.returncode or not response['ok']:
        reason = response['reason']
        if reason == 'OK':
            reason = request['operation'].upper() + '_FAILED'
        raise AdapterFailure(reason)
    return response


def accepted_pair(state):
    """Принятая оператором пара (И1): операторская запись, не угадывание HEAD."""
    try:
        checkpoint = load_json((state / 'checkpoint.json').read_text())
        return validate(checkpoint, 'target')
    except (OSError, FormatChanged, TypeError) + VALIDATION_ERRORS as error:
        raise SourceFailed('checkpoint не принят') from error


def pending_changes(config, accepted):
    """Диапазон first-parent от принятой пары до fetched main (И1)."""
    target = dict(accepted)
    pending = []
    for name in ('back', 'mob'):
        repo = config[name]
        git(repo, 'fetch', '-q', 'origin', 'main')
        target[name] = git(repo, 'rev-parse', 'refs/remotes/origin/main')
        history = git(repo, 'rev-list', '--first-parent', target[name]).splitlines()
        if accepted[name] not in history:
            raise SourceFailed('checkpoint вне first-parent')
        commits = git(repo, 'rev-list', '--first-parent', '--reverse',
                      accepted[name] + '..' + target[name]).splitlines()
        pending.extend({'repo': name, 'sha': sha} for sha in commits)
    return target, pending


def journal_changes(state, pending):
    """Append-only журнал: back затем mob, хронологически внутри repo (И1)."""
    journal = state / 'journal.jsonl'
    seen = []
    if journal.exists():
        try:
            seen = [load_json(line) for line in journal.read_text().splitlines() if line]
        except (OSError, FormatChanged) as error:
            raise SourceFailed('журнал не читается') from error
    with journal.open('a') as stream:
        for row in pending:
            if row not in seen:
                stream.write(json.dumps(row) + '\n')
                seen.append(row)


def reconcile(config, config_path):
    """Полный проход под замком (И2). Возвращает (rc, закрытая строка)."""
    state = Path(config['stateDir'])
    state.mkdir(mode=0o700, parents=True, exist_ok=True)
    with (state / 'builder.lock').open('a') as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return 0, 'BUSY'
        return reconcile_locked(config, config_path, state)


def reconcile_locked(config, config_path, state):
    """Проход под замком; любая причина отказа оставляет приватный attempt."""
    target = {'back': '', 'mob': ''}
    try:
        accepted = accepted_pair(state)
        target = dict(accepted)
        try:
            target, pending = pending_changes(config, accepted)
        except SourceFailed:
            write_attempt(state, target, 1, 'SOURCE_FAILED')
            return 1, 'SOURCE_FAILED'
        if not pending:
            # Целей нет: без сборки, без публикации, без изменения прежнего
            # результата (И1).
            return 0, 'SKIP'
        try:
            journal_changes(state, pending)
        except SourceFailed:
            write_attempt(state, target, 1, 'SOURCE_FAILED')
            return 1, 'SOURCE_FAILED'
        if not preflight_publication(state, target):
            # Отказ любой записи публикации (preview/checkpoint/attempt) виден
            # ДО promote: опубликованный контур не трогается (И3/И5).
            write_attempt_safe(state, target, 1, 'PROMOTE_FAILED')
            return 1, 'PROMOTE_FAILED'
        candidate = None
        reason, rc = 'OK', 0
        for operation in PHASES:
            request = {'version': 1, 'operation': operation, 'target': target}
            try:
                response = call_adapter(config, config_path, request)
            except AdapterFailure as failure:
                reason = failure.reason
                rc = 2 if reason == 'NEEDS_ENV' else 1
                break
            candidate = response['candidate']
        if rc:
            # Причина отказа остаётся закрытой и без записи attempt'а.
            write_attempt_safe(state, target, rc, reason)
            if candidate:
                # Кандидат снимается адресовно; прежние image/БД/конфиг остаются.
                discard_candidate(config, config_path, target)
            return rc, reason
        now = datetime.datetime.now(datetime.timezone.utc).isoformat()
        publication = {
            'version': 1,
            'back': target['back'],
            'mob': target['mob'],
            'builtAt': now,
            'previewUrl': config['previewUrl'],
            'apiUrl': config['apiUrl'],
            'login': {'email': config['email'], 'credentialRef': config['credentialRef']},
        }
        previous = {'preview': read_bytes(state / 'preview.json'),
                    'checkpoint': read_bytes(state / 'checkpoint.json')}
        try:
            # Публикация — только после зелёного promote (И5); всё или
            # ничего: отказ ЛЮБОЙ записи (preview, checkpoint, attempt)
            # возвращает прежние байты приватных файлов и прежний
            # опубликованный контур — внешний эффект promote (И3/И5).
            save(state / 'preview.json', publication)
            save(state / 'checkpoint.json', target)
            write_attempt(state, target, 0, 'OK')
        except Exception:
            rollback_publication(state, config, config_path, accepted, previous)
            write_attempt_safe(state, target, 1, 'PROMOTE_FAILED')
            discard_candidate(config, config_path, target)
            return 1, 'PROMOTE_FAILED'
        return 0, 'BUILT'
    except NeedsEnv:
        write_attempt_safe(state, target, 2, 'NEEDS_ENV')
        return 2, 'NEEDS_ENV'
    except Exception:
        # Непредвиденный внутренний сбой: закрытая строка без трассировки;
        # публикация и checkpoint не продвигаются.
        write_attempt_safe(state, target, 1, 'SOURCE_FAILED')
        return 1, 'SOURCE_FAILED'


def main(argv):
    """Разбор шва И7: ровно `reconcile --config ABS_JSON`."""
    if len(argv) != 4 or argv[1] != 'reconcile' or argv[2] != '--config':
        return 1, 'FORMAT_CHANGED'
    config_path = Path(argv[3])
    try:
        config = validate(load_json(config_path.read_text()), 'config')
    except (OSError, FormatChanged) + VALIDATION_ERRORS as error:
        return 1, 'FORMAT_CHANGED'
    except NeedsEnv:
        return 2, 'NEEDS_ENV'
    try:
        return reconcile(config, config_path)
    except NeedsEnv:
        return 2, 'NEEDS_ENV'
    except OSError:
        # Состояние недоступно (не создаётся/не пишется) — среды нет.
        return 2, 'NEEDS_ENV'


if __name__ == '__main__':
    code, message = main(sys.argv)
    if code == 2:
        print('UNMEASURABLE: ' + message)
    elif code:
        print('RED: ' + message)
    else:
        print(message)
    raise SystemExit(code)
