#!/usr/bin/env python3
"""243: explicitly assigned author gates, sequential raw evidence, no pre_critic."""
import json
import os
from pathlib import Path
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CONTRACT = 'contracts/243-sh5a-ci-required-checks.md'
BATTERY = 'fixtures/workshop_project/ci_required_checks_243/red_ci_required_checks_243.sh'
PREFIX = 'fixtures/workshop_project/ci_required_checks_243/'
COMMANDS = [
    (['bash', BATTERY, '--catalog'], 0),
    (['bash', BATTERY, '--sintaksis'], 0),
    (['bash', BATTERY, '--model'], 0),
    (['bash', BATTERY, '--stabs'], 0),
    (['bash', BATTERY, '--repo', '.'], 1),
    ([PREFIX + 'context.py'], 0),
    ([PREFIX + 'measure.py'], 0),
    (['bash', 'scripts/check_ceilings.sh', '.'], 0),
    (['bash', 'scripts/check_spec_ready.sh', '.', CONTRACT], 0),
    (['bash', 'scripts/check_provodka.sh', '.', CONTRACT], 0),
    (['bash', 'scripts/check_precision_gate.sh', '.', CONTRACT], 0),
    (['bash', 'scripts/check_sdacha.sh', '.', CONTRACT, '--run'], 0),
]


def main():
    env = os.environ.copy()
    env.update(TMPDIR=str(ROOT / 'tmp/j'), PYTHONDONTWRITEBYTECODE='1',
               SDACHA_TIMEOUT_SEK='900', SDACHA_BUDZHET_SEK='1800',
               VALIDATE_STD_SHELLCHECK='/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck')
    (ROOT / 'tmp/j').mkdir(parents=True, exist_ok=True)
    failures = 0
    corrections = sys.argv[1:] == ['--corrections']
    commands = COMMANDS[:8] if corrections else COMMANDS
    start = int(sys.argv[1]) if len(sys.argv) == 2 and not corrections else 0
    with (HERE / 'evidence.txt').open('a' if start or corrections else 'w') as log:
        for command, expected in commands[start:]:
            started = time.monotonic()
            result = subprocess.run(command, cwd=ROOT, env=env, capture_output=True, timeout=1900)
            row = dict(command=command, expected=expected, rc=result.returncode,
                       seconds=round(time.monotonic() - started, 3))
            log.write(json.dumps(row, ensure_ascii=False) + '\nSTDOUT\n' + result.stdout.decode('utf-8', 'replace')
                      + '\nSTDERR\n' + result.stderr.decode('utf-8', 'replace') + '\nEND\n')
            log.flush()
            print(json.dumps(row, ensure_ascii=False), flush=True)
            if result.returncode != expected:
                failures += 1
                print(result.stdout.decode('utf-8', 'replace'), result.stderr.decode('utf-8', 'replace'), flush=True)
                # A broken honest control must be fixed before running mutation/paid gates.
                break
    return int(bool(failures))


if __name__ == '__main__':
    sys.exit(main())
