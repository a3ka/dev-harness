#!/usr/bin/env python3
"""Run named acceptance commands sequentially and retain their raw channels/codes."""
import argparse
import ast
import json
import os
from pathlib import Path
import subprocess

import cases
import lock
import reference

ROOT = reference.ROOT
HERE = Path(__file__).resolve().parent
CARD = 'contracts/268-fast-sudja-slitaya-golova.md'
B = ['bash', 'fixtures/workshop_project/fast_sudja_slitaya_268/red_fast_sudja_slitaya_268.sh']


def independent_counts():
    literals = []
    for path in ('cases.py', 'lock.py'):
        tree = ast.parse((HERE / path).read_text())
        for node in tree.body:
            if isinstance(node, ast.Assign) and isinstance(node.value, ast.Dict):
                if any(isinstance(t, ast.Name) and t.id == 'CASES' for t in node.targets):
                    literals.append(ast.literal_eval(node.value))
    return 2 * sum(map(len, literals)) - len(cases.SINGLE_VARIANT_CASES)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('stage', choices=('battery', 'forms', 'final'))
    parser.add_argument('--only')
    parser.add_argument('--after-implementation', action='store_true')
    args = parser.parse_args()
    scratch = ROOT / 'tmp/j'
    scratch.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ, TMPDIR=str(scratch), PYTHONDONTWRITEBYTECODE='1',
               VALIDATE_STD_SHELLCHECK='/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck',
               SDACHA_TIMEOUT_SEK='1200', SDACHA_BUDZHET_SEK='2400')
    if args.stage == 'battery':
        commands = [('model', B + ['--model'], 0), ('stabs', B + ['--stabs'], 0),
                    ('catalog', B + ['--catalog'], 0), ('syntax', B + ['--sintaksis'], 0),
                    (('production-after', B + ['--repo', '.'], 0)
                     if args.after_implementation else
                     ('production-before', B + ['--repo', '.', '--before-implementation'], 0)),
                    ('mutations', B + ['--mutations'], 0),
                    ('context', ['bash', str(HERE / 'check_context.sh')], 0)]
    elif args.stage == 'forms':
        commands = [(name, ['bash', 'scripts/' + name + '.sh', *argv], 0) for name, argv in (
            ('check_spec_ready', ['.', CARD]), ('check_provodka', ['--grammar', '.', CARD]),
            ('check_threat_model', ['.', CARD]), ('check_precision_gate', ['.', CARD]),
            ('check_predposylki', ['.', CARD]), ('check_ceilings', ['.']))]
    else:
        commands = [('future-refs', ['bash', str(HERE / 'check_context.sh'), '--future-refs'], 0),
                    ('sdacha', ['bash', 'scripts/check_sdacha.sh', '.', CARD, '--run'], 0)]
    if args.only:
        commands = [c for c in commands if c[0] == args.only]
    if not commands:
        parser.error('empty command selection')
    path = HERE / 'evidence.json'
    evidence = json.loads(path.read_text()) if path.exists() else []
    failures = 0
    for name, argv, expected in commands:
        command = ['nice', '-n', '10', *argv]
        result = subprocess.run(command, cwd=ROOT, env=env, capture_output=True, text=True, timeout=3600)
        row = dict(stage=args.stage, name=name, argv=command, rc=result.returncode,
                   expected_rc=expected, stdout=result.stdout, stderr=result.stderr)
        evidence.append(row)
        path.write_text(json.dumps(evidence, ensure_ascii=False, indent=2) + '\n')
        print(json.dumps(row, ensure_ascii=False), flush=True)
        failures += result.returncode != expected
        if name in ('model', 'production-before', 'production-after'):
            marks = [line.split()[:2] for line in result.stdout.splitlines()
                     if line.startswith(('RED ', 'GREEN '))]
            names = [cell for _, cell in marks]
            reds = {cell for color, cell in marks if color == 'RED'}
            cells = cases.CELLS + lock.CELLS
            expected_red = cases.BEFORE_RED | lock.BEFORE_RED if name == 'production-before' else set()
            ok = len(names) == len(set(names)) == independent_counts() and set(names) == set(cells)
            ok = ok and reds == expected_red
            print('INDEPENDENT_CENSUS', name, 'CELLS', len(names), 'RED', len(reds), 'MATCH', ok, flush=True)
            failures += not ok
    print('COMMANDS', len(commands), 'FAILURES', failures)
    return int(bool(failures))


if __name__ == '__main__':
    raise SystemExit(main())
