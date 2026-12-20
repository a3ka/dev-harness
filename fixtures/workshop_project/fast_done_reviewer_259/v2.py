"""259 v2: qualified committed runner bytes and job/step witnesses at done."""
import ast
import json
import os
import re
import shlex

import yaml
import trusted
from carrier_v2 import CASES as CARRIER_CASES, LINKS as CARRIER_LINKS, BEFORE_RED as CARRIER_RED
from review_paths import CASES as REVIEW_CASES, LINKS as REVIEW_LINKS, BEFORE_RED as REVIEW_RED

RUNNER = 'tests/tools/run_backend_ci.py'
COMMAND = 'python3 ' + RUNNER + ' --lane postgres --out evidence/ci/postgres'
CASES = {
    'lane-active': (0, ''),
    'lane-quoted': (0, ''),
    'lane-dynamic-job': (0, ''),
    'lane-wrong-lane': (1, 'FAST_TRACK_TEST_CI'),
    'lane-commented': (1, 'FAST_TRACK_TEST_CI'),
    'lane-similar-test': (1, 'FAST_TRACK_TEST_CI'),
    'lane-unused': (1, 'FAST_TRACK_TEST_CI'),
    'lane-disabled-step': (1, 'FAST_TRACK_TEST_CI'),
    'lane-disabled-job': (1, 'FAST_TRACK_TEST_CI'),
    'lane-other-directory': (1, 'FAST_TRACK_TEST_CI'),
    'lane-shell-wrapper': (1, 'FAST_TRACK_TEST_CI'),
    'lane-unknown-flag': (1, 'FAST_TRACK_TEST_CI'),
    'lane-nonliteral': (1, 'FAST_TRACK_TEST_CI'),
    'lane-dirty-catalog': (1, 'FAST_TRACK_TEST_CI'),
    'lane-card-flags': (0, ''),
    'lane-invalid-kind': (1, 'FAST_TRACK_TEST_CI'),
    'lane-empty-title': (1, 'FAST_TRACK_TEST_CI'),
    'lane-invalid-output': (1, 'FAST_TRACK_TEST_CI'),
    'lane-late-override': (1, 'FAST_TRACK_TEST_CI'),
    'lane-reassign': (1, 'FAST_TRACK_TEST_CI'),
    'lane-mutate': (1, 'FAST_TRACK_TEST_CI'),
    'lane-nested-mutate': (1, 'FAST_TRACK_TEST_CI'),
    'lane-augmented': (1, 'FAST_TRACK_TEST_CI'),
    'lane-rebind-function': (1, 'FAST_TRACK_TEST_CI'),
    'lane-get-mutate': (1, 'FAST_TRACK_TEST_CI'),
    'lane-alias-declaration': (1, 'FAST_TRACK_TEST_CI'),
    'lane-readonly': (0, ''),
    'lane-alias': (1, 'FAST_TRACK_TEST_CI'),
    'lane-globals': (1, 'FAST_TRACK_TEST_CI'),
    'lane-unknown': (1, 'FAST_TRACK_TEST_CI'),
    'lane-self-qualified': (1, 'FAST_TRACK_TEST_CI'),
    'lane-canonical-dirty': (0, ''),
    'lane-unreadable-trust': (2, 'NOT_DETERMINED'),
    'lane-dependency': (1, 'FAST_TRACK_TEST_CI'),
    'lane-dependency-valid': (0, ''),
    'lane-minimal': (1, 'FAST_TRACK_TEST_CI'),
    'lane-unqualified-readonly': (1, 'FAST_TRACK_TEST_CI'),
    'lane-real-pinned': (0, ''),
    'witness-step-continue-error': (1, 'FAST_TRACK_TEST_CI'),
    'witness-job-continue-error': (1, 'FAST_TRACK_TEST_CI'),
    'witness-step-continue-expression': (1, 'FAST_TRACK_TEST_CI'),
    'witness-job-continue-expression': (1, 'FAST_TRACK_TEST_CI'),
    'witness-step-continue-false': (0, ''),
    'witness-job-continue-false': (0, ''),
    'witness-other-red-job': (0, ''),
    'witness-run-other-head': (1, 'FAST_TRACK_TEST_CI'),
    'witness-job-other-head': (1, 'FAST_TRACK_TEST_CI'),
    'witness-job-cancelled': (1, 'FAST_TRACK_TEST_CI'),
    'witness-job-pending': (1, 'FAST_TRACK_TEST_CI'),
    'witness-job-skipped': (1, 'FAST_TRACK_TEST_CI'),
    'witness-step-missing': (1, 'FAST_TRACK_TEST_CI'),
    'witness-step-skipped': (1, 'FAST_TRACK_TEST_CI'),
    'witness-step-cancelled': (1, 'FAST_TRACK_TEST_CI'),
    'witness-run-pending': (1, 'FAST_TRACK_TEST_CI'),
}
BEFORE_RED = {'lane-active', 'lane-quoted', 'lane-dynamic-job', 'lane-card-flags', 'lane-readonly',
              'lane-canonical-dirty', 'lane-unreadable-trust', 'lane-dependency-valid', 'lane-real-pinned',
              'witness-other-red-job', 'witness-step-continue-error', 'witness-job-continue-error',
              'witness-step-continue-expression', 'witness-job-continue-expression'}
