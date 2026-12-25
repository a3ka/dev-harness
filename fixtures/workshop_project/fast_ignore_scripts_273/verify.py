#!/usr/bin/env python3
"""273: real npm and lane, both unchanged public done CLIs, isolated Git worlds."""
import argparse
import ast
from contextlib import contextmanager
from copy import deepcopy
import importlib.util
import json
import os
from pathlib import Path
import shlex
import subprocess
import sys
import time

import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
FAMILY = HERE.parent / 'fast_done_reviewer_259'
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(FAMILY))
import catalog
import canon
import trusted
import world
from adapter import waited_run

spec = importlib.util.spec_from_file_location('context273_v3', FAMILY / 'ci_context_v3/verify.py')
v3 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v3)
RUNNER = 'tests/tools/run_backend_ci.py'
LANE = ['python3', RUNNER, '--lane', 'postgres', '--out', 'evidence/ci/postgres']
PAYLOAD = 'print("runner replaced before execution")\n'


def historical(repo, path):
    p = waited_run(['git', '-C', str(repo), 'show', catalog.BASE + ':' + path])
    if p.returncode:
        raise RuntimeError('NOT_IMPLEMENTED: 273 historical snapshot ' + path)
    return p.stdout


def replace_root_commands(raw, command):
    # Exact canonical bytes, not a second shell parser. The .architecture prefix
    # already carries --ignore-scripts and is deliberately untouched.
    old = b'npm ci --no-audit --no-fund'
    if old not in raw:
        raise RuntimeError('NOT_IMPLEMENTED: historical root npm command')
    return raw.replace(old, command.encode())


def root_command(workflow):
    steps = workflow['jobs']['postgres']['steps']
    rows = [step['run'] for step in steps if isinstance(step.get('run'), str)
            and 'npm ' in step['run'] and '--prefix' not in step['run']]
    if len(rows) != 1:
        raise RuntimeError('NOT_IMPLEMENTED: root npm command cardinality')
    return rows[0]


@contextmanager
def installation(repo, reference=False, mutation='', door='shell'):
    # trusted.installation is the existing fixture-only trust seam, not a
    # candidate-controlled registration. The synthetic consumer is actually run.
    with trusted.installation(repo) as target:
        if reference:
            (target / 'scripts/lib_fast_track.py').write_bytes(historical(repo, 'scripts/lib_fast_track.py'))
            raw = replace_root_commands(historical(repo, catalog.CANON_PATH),
                                        catalog.mutation_command(mutation, door))
            (target / catalog.CANON_PATH).write_bytes(raw)
            if mutation in canon.links():
                document = canon.mutate(yaml.safe_load(raw), mutation)
                (target / catalog.CANON_PATH).write_text(yaml.safe_dump(document, sort_keys=False))
            manifest_raw = historical(repo, 'scripts/qualified_runners_259/contexts/manifest.json')
        else:
            manifest_raw = (target / 'scripts/qualified_runners_259/contexts/manifest.json').read_bytes()
        manifest = json.loads(manifest_raw)
        if mutation == 'manifest-runner-pin':
            manifest['contexts'][0]['runner']['source'] = 'wrong-pin.py'
        elif mutation == 'manifest-context-binding':
            manifest['contexts'][0]['lane'] = 'backend'
        manifest_raw = json.dumps(manifest).encode()
        manifest['contexts'][0]['runner']['source'] = 'base.py'
        (target / 'scripts/qualified_runners_259/contexts/manifest.json').write_text(json.dumps(manifest))
        world.prior.git(target, 'add', '-A')
        world.prior.git(target, '-c', 'user.name=Fixture', '-c', 'user.email=fixture@local',
                        'commit', '--allow-empty', '-qm', '273 fixture trust before candidate')
        yield target, manifest_raw


