#!/usr/bin/env python3
"""257 STEND-AGENT — слой агента поверх кандидата 254: prepare/probe/live.

Публичный шов: main(argv) — prepare|probe|live --config ABS_JSON. Профиль
оператора — приватный JSON по profile.schema.json этой семьи (канон побайтно
тот же). Секреты в профиль не попадают: ключ провайдера лежит в отдельном
приватном env-файле (в Compose уходит только путь), service credential
выпускает сам CLI при первом prepare, а в API уходит только SHA256.

И7: наружу — ровно одна строка закрытого алфавита; stderr пуст. Ни argv
внешних команд, ни их stdout/stderr, ни текст исключений наружу не выходят.
"""
import argparse
import base64
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import time
import urllib.request
from urllib.parse import urlsplit
import uuid

import jsonschema
import yaml

HERE = Path(__file__).resolve().parent
SCHEMA = HERE / 'profile.schema.json'
# Точка входа стенда для политики допуска хода — вне репо бэка (в контейнере
# api она монтируется read-only); политика приходит от оператора в профиле
# хоста и в журнал/stdout не печатается.
STAND_ENTRY = HERE / 'stand-entry.js'
STAND_ENTRY_NAME = 'stand-entry.js'
STAND_POLICY_NAME = 'stand-policy.json'
STAND_MOUNT = '/stand'
# 261 (STEND-RENEWAL): слой продления допусков. План кандидата
# compose.renewal.yml кладёт загрузчик в /run/stend-renewal/runtime.cjs и
# объявляет секрет stend-renewal; слой агента этот loader НЕ перетирает:
# свой окончательный stand-entry оборачивается им, а secret/mount/
# depends_on/uid слоя продления сохраняются (И4).
RENEWAL_MOUNT = '/run/stend-renewal'
RENEWAL_OVERLAY = 'compose.renewal.yml'
# Конечные границы ожидания: короткие команды оператора — его timeoutSeconds,
# подъём контура (PG18, миграции, образ агента) — отдельная граница.
BRINGUP_TIMEOUT = 1800
# Формат ответа API: заголовок контракта и область действия хода.
CONTRACT_HEADER = 'X-BrokerOS-Contract'
CONTRACT_VALUE = 'harness-3.17'
TEXT_CHANNEL = 'TEXT'
RESULTS = {'prepare': 'AGENT: PREPARED', 'probe': 'AGENT: READY', 'live': 'MEASURED: AI_REPLY'}
# Приватные файлы оператора: только путь, только владелец, только чтение.
PRIVATE_FILES = ('llmEnvFile', 'migrationEnvFile', 'passwordFile', 'profileFile')
# Признаки актора стенда и party субъекта — данные стенда (ВНЕ 257/1: продукт
# не правится; поля актора принадлежат схеме бэка).
STAND_MODES = ('STAND_CORPUS', 'STAND_TEAM')
# Манифест AGENT-HOST: операторская поставка рядом с профилем хоста (тот же
# приватный profileFile). Это метаданные поставки, а не новое поле верхнего
# profile.schema.json: канон грамматики профиля не расширяется.
HOST_FILE_NAME = 'host.json'
HOST_MOUNT = '/run/agent/host.json'
# Локатор секрета: env:NAME — единственная допустимая форма для ТРЁХ полей
# (engine-подключение, service credential, ключ провайдера модели). Всё
# остальное в манифесте — литерал, который не раскрывается.
HOST_SECRET_LOCATOR = re.compile(r'env:[A-Z_][A-Z0-9_]*')


class Refusal(Exception):
    """Закрытый отказ: имя причины и rc, без текста исключения наружу."""

    def __init__(self, reason, rc=1):
        super().__init__(reason)
        self.reason, self.rc = reason, rc


def strict_pairs(pairs):
    """Дубли ключей — не молчание: профиль с дублем не разбирается."""
    value = {}
    for key, item in pairs:
        if key in value:
            raise ValueError('DUPLICATE_KEY')
        value[key] = item
    return value


