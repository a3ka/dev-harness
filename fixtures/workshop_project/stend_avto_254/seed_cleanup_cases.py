#!/usr/bin/env python3
"""И10: external synthetic/restore effects and exception priority, no Docker."""
import contextlib
import io
import json
from pathlib import Path
import subprocess
from unittest.mock import patch

import yaml
from environment_cases import deploy

# Primary fault, restore fault, fault after partial first up.
CASES = {
    'robot-cleanup-needs-env': ('needs', None, False),
    'robot-cleanup-phase-failed': ('phase', None, False),
    'robot-cleanup-unexpected': ('unexpected', None, False),
    'robot-cleanup-success-restore-failed': (None, 'phase', False),
    'robot-cleanup-needs-env-restore-failed': ('needs', 'phase', False),
    'robot-cleanup-phase-restore-failed': ('phase', 'needs', False),
    'robot-cleanup-partial-switch': ('needs', None, True),
}


def seed_check(module, name, folder):
    primary_kind, restore_kind, partial = CASES[name]
    document = deploy(folder)
    secret = folder / 'secret'
    secret.write_text('fixture-password\n')
    secret.chmod(0o600)
    config = {'email': 'robot@example.test', 'secretFile': str(secret)}
    target = {'back': 'c' * 40, 'mob': 'd' * 40}
    values = module.compose_values(document, target, document['image'] + ':' + target['back'])
    Path(values['WEB_DIR']).parent.mkdir(parents=True, exist_ok=True)
    def fault(kind, secondary=False):
        if kind == 'needs':
            return module.NeedsEnv('private-restore-detail-254' if secondary else 'fixture prerequisite unavailable')
        if kind == 'phase':
            return module.PhaseFailed('READY_FAILED' if secondary else 'LOGIN_FAILED')
        return ValueError('fixture unexpected failure') if kind else None
    errors = []
    # Direct call observes identity/traceback; public call observes rc/reason and
    # the absence of browser after failure. Both execute the real seed function.
    for public in (False, True):
        primary, secondary = fault(primary_kind), fault(restore_kind, True)
        expected = primary or secondary
        events, browsers = [], []
        state = {'channel': 'provider', 'primary_raised': False, 'restoring': False}
        def inject_primary():
            state['primary_raised'] = True
            raise primary
        def run(argv, reason, **kwargs):
            if '--force-recreate' in argv:
                channel = 'provider'
                for i, item in enumerate(argv[:-1]):
                    if item in ('--file', '-f') and Path(argv[i + 1]).name == 'compose.seed.yml':
                        channel = yaml.safe_load(Path(argv[i + 1]).read_text())['services']['api']['environment']['AUTH_EMAIL_CHANNEL']
                events.append(channel)
                if channel == 'synthetic':
                    state['channel'] = channel
                    if partial:
                        inject_primary()
                else:
                    state['restoring'] = True
                    if secondary:
                        raise secondary
                    state['channel'] = channel
            elif 'reload' in argv:
                events.append('reload-' + state['channel'])
                if primary and not partial and not state['primary_raised'] and not state['restoring']:
                    inject_primary()
            if 'cat' in argv:
                return subprocess.CompletedProcess(argv, 0, json.dumps({'to': config['email'], 'kind': 'verify', 'code': '730419'}) + '\n', '')
            return subprocess.CompletedProcess(argv, 0, '', '')
        def ready(*args, **kwargs):
            events.append('ready-' + state['channel'])
        def auth(origin, route, payload):
            return 200, {}
        stdout, stderr = io.StringIO(), io.StringIO()
        caught, rc = None, None
        with (patch.object(module, 'run', run, create=True),
              patch.object(module, 'wait_ready', ready, create=True),
              patch.object(module, 'public_auth', auth, create=True),
              patch.object(module, 'browser', side_effect=lambda *a: browsers.append(a), create=True),
              patch.object(module, 'load_deploy', return_value=document, create=True),
              patch.object(module, 'load_config', return_value=config, create=True),
              patch('sys.stdin', io.StringIO(json.dumps({'version': 1, 'operation': 'login', 'target': target}))),
              contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr)):
            try:
                if public:
                    rc = module.main()
                else:
                    module.seed_robot(document, config, target)
            except Exception as error:
                caught = error
        if [event for event in events if event in ('synthetic', 'provider')] != ['synthetic', 'provider']:
            errors.append('SEED_CLEANUP_NOT_ATTEMPTED')
        if secondary is None and (state['channel'] != 'provider' or events[-2:] != ['ready-provider', 'reload-provider']):
            errors.append('SEED_CLEANUP_NOT_READY_RELOADED')
        if public and not isinstance(expected, ValueError):
            reason = 'NEEDS_ENV' if isinstance(expected, module.NeedsEnv) else expected.reason
            expected_rc = 2 if isinstance(expected, module.NeedsEnv) else 1
            try:
                response = json.loads(stdout.getvalue())
            except ValueError:
                response = {}
            if caught is not None or rc != expected_rc or response.get('reason') != reason or response.get('ok') is not False:
                errors.append('SEED_PRIMARY_RC_REASON_REPLACED')
        elif caught is not expected:
            errors.append('SEED_PRIMARY_EXCEPTION_REPLACED')
        elif primary:
            trace = caught.__traceback__
            frames = []
            while trace:
                frames.append(trace.tb_frame.f_code.co_name)
                trace = trace.tb_next
            if 'inject_primary' not in frames:
                errors.append('SEED_PRIMARY_TRACEBACK_LOST')
        if browsers:
            errors.append('SEED_BROWSER_AFTER_FAILURE')
        # The direct call has no primary diagnostic from main: this specifically
        # witnesses the otherwise invisible secondary cleanup failure.
        if primary and secondary and not public and not stderr.getvalue().strip():
            errors.append('SEED_SECONDARY_DIAGNOSTIC_MISSING')
        if 'private-restore-detail-254' in stdout.getvalue() + stderr.getvalue() or 'fixture-password' in stdout.getvalue() + stderr.getvalue():
            errors.append('SEED_RESTORE_PRIVATE_DETAIL_DISCLOSED')
    return sorted(set(errors))
