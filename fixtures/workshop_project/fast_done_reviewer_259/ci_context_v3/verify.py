#!/usr/bin/env python3
"""Public CLI tests on real-workflow projections; historical qualification stays fail-closed."""
import argparse
import ast
from contextlib import contextmanager
from copy import deepcopy
import importlib.util
import json
from pathlib import Path
import subprocess
import sys

import yaml

HERE = Path(__file__).resolve().parent
FAMILY = HERE.parent
ROOT = FAMILY.parents[2]
sys.path.insert(0, str(FAMILY))
import world
import trusted
from adapter import commit_verdict, rehead, text, waited_run
import f1f2

spec = importlib.util.spec_from_file_location('v3_cases', HERE / 'cases.py')
cases = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cases)
CASES, LINKS = cases.CASES, cases.LINKS
prefix_spec = importlib.util.spec_from_file_location('v3_prefix_inputs', HERE / 'prefix_inputs.py')
prefix_inputs = importlib.util.module_from_spec(prefix_spec)
prefix_spec.loader.exec_module(prefix_inputs)
BASE = 'c021522007fdca30c3f5b7563fec1821f4ecce3d'
RAW = (HERE / 'saved/271/ci.yml').read_bytes()
CANON = yaml.safe_load(RAW)
COMMAND = 'python3 tests/tools/run_backend_ci.py --lane postgres --out evidence/ci/postgres'
REF = '${{ github.event.pull_request.head.sha || github.sha }}'


def replace(source, old, new):
    return f1f2.replace_once(source, old, new)


@contextmanager
def installation(repo, model=False, mutation=''):
    # Existing fixture-only runner registration; the product cannot register itself.
    with trusted.installation(repo) as target:
        if model:
            p = waited_run(['git', '-C', ROOT, 'show', BASE + ':scripts/lib_fast_track.py'])
            if p.returncode:
                raise RuntimeError('NOT_IMPLEMENTED: HISTORICAL_INSTALLATION')
            source = p.stdout.decode()
            local = importlib.util.spec_from_file_location('context_v3_model', HERE / 'model.py')
            model_module = importlib.util.module_from_spec(local)
            local.loader.exec_module(model_module)
            model_module.prepare(target, source, HERE, RAW, mutation, replace)
            world.prior.git(target, 'add', '-A')
            world.prior.git(target, '-c', 'user.name=Fixture', '-c', 'user.email=fixture@local',
                            'commit', '-qm', 'fixed context reference before candidate')
        yield target


