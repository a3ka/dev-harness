#!/usr/bin/env python3
"""Run the assignment's doors serially and retain their actual channels and rc."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import time

import catalog

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BATTERY = 'fixtures/workshop_project/doc_frozen_layout_275/red_doc_frozen_layout_275.sh'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--sdacha-only', action='store_true')
    args = parser.parse_args()
    commands = [] if args.sdacha_only else [
        (['bash', BATTERY, '--repo', '.'], 1),
        (['bash', BATTERY, '--model'], 0),
        (['bash', BATTERY, '--stabs'], 0),
        (['bash', BATTERY, '--catalog'], 0),
        (['bash', BATTERY, '--sintaksis'], 0),
        (['bash', BATTERY, '--forward'], 0),
        (['python3', '-B', 'fixtures/workshop_project/doc_frozen_layout_275/context.py'], 0),
        (['bash', 'scripts/check_spec_ready.sh', '.', catalog.CONTRACT], 0),
        (['bash', 'scripts/check_provodka.sh', '--grammar', '.', catalog.CONTRACT], 0),
        (['bash', 'scripts/check_threat_model.sh', '.', catalog.CONTRACT], 0),
        (['bash', 'scripts/check_precision_gate.sh', '.', catalog.CONTRACT], 0),
    ]
    commands.append((['bash', 'scripts/check_sdacha.sh', '.', catalog.CONTRACT, '--run'], 0))
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1', SDACHA_BUDZHET_SEK='3000',
               SDACHA_TIMEOUT_SEK='1500',
               VALIDATE_STD_SHELLCHECK='/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck')
    dest = HERE / 'evidence.json'
    data = json.loads(dest.read_text()) if args.sdacha_only and dest.exists() else []
    failed = False
    for command, expected in commands:
        start = time.monotonic()
        result = subprocess.run(command, cwd=ROOT, env=env, text=True, capture_output=True, timeout=3000)
        row = {'argv': command, 'cwd': str(ROOT), 'expected_rc': expected, 'rc': result.returncode,
               'stdout': result.stdout, 'stderr': result.stderr,
               'elapsed_seconds': round(time.monotonic() - start, 3)}
        data.append(row)
        dest.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
        print(json.dumps({'argv': command, 'expected_rc': expected, 'rc': result.returncode,
                          'elapsed_seconds': row['elapsed_seconds']}, ensure_ascii=False), flush=True)
        if result.returncode != expected:
            print(result.stdout + result.stderr, flush=True)
            failed = True
            break
    return int(failed)


if __name__ == '__main__':
    sys.exit(main())
