#!/usr/bin/env python3
"""Sequential author evidence: expected red production is not a green product."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--boundary', choices=('before', 'after'))
    args = parser.parse_args()
    p = lambda *a: ['/usr/bin/python3', '-B', str(HERE / 'probe.py'), *a]
    commands = [
        ('legacy-raw-after-additions', ['bash', str(HERE / 'red_124.sh')], 0),
        ('legacy-v3-inputs', ['/usr/bin/python3', '-B', str(HERE / 'legacy.py'), '--repo', str(ROOT)], 0),
        ('v3-current-production', p('--repo', str(ROOT)), 1),
        ('v3-model', p('--model'), 0),
        ('v3-stabs', p('--stabs'), 0),
        ('v3-catalog', p('--catalog'), 0),
        ('v3-syntax', p('--sintaksis'), 0),
    ]
    if args.boundary == 'before':
        cells = ('revision-stale', 'separate-frozen', 'registry-diverged',
                 'registry-unreadable', 'registry-missing', 'future-local-tags')
        commands = [(f'before-{mode}-{cell}',
                     p(mode, *([str(ROOT)] if mode == '--repo' else []), '--cell', cell), 1)
                    for mode in ('--baseline-model', '--repo') for cell in cells]
    elif args.boundary == 'after':
        commands = commands[2:]
    records = []
    wrong = 0
    for name, argv, expected in commands:
        start = time.monotonic()
        result = subprocess.run(argv, cwd=ROOT, env=os.environ.copy(), capture_output=True,
                                text=True, timeout=1200)
        seconds = round(time.monotonic() - start, 2)
        record = {'name': name, 'command': argv, 'rc': result.returncode, 'expected': expected,
                  'seconds': seconds, 'stdout': result.stdout, 'stderr': result.stderr}
        records.append(record)
        args.output.write_text(json.dumps(records, ensure_ascii=False, indent=2) + '\n')
        wrong += result.returncode != expected
        print(name, 'RC=' + str(result.returncode), 'EXPECTED=' + str(expected), 'SEK=' + str(seconds), flush=True)
        print('\n'.join(result.stdout.splitlines()[-4:]), flush=True)
        if result.stderr:
            print(result.stderr, flush=True)
    return int(bool(wrong))


if __name__ == '__main__':
    sys.exit(main())