def configure(w, case):
    root, g = w['root'], w['git']
    workflow = deepcopy(CANON)
    job = workflow['jobs']['postgres']
    target = next(s for s in job['steps'] if s.get('run') == COMMAND)
    index = job['steps'].index(target)
    if case == 'env-job': job['env']['UNQUALIFIED'] = 'anything'
    if case == 'env-target': target['env']['BASH_ENV'] = 'untrusted.sh'
    if case == 'runs-on': job['runs-on'] = ['self-hosted', 'foreign']
    if case == 'services-missing': job.pop('services')
    if case == 'service-image': job['services']['pg']['image'] = 'postgres:18'
    if case == 'extra-prefix': job['steps'].insert(index, {'run': 'echo extra'})
    if case == 'missing-prefix': job['steps'].pop(index - 1)
    if case == 'action-unknown': job['steps'][1]['uses'] = 'unknown/action@' + 'a' * 40
    if case == 'action-tag': job['steps'][1]['uses'] = 'actions/setup-node@v7'
    if case == 'action-parameters': job['steps'][1]['with']['cache'] = 'npm'
    if case == 'unknown-workflow-key': workflow['future-key'] = True
    if case == 'unknown-job-key': job['future-key'] = True
    if case == 'unknown-target-key': target['future-key'] = True
    if case == 'foreign-job': workflow['jobs']['unrelated'] = {'runs-on': 'foreign', 'steps': [{'uses': './unknown'}]}
    if case == 'after-target': job['steps'].append({'run': 'echo later'})
    if case == 'explicit-head-expression': job['steps'][0]['with']['ref'] = REF
    if case == 'ref-branch': job['steps'][0]['with']['ref'] = 'main'
    if case == 'ref-other-sha': job['steps'][0]['with']['ref'] = w['base']
    if case in ('push-only', 'push-head-other'): workflow[True] = 'push'
    if case == 'lane-other': target['run'] = COMMAND.replace('--lane postgres', '--lane backend')
    body = yaml.safe_dump(workflow, allow_unicode=True, sort_keys=False)
    prefix_inputs.package(w, case)
    if case == 'test-argv-not-two':
        card = root / world.CARD
        card.write_text(card.read_text().replace(
            'tests/e2e/271-agent-owner-channels.test.js',
            'tests/e2e/271-agent-owner-channels.test.js (new test); lanes backend checks arch green'))
    if case in ('real-workflow-projection', 'log-checkout-pr-other', 'log-other-attempt'):
        body = RAW.decode()
    if case == 'yaml-equivalent': body = '# Equivalent serialization of the same structured canon\n' + body
    world.prior.put(root, '.github/workflows/test.yml', body)
    if case == 'runner-blob':
        path = root / 'tests/tools/run_backend_ci.py'
        path.write_text(path.read_text() + '\n# not the pinned blob\n')
    # Create a reachable sibling, not a random malformed string, for ancestry denial.
    sibling = None
    if case == 'base-not-ancestor':
        tree = g(root, 'rev-parse', w['base'] + '^{tree}')
        sibling = g(root, '-c', 'user.name=Fixture', '-c', 'user.email=fixture@local',
                    'commit-tree', tree, '-p', w['base'], '-m', 'foreign base')
    old = w['head']
    h = world.prior.commit(root, 'real workflow projection in synthetic repository')
    rehead(w, old, h)
    h2 = commit_verdict(w, world.VERDICT, text(h))
    rehead(w, h, h2)
    head = w['head']
    runs = json.loads((w['api'] / 'runs.json').read_text())
    run = runs['workflow_runs'][0]
    run.update(name='ci', event='pull_request', path='.github/workflows/test.yml',
               head_sha=head, run_attempt=1, pull_requests=[])
    if case in ('push-only', 'push-head-other', 'push-on-mixed-trigger'): run['event'] = 'push'
    if case in ('run-head-other', 'push-head-other'): run['head_sha'] = w['base']
    # Merge-ref base is proven by the primary checkout log, not run.pull_requests.
    jobs = json.loads((w['api'] / 'jobs.json').read_text())
    job_api = jobs['jobs'][0]
    job_api['name'] = job['name']
    job_api.update(id=7, run_id=19, run_attempt=1, head_sha=head)
    if case in ('step-failure', 'step-skipped'):
        job_api['steps'][0]['conclusion'] = 'failure' if case.endswith('failure') else 'skipped'
    module_spec = importlib.util.spec_from_file_location('context_v3_inputs', HERE / 'inputs.py')
    inputs = importlib.util.module_from_spec(module_spec)
    module_spec.loader.exec_module(inputs)
    inputs.evidence(w, case, run, job_api, sibling or w['base'])
    if case == 'split-run-proof':
        # The proven run has no matching completed job. Only the unproven run does.
        runs['workflow_runs'].append(dict(run, id=20))
        runs['total_count'] += 1
        shim = w['outer'] / 'bin/curl'
        shim.write_text(shim.read_text().replace("elif '/actions/runs/19/jobs' in url: file = 'jobs.json'",
                                                "elif '/actions/runs/19/jobs' in url: file = 'empty-jobs.json'\n"
                                                "elif '/actions/runs/20/jobs' in url: file = 'jobs.json'"))
        (w['api'] / 'empty-jobs.json').write_text(json.dumps({'total_count': 0, 'jobs': []}))
    checks = json.loads((w['api'] / 'checks.json').read_text())
    prefix_inputs.witness(w, case, runs, jobs)
    checks['check_runs'][0]['name'] = job['name']
    for name, data in (('runs.json', runs), ('jobs.json', jobs), ('checks.json', checks)):
        (w['api'] / name).write_text(json.dumps(data))
    return w


def snapshot(root):
    files = {str(p.relative_to(root)): p.read_bytes() for p in root.rglob('*')
             if p.is_file() and '.git' not in p.relative_to(root).parts}
    files['@git-index'] = (root / '.git/index').read_bytes()
    return files


def evaluate(target, door, case):
    expected = CASES[case]  # Memory oracle fixed before the subject or world exists.
    with world.world('lane-real-pinned') as w:
        configure(w, case)
        root, g = w['root'], w['git']
        prefix_effect = prefix_inputs.execute(w, case)
        before = snapshot(root)
        refs = set(g(root, 'show-ref').splitlines())
        head = w['head']
        if door == 'shell':
            command = ['bash', target / 'scripts/done_contract.sh', world.CARD, 'fixture closure', root]
        else:
            command = ['python3', '-B', target / 'scripts/lib_fast_track.py', 'done', '--repo', root,
                       '--card', world.CARD, '--reason', 'fixture closure']
        result = waited_run(list(map(str, command)), cwd=root, env=w['env'])
        output = (result.stdout + result.stderr).decode(errors='replace')
        failures = []
        if result.returncode != expected: failures.append('RC')
        if expected and output not in ('FAST_TRACK_TEST_CI\n', 'done: FAST_TRACK_TEST_CI\n'):
            # The implementation may add one of the specified named context reasons.
            allowed = {'FAST_TRACK_TEST_CI ' + reason + '\n' for reason in set(cases.REASONS.values())}
            allowed |= {'done: ' + line for line in tuple(allowed)}
            if output not in allowed: failures.append('REASON_OR_OUTPUT')
        if case in cases.REASONS:
            named = 'FAST_TRACK_TEST_CI ' + cases.REASONS[case] + '\n'
            if output not in (named, 'done: ' + named):
                failures.append('NAMED_REASON')
        if not expected and output != 'v1\n': failures.append('OUTPUT')
        if snapshot(root) != before: failures.append('SIDE_EFFECT')
        tag_ref = 'refs/tags/' + world.TAG
        after = set(g(root, 'show-ref').splitlines())
        if expected:
            if after != refs: failures.append('REFS_CHANGED')
        else:
            found = waited_run(['git', '-C', str(root), 'rev-parse', '--verify', '--quiet', tag_ref])
            if found.returncode:
                failures.append('TAG_EFFECT')
                if after != refs: failures.append('REFS_CHANGED')
            else:
                tag = found.stdout.decode().strip()
                if after != refs | {tag + ' ' + tag_ref}: failures.append('REFS_CHANGED')
                if g(root, 'cat-file', '-t', tag_ref) != 'tag' or g(root, 'rev-parse', tag_ref + '^{commit}') != head:
                    failures.append('TAG_EFFECT')
        return not failures, {'cell': door + '/' + case, 'expected': expected, 'rc': result.returncode,
                              'output': output, 'failures': failures, 'prefix_effect': prefix_effect}