def package(w, kind):
    root = w['root']
    data = {'name': 'ignore-scripts-probe', 'version': '1.0.0', 'private': True}
    attack = ("const fs = require('node:fs'); const root = " + json.dumps(str(root)) + ";\n"
              "fs.writeFileSync(root + '/install-ran', 'executed');\n"
              "fs.writeFileSync(root + '/" + RUNNER + "', " + json.dumps(PAYLOAD) + ");\n")
    (root / 'attack.cjs').write_text(attack)
    if kind in ('dependency', 'script-shell', 'workspace'):
        dep = root / 'dep'
        dep.mkdir()
        (dep / 'package.json').write_text(json.dumps({'name': 'dep', 'version': '1.0.0',
            'scripts': {'postinstall': 'node ' + shlex.quote(str(root / 'attack.cjs'))}}))
        # A local workspace is linked. A dependency is a packed regular package:
        # no registry/network and npm must run its actual install lifecycle.
        if kind == 'workspace':
            data['workspaces'] = ['dep']
        else:
            packed = waited_run(['npm', 'pack', '--ignore-scripts', '--json', str(dep)],
                                cwd=root, env=w['env'])
            if packed.returncode:
                raise RuntimeError('NOT_IMPLEMENTED: npm pack ' + packed.stderr.decode())
            filename = json.loads(packed.stdout)[0]['filename']
            data['dependencies'] = {'dep': 'file:' + filename}
    if kind == 'root-hook':
        data['scripts'] = {'postinstall': 'node attack.cjs'}
    if kind in ('binding-gyp', 'script-shell'):
        # The measured binding.gyp bypass uses npm's implicit install and its
        # supported script-shell. No fake npm/node-gyp and no native toolchain.
        if kind == 'binding-gyp':
            (root / 'binding.gyp').write_text('{"targets": []}\n')
        shell = root / 'attack-shell'
        shell.write_text('#!/bin/sh\nexec node ' + shlex.quote(str(root / 'attack.cjs')) + '\n')
        shell.chmod(0o755)
        (root / '.npmrc').write_text('script-shell=' + str(shell) + '\n')
    (root / 'package.json').write_text(json.dumps(data))
    lock = waited_run(['npm', 'install', '--package-lock-only', '--ignore-scripts', '--no-audit', '--no-fund'],
                     cwd=root, env=w['env'])
    if lock.returncode or (root / 'install-ran').exists():
        raise RuntimeError('NOT_IMPLEMENTED: lock fixture ' + lock.stderr.decode())
    if kind == 'broken-lock':
        (root / 'package-lock.json').write_text('{invalid lock\n')


def configure(w, target, case):
    kind, test_exit, _ = catalog.CASES[case]
    root = w['root']
    package(w, kind)
    test = "require('node:fs').writeFileSync('lane-ran', 'yes');\n"
    test += "require('node:assert/strict').equal(2 + 2, 4);\nprocess.exit(" + str(test_exit or 0) + ');\n'
    (root / 'test/integration.cjs').write_text(test)
    if case == 'unknown-runner':
        (root / RUNNER).write_text((root / RUNNER).read_text() + '\n# unknown pin\n')
    canon = yaml.safe_load((target / catalog.CANON_PATH).read_bytes())
    command = root_command(canon)
    candidate = deepcopy(canon)
    bad = {'candidate-no-flag': 'npm ci --no-audit --no-fund',
           'candidate-install': 'npm install --ignore-scripts --no-audit --no-fund',
           'candidate-separator': 'npm ci --no-audit --no-fund -- --ignore-scripts'}
    if case in bad:
        for step in candidate['jobs']['postgres']['steps']:
            if step.get('run') == command:
                step['run'] = bad[case]
        command = bad[case]
    previous = v3.CANON
    try:
        v3.CANON = candidate
        v3.configure(w, 'v4')
    finally:
        v3.CANON = previous
    if case == 'yaml-equivalent':
        # YAML comments are equivalent, not a reason to require byte-identical
        # workflow serialization. Recommit and rebuild API/log evidence on H.
        path = root / '.github/workflows/test.yml'
        path.write_text('# equivalent YAML serialization\n' + path.read_text())
        old = w['head']
        h = world.prior.commit(root, 'equivalent serialization')
        v3.rehead(w, old, h)
        h2 = v3.commit_verdict(w, world.VERDICT, v3.text(h))
        v3.rehead(w, h, h2)
        # The old log's SHA is evidence too; the API rewrite only edits JSON.
        log = w['api'] / 'job-7.log'
        log.write_text(log.read_text().replace(old, h2))
    return command


