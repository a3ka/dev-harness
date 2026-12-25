#!/usr/bin/env python3
"""Run assigned doors serially and retain their unabridged stdout/stderr/rc."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys

import catalog

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
B = ['bash', str(HERE / 'red_fast_object_transfer_274.sh')]
COMMANDS = {
    'repo-before': (B + ['--repo', str(ROOT)], 1),
    'model': (B + ['--model'], 0),
    'stabs': (B + ['--stabs'], 0),
    'catalog': (B + ['--catalog'], 0),
    'sintaksis': (B + ['--sintaksis'], 0),
    'forward': (B + ['--forward'], 0),
    'context': (['python3', '-B', str(HERE / 'context.py')], 0),
    'spec': (['bash', 'scripts/check_spec_ready.sh', '.', catalog.CONTRACT], 0),
    'grammar': (['bash', 'scripts/check_provodka.sh', '--grammar', '.', catalog.CONTRACT], 0),
    'threat': (['bash', 'scripts/check_threat_model.sh', '.', catalog.CONTRACT], 0),
    'precision': (['bash', 'scripts/check_precision_gate.sh', '.', catalog.CONTRACT], 0),
    'sdacha': (['bash', 'scripts/check_sdacha.sh', '.', catalog.CONTRACT, '--run'], 0),
}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--only', choices=list(COMMANDS), action='append')
    args = parser.parse_args()
    saved = HERE / 'evidence.json'
    data = json.loads(saved.read_text()) if saved.exists() else {}
    scratch = ROOT / 'tmp/274-evidence'
    scratch.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ, TMPDIR=str(scratch), PYTHONDONTWRITEBYTECODE='1',
               VALIDATE_STD_SHELLCHECK='/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck',
               SDACHA_TIMEOUT_SEK='1200', SDACHA_BUDZHET_SEK='3600')
    failed = False
    for name in args.only or COMMANDS:
        command, expected = COMMANDS[name]
        process = subprocess.run(['nice', '-n', '10', *command], cwd=ROOT, env=env,
                                 capture_output=True, text=True)
        record = {'command': command, 'cwd': str(ROOT), 'expected_rc': expected,
                  'rc': process.returncode, 'stdout': process.stdout, 'stderr': process.stderr}
        if name in data:
            record['previous'] = data[name]
        data[name] = record
        saved.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
        print('CHECK', name, 'RAW_RC', process.returncode, 'EXPECTED', expected, flush=True)
        print(process.stdout, end='', flush=True)
        print(process.stderr, end='', file=sys.stderr, flush=True)
        if process.returncode != expected:
            failed = True
            break
    return int(failed)


if __name__ == '__main__':
    sys.exit(main())