def reject_constant(_):
    """NaN/Infinity — не числа профиля: профиль с ними не разбирается."""
    raise ValueError('JSON_CONSTANT')


def private(path, data):
    """Приватный файл каталога кандидата: каталог 0700, файл 0600."""
    path.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    fd = os.open(path, os.O_CREAT | os.O_TRUNC | os.O_WRONLY, 0o600)
    with os.fdopen(fd, 'w') as stream:
        stream.write(data)
    path.chmod(0o600)


def plan_api_env(c):
    """env_file сервиса api базового плана + файл входа агента.

    Базовый план — отрендеренный план кандидата: список env_file сервиса api
    берётся из него, чтобы слой агента НЕ вытеснил приватные файлы кандидата
    (окружение кандидата и файл почты оператора) — иначе api кандидата поднялся
    бы без них.
    """
    files = []
    try:
        document = yaml.safe_load(Path(c['composeFile']).read_text())
        api = document.get('services', {}).get('api', {})
        for item in api.get('env_file', []) or []:
            value = item.get('path') if isinstance(item, dict) else item
            if isinstance(value, str) and value:
                files.append(value)
    except (OSError, AttributeError, TypeError, ValueError, yaml.YAMLError):
        raise Refusal('NEEDS_ENV', 2) from None
    return files


def compose(c, *args, reason='AGENT_FAILED', timeout=None):
    """Внешняя команда Compose кандидата: ненулевой rc — именованный отказ.

    Наружу не выходят ни argv, ни stdout/stderr команды, ни текст исключения:
    только имя причины и rc (И7). Timeout — конечный: ожидание оператора.
    """
    argv = ['docker', 'compose', '--project-name', c['project'], '--file', c['composeFile']]
    # 261: слой продления — часть плана кандидата: без него api остался бы
    # без штатных пулов lifecycle190 и без bootstrap роли продления (И4).
    renewal = Path(c['candidateDir']) / RENEWAL_OVERLAY
    if renewal.is_file():
        argv += ['--file', str(renewal)]
    argv += ['--file', str(Path(c['candidateDir']) / 'compose.agent.yml'), *args]
    try:
        result = subprocess.run(argv, capture_output=True, text=True,
                                timeout=c['timeoutSeconds'] if timeout is None else timeout)
    except subprocess.TimeoutExpired:
        raise Refusal(reason) from None
    except OSError:
        raise Refusal('NEEDS_ENV', 2) from None
    except Exception:
        raise Refusal(reason) from None
    if result.returncode:
        raise Refusal(reason)
    return result.stdout


def engine_audit(c):
    """Права технической роли агента в PG18 кандидата — до подъёма worker'а.

    Роль — узкая: ни superuser/CREATEDB/CREATEROLE/BYPASSRLS, ни доступа к
    схемам app/auth/control (И3). Отказ аудита блокирует подъём.
    """
    host = c['host']
    query = ("SELECT json_build_object('role', r.rolname, 'schema', n.nspname, "
             "'rolsuper',r.rolsuper,'rolcreatedb',r.rolcreatedb,'rolcreaterole',r.rolcreaterole,"
             "'rolbypassrls',r.rolbypassrls,'foreignAccess',"
             "has_schema_privilege(r.oid,'app','USAGE') OR "
             "has_schema_privilege(r.oid,'auth','USAGE') OR "
             "has_schema_privilege(r.oid,'control','USAGE')) "
             "FROM pg_roles r JOIN pg_namespace n ON n.nspowner=r.oid "
             "WHERE r.rolname='" + host['engineRole'] + "' AND n.nspname='" + host['engineSchema'] + "'")
    try:
        facts = json.loads(compose(c, 'exec', '-T', 'pg', 'psql', '--tuples-only', '--no-align',
                                   '--command', query, reason='ENGINE_FAILED'))
    except ValueError:
        raise Refusal('ENGINE_FAILED') from None
    if (facts.get('role') != host['engineRole'] or facts.get('schema') != host['engineSchema'] or
            any(facts.get(key) is not False for key in
                ('rolsuper', 'rolcreatedb', 'rolcreaterole', 'rolbypassrls', 'foreignAccess'))):
        raise Refusal('ENGINE_FAILED')


