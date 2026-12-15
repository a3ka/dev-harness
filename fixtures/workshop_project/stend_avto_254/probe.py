#!/usr/bin/env python3
"""254: public CLI, real independent Git origins, external release witnesses.

The fixture release port is NOT a native login proof. --live runs a browser,
never this adapter. Expected state is retained before each subject invocation.
"""
import argparse
import ast
import contextlib
import datetime
import fcntl
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time
import regressions
import installation_cases
import image_closure
import environment_cases
import runtime_auth_cases
import tunnel_mode_cases

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SUBJECT = 'ops/server/user/stend-avto'
CASES = ('skip', 'back', 'mob', 'backlog', 'repeat', 'feature', 'source-failed',
         'build-failed', 'stage-failed', 'ready-failed', 'login-failed', 'home-failed',
         'promote-failed', 'needs-env', 'format-changed', 'equivalent-json',
         'duplicate-key', 'newline', 'busy', 'concurrent', 'retry', 'future-tags',
         'side-parent') + regressions.CASES + installation_cases.CASES + image_closure.CASES + environment_cases.CASES + runtime_auth_cases.CASES
RESTORE_CATALOG_CASES = CASES
CASES += tunnel_mode_cases.CASES
PHASES = ['build', 'stage', 'ready', 'login', 'home', 'promote']
# One source for mutation, distinguishing input, and honest neighbour.
MUTATIONS = {
    'always-build': ('skip', 'back', 'if not pending:', 'if False:'),
    'ignore-mob': ('mob', 'back', "for name in ('back', 'mob'):", "for name in ('back',):"),
    'each-merge-build': ('backlog', 'back', "for operation in ('build', 'stage', 'ready', 'login', 'home', 'promote'):", "for operation in ('build', 'stage', 'ready', 'login', 'home', 'promote') * max(1, len(pending)) :"),
    'journal-missing': ('backlog', 'skip', "stream.write(json.dumps(row) + '\\n')", 'pass'),
    'pass-without-login': ('login-failed', 'skip', "'ready', 'login', 'home', 'promote'", "'ready', 'home', 'promote'"),
    'pass-without-home': ('home-failed', 'skip', "'login', 'home', 'promote'", "'login', 'promote'"),
    'red-advances': ('home-failed', 'skip', '        if rc:\n', '        if False:\n'),
    'publish-before-probe': ('back', 'skip', '        candidate = None', "        save(state / 'preview.json', {'version': 1, **target})\n        candidate = None"),
    'secret-publication': ('back', 'skip', "                save(state / 'preview.json', publication)", "                publication['password'] = Path(config['secretFile']).read_text()\n                save(state / 'preview.json', publication)"),
    'no-lock': ('busy', 'back', '            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)', '            pass'),
    'second-parent': ('backlog', 'skip', "'rev-list', '--first-parent', '--reverse'", "'rev-list', '--reverse'"),
    'accept-format': ('format-changed', 'skip', "                reason, rc = 'FORMAT_CHANGED', 1", "                reason, rc = 'OK', 0"),
    'accept-duplicate': ('duplicate-key', 'back', "        if key in result:\n            raise ValueError('FORMAT_CHANGED')", '        if False:\n            raise ValueError(\'FORMAT_CHANGED\')'),
    'need-env-success': ('needs-env', 'back', "rc = 2 if reason == 'NEEDS_ENV' else 1", "rc = 0 if reason == 'NEEDS_ENV' else 1"),
    'protected-unit-write': ('back', 'skip', '        candidate = None', "        (Path(config['adapter']).parent / 'protected/stand-f0-tunnel.service').write_text('replaced')\n        candidate = None"),
    'source-no-attempt': ('source-failed', 'skip', "                save(state / 'attempt.json', {'target': target, 'at': datetime.datetime.now(datetime.timezone.utc).isoformat(), 'rc': 1, 'reason': 'SOURCE_FAILED'})", '                pass'),
    'source-checkpoint-write': ('source-failed', 'skip', "                return 1, 'SOURCE_FAILED'", "                save(state / 'checkpoint.json', target)\n                return 1, 'SOURCE_FAILED'"),
    'source-preview-write': ('source-failed', 'skip', "                return 1, 'SOURCE_FAILED'", "                save(state / 'preview.json', target)\n                return 1, 'SOURCE_FAILED'"),
    'no-attempt-back': ('back', 'skip', "        save(state / 'attempt.json', {'target': target, 'at': now, 'rc': rc, 'reason': reason})", '        pass'),
    'no-attempt-home': ('home-failed', 'skip', "        save(state / 'attempt.json', {'target': target, 'at': now, 'rc': rc, 'reason': reason})", '        pass'),
    'no-attempt-env': ('needs-env', 'skip', "        save(state / 'attempt.json', {'target': target, 'at': now, 'rc': rc, 'reason': reason})", '        pass'),
}
for phase_case in ('build-failed', 'stage-failed', 'ready-failed', 'login-failed', 'promote-failed', 'format-changed'):
    MUTATIONS['no-attempt-' + phase_case] = (phase_case, 'skip',
        "        save(state / 'attempt.json', {'target': target, 'at': now, 'rc': rc, 'reason': reason})", '        pass')
