#!/usr/bin/env python3
"""254 STEND-AVTO — production adapter развёртывания (Compose/browser/proxy).

И7: фикстурный adapter фикстуры 254 доказывает только границу внешнего
эффекта; production adapter — настоящий: сборка выбранного SHA, кандидатный
Compose-контур со своим проектом/сетью/томом/портом, настоящий браузерный
вход и публикация upstream.

Шов: stdin — {version, operation, target:{back,mob}}; stdout — ровно
{version, ok, reason, candidate}. Больше в stdout ничего не пишется; stderr
adapter'а — диагностика оператора, а НЕ публичный отчёт (И3).

Параметры развёртывания — приватный файл оператора (deploy.json по
deploy.schema.json), путь к нему в STEND_AVTO_DEPLOY; путь config'а
реконсиляции приходит в STEND_AVTO_CONFIG (его ставит рантайм). Нет среды
(нет файла параметров, нет браузера, нет Docker) — NEEDS_ENV: нечем мерить —
это не успех и не пойманный дефект (И3/И4).
"""
import hashlib
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

try:
    import jsonschema
except ImportError:  # среда без валидатора грамматики — измерять нечем
    jsonschema = None

HERE = Path(__file__).resolve().parent
RUNTIME = HERE.parent
DEPLOY_SCHEMA = HERE / 'deploy.schema.json'
COMPOSE_SOURCE = RUNTIME / 'compose/docker-compose.candidate.yml'
CADDY_SOURCE = RUNTIME / 'compose/Caddyfile.candidate'
LOGIN_PROBE = RUNTIME / 'probe/login_home.cjs'
READY_TIMEOUT = 180
READY_STEP = 3
# 257 (STEND-AGENT): слой агента — отдельный opt-in контур поверх кандидата
# 254. CLI агента лежит рядом с adapter'ом (agent/stend_agent.py); он
# материализует профиль выбранного кандидата и поднимает/проверяет агента.
# Без поля agentConfigFile в файле параметров прежняя ветвь 254 неизменна.
AGENT_CLI = RUNTIME / 'agent/stend_agent.py'
AGENT_TIMEOUT = 1800
# 261 (STEND-RENEWAL): слой продления допусков — кандидатный API получает
# штатные пулы lifecycle190 через приватный файл секрета. Модуль продления
# (agent/renewal.py) — тот же код, что и CLI оператора; отдельный
# установщик, daemon и таймер не нужны. Файл плана лежит в каталоге
# кандидата (identity выбранной пары SHA) и входит в команды этого
# кандидата. Для агентного контура (agentConfigFile) файл секрета —
# обязательная предпосылка: без renewalSecretFile агентный deploy не
# является готовностью (NEEDS_ENV до первого up).
RENEWAL_MODULE = RUNTIME / 'agent/renewal.py'
RENEWAL_OVERLAY = 'compose.renewal.yml'
# R-1036: Dockerfile бэка копирует только server/ app/, а .dockerignore режет
# docs/ — без слоя семейство /v1/harness/* в образе кандидата не опубликовано.
# Слой собирается отдельным контекстом: каталог chat-m1 выбранного SHA бэка
# плюс FROM образа кандидата.
CHAT_CONTRACT = 'docs/contracts/chat-m1'
CHAT_TARGET = '/app/docs/contracts/chat-m1'
# И10: синтетический sink — ВНУТРИ контейнера api и только на время посева;
# override-файл compose с каналом synthetic — в приватном каталоге кандидата.
SEED_SINK = '/tmp/stend-seed-sink.jsonl'
SEED_OVERRIDE = 'compose.seed.yml'
# И12: ключи приватного файла почты оператора (рабочий канал provider).
EMAIL_ENV_KEYS = ('AUTH_EMAIL_CHANNEL', 'BREVO_API_KEY', 'BREVO_SENDER_EMAIL',
                  'BREVO_SENDER_NAME', 'BREVO_REPLY_TO')
# И12: канон разрешения конфигурации — тот же Compose, что поднимает
# кандидат: `docker compose ... config --format json` отдаёт эффективные
# значения сервиса api (оба env_file кандидата, приоритет environment).
# Второй разбор dotenv (util.parseEnv) НЕ используется: его семантика
# интерполяции отличается от семантики Compose, и он принимает непустым
# значение, которое Compose увидит пустым.
# Слоты портов кандидата: слот выводится из пары SHA, диапазоны — свои,
# порты станции (файл параметров оператора) в них не попадают. Пространство
# слотов — 20000 на диапазон: разные пары SHA МОГУТ делить один слот. Захват
# слота опубликованного контура закрывает check_published_slot: при совпадении
# слотов stage отказывает STAGE_FAILED до внешнего Compose up; повтор той же
# identity (та же пара SHA) принимается (И3).
CANDIDATE_API_BASE = 20000
CANDIDATE_PREVIEW_BASE = 40000
CANDIDATE_SLOTS = 20000
# Неявные порты URL станции: без явного порта в адресе действует порт
# схемы (HTTP — 80, HTTPS — 443).
DEFAULT_URL_PORTS = {'http': 80, 'https': 443}


class NeedsEnv(Exception):
    """Среды измерения нет — NEEDS_ENV."""


class PhaseFailed(Exception):
    """Фаза не удалась — закрытая причина фазы."""

    def __init__(self, reason):
        super().__init__(reason)
        self.reason = reason


def note(message):
    """Диагностика оператора — только в stderr, наружу не попадает."""
    print(message, file=sys.stderr)


def load_deploy():
    """Приватные параметры развёртывания оператора (валидируются по схеме)."""
    if jsonschema is None:
        raise NeedsEnv('нет jsonschema')
    path = os.environ.get('STEND_AVTO_DEPLOY', '')
    if not path:
        raise NeedsEnv('нет STEND_AVTO_DEPLOY')
    try:
        document = json.loads(Path(path).read_text())
    except (OSError, ValueError) as error:
        raise NeedsEnv('файл параметров не читается') from error
    schema = json.loads(DEPLOY_SCHEMA.read_text())
    try:
        jsonschema.Draft202012Validator(schema).validate(document)
    except jsonschema.ValidationError as error:
        raise NeedsEnv('файл параметров не по схеме') from error
    check_station_ports(document)
    for key, value in document.get('apiEnv', {}).items():
        if '\n' in value or '\r' in value:
            raise NeedsEnv('значение окружения с переводом строки: ' + key)
    return document


