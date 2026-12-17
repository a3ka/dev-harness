"""I10 worlds, normative comparison and fixture-only CI/test reference."""
import json
from pathlib import Path
import shlex
import re
import yaml
import reviewer_259

HERE = Path(__file__).resolve().parent
TEST = 'test/integration.cjs'
COMMAND = 'node ' + TEST
REGISTRY_TEST = 'test/integration.sh'
REGISTRY_COMMAND = 'bash ' + REGISTRY_TEST
CELLS = {
    'route-five-steps': (0, ''), 'reviewer-real-test': (0, ''),
    'done-test-added': (0, ''), 'done-test-modified': (0, ''),
    'done-test-code-only': (1, 'FAST_TRACK_TEST_DIFF'),
    'done-test-deleted': (1, 'FAST_TRACK_TEST_DIFF'),
    'done-test-renamed-only': (1, 'FAST_TRACK_TEST_DIFF'),
    'done-test-renamed-modified': (0, ''),
    'done-test-not-ci': (1, 'FAST_TRACK_TEST_CI'),
    'done-test-comment-ci': (1, 'FAST_TRACK_TEST_CI'),
    'done-test-disabled-ci': (1, 'FAST_TRACK_TEST_CI'),
    'done-test-disabled-job': (1, 'FAST_TRACK_TEST_CI'),
    'done-test-echo-ci': (1, 'FAST_TRACK_TEST_CI'),
    'done-test-name-only-ci': (1, 'FAST_TRACK_TEST_CI'),
    'done-test-registry-only': (1, 'FAST_TRACK_TEST_CI'),
    'done-test-registry-active': (0, ''),
    'done-test-registry-comment': (1, 'FAST_TRACK_TEST_CI'),
    'done-test-quoted-ci': (0, ''),
    'done-test-ci-defaults-shell': (1, 'FAST_TRACK_TEST_CI'),
    'done-test-ci-defaults-dir': (1, 'FAST_TRACK_TEST_CI'),
    'done-test-ci-defaults-explicit': (0, ''),
    'done-test-empty-file': (0, ''), 'done-test-no-assertions': (0, ''),
    'done-test-dirty-ci': (1, 'FAST_TRACK_TEST_CI'),
    'done-test-dirty-file': (1, 'FAST_TRACK_TEST_DIFF'),
    'done-test-ordinary': (1, 'вердикт ревьюера не найден'), 'done-test-risky': (1, 'вердикт ревьюера не найден'),
    'done-test-dispatch-unrelated': (1, 'FAST_TRACK_TEST_CI'),
    'done-test-dispatch-only': (1, 'FAST_TRACK_TEST_CI'),
    'done-test-schedule-only': (1, 'FAST_TRACK_TEST_CI'),
    'done-test-check-missing': (1, 'FAST_TRACK_TEST_CI'),
    'done-test-check-pending': (1, 'FAST_TRACK_TEST_CI'),
    'done-test-check-failure': (1, 'FAST_TRACK_TEST_CI'),
    'done-test-check-neutral': (1, 'FAST_TRACK_TEST_CI'),
    'done-test-check-skipped': (1, 'FAST_TRACK_TEST_CI'),
    'done-test-check-stale-head': (1, 'FAST_TRACK_TEST_CI'),
    'done-test-check-other-job': (1, 'FAST_TRACK_TEST_CI'),
    'done-test-check-other-workflow': (1, 'FAST_TRACK_TEST_CI'),
    'done-test-run-missing': (1, 'FAST_TRACK_TEST_CI'),
    'done-test-step-skipped': (1, 'FAST_TRACK_TEST_CI'),
    'done-test-ci-pull-request': (0, ''),
    'done-test-ci-push': (0, ''),
    'done-test-ci-named-job': (0, ''),
    'done-test-ci-trigger-list': (0, ''),
    'done-test-ci-trigger-map': (0, ''),
}


