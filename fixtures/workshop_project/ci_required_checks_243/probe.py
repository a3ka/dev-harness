#!/usr/bin/env python3
"""243: real public CLIs, pinned installation, own Git worlds, in-memory oracle."""
import argparse
import io
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile
import tempfile

sys.dont_write_bytecode = True
import model

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BASE = '93a6a3d47584daa0562fba04724525761d4e14e2'
CASES = (
    'mobile-push', 'mobile-pr', 'mobile-other-values', 'required-skipped',
    'required-missing', 'required-prefix', 'other-failure', 'other-pending',
    'default-success', 'default-skipped', 'default-all-skipped', 'default-no-profile',
    'api-empty', 'api-truncated', 'api-malformed', 'api-unavailable',
    'event-unknown', 'event-latest', 'event-foreign-sha', 'event-wrong-workflow',
    'event-truncated', 'token-gh', 'station-reuse', 'station-no-proof',
    'event-dispatch', 'event-schedule', 'event-merge-group', 'station-full-missing',
    'station-api-proof', 'station-matrix', 'station-full', 'station-missing',
    'profile-valid', 'profile-absent', 'profile-layer', 'profile-null',
    'profile-empty', 'profile-event-unknown', 'profile-nonstring', 'profile-array',
    'profile-empty-map', 'profile-name-lf', 'profile-name-nul', 'profile-warning',
    'profile-broken', 'future-tags',
    'event-no-path', 'event-no-sha', 'event-no-event', 'event-no-id',
    'event-path-nonstring', 'event-id-noninteger', 'event-latest-failure',
    'gate-profile-broken', 'gate-profile-incomplete',
    'event-foreign-incomplete', 'event-foreign-no-id', 'event-foreign-no-event',
    'event-foreign-path-nonstring', 'event-foreign-id-bool', 'event-run-null',
    'event-foreign-workflow',
)
# Literal expected outcomes, independent of the model's implementation.
INCOMPLETE_RUNS = {
    'event-no-path': ('path', None),
    'event-no-sha': ('head_sha', None),
    'event-no-event': ('event', None),
    'event-no-id': ('id', None),
    'event-path-nonstring': ('path', 42),
    'event-id-noninteger': ('id', '11'),
}
FOREIGN_INCOMPLETE_RUNS = {
    'event-foreign-incomplete': ('path', None),
    'event-foreign-no-id': ('id', None),
    'event-foreign-no-event': ('event', None),
    'event-foreign-path-nonstring': ('path', 42),
    'event-foreign-id-bool': ('id', True),
}
NEGATIVE = {
    'required-skipped', 'required-missing', 'required-prefix', 'other-failure',
    'other-pending', 'default-all-skipped', 'api-empty', 'api-truncated',
    'api-malformed', 'api-unavailable', 'event-unknown', 'event-wrong-workflow',
    'event-truncated', 'station-no-proof', 'station-api-proof', 'station-missing',
    'station-full-missing',
    'profile-layer', 'profile-null', 'profile-empty', 'profile-event-unknown',
    'profile-nonstring', 'profile-array', 'profile-empty-map', 'profile-name-lf',
    *INCOMPLETE_RUNS, 'gate-profile-broken', 'gate-profile-incomplete',
    *FOREIGN_INCOMPLETE_RUNS, 'event-run-null',
    'profile-name-nul', 'profile-broken',
}
REASONS = {
    'required-skipped': 'CI_REQUIRED_CHECKS_REQUIRED',
    'required-missing': 'CI_REQUIRED_CHECKS_REQUIRED',
    'required-prefix': 'CI_REQUIRED_CHECKS_REQUIRED',
    'event-unknown': 'CI_REQUIRED_CHECKS_EVENT',
    'event-wrong-workflow': 'CI_REQUIRED_CHECKS_EVENT',
    'event-truncated': 'CI_REQUIRED_CHECKS_EVENT',
    'profile-layer': 'CI_REQUIRED_CHECKS_LAYER',
    **{case: 'CI_REQUIRED_CHECKS_EVENT' for case in INCOMPLETE_RUNS},
    **{case: 'CI_REQUIRED_CHECKS_EVENT' for case in FOREIGN_INCOMPLETE_RUNS},
    'event-run-null': 'CI_REQUIRED_CHECKS_EVENT',
    'gate-profile-broken': 'CI_REQUIRED_CHECKS_PROFILE',
    'gate-profile-incomplete': 'CI_REQUIRED_CHECKS_PROFILE',
}
CURL = r'''#!/usr/bin/env python3
import json, os, sys
from pathlib import Path
from urllib.parse import urlparse, parse_qs
cfg=json.loads(Path(os.environ['CI243_RESPONSE']).read_text())
args=sys.argv[1:]
url=next((x for x in args if x.startswith('https://')), '')
u=urlparse(url)
auth=next((x for x in args if x.startswith('Authorization: Bearer ')), '')
with open(os.environ['CI243_LOG'], 'a') as log:
    log.write(json.dumps({'path':u.path, 'query':u.query, 'auth':auth == 'Authorization: Bearer mock-ci243'})+'\n')
if cfg.get('token') and auth != 'Authorization: Bearer mock-ci243':
    sys.exit(22)
if '/check-runs' in u.path:
    if cfg.get('unavailable'): sys.exit(22)
    if cfg.get('malformed'): print('{'); sys.exit(0)
    out=cfg['checks']
elif u.path.endswith('/actions/runs'):
    out=cfg['events']
elif u.path.endswith('/actions/artifacts'):
    if cfg.get('proof_api'): sys.exit(22)
    name=parse_qs(u.query)['name'][0]
    out={'total_count':1 if cfg.get('proof') else 0, 'artifacts':[
      {'name':name, 'expired':False, 'workflow_run':{'head_sha':cfg['sha'], 'repository_id':71, 'head_repository_id':71}}
    ] if cfg.get('proof') else []}
else:
    print('UNEXPECTED_API', u.path, file=sys.stderr); sys.exit(97)
print(json.dumps(out))
'''


