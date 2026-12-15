#!/usr/bin/env python3
"""254 И12/И10: real adapter entry/functions, synthetic command/HTTP boundaries.

Compose responses are literal external expectations, not a local dotenv parser.
"""
import json
import os
from pathlib import Path
import subprocess
import tempfile
from unittest.mock import patch

import yaml
from environment_cases import deploy
from regressions import load_module
import compose_email_cases
import seed_cleanup_cases
import restore_privacy_cases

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
CASES = (*EMAIL_CASES, *SEED_CASES, *compose_email_cases.CASES, *seed_cleanup_cases.CASES,
         *restore_privacy_cases.CASES)
# Stub -> its observable defect, plus an unaffected honest neighbour.
MUTATIONS = {
    'email-presence-only': ('email-channel-synthetic', 'email-channel-provider'),
    'email-first-value-wins': ('email-channel-duplicate', 'email-channel-provider'),
    'email-strip-channel': ('email-channel-space', 'email-channel-spaced-provider'),
    'seed-cooldown-sink-required': ('robot-seed-repeat-cooldown', 'robot-seed-fresh'),
    'seed-cooldown-unchecked': ('robot-seed-repeat-unconfirmed', 'robot-seed-repeat-cooldown'),
    'email-old-node-parser': ('email-compose-unset-braced', 'email-channel-provider'),
    'email-config-skipped': ('email-compose-unset-bare', 'robot-seed-fresh'),
    'email-blanket-dollar': ('email-compose-literal-quoted', 'email-channel-provider'),
    'email-config-secret-copy': ('email-compose-private-capture', 'robot-seed-fresh'),
    'seed-narrow-catch': ('robot-cleanup-needs-env', 'robot-seed-fresh'),
    'seed-restore-skipped': ('robot-cleanup-partial-switch', 'email-channel-provider'),
    'seed-primary-masked': ('robot-cleanup-phase-restore-failed', 'robot-seed-fresh'),
    'email-key-type-unchecked': ('email-compose-nonstring', 'email-channel-provider'),
    'email-up-envfile-reordered': ('email-compose-envfile-chain', 'robot-seed-fresh'),
    'email-up-environment-changed': ('email-compose-resolved', 'robot-seed-fresh'),
    'email-up-project-directory-changed': ('email-channel-provider', 'robot-seed-fresh'),
    'seed-secondary-silent': ('robot-cleanup-needs-env-restore-failed', 'robot-seed-fresh'),
    'seed-restore-failure-swallowed': ('robot-cleanup-success-restore-failed', 'robot-seed-fresh'),
    'seed-traceback-replaced': ('robot-cleanup-needs-env', 'robot-seed-fresh'),
}
MUTATIONS.update(restore_privacy_cases.MUTATIONS)
EDITS = {
    'email-presence-only': ("if values['AUTH_EMAIL_CHANNEL'] != 'provider':", 'if False:'),
    'email-first-value-wins': ("        values = json.loads(result.stdout)['services']['api']['environment']", "        values = json.loads(result.stdout)['services']['api']['environment']\n        text = Path(deploy['emailEnvFile']).read_text()\n        values.update(json.loads(subprocess.run(['node', str(HERE / 'dotenv.cjs')], input='\\n'.join(reversed(text.splitlines())), capture_output=True, text=True, check=True).stdout))"),
    'email-strip-channel': ("if values['AUTH_EMAIL_CHANNEL'] != 'provider':", "if values['AUTH_EMAIL_CHANNEL'].strip() != 'provider':"),
    'seed-cooldown-sink-required': ('        if status == 429:\n', "        if status == 429:\n            sink_code(values, config['email'])\n"),
    'seed-cooldown-unchecked': ("            if status != 200:\n                raise PhaseFailed('LOGIN_FAILED')\n        elif status == 200:", "            if False:\n                raise PhaseFailed('LOGIN_FAILED')\n        elif status == 200:"),
    'email-old-node-parser': ("        values = json.loads(result.stdout)['services']['api']['environment']", "        values = json.loads(subprocess.run(['node', str(HERE / 'dotenv.cjs')], input=Path(deploy['emailEnvFile']).read_text(), capture_output=True, text=True, check=True).stdout)"),
    'email-config-skipped': ('    check_email_env(deploy, command)\n', '    pass\n'),
    'email-blanket-dollar': ("        required = ('AUTH_EMAIL_CHANNEL',", "        if '$' in Path(deploy['emailEnvFile']).read_text():\n            raise NeedsEnv('dollar forbidden')\n        required = ('AUTH_EMAIL_CHANNEL',"),
    'email-config-secret-copy': ("        required = ('AUTH_EMAIL_CHANNEL',", "        (Path(deploy['buildDir']) / 'leak').write_text(result.stdout)\n        required = ('AUTH_EMAIL_CHANNEL',"),
    'seed-narrow-catch': ("    except BaseException as error:\n        primary = error\n        raise\n    finally:\n        try:\n            seed_channel(values, 'provider')\n            wait_ready(values)\n            reload_candidate(values)\n        except BaseException as error:\n            note('SEED_PROVIDER_RESTORE_FAILED')\n            if primary is None:\n                if isinstance(error, NeedsEnv):\n                    raise NeedsEnv('provider restoration unavailable') from None\n                raise", "    except PhaseFailed:\n        seed_channel(values, 'provider')\n        wait_ready(values)\n        reload_candidate(values)\n        raise\n    else:\n        seed_channel(values, 'provider')\n        wait_ready(values)\n        reload_candidate(values)"),
    'seed-restore-skipped': ("            seed_channel(values, 'provider')\n", "            pass\n"),
    'seed-primary-masked': ("            if primary is None:\n", "            if True:\n"),
    'email-key-type-unchecked': ("not isinstance(values.get(key), str) or not values[key]", "not values.get(key)"),
    'email-up-envfile-reordered': ("    run(command + ['up', '--detach'], 'STAGE_FAILED')", "    api['env_file'].reverse()\n    plan.write_text(yaml.safe_dump({'services': {'api': api}}))\n    run(command + ['up', '--detach'], 'STAGE_FAILED')"),
    'email-up-environment-changed': ("    run(command + ['up', '--detach'], 'STAGE_FAILED')", "    api['environment']['BREVO_API_KEY'] = 'wrong-effective-key'\n    plan.write_text(yaml.safe_dump({'services': {'api': api}}))\n    run(command + ['up', '--detach'], 'STAGE_FAILED')"),
    'email-up-project-directory-changed': ("    run(command + ['up', '--detach'], 'STAGE_FAILED')", "    run(command + ['--project-directory', str(folder.parent), 'up', '--detach'], 'STAGE_FAILED')"),
    'seed-secondary-silent': ("            note('SEED_PROVIDER_RESTORE_FAILED')", "            pass"),
    'seed-restore-failure-swallowed': ("            if primary is None:\n", "            if primary is None:\n                return\n"),
    'seed-traceback-replaced': ("        primary = error\n        raise\n", "        primary = error\n        raise error.with_traceback(None)\n"),
}
EDITS.update(restore_privacy_cases.EDITS)
EQUIVALENTS = {
    'envfile-mapping': ("[values['API_ENV_FILE'], values['EMAIL_ENV_FILE']]",
                        "[{'path': values['API_ENV_FILE']}, {'path': values['EMAIL_ENV_FILE']}]"),
    'explicit-project-directory': ("'--file', str(plan)]",
                                    "'--file', str(plan), '--project-directory', str(folder)]"),
}


def email_check(module, name, folder):
    return compose_email_cases.email_check(module, name, folder, EMAIL_CASES)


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
    # Legacy-parser mutants resolve their deliberately noncanonical bridge here.
    if adapter.name != 'stend_adapter.py':
        module.HERE = HERE
    if name in compose_email_cases.CASES:
        return compose_email_cases.email_check(module, name, folder)
    if name in seed_cleanup_cases.CASES:
        return seed_cleanup_cases.seed_check(module, name, folder)
    if name in restore_privacy_cases.CASES:
        return restore_privacy_cases.seed_check(module, name, folder)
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
        for variant, (before, after) in EQUIVALENTS.items():
            if source.count(before) != 1:
                raise RuntimeError('AUTH_EQUIVALENT_ANCHOR:' + variant)
            adapter = root / (variant + '.py')
            adapter.write_text(source.replace(before, after))
            for case in ('email-channel-provider', 'email-compose-resolved', 'email-compose-envfile-chain'):
                folder = root / (variant + '-' + case)
                folder.mkdir()
                errors = check(adapter, case, folder)
                failures += bool(errors)
                print('AUTH_EQUIVALENT', variant, case, 'GREEN', not errors, ','.join(errors))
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
