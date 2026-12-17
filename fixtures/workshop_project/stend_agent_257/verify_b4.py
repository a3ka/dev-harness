#!/usr/bin/env python3
"""Приёмка реализованного B4; историческая красная дверь включается явно."""
import argparse
import os
from pathlib import Path
import subprocess
import sys
import tempfile

import host_cases
import proxy_cases
import cli_cases
from probe import ALL_CASES, STABS

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
B = ['bash', str(HERE / 'red_stend_agent_257.sh')]
NEW = {*proxy_cases.CASES, *host_cases.CASES, host_cases.DOC_CASE}
COMMANDS = [
    ('repo', [*B, '--repo', '.'], 0),
    ('model', [*B, '--model'], 0),
    ('catalog', [*B, '--catalog'], 0),
    ('syntax', [*B, '--sintaksis'], 0),
    ('installation', [*B, '--installation'], 0),
    ('stabs', [*B, '--stabs'], 0),
    ('context', [sys.executable, '-B', str(HERE / 'context.py')], 0),
    ('hygiene', ['bash', str(HERE / 'hygiene.sh')], 0),
    ('spec', ['bash', 'scripts/check_spec_ready.sh', '.', 'contracts/257-stend-agent.md'], 0),
    ('grammar', ['bash', 'scripts/check_provodka.sh', '--grammar', '.', 'contracts/257-stend-agent.md'], 0),
]


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument('--before-implementation', action='store_true',
                       help='историческая авторская сдача B4: только клетки B4 красные')
    modes.add_argument('--before-i7', action='store_true',
                       help='до исправления Ф-1: ровно восемь дефектных CLI-входов красные')
    args = parser.parse_args(argv)
    commands = list(COMMANDS)
    if args.before_implementation:
        commands[0] = ('repo-b4-red', commands[0][1], 1)
    elif args.before_i7:
        commands[0] = ('repo-i7-red', commands[0][1], 1)
    failures = 0
    evidence = HERE / ('evidence-b4.txt' if args.before_implementation else
                       'evidence-i7.txt' if args.before_i7 else 'evidence-b4-after.txt')
    with evidence.open('w') as stream:
        for name, command, expected in commands:
            env = dict(os.environ, TMPDIR=tempfile.mkdtemp(prefix='agent257-b4-', dir='/tmp'),
                       PYTHONDONTWRITEBYTECODE='1', VALIDATE_STD_SHELLCHECK=os.environ.get(
                           'VALIDATE_STD_SHELLCHECK', '/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck'))
            result = subprocess.run(command, cwd=ROOT, env=env, capture_output=True, text=True, timeout=1800)
            valid = result.returncode == expected
            rows = [line.split() for line in result.stdout.splitlines()]
            if name in ('repo', 'repo-b4-red', 'repo-i7-red', 'model'):
                cells = [row for row in rows if row[:1] == ['CELL']]
                reds = {row[1] for row in cells if row[2] == 'RED'}
                valid &= len(cells) == len(ALL_CASES) and {row[1] for row in cells} == set(ALL_CASES)
                expected_red = (NEW if name == 'repo-b4-red' else
                                cli_cases.BEFORE_RED if name == 'repo-i7-red' else set())
                valid &= reds == expected_red
                valid &= all(row[2] == ('RED' if row[1] in reds else 'GREEN') for row in cells)
                if name == 'repo-b4-red':
                    valid &= all(row[3:] == ['PROXY_COMPONENT_MISSING'] for row in cells if row[1] in proxy_cases.CASES)
                    valid &= all(row[3:] != ['SUBJECT_LOAD_FAILED'] for row in cells)
                if name == 'repo-i7-red':
                    for row in cells:
                        if row[1] in cli_cases.BEFORE_RED:
                            kind = 'INDEXERROR' if row[1].startswith('i7-service-') else 'ATTRIBUTEERROR'
                            valid &= (len(row) == 4 and
                                      {'CLI_STDERR_NOT_EMPTY', 'CLI_' + kind} <= set(row[3].split(',')))
            if name == 'stabs':
                stabs = [row for row in rows if row[:1] == ['STAB']]
                valid &= (len(stabs) == len(STABS) and {row[1] for row in stabs} == set(STABS) and
                          all(row[2:] == ['NAMED_RED', 'True', 'HONEST_NEIGHBOR', 'True'] for row in stabs))
            stream.write('DOOR ' + name + '\nCOMMAND ' + ' '.join(command) + '\n')
            stream.write('ENV TMPDIR=' + env['TMPDIR'] + ' PYTHONDONTWRITEBYTECODE=1 VALIDATE_STD_SHELLCHECK=' + env['VALIDATE_STD_SHELLCHECK'] + '\n')
            stream.write('STDOUT\n' + result.stdout + '\nSTDERR\n' + result.stderr + '\n')
            stream.write('RC ' + str(result.returncode) + ' EXPECTED ' + str(expected) + ' MATCH ' + str(bool(valid)) + '\n\n')
            stream.flush()
            failures += not valid
            print('DOOR', name, 'RC', result.returncode, 'EXPECTED', expected, 'MATCH', bool(valid), flush=True)
        stream.write('CELLS ' + str(len(ALL_CASES)) + ' NEW ' +
                     str(len(cli_cases.CASES) if args.before_i7 else len(NEW)) +
                     ' STABS ' + str(len(STABS)) + '\n')
        if args.before_i7:
            stream.write('I7_EXPECTED_RED ' + str(len(cli_cases.BEFORE_RED)) + '\n')
        stream.write('B4_AUTHOR_CHECK_FAILURES ' + str(failures) + '\n')
    print('CELLS', len(ALL_CASES), 'NEW', len(cli_cases.CASES) if args.before_i7 else len(NEW), 'STABS', len(STABS))
    if args.before_i7:
        print('I7_EXPECTED_RED', len(cli_cases.BEFORE_RED))
    print('B4_AUTHOR_CHECK_FAILURES', failures)
    return int(bool(failures))


if __name__ == '__main__':
    raise SystemExit(main())