def check_station_ports(document):
    """Параметры станции должны быть согласованы: порт в URL — тот же, что
    объявлен (явный порт в адресе или неявный порт схемы 80/443), и ни один
    порт станции не попадает в слоты кандидата (иначе кандидат занял бы адрес
    станции) — развёртывание не измеряемо."""
    for key, port_key in (('apiUrl', 'apiPort'), ('previewUrl', 'previewPort')):
        try:
            parts = urllib.parse.urlsplit(document[key])
            explicit = parts.port
        except ValueError as error:
            raise NeedsEnv('адрес станции не разбирается: ' + document[key]) from error
        default = DEFAULT_URL_PORTS.get(parts.scheme)
        if default is None:
            raise NeedsEnv('неизвестная схема адреса станции: ' + document[key])
        port = default if explicit is None else explicit
        if port != document[port_key]:
            raise NeedsEnv('порт в URL станции не совпадает с объявленным портом')
    for port in (document['apiPort'], document['previewPort']):
        if CANDIDATE_API_BASE <= port < CANDIDATE_API_BASE + CANDIDATE_SLOTS:
            raise NeedsEnv('порт станции попадает в диапазон слотов кандидата')
        if CANDIDATE_PREVIEW_BASE <= port < CANDIDATE_PREVIEW_BASE + CANDIDATE_SLOTS:
            raise NeedsEnv('порт станции попадает в диапазон слотов кандидата')


def load_config():
    """Config реконсиляции (тот же файл, что у рантайма) — для входа/секрета."""
    path = os.environ.get('STEND_AVTO_CONFIG', '')
    if not path:
        raise NeedsEnv('нет STEND_AVTO_CONFIG')
    try:
        return json.loads(Path(path).read_text())
    except (OSError, ValueError) as error:
        raise NeedsEnv('config не читается') from error


def run(argv, reason, cwd=None, env=None, timeout=1800, closed=False):
    """Внешний вызов: ненулевой rc — именованный отказ фазы.

    Закрытый режим (closed=True) — вторичный путь возврата рабочего канала
    (И10, граница R-1000): наружу не выходят ни argv внешней команды, ни её
    stdout/stderr, ни текст исключения, ни цепочка __cause__/__context__ —
    остаются только тип отказа и имя причины. Первичные (операторские) пути
    не меняются: их диагностика оператора (argv и stderr внешней команды) в
    stderr остаётся — она принадлежит первичному отказу, а не вторичному.
    """
    try:
        result = subprocess.run(argv, cwd=cwd, env=env, text=True,
                                capture_output=True, timeout=timeout)
    except subprocess.TimeoutExpired as error:
        if closed:
            raise PhaseFailed(reason) from None
        raise PhaseFailed(reason) from error
    except OSError as error:
        if closed:
            raise NeedsEnv('внешняя команда недоступна') from None
        raise NeedsEnv('нет внешней команды: ' + argv[0]) from error
    if result.returncode:
        if closed:
            raise PhaseFailed(reason) from None
        note(' '.join(argv) + ' → rc=' + str(result.returncode) + '\n' + result.stderr[-2000:])
        raise PhaseFailed(reason)
    return result


def git_checkout(repo, sha):
    """Выбранный SHA — без latest и без произвольного checkout (И3)."""
    run(['git', '-C', repo, 'checkout', '--detach', '--force', sha], 'BUILD_FAILED')


def render(text, values):
    """Подстановка ${ПЕРЕМЕННАЯ} в шаблон compose/конфигурации."""
    for key, value in values.items():
        text = text.replace('${' + key + '}', str(value))
    return text


def build(deploy, target):
    """Сборка выбранной пары: backend-образ из Dockerfile выбранного SHA и
    web-export мобильного выбранного SHA (EXPO_PUBLIC_API_MODE=http).

    И9: export исполняется в mobileRoot (корень приложения выбранного моба),
    Metro cache — частный для этой сборки (свой каталог на выпуск, не общий
    между кандидатами).
    И11: export печёт origin ПРЕВЬЮ кандидата: браузер ходит в API своего
    кандидата через его Caddy, междоменного вызова порта API нет.
    """
    back, mob = deploy['backCheckout'], deploy['mobCheckout']
    git_checkout(back, target['back'])
    git_checkout(mob, target['mob'])
    image = deploy['image'] + ':' + target['back']
    run(['docker', 'build', '--tag', image, back], 'BUILD_FAILED', timeout=3600)
    values = compose_values(deploy, target, image)
    web = Path(values['WEB_DIR'])
    folder = web.parent
    (folder / 'tmp').mkdir(parents=True, exist_ok=True)
    if deploy.get('agentConfigFile'):
        # R-1036: слой описания чата публикует семейство /v1/harness/* в
        # образе кандидата — без него принятый ход закрыт продуктом.
        build_chat_layer(deploy, image, folder)
    environment = dict(os.environ)
    environment.update({
        'EXPO_PUBLIC_API_MODE': 'http',
        'EXPO_PUBLIC_API_URL': candidate_url(values, 'previewUrl'),
        'TMPDIR': str(folder / 'tmp'),
    })
    run(['npx', '--yes', 'expo', 'export', '--platform', 'web',
         '--output-dir', str(web)], 'BUILD_FAILED', cwd=deploy['mobileRoot'],
        env=environment, timeout=3600)
    # Версия кандидата видна по публичному адресу: exact-пара проверяется
    # браузером до входа (И4).
    version = web / '__stend' / 'version.json'
    version.parent.mkdir(parents=True, exist_ok=True)
    version.write_text(json.dumps({'back': target['back'], 'mob': target['mob']}) + '\n')
    return image


