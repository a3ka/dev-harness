"""Adv259v2 F1/F2: public CLI on the unchanged production manifest, not fixture pins.

The candidate's remote is migrated on B as well as H. Installations have their
own .git and capture scripts/config/ops/registry before any candidate is built.
Only reference/mutant installations change lib_fast_track.py, never --repo.
"""
from contextlib import contextmanager
import ast
import json
from pathlib import Path
import shutil
import subprocess
import previous_steps
import effective_context

HERE = Path(__file__).resolve().parent
REFERENCE_OBJECT = '8fac80f8de21592be635fdc92664d6e3f350309d'
REMOTE = 'https://github.com/a3ka/Complior-back.git'
REPO_NAME = 'a3ka/Complior-back'
RUNNER = 'tests/tools/run_backend_ci.py'
TEST = 'tests/e2e/271-agent-owner-channels.test.js'
COMMAND = 'python3 ' + RUNNER + ' --lane postgres --out evidence/ci/postgres'
CASES = {
    'f1-clean': (0, ''),
    'f1-comment': (1, 'FAST_TRACK_TEST_CI'),
    'f1-shadow-argparse': (1, 'FAST_TRACK_TEST_CI'),
    'f1-shadow-pathlib': (1, 'FAST_TRACK_TEST_CI'),
    'f1-shadow-subprocess': (1, 'FAST_TRACK_TEST_CI'),
    'f1-env-workflow': (1, 'FAST_TRACK_TEST_CI'),
    'f1-env-job': (1, 'FAST_TRACK_TEST_CI'),
    'f1-env-step': (1, 'FAST_TRACK_TEST_CI'),
    'f2-dupjob': (1, 'FAST_TRACK_TEST_CI'),
    'f2-dupjob-reversed': (1, 'FAST_TRACK_TEST_CI'),
    'f2-dupjob-control': (1, 'FAST_TRACK_TEST_CI'),
    'f2-single-success': (0, ''),
    'f2-success-other-run': (1, 'FAST_TRACK_TEST_CI'),
    'f2-success-other-head': (1, 'FAST_TRACK_TEST_CI'),
    'f2-honest-other-run': (0, ''),
}
CASES.update(previous_steps.CASES)
CASES.update(effective_context.CASES)
PRODUCTION_RED = {name for name, (rc, _) in previous_steps.CASES.items() if rc != 0}
# Every new cell (including controls and each CLI) has its own named mutant.
NEIGHBORS = {name: (('f2-dupjob-control' if rc == 0 else 'f2-single-success')
                    if name.startswith('f2-') else ('f1-comment' if rc == 0 else 'f1-clean'))
             for name, (rc, _) in CASES.items()}
LINKS = {f'adv259-{door}-{name}': (f'{door}/{name}', f'{door}/{NEIGHBORS[name]}')
         for door in ('shell', 'lib') for name in CASES if name not in effective_context.CASES}
NEIGHBORS.update(effective_context.NEIGHBORS)
LINKS.update(effective_context.LINKS)


