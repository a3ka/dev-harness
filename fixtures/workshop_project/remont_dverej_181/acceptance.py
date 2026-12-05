#!/usr/bin/env python3
"""Предписанные авторские прогоны 181; raw rc не заменяется ожидаемым."""
import json
import os
from pathlib import Path
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[3]
FAMILY = 'fixtures/workshop_project/remont_dverej_181/'
CONTRACT = 'contracts/181-remont-dverej-sdachi-done.md'
B = ['bash', FAMILY + 'red_remont_181.sh']
COMMANDS = [
    ('syntax', B + ['--sintaksis'], 0),
    ('catalog', B + ['--catalog'], 0),
    ('red-map', B + ['--repo', '.', '--door', 'map'], 1),
    ('red-done', B + ['--repo', '.', '--door', 'done'], 1),
    ('red-consumer', B + ['--repo', '.', '--door', 'consumer'], 1),
    ('model', B + ['--model'], 0),
    ('stabs', B + ['--stabs'], 0),
    ('ceilings', ['bash', 'scripts/check_ceilings.sh', '.'], 0),
    ('spec', ['bash', 'scripts/check_spec_ready.sh', '.', CONTRACT], 0),
    ('wiring', ['bash', 'scripts/check_provodka.sh', '.', CONTRACT], 0),
    ('precision', ['bash', 'scripts/check_precision_gate.sh', '.', CONTRACT], 0),
    ('context', [FAMILY + 'context.py'], 0),
    ('sdacha', ['bash', 'scripts/check_sdacha.sh', '.', CONTRACT, '--run'], 0),
    ('precritic', ['bash', 'scripts/pre_critic.sh', CONTRACT], 0),
    ('sources', ['bash', 'scripts/check_project_sources.sh', '--repo', '.', '--contract', CONTRACT, '--stage', 'done'], 0),
]


def main():
    logs = ROOT / 'tmp/evidence181'
    logs.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1',
               SDACHA_TIMEOUT_SEK='900', SDACHA_BUDZHET_SEK='1800',
               VALIDATE_STD_SHELLCHECK='/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck')
    results = []
    for name, command, expected in COMMANDS:
        start = time.monotonic()
        p = subprocess.run(command, cwd=ROOT, env=env, capture_output=True, timeout=1800)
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