def candidate_identity(target):
    """Идентичность кандидата: пара SHA (back+mob) — уникальна на выпуск.

    От пары зависят проект, сеть, том, порты и каталоги кандидата: выпуск
    следующий не занимает ресурсы действующего контура (И3).
    """
    return hashlib.sha256((target['back'] + target['mob']).encode()).hexdigest()


def candidate_image(deploy, target):
    """Образ кандидата: базовый или со слоем описания чата (R-1036).

    Слой описания чата нужен только слою агента (257): ветвь 254 собирает и
    поднимает прежний образ побайтно.
    """
    image = deploy['image'] + ':' + target['back']
    return image + '-chatm1' if deploy.get('agentConfigFile') else image


def build_chat_layer(deploy, image, folder):
    """Слой описания чата: отдельный контекст сборки поверх образа кандидата.

    Dockerfile бэка копирует только server/ app/, а .dockerignore режет docs/ —
    описание чата (docs/contracts/chat-m1) в образе отсутствует, и семейство
    /v1/harness/* не опубликовано. Контекст слоя — копия этого каталога
    выбранного SHA бэка; Dockerfile слоя: FROM <образ кандидата> + COPY
    chat-m1 /app/docs/contracts/chat-m1. Источника нет — именованный отказ
    фазы: кандидат без опубликованного описания чата не поднимается.
    """
    source = Path(deploy['backCheckout']) / CHAT_CONTRACT
    if not source.is_dir():
        raise PhaseFailed('BUILD_FAILED')
    context = folder / 'chat-layer'
    shutil.copytree(source, context / 'chat-m1', dirs_exist_ok=True)
    (context / 'Dockerfile').write_text(
        'FROM ' + image + '\nCOPY chat-m1 ' + CHAT_TARGET + '\n')
    run(['docker', 'build', '--tag', image + '-chatm1', str(context)],
        'BUILD_FAILED', timeout=3600)


def candidate_slot(identity):
    """Порт-слот кандидата из идентичности (свой диапазон, не порты F0)."""
    return int(identity[:8], 16) % CANDIDATE_SLOTS


def published_identity(upstream):
    """Идентичность контура, опубликованного в итоговом upstream.

    Пустая строка — upstream опубликован не этой обвязкой (или его нет):
    тогда сверять слоты не с чем.
    """
    try:
        text = Path(upstream).read_text()
    except OSError:
        return ''
    marker = '# identity='
    for line in text.splitlines():
        if line.startswith(marker):
            return line[len(marker):].split(' ')[0]
    return ''


def check_published_slot(deploy, values):
    """Кандидат не занимает порт-слот опубликованного контура (И3).

    Опубликованный контур и новый кандидат — разные пары SHA; совпадение
    слотов означало бы, что новый выпуск перехватил бы адрес действующего.
    Совпадение отказывается ИМЕНОВАННО, а не проходит молча.
    """
    published = published_identity(deploy['upstreamFile'])
    if not published or published == values['IDENTITY']:
        return
    if candidate_slot(published) == candidate_slot(values['IDENTITY']):
        note('порт-слот совпал с опубликованным контуром: ' + published)
        raise PhaseFailed('STAGE_FAILED')


def compose_values(deploy, target, image):
    """Значения подстановки шаблона compose — свои сеть/том/порт, не F0.

    Идентичность пары SHA даёт кандидату собственные проект, сеть, том,
    порты и каталоги: следующий выпуск не затирает действующий (И3).
    """
    identity = candidate_identity(target)
    slot = candidate_slot(identity)
    project = deploy['project'] + '-' + identity
    folder = Path(deploy['buildDir']) / identity
    return {
        'PROJECT': project,
        'NETWORK': project + '-net',
        'VOLUME': project + '-pgdata',
        'IMAGE': image,
        'API_PORT': CANDIDATE_API_BASE + slot,
        'PREVIEW_PORT': CANDIDATE_PREVIEW_BASE + slot,
        'CADDY_CONFIG': str(folder / 'Caddyfile.candidate'),
        'WEB_DIR': str(folder / 'web'),
        'API_ENV_FILE': str(folder / 'api.env'),
        # И8/И9: внеобразные входы приходят read-only bind-монтированием из
        # выбранного checkout'а бэка — adapter доставляет сам путь.
        'BACK_CHECKOUT': deploy.get('backCheckout', ''),
        # И9/И12: узкая роль API и приватный файл почты оператора (только путь).
        'API_ROLE_NAME': deploy.get('apiRoleName', ''),
        'API_ROLE_PASSWORD': deploy.get('apiRolePassword', ''),
        'EMAIL_ENV_FILE': deploy.get('emailEnvFile', ''),
        'PG_USER': deploy['pgUser'],
        'PG_DB': deploy['pgDb'],
        'PG_PASSWORD': deploy['pgPassword'],
        'IDENTITY': identity,
        'BACK_SHA': target['back'],
        'MOB_SHA': target['mob'],
    }


def candidate_url(values, key):
    """URL кандидата: кандидат публикуется на loopback станции (compose
    binds 127.0.0.1), порт — слот идентичности пары SHA."""
    port = values['API_PORT'] if key == 'apiUrl' else values['PREVIEW_PORT']
    return 'http://127.0.0.1:' + str(port)