def clean_env():
    env = {k: v for k, v in os.environ.items()
           if not k.startswith(('GIT_', 'HARNESS_PROJECT_', 'CI_KLASS_', 'CI243_', 'M087_'))
           and k not in ('GITHUB_TOKEN', 'GH_TOKEN', 'GITHUB_EVENT_NAME', 'GITHUB_REPOSITORY')}
    env.update(GIT_CONFIG_GLOBAL='/dev/null', GIT_CONFIG_SYSTEM='/dev/null', PYTHONDONTWRITEBYTECODE='1')
    return env


def run(args, cwd=None, env=None, timeout=60):
    return subprocess.run([str(x) for x in args], cwd=cwd, env=env or clean_env(),
                          capture_output=True, timeout=timeout)


def git(root, *args):
    p = run(['git', '-C', root, '-c', 'user.name=architect', '-c', 'user.email=architect@dev-harness.local',
             '-c', 'core.hooksPath=/dev/null', '-c', 'commit.gpgsign=false', *args])
    if p.returncode:
        raise RuntimeError('GIT ' + repr(args) + ' ' + repr(p.stderr))
    return p.stdout.decode().strip()


def put(root, path, text):
    dest = root / path
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(text)
    return dest


def install(base):
    dest = base / 'installation'
    dest.mkdir()
    p = run(['git', '-C', ROOT, 'archive', BASE, 'scripts', 'config', 'ops/server/validators.tsv', '.omp/extensions', '.githooks'])
    if p.returncode:
        raise RuntimeError('PINNED_SNAPSHOT_MISSING ' + repr(p.stderr))
    with tarfile.open(fileobj=io.BytesIO(p.stdout)) as source:
        source.extractall(dest, filter='data')
    return dest


