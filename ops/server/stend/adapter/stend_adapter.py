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
import json
import os
import subprocess
import sys
import time
import urllib.error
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
    return document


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
    web = Path(deploy['buildDir']) / 'web'
    environment = dict(os.environ)
    environment['EXPO_PUBLIC_API_MODE'] = 'http'
    environment['EXPO_PUBLIC_API_URL'] = deploy['apiUrl']
    run(['npx', '--yes', 'expo', 'export', '--platform', 'web',
         '--output-dir', str(web)], 'BUILD_FAILED', cwd=mob, env=environment, timeout=3600)
    # Версия кандидата видна по публичному адресу: exact-пара проверяется
    # браузером до входа (И4).
    version = Path(deploy['buildDir']) / 'version.json'
    version.parent.mkdir(parents=True, exist_ok=True)
    version.write_text(json.dumps({'back': target['back'], 'mob': target['mob']}) + '\n')
    (web / '__stend').mkdir(parents=True, exist_ok=True)
    (web / '__stend/version.json').write_text(version.read_text())
    return image


def compose_values(deploy, target, image):
    """Значения подстановки шаблона compose — свои сеть/том/порт, не F0."""
    return {
        'PROJECT': deploy['project'],
        'NETWORK': deploy['project'] + '-net',
        'VOLUME': deploy['project'] + '-pgdata',
        'IMAGE': image,
        'API_PORT': deploy['apiPort'],
        'PREVIEW_PORT': deploy['previewPort'],
        'CADDY_CONFIG': str(Path(deploy['buildDir']) / 'Caddyfile.candidate'),
        'UPSTREAM_DIR': str(Path(deploy['upstreamFile']).parent),
        'WEB_DIR': str(Path(deploy['buildDir']) / 'web'),
        'API_ENV_FILE': str(Path(deploy['buildDir']) / 'api.env'),
        'PG_USER': deploy['pgUser'],
        'PG_DB': deploy['pgDb'],
        'PG_PASSWORD': deploy['pgPassword'],
    }


def stage(deploy, target, image):
    """Кандидатный контур: свой проект, своя сеть, свой том, свой порт."""
    values = compose_values(deploy, target, image)
    build_dir = Path(deploy['buildDir'])
    build_dir.mkdir(parents=True, exist_ok=True)
    os.chmod(build_dir, 0o700)
    # Окружение кандидатного backend задаёт оператор (CORS/и Origins) — файл
    # приватный, в compose попадает через env_file.
    env_file = build_dir / 'api.env'
    env_file.write_text(''.join(
        key + '=' + value + '\n' for key, value in sorted(deploy.get('apiEnv', {}).items())))
    os.chmod(env_file, 0o600)
    rendered = build_dir / 'compose.candidate.yml'
    rendered.write_text(render(COMPOSE_SOURCE.read_text(), values))
    caddy = build_dir / 'Caddyfile.candidate'
    caddy.write_text(render(CADDY_SOURCE.read_text(), values))
    run(['docker', 'compose', '--project-name', deploy['project'],
         '--file', str(rendered), 'up', '--detach'], 'STAGE_FAILED', timeout=1800)


def ready(deploy):
    """Кандидат поднят и отвечает /health/ready (И3)."""
    url = deploy['apiUrl'].rstrip('/') + '/health/ready'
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
    request = {
        'mode': mode,
        'previewUrl': deploy['previewUrl'],
        'apiUrl': deploy['apiUrl'],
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
    """Публикация кандидата: атомарный rename итогового upstream-файла (И3)."""
    upstream = Path(deploy['upstreamFile'])
    upstream.parent.mkdir(parents=True, exist_ok=True)
    values = compose_values(deploy, target, deploy['image'] + ':' + target['back'])
    body = render((RUNTIME / 'compose/upstream.caddy').read_text(), values)
    temp = upstream.with_name(upstream.name + '.new')
    temp.write_text(body)
    os.replace(temp, upstream)
    # Caddy перечитывает опубликованный файл: без reload он продолжит отдавать
    # прежний апстрим.
    run(['docker', 'compose', '--project-name', deploy['project'],
         '--file', str(Path(deploy['buildDir']) / 'compose.candidate.yml'),
         'exec', '-T', 'caddy', 'caddy', 'reload', '--config', '/etc/caddy/Caddyfile'],
        'PROMOTE_FAILED', timeout=300)


def discard(deploy):
    """Кандидат снимается адресно; прежние image/БД/конфиг остаются (И3)."""
    rendered = Path(deploy['buildDir']) / 'compose.candidate.yml'
    if not rendered.is_file():
        return
    result = subprocess.run(['docker', 'compose', '--project-name', deploy['project'],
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
            ready(deploy)
        elif operation == 'login':
            browser(deploy, config, 'refusal', target)
        elif operation == 'home':
            browser(deploy, config, 'login', target)
        elif operation == 'promote':
            promote(deploy, target)
        elif operation == 'discard':
            discard(deploy)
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