LINKS = {
    'v2-lane-ignore-key': ('shell/lane-wrong-lane', 'shell/lane-active'),
    'v2-lane-allow-prefix': ('shell/lane-similar-test', 'shell/lane-quoted'),
    'v2-lane-use-worktree': ('shell/lane-dirty-catalog', 'shell/lane-active'),
    'v2-run-global-success': ('shell/witness-other-red-job', 'shell/verdict-descendant'),
    'v2-ignore-job-success': ('shell/witness-job-skipped', 'shell/witness-other-red-job'),
    'v2-ignore-step-success': ('shell/witness-step-skipped', 'shell/witness-other-red-job'),
    # Old stub names now bypass the whole-byte operation, not a retired AST visitor.
    'v2-lane-ignore-writes': ('shell/lane-late-override', 'shell/lane-readonly'),
    'v2-lane-ignore-mutations': ('shell/lane-mutate', 'shell/lane-readonly'),
    'v2-ignore-step-continue': ('shell/witness-step-continue-error', 'shell/witness-step-continue-false'),
    'v2-ignore-job-continue': ('shell/witness-job-continue-error', 'shell/witness-job-continue-false'),
    'v2-trust-ignore-bytes': ('shell/lane-alias', 'shell/lane-active'),
    'v2-trust-reject-all': ('shell/lane-active', 'shell/lane-unknown'),
    'v2-trust-candidate': ('shell/lane-self-qualified', 'shell/lane-active'),
    'v2-trust-unreadable-as-denial': ('shell/lane-unreadable-trust', 'shell/lane-active'),
    'v2-trust-ignore-dependency': ('shell/lane-dependency', 'shell/lane-dependency-valid'),
}
CASES.update(CARRIER_CASES)
CASES.update(REVIEW_CASES)
LINKS.update(CARRIER_LINKS)
LINKS.update(REVIEW_LINKS)
BEFORE_RED.update(CARRIER_RED)
BEFORE_RED.update(REVIEW_RED)
NEW_MUTANTS = {
    'lane-alias': 'v2-trust-ignore-bytes', 'lane-globals': 'v2-trust-ignore-bytes',
    'lane-unknown': 'v2-trust-ignore-bytes', 'lane-self-qualified': 'v2-trust-candidate',
    'lane-canonical-dirty': 'v2-lane-use-worktree', 'lane-unreadable-trust': 'v2-trust-unreadable-as-denial',
    'lane-dependency': 'v2-trust-ignore-dependency', 'lane-dependency-valid': 'v2-trust-reject-all',
    'lane-minimal': 'v2-trust-ignore-bytes', 'lane-unqualified-readonly': 'v2-trust-ignore-bytes',
    'lane-real-pinned': 'v2-trust-reject-all',
}