def service_credential(c, folder):
    """Service credential агента: выпускается один раз, дальше не меняется.

    32 случайных байта, base64url без padding (43 знака). В API уходит только
    SHA256; сырой секрет живёт только в приватном файле каталога кандидата
    (0600) и в argv/stderr/вывод не попадает (И2).

    Сохранённый файл — форма KEY=VALUE: пустой, без '=' или без значения —
    именованный отказ И7, а не исключение наружу (Ф-1).
    """
    host = c['host']
    path = folder / 'service.env'
    if not path.exists():
        token = base64.urlsafe_b64encode(os.urandom(32)).decode().rstrip('=')
        private(path, host['serviceEnvName'] + '=' + token + '\n')
    parts = path.read_text().split('=', 1)
    if len(parts) != 2:
        raise Refusal('FORMAT_CHANGED')
    token = parts[1].strip()
    if len(token) != 43:
        raise Refusal('FORMAT_CHANGED')
    return token


def engine_credentials(c, folder):
    """Узкая техническая роль агента: свой пароль, своя схема (И3)."""
    host = c['host']
    path = folder / 'engine.env'
    if not path.exists():
        private(path, host['engineEnvName'] + '=postgres://' + host['engineRole'] + ':' +
                uuid.uuid4().hex + '@pg:5432/stand\n')


def api_agent_env(c, folder, token):
    """Вход агента в API: только хеш секрета и окно ключа (И2)."""
    digest = hashlib.sha256(token.encode()).hexdigest()
    values = {'AGENT_ENTRY_ENVIRONMENT': c['project'], 'AGENT_ENTRY_KEY_SHA256': digest,
              'AGENT_ENTRY_KEY_NOT_BEFORE_MS': str(c['keyNotBeforeMs']),
              'AGENT_ENTRY_KEY_EXPIRES_AT_MS': str(c['keyExpiresAtMs'])}
    private(folder / 'api-agent.env', ''.join(key + '=' + value + '\n' for key, value in values.items()))


def root_https(value):
    """Корневой HTTPS-origin: без пути, query, fragment и userinfo.

    Именно такой адрес принимает штатный транспорт AGENT-HOST: корень
    origin'а, дальше сам дописывает /chat/completions.
    """
    try:
        url = urlsplit(value)
        url.port
    except (ValueError, TypeError):
        return False
    return (url.scheme == 'https' and bool(url.hostname) and url.path in ('', '/')
            and not (url.username or url.password or url.query or url.fragment))


def host_manifest(config, host_profile):
    """Манифест AGENT-HOST оператора: проверка ДО любого внешнего эффекта.

    В режиме root-adapter транспорт агента берёт корень origin'а, поэтому
    адрес модели и адрес бэка обязаны быть корневыми HTTPS-origin'ами, а
    файлы и идентификаторы поставки — литералами. Локаторами секретов
    остаются ровно три поля (engine-подключение, service credential, ключ
    провайдера); их значения не раскрываются и не подменяются литералом.

    Отказ оператора — rc2 NEEDS_ENV: закрытый алфавит stdout CLI не
    расширяется диагностикой поставки.
    """
    if config['host']['routeMode'] != 'root-adapter':
        return None
    manifest = host_profile.get('standHost')
    if not isinstance(manifest, dict):
        raise Refusal('NEEDS_ENV', 2)
    values = host_profile.get('values')
    values = values if isinstance(values, dict) else {}
    model = manifest.get('model')
    model = model if isinstance(model, dict) else {}
    literals = (manifest.get('assignmentRef'), manifest.get('promptFile'), model.get('endpoint'),
                values.get('ports.backendEndpoint'))
    if any(not isinstance(value, str) or not value or value.startswith('env:') for value in literals):
        raise Refusal('NEEDS_ENV', 2)
    if not root_https(values.get('ports.backendEndpoint')):
        raise Refusal('NEEDS_ENV', 2)
    if (not root_https(config['host']['modelEndpoint']) or not root_https(model.get('endpoint'))
            or model.get('endpoint') != config['host']['modelEndpoint']):
        raise Refusal('NEEDS_ENV', 2)
    locators = (values.get('runtime.engineConnectionRef'), values.get('ports.serviceCredentialRef'),
                model.get('credentialRef'))
    if any(not isinstance(value, str) or not HOST_SECRET_LOCATOR.fullmatch(value)
           for value in locators):
        raise Refusal('NEEDS_ENV', 2)
    if not Path(manifest['promptFile']).is_absolute():
        raise Refusal('NEEDS_ENV', 2)
    return manifest