def state(root):
    files = tuple((str(p.relative_to(root)), p.read_bytes()) for p in sorted(root.rglob('*'))
                  if p.is_file() and '.git' not in p.relative_to(root).parts)
    return files, git(root, 'rev-parse', 'HEAD'), git(root, 'show-ref'), (root / '.git/index').read_bytes()


def world(base, case):
    root = base / case
    root.mkdir()
    git(root, 'init', '-q', '-b', 'main')
    for path in ('contracts', 'verdicts', 'registry', 'fixtures'):
        (root / path).mkdir()
    profile = {
        'schemaVersion': 1, 'repoId': 'probe-mobile', 'language': 'bash',
        'projectLayer': {'version': '1', 'profilePath': 'registry/harness-project.json'},
        'workflowPaths': {x: x for x in ('contracts', 'verdicts', 'registry', 'fixtures')},
        'commands': {x: 'true' for x in ('test', 'build', 'typecheck', 'lint')},
        'git': {'canonicalRemote': 'https://github.com/probe/ci.git'},
        'ci': {'workflow': '.github/workflows/mobile.yml',
               'requiredChecks': {'push': 'android-e2e', 'pull_request': 'ios-e2e'}},
        'barriers': {'mandatory': [], 'optional': []},
    }
    layer = {'schemaVersion': 1, 'version': '1', 'projectId': 'probe', 'workspaceId': 'main',
             'defaults': {'language': 'bash', 'commands': profile['commands'],
                          'workflowPaths': profile['workflowPaths'], 'git': profile['git'],
                          'ci': {'workflow': '.github/workflows/mobile.yml'},
                          'barriers': profile['barriers']}}
    checks = [('android-e2e', 'success'), ('ios-e2e', 'skipped')]
    event = 'push'
    extra_events = {'event-dispatch': 'workflow_dispatch', 'event-schedule': 'schedule', 'event-merge-group': 'merge_group'}
    if case in extra_events:
        event = extra_events[case]
        profile['ci']['requiredChecks'][event] = 'android-e2e'
    if case in ('mobile-pr', 'event-latest', 'event-foreign-sha', 'event-latest-failure'):
        event = 'pull_request'
        checks = [('android-e2e', 'skipped'), ('ios-e2e', 'success')]
    if case == 'mobile-other-values':
        profile['repoId'] = 'another-repo'
        profile['ci']['requiredChecks'] = {'push': 'build:Release (x64, linux)+1', 'pull_request': 'test/unit'}
        checks = [('build:Release (x64, linux)+1', 'success'), ('test/unit', 'skipped')]
    if case == 'required-skipped':
        checks = [('android-e2e', 'skipped'), ('ios-e2e', 'success')]
    if case == 'required-missing':
        checks = [('other', 'success'), ('ios-e2e', 'skipped')]
    if case == 'required-prefix':
        checks = [('android-e2e-fake', 'success'), ('ios-e2e', 'skipped')]
    if case in ('other-failure', 'other-pending'):
        checks.append(('lint', 'failure' if case == 'other-failure' else None))
    if case.startswith('default-') or case in ('api-empty',):
        profile['ci'].pop('requiredChecks')
        checks = [('not-station', 'success')]
        if case in ('default-skipped', 'default-all-skipped'):
            checks.append(('not-active', 'skipped'))
        if case == 'default-all-skipped':
            checks = [('not-active', 'skipped')]
    if case.startswith('station-'):
        profile['repoId'] = 'dev-harness'
        profile['ci']['requiredChecks'] = {'push': 'legkij', 'pull_request': 'legkij'}
        checks = [('legkij (lane)', 'success') if case == 'station-matrix' else ('legkij', 'success'), ('ci', 'skipped')]
        if case == 'station-full': checks = [('legkij', 'success'), ('ci', 'success')]
        if case == 'station-missing': checks = [('ci', 'skipped')]
        if case == 'station-full-missing': checks = [('unrelated', 'success')]
    if case == 'profile-absent': profile['ci'].pop('requiredChecks')
    if case == 'profile-layer': layer['defaults']['ci']['requiredChecks'] = profile['ci']['requiredChecks']
    values = {'profile-null': None, 'profile-empty': {'push': ''},
              'profile-event-unknown': {'pusH': 'android-e2e'}, 'profile-nonstring': {'push': False},
              'profile-array': ['android-e2e'], 'profile-empty-map': {},
              'profile-name-lf': {'push': 'android-e2e\n'}, 'profile-name-nul': {'push': 'a\x00b'}}
    if case in values: profile['ci']['requiredChecks'] = values[case]
    if case == 'profile-warning': profile['ci']['other243'] = True
    if case == 'gate-profile-incomplete': profile.pop('repoId')
    put(root, 'harness.project.json', '{' if case in ('profile-broken', 'gate-profile-broken') else json.dumps(profile))
    if case == 'default-no-profile': (root / 'harness.project.json').unlink()
    put(root, 'registry/harness-project.json', json.dumps(layer))
    put(root, '.github/workflows/mobile.yml', 'name: mobile\non: [push, pull_request]\njobs: {}\n')
    put(root, 'registry/ci-steps.tsv', 'uchet\tdocs/\n')
    put(root, 'scripts/ci_klass.sh', 'classification machine\n')
    git(root, 'add', '-A')
    git(root, 'commit', '-qm', 'own isolated world')
    sha = git(root, 'rev-parse', 'HEAD')
    proof_sha = sha
    if case in ('station-reuse', 'station-matrix'):
        put(root, 'docs/reused.txt', 'accounting-only next commit\n')
        git(root, 'add', '-A')
        git(root, 'commit', '-qm', 'same code hash, another sha')
        sha = git(root, 'rev-parse', 'HEAD')
    origin = base / (case + '-origin.git')
    git(base, 'init', '--bare', '-q', origin)
    git(root, 'push', '-q', str(origin), 'HEAD:refs/heads/main')
    git(root, 'remote', 'add', 'origin', 'https://github.com/probe/ci.git')
    git(root, 'fetch', '-q', str(origin), 'main:refs/remotes/origin/main')
    entries = [dict(id=i + 1, name=name, status='completed' if c else 'in_progress', conclusion=c, head_sha=sha)
               for i, (name, c) in enumerate(checks)]
    events = [dict(id=10, head_sha=sha, event=event, path=profile['ci']['workflow'], status='completed', conclusion='success')]
    if case == 'event-unknown': events[0]['event'] = 'alien'
    if case == 'event-latest': events.insert(0, dict(events[0], id=9, event='push'))
    if case == 'event-latest-failure':
        events[0]['conclusion'] = 'failure'
        events.insert(0, dict(events[0], id=9, event='push', conclusion='success'))
    if case in INCOMPLETE_RUNS or case in FOREIGN_INCOMPLETE_RUNS:
        incomplete = dict(events[0], id=11, event='pull_request')
        if case in FOREIGN_INCOMPLETE_RUNS:
            incomplete['head_sha'] = 'f' * 40
            field, value = FOREIGN_INCOMPLETE_RUNS[case]
        else:
            field, value = INCOMPLETE_RUNS[case]
        if value is None:
            incomplete.pop(field)
        else:
            incomplete[field] = value
        events.append(incomplete)
    if case == 'event-foreign-sha': events.append(dict(events[0], id=11, event='push', head_sha='f' * 40))
    if case == 'event-run-null': events.append(None)
    if case == 'event-foreign-workflow':
        events.append(dict(events[0], id=11, event='pull_request', path='.github/workflows/other.yml'))
    if case == 'event-wrong-workflow': events[0]['path'] = '.github/workflows/other.yml'
    if case == 'api-empty': entries = []
    config = dict(sha=proof_sha, checks={'total_count': len(entries) + (1 if case == 'api-truncated' else 0), 'check_runs': entries},
                  events={'total_count': len(events) + (1 if case == 'event-truncated' else 0), 'workflow_runs': events},
                  proof=case in ('station-reuse', 'station-matrix'), proof_api=case == 'station-api-proof',
                  malformed=case == 'api-malformed', unavailable=case == 'api-unavailable', token=case == 'token-gh')
    response = put(base, case + '-response.json', json.dumps(config))
    log = put(base, case + '-api.jsonl', '')
    env = clean_env()
    env.update(CI243_RESPONSE=str(response), CI243_LOG=str(log), HARNESS_PROJECT_LAYER_ROOT=str(root), GITHUB_EVENT_NAME='push')
    if case == 'token-gh': env['GH_TOKEN'] = 'mock-ci243'
    return root, sha, env, log, profile