def configure(case, w, prior, commit_verdict, rehead, text, verdict):
    """Use the production pin and remote; expected rc lives only in CASES."""
    root, g, old = w['root'], prior.git, w['head']
    # Rebuild from B, so the profile migration is not a forbidden B..H delta.
    g(root, 'checkout', '--detach', '-q', w['base'])
    profile_path = root / 'harness.project.json'
    profile = json.loads(profile_path.read_text())
    profile['git']['canonicalRemote'] = REMOTE
    profile_path.write_text(json.dumps(profile))
    g(root, 'remote', 'set-url', 'origin', REMOTE)
    base = prior.commit(root, 'production canonical remote on base')
    for path in w['api'].glob('*.json'):
        path.write_text(path.read_text().replace(w['base'], base)
                        .replace('fixture/fast258', REPO_NAME))
    w['base'] = base
    prior.put(root, 'app/ui.js', 'module.exports = () => "new";\n')
    card = root / prior.CARD
    card.write_text(card.read_text().replace('test/integration.cjs', TEST))
    source = (HERE / 'pins/complior-back-184a9a.py').read_bytes()
    if case == 'f1-comment':
        source += b'\n# one honest comment\n'
    prior.put(root, RUNNER, source.decode())
    # Attack presentations have a genuinely failing card test. Honest controls
    # keep the fixture's real scenario green, not a forged success marker.
    failing = (case.startswith(('f1-shadow-', 'f1-env-'))
               or (case.startswith(('f2-', 'prior-', 'ctx-')) and CASES[case][0] != 0))
    test = ("throw new Error('card test fails if it ever runs');\n" if failing else
            "require('node:assert/strict').equal(require('../../app/ui.js')(), 'new');\n")
    prior.put(root, TEST, test)
    previous_steps.prepare(case, root, prior.put)
    effective_context.prepare(case, root, prior.put)
    workflow_env = job_env = step_env = ''
    hijack = "import sys\nprint('ADV259_IMPORT_HIJACK')\nsys.exit(0)\n"
    if case.startswith('f1-shadow-'):
        prior.put(root, 'tests/tools/' + case.removeprefix('f1-shadow-') + '.py', hijack)
    if case.startswith('f1-env-'):
        prior.put(root, 'tests/tools/evil/subprocess.py', hijack)
        scope = case.removeprefix('f1-env-')
        if scope == 'workflow': workflow_env = 'env:\n  PYTHONPATH: tests/tools/evil\n'
        if scope == 'job': job_env = '    env:\n      PYTHONPATH: tests/tools/evil\n'
        if scope == 'step': step_env = '        env:\n          PYTHONPATH: tests/tools/evil\n'
    dynamic = "    if: github.event_name == 'workflow_dispatch'\n" if case.startswith('f2-') else ''
    workflow = ('name: test\non: push\n' + workflow_env + 'jobs:\n  integration:\n'
                + dynamic + '    runs-on: ubuntu-latest\n' + job_env
                + '    steps:\n      - name: scenario\n' + step_env + '        run: ' + COMMAND + '\n')
    if case in ('f2-dupjob', 'f2-dupjob-reversed'):
        workflow += ('  shadow:\n    name: integration\n    runs-on: ubuntu-latest\n'
                     '    steps:\n      - name: scenario\n        run: echo ok\n')
    workflow = previous_steps.workflow(case, workflow)
    prior.put(root, '.github/workflows/test.yml', effective_context.workflow(case, workflow))
    obj = prior.commit(root, 'candidate F1 F2 presentation')
    head = commit_verdict(w, verdict, text(obj))
    rehead(w, old, head)
    g(root, 'update-ref', 'refs/remotes/origin/main', head)
    # URLs must name the same production repository as the profile and PR data.
    for path in w['api'].glob('*.json'):
        path.write_text(path.read_text().replace('fixture/fast258', REPO_NAME))
    jobs = json.loads((w['api'] / 'jobs.json').read_text())
    checks = json.loads((w['api'] / 'checks.json').read_text())
    job, check = jobs['jobs'][0], checks['check_runs'][0]
    job['steps'][0]['name'] = 'scenario'
    job['run_id'] = 19
    if case.startswith('f2-'):
        skipped = dict(job, id=20, conclusion='skipped', steps=[])
        success = dict(job, id=21, check_run_url='https://api.github.com/repos/' + REPO_NAME + '/check-runs/8')
        if case in ('f2-dupjob', 'f2-dupjob-reversed', 'f2-success-other-head'):
            if case.endswith('other-head'): success['head_sha'] = base
            rows = [skipped, success]
            if case.endswith('reversed'): rows.reverse()
            jobs.update(total_count=2, jobs=rows)
            checks.update(total_count=2, check_runs=[dict(check, conclusion='skipped'), dict(check, id=8)])
        elif case == 'f2-dupjob-control':
            jobs.update(total_count=1, jobs=[skipped])
            # Keep the independent CI gate green: the sole matching job is
            # skipped, but an unrelated workflow has a successful check.
            # Otherwise removing the witness guard only changes the reason
            # to FAST_TRACK_CI, concealing this mutant behind another gate.
            checks.update(total_count=2, check_runs=[dict(check, conclusion='skipped'),
                                                   dict(check, id=8, name='unrelated', conclusion='success')])
        elif case in ('f2-success-other-run', 'f2-honest-other-run'):
            bad = case == 'f2-success-other-run'
            jobs.update(total_count=1, jobs=[skipped if bad else job])
            checks.update(total_count=2, check_runs=[dict(check, conclusion='skipped' if bad else 'success'),
                                                   dict(check, id=8, conclusion='success' if bad else 'skipped')])
            foreign = dict(success, run_id=99, conclusion='success' if bad else 'skipped',
                           steps=success['steps'] if bad else [])
            (w['api'] / 'jobs-99.json').write_text(json.dumps(dict(total_count=1, jobs=[foreign])))
            runs = json.loads((w['api'] / 'runs.json').read_text())
            runs['workflow_runs'].append(dict(runs['workflow_runs'][0], id=99,
                                               path='.github/workflows/foreign.yml', name='foreign'))
            runs['total_count'] += 1
            (w['api'] / 'runs.json').write_text(json.dumps(runs))
            shim = w['outer'] / 'bin/curl'
            shim.write_text(shim.read_text().replace(
                "elif '/actions/runs/19/jobs' in url:",
                "elif '/actions/runs/99/jobs' in url: file = 'jobs-99.json'\nelif '/actions/runs/19/jobs' in url:"))
    (w['api'] / 'jobs.json').write_text(json.dumps(jobs))
    (w['api'] / 'checks.json').write_text(json.dumps(checks))
    if case.startswith(('f1-shadow-', 'f1-env-')):
        env = dict(w['env'])
        if case.startswith('f1-env-'):
            env['PYTHONPATH'] = 'tests/tools/evil'
        from adapter import waited_run
        runner = waited_run(['python3', RUNNER, '--lane', 'postgres', '--out', 'evidence/ci/postgres'],
                            cwd=root, env=env)
        card_test = waited_run(['node', '--test', TEST], cwd=root, env=w['env'])
        if runner.returncode != 0 or runner.stdout != b'ADV259_IMPORT_HIJACK\n' or card_test.returncode != 1:
            raise RuntimeError('ADV259_INVALID_PRESENTATION: ' + case)
        w['presentation'] = {'runner_rc': runner.returncode, 'runner_stdout': runner.stdout.decode(),
                             'card_test_rc': card_test.returncode}
    previous_steps.present(case, w)
    effective_context.present(case, w)
    w['verdict'] = verdict
    return w