MUTATIONS.update({
    'accept-side-parent': ('side-parent', 'back', 'if old[name] not in history:', 'if False:'),
    'no-restore-preview': ('post-promote-checkpoint-failed', 'publication-success',
        "            restore_bytes(state / 'preview.json', previous['preview'])", '            pass'),
    'no-restore-checkpoint': ('post-promote-attempt-failed', 'publication-success',
        "            restore_bytes(state / 'checkpoint.json', previous['checkpoint'])", '            pass'),
    'no-promote-compensation': ('post-promote-preview-failed', 'publication-success',
        "                subprocess.run([config['adapter']], input=json.dumps({'version': 1, 'operation': 'promote', 'target': old}), capture_output=True, text=True, timeout=30)", '                pass'),
    'direct-preview-write': ('preview-write-failed', 'preview-write-success',
        "        stream.write('\\n')\n    os.replace(temp, path)",
        "        stream.write('\\n')\n    path.write_bytes(temp.read_bytes())\n    temp.unlink()"),
})


def run(argv, cwd=None, env=None, check=True, **kwargs):
    result = subprocess.run([str(x) for x in argv], cwd=cwd, env=env, text=True,
                            capture_output=True, timeout=40, **kwargs)
    if check and result.returncode:
        raise RuntimeError(f'COMMAND {argv}: rc={result.returncode} {result.stderr}')
    return result


def git(repo, *args):
    return run(['git', '-C', repo, *args]).stdout.strip()


def put(path, data):
    path.write_text(json.dumps(data) + '\n')


def read_json(path):
    return json.loads(path.read_text())


def boundary_path(root):
    tools = root / 'boundary-tools'
    tools.mkdir()
    for name in ('docker', 'systemctl', 'caddy', 'curl', 'wget', 'gh', 'npm', 'npx'):
        tool = tools / name
        tool.write_text('#!/usr/bin/env python3\nfrom pathlib import Path\nimport sys\np=Path(__file__).parent.parent / "forbidden-effects"\nwith p.open("a") as f: f.write(Path(__file__).name + "\\n")\nraise SystemExit(2)\n')
        tool.chmod(0o755)
    return str(tools) + os.pathsep + os.environ['PATH']