def candidate_environment(deploy, values):
    """Окружение кандидатного backend: операторские значения плюс адрес
    кандидата (BASE_URL) и его origin в списке разрешённых (И4).

    Список разрешённых — перечень точных origin через запятую (грамматика
    продукта); origin кандидата добавляется всегда: проба ходит с адреса
    превью кандидата, а не со станции.

    И11: к операторским origin добавляются origin кандидата и ВНЕШНИЙ origin
    согласованного previewUrl — владелец открывает стенд снаружи, через
    именованный tunnel, и этот origin обязан быть разрешён.
    И11/И9: BASE_URL кандидата — origin его превью: API публикуется через
    Caddy кандидата (same-origin), а не отдельным портом API.
    И12: рабочий канал почты — provider; значения Brevo приходят вторым
    env_file (в дерево попадает только путь к приватному файлу).
    И9: API доверяет своему Caddy — явный TRUSTED_PROXIES.
    """
    environment = dict(deploy.get('apiEnv', {}))
    origins = [item.strip() for item in environment.get('ALLOWED_ORIGINS', '').split(',')
               if item.strip()]
    url = urllib.parse.urlsplit(deploy.get('previewUrl') or candidate_url(values, 'previewUrl'))
    origins += [candidate_url(values, 'previewUrl'), url.scheme + '://' + url.netloc]
    environment['ALLOWED_ORIGINS'] = ','.join(dict.fromkeys(origins))
    environment['BASE_URL'] = candidate_url(values, 'previewUrl')
    environment['AUTH_EMAIL_CHANNEL'] = 'provider'
    environment['TRUSTED_PROXIES'] = '172.16.0.0/12,127.0.0.1'
    return environment


def agent_profile(deploy, values):
    """Профиль агента оператора + идентичность выбранного кандидата.

    Профиль — доверенный приватный ввод оператора (не команда пользователя):
    CLI агента сам проверяет его по своему profile.schema.json и материализует
    файлы кандидата. Идентичность кандидата (каталог, план, проект, адрес
    API) подставляется из ВЫБРАННОЙ пары SHA, а не из прежнего active.
    """
    profile = json.loads(Path(deploy['agentConfigFile']).read_text())
    folder = Path(values['WEB_DIR']).parent
    profile.update(candidateDir=str(folder),
                   composeFile=str(folder / 'compose.candidate.yml'),
                   project=values['PROJECT'],
                   backendUrl=candidate_url(values, 'apiUrl'))
    return profile


def invoke_agent(deploy, values, operation):
    """Вызов CLI агента: rc2 — NeedsEnv, иной отказ — PhaseFailed.

    Вызов закрытый: stdout/stderr дочернего процесса в stderr adapter'а не
    копируются (в них могут быть приватные значения оператора), наружу
    уходит только имя причины. Конфиг кандидата — приватный файл 0600.
    """
    reason = 'STAGE_FAILED' if operation == 'prepare' else 'READY_FAILED'
    folder = Path(values['WEB_DIR']).parent
    path = folder / 'agent-config.json'
    path.write_text(json.dumps(agent_profile(deploy, values)))
    os.chmod(path, 0o600)
    try:
        result = subprocess.run(['python3', str(AGENT_CLI), operation, '--config', str(path)],
                                capture_output=True, text=True, timeout=AGENT_TIMEOUT)
    except subprocess.TimeoutExpired:
        raise PhaseFailed(reason) from None
    except OSError:
        raise NeedsEnv('нет CLI агента стенда') from None
    if result.returncode == 2:
        raise NeedsEnv('агент стенда: нет среды')
    if result.returncode:
        raise PhaseFailed(reason)


def stage(deploy, target, image):
    """Кандидатный контур: свой проект, своя сеть, свой том, свои порты.

    План, окружение и каталоги лежат в каталоге кандидата (идентичность
    пары SHA) — выпуски не затирают друг друга (И3).
    """
    # 261: предпосылка агентного контура — до материализации каталога
    # кандидата и до любых внешних операций (первая из них — Compose up).
    check_agent_renewal(deploy)
    values = compose_values(deploy, target, image)
    check_published_slot(deploy, values)
    folder = Path(values['WEB_DIR']).parent
    folder.mkdir(parents=True, exist_ok=True)
    os.chmod(folder, 0o700)
    # Диагностика оператора: адреса кандидата (нужны станционному front).
    note('кандидат identity=' + values['IDENTITY'] + ' project=' + values['PROJECT'] +
         ' api=' + str(values['API_PORT']) + ' preview=' + str(values['PREVIEW_PORT']))
    # Окружение кандидатного backend: операторские значения плюс адреса
    # кандидата — файл приватный, в compose попадает через env_file.
    env_file = Path(values['API_ENV_FILE'])
    env_file.write_text(''.join(
        key + '=' + value + '\n'
        for key, value in sorted(candidate_environment(deploy, values).items())))
    os.chmod(env_file, 0o600)
    rendered = folder / 'compose.candidate.yml'
    rendered.write_text(render(COMPOSE_SOURCE.read_text(), values))
    caddy = Path(values['CADDY_CONFIG'])
    caddy.write_text(render(CADDY_SOURCE.read_text(), values))
    command = ['docker', 'compose', '--project-name', values['PROJECT'],
               '--file', str(rendered)]
    # 257: слой агента — отдельный opt-in контур поверх кандидата: его
    # профиль оператора читается ДО первого up, иначе кандидат поднялся бы
    # без агентного слоя (тихое отключение обязательства) — NEEDS_ENV.
    if deploy.get('agentConfigFile'):
        check_agent_profile(deploy)
    # 261: план продления допусков материализуется ДО первого up того же
    # кандидата, а его файл входит в команды этого кандидата (тот же
    # каталог identity, тот же проект) — слой не теряется последующими
    # операций (И4). Отсутствие renewalSecretFile оставляет прежней только
    # ветвь 254 (без agentConfigFile): агентный контур без секрета продления
    # отсечён выше — check_agent_renewal.
    if deploy.get('renewalSecretFile'):
        prepare_renewal(folder, rendered, deploy['renewalSecretFile'])
        command += ['--file', str(folder / RENEWAL_OVERLAY)]
    # И12: рабочий канал provider проверяется тем же Compose и в том же
    # контексте, что и подъём контура, — до первого внешнего up.
    check_email_env(deploy, command)
    run(command + ['up', '--detach'], 'STAGE_FAILED', timeout=1800)
    # 257: слой агента — отдельный opt-in контур поверх принятого кандидата.
    # CLI агента материализует файлы кандидата (compose.agent.yml и приватные
    # env-файлы), поднимает bootstrap технической схемы и самого агента; его
    # отказ — именованный отказ фазы, кандидат 254 при этом не трогается.
    if deploy.get('agentConfigFile'):
        invoke_agent(deploy, values, 'prepare')