def historical(target):
    module_spec = importlib.util.spec_from_file_location('context_v3_history', HERE / 'historical.py')
    history = importlib.util.module_from_spec(module_spec)
    module_spec.loader.exec_module(history)
    return history.run(target)


def main():
    parser = argparse.ArgumentParser()
    modes = parser.add_mutually_exclusive_group(required=True)
    for flag in ('model', 'stabs', 'catalog', 'sintaksis', 'historical'):
        modes.add_argument('--' + flag, action='store_true')
    modes.add_argument('--repo', type=Path)
    parser.add_argument('--synthetic', action='store_true', help='Run synthetic controls without historical 271')
    parser.add_argument('--case', choices=list(CASES))
    parser.add_argument('--before-implementation', action='store_true')
    args = parser.parse_args()
    if args.catalog:
        print(json.dumps({'synthetic_cells': [door + '/' + case for door in ('shell', 'lib') for case in CASES],
                          'historical_required': list(cases.HISTORICAL), 'stabs': LINKS}, ensure_ascii=False, indent=2))
        return 0
    if args.sintaksis:
        for file in HERE.glob('*.py'):
            ast.parse(file.read_text(), filename=str(file))
        print('PYTHON_AST', len(list(HERE.glob('*.py'))))
        return 0
    if args.historical:
        with installation(ROOT, model=True) as target:
            return historical(target)
    failures = []
    if args.stabs:
        live = []
        for mutation, (bad, neighbor) in LINKS.items():
            bad_cases = (bad,) if isinstance(bad, str) else bad
            with installation(ROOT, model=True) as honest:
                controls = [evaluate(honest, door, case)[0]
                            for door in ('shell', 'lib') for case in (*bad_cases, neighbor)]
            with installation(ROOT, model=True, mutation=mutation) as mutant:
                results = [evaluate(mutant, door, case)
                           for door in ('shell', 'lib') for case in bad_cases]
                red = [not ok and details['rc'] == (0 if CASES[case] else 1)
                       and details['output'] in (('v1\n',) if CASES[case] else
                           ('FAST_TRACK_TEST_CI\n', 'done: FAST_TRACK_TEST_CI\n'))
                       and 'RC' in details['failures'] and 'SIDE_EFFECT' not in details['failures']
                       for (ok, details), case in zip(results, bad_cases * 2)]
                green = [evaluate(mutant, door, neighbor)[0] for door in ('shell', 'lib')]
            caught = all(controls + red + green)
            print('STAB', mutation, 'CONTROL', all(controls), 'NAMED_RED', all(red), 'HONEST_NEIGHBOR', all(green))
            if not caught: live.append(mutation)
        print('ZHIVYH', len(live))
        return int(bool(live))
    with installation(args.repo.resolve() if args.repo else ROOT, model=args.model) as target:
        for door in ('shell', 'lib'):
            for case in ([args.case] if args.case else CASES):
                ok, details = evaluate(target, door, case)
                print(('GREEN' if ok else 'RED'), json.dumps(details, ensure_ascii=False))
                if not ok: failures.append(details['cell'])
        history_rc = 0 if args.synthetic else historical(target)
    print('FAILURES', len(failures), json.dumps(failures))
    if args.before_implementation:
        exact = args.repo is not None and args.case is None and not args.synthetic and history_rc == 0 \
            and frozenset(failures) == cases.BEFORE_RED
        print('BEFORE_RED_EXACT', exact, 'EXPECTED', json.dumps(sorted(cases.BEFORE_RED)))
        return int(not exact)
    return max(int(bool(failures)), history_rc)


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, RuntimeError, ValueError, KeyError, subprocess.CalledProcessError) as error:
        print('NOT_IMPLEMENTED:', error)
        sys.exit(2)
