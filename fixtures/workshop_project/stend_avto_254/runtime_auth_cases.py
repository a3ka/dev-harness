#!/usr/bin/env python3
"""254 И12/И10: real adapter entry/functions, synthetic command/HTTP boundaries.

No Docker/network. Literal expectations precede the subject; Node util.parseEnv
is the independent effective-env reader for this interpolation-free grammar.
"""
import contextlib
import io
import json
import os
from pathlib import Path
import subprocess
import tempfile
from unittest.mock import patch

import yaml
from environment_cases import deploy
from regressions import load_module

HERE = Path(__file__).resolve().parent
# Input -> permitted stage outcome; never inferred from subject output/files.
EMAIL_CASES = {
    'email-channel-provider': ('AUTH_EMAIL_CHANNEL=provider\n', True),
    'email-channel-synthetic': ('AUTH_EMAIL_CHANNEL=synthetic\n', False),
    'email-channel-empty': ('AUTH_EMAIL_CHANNEL=\n', False),
    'email-channel-case': ('AUTH_EMAIL_CHANNEL=Provider\n', False),
    'email-channel-space': ('AUTH_EMAIL_CHANNEL=" provider"\n', False),
    'email-channel-duplicate': ('AUTH_EMAIL_CHANNEL=provider\nAUTH_EMAIL_CHANNEL=synthetic\n', False),
    'email-channel-comment': ('# AUTH_EMAIL_CHANNEL=provider\nAUTH_EMAIL_CHANNEL=synthetic # fixture\n', False),
    'email-channel-quoted-synthetic': ("AUTH_EMAIL_CHANNEL='synthetic'\n", False),
    'email-channel-quoted-provider': ('AUTH_EMAIL_CHANNEL="provider" # fixture\n', True),
    'email-channel-spaced-provider': ('AUTH_EMAIL_CHANNEL= provider \n', True),
    'email-channel-last-provider': ('AUTH_EMAIL_CHANNEL=synthetic\nAUTH_EMAIL_CHANNEL=provider\n', True),
    'email-channel-missing-keys': ('AUTH_EMAIL_CHANNEL=provider\n', False),
}
# send status, sign-in status, sink present, expected seed failure.
SEED_CASES = {
    'robot-seed-repeat-cooldown': (429, 200, False, None),
    'robot-seed-repeat-unconfirmed': (429, 403, False, 'LOGIN_FAILED'),
    'robot-seed-fresh': (200, 403, True, None),
    'robot-seed-send-failed': (500, 403, False, 'LOGIN_FAILED'),
}
CASES = (*EMAIL_CASES, *SEED_CASES)
# Stub -> its observable defect, plus an unaffected honest neighbour.
MUTATIONS = {
    'email-presence-only': ('email-channel-synthetic', 'email-channel-provider'),
    'email-first-value-wins': ('email-channel-duplicate', 'email-channel-provider'),
    'email-strip-channel': ('email-channel-space', 'email-channel-spaced-provider'),
    'seed-cooldown-sink-required': ('robot-seed-repeat-cooldown', 'robot-seed-fresh'),
    'seed-cooldown-unchecked': ('robot-seed-repeat-unconfirmed', 'robot-seed-repeat-cooldown'),
}
EDITS = {
    'email-presence-only': ("if values['AUTH_EMAIL_CHANNEL'] != 'provider':", 'if False:'),
    'email-first-value-wins': ('input=text,', "input='\\n'.join(reversed(text.splitlines())),"),
    'email-strip-channel': ("if values['AUTH_EMAIL_CHANNEL'] != 'provider':", "if values['AUTH_EMAIL_CHANNEL'].strip() != 'provider':"),
    'seed-cooldown-sink-required': ('        if status == 429:\n', "        if status == 429:\n            sink_code(values, config['email'])\n"),
    'seed-cooldown-unchecked': ("            if status != 200:\n                raise PhaseFailed('LOGIN_FAILED')\n        elif status == 200:", "            if False:\n                raise PhaseFailed('LOGIN_FAILED')\n        elif status == 200:"),
}