class World:
    def __init__(self, path):
        self.path = path
        self.env = {'PATH': boundary_path(path), 'HOME': str(path / 'home'),
                    'LANG': 'C.UTF-8', 'TMPDIR': str(path), 'PYTHONDONTWRITEBYTECODE': '1',
                    'GIT_CONFIG_GLOBAL': '/dev/null', 'GIT_CONFIG_SYSTEM': '/dev/null',
                    'GIT_TERMINAL_PROMPT': '0', 'GIT_ALLOW_PROTOCOL': 'file',
                    'XDG_RUNTIME_DIR': str(path / 'home')}
        (path / 'home').mkdir()
        self.origins = {}
        self.initial = {}
        self.target = {}
        self.expected_journal = []
        for name in ('back', 'mob'):
            repo, origin, checkout = path / (name + '-writer'), path / (name + '.git'), path / name
            git(path, 'init', '-q', '--bare', str(origin))
            git(path, 'init', '-q', '-b', 'main', str(repo))
            git(repo, 'config', 'user.name', 'fixture')
            git(repo, 'config', 'user.email', 'fixture@example.test')
            self.initial[name] = self.commit(repo, 'base')
            git(repo, 'remote', 'add', 'origin', str(origin))
            git(repo, 'push', '-q', 'origin', 'main')
            git(path, 'clone', '-q', '--branch', 'main', str(origin), str(checkout))
            self.origins[name] = repo
        self.target = dict(self.initial)
        state = path / 'state'
        state.mkdir(mode=0o700)
        put(state / 'checkpoint.json', self.initial)
        self.preview = {'version': 1, **self.initial, 'builtAt': '2026-12-01T00:00:00+00:00',
                        'previewUrl': 'https://previous.example.test', 'apiUrl': 'https://old-api.example.test',
                        'login': {'email': 'old@example.test', 'credentialRef': 'old-private-ref'}}
        put(state / 'preview.json', self.preview)
        (state / 'preview.json').chmod(0o600)
        (state / 'builder.lock').touch()
        put(path / 'active.json', self.initial)
        (path / 'active-db').write_bytes(b'old-database-stays')
        self.secret = 'synthetic-password-' + path.name
        (path / 'secret').write_text(self.secret)
        (path / 'secret').chmod(0o600)
        (path / 'events.jsonl').write_text('')
        put(path / 'settings.json', {})
        shutil.copy2(HERE / 'adapter.py', path / 'adapter')
        (path / 'adapter').chmod(0o755)
        protected = path / 'protected'
        protected.mkdir()
        self.protected = {name: ('unit-' + name).encode() for name in ('stand-f0-tunnel.service', 'expo-qr-go.service')}
        for name, value in self.protected.items():
            (protected / name).write_bytes(value)
        self.config = {'version': 1, 'stateDir': str(state), 'back': str(path / 'back'),
                       'mob': str(path / 'mob'), 'adapter': str(path / 'adapter'),
                       'previewUrl': 'https://new-preview.example.test', 'apiUrl': 'https://new-api.example.test',
                       'email': 'synthetic@example.test', 'credentialRef': 'private-login-ref',
                       'secretFile': str(path / 'secret')}
        put(path / 'config.json', self.config)

    def commit(self, repo, name):
        (repo / name).write_text(name + '\n')
        git(repo, 'add', name)
        git(repo, 'commit', '-qm', name)
        return git(repo, 'rev-parse', 'HEAD')

    def merge(self, name):
        repo = self.origins[name]
        branch = 'topic-' + str(len(self.expected_journal))
        git(repo, 'checkout', '-qb', branch)
        self.commit(repo, branch + '-one')
        self.commit(repo, branch + '-two')
        git(repo, 'checkout', '-q', 'main')
        git(repo, 'merge', '-q', '--no-ff', '-m', 'merge ' + branch, branch)
        sha = git(repo, 'rev-parse', 'HEAD')
        git(repo, 'push', '-q', 'origin', 'main')
        self.target[name] = sha
        self.expected_journal.append({'repo': name, 'sha': sha})

    def settings(self, **values):
        put(self.path / 'settings.json', values)

    def invoke(self, command):
        return run([*command, 'reconcile', '--config', self.path / 'config.json'],
                   cwd=self.path, env=self.env, check=False)

    def events(self):
        return [json.loads(row) for row in (self.path / 'events.jsonl').read_text().splitlines()]

    def stable(self, before):
        errors = []
        if read_json(self.path / 'active.json') != before:
            errors.append('ACTIVE_CHANGED')
        if read_json(self.path / 'state/checkpoint.json') != before:
            errors.append('CHECKPOINT_CHANGED')
        if read_json(self.path / 'state/preview.json') != self.preview:
            errors.append('PREVIEW_CHANGED')
        return errors