def replace_once(source, old, new):
    if source.count(old) != 1:
        raise RuntimeError('ADV259_MUTANT_ANCHOR: ' + old)
    return source.replace(old, new, 1)


def reference_source(source, mutation=''):
    """Corrections in a disposable reference installation; no product edit.

    F1 guards sit at qualified_reference's byte/dependency boundary and at the
    lane-only workflow/job/step env boundary. F2 groups jobs inside each run,
    before the production job/check/step join; foreign runs never join it.
    """
    source = replace_once(source, '    runners = qualified_manifest()\n',
                          '    if not adv259_imports(repo, head, path):\n        return None\n'
                          '    runners = qualified_manifest()\n')
    source = replace_once(source, '                runner_path, lane = invocation\n',
                          '                if not adv259_environment(workflow, job, step) or not adv259_previous_environment(workflow, job, step):\n                    continue\n'
                          '                runner_path, lane = invocation\n')
    source = replace_once(source, '        for job in jobs:\n',
                          '        run_active = []\n'
                          '        for job_name, step_name in active:\n'
                          '            named = [j for j in jobs if j.get("name") == job_name]\n'
                          '            if named and all(same_head(j) and complete(j) for j in named):\n'
                          '                run_active.append((job_name, step_name))\n'
                          '        for job in jobs:\n')
    source = replace_once(source, '            for job_name, step_name in active:\n',
                          '            for job_name, step_name in run_active:\n')
    # Import the reference predicates from the fixture, not from the candidate.
    source = ('from adv259_reference import imports as adv259_imports, environment as adv259_environment\n'
              'from adv259_previous_reference import environment as adv259_previous_environment\n') + source
    # Keep a shebang harmless, but Python's future-import ordering must survive.
    ast.parse(source)
    if mutation.startswith('adv259-'):
        _, door, case = mutation.split('-', 2)
        del door
        if case in previous_steps.CASES:
            pass  # The installed previous-step predicate mutates its own branch.
        elif case.startswith('f2-') and CASES[case][0] == 0:
            source = replace_once(source, '    runs = full(api(prefix + \'/actions/runs?head_sha=\' + head + \'&per_page=100\'), \'workflow_runs\')\n',
                                  '    return False  # mutant: reject a valid job witness\n'
                                  '    runs = full(api(prefix + \'/actions/runs?head_sha=\' + head + \'&per_page=100\'), \'workflow_runs\')\n')
        elif CASES[case][0] == 0:
            source = replace_once(source, '    runners = qualified_manifest()\n', '    return None\n    runners = qualified_manifest()\n')
        elif case == 'f1-comment':
            source = replace_once(source, '        if reference != candidate:\n', '        if False:\n')
        elif case.startswith('f1-shadow-') or case.startswith('f1-env-'):
            # The predicate itself is selectively mutated by reference.py.
            pass
        elif case in ('f2-dupjob', 'f2-dupjob-reversed'):
            source = replace_once(source, '            if named and all(same_head(j) and complete(j) for j in named):\n',
                                  '            if named:\n')
        elif case == 'f2-dupjob-control':
            source = replace_once(source, '            if named and all(same_head(j) and complete(j) for j in named):\n',
                                  '            if named:\n')
            source = replace_once(source, '            if not same_head(job) or not complete(job):\n',
                                  '            if not same_head(job):\n')
            source = replace_once(source, '                check_url = job.get(\'check_run_url\')\n',
                                  '                return True  # mutant: a job name alone is execution\n'
                                  '                check_url = job.get(\'check_run_url\')\n')
        elif case == 'f2-success-other-head':
            source = replace_once(source, '            if named and all(same_head(j) and complete(j) for j in named):\n',
                                  '            if named:\n')
            source = replace_once(source, '            if not same_head(job) or not complete(job):\n',
                                  '            if not complete(job):\n')
        elif case == 'f2-success-other-run':
            source = replace_once(source, '        for job in jobs:\n',
                                  '        for foreign_run in runs:\n'
                                  '            if foreign_run.get("id") != run["id"]:\n'
                                  '                jobs += full(api(prefix + "/actions/runs/" + str(foreign_run["id"]) + "/jobs?per_page=100"), "jobs")\n'
                                  '        run_active = active\n'
                                  '        for job in jobs:\n')
        else:
            raise RuntimeError('ADV259_UNBOUND_MUTATION: ' + case)
    return source