def renewal_module():
    """Модуль продления (261) — тот же код, что и CLI оператора.

    Загружается по пути (adapter и agent лежат в одном дереве поставки,
    sys.path станции не меняется): отдельная копия логики продления не
    заводится (И7).
    """
    spec = importlib.util.spec_from_file_location('stend_renewal_261', RENEWAL_MODULE)
    if spec is None or spec.loader is None:
        raise NeedsEnv('нет модуля продления стенда')
    module = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(module)
    except ImportError as error:
        raise NeedsEnv('нет модуля продления стенда') from error
    return module


def prepare_renewal(folder, compose_file, secret_file):
    """План продления (261): приватные compose.renewal.yml и
    renewal-runtime.cjs в каталоге кандидата.

    Отказ по секрету (нет файла или он доступен не только владельцу) —
    NEEDS_ENV: рабочего канала продления нет. Отказ по форме — именованный
    отказ фазы; значения секрета в диагностику не попадают (И2/И3).
    """
    module = renewal_module()
    try:
        module.prepare({'version': 1, 'candidateDir': str(folder),
                        'composeFile': str(compose_file), 'secretFile': secret_file})
    except module.Refusal as error:
        if error.rc == 2:
            raise NeedsEnv('renewalSecretFile') from None
        raise PhaseFailed('STAGE_FAILED') from None


def check_agent_profile(deploy):
    """Профиль агента оператора читается ДО первого up кандидата.

    Профиль — доверенный приватный ввод оператора: нечитаемый профиль
    означал бы кандидат без агентного слоя (тихое отключение обязательства
    257) — NEEDS_ENV, а не «выполненное обязательство» (И3).

    Читаемости профиля недостаточно для готовности агентного контура:
    продление допусков — его предпосылка (check_agent_renewal), а
    объявленный секрет продления валидируется и материализуется планом
    слоя отдельно (prepare_renewal); приватный файл секрета обязан быть
    доступен контейнеру api (И2/И4).
    """
    path = deploy.get('agentConfigFile', '')
    if not path:
        raise NeedsEnv('нет профиля агента (agentConfigFile)')
    try:
        json.loads(Path(path).read_text())
    except (OSError, ValueError):
        raise NeedsEnv('профиль агента не читается') from None


def check_agent_renewal(deploy):
    """Предпосылка агентного контура (261): канал продления допусков.

    Opt-in агентного контура — agentConfigFile (257); продление допусков —
    обязательная предпосылка ЭТОГО контура, а не отдельная отключаемая
    опция: агент без renewalSecretFile поднимался бы без канала продления
    (тихое отключение обязательства 261). Отсутствие поля — NEEDS_ENV до
    материализации кандидата и до первого up; «прочитали профиль — значит
    renewal готов» fallback'ом не является. Без agentConfigFile поле
    остаётся необязательным: прежняя ветвь 254 неизменна. Путь и значение
    секрета не читаются и не выводятся.
    """
    if deploy.get('agentConfigFile') and not deploy.get('renewalSecretFile'):
        raise NeedsEnv('агентный контур стенда требует renewalSecretFile')


def check_prerequisites(deploy):
    """Предпосылки оператора для кандидатного контура: приватный файл почты
    (рабочий канал provider, И12) и именованный tunnel с приватным токеном
    (И11). Без них нет ни рабочей почты, ни постоянной внешней ссылки —
    NEEDS_ENV, а не «выполненное обязательство».
    """
    check_email_file(deploy)
    check_tunnel(deploy)


def check_email_file(deploy):
    """И12: приватный файл почты оператора — второй env_file кандидата.

    Файл обязан существовать и быть приватным (0600): Compose получает только
    путь, значения в дерево/argv/вывод не попадают. Файла нет или он доступен
    не только владельцу — NEEDS_ENV: рабочего канала provider нет.
    """
    path = deploy.get('emailEnvFile', '')
    if not path:
        raise NeedsEnv('нет приватного файла почты (emailEnvFile)')
    try:
        mode = os.stat(path).st_mode & 0o777
    except OSError as error:
        raise NeedsEnv('нет приватного файла почты') from error
    if mode & 0o077:
        raise NeedsEnv('файл почты доступен не только владельцу')


def check_email_env(deploy, command):
    """И12: рабочий канал provider — эффективные значения того же Compose,
    что поднимает кандидат.

    Значения разрешает сам Compose: `docker compose ... config --format json`
    отдаёт эффективное окружение сервиса api — оба env_file кандидата
    (второй — приватный файл оператора), приоритет `environment` и та же
    интерполяция, что при `up`. Контекст тот же: тот же план, то же окружение
    процесса, тот же project-directory, тот же порядок env_file. Второй разбор
    dotenv не нужен и неверен: он принимает непустым значение, которое Compose
    увидит пустым.

    Требование: `AUTH_EMAIL_CHANNEL` РОВНО `provider`, остальные четыре ключа
    канала — непустые строки. Отказ CLI, неразбираемый или неверный ответ,
    пустое или нестроковое значение — NEEDS_ENV (rc 2) ДО первого внешнего
    stage/up: «выполненное обязательство» не выдаётся. Вывод CLI остаётся в
    памяти и наружу не выводится; значения файла в дерево/argv/журнал не
    попадают — Compose получает только путь.

    Станция, не объявившая приватный файл почты, рабочего канала provider не
    имеет: грамматика файла параметров требует `emailEnvFile`, а предпосылки
    оператора (check_email_file) отвергают такой станции ДО stage — здесь
    канал проверять нечего.
    """
    if not deploy.get('emailEnvFile', ''):
        return
    try:
        result = subprocess.run(command + ['config', '--format', 'json'],
                                capture_output=True, text=True, check=True,
                                timeout=120)
    except (OSError, subprocess.SubprocessError) as error:
        raise NeedsEnv('Compose не разрешил конфигурацию кандидата') from error
    try:
        values = json.loads(result.stdout)['services']['api']['environment']
    except (ValueError, KeyError, TypeError) as error:
        raise NeedsEnv('Compose не вернул конфигурацию кандидата') from error
    if not isinstance(values, dict):
        raise NeedsEnv('Compose не вернул конфигурацию кандидата')
    if any(not isinstance(values.get(key), str) or not values[key]
           for key in EMAIL_ENV_KEYS):
        raise NeedsEnv('в файле почты нет ключей канала provider')
    if values['AUTH_EMAIL_CHANNEL'] != 'provider':
        raise NeedsEnv('в файле почты канал почты не provider')


