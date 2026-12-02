#!/usr/bin/env python3
"""Public CLI red cells for 122/7; toy git worlds, no network/docker/product.

Expected source, run hashes, rc, effects and full RESULT are captured in memory
before invoking the subject. Model code is never imported as an oracle.
"""
import argparse
import copy
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

import jsonschema
import yaml

HERE = Path(__file__).resolve().parent
TREE = HERE.parents[2]
CANON = json.loads((HERE / 'witness_canon.json').read_text())
SCHEMA = json.loads((HERE / 'witness.schema.json').read_text())
REMOTE = 'https://github.com/toy-owner/toy-project.git'
WF = '.github/workflows/ci.yml'
SECRET = 'fixture-private-value-122-never-log'
# The source run strings below are the real backend publication and aggregate
# scalars. We do not execute those tools: they are precisely the station inputs.
PUBLISH, PUBLISH_REQUIRED, AGGREGATE, ARCH_CONTEXT = [c['run'] for c in CANON['station']]
LOCAL = 'python3 tests/tools/run_backend_ci.py --lane backend --out evidence/ci/backend'
RUNTIME = 'python3 tests/tools/run_backend_ci.py --lane runtime-r0 --out evidence/ci/runtime-r0'
# Known bytes of the fixture commands, captured before the subject runs. The
# same byte values generate the fixture script; no output/digest from the
# subject, its checkout or its model supplies the expected evidence.
OUTPUTS = {
    'output-stdout': {lane: (b'actual-output\n', b'') for lane in ('backend', 'runtime-r0')},
    'output-stderr': {lane: (b'', b'actual-error\r\n') for lane in ('backend', 'runtime-r0')},
    'output-both': {
        'backend': ('stdout: привет\n'.encode(), b'stderr:\x00\xff\r\n'),
        'runtime-r0': (b'other stdout\x00\r\n', 'other stderr: мир\n'.encode())
    }
}
# Missing-plan usage errors must not be masked by a legacy expression refusal.
# Each input runs with both absent OUT and an existing sentinel directory.
PLAN_USAGE = {
    'no-plan-all-witness-keys': ('--base', '--head', '--evidence'),
    'empty-plan-all-witness-keys': ('--witness-plan', '--base', '--head', '--evidence'),
    'no-plan-base-only': ('--base',),
    'no-plan-head-only': ('--head',),
    'no-plan-evidence-only': ('--evidence',),
    'empty-plan-only': ('--witness-plan',)
}
CASES = {
    'honest': (0, ''), 'relocated': (0, ''), 'explicit-head': (0, ''),
    **{case: (0, '') for case in OUTPUTS},
    'legacy-token': (1, 'vyrazhenie-ne-podderzhano: ${{ github.token }}'),
    'publisher-require': (0, ''), 'arch-context': (0, ''), 'api-down': (0, ''),
    'compare-truncated': (0, ''), 'variable': (0, ''), 'read-auth': (0, ''), 'pg18': (0, ''),
    'missing-job': (1, 'witness-coverage-mismatch'), 'extra-job': (1, 'witness-coverage-mismatch'),
    'missing-run': (1, 'witness-coverage-mismatch'), 'extra-run': (1, 'witness-coverage-mismatch'),
    'duplicate-run': (1, 'witness-coverage-mismatch'), 'mandatory-station': (1, 'witness-coverage-mismatch'),
    'runtime-station': (1, 'witness-coverage-mismatch'), 'all-station': (1, 'witness-coverage-mismatch'),
    'source-drift': (1, 'witness-source-mismatch'), 'run-drift': (1, 'witness-source-mismatch'),
    'head-drift': (1, 'witness-revision-mismatch'), 'base-drift': (1, 'witness-revision-mismatch'),
    'repository-drift': (1, 'witness-project-mismatch'), 'project-drift': (1, 'witness-project-mismatch'),
    'no-git': (1, 'witness-isolation-mismatch'), 'self-origin': (1, 'witness-project-mismatch'),
    'dirty': (1, 'witness-isolation-mismatch'), 'dotdot': (1, 'witness-isolation-mismatch'),
    'symlink': (1, 'witness-isolation-mismatch'), 'shared-git': (1, 'witness-isolation-mismatch'),
    'station-dotdot': (1, 'witness-isolation-mismatch'),
    'fake-execution': (1, 'witness-plan-invalid'), 'wrong-execution-sha': (1, 'witness-revision-mismatch'),
    'local-rc1': (1, 'witness-local-failure'), 'local-rc2': (1, 'witness-local-failure'),
    'station-secret': (1, 'sekrety-ne-perechisleny'), 'station-variable': (1, 'sekrety-ne-perechisleny'),
    'inline-token': (1, 'witness-plan-invalid'), 'unknown-source': (1, 'witness-plan-invalid'),
    'second-command': (1, 'witness-plan-invalid'), 'manual-needs': (1, 'witness-plan-invalid'),
    'manual-run-tag': (1, 'witness-plan-invalid'), 'unknown-expression': (1, 'witness-prerequisite-mismatch'),
    'publisher-local': (1, 'witness-coverage-mismatch'),
    'duplicate-key': (1, 'witness-plan-invalid'), 'nan': (1, 'witness-plan-invalid'),
    'trailing-json': (1, 'witness-plan-invalid'), 'variable-missing': (1, 'witness-prerequisite-mismatch'),
    'auth-writable': (1, 'witness-prerequisite-mismatch'), 'pg-wrong-version': (1, 'witness-prerequisite-mismatch'),
    'pg-foreign-head': (1, 'witness-prerequisite-mismatch'), 'source-mutates': (1, 'witness-source-mismatch'),
    **{case: (2, '--witness-plan') for case in PLAN_USAGE}
}
# Н-39 executable bindings. Each mutation removes/replaces an existing operation;
# the honest control is run before every mutation. Never count rc2 as a catch.
# A tuple binding requires a separate control and catch for EACH named input.
STABS = {
    'missing-coverage': ('missing-job', "if set(plan['jobs']) != set(doc['jobs']):\n        reject('witness-coverage-mismatch')\n    for name, job in doc['jobs'].items():", "for name, job in ((n, j) for n, j in doc['jobs'].items() if n in plan['jobs']):"),
    'missing-run-coverage': ('missing-run', "if [s['index'] for s in entries] != list(source):", 'if False:'),
    'station-any-command': ('mandatory-station', "if station != entry['stationReason']:", 'if False:'),
    'ignore-source-hash': ('source-drift', "if digest(wf.read_bytes()) != plan['workflowSha256']:", 'if False:'),
    'ignore-project': ('project-drift', "if identity.get('projectId') != plan['projectId']:", 'if False:'),
    'ignore-origin': ('self-origin', "if origins != [plan['repository']]:", 'if False:'),
    'ignore-dirty': ('dirty', "if git(root, 'status', '--porcelain', '--untracked-files=no'):", 'if False:'),
    'ignore-declarations': ('station-secret', "if any(('secret' if kind == 'secrets' else 'variable', name) not in declared", "if any(False and ('secret' if kind == 'secrets' else 'variable', name) not in declared"),
    'success-without-execution': ('honest', "proc = call(['bash', '-e', '-o', 'pipefail', '-c', command], cwd=sandbox / wd, env=child_env)", "proc = subprocess.CompletedProcess([], 0, b'', b'')"),
    'ignore-local-failure': ('local-rc1', 'if proc.returncode:\n                reject(\'witness-local-failure\')', 'if False:\n                reject(\'witness-local-failure\')'),
    'fake-gha-checkout': ('honest', "'ghaCheckout': checkouts,", "'ghaCheckout': {k: 'NOT_RUN:explicit-source-head' for k in checkouts},"),
    'missing-obligations': ('honest', "'stationObligations': expected_obligations,", "'stationObligations': [],"),
    'wrong-marker': ('honest', "print('CIPREFLIGHT_WITNESS_OK')", "print('CIPREFLIGHT_OK')"),
    'rc-zero': ('inline-token', "raise SystemExit(rc)", 'raise SystemExit(0)'),
    'fixed-output-digests': ('output-both', "'stdoutSha256': digest(proc.stdout), 'stderrSha256': digest(proc.stderr)", "'stdoutSha256': digest(b''), 'stderrSha256': digest(b'')"),
    'empty-stdout-digest': ('output-stdout', "'stdoutSha256': digest(proc.stdout)", "'stdoutSha256': digest(b'')"),
    'empty-stderr-digest': ('output-stderr', "'stderrSha256': digest(proc.stderr)", "'stderrSha256': digest(b'')"),
    'swapped-output-digests': ('output-both', "'stdoutSha256': digest(proc.stdout), 'stderrSha256': digest(proc.stderr)", "'stdoutSha256': digest(proc.stderr), 'stderrSha256': digest(proc.stdout)"),
    'rc-one': ('honest', 'return 0\n\n\nif __name__', 'return 1\n\n\nif __name__'),
    'missing-plan-falls-through': (
        tuple(PLAN_USAGE),
        'def main():\n    p = argparse.ArgumentParser()',
        "def main():\n    if '--witness-plan' not in sys.argv or not sys.argv[sys.argv.index('--witness-plan') + 1]:\n        print('CIPREFLIGHT_OK jobs=1 station=0')\n        return 0\n    p = argparse.ArgumentParser()")
}


