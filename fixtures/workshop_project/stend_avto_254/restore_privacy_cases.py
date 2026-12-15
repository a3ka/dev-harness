#!/usr/bin/env python3
"""И10: public seed/main, real process wrapper; only external effects replaced."""
import contextlib
import io
import json
from pathlib import Path
import re
import subprocess
import traceback
from unittest.mock import patch
import uuid

from environment_cases import deploy

# Stage/fault are independent inputs, not inferred from subject diagnostics.
CASES = {
    'robot-cleanup-restore-stderr-closed': ('provider', 'status'),
    'robot-cleanup-restore-argv-closed': ('provider', 'argv'),
    'robot-cleanup-restore-timeout-closed': ('provider', 'timeout'),
    'robot-cleanup-restore-oserror-closed': ('provider', 'oserror'),
    'robot-cleanup-restore-exception-closed': ('provider', 'missing'),
    'robot-cleanup-reload-stderr-closed': ('reload', 'status'),
    'robot-cleanup-reload-timeout-closed': ('reload', 'timeout'),
    'robot-cleanup-reload-oserror-closed': ('reload', 'oserror'),
    'robot-cleanup-reload-exception-closed': ('reload', 'missing'),
    'robot-cleanup-ready-exception-closed': ('ready', 'needs'),
}
MUTATIONS = {
    'restore-common-run-diagnostic': ('robot-cleanup-restore-stderr-closed', 'robot-seed-fresh'),
    'restore-stderr-despite-marker': ('robot-cleanup-restore-stderr-closed', 'robot-seed-fresh'),
    'restore-argv-despite-marker': ('robot-cleanup-restore-argv-closed', 'robot-seed-fresh'),
    'restore-exception-repr': ('robot-cleanup-restore-timeout-closed', 'robot-seed-fresh'),
    'restore-exception-traceback': ('robot-cleanup-restore-timeout-closed', 'robot-seed-fresh'),
    'restore-stdout-despite-marker': ('robot-cleanup-restore-stderr-closed', 'robot-seed-fresh'),
}
EDITS = {
    'restore-common-run-diagnostic': ('    if result.returncode:\n', "    if result.returncode:\n        note(' '.join(argv) + '\\n' + result.stderr)\n"),
    'restore-stderr-despite-marker': ('    if result.returncode:\n', '    if result.returncode:\n        note(result.stderr)\n'),
    'restore-argv-despite-marker': ('    if result.returncode:\n', "    if result.returncode:\n        note(' '.join(argv))\n"),
    'restore-exception-repr': ('    except subprocess.TimeoutExpired:\n', '    except subprocess.TimeoutExpired as error:\n        note(repr(error))\n'),
    'restore-exception-traceback': ('    except subprocess.TimeoutExpired:\n', '    except subprocess.TimeoutExpired:\n        __import__(\'traceback\').print_exc()\n'),
    'restore-stdout-despite-marker': ('    if result.returncode:\n', '    if result.returncode:\n        print(result.stdout)\n'),
}


