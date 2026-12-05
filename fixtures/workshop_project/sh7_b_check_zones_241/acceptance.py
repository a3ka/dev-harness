#!/usr/bin/env python3
"""Run the assignment's acceptance commands once, retaining raw rc and both streams."""
import os
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CONTRACT = 'contracts/241-sh7-b-check-zones-istorija.md'
RUNNER = 'fixtures/workshop_project/sh7_b_check_zones_241/red_sh7_b_241.sh'
CHECKS = [
    ('origin-transition', ['bash', RUNNER, '--origin-transition'], 0),
    ('catalog', ['bash', RUNNER, '--catalog'], 0),
    ('syntax', ['bash', RUNNER, '--sintaksis'], 0),
    ('model', ['bash', RUNNER, '--model'], 0),
    ('stabs', ['bash', RUNNER, '--stabs'], 0),
    ('production-before', ['bash', RUNNER, '--repo', '.'], 1),
    ('context', ['python3', '-B', str(HERE / 'context.py')], 0),
    ('ceilings', ['bash', 'scripts/check_ceilings.sh', '.'], 0),
    ('spec', ['bash', 'scripts/check_spec_ready.sh', '.', CONTRACT], 0),
    ('wiring', ['bash', 'scripts/check_provodka.sh', '.', CONTRACT], 0),
    ('precision', ['bash', 'scripts/check_precision_gate.sh', '.', CONTRACT], 0),
    ('submission', ['bash', 'scripts/check_sdacha.sh', '.', CONTRACT, '--run'], 0),
]


def main():
    environment = os.environ.copy()
    environment.update(SDACHA_TIMEOUT_SEK='900', SDACHA_BUDZHET_SEK='1800')
    bad = 0
    with (HERE / 'evidence.txt').open('wb') as evidence:
        for name, command, expected in CHECKS:
            evidence.write(('COMMAND ' + ' '.join(command) + '\n').encode())
            try:
                p = subprocess.run(command, cwd=ROOT, env=environment,
                                   capture_output=True, timeout=3600)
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
                ok = ok and b'RED history-zone ' in stdout and b'NOT_IMPLEMENTED' not in stderr
            print(name, 'RAW_RC', rc, 'EXPECTED', expected, flush=True)
            bad += not ok
            # Do not pay for the single full submission pass on a known-red prerequisite.
            if bad:
                return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
