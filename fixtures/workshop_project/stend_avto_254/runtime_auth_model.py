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


def check_email_env(deploy):
    text = Path(deploy['emailEnvFile']).read_text()
    result = subprocess.run(['node', str(HERE / 'dotenv.cjs')], input=text,
                            capture_output=True, text=True, check=True)
    values = json.loads(result.stdout)
    required = ('AUTH_EMAIL_CHANNEL', 'BREVO_API_KEY', 'BREVO_SENDER_EMAIL',
                'BREVO_SENDER_NAME', 'BREVO_REPLY_TO')
    if any(not values.get(key) for key in required):
        raise NeedsEnv('missing provider keys')
    if values['AUTH_EMAIL_CHANNEL'] != 'provider':
        raise NeedsEnv('provider required')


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
    Path(values['API_ENV_FILE']).write_text('AUTH_EMAIL_CHANNEL=provider\n')
    api = {'env_file': [values['API_ENV_FILE'], values['EMAIL_ENV_FILE']], 'environment': {}}
    (folder / 'compose.candidate.yml').write_text(yaml.safe_dump({'services': {'api': api}}))
    run(['docker', 'compose', 'up', '--detach'], 'STAGE_FAILED')


def read_secret(path):
    return Path(path).read_text().strip()


def seed_channel(values, channel):
    folder = Path(values['WEB_DIR']).parent
    command = ['docker', 'compose']
    if channel == 'synthetic':
        override = folder / 'compose.seed.yml'
        override.write_text(yaml.safe_dump({'services': {'api': {'environment': {
            'AUTH_EMAIL_CHANNEL': 'synthetic', 'AUTH_EMAIL_SINK': '/tmp/stend-seed-sink.jsonl'}}}}))
        command += ['--file', str(override)]
    run(command + ['up', '--detach', '--no-deps', '--force-recreate', 'api'], 'LOGIN_FAILED')


def sink_code(values, email):
    result = run(['docker', 'compose', 'exec', '-T', 'api', 'cat', '/tmp/stend-seed-sink.jsonl'], 'LOGIN_FAILED')
    return json.loads(result.stdout)['code']


def seed_robot(deploy, config, target):
    values = compose_values(deploy, target, deploy['image'])
    origin = candidate_url(values, 'apiUrl')
    payload = {'email': config['email'], 'password': read_secret(config['secretFile'])}
    try:
        seed_channel(values, 'synthetic')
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
    finally:
        seed_channel(values, 'provider')


def main():
    request = json.load(sys.stdin)
    target = request['target']
    candidate = target['back'] + '-' + target['mob']
    try:
        deploy = load_deploy()
        check_email_env(deploy)
        stage(deploy, target, deploy['image'])
    except NeedsEnv:
        print(json.dumps({'version': 1, 'ok': False, 'reason': 'NEEDS_ENV', 'candidate': candidate}))
        return 2
    print(json.dumps({'version': 1, 'ok': True, 'reason': 'OK', 'candidate': candidate}))
    return 0