def sha(value):
    return hashlib.sha256(value if isinstance(value, bytes) else value.encode()).hexdigest()


def run(argv, **kw):
    return subprocess.run([str(x) for x in argv], capture_output=True, text=True, timeout=30, **kw)


def git(root, *args):
    p = run(['git', '-C', root, '-c', 'user.name=fixture122', '-c', 'user.email=fixture122@local',
             '-c', 'core.hooksPath=/dev/null', '-c', 'commit.gpgsign=false', *args])
    if p.returncode:
        raise RuntimeError(p.stderr)
    return p.stdout.strip()


def put(root, path, text):
    p = root / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text)
    return p


def commit(root):
    git(root, 'add', '-A')
    git(root, 'commit', '-qm', 'fixture122')
    return git(root, 'rev-parse', 'HEAD')


def world(base, case):
    root = base / ('relocated-safe-copy' if case == 'relocated' else 'project')
    root.mkdir()
    git(root, 'init', '-q')
    git(root, 'remote', 'add', 'origin', REMOTE)
    put(root, '.harness/harness.project.json', json.dumps({'schemaVersion':1,'projectId':'toy-project'}))
    put(root, 'seed', 'base\n')
    revision_base = commit(root)
    put(root, 'harness.project.json', json.dumps({
        'schemaVersion':1,'repoId':'toy-project','language':'typescript',
        'projectLayer':{'version':'1','profilePath':'registry/project.json'},
        'git':{'canonicalRemote':REMOTE}}))
    put(root, 'registry/project.json', json.dumps({
        'schemaVersion':1,'version':'1','projectId':'toy-project',
        'workspaceId':'toy-workspace','defaults':{}}))
    git(root, 'update-ref', 'refs/remotes/origin/main', revision_base)
    env = {'BASE':'${{ github.event.pull_request.base.sha || github.event.before }}',
           'HEAD':'${{ github.event.pull_request.head.sha || github.sha }}'}
    checkout = {'uses':'actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1'}
    if case == 'explicit-head':
        checkout['with'] = {'ref':'${{ github.event.pull_request.head.sha }}'}
    publish = {'env':{'CI_RUN_TAG':'${{ github.run_id }}-${{ github.run_attempt }}'},
               'if':'always()', 'run':PUBLISH_REQUIRED if case == 'publisher-require' else PUBLISH}
    doc = {'name':'ci','on':['pull_request'],'jobs': {
        'backend':{'runs-on':'fixture', 'env':env, 'steps':[checkout,
            {'run':LOCAL}, publish]},
        'runtime-r0':{'runs-on':'fixture','env':env,'steps':[checkout, {'run':RUNTIME}]},
        'required':{'needs':['backend'],'if':'always()','runs-on':'fixture','steps':[
            {'env':{'RESULTS':'${{ toJSON(needs) }}','HARNESS_ONLY':'${{ needs.scope.outputs.harness_only }}'},'run':AGGREGATE}]}}}
    if case == 'all-station':
        doc['jobs']['backend']['steps'][1]['run'] = PUBLISH
        doc['jobs']['runtime-r0']['steps'][1]['run'] = PUBLISH
    if case == 'arch-context':
        doc['jobs']['backend']['steps'].insert(1, {'run':ARCH_CONTEXT})
    if case in ('variable','variable-missing'):
        env['APPROVAL'] = '${{ vars.ARCH_BASELINE_DIGEST }}'
    if case in ('read-auth','auth-writable','legacy-token'):
        if case == 'legacy-token':
            env.clear()
        env['GH_TOKEN'] = '${{ github.token }}'
    if case in ('pg18','pg-wrong-version','pg-foreign-head'):
        env['DB_URL'] = 'postgres://fixture-original'
    if case == 'unknown-expression':
        env['UNKNOWN'] = '${{ matrix.fake }}'
    if case in ('station-secret','station-variable'):
        publish['env']['HIDDEN'] = '${{ secrets.UNDECLARED }}' if case == 'station-secret' else '${{ vars.UNDECLARED }}'
    if case in ('local-rc1','local-rc2'):
        doc['jobs']['backend']['steps'][1]['run'] += '; exit ' + case[-1]
    if case == 'source-mutates':
        doc['jobs']['backend']['steps'][1]['run'] += '; printf "# drift\\n" >> .github/workflows/ci.yml'
    if case == 'dotdot':
        doc['jobs']['backend']['steps'][1]['working-directory'] = '..'
    if case == 'station-dotdot':
        publish['working-directory'] = '..'
    if case == 'symlink':
        (root / 'escape').symlink_to(base, target_is_directory=True)
    put(root, WF, yaml.safe_dump(doc, sort_keys=False))
    # Actual subprocess effects, not an echo marker: git identity and typed values
    # are required. This toy is NOT a model of backend lane/scope correctness.
    put(root, 'tests/tools/run_backend_ci.py', '''import json, os, pathlib, subprocess, sys
lane = sys.argv[sys.argv.index('--lane')+1]
head = subprocess.check_output(['git','rev-parse','HEAD'], text=True).strip()
assert pathlib.Path('.git').is_dir()
assert os.environ['HEAD'] == head
assert os.environ['BASE'] != head
assert pathlib.Path(os.environ['GITHUB_WORKSPACE']).resolve() == pathlib.Path.cwd()
assert os.environ['GITHUB_REPOSITORY'] == 'toy-owner/toy-project'
assert pathlib.Path(os.environ['RUNNER_TEMP']).is_dir()
assert pathlib.Path(os.environ['GITHUB_OUTPUT']).is_file()
if lane == 'backend':
    compare = subprocess.run(['gh','api','compare'],capture_output=True)
    pathlib.Path('scope-provider-rc').write_text(str(compare.returncode))
for key in ('APPROVAL','GH_TOKEN','DB_URL'):
    if key in os.environ: assert os.environ[key]
pathlib.Path('proof-'+lane).write_text(json.dumps([lane, os.environ['BASE'], head]))
pathlib.Path(os.environ['GITHUB_OUTPUT']).write_text('harness_only=false\\n')
''' + '\nstreams = ' + repr(OUTPUTS.get(case, {})) + '''
stdout, stderr = streams.get(lane, (b'', b''))
sys.stdout.buffer.write(stdout)
sys.stderr.buffer.write(stderr)
''')
    head = commit(root)
    jobs = {}
    for name, job in doc['jobs'].items():
        entries = []
        for i, step in enumerate(job['steps']):
            if 'run' not in step:
                continue
            station = next((s['reason'] for s in CANON['station'] if s['run'] == step['run']), None)
            bindings = {} if station else {'BASE':{'source':'base'}, 'HEAD':{'source':'head'}}
            if not station:
                if 'APPROVAL' in env:
                    bindings['APPROVAL'] = {'source':'repository-variable','name':'ARCH_BASELINE_DIGEST'}
                if 'GH_TOKEN' in env:
                    bindings['GH_TOKEN'] = {'source':'gh-read-auth'}
                if 'DB_URL' in env:
                    bindings['DB_URL'] = {'source':'disposable-pg18','name':'CI122_DISPOSABLE_DB'}
            entry = {'index':i, 'runSha256':sha(step['run']), 'execution':'station' if station else 'local-command','bindings':bindings}
            if station:
                entry['stationReason'] = station
            entries.append(entry)
        jobs[name] = entries
    plan = {'schemaVersion':1,'kind':'command-witness','projectId':'toy-project','repository':REMOTE,
            'workflow':WF,'workflowSha256':sha((root/WF).read_bytes()),'base':revision_base,'sourceHead':head,
            'executionCheckout':{'kind':'local-source-head','sha':head},'jobs':jobs}
    first = jobs['backend'][0]
    if case == 'missing-job': del jobs['runtime-r0']
    if case == 'extra-job': jobs['surprise'] = []
    if case == 'missing-run': jobs['backend'].pop(0)
    if case == 'extra-run': jobs['backend'].append(dict(first, index=999))
    if case == 'duplicate-run': jobs['backend'].insert(0, copy.deepcopy(first))
    if case in ('mandatory-station','runtime-station','all-station'):
        target = jobs['runtime-r0'][0] if case == 'runtime-station' else first
        target.update(execution='station',stationReason='runner-artifacts',bindings={})
        if case == 'all-station':
            jobs['runtime-r0'][0].update(execution='station',stationReason='runner-artifacts',bindings={})
    if case == 'publisher-local':
        jobs['backend'][-1].update(execution='local-command')
        del jobs['backend'][-1]['stationReason']
    if case == 'source-drift': plan['workflowSha256'] = '0'*64
    if case == 'run-drift': first['runSha256'] = '0'*64
    if case == 'head-drift': plan['sourceHead'] = revision_base
    if case == 'base-drift': plan['base'] = head
    if case == 'repository-drift': plan['repository'] = 'https://github.com/foreign/project.git'
    if case == 'project-drift': plan['projectId'] = 'foreign-project'
    if case == 'fake-execution': plan['executionCheckout']['kind'] = 'gha-pr-merge'
    if case == 'wrong-execution-sha': plan['executionCheckout']['sha'] = revision_base
    if case == 'inline-token': first['bindings']['GH_TOKEN'] = {'source':'gh-read-auth','value':SECRET}
    if case == 'unknown-source': first['bindings']['GH_TOKEN'] = {'source':'inline-env'}
    if case == 'second-command': first['run'] = 'echo '+SECRET
    if case == 'manual-needs': plan['needs'] = {'backend':'success'}
    if case == 'manual-run-tag': plan['run_tag'] = '123-1'
    if case == 'no-git': shutil.rmtree(root/'.git')
    if case == 'self-origin': git(root,'remote','set-url','origin',str(root))
    if case == 'dirty': put(root, 'seed', 'dirty\n')
    if case == 'shared-git':
        saved = base/'shared.git'
        shutil.move(root/'.git',saved)
        put(root,'.git','gitdir: '+str(saved)+'\n')
    raw = json.dumps(plan)
    if case == 'duplicate-key': raw = raw[:-1] + ',"kind":"command-witness"}'
    if case == 'nan': raw = raw.replace('"schemaVersion": 1', '"schemaVersion": NaN')
    if case == 'trailing-json': raw += '{}'
    plan_path = put(base,'plan.json',raw)
    contract = put(base,'contract.md','ПРЕДПОСЫЛКИ:\n- variable ARCH_BASELINE_DIGEST\n\n')
    bin_dir = base/'bin'
    put(base,'bin/gh', '#!/usr/bin/env python3\nimport json,sys\na=sys.argv[1:]\n'
        + ('sys.exit(3)\n' if case in ('api-down','variable-missing') else '')
        + 'if a[:2]==["variable","get"]: print("approval-digest")\n'
        + 'elif a[:2]==["auth","token"]: print('+repr(SECRET)+')\n'
        + ('elif a==["api","compare"]: print(json.dumps({"files":[],"total_files":1}))\n' if case=='compare-truncated' else '')
        + 'elif a[0]=="api": print(json.dumps({"push":'+str(case=='auth-writable')+',"admin":False,"maintain":False}))\n'
        + 'else: sys.exit(4)\n')
    put(base,'bin/psql','#!/usr/bin/env bash\nprintf "%s\\n" '+('17' if case=='pg-wrong-version' else '18')+'\n')
    for binary in bin_dir.iterdir(): binary.chmod(0o755)
    child_env = dict(os.environ, PATH=str(bin_dir)+':'+os.environ['PATH'], PYTHONDONTWRITEBYTECODE='1')
    child_env['CI122_MODEL_TOOLS'] = str(TREE/'scripts')
    child_env['CI122_DISPOSABLE_DB'] = json.dumps({'disposable':True,'ownerHead':revision_base if case=='pg-foreign-head' else head,
        'libpq':{'PGPASSWORD':SECRET,'PGHOST':'127.0.0.1','PGPORT':'15432','PGUSER':'fixture','PGDATABASE':'fixture'}})
    return root, plan_path, contract, plan, doc, child_env, revision_base, head