def configure(case, w, prior, commit_verdict, rehead, text, verdict):
    root, old = w['root'], w['head']
    if case in CARRIER_CASES:
        from carrier_v2 import configure as configure_carrier
        return configure_carrier(case, w, prior, commit_verdict, text, verdict)
    if case in REVIEW_CASES:
        from review_paths import configure as configure_review
        return configure_review(case, w, prior, commit_verdict, rehead, text, verdict)
    if case.startswith('lane-'):
        variants = {'lane-invalid-kind': 'kind', 'lane-empty-title': 'title',
                    'lane-nonliteral': 'nonliteral', 'lane-wrong-lane': 'wrong-lane',
                    'lane-similar-test': 'similar', 'lane-unknown-flag': 'flag',
                    'lane-readonly': 'readonly', 'lane-dependency': 'dependency',
                    'lane-dependency-valid': 'dependency', 'lane-real-pinned': 'real'}
        source = trusted.SOURCES[variants.get(case, 'base')].decode()
        tails = {
            'lane-late-override': "if True:\n    LANES['postgres'] = []\n",
            'lane-reassign': "if True:\n    LANES = {'postgres': []}\n",
            'lane-mutate': 'LANES.clear()\n',
            'lane-nested-mutate': "if True:\n    LANES['postgres'].clear()\n",
            'lane-augmented': "LANES |= {'postgres': []}\n",
            'lane-rebind-function': 'def LANES():\n    return {}\n',
            'lane-get-mutate': "LANES.get('postgres').clear()\n",
            'lane-alias-declaration': 'mirror.clear()\n',
            'lane-alias': "catalog = LANES\ncatalog['postgres'] = []\n",
            'lane-globals': "globals()['LANES']['postgres'] = []\n",
            'lane-unknown': '# unknown even though semantically harmless\n',
            'lane-self-qualified': 'QUALIFIED_RUNNER = True\n',
        }
        source += tails.get(case, '')
        if case == 'lane-alias-declaration':
            source = source.replace('LANES = ', 'LANES = mirror = ', 1)
        if case == 'lane-card-flags':
            card = root / prior.CARD
            card.write_text(card.read_text().replace('integration node ', 'integration node --test --test-concurrency=2 '))
        if case in ('lane-commented', 'lane-dirty-catalog'):
            source = '# unknown version\n' + trusted.DECLARATION.replace("'postgres'", "'other'", 1)
        if case in ('lane-minimal', 'lane-unqualified-readonly'):
            source = trusted.DECLARATION + (trusted.READONLY if case.endswith('readonly') else '')
        if case == 'lane-unreadable-trust':
            w['env']['FAST259_TRUST_VARIANT'] = 'unreadable'
        if case in ('lane-dependency', 'lane-dependency-valid'):
            prior.put(root, 'lane_helper.py', trusted.DEPENDENCY.decode() if case.endswith('-valid') else '# unconfirmed dependency\n')
        if case == 'lane-real-pinned':
            card = root / prior.CARD
            card.write_text(card.read_text().replace('test/integration.cjs', 'tests/e2e/271-agent-owner-channels.test.js'))
            prior.put(root, 'tests/e2e/271-agent-owner-channels.test.js', '// fixture delta, product test is not executed\n')
        prior.put(root, RUNNER, source)
        command = COMMAND
        if case == 'lane-unused': command = command.replace('--lane postgres', '--lane backend')
        if case == 'lane-quoted': command = command.replace('--lane postgres', '--lane "postgres"')
        if case == 'lane-shell-wrapper': command = 'bash -c ' + shlex.quote(command)
        if case == 'lane-invalid-output': command = command.replace('evidence/ci/postgres', '../outside')
        job_if = "    if: needs.scope.outputs.harness_only != 'true'\n" if case == 'lane-dynamic-job' else ''
        if case == 'lane-disabled-job': job_if = '    if: false\n'
        extra = ('        if: false\n' if case == 'lane-disabled-step' else
                 '        working-directory: other\n' if case == 'lane-other-directory' else '')
        prior.put(root, '.github/workflows/test.yml', 'name: test\non: push\njobs:\n  integration:\n'
                  + job_if + '    runs-on: ubuntu-latest\n    steps:\n      - name: scenario\n'
                  + extra + '        run: ' + command + '\n')
        h = prior.commit(root, 'committed lane invocation')
        rehead(w, old, h)
        if case == 'lane-dirty-catalog': (root / RUNNER).write_bytes(trusted.BASE)
        if case == 'lane-canonical-dirty': prior.put(root, RUNNER, '# dirty worktree is not the committed source\n')
        data = json.loads((w['api'] / 'jobs.json').read_text())
        data['jobs'][0]['steps'][0]['name'] = 'scenario'
        (w['api'] / 'jobs.json').write_text(json.dumps(data))
    if '-continue-' in case:
        target = 'job' if case.startswith('witness-job-') else 'step'
        value = ('false' if case.endswith('-false') else
                 '"${{ always() }}"' if case.endswith('-expression') else 'true')
        extra = ('    continue-on-error: ' + value + '\n') if target == 'job' else ''
        step_extra = ('        continue-on-error: ' + value + '\n') if target == 'step' else ''
        prior.put(root, '.github/workflows/test.yml', 'name: test\non: push\njobs:\n  integration:\n'
                  + extra + '    runs-on: ubuntu-latest\n    steps:\n      - name: scenario\n'
                  + step_extra + '        run: node test/integration.cjs\n')
        h = prior.commit(root, 'committed continue-on-error policy')
        rehead(w, old, h)
    old = w['head']
    h = commit_verdict(w, verdict, text(old))
    rehead(w, old, h)
    if case.startswith('witness-'):
        runs = json.loads((w['api'] / 'runs.json').read_text())
        jobs = json.loads((w['api'] / 'jobs.json').read_text())
        run, job = runs['workflow_runs'][0], jobs['jobs'][0]
        if case == 'witness-other-red-job':
            run['conclusion'] = 'failure'
            jobs['jobs'].append(dict(job, id=21, name='unrelated', conclusion='failure', steps=[]))
            jobs['total_count'] += 1
        if case == 'witness-run-other-head': run['head_sha'] = w['base']
        if case == 'witness-job-other-head': job['head_sha'] = w['base']
        if case == 'witness-run-pending': run.update(status='in_progress', conclusion=None)
        if case == 'witness-job-pending': job.update(status='in_progress', conclusion=None)
        for state in ('cancelled', 'skipped'):
            if case == 'witness-job-' + state: job['conclusion'] = state
            if case == 'witness-step-' + state: job['steps'][0]['conclusion'] = state
        if case == 'witness-step-missing': job['steps'] = []
        if '-continue-' in case:
            job['steps'][0]['name'] = 'scenario'
            if not case.endswith('-false'): job['steps'][0]['outcome'] = 'failure'
        (w['api'] / 'runs.json').write_text(json.dumps(runs))
        (w['api'] / 'jobs.json').write_text(json.dumps(jobs))
    return w


