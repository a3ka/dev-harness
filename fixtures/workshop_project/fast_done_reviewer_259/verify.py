#!/usr/bin/env python3
"""Реальные последовательные двери, свежий TMPDIR, сырые stdout/stderr/rc и точные множества."""
import argparse
import ast
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

from cases import CELLS, BEFORE_CELLS
from stabs import LINKS

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
RUNNER = 'fixtures/workshop_project/fast_done_reviewer_259/red_fast_done_reviewer_259.sh'
CONTRACT = 'contracts/259-fast-done-reviewer-verdikt.md'


def cell_sets(output):
    good, bad = set(), set()
    for line in output.splitlines():
        fields = line.split()
        if len(fields) >= 3 and fields[0] == 'CELL':
            (good if fields[2] == 'GREEN' else bad).add(fields[1])
    return good, bad


def literal(file, name):
    node = next(n.value for n in ast.parse((HERE / file).read_text()).body
                if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == name for t in n.targets))
    return ast.literal_eval(node)


def save(rows):
    (HERE / 'evidence.json').write_text(json.dumps(rows, ensure_ascii=False, indent=2) + '\n')
    (HERE / 'evidence.txt').write_text(''.join('\n$ ' + ' '.join(r['command']) + '\n' + r['stdout'] + r['stderr']
                                             + '\nRC=' + str(r['rc']) + ' EXPECTED=' + str(r['expected']) + '\n' for r in rows))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--b4', action='store_true')
    group = parser.add_mutually_exclusive_group()
    group.add_argument('--before-implementation', action='store_true')
    group.add_argument('--after-implementation', action='store_true')
    parser.add_argument('--prepare', action='store_true')
    parser.add_argument('--counts', action='store_true')
    parser.add_argument('--door', nargs='+')
    args = parser.parse_args()
    before = args.before_implementation or (args.b4 and not args.after_implementation)
    if args.counts:
        count = len(literal('cases.py', 'CASES')) * 2 + 1
        stabs = len(literal('stabs.py', 'LINKS'))
        rows = json.loads((HERE / 'evidence.json').read_text())
        latest = {r['name']: r for r in rows}
        green, red = cell_sets(latest['model']['stdout'])
        caught = {line.split()[1] for line in latest['stabs']['stdout'].splitlines()
                  if line.startswith('STAB ') and 'NAMED_RED True HONEST_NEIGHBOR True CONTROL True' in line}
        print('AST_CELLS', count, 'RUN_GREEN', len(green), 'AST_STABS', stabs, 'RUN_CAUGHT', len(caught))
        return int(count != len(CELLS) or green != set(CELLS) or bool(red) or stabs != len(LINKS) or caught != set(LINKS))
    commands = [(mode, ['bash', RUNNER, '--' + mode], 0) for mode in ('catalog', 'sintaksis', 'installation', 'model', 'stabs')]
    commands += [('repo-before' if before else 'repo-after', ['bash', RUNNER, '--repo', '.'], 1 if before else 0),
                 ('context', ['python3', '-B', str(HERE / 'context.py')], 0),
                 ('hygiene', ['bash', str(HERE / 'hygiene.sh')], 0),
                 ('spec', ['bash', 'scripts/check_spec_ready.sh', '.', CONTRACT], 0),
                 ('grammar', ['bash', 'scripts/check_provodka.sh', '--grammar', '.', CONTRACT], 0),
                 ('provodka', ['bash', 'scripts/check_provodka.sh', '.', CONTRACT], 0),
                 ('sdacha', ['bash', 'scripts/check_sdacha.sh', '.', CONTRACT, '--run'], 0),
                 ('threat', ['bash', 'scripts/check_threat_model.sh', '.', CONTRACT], 0),
                 ('model-258', ['bash', 'fixtures/workshop_project/fast_track_258/red_fast_track_258.sh', '--model'], 0),
                 ('stabs-258', ['bash', 'fixtures/workshop_project/fast_track_258/red_fast_track_258.sh', '--stabs'], 0)]
    commands += [('census-regression', ['python3', '-B', str(HERE / 'census_regression.py')], 0),
                 ('precision', ['bash', 'scripts/check_precision_gate.sh', str(ROOT), CONTRACT], 0),
                 ('ceilings', ['bash', 'scripts/check_ceilings.sh', '.'], 0),
                 ('predposylki', ['bash', 'scripts/check_predposylki.sh', '.', CONTRACT], 0),
                 ('trek', ['bash', 'scripts/check_trek_ekrana.sh', '.', CONTRACT], 0),
                 ('pre-critic', ['bash', 'scripts/pre_critic.sh', CONTRACT], 0)]
    if args.b4:
        commands = [r for r in commands if r[0] in ('model', 'stabs', 'repo-before', 'repo-after')]
    if args.prepare:
        commands = [('prepare', ['python3', '-B', str(HERE / 'context.py'), '--capture', '--refresh-258'], 0)]
    if args.door:
        known = {r[0] for r in commands}
        if set(args.door) - known:
            parser.error('unknown door')
        commands = [r for r in commands if r[0] in args.door]
    rows = json.loads((HERE / 'evidence.json').read_text()) if (HERE / 'evidence.json').exists() else []
    failed = []
    for name, command, expected in commands:
        scratch = Path(tempfile.mkdtemp(prefix='verify259-', dir='/tmp'))
        home = scratch / 'home'
        home.mkdir()
        env = {k: v for k, v in os.environ.items() if not k.startswith(('GIT_', 'GH_', 'GITHUB_'))}
        env.update(HOME=str(home), TMPDIR=str(scratch), PYTHONDONTWRITEBYTECODE='1', LANG='C.UTF-8',
                   VALIDATE_STD_SHELLCHECK='/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck',
                   SDACHA_TIMEOUT_SEK='1800', SDACHA_BUDZHET_SEK='3500')
        try:
            p = subprocess.run(command, cwd=ROOT, env=env, capture_output=True, text=True, timeout=3600)
            row = dict(name=name, command=command, expected=expected, rc=p.returncode, stdout=p.stdout, stderr=p.stderr)
        except subprocess.TimeoutExpired as error:
            row = dict(name=name, command=command, expected=expected, rc=124,
                       stdout=(error.stdout or b'').decode(errors='replace'), stderr=(error.stderr or b'').decode(errors='replace'))
        if name.startswith('repo-'):
            green, red = cell_sets(row['stdout'])
            wanted_red = BEFORE_CELLS if before else set()
            row['observed_red'], row['expected_red'] = sorted(red), sorted(wanted_red)
            if red != wanted_red or green != set(CELLS) - wanted_red:
                failed.append('exact-production-cell-set')
        if row['rc'] != expected:
            failed.append(name)
        # Сдаточный лист зовёт этот же recorder для тяжёлых регрессий 258.
        # Сохраняем их сырые исходы, не затирая вложенную сдачу старым списком.
        rows = json.loads((HERE / 'evidence.json').read_text()) if (HERE / 'evidence.json').exists() else []
        rows.append(row)
        save(rows)
        print('$', ' '.join(command), '\n' + row['stdout'] + row['stderr'], 'RC=' + str(row['rc']) + ' EXPECTED=' + str(expected), flush=True)
        if failed:
            break
    print('AUTHOR_FAILURES', failed)
    return int(bool(failed))


if __name__ == '__main__':
    sys.exit(main())