def base_files(root, case, put):
    # All pre-existing done cells now have a real changed CI-bound test as an
    # independent prerequisite. Their original distinguishing input is retained.
    if case.startswith('done-'):
        put(root, 'app/ui.js', 'module.exports = () => "old";\n')
    if case in ('done-test-modified', 'done-test-deleted', 'done-test-renamed-only',
                'done-test-renamed-modified', 'done-test-dirty-file'):
        path = 'test/old.cjs' if case.startswith('done-test-renamed') else TEST
        put(root, path, "const assert = require('node:assert/strict'); assert.equal(require('../app/ui.js')(), 'old');\n")
    if not case.startswith('done-test-'):
        return
    workflow = 'name: test\non: push\njobs:\n  integration:\n    runs-on: ubuntu-latest\n'
    trigger = ('workflow_dispatch' if case == 'done-test-dispatch-only' else
               '\n  schedule:\n    - cron: "0 0 * * *"' if case == 'done-test-schedule-only' else
               'pull_request' if case.startswith('done-test-check-') or case in ('done-test-ci-pull-request', 'done-test-step-skipped', 'done-test-run-missing') else
               '[push, pull_request]' if case == 'done-test-ci-trigger-list' else
               '{push: {}, pull_request: {}}' if case == 'done-test-ci-trigger-map' else 'push')
    workflow = workflow.replace('on: push', 'on: ' + trigger)
    if case == 'done-test-ci-named-job': workflow += '    name: Scenario job\n'
    command = REGISTRY_COMMAND if case.startswith('done-test-registry') else COMMAND
    job = '    steps:\n      - run: ' + command + '\n'
    if case in ('done-test-not-ci', 'done-test-dirty-ci', 'done-test-registry-only', 'done-test-registry-comment'):
        job = '    steps:\n      - run: echo unrelated\n'
    if case == 'done-test-comment-ci': job = '    steps:\n      - run: |\n          # ' + COMMAND + '\n          echo unrelated\n'
    if case == 'done-test-disabled-ci': job = '    steps:\n      - if: false\n        run: ' + COMMAND + '\n'
    if case == 'done-test-disabled-job': job = '    if: false\n' + job
    if case == 'done-test-echo-ci': job = '    steps:\n      - run: echo ' + COMMAND + '\n'
    if case == 'done-test-name-only-ci': job = '    steps:\n      - name: ' + COMMAND + '\n        run: echo unrelated\n'
    if case == 'done-test-quoted-ci': job = '    steps:\n      - run: node "' + TEST + '"\n'
    if case.startswith('done-test-registry'):
        prefix = '# ' if case == 'done-test-registry-comment' else ''
        put(root, 'registry/ci-steps.tsv', prefix + 'step\tintegration\t1\t' + REGISTRY_COMMAND + '\n')
    put(root, '.github/workflows/test.yml', workflow + job)
    if case.startswith('done-test-ci-defaults'):
        defaults = ('defaults:\n  run:\n    shell: python\n' if case.endswith('shell') else
                    'defaults:\n  run:\n    working-directory: other\n' if case.endswith('dir') else
                    'defaults:\n  run:\n    shell: bash\n    working-directory: .\n')
        put(root, '.github/workflows/test.yml', defaults + workflow + job)


def head_files(root, case, put):
    if not case.startswith('done-'):
        return
    put(root, 'app/ui.js', 'module.exports = () => "new";\n')
    if case == 'done-test-dispatch-unrelated':
        put(root, '.github/workflows/test.yml', 'name: test\non: workflow_dispatch\njobs:\n  integration:\n    runs-on: ubuntu-latest\n    steps:\n      - run: node test/integration.cjs\n')
    if case == 'done-test-deleted':
        (root / TEST).unlink()
    elif case.startswith('done-test-renamed'):
        (root / 'test/old.cjs').rename(root / TEST)
        if case == 'done-test-renamed-modified':
            put(root, TEST, "const assert = require('node:assert/strict'); assert.equal(require('../app/ui.js')(), 'new');\n")
    elif case not in ('done-test-code-only', 'done-test-dirty-file'):
        content = "const assert = require('node:assert/strict'); assert.equal(require('../app/ui.js')(), 'new');\n"
        if case == 'done-test-empty-file': content = ''
        if case == 'done-test-no-assertions': content = 'console.log("not a scenario assertion");\n'
        put(root, TEST, content)
        if case.startswith('done-test-registry'):
            (root / TEST).unlink()
            put(root, REGISTRY_TEST, "node -e \"require('node:assert/strict').equal(require('./app/ui.js')(), 'new')\"\n")