def stand_policy(host_profile):
    """Политика допуска хода стенда из профиля хоста (оператора).

    Без неё кандидат остаётся на прежнем поведении (ход закрыт продуктом).
    Значения политики наружу не печатаются: они живут в приватном файле
    каталога кандидата (0600) и монтируются в контейнер api read-only.
    """
    policy = host_profile.get('standChatPolicy')
    if policy is None:
        return None
    if not isinstance(policy, dict):
        raise Refusal('NEEDS_ENV', 2)
    admission = policy.get('admission')
    roster = policy.get('roster')
    lifecycle = policy.get('runLifecycle')
    if not isinstance(admission, dict) or not isinstance(roster, dict) or not isinstance(lifecycle, dict):
        raise Refusal('NEEDS_ENV', 2)
    for key in ('policyId', 'policyRevision', 'environment', 'versionBundleRef'):
        if not isinstance(admission.get(key), str) or not admission[key]:
            raise Refusal('NEEDS_ENV', 2)
    if admission.get('mode') not in STAND_MODES:
        raise Refusal('NEEDS_ENV', 2)
    if not isinstance(admission.get('maxLength'), int) or not 1 <= admission['maxLength'] <= 16000:
        raise Refusal('NEEDS_ENV', 2)
    if not isinstance(admission.get('intentLifetimeMs'), int) or admission['intentLifetimeMs'] < 1:
        raise Refusal('NEEDS_ENV', 2)
    patterns = admission.get('denyPatterns')
    if admission['mode'] == 'STAND_TEAM':
        if not isinstance(patterns, list) or not patterns or not all(isinstance(item, str) and item for item in patterns):
            raise Refusal('NEEDS_ENV', 2)
    if not isinstance(roster.get('environment'), str) or not roster['environment']:
        raise Refusal('NEEDS_ENV', 2)
    if roster['environment'] != admission['environment']:
        raise Refusal('NEEDS_ENV', 2)
    if not isinstance(roster.get('subjectIds'), list) or not all(isinstance(item, str) for item in roster['subjectIds']):
        raise Refusal('NEEDS_ENV', 2)
    if not isinstance(lifecycle.get('versionBundleRef'), str) or not lifecycle['versionBundleRef']:
        raise Refusal('NEEDS_ENV', 2)
    if lifecycle['versionBundleRef'] != admission['versionBundleRef']:
        raise Refusal('NEEDS_ENV', 2)
    if not isinstance(lifecycle.get('claimLifetimeMs'), int) or not 1 <= lifecycle['claimLifetimeMs'] <= 3600000:
        raise Refusal('NEEDS_ENV', 2)
    if not isinstance(lifecycle.get('maxActiveClaims'), int) or not 1 <= lifecycle['maxActiveClaims'] <= 1000:
        raise Refusal('NEEDS_ENV', 2)
    return policy


