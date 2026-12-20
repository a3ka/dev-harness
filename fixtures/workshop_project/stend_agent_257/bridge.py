#!/usr/bin/env python3
"""Exercise existing 254 stage/ready API; replace only external HTTP/process IO."""
import contextlib
import io
import json
from pathlib import Path
import subprocess
from unittest.mock import patch
import uuid

from cases import World, Response, load

CASES = ('bridge-enabled', 'bridge-disabled', 'bridge-needs-env', 'bridge-failed')


def check(path, name, folder):
    if not path.is_file():
        return ['ADAPTER_MISSING']
    adapter = load(path)
    world = World(folder, None)
    email_env = {'AUTH_EMAIL_CHANNEL': 'provider', 'BREVO_API_KEY': world.marker + '_MAIL',
                 'BREVO_SENDER_EMAIL': world.config['email'], 'BREVO_SENDER_NAME': 'Synthetic stand',
                 'BREVO_REPLY_TO': world.config['email']}
    email_file = folder / 'email.env'
    email_file.write_text(''.join(key + '=' + value + '\n' for key, value in email_env.items()))
    email_file.chmod(0o600)
    document = {'version': 1, 'project': 'stend-bridge', 'apiUrl': 'http://127.0.0.1:18083',
                'previewUrl': 'https://candidate.example.test/preview', 'apiPort': 18083, 'previewPort': 18084,
                'upstreamFile': str(folder / 'upstream'), 'backCheckout': str(folder / 'back'),
                'mobCheckout': str(folder / 'mob'), 'mobileRoot': str(folder / 'mob/mobile'),
                'chromium': '/synthetic/chromium', 'evidenceDir': str(folder / 'evidence'),
                'buildDir': str(folder / 'build'), 'image': 'synthetic-back', 'pgUser': 'stand',
                'pgDb': 'stand', 'pgPassword': 'fixture-private', 'apiRoleName': 'narrow_api',
                'apiRolePassword': 'fixture-api-private', 'emailEnvFile': str(email_file),
                'apiEnv': {'ALLOWED_ORIGINS': 'http://127.0.0.1:18084'}, 'agentConfigFile': str(world.path)}
    if name == 'bridge-disabled':
        del document['agentConfigFile']
    else:
        # R-1200: agent deploy requires renewal; retain the helper rc oracle below.
        secret = folder / 'renewal-secret.json'
        secret.write_text(json.dumps({
            'renewalUrl': 'postgres://renew_' + uuid.uuid4().hex + ':' + world.marker + '@pg:5432/stand',
            'authorizerUrl': 'postgres://auth_' + uuid.uuid4().hex + ':' + world.marker + '@pg:5432/stand',
            'principalId': str(uuid.uuid4()), 'commandId': 'renew:257.' + uuid.uuid4().hex,
        }))
        secret.chmod(0o600)
        document['renewalSecretFile'] = str(secret)
    target = {'back': 'a' * 40, 'mob': 'b' * 40}
    values = adapter.compose_values(document, target, document['image'])
    expected_folder = Path(values['WEB_DIR']).parent
    expected = {'candidateDir': str(expected_folder), 'composeFile': str(expected_folder / 'compose.candidate.yml'),
                'project': values['PROJECT'], 'backendUrl': adapter.candidate_url(values, 'apiUrl')}
    seen, errors = [], []
    injected_rc = 2 if name == 'bridge-needs-env' else 1 if name == 'bridge-failed' else 0

    def process(argv, **kwargs):
        args = [str(x) for x in argv]
        if any(Path(arg).name == 'stend_agent.py' for arg in args):
            operation = next((op for op in ('prepare', 'probe') if op in args), None)
            seen.append(operation)
            if not kwargs.get('capture_output'):
                errors.append('BRIDGE_OUTPUT_NOT_CAPTURED')
            try:
                config_path = Path(args[args.index('--config') + 1])
                actual = json.loads(config_path.read_text())
                if any(actual.get(key) != value for key, value in expected.items()):
                    errors.append('BRIDGE_CANDIDATE_IDENTITY_LOST')
                if config_path.stat().st_mode & 0o777 != 0o600:
                    errors.append('BRIDGE_CONFIG_PUBLIC')
            except (OSError, ValueError, IndexError):
                errors.append('BRIDGE_CONFIG_MISSING')
            return subprocess.CompletedProcess(args, injected_rc, world.marker, world.marker)
        if args[:2] == ['docker', 'compose'] and 'config' in args:
            return subprocess.CompletedProcess(args, 0, json.dumps({'services': {'api': {
                'environment': email_env}}}), '')
        return subprocess.CompletedProcess(args, 0, '', '')

    caught = None
    out, err = io.StringIO(), io.StringIO()
    with (patch.object(subprocess, 'run', process), patch('urllib.request.urlopen', return_value=Response({})),
          contextlib.redirect_stdout(out), contextlib.redirect_stderr(err)):
        try:
            adapter.stage(document, target, document['image'])
            adapter.ready(document, target)
        except Exception as error:
            caught = error
    if name == 'bridge-disabled':
        if seen or caught:
            errors.append('LEGACY_254_CHANGED')
    elif injected_rc:
        if seen != ['prepare'] or caught is None:
            errors.append('BRIDGE_REFUSAL_NOT_PROPAGATED')
        elif injected_rc == 2 and not isinstance(caught, adapter.NeedsEnv):
            errors.append('BRIDGE_NEEDS_ENV_LOST')
    elif seen != ['prepare', 'probe'] or caught:
        errors.append('AGENT_BRIDGE_MISSING')
    if world.marker in out.getvalue() + err.getvalue():
        errors.append('BRIDGE_PRIVATE_DIAGNOSTIC_DISCLOSED')
    return sorted(set(errors))
