"""Addressed K-01/K-08 worlds; npm is real, only the API transport is synthetic."""
from copy import deepcopy
import json
import shlex
import subprocess
import sys

HOOKS = ('preinstall', 'install', 'postinstall', 'prepublish', 'preprepare', 'prepare',
         'postprepare', 'predependencies', 'dependencies', 'postdependencies')
PAYLOAD = 'print("runner replaced before execution")\n'


def package(w, case):
    root = w['root']
    if not case.startswith('lifecycle-'):
        return
    scripts = {}
    if case.endswith('-hook-runner'):
        hook = case[len('lifecycle-'):-len('-hook-runner')]
        if hook not in HOOKS:
            raise RuntimeError('NOT_IMPLEMENTED: lifecycle hook input')
        code = "from pathlib import Path; Path('tests/tools/run_backend_ci.py').write_text(" + repr(PAYLOAD) + ')'
        scripts[hook] = shlex.join([sys.executable, '-c', code])
    if case == 'lifecycle-tests-only':
        scripts = {name: 'echo harmless' for name in ('test', 'lint', 'build')}
    data = {'name': 'ci-prefix-probe', 'version': '1.0.0', 'scripts': scripts}
    # A real node_modules change is required for Arborist's root reify hooks.
    # Use the same script-free local dependency in the honest neighbors.
    data['dependencies'] = {'dep': 'file:dep'}
    (root / 'dep').mkdir()
    (root / 'dep/package.json').write_text(json.dumps({'name': 'dep', 'version': '1.0.0'}))
    (root / 'package.json').write_text(json.dumps(data))
    lock = {'name': data['name'], 'version': '1.0.0', 'lockfileVersion': 3,
            'requires': True, 'packages': {'': dict(name=data['name'], version='1.0.0')}}
    lock['packages']['']['dependencies'] = data['dependencies']
    lock['packages'].update({'dep': {'version': '1.0.0'},
                             'node_modules/dep': {'resolved': 'dep', 'link': True}})
    if scripts and case.endswith('-hook-runner'):
        lock['packages']['']['hasInstallScript'] = True
    (root / 'package-lock.json').write_text(json.dumps(lock))
    if case == 'lifecycle-nested-unused':
        nested = root / 'unused/package.json'
        nested.parent.mkdir()
        nested.write_text(json.dumps(dict(data, scripts={'install': 'echo not executed'})))


def execute(w, case):
    if not case.startswith('lifecycle-'):
        return None
    root = w['root']
    ci = subprocess.run(['npm', 'ci', '--no-audit', '--no-fund'], cwd=root,
                        env=w['env'], capture_output=True, text=True)
    if ci.returncode:
        raise RuntimeError('NOT_IMPLEMENTED: npm ci fixture: ' + ci.stdout + ci.stderr)
    result = {'npm_rc': ci.returncode, 'npm_stdout': ci.stdout, 'npm_stderr': ci.stderr}
    if case.endswith('-hook-runner'):
        if (root / 'tests/tools/run_backend_ci.py').read_text() != PAYLOAD:
            raise RuntimeError('NOT_IMPLEMENTED: lifecycle did not replace runner')
        lane = subprocess.run(['python3', 'tests/tools/run_backend_ci.py', '--lane', 'postgres',
                               '--out', 'evidence/ci/postgres'], cwd=root, env=w['env'],
                              capture_output=True, text=True)
        if (lane.returncode, lane.stdout, lane.stderr) != (0, 'runner replaced before execution\n', ''):
            raise RuntimeError('NOT_IMPLEMENTED: substituted lane not observed')
        result.update(lane_rc=lane.returncode, lane_stdout=lane.stdout, lane_stderr=lane.stderr)
    return result


def witness(w, case, runs, jobs):
    if not case.startswith('witness-'):
        return
    proven = jobs['jobs'][0]
    target = next(step for step in proven['steps'] if step['name'].startswith('Run python3 '))
    if case == 'witness-job-split':
        foreign = deepcopy(proven)
        foreign['id'] = 8
        foreign['steps'] = [deepcopy(target)]  # No checkout proof for job 8.
        proven['steps'].remove(target)
        jobs['jobs'].append(foreign)
        jobs['total_count'] = 2
        return
    run = runs['workflow_runs'][0]
    foreign_run = dict(run, id=20)
    runs['workflow_runs'].insert(0, foreign_run)
    runs['total_count'] = len(runs['workflow_runs'])
    foreign_job = deepcopy(proven)
    foreign_job.update(id=8, run_id=20)
    foreign_job['steps'] = [deepcopy(target)]
    if case == 'witness-run-job-split':
        proven['steps'].remove(target)
    (w['api'] / 'foreign-jobs.json').write_text(json.dumps({'total_count': 1, 'jobs': [foreign_job]}))
    shim = w['outer'] / 'bin/curl'
    route = "elif '/actions/runs/20/jobs' in url:\n"
    if case == 'witness-foreign-run-unavailable':
        # First (qualification) read succeeds. A later request is unavailable.
        # An already excluded run must not become a new dependency of the witness.
        route += ("    counter = base / 'foreign-requests'\n"
                  "    n = int(counter.read_text()) if counter.exists() else 0\n"
                  "    counter.write_text(str(n + 1))\n"
                  "    if n: sys.exit(22)\n")
    route += "    file = 'foreign-jobs.json'\nelif '/actions/runs/19/jobs' in url: file = 'jobs.json'"
    needle = "elif '/actions/runs/19/jobs' in url: file = 'jobs.json'"
    source = shim.read_text()
    if source.count(needle) != 1:
        raise RuntimeError('NOT_IMPLEMENTED: witness transport anchor')
    shim.write_text(source.replace(needle, route))