def check_tunnel(deploy):
    """И11: именованный tunnel стенда и его приватный токен — предпосылка
    оператора; без них постоянной внешней ссылки нет (NEEDS_ENV, а не
    «выполненное обязательство»). Значение токена не читается и не выводится.
    """
    if not deploy.get('tunnelId', ''):
        raise NeedsEnv('не объявлен именованный tunnel стенда (tunnelId)')
    token = deploy.get('tunnelTokenFile', '')
    if not token:
        raise NeedsEnv('не объявлен приватный файл токена tunnel (tunnelTokenFile)')
    try:
        mode = os.stat(token).st_mode & 0o777
    except OSError as error:
        raise NeedsEnv('нет приватного файла токена tunnel') from error
    if mode & 0o077:
        raise NeedsEnv('файл токена tunnel доступен не только владельцу')


def wait_ready(values, timeout=READY_TIMEOUT):
    """Кандидат отвечает /health/ready (И3)."""
    url = candidate_url(values, 'apiUrl').rstrip('/') + '/health/ready'
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        try:
            with urllib.request.urlopen(url, timeout=5) as response:
                if response.status == 200:
                    return
        except (urllib.error.URLError, OSError, ValueError):
            pass
        time.sleep(READY_STEP)
    raise PhaseFailed('READY_FAILED')


def ready(deploy, target):
    """Кандидат поднят и отвечает /health/ready (И3); слой агента — проба.

    257: проба агента (health + служебный контроль) идёт до входа/публикации:
    неготовый агент не допускается к кандидату.
    """
    values = compose_values(deploy, target, deploy['image'] + ':' + target['back'])
    wait_ready(values)
    if deploy.get('agentConfigFile'):
        invoke_agent(deploy, values, 'probe')


def read_secret(path):
    """Пароль учётки — только из приватного secretFile оператора (0600).

    Значение не попадает ни в argv, ни в дерево кандидата, ни в вывод: в
    тело публичного auth-запроса оно уходит по сети (И10).
    """
    try:
        mode = os.stat(path).st_mode & 0o777
    except OSError as error:
        raise NeedsEnv('нет файла секрета') from error
    if mode & 0o077:
        raise NeedsEnv('файл секрета доступен не только владельцу')
    try:
        secret = Path(path).read_text().strip()
    except OSError as error:
        raise NeedsEnv('файл секрета не читается') from error
    if not secret:
        raise NeedsEnv('файл секрета пуст')
    return secret


def parse_json(text):
    """Тело ответа — объект; битое тело — пустой объект (не исключение)."""
    try:
        value = json.loads(text)
    except ValueError:
        return {}
    return value if isinstance(value, dict) else {}


def public_auth(origin, route, payload):
    """Публичный auth-путь кандидата (И10): тело — JSON, секрет — в теле
    запроса, не в argv. Возвращает (статус, тело ответа)."""
    request = urllib.request.Request(
        origin + route, data=json.dumps(payload).encode('utf-8'),
        headers={'content-type': 'application/json'}, method='POST')
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            return response.status, parse_json(response.read().decode('utf-8', 'replace'))
    except urllib.error.HTTPError as error:
        return error.code, parse_json(error.read().decode('utf-8', 'replace'))
    except (urllib.error.URLError, OSError, ValueError) as error:
        raise PhaseFailed('LOGIN_FAILED') from error


def compose_plan(values):
    """Команда compose для кандидата: свой проект и свой план (файл плана
    кандидата — единственный источник адресов его контура)."""
    plan = str(Path(values['WEB_DIR']).parent / 'compose.candidate.yml')
    return ['docker', 'compose', '--project-name', values['PROJECT'],
            '--file', plan]


def seed_channel(values, channel, closed=False):
    """И10: канал почты кандидата на время посева — синтетический, приёмник
    (sink) ВНУТРИ контейнера api; рабочий provider восстанавливается.

    Канал читается продуктом при старте процесса, поэтому переключение —
    пересоздание ТОЛЬКО контейнера api с override-планом (--no-deps); остальной
    контур кандидата не трогается. Значения override — только имя канала и
    путь sink внутри контейнера.

    closed=True — переключение на рабочий канал (путь восстановления): внешний
    вызов не оставляет следов (см. run).
    """
    folder = Path(values['WEB_DIR']).parent
    command = compose_plan(values)
    if channel == 'synthetic':
        environment = {'AUTH_EMAIL_CHANNEL': channel, 'AUTH_EMAIL_SINK': SEED_SINK}
        override = folder / SEED_OVERRIDE
        override.write_text(
            'services:\n  api:\n    environment:\n'
            + ''.join('      ' + name + ': ' + value + '\n'
                      for name, value in environment.items()))
        os.chmod(override, 0o600)
        command += ['--file', str(override)]
    command += ['up', '--detach', '--no-deps', '--force-recreate', 'api']
    run(command, 'LOGIN_FAILED', timeout=900, closed=closed)


def sink_code(values, email):
    """И10: код подтверждения — из синтетического sink ВНУТРИ контейнера api.

    Приёмник продукта — jsonl (одно сообщение на строку). Наружу отдаётся
    только код для нашего адреса; сам sink наружу не выводится.
    """
    result = run(compose_plan(values) + ['exec', '-T', 'api', 'cat', SEED_SINK],
                  'LOGIN_FAILED', timeout=300)
    code = ''
    for line in result.stdout.splitlines():
        message = parse_json(line.strip())
        if not message:
            continue
        if str(message.get('to', '')).lower() != email.lower():
            continue
        if message.get('kind') not in (None, 'verify'):
            continue
        code = str(message.get('code', ''))
    return code