def renewal_layer(folder):
    """Слой продления (261) в каталоге кандидата: план compose.renewal.yml.

    Нет плана — None: путь без слоя продления. В deploy-контуре adapter
    при agentConfigFile этого случая не остаётся: без renewalSecretFile
    агентный контур отсечён на deploy-шве до первого up (NEEDS_ENV,
    check_agent_renewal адаптера), план материализуется раньше слоя
    агента; None остаётся путём standalone-вызовов CLI вне adapter
    (клетки 257, ручной запуск оператора без плана).
    """
    path = Path(folder) / RENEWAL_OVERLAY
    if not path.is_file():
        return None
    try:
        document = yaml.safe_load(path.read_text())
    except (OSError, yaml.YAMLError):
        return None
    return document if isinstance(document, dict) else {}


def renewal_api(plan):
    """Сервис api плана продления (пустой словарь, если его нет)."""
    services = plan.get('services', {}) if isinstance(plan, dict) else {}
    api = services.get('api', {}) if isinstance(services, dict) else {}
    return api if isinstance(api, dict) else {}


def apply_renewal(api, plan):
    """Loader продления поверх команды api и сохранение полей слоя.

    Команда api становится загрузчиком продления поверх исходной
    (stand-entry 257); секрет, монтирование загрузчика, непривилегированный
    uid:gid и зависимость от завершившегося renewal-bootstrap сохраняются
    из плана продления: compose.agent.yml не перетирает loader слоя (И2/И4).
    """
    renewal = renewal_api(plan)
    check_renewal_secret(plan)
    api['command'] = ['node', RENEWAL_MOUNT + '/runtime.cjs', 'api', '--', *api.get('command', [])]
    for key in ('user', 'secrets'):
        if renewal.get(key):
            api[key] = renewal[key]
    if renewal.get('volumes'):
        api['volumes'] = list(renewal['volumes']) + list(api.get('volumes', []))
    if renewal.get('depends_on'):
        api['depends_on'] = {**renewal['depends_on'], **api.get('depends_on', {})}


def check_renewal_secret(plan):
    """Секрет слоя продления доступен контейнеру api — предпосылка
    готовности агентного контура.

    Секрет продления — приватный файл оператора (0600): если он не
    объявлен или доступен не только владельцу, api кандидата поднялся бы
    без канала продления (тихое отключение) — NEEDS_ENV (И2/И3).
    """
    locator = plan.get('secrets', {}) if isinstance(plan, dict) else {}
    if not isinstance(locator, dict):
        return
    for name, item in locator.items():
        path = item.get('file') if isinstance(item, dict) else None
        if not path:
            continue
        try:
            mode = os.stat(path).st_mode & 0o777
        except OSError:
            raise Refusal('NEEDS_ENV', 2) from None
        if mode & 0o077:
            raise Refusal('NEEDS_ENV', 2)