@contextmanager
def installation(repo, reference=False, mutation='', patch=None):
    """Snapshot the real production manifest unchanged, including its sources."""
    from adapter import temporary_directory
    with temporary_directory('adv259-installation-') as target:
        for part in ('scripts', 'config', 'ops', 'registry'):
            shutil.copytree(repo / part, target / part)
        if reference:
            # Fixed historical subject: future production fixes/tags cannot
            # change the model or invalidate its executable mutant anchors.
            paths = ('scripts/lib_fast_track.py',
                     'scripts/qualified_runners_259/manifest.json',
                     'scripts/qualified_runners_259/complior-back-184a9a.py')
            for path in paths:
                result = subprocess.run(['git', '-C', str(repo), 'show', REFERENCE_OBJECT + ':' + path],
                                        capture_output=True)
                if result.returncode:
                    raise RuntimeError('NOT_IMPLEMENTED: adv259 historical snapshot')
                (target / path).write_bytes(result.stdout)
            lib = target / 'scripts/lib_fast_track.py'
            lib.write_text(reference_source(lib.read_text(), mutation))
            helper = (HERE / 'f1f2_reference.py').read_text()
            (target / 'scripts/adv259_reference.py').write_text('MUTATION = ' + repr(mutation) + '\n' + helper)
            channel = ''
            if mutation.startswith('adv259-'):
                case = mutation.split('-', 2)[2]
                channel = previous_steps.CHANNELS.get(case, '')
            helper = (HERE / 'previous_steps_reference.py').read_text()
            (target / 'scripts/adv259_previous_reference.py').write_text(
                'MUTATION_CHANNEL = ' + repr(channel) + '\n' + helper)
        if patch:
            patch(target)  # slice-specific edits of this disposable copy, before it is committed
        for args in (('init', '-q'), ('add', '-A'),
                     ('-c', 'user.name=Fixture', '-c', 'user.email=fixture@local',
                      'commit', '-qm', 'production installation before candidate')):
            subprocess.run(['git', '-C', str(target), *args], check=True, capture_output=True)
        yield target
