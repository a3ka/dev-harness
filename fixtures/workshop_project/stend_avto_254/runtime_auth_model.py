#!/usr/bin/env python3
"""Synthetic adapter control; no real Docker, HTTP, account or mail delivery."""
import json
from pathlib import Path
import subprocess
import sys
import yaml

HERE = Path(__file__).resolve().parent


class NeedsEnv(Exception):
    pass


class PhaseFailed(Exception):
    def __init__(self, reason):
        self.reason = reason


def note(message):
    print(message, file=sys.stderr)

def run(argv, reason, **kwargs):
    try:
        result = subprocess.run(argv, capture_output=True, text=True, **kwargs)
    except subprocess.TimeoutExpired:
        raise PhaseFailed(reason) from None
    except OSError:
        raise NeedsEnv('external command unavailable') from None
    if result.returncode:
        raise PhaseFailed(reason)
    return result



def check_email_env(deploy, command):
    try:
        result = subprocess.run(command + ['config', '--format', 'json'],
                                capture_output=True, text=True, check=True)
        values = json.loads(result.stdout)['services']['api']['environment']
        required = ('AUTH_EMAIL_CHANNEL', 'BREVO_API_KEY', 'BREVO_SENDER_EMAIL',
                    'BREVO_SENDER_NAME', 'BREVO_REPLY_TO')
        if any(not isinstance(values.get(key), str) or not values[key] for key in required):
            raise NeedsEnv('missing provider keys')
        if values['AUTH_EMAIL_CHANNEL'] != 'provider':
            raise NeedsEnv('provider required')
    except (OSError, subprocess.SubprocessError, ValueError, KeyError, TypeError) as error:
        raise NeedsEnv('compose email configuration unavailable') from error


def compose_values(deploy, target, image):
    folder = Path(deploy['buildDir']) / (target['back'] + target['mob'])
    return {'WEB_DIR': str(folder / 'web'), 'PROJECT': deploy['project'],
            'API_ENV_FILE': str(folder / 'api.env'), 'EMAIL_ENV_FILE': deploy['emailEnvFile']}


def candidate_url(values, key):
    return 'http://127.0.0.1:29101'


def stage(deploy, target, image):
    values = compose_values(deploy, target, image)
    folder = Path(values['WEB_DIR']).parent
    folder.mkdir(parents=True, exist_ok=True)
    Path(values['API_ENV_FILE']).write_text(''.join(key + '=' + value + '\n' for key, value in deploy['apiEnv'].items()))
    api = {'env_file': [values['API_ENV_FILE'], values['EMAIL_ENV_FILE']], 'environment': {}}
    plan = folder / 'compose.candidate.yml'
    plan.write_text(yaml.safe_dump({'services': {'api': api}}))
    command = ['docker', 'compose', '--project-name', values['PROJECT'], '--file', str(plan)]
    check_email_env(deploy, command)
    run(command + ['up', '--detach'], 'STAGE_FAILED')


def read_secret(path):
    return Path(path).read_text().strip()


def seed_channel(values, channel):
    folder = Path(values['WEB_DIR']).parent
    command = ['docker', 'compose', '--project-name', values['PROJECT'],
               '--file', str(folder / 'compose.candidate.yml')]
    if channel == 'synthetic':
        override = folder / 'compose.seed.yml'
        override.write_text(yaml.safe_dump({'services': {'api': {'environment': {
            'AUTH_EMAIL_CHANNEL': 'synthetic', 'AUTH_EMAIL_SINK': '/tmp/stend-seed-sink.jsonl'}}}}))
        command += ['--file', str(override)]
    run(command + ['up', '--detach', '--no-deps', '--force-recreate', 'api'], 'LOGIN_FAILED')


def reload_candidate(values, reason='LOGIN_FAILED'):
    run(['docker', 'compose', 'exec', 'caddy', 'reload'], reason)


def sink_code(values, email):
    result = run(['docker', 'compose', 'exec', '-T', 'api', 'cat', '/tmp/stend-seed-sink.jsonl'], 'LOGIN_FAILED')
    return json.loads(result.stdout)['code']


def seed_robot(deploy, config, target):
    values = compose_values(deploy, target, deploy['image'])
    origin = candidate_url(values, 'apiUrl')
    payload = {'email': config['email'], 'password': read_secret(config['secretFile'])}
    primary = None
    try:
        seed_channel(values, 'synthetic')
        wait_ready(values)
        reload_candidate(values)
        status, _ = public_auth(origin, '/api/auth/sign-up/email', payload)
        if status != 200:
            raise PhaseFailed('LOGIN_FAILED')
        status, _ = public_auth(origin, '/api/auth/send-verification-email', {'email': config['email']})
        if status == 429:
            status, _ = public_auth(origin, '/api/auth/sign-in/email', payload)
            if status != 200:
                raise PhaseFailed('LOGIN_FAILED')
        elif status == 200:
            code = sink_code(values, config['email'])
            status, _ = public_auth(origin, '/api/auth/verify-email', {'email': config['email'], 'code': code})
            if status != 200:
                raise PhaseFailed('LOGIN_FAILED')
        else:
            raise PhaseFailed('LOGIN_FAILED')
    except BaseException as error:
        primary = error
        raise
    finally:
        try:
            seed_channel(values, 'provider')
            wait_ready(values)
            reload_candidate(values)
        except BaseException as error:
            note('SEED_PROVIDER_RESTORE_FAILED')
            if primary is None:
                if isinstance(error, NeedsEnv):
                    raise NeedsEnv('provider restoration unavailable') from None
                raise


def main():
    request = json.load(sys.stdin)
    target = request['target']
    candidate = target['back'] + '-' + target['mob']
    try:
        deploy = load_deploy()
        if request['operation'] == 'login':
            seed_robot(deploy, load_config(), target)
            browser(deploy, {}, 'refusal', target)
        else:
            stage(deploy, target, deploy['image'])
    except NeedsEnv:
        print(json.dumps({'version': 1, 'ok': False, 'reason': 'NEEDS_ENV', 'candidate': candidate}))
        return 2
    except PhaseFailed as error:
        print(json.dumps({'version': 1, 'ok': False, 'reason': error.reason, 'candidate': candidate}))
        return 1
    print(json.dumps({'version': 1, 'ok': True, 'reason': 'OK', 'candidate': candidate}))
    return 0
