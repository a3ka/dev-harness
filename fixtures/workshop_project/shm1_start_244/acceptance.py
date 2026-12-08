#!/usr/bin/env python3
"""Assigned checks, sequential, raw rc and both complete streams retained."""
import argparse
import os
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CONTRACT = 'contracts/244-shm1-model-ne-zapiraet-start.md'
RUNNER = 'fixtures/workshop_project/shm1_start_244/red_shm1_start_244.sh'
CHECKS = [('catalog', ['bash', RUNNER, '--catalog'], 0),
          ('syntax', ['bash', RUNNER, '--sintaksis'], 0),
          ('model', ['bash', RUNNER, '--model'], 0),
          ('stabs', ['bash', RUNNER, '--stabs'], 0),
          ('production-before', ['bash', RUNNER, '--repo', '.'], 1),
          ('context', ['python3', '-B', str(HERE / 'context.py')], 0),
          ('ceilings', ['bash', 'scripts/check_ceilings.sh', '.'], 0),
          ('spec', ['bash', 'scripts/check_spec_ready.sh', '.', CONTRACT], 0),
          ('grammar', ['bash', 'scripts/check_provodka.sh', '--grammar', '.', CONTRACT], 0),
          ('wiring', ['bash', 'scripts/check_provodka.sh', '.', CONTRACT], 0)]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--submission', action='store_true')
    parser.add_argument('--form', action='store_true')
    args = parser.parse_args()
    environment = os.environ.copy()
    environment.update(TMPDIR=str(ROOT / 'tmp/j'), SDACHA_TIMEOUT_SEK='900',
                       SDACHA_BUDZHET_SEK='1800', PYTHONDONTWRITEBYTECODE='1')
    checks = [('submission', ['bash', 'scripts/check_sdacha.sh', '.', CONTRACT, '--run'], 0)] if args.submission else CHECKS[6:] if args.form else CHECKS
    with (HERE / 'evidence.txt').open('ab' if args.submission or args.form else 'wb') as evidence:
        for name, command, expected in checks:
            evidence.write(('COMMAND ' + ' '.join(command) + '\n').encode())
            try:
                p = subprocess.run(command, cwd=ROOT, env=environment, capture_output=True, timeout=3600)
                rc, stdout, stderr = p.returncode, p.stdout, p.stderr
            except subprocess.TimeoutExpired as error:
                rc, stdout, stderr = 2, error.stdout or b'', error.stderr or b''
                stderr += b'\nNOT_IMPLEMENTED: ACCEPTANCE_TIMEOUT\n'
            evidence.write(('RAW_RC ' + str(rc) + '\nSTDOUT\n').encode())
            evidence.write(stdout)
            evidence.write(b'\nSTDERR\n' + stderr + b'\nEND_COMMAND\n\n')
            evidence.flush()
            ok = rc == expected
            if name == 'production-before':
                required = ('trace-other', 'session-model', 'session-cache', 'session-installation',
                            'launch-check', 'loop-refusal', 'role-gate')
                ok = ok and all(('RED ' + case + '\n').encode() in stdout for case in required)
                ok = ok and b'NOT_IMPLEMENTED' not in stderr
            print(name, 'RAW_RC', rc, 'EXPECTED', expected, flush=True)
            if not ok:
                return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