def seed_check(module, name, folder):
    stage, fault = CASES[name]
    errors = []
    # Success/success controls marker placement and browser admission. Each fault
    # is also crossed with all primary outcomes, through both public interfaces.
    for primary_kind in ('needs', 'phase', 'unexpected', None):
        for failing in (False, True):
            for public in (False, True):
                world = folder / (str(primary_kind) + '-' + str(failing) + '-' + str(public))
                world.mkdir()
                document = deploy(world)
                marker = 'PRIVATE_' + uuid.uuid4().hex
                document['project'] = 'private-project-' + uuid.uuid4().hex
                secret = world / 'secret'
                secret.write_text('fixture-password\n')
                secret.chmod(0o600)
                config = {'email': 'robot@example.test', 'secretFile': str(secret)}
                target = {'back': 'c' * 40, 'mob': 'd' * 40}
                values = module.compose_values(document, target, document['image'] + ':' + target['back'])
                Path(values['WEB_DIR']).parent.mkdir(parents=True, exist_ok=True)
                primary = (module.NeedsEnv('fixture prerequisite unavailable') if primary_kind == 'needs'
                           else module.PhaseFailed('LOGIN_FAILED') if primary_kind == 'phase'
                           else ValueError('fixture unexpected failure') if primary_kind else None)
                events, browsers, injected, commands = [], [], [], []
                state = {'channel': 'provider', 'restoring': False}

                def external_fault(argv):
                    injected.append(stage)
                    if fault == 'timeout':
                        raise subprocess.TimeoutExpired(argv, 1, output=marker, stderr=marker)
                    if fault in ('oserror', 'missing'):
                        cls = FileNotFoundError if fault == 'missing' else OSError
                        raise cls(marker + ' ' + ' '.join(argv))
                    return subprocess.CompletedProcess(argv, 1, marker, marker if fault != 'argv' else '')

                def process(argv, **kwargs):
                    # No subject run/seed_channel/reload replacement: this is the
                    # actual subprocess boundary, including capture and timeout.
                    commands.append(tuple(str(argument) for argument in argv))
                    if not kwargs.get('capture_output'):
                        errors.append('RESTORE_PROCESS_NOT_CAPTURED')
                    if '--force-recreate' in argv:
                        synthetic = any(Path(str(item)).name == 'compose.seed.yml' for item in argv)
                        channel = 'synthetic' if synthetic else 'provider'
                        events.append(channel)
                        state.update(channel=channel, restoring=not synthetic)
                        if not synthetic and failing and stage == 'provider':
                            return external_fault(argv)
                    elif 'reload' in argv:
                        events.append('reload-' + state['channel'])
                        if state['restoring'] and failing and stage == 'reload':
                            return external_fault(argv)
                    if 'cat' in argv:
                        return subprocess.CompletedProcess(argv, 0, json.dumps({
                            'to': config['email'], 'kind': 'verify', 'code': '730419'}) + '\n', '')
                    return subprocess.CompletedProcess(argv, 0, '', '')

                def ready(*args, **kwargs):
                    events.append('ready-' + state['channel'])
                    if state['restoring'] and failing and stage == 'ready':
                        injected.append(stage)
                        raise module.NeedsEnv(marker + ' ' + str(world))

                def auth(origin, route, payload):
                    if primary:
                        raise primary
                    return 200, {}

                stdout, stderr = io.StringIO(), io.StringIO()
                caught, rc = None, None
                with (patch.object(module.subprocess, 'run', process),
                      patch.object(module, 'wait_ready', ready, create=True),
                      patch.object(module, 'public_auth', auth, create=True),
                      patch.object(module, 'browser', side_effect=lambda *a: browsers.append(a), create=True),
                      patch.object(module, 'load_deploy', return_value=document, create=True),
                      patch.object(module, 'load_config', return_value=config, create=True),
                      patch('sys.stdin', io.StringIO(json.dumps({'version': 1, 'operation': 'login', 'target': target}))),
                      contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr)):
                    try:
                        rc = module.main() if public else module.seed_robot(document, config, target)
                    except BaseException as error:
                        caught = error
                output = stdout.getvalue() + stderr.getvalue()
                # An escaping exception is another outward diagnostic channel,
                # including explicit causes/contexts and Python's traceback.
                exception_output = ''.join(traceback.format_exception(caught)) if caught else ''
                exposed = output + exception_output
                if marker in exposed:
                    errors.append('RESTORE_SECONDARY_CONTENT_DISCLOSED')
                if str(world) in exposed or document['project'] in exposed:
                    errors.append('RESTORE_PRIVATE_ARGV_DISCLOSED')
                # Check argv atoms in messages, not source-code lines included
                # by traceback formatting (those can legitimately name Docker).
                messages = output + (''.join(traceback.format_exception_only(caught)) if caught else '')
                if any(re.search(r'(?<!\w)' + re.escape(argument) + r'(?!\w)', messages)
                       for argv in commands for argument in argv):
                    errors.append('RESTORE_ARGV_DISCLOSED')
                if stderr.getvalue().splitlines().count('SEED_PROVIDER_RESTORE_FAILED') != int(failing):
                    errors.append('RESTORE_CLOSED_MARKER_WRONG')
                if injected != ([stage] if failing else []):
                    errors.append('RESTORE_FAULT_NOT_REACHED')
                if [event for event in events if event in ('synthetic', 'provider')] != ['synthetic', 'provider']:
                    errors.append('RESTORE_PROVIDER_ATTEMPT_COUNT')
                failed = bool(primary or failing)
                if bool(browsers) != bool(public and not failed):
                    errors.append('RESTORE_BROWSER_ADMISSION_WRONG')
                if not failed:
                    if caught or (public and rc != 0):
                        errors.append('RESTORE_HONEST_CONTROL_FAILED')
                    if events[-2:] != ['ready-provider', 'reload-provider']:
                        errors.append('RESTORE_HONEST_NOT_READY_RELOADED')
                    continue
                if primary and (not public or primary_kind == 'unexpected'):
                    if caught is not primary:
                        errors.append('RESTORE_PRIMARY_EXCEPTION_REPLACED')
                    elif 'auth' not in [frame.name for frame in traceback.extract_tb(caught.__traceback__)]:
                        errors.append('RESTORE_PRIMARY_TRACEBACK_LOST')
                else:
                    # run's public policy: missing executable -> NEEDS_ENV;
                    # process status/timeout -> LOGIN_FAILED. ready carries
                    # NEEDS_ENV; no browser is permitted for either outcome.
                    reason = ('NEEDS_ENV' if primary_kind == 'needs' or
                              (primary is None and fault in ('oserror', 'missing', 'needs'))
                              else 'LOGIN_FAILED')
                    if public:
                        try:
                            response = json.loads(stdout.getvalue())
                        except ValueError:
                            response = {}
                        expected_rc = 2 if reason == 'NEEDS_ENV' else 1
                        if caught or rc != expected_rc or response.get('reason') != reason or response.get('ok') is not False:
                            errors.append('RESTORE_PRIMARY_RC_REASON_REPLACED')
                    elif reason == 'NEEDS_ENV':
                        if not isinstance(caught, module.NeedsEnv):
                            errors.append('RESTORE_SECONDARY_TYPE_CHANGED')
                    elif not isinstance(caught, module.PhaseFailed) or caught.reason != reason:
                        errors.append('RESTORE_SECONDARY_REASON_CHANGED')
    return sorted(set(errors))
