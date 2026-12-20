#!/usr/bin/env python3
"""Crit259v2 address controls through both unchanged public done seams."""
import argparse
import json
import os
import tempfile

from verify import wait_for_load
from cases import CELLS, BEFORE_CELLS
from stabs import LINKS
from probe import evaluate, run_stabs

BLOCKS = {
    'b1': ('lane-late-override', 'lane-reassign', 'lane-mutate', 'lane-nested-mutate',
           'lane-augmented', 'lane-rebind-function', 'lane-get-mutate', 'lane-alias-declaration',
           'lane-alias', 'lane-globals', 'lane-readonly'),
    'b2': ('witness-step-continue-error', 'witness-job-continue-error',
           'witness-step-continue-expression', 'witness-job-continue-expression',
           'witness-step-continue-false', 'witness-job-continue-false'),
    'b3': ('merged-carrier-reviewer2', 'merged-carrier-reviewer12',
           'merged-carrier-reviewer-x', 'merged-carrier-foreign-number',
           'merged-carrier-non-reviewer', 'merged-carrier-second-source'),
}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--block', choices=BLOCKS)
    parser.add_argument('--counts', action='store_true')
    args = parser.parse_args()
    if args.counts:
        print(json.dumps({'cells': len(CELLS), 'stabs': len(LINKS),
                          'before_red': len(BEFORE_CELLS), 'before_cells': sorted(BEFORE_CELLS)}))
        return 0
    if not args.block:
        parser.error('--block or --counts required')
    wait_for_load()
    controls, failed = {}, []
    for door in ('shell', 'lib'):
        for case in BLOCKS[args.block]:
            cell = door + '/' + case
            ok, why, result = evaluate(cell)
            controls[cell] = ok
            print('REVISION', args.block, cell, 'GREEN' if ok else 'RED', why,
                  'SUBJECT_RC', result['rc'], flush=True)
            if not ok:
                failed.append(cell)
            if args.block == 'b1' and case != 'lane-readonly':
                mutation = ('v2-lane-ignore-mutations' if case in
                            ('lane-mutate', 'lane-nested-mutate', 'lane-get-mutate') else 'v2-lane-ignore-writes')
                caught, _, mutated = evaluate(cell, mutation=mutation)
                red = not caught and mutated['rc'] == 0
                print('REVISION_MUTATION', cell, mutation, 'NAMED_RED', red, flush=True)
                if not red:
                    failed.append(cell + ':' + mutation)
    selected = [name for name, (red, _) in LINKS.items() if red.split('/')[1] in BLOCKS[args.block]]
    stabs_rc = run_stabs(selected, controls)
    print('REVISION_FAILURES', failed, 'STABS_RC', stabs_rc)
    return int(bool(failed) or bool(stabs_rc))


if __name__ == '__main__':
    os.environ['PYTHONDONTWRITEBYTECODE'] = '1'
    # Each invocation gets its own system TMPDIR, independent of the subject.
    with tempfile.TemporaryDirectory(prefix='revision259-') as scratch:
        os.environ['TMPDIR'] = scratch
        raise SystemExit(main())
