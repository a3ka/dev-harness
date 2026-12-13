#!/usr/bin/env python3
"""Synthetic command-boundary control, NOT a deployer or browser proof.

Only build/environment are executed by environment_cases. Seed declarations are
source-shape controls: their presence/order is not evidence of an HTTP effect.
"""
from pathlib import Path
import urllib.parse


def compose_values(deploy, target, image):
    identity = target['back'] + target['mob']
    return {'WEB_DIR': str(Path(deploy['buildDir']) / identity / 'web'),
            'API_PORT': 29101, 'PREVIEW_PORT': 49101,
            'EMAIL_ENV_FILE': deploy['emailEnvFile'],
            'API_ROLE_NAME': deploy['apiRoleName'],
            'API_ROLE_PASSWORD': deploy['apiRolePassword']}


def candidate_url(values, key):
    return 'http://127.0.0.1:' + str(values['API_PORT' if key == 'apiUrl' else 'PREVIEW_PORT'])


def build(deploy, target):
    values = compose_values(deploy, target, deploy['image'])
    folder = Path(values['WEB_DIR']).parent
    folder.mkdir(parents=True, exist_ok=True)
    environment = {'EXPO_PUBLIC_API_MODE': 'http',
                   'EXPO_PUBLIC_API_URL': candidate_url(values, 'previewUrl'),
                   'TMPDIR': str(folder / 'tmp')}
    run(['git', '-C', deploy['backCheckout'], 'checkout', '--detach', '--force', target['back']], 'BUILD_FAILED')
    run(['git', '-C', deploy['mobCheckout'], 'checkout', '--detach', '--force', target['mob']], 'BUILD_FAILED')
    run(['npx', 'expo', 'export', '--clear', '--platform', 'web', '--output-dir', values['WEB_DIR']],
        'BUILD_FAILED', cwd=deploy['mobileRoot'], env=environment)


def candidate_environment(deploy, values):
    environment = dict(deploy.get('apiEnv', {}))
    origins = environment.get('ALLOWED_ORIGINS', '').split(',')
    url = urllib.parse.urlsplit(deploy['previewUrl'])
    origins += [candidate_url(values, 'previewUrl'), url.scheme + '://' + url.netloc]
    environment['ALLOWED_ORIGINS'] = ','.join(filter(None, origins))
    environment['AUTH_EMAIL_CHANNEL'] = 'provider'
    environment['TRUSTED_PROXIES'] = '172.16.0.0/12,127.0.0.1'
    return environment


# Source-shape specimen only; never executed as a seed implementation.
def seed_robot(deploy, config, target):
    channel = {'AUTH_EMAIL_CHANNEL': 'synthetic', 'AUTH_EMAIL_SINK': '/tmp/robot.jsonl'}
    try:
        public_auth('/api/auth/sign-up/email', config['email'], config['secretFile'])
        public_auth('/api/auth/send-verification-email', config['email'])
        public_auth('/api/auth/verify-email', config['email'], channel)
    finally:
        channel['AUTH_EMAIL_CHANNEL'] = 'provider'


def main():
    if operation == 'login':
        seed_robot(deploy, config, target)
        browser(deploy, config, 'refusal', target)
