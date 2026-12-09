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
        ('Model', W + ['--model']),
        ('Stabs', W + ['--stabs']),
        ('Production', W + ['--repo', str(ROOT)]),
        ('Catalog', W + ['--catalog']),
        ('Syntax', W + ['--sintaksis']),
        ('Context', ['python3', '-B', str(HERE / 'context.py')]),
    ]
    header = '''229 v3 — grafts repair acceptance (private Git worlds, sequential)
BASE: f6d2b10752f38e86f2fb5dc822da34faddbfaa07
Environment: outer env -i; PATH inherited explicitly; HOME=<cwd>/tmp/h;
TMPDIR=<cwd>/tmp/t; LANG=C.UTF-8; VALIDATE_STD_SHELLCHECK pinned to
validators/shellcheck/0.11.0/shellcheck.

Source: Adv229b, origin/wip/229/adversary-b:
verdicts/adversary/contracts-229-impl-v1-vyzov1.md; owner decision R-0833.
Production already disables grafts. The former battery missed removal of
GIT_GRAFT_FILE=/dev/null; that reported failure is not rerun as confirmation.
Each new cell publishes an unrelated tip and creates a parentless unpublished
grant. Only grafts make the grant an ancestor of the unchanged trusted tip.
Default .git/info/grafts and explicit GIT_GRAFT_FILE are independent inputs.
Before the subject, real Git proves isolated ancestry rc 1, attacked ancestry
rc 0, unchanged origin/main, and absence of refs/replace. Expected door result:
rc 1 OBJECT_UZHE_SUZHEN: ARBITRATION_REQUIRED, no START, unchanged ledger.
The grafts-env-enabled mutant must instead expose rc 0/PUSCHEM on each input.
Honest neighbor grant-interruption must remain green on the same mutant.

NE ZASHCHISHCHAET / НЕ ЗАЩИЩАЕТ: local rewriting of
refs/remotes/origin/main by update-ref or symlink can publish an otherwise
unpublished authorization to the local trusted projection. Compromise of that
projection is outside the frozen threat boundary; catcher: reviewer/CI and
the station isolation boundary, not these grafts cells.
Cognitive-only residual: reviewer RELEASE verdikt_zakommiten on the same
OBJECT does not block critic admission because accounting is role-addressed.
Catcher of broader interpretation of the frozen prose: reviewer/arbiter.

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
