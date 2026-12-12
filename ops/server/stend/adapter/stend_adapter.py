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
import json
import os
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


def run(argv, reason, cwd=None, env=None, timeout=1800):
    """Внешний вызов: ненулевой rc — именованный отказ фазы."""
    try:
        result = subprocess.run(argv, cwd=cwd, env=env, text=True,
                                capture_output=True, timeout=timeout)
    except subprocess.TimeoutExpired as error:
        raise PhaseFailed(reason) from error
    except OSError as error:
        raise NeedsEnv('нет внешней команды: ' + argv[0]) from error
    if result.returncode:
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
    web-export мобильного выбранного SHA (EXPO_PUBLIC_API_MODE=http)."""
    back, mob = deploy['backCheckout'], deploy['mobCheckout']
    git_checkout(back, target['back'])
    git_checkout(mob, target['mob'])
    image = deploy['image'] + ':' + target['back']
    run(['docker', 'build', '--tag', image, back], 'BUILD_FAILED', timeout=3600)
    values = compose_values(deploy, target, image)
    web = Path(values['WEB_DIR'])
    environment = dict(os.environ)
    environment['EXPO_PUBLIC_API_MODE'] = 'http'
    # Адрес API кандидата (И3): web-export ходит в API своего кандидата.
    environment['EXPO_PUBLIC_API_URL'] = candidate_url(values, 'apiUrl')
    run(['npx', '--yes', 'expo', 'export', '--platform', 'web',
         '--output-dir', str(web)], 'BUILD_FAILED', cwd=mob, env=environment, timeout=3600)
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
    """
    environment = dict(deploy.get('apiEnv', {}))
    environment['BASE_URL'] = candidate_url(values, 'apiUrl')
    origins = [item.strip() for item in environment.get('ALLOWED_ORIGINS', '').split(',')
               if item.strip()]
    preview = candidate_url(values, 'previewUrl')
    if preview not in origins:
        origins.append(preview)
    environment['ALLOWED_ORIGINS'] = ','.join(origins)
    return environment


def stage(deploy, target, image):
    """Кандидатный контур: свой проект, своя сеть, свой том, свои порты.

    План, окружение и каталоги лежат в каталоге кандидата (идентичность
    пары SHA) — выпуски не затирают друг друга (И3).
    """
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
    run(['docker', 'compose', '--project-name', values['PROJECT'],
         '--file', str(rendered), 'up', '--detach'], 'STAGE_FAILED', timeout=1800)


def ready(deploy, target):
    """Кандидат поднят и отвечает /health/ready (И3)."""
    values = compose_values(deploy, target, deploy['image'] + ':' + target['back'])
    url = candidate_url(values, 'apiUrl').rstrip('/') + '/health/ready'
    deadline = time.monotonic() + READY_TIMEOUT
    while time.monotonic() < deadline:
        try:
            with urllib.request.urlopen(url, timeout=5) as response:
                if response.status == 200:
                    return
        except (urllib.error.URLError, OSError, ValueError):
            pass
        time.sleep(READY_STEP)
    raise PhaseFailed('READY_FAILED')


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


def reload_candidate(values):
    """Перечитывание конфигурации кандидата: непринятая конфигурация или
    недоступный контур отказывают до публикации (И3)."""
    plan = Path(values['WEB_DIR']).parent / 'compose.candidate.yml'
    run(['docker', 'compose', '--project-name', values['PROJECT'],
         '--file', str(plan), 'exec', '-T', 'caddy', 'caddy', 'reload',
         '--config', '/etc/caddy/Caddyfile'], 'PROMOTE_FAILED', timeout=300)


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
            image = deploy['image'] + ':' + target['back']
            stage(deploy, target, image)
        elif operation == 'ready':
            ready(deploy, target)
        elif operation == 'login':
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