def required_test(repo, base, head, text, profile, git, refusal, mutation, api, prefix, checks):
    """Reference proof: changed blob, committed command and positive Actions evidence.

    This is deliberately not a test-quality oracle or a shell interpreter.
    Wrapper/dynamic invocation has no direct witness and is refused, not guessed.
    Registry presence alone never proves that a CI workflow invokes its step.
    """
    value = next(x[6:] for x in text.splitlines() if x.startswith('ТЕСТ: '))
    argv = shlex.split(value)[1:]
    if len(argv) != 2 or argv[0] not in ('node', 'python3', 'bash'):
        raise refusal(1, 'FAST_TRACK_TEST_CI')
    path = argv[1]
    if not re.fullmatch(r'[\w .@+/-]+', path) or path.startswith(('/', '-')) or any(x in ('', '.', '..') for x in path.split('/')):
        raise refusal(1, 'FAST_TRACK_TEST_CI')
    rows = git(repo, 'diff', '--name-status', '-z', '--find-renames=100%', base, head).split(b'\0')
    changed = False
    i = 0
    while i + 1 < len(rows):
        status, name = rows[i], rows[i + 1]
        if name.decode() == path and status in (b'A', b'M'): changed = True
        if mutation == 'test-accept-deleted' and name.decode() == path and status == b'D': changed = True
        if mutation == 'test-accept-rename' and status.startswith(b'R') and rows[i + 2].decode() == path: changed = True
        i += 3 if status.startswith((b'R', b'C')) else 2
    if mutation == 'test-accept-code-only': changed = True
    if not changed: raise refusal(1, 'FAST_TRACK_TEST_DIFF')
    if mutation not in ('test-accept-deleted', 'test-accept-code-only'):
        entry = git(repo, 'ls-tree', '-z', head, '--', path)
        if not entry.startswith((b'100644 blob ', b'100755 blob ')):
            raise refusal(1, 'FAST_TRACK_TEST_DIFF')
    try:
        workflow = yaml.safe_load(git(repo, 'show', head + ':' + profile['ci']['workflow']))
        triggers = workflow.get('on', workflow.get(True))  # PyYAML YAML-1.1 'on'.
        triggers = {triggers} if isinstance(triggers, str) else set(triggers)
        allowed = triggers & {'pull_request', 'push'}
        if mutation in ('test-accept-dispatch', 'test-accept-other-check'): allowed = triggers
        if not allowed: raise refusal(1, 'FAST_TRACK_TEST_CI')
        active = []
        for key, job in workflow['jobs'].items():
            if job.get('if', True) not in (True, '${{ true }}'): continue
            defaults = {**workflow.get('defaults', {}).get('run', {}),
                        **job.get('defaults', {}).get('run', {})}
            if mutation == 'test-ignore-ci-defaults': defaults = {}
            for step in job.get('steps', []):
                if step.get('if', True) not in (True, '${{ true }}'): continue
                if step.get('working-directory', defaults.get('working-directory', '.')) != '.': continue
                if step.get('shell', defaults.get('shell', 'bash')) not in ('bash', 'sh'): continue
                # The complete run must be one literal argv command. Shell
                # control flow/echo/comments cannot impersonate invocation.
                run = step.get('run', '').strip()
                if '\n' not in run and shlex.split(run, comments=True) == argv:
                    active.append((job.get('name', key), step.get('name', 'Run ' + run)))
        if mutation == 'test-accept-unbound-ci':
            active = [('integration', 'Run ' + ' '.join(argv))]
        if not active: raise refusal(1, 'FAST_TRACK_TEST_CI')
        try:
            witness = execution_witness(profile['ci']['workflow'], workflow['name'], active,
                                        allowed, head, api, prefix, checks, mutation)
        except refusal:
            raise refusal(1, 'FAST_TRACK_TEST_CI')
        if not witness: raise refusal(1, 'FAST_TRACK_TEST_CI')
    except (KeyError, TypeError, ValueError, yaml.YAMLError):
        raise refusal(1, 'FAST_TRACK_TEST_CI')


def execution_witness(path, name, active, allowed, head, api, prefix, checks, mutation):
    """Join real API shapes: workflow run -> job.check_run_url -> check -> step."""
    def complete(row):
        return row.get('status') == 'completed' and row.get('conclusion') == 'success'

    def same_head(row):
        return row.get('head_sha') == head or mutation == 'test-accept-stale-check'

    def accepted(row):
        if mutation == 'test-accept-pending' and row.get('status') == 'in_progress': return True
        if mutation == 'test-accept-skipped' and row.get('conclusion') == 'skipped': return True
        return complete(row)

    def full(data, field):
        rows = data[field]
        if type(data['total_count']) is not int or data['total_count'] != len(rows) or len(rows) >= 100:
            raise ValueError('incomplete evidence')
        return rows

    if mutation == 'test-accept-other-check':
        return any(complete(c) and same_head(c) for c in checks['check_runs'])
    runs = full(api(prefix + '/actions/runs?head_sha=' + head + '&per_page=100'), 'workflow_runs')
    for run in runs:
        if mutation != 'test-accept-other-workflow' and (run.get('path') != path or run.get('name') != name): continue
        if not same_head(run) or run.get('event') not in allowed or not complete(run): continue
        if type(run.get('id')) is not int: continue
        jobs = full(api(prefix + '/actions/runs/' + str(run['id']) + '/jobs?per_page=100'), 'jobs')
        for job in jobs:
            if not same_head(job) or not accepted(job): continue
            for job_name, step_name in active:
                if job.get('name') != job_name: continue
                check_url = job.get('check_run_url')
                check = next((c for c in checks['check_runs']
                              if type(c.get('id')) is int
                              and check_url == prefix + '/check-runs/' + str(c['id'])
                              and c.get('name') == job_name and same_head(c) and accepted(c)), None)
                steps = [s for s in job.get('steps', []) if s.get('name') == step_name]
                if check and steps and all(complete(s) or mutation == 'test-accept-step-skipped'
                                           for s in steps):
                    return True
    return False


