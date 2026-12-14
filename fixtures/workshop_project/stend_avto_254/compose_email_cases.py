#!/usr/bin/env python3
"""И12 process boundary: literal Compose answers, never a second dotenv parser.

The fixture supplies effective values from outside the subject. It observes the
actual manifest/context sent to config and up. No Docker daemon or network runs.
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

KEYS = ('AUTH_EMAIL_CHANNEL', 'BREVO_API_KEY', 'BREVO_SENDER_EMAIL',
        'BREVO_SENDER_NAME', 'BREVO_REPLY_TO')
BASE = dict(zip(KEYS, ('provider', 'fixture-key', 'sender@example.test',
                       'Fixture', 'reply@example.test')))
# Text, externally supplied effective overrides, permitted, process fault.
CASES = {
    'email-compose-unset-braced': ('BREVO_API_KEY=${NOT_SET_254}\n', {'BREVO_API_KEY': ''}, False, None),
    'email-compose-unset-bare': ('BREVO_API_KEY=$NOT_SET_254\n', {'BREVO_API_KEY': ''}, False, None),
    'email-compose-cli-missing': ('', {}, False, 'missing'),
    'email-compose-cli-failed': ('', {}, False, 'failed'),
    'email-compose-invalid-json': ('', {}, False, 'json'),
    'email-compose-invalid-shape': ('', {}, False, 'shape'),
    'email-compose-nonstring': ('', {'BREVO_API_KEY': 254}, False, None),
    'email-compose-missing-key': ('', {'BREVO_REPLY_TO': None}, False, None),
    'email-compose-resolved': ('BREVO_API_KEY=${SET_KEY_254}\n', {'BREVO_API_KEY': 'process-key'}, True, None),
    'email-compose-envfile-chain': ('BREVO_API_KEY=${FIRST_FILE_254}\n', {'BREVO_API_KEY': 'first-file-key'}, True, None),
    'email-compose-literal-quoted': ("BREVO_API_KEY='fixture$NOT_SET_254'\n", {'BREVO_API_KEY': 'fixture$$NOT_SET_254'}, True, None),
    'email-compose-literal-escaped': ('BREVO_API_KEY=fixture$$NOT_SET_254\n', {'BREVO_API_KEY': 'fixture$$NOT_SET_254'}, True, None),
    'email-compose-literal-dollar': ('BREVO_API_KEY=fixture$!\n', {'BREVO_API_KEY': 'fixture$$!'}, True, None),
    'email-compose-sender-dollar': ("BREVO_SENDER_NAME='Fixture $Cash'\n", {'BREVO_SENDER_NAME': 'Fixture $$Cash'}, True, None),
    'email-compose-bom': ('', {}, True, None),
    'email-compose-private-capture': ('BREVO_API_KEY=private-token-254\n', {'BREVO_API_KEY': 'private-token-254'}, True, None),
}
for key in KEYS:
    for kind, value in (('empty', ''), ('nonstring', 254)):
        CASES['email-compose-' + key.lower().replace('_', '-') + '-' + kind] = (
            '', {key: value}, False, None)


class Boundary:
    """Only external command effects are replaced; the adapter remains real."""
    def __init__(self, document, effective, fault=None):
        self.document, self.effective, self.fault = document, effective, fault
        self.configs, self.effects, self.errors, self.argv = [], [], [], []
        self.real_run = subprocess.run

    def context(self, argv, kwargs):
        files = [argv[i + 1] for i, value in enumerate(argv[:-1]) if value in ('-f', '--file')]
        if len(files) != 1:
            self.errors.append('COMPOSE_SINGLE_CANDIDATE_PLAN_REQUIRED')
            return None
        cwd = Path(kwargs.get('cwd') or os.getcwd()).resolve()
        for i, item in enumerate(argv[:-1]):
            if item == '--project-directory':
                cwd = Path(argv[i + 1]).resolve()
        path = Path(files[0])
        if not path.is_absolute():
            path = cwd / path
        try:
            plan = yaml.safe_load(path.read_text())
            api = plan['services']['api']
            envfiles = [item['path'] if isinstance(item, dict) else item for item in api['env_file']]
            project_dir = cwd if '--project-directory' in argv else path.parent
            resolved = [str((project_dir / item).resolve()) for item in envfiles]
            if len(resolved) != 2 or resolved[-1] != self.document['emailEnvFile']:
                self.errors.append('COMPOSE_ENVFILE_ORDER')
            first = Path(resolved[0]).read_text()
            environment = api.get('environment', {})
            env = dict(os.environ if kwargs.get('env') is None else kwargs['env'])
            if env.get('SET_KEY_254') != 'process-key' or 'NOT_SET_254' in env:
                self.errors.append('COMPOSE_PROCESS_ENV_LOST')
            # Values are captured before subject resumes, not reread after up.
            return (str(path.resolve()), str(project_dir), tuple(resolved),
                    json.dumps(environment, sort_keys=True), env, first)
        except (OSError, KeyError, TypeError, ValueError):
            self.errors.append('COMPOSE_CONTEXT_UNREADABLE')
            return None

    def command(self, argv, reason=None, **kwargs):
        argv = [str(item) for item in argv]
        if argv[:2] != ['docker', 'compose']:
            if reason is None:
                return self.real_run(argv, **kwargs)
            self.effects.append(argv)
            return subprocess.CompletedProcess(argv, 0, '', '')
        self.argv.append(argv)
        if 'config' in argv:
            if '--format' not in argv or argv[argv.index('--format') + 1] != 'json':
                self.errors.append('COMPOSE_JSON_CONFIG_REQUIRED')
            self.configs.append(self.context(argv, kwargs))
            if not (kwargs.get('capture_output') or
                    (kwargs.get('stdout') == subprocess.PIPE and kwargs.get('stderr') == subprocess.PIPE)):
                self.errors.append('COMPOSE_CONFIG_NOT_PRIVATE_CAPTURE')
            if self.effects:
                self.errors.append('COMPOSE_CONFIG_AFTER_EFFECT')
            if self.fault == 'missing':
                raise FileNotFoundError('fixture CLI absent')
            output = json.dumps({'services': {'api': {'environment': self.effective}}})
            if self.fault == 'json':
                output = 'private-token-254: broken json'
            elif self.fault == 'shape':
                output = json.dumps({'services': []})
            text = kwargs.get('text') or kwargs.get('encoding') or kwargs.get('universal_newlines')
            diagnostic = 'private-token-254: private CLI diagnostic'
            result = subprocess.CompletedProcess(argv, 19 if self.fault == 'failed' else 0,
                                                 output if text else output.encode(),
                                                 diagnostic if text else diagnostic.encode())
            if kwargs.get('check') and result.returncode:
                raise subprocess.CalledProcessError(result.returncode, argv, output, result.stderr)
            return result
        self.effects.append(argv)
        if 'up' in argv:
            context = self.context(argv, kwargs)
            if not self.configs or context != self.configs[-1]:
                self.errors.append('COMPOSE_CONFIG_UP_CONTEXT_MISMATCH')
        return subprocess.CompletedProcess(argv, 0, '', '')


def email_check(module, name, folder, legacy_cases=None):
    if legacy_cases is not None:
        text, permitted = legacy_cases[name]
        if name != 'email-channel-missing-keys':
            text += ''.join(key + '=' + value + '\n' for key, value in BASE.items() if key != 'AUTH_EMAIL_CHANNEL')
        channel = {'email-channel-empty': '', 'email-channel-case': 'Provider',
                   'email-channel-space': ' provider'}.get(name, 'provider' if permitted else 'synthetic')
        effective = dict(BASE, AUTH_EMAIL_CHANNEL=channel)
        if name == 'email-channel-missing-keys':
            effective = {'AUTH_EMAIL_CHANNEL': 'provider'}
        fault = None
    else:
        suffix, overrides, permitted, fault = CASES[name]
        text = ''.join(key + '=' + value + '\n' for key, value in BASE.items()) + suffix
        if name == 'email-compose-bom':
            text = '\ufeff' + text
        effective = dict(BASE, **overrides)
        effective = {key: value for key, value in effective.items() if value is not None}
    document = deploy(folder)
    document['apiEnv']['FIRST_FILE_254'] = 'first-file-key'
    path = Path(document['emailEnvFile'])
    path.write_text(text)
    path.chmod(0o600)
    target = {'back': 'a' * 40, 'mob': 'b' * 40}
    request = {'version': 1, 'operation': 'stage', 'target': target}
    expected_rc, expected_reason = (0, 'OK') if permitted else (2, 'NEEDS_ENV')
    expected = {'version': 1, 'ok': permitted, 'reason': expected_reason,
                'candidate': target['back'] + '-' + target['mob']}
    boundary = Boundary(document, effective, fault)
    stdout, stderr = io.StringIO(), io.StringIO()
    error = None
    env = dict(os.environ, SET_KEY_254='process-key')
    env.pop('NOT_SET_254', None)
    with (patch.dict(os.environ, env, clear=True),
          patch.object(module, 'load_deploy', return_value=document, create=True),
          patch.object(module, 'load_config', return_value={}, create=True),
          patch.object(module, 'check_tunnel', return_value=None, create=True),
          patch.object(subprocess, 'run', boundary.command),
          patch('sys.stdin', io.StringIO(json.dumps(request))),
          contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr)):
        try:
            rc = module.main()
        except Exception as caught:
            rc, error = None, caught
    errors = list(boundary.errors)
    try:
        response = json.loads(stdout.getvalue())
    except ValueError:
        response = None
    if error is not None or rc != expected_rc or response != expected:
        errors.append('PROVIDER_ACCEPTANCE_EXPECTED' if permitted else 'PROVIDER_NEEDS_ENV_REQUIRED')
    if not boundary.configs:
        errors.append('COMPOSE_CONFIG_NOT_OBSERVED')
    if not permitted and boundary.effects:
        errors.append('EMAIL_REFUSAL_AFTER_STAGE_EFFECT')
    if permitted and not any('up' in argv for argv in boundary.effects):
        errors.append('PROVIDER_STAGE_NOT_REACHED')
    # The operator file is the only permitted disk location of the fixture key.
    needles = ('private-token-254',) if name == 'email-compose-private-capture' else ()
    outward = stdout.getvalue() + stderr.getvalue() + json.dumps(boundary.argv)
    for needle in needles:
        if needle in outward or any(needle.encode() in p.read_bytes() for p in folder.rglob('*') if p.is_file() and p != path):
            errors.append('EMAIL_CONFIG_SECRET_DISCLOSED')
    if fault and 'private-token-254' in stdout.getvalue() + stderr.getvalue():
        errors.append('EMAIL_CONFIG_DIAGNOSTIC_DISCLOSED')
    if path.read_text() != text or path.stat().st_mode & 0o777 != 0o600:
        errors.append('EMAIL_OPERATOR_FILE_CHANGED')
    return errors


def canonical_check():
    """Optional real CLI comparison; config only, never up/daemon/network."""
    from runtime_auth_cases import EMAIL_CASES
    inputs = []
    base_text = ''.join(key + '=' + value + '\n' for key, value in BASE.items())
    for name, (suffix, overrides, permitted, fault) in CASES.items():
        if fault or (not permitted and not suffix):
            continue
        text = ('\ufeff' if name == 'email-compose-bom' else '') + base_text + suffix
        inputs.append((name, text, dict(BASE, **overrides), {}))
    for name, (text, permitted) in EMAIL_CASES.items():
        if permitted:
            text += ''.join(key + '=' + value + '\n' for key, value in BASE.items() if key != 'AUTH_EMAIL_CHANNEL')
            inputs.append((name, text, dict(BASE), {}))
    inputs.append(('environment-priority', base_text + 'BREVO_API_KEY=${NOT_SET_254}\n',
                   dict(BASE, BREVO_API_KEY='manifest-key'), {'BREVO_API_KEY': 'manifest-key'}))
    failures = 0
    env = dict(os.environ, SET_KEY_254='process-key')
    env.pop('NOT_SET_254', None)
    with tempfile.TemporaryDirectory(prefix='compose-canon254-', dir=os.environ.get('TMPDIR') or '/tmp') as tmp:
        root = Path(tmp)
        project = root / 'project with spaces'
        project.mkdir()
        (project / 'first.env').write_text('AUTH_EMAIL_CHANNEL=synthetic\nFIRST_FILE_254=first-file-key\n')
        operator = project / 'operator.env'
        operator.touch(mode=0o600)
        plan = project / 'compose.yml'
        for name, text, expected, environment in inputs:
            operator.write_text(text)
            plan.write_text(yaml.safe_dump({'services': {'api': {
                'image': 'fixture:254', 'env_file': ['first.env', 'operator.env'],
                'environment': environment}}}))
            for explicit_project in (False, True):
                command = ['docker', 'compose', '--project-name', 'canon254', '--file', str(plan)]
                if explicit_project:
                    command += ['--project-directory', str(project)]
                command += ['config', '--format', 'json']
                try:
                    result = subprocess.run(command, cwd=root, env=env, capture_output=True, text=True, timeout=30)
                except OSError:
                    print('NOT_IMPLEMENTED: COMPOSE_CANON_CLI_ABSENT')
                    return 2
                try:
                    actual = json.loads(result.stdout)['services']['api']['environment']
                    valid = result.returncode == 0 and {key: actual.get(key) for key in KEYS} == expected
                except (ValueError, KeyError, TypeError):
                    valid = False
                failures += not valid
                print('COMPOSE_CANON', name, 'PROJECT_DIRECTORY', explicit_project, 'GREEN', valid)
    print('COMPOSE_CANON_CELLS', len(inputs) * 2, 'FAILURES', failures)
    return int(bool(failures))


if __name__ == '__main__':
    raise SystemExit(canonical_check())
