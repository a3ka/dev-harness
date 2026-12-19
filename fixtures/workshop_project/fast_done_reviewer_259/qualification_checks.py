#!/usr/bin/env python3
"""Independent consumer effect, pinned source provenance, and per-input mutants."""
import argparse
import ast
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

import trusted
from adapter import temporary_directory

HERE = Path(__file__).resolve().parent
PIN = '184a9a413e15cf7305ae7eb88d0716de184972f0'
BLOB = '1bf4caad1270e003594e6f59c27feb283e390e28'


def consumer():
    node = shutil.which('node')
    if node is None:
        raise RuntimeError('NOT_IMPLEMENTED: real Node missing')
    expected_argv = ['node', '--test', '--test-concurrency=1', 'test/integration.cjs']
    with temporary_directory('consumer259-') as root:
        runner = root / 'runner.py'
        runner.write_bytes(trusted.BASE)
        (root / 'test').mkdir()
        (root / 'test/integration.cjs').write_text(
            "require('node:fs').writeFileSync('executed.json', JSON.stringify({ran:true})); process.exit(7);\n")
        (root / 'bin').mkdir()
        recorder = root / 'bin/node'
        recorder.write_text('#!' + sys.executable + '\nimport json, os, sys\n'
                            + "open('argv.json', 'w').write(json.dumps(['node', *sys.argv[1:]]))\n"
                            + 'os.execv(' + repr(node) + ', [' + repr(node) + ', *sys.argv[1:]])\n')
        recorder.chmod(0o755)
        env = dict(os.environ, PATH=str(root / 'bin') + os.pathsep + os.environ['PATH'])
        p = subprocess.run([sys.executable, '-B', str(runner), '--lane', 'postgres'],
                           cwd=root, env=env, capture_output=True)
        observed_argv = json.loads((root / 'argv.json').read_text())
        observed = json.loads((root / 'executed.json').read_text())
        assert observed_argv == expected_argv and observed == {'ran': True} and p.returncode == 1
        print('CONSUMER ARGV', json.dumps(observed_argv), 'TEST_EXIT=7 CONSUMER_RC', p.returncode)
    return 0


def pinned():
    # Permanent acceptance uses the checked-in historical blob, not live refs.
    raw = trusted.REAL
    p = subprocess.run(['git', 'hash-object', '--stdin'], input=raw, capture_output=True, check=True)
    assert p.stdout.decode().strip() == BLOB
    tree = ast.parse(raw)
    catalog = next(n.value for n in tree.body if isinstance(n, ast.Assign)
                   and any(isinstance(t, ast.Name) and t.id == 'LANES' for t in n.targets))
    try:
        ast.literal_eval(catalog)
    except ValueError:
        pass
    else:
        raise AssertionError('real catalog unexpectedly wholly literal')
    calls = {n.func.id for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Name)}
    assert {'sorted', 'set', 'enumerate'} <= calls
    print('PINNED', PIN, 'BLOB', BLOB, 'WHOLE_LITERAL=False SORTED_SET_ENUMERATE=True')
    return 0


def delta():
    from probe import evaluate
    from review_paths import MUTANTS, CASES as REVIEW_CASES
    from v2 import NEW_MUTANTS
    from cases import CELLS
    failed = []
    mapping = {**MUTANTS, **NEW_MUTANTS}
    for door in ('shell', 'lib'):
        for case, mutant in mapping.items():
            cell = door + '/' + case
            honest, why, result = evaluate(cell)
            caught, mutation_why, changed = evaluate(cell, mutation=mutant)
            named = (not caught and 'TOOL_FAILURE' not in mutation_why
                     and changed['rc'] != CELLS[cell][0])
            neighbor = door + '/' + ('review-code' if CELLS[cell][0] == 0 else 'review-note') if case in REVIEW_CASES else door + '/lane-active'
            if case == 'object-single-invalid': neighbor = door + '/empty-reviews'
            if case in NEW_MUTANTS and CELLS[cell][0] == 0: neighbor = door + '/lane-unknown'
            neighbor_ok = evaluate(neighbor)[0] and evaluate(neighbor, mutation=mutant)[0]
            print('DELTA', cell, mutant, 'CONTROL', honest, 'NAMED_RED', named,
                  'HONEST_NEIGHBOR', neighbor_ok, 'SUBJECT_RC', result['rc'], 'MUTANT_RC', changed['rc'], flush=True)
            if not (honest and named and neighbor_ok):
                failed.append((cell, why, mutation_why, changed))
    print('DELTA_PRESENTATIONS', len(mapping) * 2, 'FAILURES', failed, flush=True)
    return int(bool(failed))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--delta', action='store_true')
    args = parser.parse_args()
    return delta() if args.delta else (consumer() or pinned())


if __name__ == '__main__':
    raise SystemExit(main())