def confirmed_by_signin(origin, email, password):
    """И10: повтор посева на той же БД идемпотентен — уже подтверждённая
    учётка показывает настоящий вход (неподтверждённая — отказ)."""
    status, _ = public_auth(origin, '/api/auth/sign-in/email',
                             {'email': email, 'password': password})
    return status == 200


def restore_provider(values):
    """И10: единственный путь возврата рабочего provider-канала — канал →
    готовность → перечитывание кандидата. Один вызов, без повторов.

    Вызывается из области посева, поэтому охватывает и частично удавшийся
    переключатель: возврат обязателен при ЛЮБОМ исключении посевной части.
    Отказ самого восстановления — отдельный исход (И10, граница R-1000):
    успех посева его не отменяет, первичный отказ он не подменяет.

    Отказ восстановления закрыт (R-1000): все внешние вызовы пути идут в
    закрытом режиме, поэтому ни argv, ни stdout/stderr внешней команды, ни
    текст исключения, ни цепочка __cause__/__context__ наружу не выходят —
    наружу уходит только закрытая отметка вызывающего.
    """
    seed_channel(values, 'provider', closed=True)
    wait_ready_closed(values)
    reload_candidate(values, 'LOGIN_FAILED', closed=True)


def wait_ready_closed(values):
    """Готовность кандидата на закрытом пути восстановления.

    Отказ готовности — единственный отказ восстановления, который приходит не
    из закрытого внешнего вызова, поэтому приводится к закрытому виду здесь:
    наружу выходят только тип отказа и имя причины, но не текст исключения и
    не его цепочка.
    """
    try:
        wait_ready(values)
    except NeedsEnv:
        raise NeedsEnv('рабочий канал не восстановлен') from None
    except PhaseFailed as error:
        raise PhaseFailed(error.reason) from None
    except Exception:
        raise PhaseFailed('READY_FAILED') from None


def seed_robot(deploy, config, target):
    """И10: посев робота — одна и та же подтверждённая учётка из config.email
    на каждой свежей кандидатной БД, публичным auth-путём:
    sign-up → send-verification-email → verify-email.

    Код берётся из синтетического sink ВНУТРИ контейнера и только на время
    посева; рабочий provider-канал восстанавливается и при отказе. Повтор на
    той же БД: код уже выдан (cooldown выдачи), а sink прежнего контейнера
    стёрт пересозданием — подтверждение доказывает публичный вход. Пароль —
    только из secretFile (0600). Никаких вставок sessions, никакой mocked auth
    и никакой новой auth-ветви: только публичные маршруты продукта.

    И10 (область восстановления): зона, где synthetic мог стать активен,
    охватывает всю посевную часть — включая частично удавшийся переключатель
    и исключение сразу после него. Возврат provider (канал → готовность →
    перечитывание) обязателен при ЛЮБОМ исключении этой части, один раз, без
    повторов. После любого отказа browser и публикация не идут.

    Приоритет результата: успех посева и успех восстановления — успех; отказ
    посева при успешном восстановлении — тот же отказ (тип, причина и
    traceback сохраняются); успех посева при отказе восстановления — отказ
    восстановления; отказ посева и отказ восстановления — ИСХОДНЫЙ отказ
    первично (тип/rc/причина сохраняются), вторичный отказ отмечается
    закрытой диагностикой operator'а и первичный отказ не подменяет.
    """
    values = compose_values(deploy, target, deploy['image'] + ':' + target['back'])
    email = config['email']
    password = read_secret(config['secretFile'])
    origin = candidate_url(values, 'apiUrl')
    primary = None
    try:
        seed_channel(values, 'synthetic')
        wait_ready(values)
        reload_candidate(values, 'LOGIN_FAILED')
        status, _ = public_auth(origin, '/api/auth/sign-up/email',
                                 {'email': email, 'password': password})
        if status != 200:
            raise PhaseFailed('LOGIN_FAILED')
        # Повтор на той же БД упирается в cooldown выдачи кода: код уже выдан,
        # он лежал в sink СТАРОГО контейнера, который пересоздание api стёрло —
        # читать его нельзя, и это не отказ посева. Доказывает подтверждение
        # публичный вход: уже подтверждённая учётка входит (И10: повтор на
        # той же БД идемпотентен), неподтверждённая — отказ.
        status, _ = public_auth(origin, '/api/auth/send-verification-email',
                                 {'email': email})
        if status == 429:
            if not confirmed_by_signin(origin, email, password):
                raise PhaseFailed('LOGIN_FAILED')
        elif status == 200:
            code = sink_code(values, email)
            if not code:
                raise PhaseFailed('LOGIN_FAILED')
            status, _ = public_auth(origin, '/api/auth/verify-email',
                                     {'email': email, 'code': code})
            if status != 200 and not confirmed_by_signin(origin, email, password):
                raise PhaseFailed('LOGIN_FAILED')
        else:
            raise PhaseFailed('LOGIN_FAILED')
    except BaseException as error:
        # Первичная причина сохраняется целиком (тип/причина/traceback):
        # NeedsEnv остаётся NeedsEnv, PhaseFailed('LOGIN_FAILED') — им же.
        primary = error
        raise
    finally:
        # Рабочий provider-канал возвращается при любом отказе посева.
        try:
            restore_provider(values)
        except BaseException:
            # Отказ восстановления отмечен закрытой диагностикой в обоих
            # исходах: вторичен (первичный отказ сохранён) или сам стал
            # исходом (посев удался) — успех кандидата тогда не выдаётся.
            note('SEED_PROVIDER_RESTORE_FAILED')
            if primary is None:
                # Посев удался, восстановление — нет: отказ восстановления.
                raise
            # Первичный отказ первичен и не подменяется вторичным.


