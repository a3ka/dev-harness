#!/usr/bin/env python3
"""Explicit assignment checks; sequential nice runs with complete raw evidence."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import time

sys.dont_write_bytecode = True
import cases
import reference

HERE, ROOT = reference.HERE, reference.ROOT
FAMILY = 'fixtures/workshop_project/sudi_kvota_266/'
RUNNER = FAMILY + 'red_sudi_kvota_266.sh'
CARD = 'contracts/266-sudi-kvota-imenovannyj-otkaz.md'
COMMANDS = {
    'prepare': [('context-write', [sys.executable, '-B', FAMILY + 'context.py', '--write'], 0),
                ('runtime-source', [sys.executable, '-B', FAMILY + 'runtime_evidence.py', '--write'], 0)],
    'battery': [('model', ['bash', RUNNER, '--model'], 0),
                ('stabs', ['bash', RUNNER, '--stabs'], 0),
                ('catalog', ['bash', RUNNER, '--catalog'], 0),
                ('syntax', ['bash', RUNNER, '--sintaksis'], 0),
                ('repo-before', ['bash', RUNNER, '--repo', '.'], 1),
                ('context', ['bash', FAMILY + 'check_context.sh'], 0),
                ('forward', ['bash', FAMILY + 'check_context.sh', '--forward'], 0)],
    'forms': [(label, ['bash', 'scripts/' + filename, *argv], 0) for label, filename, argv in (
        ('spec', 'check_spec_ready.sh', ['.', CARD]),
        ('grammar', 'check_provodka.sh', ['--grammar', '.', CARD]),
        ('threat', 'check_threat_model.sh', ['.', CARD]),
        ('precision', 'check_precision_gate.sh', ['.', CARD]))],
    'sdacha': [('sdacha', ['bash', 'scripts/check_sdacha.sh', '.', CARD, '--run'], 0)],
}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('stage', choices=COMMANDS)
    parser.add_argument('--only', help='comma-separated gate labels for an addressed repair')
    args = parser.parse_args()
    selected = args.only.split(',') if args.only else [row[0] for row in COMMANDS[args.stage]]
    if not selected or not set(selected).issubset({row[0] for row in COMMANDS[args.stage]}):
        parser.error('unknown/empty gate selection')
    (ROOT / 'tmp/j').mkdir(parents=True, exist_ok=True)
    env = {**os.environ, 'TMPDIR': str(ROOT / 'tmp/j'), 'PYTHONDONTWRITEBYTECODE': '1',
        'VALIDATE_STD_SHELLCHECK': '/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck',
        'SDACHA_TIMEOUT_SEK': '1200', 'SDACHA_BUDZHET_SEK': '3600'}
    path = HERE / 'evidence.json'
    records = json.loads(path.read_text()) if path.exists() else []
    failures = 0
    for name, argv, expected in COMMANDS[args.stage]:
        if name not in selected:
            continue
        start = time.monotonic()
        record = {'stage': args.stage, 'name': name, 'argv': ['nice', '-n', '10', *argv], 'expected_rc': expected}
        try:
            result = subprocess.run(record['argv'], cwd=ROOT, env=env, capture_output=True, text=True, timeout=3600)
            record.update(rc=result.returncode, stdout=result.stdout, stderr=result.stderr)
        except subprocess.TimeoutExpired as error:
            record.update(rc=124, stdout=error.stdout.decode() if isinstance(error.stdout, bytes) else error.stdout or '',
                          stderr=error.stderr.decode() if isinstance(error.stderr, bytes) else error.stderr or '')
        record['seconds'] = round(time.monotonic() - start, 3)
        failures += record['rc'] != expected
        if name in ('model', 'repo-before'):
            emitted = [line.split()[1] for line in record['stdout'].splitlines() if line.startswith('CELL ')]
            record['independent_cell_census'] = len(emitted)
            record['independent_red_cells'] = [line.split()[1] for line in record['stdout'].splitlines() if line.startswith('CELL ') and line.split()[2] == 'RED']
            if emitted != list(cases.CASES) or len(set(emitted)) != len(cases.CASES):
                record['instrument_error'] = 'EXECUTED_CATALOG_DIFFERS'
                failures += 1
        records.append(record)
        path.write_text(json.dumps(records, ensure_ascii=False, indent=2) + '\n')
        print(name, 'RC', record['rc'], 'EXPECTED', expected, 'SECONDS', record['seconds'], flush=True)
        if record['rc'] != expected:
            print(record['stdout'], record['stderr'], flush=True)
    return int(bool(failures))


if __name__ == '__main__':
    raise SystemExit(main())