def dotenv(text):
    result = subprocess.run(['node', str(HERE / 'dotenv.cjs')], input=text,
                            text=True, capture_output=True, check=True, timeout=30)
    return json.loads(result.stdout)


def effective_channel(plan):
    api = yaml.safe_load(plan.read_text())['services']['api']
    merged = {}
    for item in api.get('env_file', []):
        path = item['path'] if isinstance(item, dict) else item
        merged.update(dotenv(Path(path).read_text()))
    merged.update(api.get('environment', {}))
    return merged.get('AUTH_EMAIL_CHANNEL')


def email_check(module, name, folder):
    text, permitted = EMAIL_CASES[name]
    expected_rc, expected_reason = (0, 'OK') if permitted else (2, 'NEEDS_ENV')
    if name != 'email-channel-missing-keys':
        text += ('BREVO_API_KEY=fixture-key\nBREVO_SENDER_EMAIL=sender@example.test\n'
                 'BREVO_SENDER_NAME=Fixture\nBREVO_REPLY_TO=reply@example.test\n')
    document = deploy(folder)
    path = Path(document['emailEnvFile'])
    path.write_text(text)
    path.chmod(0o600)
    target = {'back': 'a' * 40, 'mob': 'b' * 40}
    request = {'version': 1, 'operation': 'stage', 'target': target}
    expected_response = {'version': 1, 'ok': permitted, 'reason': expected_reason,
                         'candidate': target['back'] + '-' + target['mob']}
    commands = []
    def run(argv, reason, **kwargs):
        commands.append(list(argv))
        return subprocess.CompletedProcess(argv, 0, '', '')
    stdout, stderr = io.StringIO(), io.StringIO()
    with (patch.object(module, 'load_deploy', return_value=document, create=True),
          patch.object(module, 'load_config', return_value={}, create=True),
          patch.object(module, 'check_tunnel', return_value=None, create=True),
          patch.object(module, 'run', run, create=True),
          patch('sys.stdin', io.StringIO(json.dumps(request))),
          contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr)):
        rc = module.main()
    errors = []
    if rc != expected_rc or json.loads(stdout.getvalue()) != expected_response:
        errors.append('PROVIDER_ACCEPTANCE_EXPECTED' if permitted else 'PROVIDER_NEEDS_ENV_REQUIRED')
    values = module.compose_values(document, target, document['image'] + ':' + target['back'])
    plan = Path(values['WEB_DIR']).parent / 'compose.candidate.yml'
    if permitted or plan.exists():
        if not plan.exists() or effective_channel(plan) != 'provider':
            errors.append('CANDIDATE_CHANNEL_NOT_PROVIDER')
    if not permitted and commands:
        errors.append('EMAIL_REFUSAL_AFTER_STAGE_EFFECT')
    return errors