def overlay_document(c, folder, policy, manifest=None):
    """Слой кандидата: сервис агента, его bootstrap и вход агента в api.

    Агент — без ports и host network, только сеть кандидата; профиль хоста
    монтируется read-only; healthcheck — поставленная healthCommand; api
    healthy и agent-bootstrap completed предшествуют worker'у (И1).
    """
    host = c['host']
    overlay = {'services': {
        'agent': {'image': host['image'], 'command': host['command'], 'restart': 'no',
                  'env_file': [str(folder / 'service.env'), str(folder / 'engine.env'), c['llmEnvFile']],
                  'environment': {'AGENT_CONFIG_FILE': '/run/agent/profile.json',
                                  'AGENT_STAND_LLM_POLICY_JSON': json.dumps(c.get('llmPolicy', {}))},
                  'volumes': [c['profileFile'] + ':/run/agent/profile.json:ro'],
                  'healthcheck': {'test': ['CMD', *host['healthCommand']], 'interval': '5s',
                                  'timeout': '5s', 'retries': 12},
                  'depends_on': {'api': {'condition': 'service_healthy'},
                                 'agent-bootstrap': {'condition': 'service_completed_successfully'}},
                  'networks': ['stend']},
        'agent-bootstrap': {'image': host['image'], 'command': host['bootstrapCommand'],
                            'env_file': [c['migrationEnvFile'], str(folder / 'engine.env')], 'restart': 'no',
                            'depends_on': {'pg': {'condition': 'service_healthy'}}, 'networks': ['stend']},
        'api': {'env_file': plan_api_env(c) + [str(folder / 'api-agent.env')]}}}
    if policy is not None:
        # Точка входа стенда вне репо бэка: политика допуска хода — параметр
        # start(), а не ENV (R-1036); обёртка и политика — файлы кандидата.
        try:
            entry = STAND_ENTRY.read_text()
        except OSError:
            raise Refusal('NEEDS_ENV', 2) from None
        private(folder / STAND_POLICY_NAME, json.dumps(policy) + '\n')
        private(folder / STAND_ENTRY_NAME, entry)
        overlay['services']['api']['command'] = ['node', STAND_MOUNT + '/' + STAND_ENTRY_NAME]
        overlay['services']['api']['environment'] = {'STAND_POLICY_FILE': STAND_MOUNT + '/policy.json'}
        overlay['services']['api']['volumes'] = [
            str(folder / STAND_ENTRY_NAME) + ':' + STAND_MOUNT + '/' + STAND_ENTRY_NAME + ':ro',
            str(folder / STAND_POLICY_NAME) + ':' + STAND_MOUNT + '/policy.json:ro']
        # 261: loader продления оборачивает СВОЙ окончательный stand-entry,
        # а поля слоя (secret/mount/depends_on/uid) сохраняются (И4). В
        # deploy-контуре adapter при agentConfigFile план обязан быть:
        # отсутствие renewalSecretFile отсечено до первого up, так что
        # отсутствие плана здесь — не допустимая готовность агентного
        # контура.
        plan = renewal_layer(folder)
        if plan is not None:
            apply_renewal(overlay['services']['api'], plan)
    if manifest is not None:
        # Манифест AGENT-HOST: приватный файл каталога кандидата (0600),
        # подключается в контейнер агента read-only. Исходный операторский
        # profileFile при этом не меняется и остаётся AGENT_CONFIG_FILE.
        path = folder / HOST_FILE_NAME
        private(path, json.dumps(manifest) + '\n')
        overlay['services']['agent']['environment']['AGENT_HOST_FILE'] = HOST_MOUNT
        overlay['services']['agent']['volumes'].append(str(path) + ':' + HOST_MOUNT + ':ro')
    return overlay


def prepare(c, host_profile, manifest=None):
    """Материализация кандидата с агентом: файлы, слой, bootstrap, аудит, up.

    Файлы кандидата: compose.agent.yml, service.env, engine.env, api-agent.env
    (каталог 0700, файлы 0600). Ключ провайдера в них не копируется — Compose
    получает только путь к приватному env-файлу (И4).
    """
    folder = Path(c['candidateDir'])
    folder.mkdir(parents=True, exist_ok=True, mode=0o700)
    folder.chmod(0o700)
    host = c['host']
    policy = stand_policy(host_profile)
    token = service_credential(c, folder)
    engine_credentials(c, folder)
    api_agent_env(c, folder, token)
    private(folder / 'compose.agent.yml', yaml.safe_dump(overlay_document(c, folder, policy, manifest)))
    try:
        effective = json.loads(compose(c, 'config', '--format', 'json'))
    except ValueError:
        raise Refusal('AGENT_FAILED') from None
    key = effective.get('services', {}).get('agent', {}).get('environment', {}).get('OPENROUTER_API_KEY')
    if not key:
        raise Refusal('NEEDS_ENV', 2)
    try:
        compose(c, 'run', '--rm', 'agent-bootstrap', reason='ENGINE_FAILED', timeout=BRINGUP_TIMEOUT)
        engine_audit(c)
        compose(c, 'up', '--detach', 'api', 'agent', reason='AGENT_FAILED', timeout=BRINGUP_TIMEOUT)
    except Refusal:
        # Частичный prepare убирает адресно ТОЛЬКО своего агента; первичный
        # отказ и его rc сохраняются (И7).
        try:
            compose(c, 'stop', 'agent', reason='AGENT_FAILED')
        except Refusal:
            pass
        raise