def execute(installation, base, case, curlbin, legacy=None):
    root, sha, env, log, profile = world(base, case)
    env['PATH'] = str(curlbin) + os.pathsep + env['PATH']
    expected_rc = 1 if case in NEGATIVE else 0  # Snapshot before subject invocation.
    before = state(root)
    if case.startswith('profile-'):
        command = ['bash', installation / 'scripts/profile_resolver.sh', '--repo', root]
    else:
        command = ['bash', installation / 'scripts/check_ci_gate.sh', root, sha]
    old = run(['bash', legacy, root, sha], cwd=base, env=env) if case.startswith('station-') and legacy else None
    result = run(command, cwd=base, env=env)
    same = state(root) == before
    valid = result.returncode == expected_rc and same
    detail = ''
    if case in NEGATIVE:
        reason = REASONS.get(case, 'CI_REQUIRED_CHECKS_VALUE' if case.startswith('profile-') and case != 'profile-broken' else '')
        valid = valid and bool(result.stderr.strip()) and b'Traceback' not in result.stderr
        if reason: valid = valid and reason.encode() in result.stderr
    elif case.startswith('profile-'):
        data = json.loads(result.stdout) if result.returncode == 0 else {}
        ci = data.get('ci', {})
        expected = profile['ci'].get('requiredChecks')
        valid = valid and ci.get('value', {}).get('requiredChecks') == expected
        if expected is not None: valid = valid and ci.get('origin') == 'repo'
        if case == 'profile-warning':
            valid = valid and any(s == 'профиль ПРЕДУПРЕЖДЕНИЕ: неизвестный ключ репо-слой: ci.other243' for s in result.stderr.decode().splitlines())
            valid = valid and 'other243' not in ci.get('value', {})
    if case.startswith('gate-profile-'):
        valid = valid and log.read_bytes() == b''
    # In event-latest-failure, only ios succeeds: rc0 proves the selected event;
    # requiring its spelling in diagnostics would reject the honest legacy canon.
    if old is not None:
        # Exact byte canon where the named required check is present or the old refusal is missing it.
        valid = valid and ((old.returncode, result.returncode) == (0, 1) if case == 'station-full-missing' else old.returncode == result.returncode)
        if case in ('station-reuse', 'station-matrix', 'station-full', 'station-no-proof', 'station-api-proof'):
            valid = valid and old.stdout == result.stdout and old.stderr == result.stderr
    if case == 'future-tags':
        git(root, 'tag', '-a', 'frozen/contracts/243/2', '-m', 'later own version')
        git(root, 'tag', '-a', 'frozen/contracts/998/1', '-m', 'future unrelated')
        after_tags = state(root)
        repeated = run(command, cwd=base, env=env)
        valid = valid and (result.returncode, result.stdout, result.stderr) == (repeated.returncode, repeated.stdout, repeated.stderr)
        valid = valid and state(root) == after_tags
    if not valid:
        detail = f'expected={expected_rc} rc={result.returncode} EFFECT={same} stdout={result.stdout!r} stderr={result.stderr!r}'
        if old is not None: detail += f' LEGACY={old.returncode},{old.stdout!r},{old.stderr!r}'
    return valid, detail


