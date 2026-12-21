#!/usr/bin/env python3
"""Capture real stdout/stderr/rc; no inferred green and no hidden load bypass."""
import argparse
import ast
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CONTRACT = 'contracts/264-fast-done-sync-main-posle-accept.md'
RUNNER = 'fixtures/workshop_project/fast_done_sync_264/red_fast_done_sync_264.sh'


def independent_counts():
    tree = ast.parse((HERE / 'catalog.py').read_text())
    literals = {}
    for node in tree.body:
        if isinstance(node, ast.Assign) and isinstance(node.value, ast.Dict):
            for target in node.targets:
                if isinstance(target, ast.Name):
                    literals[target.id] = ast.literal_eval(node.value)
    return 2 * len(literals['CASES']), 2 * len(literals['LINKS'])


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--forms', action='store_true')
    p.add_argument('--census', action='store_true')
    p.add_argument('--model', action='store_true')
    p.add_argument('--stabs', action='store_true')
    p.add_argument('--repo', action='store_true')
    args = p.parse_args()
    commands = []
    if args.model:
        commands += [('model', ['bash', RUNNER, '--model'], 0)]
    if args.stabs:
        commands += [('stabs', ['bash', RUNNER, '--stabs'], 0)]
    if args.repo:
        commands += [('repo-before', ['bash', RUNNER, '--repo', '.', '--before-implementation'], 0)]
    if args.census:
        clone = ROOT / 'tmp/264-ssh-census'
        commands += [('census-235-authentic', ['python3', '-B', str(clone / 'fixtures/workshop_project/zakryt_spawn_235/context.py')], 1)]
    if args.forms:
        commands += [('catalog', ['bash', RUNNER, '--catalog'], 0),
                     ('syntax', ['bash', RUNNER, '--sintaksis'], 0),
                     ('context', ['python3', '-B', str(HERE / 'context.py')], 0),
                     ('spec', ['bash', 'scripts/check_spec_ready.sh', '.', CONTRACT], 0),
                     ('grammar', ['bash', 'scripts/check_provodka.sh', '--grammar', '.', CONTRACT], 0),
                     ('threat', ['bash', 'scripts/check_threat_model.sh', '.', CONTRACT], 0),
                     ('sdacha', ['bash', 'scripts/check_sdacha.sh', '.', CONTRACT, '--run'], 0)]
    if not commands:
        p.error('Choose an explicit slice')
    evidence = HERE / 'evidence.json'
    data = json.loads(evidence.read_text()) if evidence.exists() else {}
    failure = False
    for name, command, expected in commands:
        load = os.getloadavg()[0]
        if name in ('model', 'stabs', 'repo-before', 'sdacha') and load >= 24:
            data[name] = {'status': 'NOT_RUN', 'load1': load, 'command': command}
            print(name, 'NOT_RUN', 'load1', load, flush=True)
            failure = True
            continue
        with tempfile.TemporaryDirectory(prefix='verify264-', dir=ROOT / 'tmp') as scratch:
            env = dict(os.environ, TMPDIR=scratch, PYTHONDONTWRITEBYTECODE='1')
            started = time.monotonic()
            result = subprocess.run(command, cwd=ROOT, env=env, capture_output=True, timeout=1800)
        stdout, stderr = result.stdout.decode(errors='replace'), result.stderr.decode(errors='replace')
        if name in data:
            data.setdefault('previous', []).append({'name': name, 'result': data[name]})
        data[name] = {'status': 'RUN', 'command': command, 'rc': result.returncode,
                      'expected': expected, 'seconds': time.monotonic() - started,
                      'load1': load, 'stdout': stdout, 'stderr': stderr}
        failure |= result.returncode != expected
        print(name, 'rc', result.returncode, 'expected', expected, 'seconds', round(data[name]['seconds'], 3), flush=True)
        if name == 'model':
            cells, _ = independent_counts()
            seen = [line.split()[1] for line in stdout.splitlines() if line.startswith('CELL ')]
            if len(seen) != cells or len(set(seen)) != cells:
                failure = True
                print('INDEPENDENT_CELL_CENSUS_MISMATCH', cells, len(seen), flush=True)
        if name == 'stabs':
            _, stabs = independent_counts()
            seen = [line.split()[1] for line in stdout.splitlines() if line.startswith('STAB ')]
            if len(seen) != stabs or len(set(seen)) != stabs:
                failure = True
                print('INDEPENDENT_STAB_CENSUS_MISMATCH', stabs, len(seen), flush=True)
        evidence.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
    evidence.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
    print('INDEPENDENT_COUNTS', *independent_counts())
    return int(failure)


if __name__ == '__main__':
    sys.exit(main())