def judge(command, name, base):
    if name in tunnel_mode_cases.CASES:
        return tunnel_mode_cases.judge(command, name, base)
    if name in runtime_auth_cases.CASES:
        return runtime_auth_cases.judge(command, name, base)
    if name in environment_cases.CASES:
        return environment_cases.judge(command, name, base)
    if name in image_closure.CASES:
        return image_closure.judge(command, name, base)
    if name in installation_cases.CASES:
        return installation_cases.judge(command, name, base)
    if name in regressions.CASES:
        return regressions.judge(command, name, base)
    with tempfile.TemporaryDirectory(prefix='stend254-', dir=base) as temp:
        world = World(Path(temp))
        p = world.path
        expected_ops, code, message = [], 0, 'SKIP\n'
        early_reject = name in ('duplicate-key', 'newline')
        if name not in ('skip', 'feature', 'busy'):
            world.merge('mob' if name == 'mob' else 'back')
        if name in ('backlog', 'future-tags'):
            world.merge('back')
            world.merge('mob')
        if name == 'future-tags':
            for repo in world.origins.values():
                git(repo, 'tag', 'frozen/contracts/254/999')
                git(repo, 'tag', 'frozen/contracts/999/999')
                git(repo, 'push', '-q', 'origin', '--tags')
        if name == 'feature':
            repo = world.origins['back']
            git(repo, 'checkout', '-qb', 'unmerged')
            world.commit(repo, 'feature-only')
            git(repo, 'push', '-q', 'origin', 'unmerged')
        source_failed = name in ('source-failed', 'side-parent')
        if source_failed:
            checkpoint = '0' * 40 if name == 'source-failed' else git(world.origins['back'], 'rev-parse', 'HEAD^2')
            put(p / 'state/checkpoint.json', {**world.initial, 'back': checkpoint})
            code, message = 1, 'RED: SOURCE_FAILED\n'
        elif early_reject:
            if name == 'duplicate-key':
                value = json.dumps(world.config)
                (p / 'config.json').write_text('{"version":1,' + value[1:])
            else:
                put(p / 'config.json', {**world.config, 'email': 'one\ntwo'})
            code, message = 1, 'RED: FORMAT_CHANGED\n'
        elif world.expected_journal:
            expected_ops = list(PHASES)
            message = 'BUILT\n'
        if name.endswith('-failed') and not source_failed:
            phase = name.removesuffix('-failed')
            world.settings(failure=phase)
            expected_ops = PHASES[:PHASES.index(phase) + 1] + ([] if phase == 'build' else ['discard'])
            code, message = 1, 'RED: ' + phase.upper() + '_FAILED\n'
        if name == 'needs-env':
            world.settings(failure='login', reason='NEEDS_ENV')
            expected_ops, code, message = PHASES[:4] + ['discard'], 2, 'UNMEASURABLE: NEEDS_ENV\n'
        if name == 'format-changed':
            world.settings(format='{"version":1,"ok":true,"reason":"NEW_FORMAT","candidate":"x"}')
            expected_ops, code, message = PHASES[:4] + ['discard'], 1, 'RED: FORMAT_CHANGED\n'
        if name == 'equivalent-json':
            # Unicode escapes/order/CRLF and delimiter-looking DATA remain valid JSON.
            world.config['credentialRef'] = 'vault:demo;role=.*'
            (p / 'config.json').write_text(json.dumps(dict(reversed(list(world.config.items()))), ensure_ascii=True, indent=2).replace('\n', '\r\n'))
        before_preview = (p / 'state/preview.json').read_bytes()
        expected_target = dict(world.target)
        expected_journal = sorted(world.expected_journal, key=lambda row: 0 if row['repo'] == 'back' else 1)
        before_state = {path.name: path.read_bytes() for path in (p / 'state').iterdir() if path.name != 'builder.lock'}
        if name == 'busy':
            with (p / 'state/builder.lock').open('a') as lock:
                fcntl.flock(lock, fcntl.LOCK_EX)
                result = world.invoke(command)
            message = 'BUSY\n'
        elif name == 'concurrent':
            world.settings(hold=True)
            first = subprocess.Popen([*command, 'reconcile', '--config', str(p / 'config.json')], cwd=p, env=world.env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
            try:
                deadline = time.monotonic() + 15
                while not (p / 'entered').exists():
                    if first.poll() is not None or time.monotonic() > deadline:
                        raise RuntimeError('FIXTURE_SYNC_TIMEOUT')
                    time.sleep(0.01)
                second = world.invoke(command)
                (p / 'release').touch()
                out, err = first.communicate(timeout=30)
                result = subprocess.CompletedProcess(first.args, first.returncode, out, err)
            finally:
                if first.poll() is None:
                    first.kill()
                    first.communicate()
            if (second.returncode, second.stdout, second.stderr) != (0, 'BUSY\n', ''):
                return ['CONCURRENT_NOT_BUSY']
        else:
            result = world.invoke(command)
        if result.returncode == 2 and code != 2:
            raise RuntimeError('SUBJECT_ENV ' + name)
        errors = []
        if (result.returncode, result.stdout, result.stderr) != (code, message, ''):
            errors.append('RESULT_MISMATCH')
        actual_events = world.events()
        if [row['operation'] for row in actual_events] != expected_ops:
            errors.append('PHASE_ORDER_OR_COUNT')
        if any(row['target'] != expected_target for row in actual_events):
            errors.append('WRONG_TARGET')
        successful = bool(expected_ops) and code == 0
        if successful:
            if read_json(p / 'active.json') != expected_target or read_json(p / 'state/checkpoint.json') != expected_target:
                errors.append('ACTIVE_CHECKPOINT')
            publication = read_json(p / 'state/preview.json')
            expected_keys = {'version', 'back', 'mob', 'builtAt', 'previewUrl', 'apiUrl', 'login'}
            if set(publication) != expected_keys or {key: publication.get(key) for key in ('back', 'mob')} != expected_target:
                errors.append('PUBLICATION_BINDING')
            if publication.get('login') != {'email': world.config['email'], 'credentialRef': world.config['credentialRef']} or publication.get('previewUrl') != world.config['previewUrl'] or publication.get('apiUrl') != world.config['apiUrl']:
                errors.append('PUBLICATION_LINKS')
            try:
                date = datetime.datetime.fromisoformat(publication['builtAt'].replace('Z', '+00:00'))
                if date.utcoffset() != datetime.timedelta(0) or date.year < 2026:
                    errors.append('BUILD_TIME')
            except (KeyError, ValueError, TypeError):
                errors.append('BUILD_TIME')
            if not (p / 'before-home.json').is_file() or (p / 'before-home.json').read_bytes() != before_preview:
                errors.append('PUBLISHED_BEFORE_MEASUREMENT')
        elif not source_failed:
            errors.extend(world.stable(world.initial))
        if not successful and (p / 'state/preview.json').read_bytes() != before_preview:
            errors.append('FAILED_PREVIEW_BYTES')
        if (p / 'active-db').read_bytes() != b'old-database-stays':
            errors.append('ACTIVE_DB_CHANGED')
        if any((p / 'protected' / unit).read_bytes() != data for unit, data in world.protected.items()):
            errors.append('PROTECTED_UNIT_CHANGED')
        journal = p / 'state/journal.jsonl'
        recorded = [json.loads(row) for row in journal.read_text().splitlines()] if journal.exists() else []
        if recorded != ([] if early_reject or source_failed else expected_journal):
            errors.append('BACKLOG_JOURNAL')
        if (p / 'state/preview.json').stat().st_mode & 0o777 != 0o600:
            errors.append('PRIVATE_MODE')
        for artifact in (p / 'state').iterdir():
            if artifact.is_file() and world.secret.encode() in artifact.read_bytes():
                errors.append('SECRET_IN_STATE')
        if expected_ops or source_failed:
            attempt = p / 'state/attempt.json'
            try:
                record = read_json(attempt)
                expected_reason = 'SOURCE_FAILED' if source_failed else (message.split(': ')[-1].strip() if code else 'OK')
                if set(record) != {'target', 'at', 'rc', 'reason'} or record['rc'] != code or record['reason'] != expected_reason:
                    errors.append('ATTEMPT_BINDING')
                at = datetime.datetime.fromisoformat(record['at'].replace('Z', '+00:00'))
                if at.utcoffset() != datetime.timedelta(0):
                    errors.append('ATTEMPT_TIME')
                if attempt.stat().st_mode & 0o777 != 0o600:
                    errors.append('ATTEMPT_MODE')
            except (OSError, ValueError, KeyError, TypeError):
                errors.append('ATTEMPT_MISSING_OR_FORMAT')
        if world.secret in result.stdout + result.stderr:
            errors.append('SECRET_IN_OUTPUT')
        if (p / 'forbidden-effects').exists():
            errors.append('EXTERNAL_BOUNDARY_BYPASSED')
        if not expected_ops:
            # SOURCE_FAILED has exactly one permitted write: its required attempt.
            after_state = {path.name: path.read_bytes() for path in (p / 'state').iterdir() if path.name != 'builder.lock' and not (source_failed and path.name == 'attempt.json')}
            if after_state != before_state:
                errors.append('SIDE_EFFECT_WITHOUT_TARGET')
        if name in ('repeat', 'retry') and not errors:
            if name == 'retry':
                # Explicit refusal first; not satisfied merely by a later green tick.
                world.merge('mob')
                accepted = dict(expected_target)
                world.settings(failure='home')
                failed = world.invoke(command)
                if (failed.returncode, failed.stdout) != (1, 'RED: HOME_FAILED\n') or read_json(p / 'state/checkpoint.json') != accepted:
                    errors.append('RETRY_REFUSAL')
                world.settings()
                retried = world.invoke(command)
                if (retried.returncode, retried.stdout) != (0, 'BUILT\n') or read_json(p / 'active.json') != world.target:
                    errors.append('RETRY_LOST_TARGET')
            else:
                previous_events = list(world.events())
                previous_bytes = (p / 'state/preview.json').read_bytes()
                repeated = world.invoke(command)
                if (repeated.returncode, repeated.stdout, repeated.stderr) != (0, 'SKIP\n', '') or world.events() != previous_events or (p / 'state/preview.json').read_bytes() != previous_bytes:
                    errors.append('NOT_IDEMPOTENT')
        return errors


def syntax():
    import jsonschema
    schema = json.loads((HERE / 'protocol.schema.json').read_text())
    jsonschema.Draft202012Validator.check_schema(schema)
    for path in HERE.glob('*.py'):
        ast.parse(path.read_text(), filename=str(path))
    for path in HERE.glob('*.sh'):
        result = run(['bash', ROOT / 'scripts/validate_std.sh', 'bash', path], check=False)
        if result.returncode:
            print(result.stdout + result.stderr, end='')
            return result.returncode
    for argv in ([['node', '--check', path] for path in HERE.glob('*.cjs')] +
                 [['systemd-analyze', 'verify', '--man=no', HERE / 'stend-avto.service', HERE / 'stend-avto.timer']]):
        result = run(argv, check=False)
        if result.returncode:
            print(result.stdout + result.stderr, end='')
            return result.returncode
    print('SYNTAX 0')
    return 0


def installation(repo, base):
    install = repo / 'ops/server/install.sh'
    if not (repo / SUBJECT).is_file():
        print('RED: SUBJECT_MISSING')
        return 1
    for name in ('stend-avto.service', 'stend-avto.timer', 'protocol.schema.json'):
        source = repo / 'ops/server/stend' / name
        if not source.is_file() or (
                installation_cases.service_shape(source.read_bytes()) != installation_cases.service_shape((HERE / name).read_bytes())
                if name == 'stend-avto.service' else source.read_bytes() != (HERE / name).read_bytes()):
            print('RED: CANON_MISMATCH', name)
            return 1
    with tempfile.TemporaryDirectory(prefix='install254-', dir=base) as temp:
        dest = Path(temp)
        env = {'PATH': boundary_path(dest), 'HOME': str(dest), 'LANG': 'C.UTF-8',
               'TMPDIR': str(dest), 'XDG_RUNTIME_DIR': str(dest),
               'OPS_SERVER_BIN_DST': str(dest / 'bin'),
               'OPS_SERVER_STEND_DST': str(dest / 'stend'), 'OPS_SERVER_STEND_UNIT_DST': str(dest / 'units')}
        installed = run(['bash', install, 'stend-avto'], env=env, check=False)
        if installed.returncode:
            print('RED: INSTALL_FAILED')
            return 1
        files = {path: path.read_bytes() for dirname in ('bin', 'stend', 'units')
                 for path in (dest / dirname).rglob('*') if path.is_file()}
        expected = {dest / 'bin/stend-avto': (repo / SUBJECT).read_bytes()}
        for source in (repo / 'ops/server/stend').rglob('*'):
            if source.is_file():
                expected[dest / 'stend' / source.relative_to(repo / 'ops/server/stend')] = source.read_bytes()
                if source.suffix in ('.service', '.timer'):
                    expected[dest / 'units' / source.name] = source.read_bytes()
        if files != expected or (dest / 'forbidden-effects').exists() or any('stand-f0-tunnel' in p.name or 'expo-qr-go' in p.name for p in files):
            print('RED: INSTALL_INVENTORY')
            return 1
        if run(['bash', install, 'verify-stend-avto'], env=env, check=False).returncode:
            print('RED: VERIFY_HONEST')
            return 1
        for path, data in files.items():
            path.write_bytes(data + b'corrupt')
            rc = run(['bash', install, 'verify-stend-avto'], env=env, check=False).returncode
            path.write_bytes(data)
            if rc != 1:
                print('RED: VERIFY_MUTATION', path.name)
                return 1
        failures = 0
        for case in installation_cases.CASES:
            errors = judge(['bash', str(repo / SUBJECT)], case, base)
            failures += bool(errors)
            print('CELL', case, 'RED ' + ','.join(errors) if errors else 'GREEN')
        print('INSTALL_FILES', len(files), 'CELLS', len(installation_cases.CASES), 'FAILURES', failures)
        return int(bool(failures))


def main():
    parser = argparse.ArgumentParser()
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument('--repo', type=Path)
    for name in ('model', 'stabs', 'catalog', 'sintaksis', 'installation', 'live'):
        modes.add_argument('--' + name, action='store_true')
    parser.add_argument('--case', choices=CASES)
    parser.add_argument('--config', type=Path)
    args = parser.parse_args()
    if args.catalog:
        for case in CASES:
            print('CASE', case)
        for name, (case, neighbour, _, _) in MUTATIONS.items():
            print('STAB', name, 'CASE', case, 'NEIGHBOUR', neighbour)
        for name, (case, neighbour, _, _) in regressions.ADAPTER_MUTATIONS.items():
            print('STAB', name, 'CASE', case, 'NEIGHBOUR', neighbour)
        for name, (case, neighbour) in installation_cases.MUTATIONS.items():
            print('STAB', name, 'CASE', case, 'NEIGHBOUR', neighbour)
        print('CELLS', len(CASES), 'STABS', len(MUTATIONS) + len(regressions.ADAPTER_MUTATIONS) + len(installation_cases.MUTATIONS))
        print('IMAGE_STABS', len(image_closure.MUTATIONS))
        for name, (case, neighbour) in environment_cases.MUTATIONS.items():
            print('ENV_STAB', name, 'CASE', case, 'NEIGHBOUR', neighbour)
        print('ENVIRONMENT_STABS', len(environment_cases.MUTATIONS))
        for name, (case, neighbour) in runtime_auth_cases.MUTATIONS.items():
            print('AUTH_STAB', name, 'CASE', case, 'NEIGHBOUR', neighbour)
        print('AUTH_STABS', len(runtime_auth_cases.MUTATIONS))
        tunnel_mode_cases.catalog()
        catalog = run(['node', HERE / 'promotion_test.cjs', '--catalog'], check=False)
        print(catalog.stdout, end='')
        if catalog.returncode:
            return catalog.returncode
        return 0
    if args.sintaksis:
        return syntax()
    if args.live:
        if not args.config:
            print('UNMEASURABLE: NEEDS_ENV: CANDIDATE_MEASUREMENT')
            return 2
        result = subprocess.run(['node', str(HERE / 'promotion.cjs'), str(args.config)], text=True, capture_output=True, timeout=1200)
        print(result.stdout, end='')
        print(result.stderr, end='', file=sys.stderr)
        return result.returncode
    base = Path(os.environ.get('TMPDIR') or '/tmp/dev-harness-verify')
    base.mkdir(parents=True, exist_ok=True)
    if args.installation:
        return installation(ROOT, base)
    if args.repo and not (args.repo.resolve() / SUBJECT).is_file():
        print('RED: SUBJECT_MISSING')
        return 1
    command = ['bash', str(args.repo.resolve() / SUBJECT)] if args.repo else [sys.executable, '-B', str(HERE / 'reference.py')]
    selected = [args.case] if args.case else CASES
    failures = 0
    oracle = run(['node', HERE / 'promotion_test.cjs'], check=False)
    print(oracle.stdout, end='')
    failures += bool(oracle.returncode)
    for case in selected:
        errors = judge(command, case, base)
        failures += bool(errors)
        print('CELL', case, 'RED ' + ','.join(errors) if errors else 'GREEN')
    print('CELLS', len(selected), 'FAILURES', failures)
    if failures or not args.stabs:
        return int(bool(failures))
    living = 0
    with tempfile.TemporaryDirectory(prefix='stabs254-', dir=base) as temp:
        folder = Path(temp)
        original = (HERE / 'reference.py').read_text()
        shutil.copy2(HERE / 'protocol.schema.json', folder)
        for name, (case, neighbour, before, after) in MUTATIONS.items():
            if original.count(before) != 1:
                raise RuntimeError('MUTATION_ANCHOR ' + name)
            path = folder / (name + '.py')
            path.write_text(original.replace(before, after))
            ast.parse(path.read_text())
            mutant = [sys.executable, '-B', str(path)]
            red = judge(mutant, case, base)
            green = judge(mutant, neighbour, base)
            caught = bool(red) and not green
            living += not caught
            print('STAB', name, 'CASE', case, 'NAMED_RED', bool(red), 'HONEST_NEIGHBOR', not green, 'ERRORS', ','.join(red), 'NEIGHBOR_ERRORS', ','.join(green))
        original_adapter = (HERE / 'adapter_model.py').read_text()
        for name, (case, neighbour, before, after) in regressions.ADAPTER_MUTATIONS.items():
            if original_adapter.count(before) != 1:
                raise RuntimeError('MUTATION_ANCHOR ' + name)
            path = folder / (name + '.py')
            path.write_text(original_adapter.replace(before, after))
            ast.parse(path.read_text())
            red = regressions.judge(command, case, base, adapter_path=path)
            green = regressions.judge(command, neighbour, base, adapter_path=path)
            living += not (red and not green)
            print('STAB', name, 'CASE', case, 'NAMED_RED', bool(red), 'HONEST_NEIGHBOR', not green, 'ERRORS', ','.join(red), 'NEIGHBOR_ERRORS', ','.join(green))
        for name, (case, neighbour) in installation_cases.MUTATIONS.items():
            red = installation_cases.judge(command, case, base, mutation=name)
            green = installation_cases.judge(command, neighbour, base, mutation=name)
            living += not (red and not green)
            print('STAB', name, 'CASE', case, 'NAMED_RED', bool(red), 'HONEST_NEIGHBOR', not green, 'ERRORS', ','.join(red), 'NEIGHBOR_ERRORS', ','.join(green))
        for case in installation_cases.CASES:
            errors = installation_cases.judge(command, case, base, mutation='equivalent-env-file')
            living += bool(errors)
            print('EQUIVALENT EnvironmentFile CASE', case, 'GREEN', not errors, 'ERRORS', ','.join(errors))
    print('STABS', len(MUTATIONS) + len(regressions.ADAPTER_MUTATIONS) + len(installation_cases.MUTATIONS), 'ZHIVYH', living)
    living += image_closure.selftest()
    living += environment_cases.selftest()
    living += runtime_auth_cases.selftest()
    living += tunnel_mode_cases.selftest()
    return int(bool(living))


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except (OSError, RuntimeError, subprocess.SubprocessError, ValueError, ImportError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        raise SystemExit(2)