def seed_check(module, name, folder):
    send, signin, sink_present, expected_failure = SEED_CASES[name]
    document = deploy(folder)
    config = {'email': 'robot@example.test', 'secretFile': str(folder / 'secret')}
    Path(config['secretFile']).write_text('fixture-password\n')
    Path(config['secretFile']).chmod(0o600)
    target = {'back': 'c' * 40, 'mob': 'd' * 40}
    values = module.compose_values(document, target, document['image'] + ':' + target['back'])
    Path(values['WEB_DIR']).parent.mkdir(parents=True, exist_ok=True)
    routes, channels = [], []
    # The sink belongs to the old container; force-recreate erases it.
    state = {'sink': True, 'channel': 'provider'}
    def run(argv, reason, **kwargs):
        if '--force-recreate' in argv:
            channel = 'provider'
            for i, item in enumerate(argv[:-1]):
                if item == '--file' and Path(argv[i + 1]).name == 'compose.seed.yml':
                    override = yaml.safe_load(Path(argv[i + 1]).read_text())
                    channel = override['services']['api']['environment']['AUTH_EMAIL_CHANNEL']
            state.update(sink=False, channel=channel)
            channels.append(channel)
        if 'cat' in argv:
            if not state['sink']:
                raise module.PhaseFailed('LOGIN_FAILED')
            return subprocess.CompletedProcess(argv, 0, json.dumps({'to': config['email'], 'kind': 'verify', 'code': '730419'}) + '\n', '')
        return subprocess.CompletedProcess(argv, 0, '', '')
    def public_auth(origin, route, payload):
        routes.append(route)
        if route == '/api/auth/sign-up/email':
            return 200, {}
        if route == '/api/auth/send-verification-email':
            state['sink'] = sink_present
            return send, {}
        if route == '/api/auth/sign-in/email':
            return signin, {}
        if route == '/api/auth/verify-email':
            return (200 if state['sink'] and payload.get('code') == '730419' else 400), {}
        raise AssertionError('UNEXPECTED_AUTH_ROUTE')
    failure = None
    with (patch.object(module, 'run', run, create=True),
          patch.object(module, 'public_auth', public_auth, create=True),
          patch.object(module, 'wait_ready', return_value=None, create=True)):
        try:
            module.seed_robot(document, config, target)
        except module.PhaseFailed as error:
            failure = error.reason
    errors = []
    if failure != expected_failure:
        errors.append('SEED_CONFIRMED_REPEAT_FAILED' if expected_failure is None else 'SEED_UNCONFIRMED_ACCEPTED')
    if name == 'robot-seed-repeat-cooldown' and '/api/auth/sign-in/email' not in routes:
        errors.append('SEED_REPEAT_SIGNIN_NOT_REACHED')
    if name == 'robot-seed-fresh' and '/api/auth/verify-email' not in routes:
        errors.append('SEED_FRESH_VERIFY_NOT_REACHED')
    if channels != ['synthetic', 'provider'] or state['channel'] != 'provider':
        errors.append('SEED_PROVIDER_NOT_RESTORED')
    return errors


def check(adapter, name, folder):
    module = load_module(adapter)
    # Mutant files are outside the family; the standard parser bridge is not.
    if adapter.name != 'stend_adapter.py':
        module.HERE = HERE
    return email_check(module, name, folder) if name in EMAIL_CASES else seed_check(module, name, folder)


def judge(command, name, base):
    entry = Path(command[-1])
    adapter = entry.parents[3] / 'ops/server/stend/adapter/stend_adapter.py' if entry.name == 'stend-avto' else HERE / 'runtime_auth_model.py'
    with tempfile.TemporaryDirectory(prefix='runtime-auth254-', dir=base) as temp:
        return check(adapter, name, Path(temp))


def selftest():
    failures = 0
    base = Path(os.environ.get('TMPDIR') or '/tmp/dev-harness-verify')
    model = HERE / 'runtime_auth_model.py'
    source = model.read_text()
    with tempfile.TemporaryDirectory(prefix='runtime-auth-controls254-', dir=base) as temp:
        root = Path(temp)
        for name in CASES:
            folder = root / name
            folder.mkdir()
            errors = check(model, name, folder)
            failures += bool(errors)
            print('AUTH_CONTROL', name, 'GREEN', not errors, ','.join(errors))
        for name, (case, neighbour) in MUTATIONS.items():
            before, after = EDITS[name]
            if source.count(before) != 1:
                raise RuntimeError('AUTH_MUTATION_ANCHOR:' + name)
            adapter = root / (name + '.py')
            adapter.write_text(source.replace(before, after))
            red_folder, green_folder = root / (name + '-red'), root / (name + '-green')
            red_folder.mkdir()
            green_folder.mkdir()
            red, green = check(adapter, case, red_folder), check(adapter, neighbour, green_folder)
            failures += not (red and not green)
            print('AUTH_STAB', name, 'CASE', case, 'NAMED_RED', bool(red), 'HONEST_NEIGHBOR', not green, ','.join(red + green))
    print('AUTH_STABS', len(MUTATIONS), 'ZHIVYH', failures)
    return int(bool(failures))