def probe(c):
    """Проба: health + отрицательный анонимный контроль + credential-bound check.

    Проба не вызывает модель и не создаёт пользовательский turn (И5).
    """
    host = c['host']
    compose(c, 'exec', '-T', 'agent', *host['healthCommand'], reason='HEALTH_FAILED')
    try:
        compose(c, 'exec', '-T', '-e', host['serviceEnvName'] + '=', 'agent', *host['checkCommand'],
                reason='AUTH_FAILED')
    except Refusal:
        pass
    else:
        raise Refusal('AUTH_FAILED')
    compose(c, 'exec', '-T', 'agent', *host['checkCommand'], reason='AUTH_FAILED')


def http(c, path, body=None, headers=None):
    """HTTP к бэку кандидата: тело — JSON, секрет — в теле запроса, не в argv."""
    request = urllib.request.Request(
        c['backendUrl'] + path,
        data=None if body is None else json.dumps(body).encode(),
        headers={'Content-Type': 'application/json', **(headers or {})})
    try:
        with urllib.request.urlopen(request, timeout=c['timeoutSeconds']) as response:
            return json.loads(response.read()), dict(response.headers)
    except Exception:
        raise Refusal('CHAT_FAILED') from None


def response_object(value):
    """Форма ответа бэка: JSON-объект.

    Форму тела задаёт внешний сервер: валидный JSON не той формы — именованный
    отказ И7, а не исключение наружу (Ф-1).
    """
    if not isinstance(value, dict):
        raise Refusal('FORMAT_CHANGED')
    return value


def response_field(value, name, kind):
    """Поле ответа бэка ожидаемого типа (строка — непустая).

    Иная форма ответа — именованный отказ И7, а не исключение наружу (Ф-1).
    """
    field = value.get(name)
    if type(field) is not kind or (kind is str and not field):
        raise Refusal('FORMAT_CHANGED')
    return field


def header(headers, name):
    """Заголовок ответа по имени — без учёта регистра."""
    for key, value in headers.items():
        if key.lower() == name.lower():
            return value
    raise Refusal('CHAT_FAILED')


def live(c):
    """Живой замер: парольный вход → разговор → ход → ожидание своего ответа.

    Ответ засчитывается только после turn'а того же разговора/операции с
    непустым answer в состоянии ANSWERED/GENERAL; 202/PENDING, чужой turn и
    пустой ответ — именованный отказ (И6).

    Формы ответов бэка проверяются на шве: валидный JSON не той формы —
    именованный отказ И7, а не исключение наружу (Ф-1).
    """
    probe(c)
    password = Path(c['passwordFile']).read_text().rstrip('\n')
    sign_in, _ = http(c, '/api/auth/sign-in/email', {'email': c['email'], 'password': password})
    token = response_field(response_object(sign_in), 'token', str)
    auth = {'Authorization': 'Bearer ' + token, 'Origin': c['backendUrl'],
            CONTRACT_HEADER: CONTRACT_VALUE, 'X-Scope-Id': c['scopeId']}
    payload = {'locale': 'de-DE', 'origin': 'DIRECT', 'notice_exposure_ids': c['noticeExposureIds']}
    conversation_id = str(uuid.uuid4())
    conversation, headers = http(c, '/v1/harness/conversations', payload,
                                 {**auth, 'X-Command-Id': conversation_id,
                                  'Idempotency-Key': conversation_id})
    created = response_object(conversation)
    cid = response_field(created, 'id', str)
    generation = response_field(created, 'generation', int)
    client = str(uuid.uuid4())
    message = 'Synthetic stand check ' + str(uuid.uuid4())
    turn_command = str(uuid.uuid4())
    receipt, _ = http(c, '/v1/harness/conversations/' + cid + '/turns',
                      {'channel': TEXT_CHANNEL, 'client_turn_id': client,
                       'generation': generation, 'text': message},
                      {**auth, 'If-Match': header(headers, 'ETag'), 'X-Command-Id': turn_command,
                       'Idempotency-Key': turn_command})
    operation = response_field(response_object(receipt), 'id', str)
    deadline = time.monotonic() + c['timeoutSeconds']
    while time.monotonic() < deadline:
        page, _ = http(c, '/v1/harness/conversations/' + cid + '/turns', headers=auth)
        for turn in response_field(response_object(page), 'items', list):
            if not isinstance(turn, dict):
                raise Refusal('FORMAT_CHANGED')
            match = (turn.get('client_turn_id') == client and turn.get('operation_id') == operation and
                     turn.get('conversation_id') == cid and turn.get('text') == message)
            if not match:
                continue
            if turn.get('state') == 'ANSWERED' and turn.get('admission') == 'GENERAL':
                answer = turn.get('answer')
                if isinstance(answer, str) and answer.strip():
                    return
            if turn.get('state') in ('FAILED', 'BUDGET_EXHAUSTED', 'CANCELLED'):
                raise Refusal('LLM_FAILED')
        time.sleep(0.01)
    raise Refusal('LLM_FAILED')


