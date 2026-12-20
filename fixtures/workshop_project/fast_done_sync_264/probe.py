#!/usr/bin/env python3
"""Both public done seams with the 259 observer and independent literal expectations."""
import argparse
import ast
import importlib.util
import json
import os
from pathlib import Path
import sys
import tempfile

from catalog import CASES, CELLS, LINKS, BEFORE_RED
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
(ROOT / 'tmp').mkdir(exist_ok=True)
os.environ['TMPDIR'] = str(ROOT / 'tmp')
tempfile.tempdir = str(ROOT / 'tmp')
sys.path.insert(0, str(HERE.parent / 'fast_done_reviewer_259'))
spec = importlib.util.spec_from_file_location('observer259', HERE.parent / 'fast_done_reviewer_259/probe.py')
observer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(observer)
import worlds
observer.CELLS = CELLS
observer.HERE = HERE


def object_snapshot(root):
    directory = Path(worlds.previous.prior.git(root, 'rev-parse', '--absolute-git-dir')) / 'objects'
    return {path.relative_to(directory).as_posix(): path.read_bytes()
            for path in directory.rglob('*') if path.is_file()}


def evaluate(cell, repo=None, mutation=''):
    with worlds.world(cell.split('/')[1]) as w:
        w['env']['FAST264_MUTATION'] = mutation
        before = object_snapshot(w['root'])
        ok, why, result = observer.evaluate_world(cell, w, repo, '')
        after = object_snapshot(w['root'])
        if CELLS[cell][0] == 0:
            tag = worlds.previous.prior.call(['git', '-C', w['root'], 'rev-parse', '--verify', 'refs/tags/' + worlds.TAG])
            if tag.returncode == 0:
                oid = tag.stdout.decode().strip()
                after.pop(oid[:2] + '/' + oid[2:], None)
        if before != after:
            return False, why + ',OBJECT_DB_CHANGED', result
        return ok, why, result


def stabs():
    controls = {}
    def honest(cell):
        if cell not in controls:
            controls[cell] = evaluate(cell)[0]
        return controls[cell]
    live = 0
    for name, (red_case, neighbor_case) in LINKS.items():
        for door in ('lib', 'shell'):
            red, neighbor = door + '/' + red_case, door + '/' + neighbor_case
            control, adjacent = honest(red), honest(neighbor)
            ok, why, result = evaluate(red, mutation=name)
            neighbor_ok = evaluate(neighbor, mutation=name)[0]
            named = not ok and 'TOOL_FAILURE' not in why and result['rc'] != CELLS[red][0]
            valid = control and adjacent and neighbor_ok and named
            print('STAB', door + '/' + name, 'CONTROL', control, 'NAMED_RED', named,
                  'HONEST_NEIGHBOR', adjacent and neighbor_ok, 'REASON', why, flush=True)
            live += not valid
    print('ZHIVYH', live)
    return int(bool(live))


def syntax():
    for path in HERE.glob('*.py'):
        ast.parse(path.read_text(), filename=str(path))
    for path in HERE.glob('*.sh'):
        p = observer.call(['bash', ROOT / 'scripts/validate_std.sh', 'bash', path])
        sys.stdout.buffer.write(p.stdout)
        sys.stderr.buffer.write(p.stderr)
        if p.returncode:
            return p.returncode
    return 0


def main():
    parser = argparse.ArgumentParser()
    modes = parser.add_mutually_exclusive_group(required=True)
    for mode in ('model', 'stabs', 'catalog', 'sintaksis'):
        modes.add_argument('--' + mode, action='store_true')
    modes.add_argument('--repo', type=Path)
    parser.add_argument('--case', choices=CELLS)
    parser.add_argument('--before-implementation', action='store_true')
    args = parser.parse_args()
    if args.catalog:
        print(json.dumps({'cells': CELLS, 'stabs': LINKS, 'before_red': sorted(BEFORE_RED)}, indent=2))
        print('CELLS', len(CELLS), 'STABS', 2 * len(LINKS))
        return int(not CELLS or not LINKS)
    if args.sintaksis:
        return syntax()
    if args.stabs:
        return stabs()
    if args.before_implementation and (not args.repo or args.case):
        parser.error('--before-implementation requires --repo without --case')
    red = set()
    selected = [args.case] if args.case else CELLS
    for cell in selected:
        ok, why, result = evaluate(cell, args.repo.resolve() if args.repo else None)
        print('CELL', cell, 'GREEN' if ok else 'RED', why, 'SUBJECT_RC', result['rc'], flush=True)
        if not ok:
            red.add(cell)
            print(result['stdout'] + result['stderr'], flush=True)
    print('CELLS', len(selected), 'FAILURES', len(red), flush=True)
    if args.before_implementation:
        exact = red == BEFORE_RED
        print('BEFORE_EXACT', exact, 'UNEXPECTED', sorted(red - BEFORE_RED), 'MISSING', sorted(BEFORE_RED - red))
        return int(not exact)
    return int(bool(red))


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (RuntimeError, OSError, ValueError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        sys.exit(2)
