#!/usr/bin/env python3
"""Explicit assignment verification, raw channels and independent executed-cell census."""
import argparse
import json
import os
from pathlib import Path
import subprocess

import cases
import reference as ref

HERE = Path(__file__).resolve().parent
CARD = 'contracts/269-sharing-b11m-determinizm.md'
B = ['bash', 'fixtures/workshop_project/sharing_b11m_269/red_sharing_b11m_269.sh']


def main():
    p = argparse.ArgumentParser()
    p.add_argument('stage', choices=('battery', 'forms', 'final'))
    args = p.parse_args()
    scratch = ref.ROOT / 'tmp/j'
    scratch.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ, TMPDIR=str(scratch), PYTHONDONTWRITEBYTECODE='1',
        VALIDATE_STD_SHELLCHECK='/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck',
        SDACHA_TIMEOUT_SEK='1200', SDACHA_BUDZHET_SEK='3000')
    if args.stage == 'battery':
        commands = [('baseline', B + ['--measure-baseline'], 0), ('model', B + ['--model'], 0),
            ('stabs', B + ['--stabs'], 0), ('catalog', B + ['--catalog'], 0),
            ('syntax', B + ['--sintaksis'], 0), ('production', B + ['--repo', '.'], 1),
            ('context', ['bash', str(HERE / 'check_context.sh')], 0)]
    elif args.stage == 'forms':
        commands = [(name, ['bash', 'scripts/' + name + '.sh', *argv], 0) for name, argv in (
            ('check_spec_ready', ['.', CARD]), ('check_provodka', ['--grammar', '.', CARD]),
            ('check_threat_model', ['.', CARD]), ('check_precision_gate', ['.', CARD]))]
        commands.append(('provodka-done', ['bash', 'scripts/check_provodka.sh', '.', CARD], 0))
    else:
        commands = [('sdacha', ['bash', 'scripts/check_sdacha.sh', '.', CARD, '--run'], 0)]
    path = HERE / 'evidence.json'
    evidence = json.loads(path.read_text()) if path.exists() else []
    failures = 0
    for name, argv, expected in commands:
        command = ['nice', '-n', '10', *argv]
        result = subprocess.run(command, cwd=ref.ROOT, env=env, capture_output=True, text=True, timeout=3500)
        row = {'stage': args.stage, 'name': name, 'argv': command, 'rc': result.returncode,
               'expected_rc': expected, 'stdout': result.stdout, 'stderr': result.stderr}
        evidence.append(row)
        path.write_text(json.dumps(evidence, ensure_ascii=False, indent=2) + '\n')
        print(json.dumps(row, ensure_ascii=False), flush=True)
        failures += result.returncode != expected
        if name in ('model', 'production'):
            marks = [line.split()[:2] for line in result.stdout.splitlines() if line.startswith(('RED ', 'GREEN '))]
            names = [cell for _, cell in marks]
            reds = {cell for color, cell in marks if color == 'RED'}
            valid = len(names) == len(set(names)) == len(cases.CELLS) and set(names) == set(cases.CELLS)
            valid = valid and reds == (cases.BEFORE_RED if name == 'production' else set())
            print('INDEPENDENT_CENSUS', name, 'CELLS', len(names), 'REDS', len(reds), 'MATCH', valid, flush=True)
            failures += not valid
    print('COMMANDS', len(commands), 'FAILURES', failures, flush=True)
    return int(bool(failures))


if __name__ == '__main__':
    raise SystemExit(main())