def node_argv(argv):
    """Only the two documented Node flags may differ from the card argv."""
    if not isinstance(argv, list) or not all(isinstance(x, str) for x in argv): return None
    if not argv or argv[0] != 'node': return argv
    return [argv[0], *(x for x in argv[1:] if x != '--test' and not re.fullmatch(r'--test-concurrency=[1-9][0-9]*', x))]


def lane_match(raw, invocation, argv, mutation):
    """Data extraction only; caller has already checked the complete trusted bytes."""
    tokens = shlex.split(invocation, comments=True)
    if len(tokens) not in (4, 6) or tokens[:3] != ['python3', RUNNER, '--lane']: return False
    if not re.fullmatch(r'[A-Za-z0-9_-]+', tokens[3]): return False
    if len(tokens) == 6 and (tokens[4] != '--out' or not re.fullmatch(r'[\w./-]+', tokens[5])
                             or tokens[5].startswith('/') or any(p in ('', '.', '..') for p in tokens[5].split('/'))):
        return False
    tree = ast.parse(raw)
    assignments = [n for n in tree.body if isinstance(n, ast.Assign)
                   and any(isinstance(t, ast.Name) and t.id == 'LANES' for t in n.targets)]
    if len(assignments) != 1 or not isinstance(assignments[0].value, ast.Dict): return False
    if len(assignments[0].targets) != 1 and mutation != 'v2-lane-ignore-writes': return False
    lanes = assignments[0].value
    if any(not isinstance(k, ast.Constant) or not isinstance(k.value, str) for k in lanes.keys): return False
    if len(set(k.value for k in lanes.keys)) != len(lanes.keys): return False
    for key, rows in zip(lanes.keys, lanes.values):
        if mutation != 'v2-lane-ignore-key' and key.value != tokens[3]: continue
        if not isinstance(rows, (ast.List, ast.Tuple)): continue
        for row in rows.elts:
            if not isinstance(row, (ast.List, ast.Tuple)) or len(row.elts) != 3: continue
            if not isinstance(row.elts[0], ast.Constant) or row.elts[0].value not in ('static', 'runtime'): continue
            if not isinstance(row.elts[1], ast.Constant) or not isinstance(row.elts[1].value, str) or not row.elts[1].value: continue
            if not isinstance(row.elts[2], ast.List): continue
            try:
                candidate = ast.literal_eval(row.elts[2])
            except (ValueError, TypeError):
                continue
            normalized = node_argv(candidate)
            if normalized == node_argv(argv): return True
            if mutation == 'v2-lane-allow-prefix' and normalized and normalized[-1].startswith(argv[-1]): return True
    return False


