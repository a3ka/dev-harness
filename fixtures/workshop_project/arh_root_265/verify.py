#!/usr/bin/env python3
"""Sequential author commands, raw outputs and independent cell census."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys

import cases
import reference

ROOT = reference.ROOT
HERE = Path(__file__).resolve().parent
CARD = 'contracts/265-arh-model-registry-root.md'
B = ['bash', 'fixtures/workshop_project/arh_root_265/red_arh_root_265.sh']


def main():
    p = argparse.ArgumentParser()
    p.add_argument('stage', choices=('battery', 'forms', 'final'))
    a = p.parse_args()
    scratch = ROOT / 'tmp/j'
    scratch.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ, TMPDIR=str(scratch), PYTHONDONTWRITEBYTECODE='1',
               VALIDATE_STD_SHELLCHECK='/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck',
               SDACHA_TIMEOUT_SEK='1200', SDACHA_BUDZHET_SEK='1800')
    commands = []
    if a.stage == 'battery':
        commands = [('model', B + ['--model'], 0), ('stabs', B + ['--stabs'], 0),
                    ('catalog', B + ['--catalog'], 0), ('syntax', B + ['--sintaksis'], 0),
                    ('production-before', B + ['--repo', '.'], 1),
                    ('context', ['bash', str(HERE / 'check_context.sh')], 0)]
    elif a.stage == 'forms':
        commands = [(name, ['bash', 'scripts/' + name + '.sh', *args], expected) for name, args, expected in (
            ('check_spec_ready', ['.', CARD], 0), ('check_provodka', ['--grammar', '.', CARD], 0),
            ('check_threat_model', ['.', CARD], 0), ('check_precision_gate', ['.', CARD], 0))]
    else:
        commands = [('sdacha', ['bash', 'scripts/check_sdacha.sh', '.', CARD, '--run'], 0),
                    ('full-provodka-before', ['bash', 'scripts/check_provodka.sh', '.', CARD], 1)]
    evidence = json.loads((HERE / 'evidence.json').read_text()) if (HERE / 'evidence.json').exists() else []
    failures = 0
    for name, argv, expected in commands:
        command = ['nice', '-n', '10', *argv]
        result = subprocess.run(command, cwd=ROOT, env=env, capture_output=True, text=True, timeout=3600)
        row = {'stage': a.stage, 'name': name, 'argv': command, 'rc': result.returncode,
               'expected_rc': expected, 'stdout': result.stdout, 'stderr': result.stderr}
        evidence.append(row)
        (HERE / 'evidence.json').write_text(json.dumps(evidence, ensure_ascii=False, indent=2) + '\n')
        print(json.dumps(row, ensure_ascii=False), flush=True)
        failures += result.returncode != expected
        if name in ('model', 'production-before'):
            marks = [line.split()[:2] for line in result.stdout.splitlines()
                     if line.startswith(('RED ', 'GREEN '))]
            names = [name for _, name in marks]
            reds = {name for color, name in marks if color == 'RED'}
            ok = len(names) == len(set(names)) == len(cases.CELLS) and set(names) == set(cases.CELLS)
            ok = ok and reds == (cases.BEFORE_RED if name == 'production-before' else set())
            print('INDEPENDENT_CENSUS', name, 'CELLS', len(names), 'RED', len(reds), 'MATCH', ok, flush=True)
            failures += not ok
    print('COMMANDS', len(commands), 'FAILURES', failures)
    return int(bool(failures))


if __name__ == '__main__':
    raise SystemExit(main())
