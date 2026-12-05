#!/usr/bin/env python3
"""Прогоны исправления Б-1 reviewer 181; raw rc не заменяется ожидаемым."""
import json
import os
from pathlib import Path
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[3]
FAMILY = 'fixtures/workshop_project/remont_dverej_181/'
B = ['bash', FAMILY + 'red_remont_181.sh']
COMMANDS = [
    ('model', B + ['--model'], 0),
    ('catalog', B + ['--catalog'], 0),
    ('syntax', B + ['--sintaksis'], 0),
    ('red-repo', B + ['--repo', '.'], 1),
    ('context', ['python3', '-B', FAMILY + 'context.py'], 0),
    ('ceilings', ['bash', 'scripts/check_ceilings.sh', '.'], 0),
    ('stabs', B + ['--stabs'], 0),
]


def main():
    logs = ROOT / 'tmp/evidence181-reviewer'
    logs.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1',
               SDACHA_TIMEOUT_SEK='900', SDACHA_BUDZHET_SEK='1800',
               VALIDATE_STD_SHELLCHECK='/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck')
    results = []
    for name, command, expected in COMMANDS:
        start = time.monotonic()
        p = subprocess.run(command, cwd=ROOT, env=env, capture_output=True, timeout=3500)
        seconds = round(time.monotonic() - start, 3)
        (logs / (name + '.stdout')).write_bytes(p.stdout)
        (logs / (name + '.stderr')).write_bytes(p.stderr)
        row = dict(name=name, command=command, rc=p.returncode, expected=expected, seconds=seconds)
        results.append(row)
        (logs / 'results.json').write_text(json.dumps(results, ensure_ascii=False, indent=2) + '\n')
        with (ROOT / FAMILY / 'evidence.txt').open('a') as evidence:
            evidence.write('\nCOMMAND ' + ' '.join(command) + '\nRAW_RC ' + str(p.returncode) + '\n')
            evidence.write('STDOUT\n' + p.stdout.decode() + 'STDERR\n' + p.stderr.decode())
        print(name, 'RAW_RC', p.returncode, 'EXPECTED', expected, 'SECONDS', seconds, flush=True)
        print(p.stdout.decode(), end='', flush=True)
        print(p.stderr.decode(), end='', flush=True)
        if p.returncode != expected:
            return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