def required_test(repo, base, head, text, profile, git, refusal, mutation, api, prefix, checks):
    def deny(): raise refusal(1, 'FAST_TRACK_TEST_CI')
    argv = shlex.split(next(x[6:] for x in text.splitlines() if x.startswith('ТЕСТ: ')))[1:]
    normalized = node_argv(argv)
    if normalized is None or len(normalized) != 2 or normalized[0] not in ('node', 'python3', 'bash'): deny()
    path = normalized[1]
    if not re.fullmatch(r'[\w .@+/-]+', path) or path.startswith(('/', '-')) or any(x in ('', '.', '..') for x in path.split('/')): deny()
    fields = git(repo, 'diff', '--name-status', '-z', '--find-renames=100%', base, head).split(b'\0')
    index, changed = 0, False
    while index + 1 < len(fields):
        status, name = fields[index:index + 2]
        changed |= status in (b'A', b'M') and name.decode() == path
        index += 3 if status.startswith((b'R', b'C')) else 2
    if not changed or not git(repo, 'ls-tree', '-z', head, '--', path).startswith((b'100644 blob ', b'100755 blob ')):
        raise refusal(1, 'FAST_TRACK_TEST_DIFF')
    try:
        workflow_path = profile['ci']['workflow']
        workflow = yaml.safe_load(git(repo, 'show', head + ':' + workflow_path))
        triggers = workflow.get('on', workflow.get(True))
        allowed = ({triggers} if isinstance(triggers, str) else set(triggers)) & {'push', 'pull_request'}
        if not allowed: deny()
        active = []
        for key, job in workflow['jobs'].items():
            condition = job.get('if', True)
            if condition is False or condition in ('false', '${{ false }}'): continue
            if mutation != 'v2-ignore-job-continue' and job.get('continue-on-error', False) is not False: continue
            defaults = {**workflow.get('defaults', {}).get('run', {}), **job.get('defaults', {}).get('run', {})}
            for step in job.get('steps', []):
                if step.get('if', True) not in (True, '${{ true }}'): continue
                if mutation != 'v2-ignore-step-continue' and step.get('continue-on-error', False) is not False: continue
                if step.get('shell', defaults.get('shell', 'bash')) not in ('bash', 'sh'): continue
                if step.get('working-directory', defaults.get('working-directory', '.')) != '.': continue
                command = step.get('run', '').strip()
                if '\n' in command: continue
                direct = shlex.split(command, comments=True) == argv
                if not direct:
                    entry = git(repo, 'ls-tree', '-z', head, '--', RUNNER)
                    if not entry.startswith((b'100644 blob ', b'100755 blob ')): continue
                    raw = git(repo, 'show', head + ':' + RUNNER)
                    if mutation == 'v2-lane-use-worktree':
                        from pathlib import Path
                        raw = (Path(repo) / RUNNER).read_bytes()
                    if mutation == 'v2-trust-reject-all': continue
                    if not trusted.qualified(raw, profile, repo, head, git, refusal, mutation,
                                             os.environ.get('FAST259_TRUST_VARIANT', 'normal')): continue
                    if not lane_match(raw, command, argv, mutation): continue
                active.append((job.get('name', key), step.get('name', 'Run ' + command)))
        if not active or not execution_witness(workflow_path, workflow['name'], active, allowed, head, api, prefix, checks, mutation): deny()
    except (KeyError, TypeError, ValueError, SyntaxError, yaml.YAMLError):
        deny()


def execution_witness(path, name, active, allowed, head, api, prefix, checks, mutation):
    complete = lambda r: r.get('status') == 'completed' and r.get('conclusion') == 'success'
    def full(data, field):
        rows = data[field]
        if type(data['total_count']) is not int or data['total_count'] != len(rows) or len(rows) >= 100:
            raise ValueError('incomplete evidence')
        return rows
    for run in full(api(prefix + '/actions/runs?head_sha=' + head + '&per_page=100'), 'workflow_runs'):
        if run.get('path') != path or run.get('name') != name or run.get('head_sha') != head or run.get('event') not in allowed: continue
        if run.get('status') != 'completed' or type(run.get('id')) is not int: continue
        if mutation == 'v2-run-global-success' and not complete(run): continue
        for job in full(api(prefix + '/actions/runs/' + str(run['id']) + '/jobs?per_page=100'), 'jobs'):
            if job.get('head_sha') != head: continue
            if mutation != 'v2-ignore-job-success' and not complete(job): continue
            for job_name, step_name in active:
                if job.get('name') != job_name: continue
                check = any(type(c.get('id')) is int and job.get('check_run_url') == prefix + '/check-runs/' + str(c['id'])
                            and c.get('name') == job_name and c.get('head_sha') == head and complete(c) for c in checks['check_runs'])
                steps = [s for s in job.get('steps', []) if s.get('name') == step_name]
                if check and steps and (mutation == 'v2-ignore-step-success' or all(complete(s) for s in steps)):
                    return True
    return False