def browser(deploy, config, mode, target):
    """Настоящий браузер против кандидата (И4): пароль — из приватного
    secretFile, в argv не попадает."""
    evidence = Path(deploy['evidenceDir'])
    evidence.mkdir(parents=True, exist_ok=True)
    os.chmod(evidence, 0o700)
    values = compose_values(deploy, target, deploy['image'] + ':' + target['back'])
    request = {
        'mode': mode,
        # Проба идёт против кандидата: его порт и его API (И4).
        'previewUrl': candidate_url(values, 'previewUrl'),
        'apiUrl': candidate_url(values, 'apiUrl'),
        'back': target['back'],
        'mob': target['mob'],
        'email': config['email'],
        'secretFile': config['secretFile'],
        'chromium': deploy['chromium'],
        'mobileRoot': deploy['mobileRoot'],
        'evidenceDir': str(evidence),
    }
    descriptor = evidence / ('probe-' + mode + '.json')
    descriptor.write_text(json.dumps(request) + '\n')
    os.chmod(descriptor, 0o600)
    result = subprocess.run(['node', str(LOGIN_PROBE), str(descriptor)],
                            capture_output=True, text=True, timeout=900)
    if result.returncode == 2:
        raise NeedsEnv('браузера нет')
    if result.returncode:
        note(result.stdout + result.stderr)
        raise PhaseFailed('LOGIN_FAILED' if mode == 'refusal' else 'HOME_FAILED')
    return result.stdout.strip()


def promote(deploy, target):
    """Публикация кандидата: атомарный rename итогового upstream-файла (И3).

    Порядок закрыт: сначала кандидат перечитывает свою конфигурацию, и
    ТОЛЬКО после успешного перечитывания итоговый upstream публикуется.
    Отказ перечитывания не оставляет прежний upstream и прежний публичный
    контур изменёнными (И3/И5).
    """
    upstream = Path(deploy['upstreamFile'])
    upstream.parent.mkdir(parents=True, exist_ok=True)
    values = compose_values(deploy, target, deploy['image'] + ':' + target['back'])
    body = render((RUNTIME / 'compose/upstream.caddy').read_text(), values)
    reload_candidate(values)
    temp = upstream.with_name(upstream.name + '.new')
    try:
        temp.write_text(body)
        os.replace(temp, upstream)
    except OSError as error:
        # Rename не состоялся — прежний upstream и прежний контур целы.
        raise PhaseFailed('PROMOTE_FAILED') from error


def reload_candidate(values, reason='PROMOTE_FAILED', closed=False):
    """Перечитывание конфигурации кандидата: непринятая конфигурация или
    недоступный контур отказывают до публикации (И3).

    После пересоздания контейнера api перечитывание нужно и Caddy: его
    адрес api в сети контура меняется, и без перечитывания превью кандидата
    некоторое время смотрит на прежний адрес (И10/И11).

    closed=True — перечитывание на пути восстановления: внешний вызов не
    оставляет следов (см. run).
    """
    plan = Path(values['WEB_DIR']).parent / 'compose.candidate.yml'
    run(['docker', 'compose', '--project-name', values['PROJECT'],
         '--file', str(plan), 'exec', '-T', 'caddy', 'caddy', 'reload',
         '--config', '/etc/caddy/Caddyfile'], reason, timeout=300, closed=closed)


def discard(deploy, target):
    """Кандидат снимается адресно: только его проект, сеть, том и web (И3).

    Имя проекта и план выведены из той же пары SHA, что и у кандидата, —
    ресурсы действующего выпуска не трогаются.
    """
    values = compose_values(deploy, target, deploy['image'] + ':' + target['back'])
    rendered = Path(values['WEB_DIR']).parent / 'compose.candidate.yml'
    if not rendered.is_file():
        return
    result = subprocess.run(['docker', 'compose', '--project-name', values['PROJECT'],
                             '--file', str(rendered), 'down', '--volumes',
                             '--remove-orphans'], capture_output=True, text=True, timeout=900)
    if result.returncode:
        note('discard: ' + result.stderr[-2000:])


def main():
    try:
        request = json.load(sys.stdin)
    except ValueError:
        print(json.dumps({'version': 1, 'ok': False, 'reason': 'FORMAT_CHANGED',
                          'candidate': 'unknown'}))
        return 1
    operation = request.get('operation')
    target = request.get('target') or {}
    candidate = str(target.get('back', '')) + '-' + str(target.get('mob', ''))
    try:
        deploy = load_deploy()
        config = load_config()
        if operation == 'build':
            build(deploy, target)
        elif operation == 'stage':
            # Предпосылки оператора проверяются на публичном шве: без
            # приватного файла почты и именованного tunnel кандидатный контур
            # не поднимается (NEEDS_ENV).
            check_prerequisites(deploy)
            image = candidate_image(deploy, target)
            stage(deploy, target, image)
        elif operation == 'ready':
            ready(deploy, target)
        elif operation == 'login':
            # И10: посев робота — после stage/ready, до первого входа.
            seed_robot(deploy, config, target)
            browser(deploy, config, 'refusal', target)
        elif operation == 'home':
            browser(deploy, config, 'login', target)
        elif operation == 'promote':
            promote(deploy, target)
        elif operation == 'discard':
            discard(deploy, target)
        else:
            note('неизвестная операция: ' + str(operation))
            print(json.dumps({'version': 1, 'ok': False, 'reason': 'FORMAT_CHANGED',
                              'candidate': candidate}))
            return 1
    except NeedsEnv as error:
        note('NEEDS_ENV: ' + str(error))
        print(json.dumps({'version': 1, 'ok': False, 'reason': 'NEEDS_ENV',
                          'candidate': candidate}))
        return 2
    except PhaseFailed as error:
        note('отказ фазы: ' + error.reason)
        print(json.dumps({'version': 1, 'ok': False, 'reason': error.reason,
                          'candidate': candidate}))
        return 1
    print(json.dumps({'version': 1, 'ok': True, 'reason': 'OK', 'candidate': candidate}))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
