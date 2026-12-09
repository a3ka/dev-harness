#!/usr/bin/env python3
"""Record the requested repair controls sequentially; production runs only once."""
from pathlib import Path
import subprocess
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
W = ['bash', str(HERE / 'red_judges_policy_229.sh')]


def main():
    commands = [
        ('Catalog', W + ['--catalog']),
        ('Syntax', W + ['--sintaksis']),
        ('Context', ['python3', '-B', str(HERE / 'context.py')]),
        ('Model', W + ['--model']),
        ('Stabs', W + ['--stabs']),
        ('Production-red-repair', ['python3', '-B', str(HERE / 'production_red_v3.py')]),
    ]
    header = '''229 v3 — repair acceptance (private Git worlds, sequential)
BASE: b337578df7105b96bb24ebe539009f980b24dc2e
Environment: outer env -i; PATH inherited explicitly; HOME=TMPDIR external scratch;
LANG=C.UTF-8; VALIDATE_STD_SHELLCHECK pinned to validators/shellcheck/0.11.0/shellcheck.

BEFORE REPAIR (historical, not this run): Adv229a reported 162 cells green,
56 stabs / 77 links / 0 live, while replace / two grant lines / CRLF / duplicate
key caused unauthorized START. ownerDecision type-only mutant escaped grant-malformed.
Source: verdicts/adversary/contracts-229-impl-v1-vyzov1.md on origin/wip/229/adversary.

Interpretation: exactly eight structural fields forbids duplicate JSON members,
even equal-valued repeated t; object_pairs_hook must check member uniqueness before
conversion to dict. No contract or production change is part of this repair.
Two-lines input has one canonical line and JUDGES_TECHNICAL_GRANT {}: counting
only exact canonical matches is insufficient. CRLF input is a raw Git commit;
replace input leaves the published object and origin/main unchanged. The owner
suffix is published canonically, isolating fullmatch from type/message checks.
Positive neighbor: grant-interruption, one LF line, R-0780/V-0339, unique keys,
no replacement. Each new mutant must keep that neighbor green.

CURRENT RESULTS (raw stdout/stderr and actual rc follow):
'''
    failed = False
    with (HERE / 'evidence.txt').open('w') as evidence:
        evidence.write(header)
        evidence.flush()
        for label, argv in commands:
            evidence.write('\nCOMMAND ' + label + ': ' + ' '.join(argv) + '\n')
            evidence.flush()
            result = subprocess.run(argv, cwd=ROOT, capture_output=True, timeout=3300)
            for stream, data in (('STDOUT', result.stdout), ('STDERR', result.stderr)):
                evidence.write(stream + '\n' + data.decode('utf-8', errors='backslashreplace'))
                evidence.write('\n')
            evidence.write('RC ' + str(result.returncode) + '\n')
            evidence.flush()
            sys.stdout.buffer.write(result.stdout)
            sys.stderr.buffer.write(result.stderr)
            print('REPAIR_COMMAND', label, 'RC', result.returncode, flush=True)
            failed |= result.returncode != 0
            if failed:
                return 1
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