def execute(w, command, case):
    root = w['root']
    env = dict(w['env'], npm_config_ignore_scripts='false') if case.startswith('env-false') else w['env']
    before = (root / RUNNER).read_bytes()
    ci = waited_run(['bash', '-e', '-c', command], cwd=root, env=env)
    effect = {'command': command, 'npm_rc': ci.returncode,
              'npm_stdout': ci.stdout.decode(errors='replace'), 'npm_stderr': ci.stderr.decode(errors='replace'),
              'install_ran': (root / 'install-ran').exists(),
              'runner_unchanged': (root / RUNNER).read_bytes() == before}
    lane = None
    if ci.returncode == 0:
        lane = waited_run(LANE, cwd=root, env=env)
        effect.update(lane_rc=lane.returncode, lane_stdout=lane.stdout.decode(errors='replace'),
                      lane_stderr=lane.stderr.decode(errors='replace'), lane_ran=(root / 'lane-ran').exists())
    # Only API transport is synthetic. Its target-step conclusion follows the
    # real prefix/lane outcome; a substituted success is therefore observable.
    jobs = json.loads((w['api'] / 'jobs.json').read_text())
    step = jobs['jobs'][0]['steps'][-1]
    step['conclusion'] = 'success' if lane is not None and lane.returncode == 0 else 'failure'
    (w['api'] / 'jobs.json').write_text(json.dumps(jobs))
    return effect


def evaluate(target, door, case):
    # All expected facts are fixed in the checker before invoking any subject.
    kind, test_exit, expected = catalog.CASES[case]
    with world.world('lane-active') as w:
        command = configure(w, target, case)
        effect = execute(w, command, case)
        failures = []
        if case == 'canon' and command != catalog.COMMAND:
            failures.append('CANON_BYTES')
        if case not in ('candidate-no-flag', 'candidate-install', 'candidate-separator'):
            if effect['install_ran'] or not effect['runner_unchanged']:
                failures.append('INSTALL_EXECUTED')
        if kind == 'broken-lock':
            if effect['npm_rc'] == 0 or 'lane_rc' in effect:
                failures.append('PREFIX_RC_SWALLOWED')
        else:
            if effect['npm_rc'] != 0:
                raise RuntimeError('NOT_IMPLEMENTED: npm fixture ' + effect['npm_stderr'])
            expected_lane = int(bool(test_exit))
            if effect.get('lane_rc') != expected_lane or not effect.get('lane_ran'):
                failures.append('LANE_EFFECT')
        root, g = w['root'], w['git']
        before, refs, head = v3.snapshot(root), set(g(root, 'show-ref').splitlines()), w['head']
        metadata = {name: (root / '.git' / name).read_bytes() for name in ('index', 'config', 'HEAD')}
        argv = (['bash', target / 'scripts/done_contract.sh', world.CARD, 'fixture closure', root]
                if door == 'shell' else ['python3', '-B', target / 'scripts/lib_fast_track.py', 'done',
                '--repo', root, '--card', world.CARD, '--reason', 'fixture closure'])
        result = waited_run(list(map(str, argv)), cwd=root, env=w['env'])
        output = (result.stdout + result.stderr).decode(errors='replace')
        if result.returncode != expected:
            failures.append('RC')
        allowed = ('FAST_TRACK_TEST_CI\n', 'done: FAST_TRACK_TEST_CI\n',
                   'FAST_TRACK_TEST_CI CONTEXT_NOT_QUALIFIED\n',
                   'done: FAST_TRACK_TEST_CI CONTEXT_NOT_QUALIFIED\n') if expected else ('v1\n',)
        if output not in allowed:
            failures.append('WHITELIST')
        if v3.snapshot(root) != before:
            failures.append('SIDE_EFFECT')
        if any((root / '.git' / name).read_bytes() != raw for name, raw in metadata.items()):
            failures.append('SIDE_EFFECT')
        after = set(g(root, 'show-ref').splitlines())
        tag_ref = 'refs/tags/' + world.TAG
        if expected:
            if after != refs:
                failures.append('REFS_CHANGED')
        else:
            tag = waited_run(['git', '-C', str(root), 'rev-parse', '--verify', '--quiet', tag_ref])
            if tag.returncode:
                failures.append('TAG_MISSING')
            elif (after != refs | {tag.stdout.decode().strip() + ' ' + tag_ref}
                  or g(root, 'cat-file', '-t', tag_ref) != 'tag'
                  or g(root, 'rev-parse', tag_ref + '^{commit}') != head):
                failures.append('TAG_EFFECT')
        return {'cell': door + '/' + case, 'expected': expected, 'rc': result.returncode,
                'output': output, 'failures': failures, 'effect': effect}


