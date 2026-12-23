#!/usr/bin/env python3
"""Sequential author commands with raw return codes, not inferred green."""
import argparse
import json
import os
from pathlib import Path
import subprocess

import cases
import reference

ROOT = reference.ROOT
HERE = Path(__file__).resolve().parent
CARD = 'contracts/267-incr-okno-merge-base.md'
B = ['bash', 'fixtures/workshop_project/incr_merge_base_267/red_incr_merge_base_267.sh']


def main():
    p = argparse.ArgumentParser()
    p.add_argument('stage', choices=('battery', 'forms', 'final'))
    a = p.parse_args()
    scratch = ROOT / 'tmp/j'
    scratch.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ, TMPDIR=str(scratch), PYTHONDONTWRITEBYTECODE='1',
               VALIDATE_STD_SHELLCHECK='/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck',
               SDACHA_TIMEOUT_SEK='900', SDACHA_BUDZHET_SEK='2400')
    if a.stage == 'battery':
        commands = [('model', B + ['--model'], 0), ('stabs', B + ['--stabs'], 0),
                    ('catalog', B + ['--catalog'], 0), ('syntax', B + ['--sintaksis'], 0),
                    ('production-after', B + ['--repo', '.'], 0),
                    ('context', ['bash', str(HERE / 'check_context.sh')], 0),
                    ('design', B + ['--design'], 0),
                    ('083', ['bash', 'fixtures/_krasnye_083.sh'], 0)]
    elif a.stage == 'forms':
        commands = [(name, ['bash', 'scripts/' + name + '.sh', *argv], 0) for name, argv in (
            ('check_spec_ready', ['.', CARD]), ('check_provodka', ['--grammar', '.', CARD]),
            ('check_threat_model', ['.', CARD]), ('check_precision_gate', ['.', CARD]),
            ('check_ceilings', []))]
    else:
        commands = [('forward', ['bash', str(HERE / 'check_context.sh'), '--future-refs'], 0),
                    ('sdacha', ['bash', 'scripts/check_sdacha.sh', '.', CARD, '--run'], 0)]
    path = HERE / 'evidence.json'
    evidence = json.loads(path.read_text()) if path.exists() else []
    failures = 0
    for name, argv, expected in commands:
        command = ['nice', '-n', '10', *argv]
        result = subprocess.run(command, cwd=ROOT, env=env, capture_output=True, text=True, timeout=3600)
        row = {'stage': a.stage, 'name': name, 'argv': command, 'rc': result.returncode,
               'expected_rc': expected, 'stdout': result.stdout, 'stderr': result.stderr}
        evidence.append(row)
        path.write_text(json.dumps(evidence, ensure_ascii=False, indent=2) + '\n')
        print(json.dumps(row, ensure_ascii=False), flush=True)
        failures += result.returncode != expected
        if name in ('model', 'production-after'):
            marks = [line.split()[:2] for line in result.stdout.splitlines() if line.startswith(('RED ', 'GREEN '))]
            names = [cell for _, cell in marks]
            reds = {cell for color, cell in marks if color == 'RED'}
            ok = len(names) == len(set(names)) == len(cases.CELLS) and set(names) == set(cases.CELLS)
            ok = ok and not reds
            print('INDEPENDENT_CENSUS', name, 'CELLS', len(names), 'RED', len(reds), 'MATCH', ok, flush=True)
            failures += not ok
    print('COMMANDS', len(commands), 'FAILURES', failures)
    return int(bool(failures))


if __name__ == '__main__':
    raise SystemExit(main())
