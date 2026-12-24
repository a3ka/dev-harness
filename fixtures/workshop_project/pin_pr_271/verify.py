#!/usr/bin/env python3
"""Assigned author checks only: preserve unedited channels and exact return codes."""
import ast
import json
import os
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CARD = 'contracts/271-pin-pr-podgotovka.md'
B = ['bash', 'fixtures/workshop_project/pin_pr_271/red_pin_pr_271.sh']


def main():
    temporary = ROOT / 'tmp/pin271'
    temporary.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1', TMPDIR=str(temporary),
               VALIDATE_STD_SHELLCHECK='/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck',
               SDACHA_TIMEOUT_SEK='900', SDACHA_BUDZHET_SEK='2400')
    commands = [(B + ['--repo', '.'], 1), (B + ['--model'], 0), (B + ['--stabs'], 0),
                (B + ['--catalog'], 0), (B + ['--sintaksis'], 0),
                (['bash', 'fixtures/workshop_project/pin_pr_271/parsing_hygiene.sh', '--model'], 0),
                (['bash', 'fixtures/workshop_project/pin_pr_271/check_context.sh'], 0),
                (['bash', 'fixtures/workshop_project/pin_pr_271/check_context.sh', '--future-refs'], 0)]
    commands.extend([(B + ['--repo', '.', '--case', 'revision-only'], 1),
                     (B + ['--model', '--case', 'revision-only'], 0),
                     (['bash', 'scripts/check_ceilings.sh', '.'], 0)])
    for gate, flags in [('check_spec_ready', []), ('check_provodka', ['--grammar']),
                        ('check_threat_model', []), ('check_precision_gate', []),
                        ('check_predposylki', [])]:
        commands.append((['bash', 'scripts/' + gate + '.sh', *flags, '.', CARD], 0))
    commands.append((['bash', 'scripts/check_sdacha.sh', '.', CARD, '--run'], 0))
    records, mismatches = [], []
    for argv, expected in commands:
        result = subprocess.run(argv, cwd=ROOT, env=env, capture_output=True, timeout=2500)
        row = {'argv': argv, 'cwd': str(ROOT), 'expected_rc': expected, 'rc': result.returncode,
               'stdout': result.stdout.decode(errors='replace'), 'stderr': result.stderr.decode(errors='replace')}
        records.append(row)
        # Persist after every door, including a failure, never invent a later green.
        (HERE / 'evidence.json').write_text(json.dumps({'checks': records}, ensure_ascii=False, indent=2) + '\n')
        print('RAW_RC', result.returncode, 'EXPECTED', expected, 'ARGV', json.dumps(argv), flush=True)
        if result.returncode != expected:
            print(row['stdout'], row['stderr'], flush=True)
            mismatches.append(argv)
    # Independent non-executing AST census, versus the executed catalog and model.
    source = ast.parse((HERE / 'probe.py').read_text())
    literals = {}
    for node in source.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name) \
                and node.targets[0].id in ('CASES', 'LINKS'):
            literals[node.targets[0].id] = ast.literal_eval(node.value)
    catalog = next(row for row in records if row['argv'] == B + ['--catalog'])
    payload, _ = json.JSONDecoder().raw_decode(catalog['stdout'])
    model = next(row for row in records if row['argv'] == B + ['--model'])
    count, mutations = len(literals['CASES']), len(literals['LINKS'])
    before = next(row for row in records if row['argv'] == B + ['--repo', '.'])
    red_lines = [line for line in before['stdout'].splitlines() if line.startswith('RED ')]
    before_exact = len(red_lines) == count and all(
        json.JSONDecoder().raw_decode(line.split(' ', 2)[2])[0] == ['MISSING_PRODUCTION']
        for line in red_lines)
    independent = count > 0 and mutations > 0 and set(payload['cells']) == set(literals['CASES']) \
        and set(payload['stabs']) == set(literals['LINKS']) \
        and model['stdout'].splitlines()[-1] == f'CELLS {count} FAILURES 0' and before_exact
    final = {'checks': records, 'independent_census': {
        'cells': count, 'stabs': mutations, 'matches': independent, 'before_exact': before_exact}}
    (HERE / 'evidence.json').write_text(json.dumps(final, ensure_ascii=False, indent=2) + '\n')
    print('INDEPENDENT_CENSUS', count, mutations, independent, flush=True)
    return int(bool(mismatches) or not independent)


if __name__ == '__main__':
    sys.exit(main())
