#!/usr/bin/env python3
"""Public hold/publish seam with independent literal outcomes and real refs."""
import argparse
import ast
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

import cases
import reference
import stabs
import worlds

HERE = Path(__file__).resolve().parent
ROOT = reference.ROOT


def syntax():
    for path in sorted(HERE.glob('*.py')):
        ast.parse(path.read_text(), filename=str(path))
    for path in sorted(HERE.glob('*.sh')):
        p = subprocess.run(['bash', str(ROOT / 'scripts/validate_std.sh'), 'bash', str(path)])
        if p.returncode:
            return p.returncode
    print('SYNTAX_VALIDATED')
    return 0


def main():
    parser = argparse.ArgumentParser()
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument('--repo', type=Path)
    modes.add_argument('--model', action='store_true')
    modes.add_argument('--stabs', action='store_true')
    modes.add_argument('--catalog', action='store_true')
    modes.add_argument('--sintaksis', action='store_true')
    parser.add_argument('--case', choices=tuple(cases.CASES))
    parser.add_argument('--before-implementation', action='store_true')
    args = parser.parse_args()
    scratch = ROOT / 'tmp/j'
    scratch.mkdir(parents=True, exist_ok=True)
    os.environ.setdefault('TMPDIR', str(scratch))
    if not cases.CELLS or not stabs.LINKS:
        raise RuntimeError('NOT_IMPLEMENTED: EMPTY_CATALOG')
    if args.catalog:
        print('CELLS', len(cases.CELLS), 'STABS', len(stabs.LINKS))
        print('\n'.join(cases.CELLS))
        for name, pair in stabs.LINKS.items():
            if any(cell not in cases.CASES for cell in pair) or pair[0] == pair[1]:
                raise RuntimeError('NOT_IMPLEMENTED: INVALID_LINK ' + name)
            print('LINK', name, *pair)
        return 0
    if args.sintaksis:
        return syntax()
    if args.before_implementation and (not args.repo or args.case):
        parser.error('before requires full --repo run')
    cells = tuple(c for c in cases.CELLS if not args.case or c.split('/')[0] == args.case)
    with tempfile.TemporaryDirectory(prefix='subject270-') as tmp:
        if args.stabs:
            honest = reference.materialize(Path(tmp) / 'control')
            live = []
            for name, (red, neighbor) in stabs.LINKS.items():
                scripts = reference.materialize(Path(tmp) / name, name)
                for variant in cases.VARIANTS:
                    r, n = red + '/' + variant, neighbor + '/' + variant
                    control = worlds.evaluate(r, honest)[0] and worlds.evaluate(n, honest)[0]
                    named_red = not worlds.evaluate(r, scripts)[0]
                    honest_neighbor = worlds.evaluate(n, scripts)[0]
                    print('STAB', name, r, 'CONTROL', control, 'NAMED_RED', named_red,
                          'HONEST_NEIGHBOR', honest_neighbor, flush=True)
                    if not (control and named_red and honest_neighbor):
                        live.append(name + '/' + variant)
            print('ZHIVYH', len(live), 'LIVE', json.dumps(live))
            return int(bool(live))
        scripts = (args.repo.resolve() / 'scripts' if args.repo else
                   reference.materialize(Path(tmp) / 'model'))
        if not (scripts / 'gitw_teg_130.sh').is_file():
            raise RuntimeError('NOT_IMPLEMENTED: SUBJECT_ABSENT')
        red = set()
        for cell in cells:
            ok, errors, observed = worlds.evaluate(cell, scripts)
            print('GREEN' if ok else 'RED', cell, 'ERRORS', ','.join(errors),
                  'OUTCOME', json.dumps(observed, ensure_ascii=False), flush=True)
            if not ok:
                red.add(cell)
        print('CELLS', len(cells), 'FAILURES', len(red))
        if args.before_implementation:
            match = red == cases.BEFORE_RED
            print('BEFORE_RED_EXACT', match, json.dumps(sorted(red)))
            return int(not match)
        return int(bool(red))


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (RuntimeError, OSError, subprocess.SubprocessError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        sys.exit(2)
