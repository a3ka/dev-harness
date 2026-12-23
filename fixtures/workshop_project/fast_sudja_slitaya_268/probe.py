#!/usr/bin/env python3
"""Public admission, lock and scope seams; immutable literal outcome oracles."""
import argparse
import ast
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

import cases
import lock
import reference
import stabs
import worlds

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CELLS = cases.CELLS + lock.CELLS
BEFORE_RED = cases.BEFORE_RED | lock.BEFORE_RED
(ROOT / 'tmp/j').mkdir(parents=True, exist_ok=True)
os.environ.setdefault('TMPDIR', str(ROOT / 'tmp/j'))


def snapshot(root):
    out = {}
    for p in root.rglob('*'):
        name = p.relative_to(root).as_posix()
        if p.is_symlink():
            out[name] = ('link', os.readlink(p))
        elif p.is_file():
            out[name] = ('file', hashlib.sha256(p.read_bytes()).hexdigest())
    return out


def command(w, repo):
    case = w['case']
    if case.startswith('scope-'):
        b = w['tip'] if case == 'scope-merged' else w['base']
        if case == 'scope-empty':
            b = w['head']
        return ['bash', repo / 'scripts/check_fast_track_scope.sh', '--repo', w['candidate'],
                '--base', b, '--head', w['head']]
    argv = ['python3', '-B', repo / 'scripts/lib_fast_track.py', 'subject-admit',
            '--repo', w['candidate'], '--base', w['tip'], '--head', w['head'],
            '--number', worlds.NUMBER]
    if case != 'worker-merged':
        argv += ['--klass', 'sudja', '--main-repo', w['root'], '--object', w['object']]
    return argv


def evaluate(cell, repo=None, mutation=''):
    if cell.split('/')[0] in lock.CASES:
        return lock.evaluate(cell, repo)
    case, variant = cell.split('/')
    expected = tuple(cases.CASES[case])
    with worlds.world(case, variant) as w:
        before = snapshot(w['root']), snapshot(w['candidate'])
        if repo is None:
            actual = reference.observe(w, mutation)
        else:
            p = worlds.run(command(w, repo))
            actual = p.returncode, p.stdout.decode(errors='replace'), p.stderr.decode(errors='replace')
        after = snapshot(w['root']), snapshot(w['candidate'])
        errors = []
        outcome = actual[:2] + (actual[2].partition(':')[0],) if case in cases.CLASS_ONLY else actual
        if outcome != expected:
            errors.append('OUTCOME')
        if before != after:
            errors.append('READ_ONLY')
        if 'Traceback' in actual[1] + actual[2]:
            raise RuntimeError('NOT_IMPLEMENTED: SUBJECT_TOOL_FAILURE')
        return not errors, ','.join(errors), dict(rc=actual[0], stdout=actual[1], stderr=actual[2])


def syntax():
    for p in HERE.glob('*.py'):
        ast.parse(p.read_text(), filename=str(p))
    for p in HERE.glob('*.sh'):
        subprocess.run(['bash', '-n', str(p)], check=True)
        subprocess.run(['bash', str(ROOT / 'scripts/validate_std.sh'), 'bash', str(p)], check=True)
    return 0


def main():
    parser = argparse.ArgumentParser()
    choice = parser.add_mutually_exclusive_group(required=True)
    choice.add_argument('--repo', type=Path)
    choice.add_argument('--model', action='store_true')
    choice.add_argument('--stabs', action='store_true')
    choice.add_argument('--catalog', action='store_true')
    choice.add_argument('--mutations', action='store_true')
    choice.add_argument('--sintaksis', action='store_true')
    parser.add_argument('--case')
    parser.add_argument('--before-implementation', action='store_true')
    args = parser.parse_args()
    if args.catalog:
        assert cases.CASES and cases.LINKS and len(CELLS) == len(set(CELLS))
        assert all(b in cases.CASES and n in cases.CASES and cases.CASES[n][0] == 0
                   for b, n in cases.LINKS.values())
        print('CELLS', len(CELLS), 'STABS', len(cases.LINKS))
        return 0
    if args.sintaksis:
        return syntax()
    reference.prior()
    if args.stabs:
        return stabs.run(evaluate)
    if args.mutations:
        import mutations
        return mutations.run(ROOT, HERE, CELLS)
    selected = [c for c in CELLS if args.case is None or c == args.case or c.split('/')[0] == args.case]
    if not selected:
        raise RuntimeError('NOT_IMPLEMENTED: EMPTY_SELECTION')
    red = set()
    repo = args.repo.resolve() if args.repo is not None else None
    for cell in selected:
        ok, why, result = evaluate(cell, repo)
        if not ok:
            red.add(cell)
        print('GREEN' if ok else 'RED', cell, why, json.dumps(result, ensure_ascii=False), flush=True)
    print('CELLS', len(selected), 'FAILURES', len(red))
    if args.before_implementation:
        expected = BEFORE_RED.intersection(selected)
        print('BEFORE_EXACT', red == expected, 'UNEXPECTED', sorted(red - expected),
              'MISSING', sorted(expected - red))
        return int(red != expected)
    return int(bool(red))


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        sys.exit(2)