def suite(installation, base, cases, legacy):
    curlbin = base / 'bin'
    curlbin.mkdir()
    put(curlbin, 'curl', CURL).chmod(0o755)
    output = {}
    for case in cases:
        output[case] = execute(installation, base, case, curlbin, legacy)
    return output


def main():
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--repo', type=Path)
    for flag in ('model', 'stabs', 'catalog', 'sintaksis'):
        group.add_argument('--' + flag, action='store_true')
    args = parser.parse_args()
    if args.catalog:
        if not CASES or len(CASES) != len(set(CASES)) or any(a not in CASES or b not in CASES or a == b for a, b in model.LINKS.values()):
            raise RuntimeError('INVALID_CATALOG')
        print('CELLS', len(CASES), 'STABS', len(model.LINKS))
        for name, pair in model.LINKS.items(): print('STAB', name, 'RED', pair[0], 'NEIGHBOR', pair[1])
        return 0
    if args.sintaksis:
        for path in HERE.glob('*.py'): compile(path.read_text(), str(path), 'exec')
        p = run(['bash', ROOT / 'scripts/validate_std.sh', 'bash', HERE / 'red_ci_required_checks_243.sh'])
        print(p.stdout.decode(), end=''); print(p.stderr.decode(), end='', file=sys.stderr)
        return p.returncode
    with tempfile.TemporaryDirectory(prefix='ci243-', dir=os.environ.get('TMPDIR')) as tmp:
        base = Path(tmp)
        installation = install(base)
        gatepath = installation / 'scripts/check_ci_gate.sh'
        resolverpath = installation / 'scripts/profile_resolver.sh'
        raw_gate, raw_resolver = gatepath.read_text(), resolverpath.read_text()
        legacy = put(base, 'legacy/check_ci_gate.sh', raw_gate)
        shutil.copyfile(installation / 'scripts/ci_klass.sh', legacy.parent / 'ci_klass.sh')
        if args.repo:
            for name in ('check_ci_gate.sh', 'profile_resolver.sh'):
                src = args.repo.resolve() / 'scripts' / name
                if not src.is_file(): raise RuntimeError('SUBJECT_MISSING ' + str(src))
                shutil.copyfile(src, installation / 'scripts' / name)
        else:
            honest_gate, honest_resolver = model.honest(raw_gate, raw_resolver)
            gatepath.write_text(honest_gate); resolverpath.write_text(honest_resolver)
        results = suite(installation, base, CASES, legacy)
        for name, (ok, detail) in results.items(): print('ok' if ok else 'RED', name, detail)
        failures = sum(not ok for ok, _ in results.values())
        print('CELLS', len(results), 'FAILURES', failures)
        if failures: return 1
        if args.stabs:
            live = 0
            for name, (red, neighbor) in model.LINKS.items():
                gate, resolver = model.mutate(honest_gate, honest_resolver, name)
                if (gate, resolver) == (honest_gate, honest_resolver): raise RuntimeError('NOOP_MUTATION ' + name)
                gatepath.write_text(gate); resolverpath.write_text(resolver)
                for path in (gatepath, resolverpath):
                    if run(['bash', '-n', path]).returncode: raise RuntimeError('INVALID_MUTATION ' + name)
                step = base / 'mutations' / name
                step.mkdir(parents=True)
                values = suite(installation, step, (red, neighbor), legacy)
                caught = not values[red][0] and values[neighbor][0]
                live += not caught
                print('STAB', name, 'NAMED_RED', not values[red][0], 'HONEST_NEIGHBOR', values[neighbor][0])
                if not caught: print(values)
            print('STABS', len(model.LINKS), 'FAILURES', live)
            return int(bool(live))
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, ValueError, KeyError, RuntimeError, subprocess.SubprocessError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        sys.exit(2)