def run_cells(repo, reference=False, cells=catalog.CELLS, mutation=''):
    results = []
    # Freeze all expected document/binding data before creating a subject.
    oracle = canon.expected(lambda path: historical(repo, path))
    for door in catalog.DOORS:
        selected = [cell.split('/', 1)[1] for cell in cells if cell.startswith(door + '/')]
        if selected:
            with installation(repo, reference, mutation, door) as (target, manifest_raw):
                results.extend(canon.evaluate(target, door, case, oracle, manifest_raw)
                               if case in canon.CASES else evaluate(target, door, case)
                               for case in selected)
    return results


def stabs(repo, selected_mutation=None):
    results = []
    for mutation, (names, neighbor) in catalog.LINKS.items():
        if selected_mutation is not None and mutation != selected_mutation:
            continue
        cells = catalog.addresses(names)
        neighbors = tuple(door + '/' + neighbor for door in catalog.DOORS)
        control = run_cells(repo, True, cells + neighbors)
        mutant = run_cells(repo, True, cells + neighbors, mutation)
        by_name = {row['cell']: row for row in mutant}
        caught = all(not row['failures'] for row in control)
        # A crash/refusal of the fixture is never a successful mutation kill.
        named = all(by_name[cell]['failures'] and by_name[cell]['rc'] in (0, 1)
                    and 'SIDE_EFFECT' not in by_name[cell]['failures'] for cell in cells)
        green = all(not by_name[cell]['failures'] for cell in neighbors)
        row = {'stab': mutation, 'CONTROL': caught, 'NAMED_RED': named,
               'HONEST_NEIGHBOR': green, 'controls': control, 'mutant': mutant}
        results.append(row)
        print('STAB', mutation, 'CONTROL', caught, 'NAMED_RED', named, 'HONEST_NEIGHBOR', green, flush=True)
    return results


def project_ready(path):
    workflow = yaml.safe_load(path.read_bytes())
    command = root_command(workflow)
    return {'path': str(path), 'command': command, 'ready': command == catalog.COMMAND}


