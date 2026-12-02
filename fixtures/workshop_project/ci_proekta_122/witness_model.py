#!/usr/bin/env python3
"""122/7 executable interface model; production implementation belongs in ci_preflight.sh.

No expression evaluator or shell parser: exact source scalars + closed typed env.
The canon and JSON Schema are shared format data, never expected test outcomes.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys

from urllib.parse import quote
try:
    import jsonschema
    import yaml
except ImportError:
    print('preflight ОТКАЗ: witness-tool-unavailable', file=sys.stderr)
    raise SystemExit(2)

HERE = Path(__file__).resolve().parent
SCHEMA = json.loads((HERE / 'witness.schema.json').read_text())
CANON = json.loads((HERE / 'witness_canon.json').read_text())


def digest(value):
    return hashlib.sha256(value if isinstance(value, bytes) else value.encode()).hexdigest()


def reject(reason, rc=1):
    print('preflight ОТКАЗ: ' + reason, file=sys.stderr)
    raise SystemExit(rc)


def strict_json(text):
    def pairs(items):
        result = {}
        for key, value in items:
            if key in result:
                raise ValueError('duplicate key')
            result[key] = value
        return result
    return json.loads(text, object_pairs_hook=pairs,
                      parse_constant=lambda _: (_ for _ in ()).throw(ValueError('constant')))


def call(argv, **kw):
    return subprocess.run([str(x) for x in argv], capture_output=True, **kw)


def git(root, *args):
    p = call(['git', '-C', root, *args])
    if p.returncode:
        reject('witness-revision-mismatch')
    return p.stdout.decode().strip()


def inside(root, path):
    return path == root or root in path.parents


def inherited_env(doc, job, step):
    result = {}
    for node in (doc, job, step):
        values = node.get('env', {})
        if not isinstance(values, dict):
            reject('witness-source-mismatch')
        result.update(values)
    return result


def obligations(doc):
    """Complete nonexecuted YAML surfaces, including preparation uses/services/if.

    JSON Pointer escaping avoids delimiter/data reuse; values stay hash-only.
    Env/defaults are described as local bindings, not executed GHA evaluation.
    """
    out = []
    def add(parts, value):
        path = '/' + '/'.join(str(x).replace('~', '~0').replace('/', '~1') for x in parts)
        out.append({'path': path, 'sourceSha256': digest(json.dumps(value, sort_keys=True,
                    ensure_ascii=False, separators=(',', ':'))), 'status': 'NOT_RUN'})
    for key, value in doc.items():
        if key != 'jobs':
            add([key], value)
    for name, job in doc['jobs'].items():
        for key, value in job.items():
            if key != 'steps':
                add(['jobs', name, key], value)
        for index, step in enumerate(job.get('steps', [])):
            for key, value in step.items():
                if key != 'run':
                    add(['jobs', name, 'steps', index, key], value)
    return out


def nonempty_plan_path(value):
    if not value:
        raise argparse.ArgumentTypeError('expected a nonempty value')
    return Path(value)


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--repo', required=True, type=Path)
    p.add_argument('--workflow', default='.github/workflows/ci.yml')
    p.add_argument('--witness-plan', required=True, type=nonempty_plan_path)
    p.add_argument('--base', required=True)
    p.add_argument('--head', required=True)
    p.add_argument('--evidence', required=True, type=Path)
    p.add_argument('--contract', type=Path)
    args = p.parse_args()
    try:
        plan = strict_json(args.witness_plan.read_text())
        jsonschema.Draft202012Validator(SCHEMA).validate(plan)
    except (OSError, ValueError, jsonschema.ValidationError):
        reject('witness-plan-invalid')
    root = args.repo.resolve()
    if not (root / '.git').is_dir() or (root / '.git').is_symlink():
        reject('witness-isolation-mismatch')
    common = Path(git(root, 'rev-parse', '--path-format=absolute', '--git-common-dir')).resolve()
    if common != root / '.git' or (common / 'objects/info/alternates').exists():
        reject('witness-isolation-mismatch')
    if git(root, 'status', '--porcelain', '--untracked-files=no'):
        reject('witness-isolation-mismatch')
    origins = git(root, 'config', '--get-all', 'remote.origin.url').splitlines()
    if origins != [plan['repository']]:
        reject('witness-project-mismatch')
    tools = Path(os.environ.get('CI122_MODEL_TOOLS', str(HERE.parents[2] / 'scripts')))
    resolved = call(['bash', tools / 'profile_resolver.sh', '--repo', root],
                    env=dict(os.environ, HARNESS_PROJECT_LAYER_ROOT=str(root)))
    try:
        profile = strict_json(resolved.stdout)
        identity = {'projectId': profile['projectId']['value']}
        if resolved.returncode or profile['git']['value']['canonicalRemote'] != plan['repository']:
            reject('witness-project-mismatch')
    except (KeyError, TypeError, ValueError):
        reject('witness-project-mismatch')
    if identity.get('projectId') != plan['projectId']:
        reject('witness-project-mismatch')
    if (plan['sourceHead'] != args.head or plan['base'] != args.base or
            git(root, 'rev-parse', 'HEAD') != args.head or
            git(root, 'rev-parse', 'refs/remotes/origin/main') != args.base or
            plan['executionCheckout'] != {'kind': 'local-source-head', 'sha': args.head}):
        reject('witness-revision-mismatch')
    git(root, 'cat-file', '-e', args.base + '^{commit}')
    if '..' in Path(args.workflow).parts or args.workflow != plan['workflow']:
        reject('witness-isolation-mismatch')
    wf = (root / args.workflow).resolve()
    if not inside(root, wf):
        reject('witness-isolation-mismatch')
    for file in root.rglob('*'):
        if '.git' not in file.relative_to(root).parts and file.is_symlink() and not inside(root, file.resolve()):
            reject('witness-isolation-mismatch')
    try:
        text = wf.read_text()
        if digest(wf.read_bytes()) != plan['workflowSha256']:
            reject('witness-source-mismatch')
        doc = yaml.load(text, Loader=yaml.BaseLoader)
        if not isinstance(doc, dict) or not isinstance(doc.get('jobs'), dict) or not doc['jobs']:
            reject('witness-source-mismatch')
        for job in doc['jobs'].values():
            if (not isinstance(job, dict) or not isinstance(job.get('steps', []), list)
                    or any(not isinstance(step, dict) for step in job.get('steps', []))):
                reject('witness-source-mismatch')
    except (OSError, yaml.YAMLError):
        reject('witness-source-mismatch')
    if args.contract:
        try:
            declaration = args.contract.read_text().split('ПРЕДПОСЫЛКИ:\n', 1)[1].split('\n\n', 1)[0]
        except (OSError, IndexError):
            reject('predposylki-otsutstvuyut')
        declared = set(re.findall(r'^- (secret|variable) ([A-Z][A-Z0-9_]*)$', declaration, re.M))
        if any(('secret' if kind == 'secrets' else 'variable', name) not in declared
               for kind, name in re.findall(r'\b(secrets|vars)\.([A-Z][A-Z0-9_]*)\b', text)):
            reject('sekrety-ne-perechisleny')
    out = args.evidence.absolute()
    if out.exists() or out.is_symlink() or '..' in out.parts or inside(root, out.resolve()) or any(x.is_symlink() for x in out.parents):
        reject('witness-isolation-mismatch')
    sandbox = out / 'checkout'
    # Capture every expectation and source command before the first subprocess.
    pending = []
    checkouts = {}
    if set(plan['jobs']) != set(doc['jobs']):
        reject('witness-coverage-mismatch')
    for name, job in doc['jobs'].items():
        steps = job.get('steps', [])
        source = {i: s for i, s in enumerate(steps) if 'run' in s}
        entries = plan['jobs'][name]
        if [s['index'] for s in entries] != list(source):
            reject('witness-coverage-mismatch')
        checkout = [s for s in steps if str(s.get('uses', '')).startswith('actions/checkout@')
                    and not s.get('with', {}).get('repository')]
        ref = checkout[0].get('with', {}).get('ref') if checkout else None
        checkouts[name] = ('NOT_RUN:no-checkout' if not checkout else
                           'NOT_RUN:pr-default-merge' if ref is None else
                           'NOT_RUN:explicit-source-head' if ref == '${{ github.event.pull_request.head.sha }}'
                           else 'NOT_RUN:other-ref')
        for entry in entries:
            step = source[entry['index']]
            command = step['run']
            if not isinstance(command, str) or digest(command) != entry['runSha256']:
                reject('witness-source-mismatch')
            wd = '.'
            for node in (doc, job):
                wd = node.get('defaults', {}).get('run', {}).get('working-directory', wd)
            wd = step.get('working-directory', wd)
            if not isinstance(wd, str):
                reject('witness-isolation-mismatch')
            if wd == '${{ github.workspace }}':
                wd = '.'
            resolved = (root / wd).resolve()
            if not inside(root, resolved) or not resolved.is_dir():
                reject('witness-isolation-mismatch')
            station = next((c['reason'] for c in CANON['station'] if c['run'] == command), None)
            if entry['execution'] == 'station':
                if station != entry['stationReason']:
                    reject('witness-coverage-mismatch')
                pending.append((name, entry, command, None, None))
                continue
            shell = 'bash'
            for node in (doc, job):
                shell = node.get('defaults', {}).get('run', {}).get('shell', shell)
            if step.get('shell', shell) != 'bash':
                reject('witness-source-mismatch')
            if station or '${{' in command:
                reject('witness-coverage-mismatch')
            env = inherited_env(doc, job, step)
            bindings = entry['bindings']
            if set(bindings) - (set(env) | set(CANON['ambient'])):
                reject('witness-plan-invalid')
            for key, value in env.items():
                if not isinstance(value, str):
                    reject('witness-source-mismatch')
                binding = bindings.get(key)
                if '${{' in value:
                    expected = CANON['expressions'].get(value)
                    variable = re.fullmatch(r'\$\{\{ vars\.([A-Z][A-Z0-9_]*) \}\}', value)
                    if variable:
                        expected = 'repository-variable'
                    if binding is None or binding['source'] != expected or (variable and binding.get('name') != variable[1]):
                        reject('witness-prerequisite-mismatch')
                elif binding and binding['source'] != 'disposable-pg18':
                    reject('witness-prerequisite-mismatch')
            for key in CANON['ambient']:
                if key in bindings and bindings[key] != {'source': CANON['ambient'][key]}:
                    reject('witness-prerequisite-mismatch')
            pending.append((name, entry, command, env, resolved.relative_to(root)))
    if not any(env is not None for _, _, _, env, _ in pending):
        reject('witness-coverage-mismatch')
    # Resolve external sources once, fail before commands; never put values in argv/logs.
    values = {'base': args.base, 'head': args.head,
              'repository': plan['repository'].removeprefix('https://github.com/').removesuffix('.git'),
              'workspace': str(sandbox), 'scratch': str(out / 'scratch'), 'output': str(out / 'gha-output')}
    external = {}
    for _, entry, _, env, _ in pending:
        if env is None:
            continue
        for binding in entry['bindings'].values():
            key = (binding['source'], binding.get('name'))
            if key in external or key[0] in values:
                continue
            if key[0] == 'repository-variable':
                proc = call(['gh', 'variable', 'get', key[1], '-R', plan['repository']])
            elif key[0] == 'gh-read-auth':
                permissions = call(['gh', 'api', 'repos/' + values['repository'], '--jq', '.permissions'])
                try:
                    rights = strict_json(permissions.stdout)
                    if permissions.returncode or any(rights.get(k) for k in ('push', 'admin', 'maintain')):
                        reject('witness-prerequisite-mismatch')
                except ValueError:
                    reject('witness-prerequisite-mismatch')
                proc = call(['gh', 'auth', 'token'])
            else:
                # Existing caller-owned disposable DB: descriptor is inherited, not inline PLAN.
                # libpq reads PG* from env, so the credential never becomes an argv value.
                raw = os.environ.get(key[1], '')
                try:
                    db = strict_json(raw)
                    jsonschema.Draft202012Validator({
                        '$defs': SCHEMA['$defs'], '$ref': '#/$defs/pgDescriptor'}).validate(db)
                    if db['ownerHead'] != args.head or db['disposable'] is not True:
                        reject('witness-prerequisite-mismatch')
                    probe_env = dict(os.environ, **db['libpq'])
                    proc = call(['psql', '-XAtqc', "SELECT current_setting('server_version_num')::int / 10000"], env=probe_env)
                    if proc.returncode or proc.stdout.strip() != b'18':
                        reject('witness-prerequisite-mismatch')
                    pg = db['libpq']
                    external[key] = 'postgresql://%s:%s@%s:%s/%s' % (
                        quote(pg['PGUSER'], safe=''), quote(pg['PGPASSWORD'], safe=''),
                        pg['PGHOST'], pg['PGPORT'], quote(pg['PGDATABASE'], safe=''))
                    continue
                except (KeyError, TypeError, ValueError, jsonschema.ValidationError):
                    reject('witness-prerequisite-mismatch')
            if proc.returncode or not proc.stdout.strip():
                reject('witness-prerequisite-mismatch')
            external[key] = proc.stdout.decode().strip()
    expected_obligations = obligations(doc)
    out.mkdir(parents=True)
    (out / 'scratch').mkdir()
    (out / 'gha-output').touch()
    shutil.copytree(root, sandbox, symlinks=True)
    results = []
    for number, (name, entry, command, env, wd) in enumerate(pending):
        result = {'job': name, 'index': entry['index'], 'runSha256': entry['runSha256'],
                  'status': 'not_run_station', 'rc': None, 'evidencePath': None}
        if env is not None:
            child_env = {key: os.environ[key] for key in ('PATH', 'HOME', 'LANG') if key in os.environ}
            child_env.update(env)
            for key, source in CANON['ambient'].items():
                child_env[key] = values[source]
            for key, binding in entry['bindings'].items():
                source = binding['source']
                child_env[key] = values[source] if source in values else external[(source, binding.get('name'))]
            proc = call(['bash', '-e', '-o', 'pipefail', '-c', command], cwd=sandbox / wd, env=child_env)
            if proc.returncode:
                reject('witness-local-failure')
            if digest((sandbox / args.workflow).read_bytes()) != plan['workflowSha256'] or git(sandbox, 'rev-parse', 'HEAD') != args.head:
                reject('witness-source-mismatch')
            evidence = 'step-%d.json' % number
            (out / evidence).write_text(json.dumps({'rc': proc.returncode,
                'stdoutSha256': digest(proc.stdout), 'stderrSha256': digest(proc.stderr)}))
            result.update(status='executed', rc=0, evidencePath=evidence)
        results.append(result)
    result = {'schemaVersion': 1, 'kind': 'command-witness-result', 'projectId': plan['projectId'],
              'repository': plan['repository'], 'workflowSha256': plan['workflowSha256'],
              'base': args.base, 'sourceHead': args.head, 'executionCheckout': plan['executionCheckout'],
              'ghaCheckout': checkouts, 'steps': results, 'localExecuted': sum(s['status'] == 'executed' for s in results),
              'stationObligations': expected_obligations, 'notAuthority': CANON['notAuthority']}
    jsonschema.Draft202012Validator({'$defs': SCHEMA['$defs'], '$ref': '#/$defs/result'}).validate(result)
    (out / 'result.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    print('CIPREFLIGHT_WITNESS_OK')
    return 0


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except FileNotFoundError:
        reject('witness-tool-unavailable', 2)
