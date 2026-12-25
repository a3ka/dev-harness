#!/usr/bin/env python3
"""Sequential reproducible evidence; raw rc/output are never replaced by prose."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CONTRACT = 'contracts/273-fast-ignore-scripts-v4.md'
B = ['bash', 'fixtures/workshop_project/fast_ignore_scripts_273/red_fast_ignore_scripts_273.sh']
GATES = [
    ['python3', '-B', 'fixtures/workshop_project/fast_ignore_scripts_273/context.py'],
    ['bash', 'fixtures/workshop_project/fast_ignore_scripts_273/check_context.sh'],
    ['bash', 'fixtures/workshop_project/fast_ignore_scripts_273/check_context.sh', '--future-refs'],
    B + ['--catalog'], B + ['--sintaksis'],
    ['bash', '-n', 'fixtures/workshop_project/fast_ignore_scripts_273/red_fast_ignore_scripts_273.sh'],
    ['bash', 'scripts/check_spec_ready.sh', '.', CONTRACT],
    ['bash', 'scripts/check_provodka.sh', '--grammar', '.', CONTRACT],
    ['bash', 'scripts/check_threat_model.sh', '.', CONTRACT],
    ['bash', 'scripts/check_precision_gate.sh', '.', CONTRACT],
    ['bash', 'scripts/check_ceilings.sh'],
]


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--gates', action='store_true')
    p.add_argument('--sdacha', action='store_true')
    args = p.parse_args()
    runtime = ROOT / 'tmp/273-acceptance-runtime'
    runtime.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1',
               SDACHA_TIMEOUT_SEK=os.environ.get('SDACHA_TIMEOUT_SEK', '900'),
               SDACHA_BUDZHET_SEK=os.environ.get('SDACHA_BUDZHET_SEK', '2400'))
    validator = env.get('VALIDATE_STD_SHELLCHECK')
    if not validator:
        candidate = Path.home() / '.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck'
        if candidate.is_file():
            env['VALIDATE_STD_SHELLCHECK'] = str(candidate)
    commands = [] if args.gates or args.sdacha else [B + ['--record'], B + ['--forward'],
                                                    B + ['--regression-v3', '--reference']]
    commands += ([['bash', 'scripts/check_sdacha.sh', '.', CONTRACT, '--run']]
                 if args.sdacha else GATES)
    records = []
    for command in commands:
        with tempfile.TemporaryDirectory(prefix='door-', dir=runtime) as scratch:
            started = time.monotonic()
            result = subprocess.run(command, cwd=ROOT, env=dict(env, TMPDIR=scratch), capture_output=True)
            row = {'command': command, 'rc': result.returncode, 'seconds': time.monotonic() - started,
                   'stdout': result.stdout.decode(errors='replace'), 'stderr': result.stderr.decode(errors='replace')}
            records.append(row)
            print('CHECK', json.dumps(row), flush=True)
    path = HERE / ('sdacha-checks.json' if args.sdacha else 'gates.json' if args.gates else 'checks.json')
    path.write_text(json.dumps({'root': str(ROOT), 'records': records}, ensure_ascii=False, indent=2) + '\n')
    if not args.gates and not args.sdacha:
        (HERE / 'gates.json').write_text(json.dumps(
            {'root': str(ROOT), 'records': records[-len(GATES):]}, ensure_ascii=False, indent=2) + '\n')
    return int(any(row['rc'] != 0 for row in records))


if __name__ == '__main__':
    sys.exit(main())