def load_profile(path):
    """Профиль оператора: канон грамматики, приватные файлы, окно ключа."""
    document = json.loads(path.read_text(), object_pairs_hook=strict_pairs, parse_constant=reject_constant)
    schema = json.loads(SCHEMA.read_text())
    jsonschema.Draft202012Validator(schema, format_checker=jsonschema.FormatChecker()).validate(document)
    for key in PRIVATE_FILES:
        target = Path(document[key])
        if not target.is_file() or target.is_symlink() or target.stat().st_mode & 0o777 != 0o600:
            raise Refusal('NEEDS_ENV', 2)
    if document['project'].startswith('stand-f0'):
        raise Refusal('FORMAT_CHANGED')
    if document['keyExpiresAtMs'] <= document['keyNotBeforeMs']:
        raise Refusal('FORMAT_CHANGED')
    host = document['host']
    if host['routeMode'] == 'native-prefix' and host['modelEndpoint'] != document['providerEndpoint']:
        raise Refusal('NEEDS_ENV', 2)
    host_profile = json.loads(Path(document['profileFile']).read_text(), object_pairs_hook=strict_pairs)
    if not isinstance(host_profile, dict):
        raise Refusal('NEEDS_ENV', 2)
    if host_profile.get('standLlmPolicy', {}) != document.get('llmPolicy', {}):
        raise Refusal('NEEDS_ENV', 2)
    return document, host_profile


def main(argv=None):
    """Точка входа CLI: prepare|probe|live --config ABS_JSON."""
    parser = argparse.ArgumentParser()
    parser.add_argument('operation', choices=('prepare', 'probe', 'live'))
    parser.add_argument('--config', required=True)
    args = parser.parse_args(argv)
    try:
        document, host_profile = load_profile(Path(args.config))
        # Поставка AGENT-HOST проверяется ДО любого внешнего эффекта: отказ
        # оператора не оставляет ни файлов кандидата, ни процессов.
        manifest = host_manifest(document, host_profile)
        if args.operation == 'prepare':
            prepare(document, host_profile, manifest)
        elif args.operation == 'probe':
            probe(document)
        else:
            live(document)
        print(RESULTS[args.operation])
        return 0
    except Refusal as error:
        print('NEEDS_ENV: AGENT_ENV' if error.rc == 2 else 'RED: ' + error.reason)
        return error.rc
    except (OSError, ValueError, KeyError, TypeError, jsonschema.ValidationError):
        # Форма профиля оператора и файлов кандидата вне схемы — закрытый
        # отказ И7. Формы швов Ф-1 проверяются на шве, поэтому перехват не
        # расширен; SystemExit/KeyboardInterrupt (BaseException) не глотаются.
        print('RED: FORMAT_CHANGED')
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