def ci_evidence(case, head, base, checks):
    """Independent literal API observations, captured before the subject executes."""
    job_name = 'Scenario job' if case == 'done-test-ci-named-job' else 'integration'
    command = REGISTRY_COMMAND if case.startswith('done-test-registry') else COMMAND
    if case == 'done-test-quoted-ci': command = 'node "' + TEST + '"'
    event = ('workflow_dispatch' if case.startswith('done-test-dispatch') else
             'schedule' if case == 'done-test-schedule-only' else
             'pull_request' if case.startswith('done-test-check-') or case in ('done-test-ci-pull-request', 'done-test-step-skipped', 'done-test-run-missing') else 'push')
    run = dict(id=19, name='test', path='.github/workflows/test.yml', head_sha=head,
               event=event, status='completed', conclusion='success')
    job = dict(id=20, run_id=19, name=job_name, head_sha=head, status='completed', conclusion='success',
               check_run_url='https://api.github.com/repos/fixture/fast258/check-runs/7',
               steps=[dict(name='Run ' + command, number=1, status='completed', conclusion='success')])
    check = checks['check_runs'][0]
    check['name'] = job_name
    unrelated = dict(id=8, name='unrelated', head_sha=head, status='completed', conclusion='success')
    if case.startswith('done-test-'): checks['check_runs'].append(unrelated)
    if case in ('done-test-dispatch-unrelated', 'done-test-check-missing'):
        checks['check_runs'] = [unrelated]
    if case == 'done-test-check-other-job': check['name'] = 'another-job'
    if case == 'done-test-check-other-workflow':
        run.update(name='other workflow', path='.github/workflows/other.yml')
    if case == 'done-test-check-stale-head': check['head_sha'] = base
    if case == 'done-test-check-pending':
        check.update(status='in_progress', conclusion=None)
        job.update(status='in_progress', conclusion=None)
    for state in ('failure', 'neutral', 'skipped'):
        if case == 'done-test-check-' + state:
            check['conclusion'] = state
            job['conclusion'] = state
    if case == 'done-test-step-skipped': job['steps'][0]['conclusion'] = 'skipped'
    checks['total_count'] = len(checks['check_runs'])
    runs = [] if case in ('done-test-run-missing', 'done-test-dispatch-unrelated') else [run]
    return {'runs.json': dict(total_count=len(runs), workflow_runs=runs),
            'jobs.json': dict(total_count=1, jobs=[job])}


def section(text, title):
    lines = text.replace('\r\n', '\n').splitlines()
    for i, line in enumerate(lines):
        if line.startswith('## ' + title) or line == '### ' + title:
            level = len(line) - len(line.lstrip('#'))
            end = next((j for j in range(i + 1, len(lines))
                        if lines[j] == '<!-- END NORMS -->' or (lines[j].startswith('#')
                        and len(lines[j]) - len(lines[j].lstrip('#')) <= level)), len(lines))
            return '\n'.join(lines[i + 1:end]).strip()
    return ''


def norm_case(case, repo, mutation, root):
    norms = json.loads((HERE / 'norms.json').read_text())
    key = ('roles/orchestrator.md §Порядок судей и класс риска' if case == 'route-five-steps'
           else 'roles/reviewer.md §Предмет-сверка')
    path, title = key.split(' §')
    expected = norms[key]  # Memory oracle before subject text is read.
    if repo is not None:
        expected = reviewer_259.migrated_norm(expected)
    if repo is None:
        text = (root / 'contracts/258-fast-track.md').read_text()
        title = key
    else:
        text = (repo / path).read_text()
    if mutation == 'route-six-steps': text = text.replace('| 5 | merge', '| 6 | extra role |\n| 5 | merge')
    if mutation == 'route-with-architect': text = text.replace('| 2 | implementer: код + тест |', '| 2 | architect → implementer: код + тест |')
    if mutation == 'route-outside-norm':
        route = norms['roles/orchestrator.md §Порядок судей и класс риска']
        if repo is not None:
            route = reviewer_259.migrated_norm(route)
        text = text.replace(route, '') + '\n## Проза вне нормы\n' + route
    if mutation == 'reviewer-no-scenario':
        text = text.replace(norms['roles/reviewer.md §Предмет-сверка'].split('\n\n')[-1], '')
    actual = section(text, title)
    # Canonical paragraph/table comparison, not role names anywhere in a file.
    blocks, canonical = actual.split('\n\n'), expected.split('\n\n')
    ok = any(blocks[i:i + len(canonical)] == canonical for i in range(len(blocks)))
    return ok, '' if ok else 'NORM_MISSING', {'rc': int(not ok), 'stdout': '', 'stderr': ''}