def model_source(base, mutant):
    source = HERE/'witness_model.py'
    if mutant:
        _, old, new = STABS[mutant]
        text = source.read_text()
        if text.count(old) != 1:
            raise RuntimeError('ORACLE_TAMPERED '+mutant)
        source = put(base, 'witness-mutant.py', text.replace(old, new))
        for filename in ('witness_canon.json', 'witness.schema.json'):
            shutil.copyfile(HERE/filename, base/filename)
    return source


def observe_plan_usage(repo, case, model, mutant):
    parent = Path('/tmp/dev-harness-verify/ci122')
    parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='witness-usage-', dir=parent) as tmp:
        base = Path(tmp)
        root = base/'project'
        root.mkdir()
        git(root, 'init', '-q')
        # A valid old-G2 workflow: falling through really succeeds, rather than
        # failing on unrelated typed expressions or fixture command prerequisites.
        put(root, WF, 'name: ci\non: [push]\njobs:\n  local:\n    runs-on: ubuntu-latest\n    steps:\n      - run: "true"\n')
        commit(root)
        source = model_source(base, mutant)
        out = base/'result'
        values = {'--witness-plan': '', '--base': '0'*40,
                  '--head': '1'*40, '--evidence': out}
        cmd = (['python3', source] if model or mutant else ['bash', repo/'scripts/ci_preflight.sh'])
        cmd += ['--repo', root, '--workflow', WF]
        for key in PLAN_USAGE[case]:
            cmd += [key, values[key]]
        errors, outputs, statuses = [], [], []
        source_before = (root/WF).read_bytes()
        refs_before = git(root, 'show-ref')
        for existing in (False, True):
            state = 'existing-out' if existing else 'absent-out'
            if existing:
                put(out, 'sentinel', 'caller-owned evidence\n')
            before = {p.relative_to(out): p.read_bytes() for p in out.rglob('*') if p.is_file()}
            p = run(cmd, env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1'))
            statuses.append(p.returncode)
            outputs.append(state+': '+p.stdout+p.stderr)
            want, reason = CASES[case]
            failures = []
            if p.returncode != want:
                failures.append('rc=%d want=%d' % (p.returncode, want))
            if 'CIPREFLIGHT_OK' in p.stdout or 'CIPREFLIGHT_WITNESS_OK' in p.stdout:
                failures.append('usage-produced-success-marker')
            if reason not in p.stdout+p.stderr:
                failures.append('missing-plan-diagnostic')
            after = {p.relative_to(out): p.read_bytes() for p in out.rglob('*') if p.is_file()}
            if out.exists() != existing or before != after:
                failures.append('usage-touched-evidence')
            if (root/WF).read_bytes() != source_before or git(root, 'show-ref') != refs_before:
                failures.append('source-mutated')
            errors += [state+':'+failure for failure in failures]
        # Any rc2 mutant observation is an invalid catch, as in the other cells.
        status = 2 if 2 in statuses else statuses[0]
        return not errors, status, errors, '\n'.join(outputs)


def stab_cases(binding):
    return (binding,) if isinstance(binding, str) else binding


def observe(repo, case, model=False, mutant=None):
    if case in PLAN_USAGE:
        return observe_plan_usage(repo, case, model, mutant)
    parent = Path('/tmp/dev-harness-verify/ci122')
    parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='witness-',dir=parent) as tmp:
        base = Path(tmp)
        root, plan_file, contract, plan, doc, env, rev_base, head = world(base,case)
        source_before = {p.relative_to(root):p.read_bytes() for p in root.rglob('*') if p.is_file() and '.git' not in p.relative_to(root).parts}
        git_before = git(root, 'show-ref') if (root/'.git').exists() else None
        out = base/'result'
        expected_steps = []
        expected_evidence = {}
        for job, node in doc['jobs'].items():
            for i, step in enumerate(node['steps']):
                if 'run' not in step: continue
                station = step['run'] in (PUBLISH,PUBLISH_REQUIRED,AGGREGATE,ARCH_CONTEXT)
                expected_steps.append((job,i,sha(step['run']),'not_run_station' if station else 'executed'))
                if not station:
                    stdout, stderr = OUTPUTS.get(case, {}).get(job, (b'', b''))
                    expected_evidence[job, i] = {
                        'rc': 0, 'stdoutSha256': sha(stdout), 'stderrSha256': sha(stderr)}
        # Independent fixture paths; not derived using model.obligations().
        pointers = ['/name','/on']
        for name,node in doc['jobs'].items():
            pointers += ['/jobs/'+name+'/'+k for k in node if k!='steps']
            for i,step in enumerate(node['steps']):
                pointers += ['/jobs/'+name+'/steps/'+str(i)+'/'+k for k in step if k!='run']
        source = model_source(base, mutant)
        if case == 'legacy-token':
            legacy = HERE/'model/ci_preflight.sh' if model else repo/'scripts/ci_preflight.sh'
            cmd = ['bash',legacy,'--repo',root,'--workflow',WF,'--job','backend']
        else:
            cmd = (['python3',source] if model or mutant else ['bash',repo/'scripts/ci_preflight.sh'])
            cmd += ['--repo',root,'--workflow',WF,'--witness-plan',plan_file,
                    '--base',rev_base,'--head',head,'--evidence',out,'--contract',contract]
        p = run(cmd, env=env)
        output = p.stdout+p.stderr
        want, reason = CASES[case]
        errors = []
        if p.returncode != want: errors.append('rc=%d want=%d'%(p.returncode,want))
        allowed = ['CIPREFLIGHT_WITNESS_OK'] if want == 0 else ['preflight ОТКАЗ: '+reason]
        if output.splitlines() != allowed: errors.append('outside-output-allowlist')
        for path,data in source_before.items():
            if not (root/path).is_file() or (root/path).read_bytes()!=data: errors.append('source-mutated'); break
        if git_before is not None and git(root, 'show-ref') != git_before:
            errors.append('source-refs-mutated')
        if want == 0:
            try:
                result = json.loads((out/'result.json').read_text())
                jsonschema.Draft202012Validator({'$defs':SCHEMA['$defs'],'$ref':'#/$defs/result'}).validate(result)
                actual = [(s['job'],s['index'],s['runSha256'],s['status']) for s in result['steps']]
                if actual != expected_steps: errors.append('result-step-coverage')
                if result['localExecuted'] != 2: errors.append('local-count')
                if (result['repository'],result['projectId'],result['workflowSha256'],result['base'],result['sourceHead'],result['executionCheckout']) != (REMOTE,'toy-project',plan['workflowSha256'],rev_base,head,{'kind':'local-source-head','sha':head}): errors.append('result-identity')
                expected_checkout = {'backend':'NOT_RUN:explicit-source-head' if case=='explicit-head' else 'NOT_RUN:pr-default-merge',
                    'runtime-r0':'NOT_RUN:explicit-source-head' if case=='explicit-head' else 'NOT_RUN:pr-default-merge','required':'NOT_RUN:no-checkout'}
                if result['ghaCheckout'] != expected_checkout: errors.append('gha-checkout-conflated')
                if [s['path'] for s in result['stationObligations']] != pointers: errors.append('station-obligations')
                # Validate every obligation's original value against captured doc.
                for obligation in result['stationObligations']:
                    value = doc
                    for key in obligation['path'].split('/')[1:]:
                        value = value[int(key)] if isinstance(value,list) else value[key]
                    if obligation['sourceSha256'] != sha(json.dumps(value,sort_keys=True,ensure_ascii=False,separators=(',',':'))): errors.append('obligation-hash')
                if result['notAuthority'] != ['CI_SUCCESS','required','freeze','merge','done']: errors.append('authority')
                for lane in ('backend','runtime-r0'):
                    if json.loads((out/'checkout'/('proof-'+lane)).read_text()) != [lane,rev_base,head]: errors.append('not-executed')
                if (out/'gha-output').read_text() != 'harness_only=false\n': errors.append('fabricated-scope')
                if (out/'checkout/scope-provider-rc').read_text() != ('3' if case=='api-down' else '0'): errors.append('scope-provider-not-called')
                for step in result['steps']:
                    if step['status']=='executed':
                        evidence = out/step['evidencePath']
                        if not evidence.resolve().is_relative_to(out.resolve()): errors.append('evidence-escape')
                        if json.loads(evidence.read_text()) != expected_evidence[step['job'], step['index']]:
                            errors.append('execution-evidence:%s:%d' % (step['job'], step['index']))
                    elif step['rc'] is not None or step['evidencePath'] is not None: errors.append('fabricated-station')
                if any(SECRET in x.read_text(errors='replace') for x in out.glob('*.json')): errors.append('secret-leak')
            except (OSError,ValueError,KeyError,TypeError,jsonschema.ValidationError): errors.append('invalid-result-or-effects')
        elif (out/'result.json').exists():
            errors.append('refusal-produced-success-result')
        if want and case not in ('local-rc1','local-rc2','source-mutates') and out.exists():
            errors.append('refusal-not-before-execution')
        return not errors, p.returncode, errors, output


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--repo',type=Path,default=TREE)
    parser.add_argument('--model',action='store_true')
    parser.add_argument('--case',choices=CASES)
    parser.add_argument('--stabs',action='store_true')
    parser.add_argument('--census',action='store_true')
    parser.add_argument('--mutant', choices=STABS)
    args=parser.parse_args()
    if args.census:
        print('WITNESS122 CASES=%d STABS=%d'%(len(CASES),len(STABS)))
        return 0
    if args.stabs:
        caught=0
        for mutant,(binding,_,_) in STABS.items():
            catches = []
            for case in stab_cases(binding):
                control=observe(args.repo,case,model=True)
                if not control[0]:
                    print('WITNESS122 INVALID_CONTROL '+mutant+' '+repr(control[2:]))
                    return 2
                observation=observe(args.repo,case,model=True,mutant=mutant)
                ok=not observation[0] and observation[1] != 2
                print('WITNESS122 STAB %s case=%s caught=%s errors=%s'%(mutant,case,ok,observation[2]))
                catches.append(ok)
            caught+=bool(catches) and all(catches)
        print('WITNESS122 STABS=%d CAUGHT=%d'%(len(STABS),caught))
        return int(caught!=len(STABS))
    cases=([args.case] if args.case else list(stab_cases(STABS[args.mutant][0]))
           if args.mutant else list(CASES))
    green=0
    for case in cases:
        ok,rc,errors,output=observe(args.repo,case,args.model,mutant=args.mutant)
        green+=ok
        print('WITNESS122 %s subject_rc=%d %s %s'%(case,rc,'GREEN' if ok else 'RED',','.join(errors)))
        if not ok: print('WITNESS122 OUTPUT '+repr(output))
    print('WITNESS122 TOTAL=%d GREEN=%d RED=%d'%(len(cases),green,len(cases)-green))
    return int(green!=len(cases))


if __name__=='__main__':
    try:
        raise SystemExit(main())
    except (RuntimeError,subprocess.TimeoutExpired) as exc:
        print('WITNESS122 UNMEASURABLE '+str(exc),file=sys.stderr)
        raise SystemExit(2)
