#!/usr/bin/env python3
"""Sequential author doors; raw evidence is generated, never hand edited."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile

from probe import ALL_CASES, STABS

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
B = ['bash', str(HERE / 'red_stend_agent_257.sh')]
CONTRACT = 'contracts/257-stend-agent.md'
COMMANDS = [
    ('model', [*B, '--model'], 0),
    ('stabs', [*B, '--stabs'], 0),
    ('catalog', [*B, '--catalog'], 0),
    ('syntax', [*B, '--sintaksis'], 0),
    ('repo-red', [*B, '--repo', str(ROOT)], 1),
    ('installation-before', [*B, '--installation'], 1),
    ('live-without-env', [*B, '--live'], 2),
    ('context', [sys.executable, '-B', str(HERE / 'context.py')], 0),
    ('hygiene', ['bash', str(HERE / 'hygiene.sh')], 0),
    ('spec', ['bash', str(ROOT / 'scripts/check_spec_ready.sh'), str(ROOT), CONTRACT], 0),
    ('grammar', ['bash', str(ROOT / 'scripts/check_provodka.sh'), '--grammar', str(ROOT), CONTRACT], 0),
    ('threat', ['bash', str(ROOT / 'scripts/check_threat_model.sh'), str(ROOT), CONTRACT], 0),
    ('precision', ['bash', str(ROOT / 'scripts/check_precision_gate.sh'), str(ROOT), CONTRACT], 0),
]


def main():
    sdacha = sys.argv[1:] == ['--sdacha']
    if sys.argv[1:] and not sdacha:
        raise SystemExit('usage: verify.py [--sdacha]')
    commands = [('sdacha', ['bash', str(ROOT / 'scripts/check_sdacha.sh'), str(ROOT), CONTRACT, '--run'], 0)] if sdacha else COMMANDS
    evidence = HERE / ('evidence-sdacha.txt' if sdacha else 'evidence.txt')
    failures = 0
    with evidence.open('w') as stream:
        for name, command, expected in commands:
            # Every heavy command has a fresh TMPDIR outside /home/harness.
            env = dict(os.environ, TMPDIR=tempfile.mkdtemp(prefix='agent257-check-', dir='/tmp'),
                       PYTHONDONTWRITEBYTECODE='1')
            result = subprocess.run(command, cwd=ROOT, env=env, capture_output=True, text=True, timeout=1800)
            stream.write('DOOR ' + name + '\nCOMMAND ' + ' '.join(command) + '\n')
            stream.write('STDOUT\n' + result.stdout + '\nSTDERR\n' + result.stderr + '\n')
            stream.write('RC ' + str(result.returncode) + ' EXPECTED ' + str(expected) + '\n\n')
            stream.flush()
            valid = result.returncode == expected
            if name == 'repo-red':
                rows = [line.split() for line in result.stdout.splitlines() if line.startswith('CELL ')]
                reds = {row[1] for row in rows if row[2:] == ['RED', 'SUBJECT_MISSING']}
                valid &= len(rows) == len(ALL_CASES) and reds == set(ALL_CASES)
                stream.write('EXACT_RED ' + repr(sorted(reds)) + '\n')
                print('EXACT_RED', len(reds), 'EXPECTED', len(ALL_CASES), flush=True)
            if name == 'stabs':
                rows = [line.split() for line in result.stdout.splitlines() if line.startswith('STAB ')]
                valid &= (len(rows) == len(STABS) and {row[1] for row in rows} == set(STABS) and
                          all(row[2:] == ['NAMED_RED', 'True', 'HONEST_NEIGHBOR', 'True'] for row in rows))
            if name == 'live-without-env':
                valid &= result.stdout == 'NOT_RUN: NEEDS_ENV: AGENT_ENV\n' and result.stderr == ''
            failures += not valid
            print('DOOR', name, 'RC', result.returncode, 'EXPECTED', expected, 'MATCH', bool(valid), flush=True)
        stream.write('AUTHOR_CHECK_FAILURES ' + str(failures) + '\n')
    print('AUTHOR_CHECK_FAILURES', failures)
    return int(bool(failures))


if __name__ == '__main__':
    raise SystemExit(main())