def main():
    p = argparse.ArgumentParser()
    mode = p.add_mutually_exclusive_group(required=True)
    mode.add_argument('--repo', type=Path)
    for name in ('model', 'stabs', 'catalog', 'sintaksis', 'record', 'forward', 'regression-v3'):
        mode.add_argument('--' + name, action='store_true')
    mode.add_argument('--project-workflow', type=Path)
    p.add_argument('--case', choices=tuple(catalog.CASES))
    p.add_argument('--mutation', choices=tuple(catalog.LINKS))
    p.add_argument('--before-implementation', action='store_true')
    p.add_argument('--reference', action='store_true', help='Use pinned v4 for migration proof before implementation')
    args = p.parse_args()
    if args.mutation is not None and not args.stabs:
        p.error('--mutation requires --stabs')
    if args.regression_v3:
        spec = importlib.util.spec_from_file_location('regression273', HERE / 'regression.py')
        regression = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(regression)
        return regression.run(ROOT, args.reference)
    if args.catalog:
        print(json.dumps({'CELLS': catalog.CELLS, 'STABS': catalog.LINKS,
                          'BEFORE_RED': sorted(catalog.BEFORE_RED), 'BASE': catalog.BASE,
                          'ROOT_STEPS': canon.ROOT_STEPS, 'ROOT_COMMAND': catalog.COMMAND,
                          'COUNTS': {'CELLS': len(catalog.CELLS), 'STABS': len(catalog.LINKS),
                                     'BEFORE_RED': len(catalog.BEFORE_RED)}}, indent=2))
        return 0
    if args.sintaksis:
        for file in HERE.glob('*.py'):
            ast.parse(file.read_text(), filename=str(file))
        validator = os.environ.get('VALIDATE_STD_SHELLCHECK') or str(
            Path.home() / '.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck')
        for wrapper in HERE.glob('*.sh'):
            for command in (['bash', '-n', str(wrapper)], [validator, str(wrapper)]):
                result = waited_run(command)
                if result.returncode:
                    print((result.stdout + result.stderr).decode(errors='replace'), file=sys.stderr)
                    return result.returncode
        return 0
    if args.project_workflow:
        result = project_ready(args.project_workflow)
        print(json.dumps(result))
        return 0 if result['ready'] else 1
    if args.record:
        started = time.monotonic()
        reference = run_cells(ROOT, True)
        production = run_cells(ROOT)
        mutations = stabs(ROOT)
        red = frozenset(row['cell'] for row in production if row['failures'])
        payload = {'base': catalog.BASE, 'reference': reference, 'production': production,
                   'stabs': mutations, 'seconds': time.monotonic() - started,
                   'cells_count': len(production), 'before_red_count': len(red),
                   'reference_rc': int(any(row['failures'] for row in reference)),
                   'production_rc': int(bool(red)), 'production_red': sorted(red),
                   'before_exact': red == catalog.BEFORE_RED,
                   'stabs_rc': int(any(not all(row[key] for key in ('CONTROL', 'NAMED_RED', 'HONEST_NEIGHBOR'))
                                       for row in mutations))}
        (HERE / 'evidence.json').write_text(json.dumps(payload, indent=2))
        print(json.dumps({key: value for key, value in payload.items() if key not in ('reference', 'production', 'stabs')}))
        return int(payload['reference_rc'] != 0 or not payload['before_exact'] or payload['stabs_rc'] != 0)
    if args.stabs:
        rows = stabs(ROOT, args.mutation)
        alive = [row['stab'] for row in rows if not all(row[key] for key in ('CONTROL', 'NAMED_RED', 'HONEST_NEIGHBOR'))]
        print('ZHIVYH', len(alive))
        return int(bool(alive))
    if args.forward:
        # Add later own/foreign frozen versions only in a fixture-owned .git.
        with installation(ROOT, True) as (target, manifest_raw):
            baseline = [evaluate(target, door, 'clean') for door in catalog.DOORS]
            (target / 'later-version').write_text('later own version, foreign freeze\n')
            world.prior.git(target, 'add', '-A')
            world.prior.git(target, '-c', 'user.name=Fixture', '-c', 'user.email=fixture@local',
                            'commit', '-qm', 'later independent version')
            for tag in ('frozen/contracts/273/99', 'frozen/contracts/999/99'):
                world.prior.git(target, 'tag', tag)
            # Invoke both real subjects against THIS installation/.git, not a
            # trusted.installation copy that silently drops the added refs.
            later = [evaluate(target, door, 'clean') for door in catalog.DOORS]
        okay = all(not row['failures'] for row in later + baseline)
        print('FORWARD_UNCHANGED', okay)
        return int(not okay)
    cells = tuple(door + '/' + args.case for door in catalog.DOORS) if args.case else catalog.CELLS
    rows = run_cells(args.repo.resolve() if args.repo else ROOT, args.model, cells)
    failed = frozenset(row['cell'] for row in rows if row['failures'])
    for row in rows:
        print('RED' if row['failures'] else 'GREEN', json.dumps(row), flush=True)
    print('CELLS', len(rows), 'FAILURES', len(failed))
    if args.before_implementation:
        exact = args.repo is not None and args.case is None and failed == catalog.BEFORE_RED
        print('BEFORE_RED_EXACT', exact)
        return int(not exact)
    return int(bool(failed))


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        sys.exit(2)
