#!/usr/bin/env python3
"""Sequential author doors and evidence, never manufactured rc tables."""
import argparse
import ast
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CONTRACT = 'contracts/258-fast-track.md'
RUNNER = 'fixtures/workshop_project/fast_track_258/red_fast_track_258.sh'


def definitions():
    result = {}
    for file, name in [('probe.py', 'CELLS'), ('lifecycle.py', 'CELLS'), ('test_requirement.py', 'CELLS'), ('stabs.py', 'LINKS')]:
        tree = ast.parse((HERE / file).read_text())
        node = next(x.value for x in tree.body if isinstance(x, ast.Assign)
                    and any(isinstance(t, ast.Name) and t.id == name for t in x.targets))
        result.setdefault(name, {}).update(ast.literal_eval(node))
    return result


def cell_sets(text):
    green, red = set(), set()
    for line in text.splitlines():
        fields = line.split()
        if len(fields) >= 3 and fields[0] == 'CELL':
            (green if fields[2] == 'GREEN' else red).add(fields[1])
    return green, red


def counts(evidence):
    d = definitions()
    results = {r['name']: r for r in evidence}
    green, red = cell_sets(results['model']['stdout'])
    caught = {line.split()[1] for line in results['stabs']['stdout'].splitlines()
              if line.startswith('STAB ') and 'NAMED_RED True HONEST_NEIGHBOR True CONTROL True' in line}
    ok = green == set(d['CELLS']) and not red and caught == set(d['LINKS'])
    print('AST_CELLS', len(d['CELLS']), 'RUN_GREEN', len(green), 'AST_STABS', len(d['LINKS']), 'RUN_CAUGHT', len(caught))
    return ok


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--counts', action='store_true')
    parser.add_argument('--after', action='store_true')
    parser.add_argument('--sdacha-only', action='store_true',
                        help='Repair/re-run only the submission door, retaining prior raw evidence')
    args = parser.parse_args()
    if args.counts:
        return int(not counts(json.loads((HERE / 'evidence.json').read_text())))
    commands = [('ceilings', ['bash', 'scripts/check_ceilings.sh', '.'], 0),
                ('context', ['python3', '-B', str(HERE / 'context.py')], 0),
                *[(mode, ['bash', RUNNER, '--' + mode], 0) for mode in ('catalog', 'sintaksis', 'model', 'stabs')],
                ('production-after' if args.after else 'production-before', ['bash', RUNNER, '--repo', '.'], 0 if args.after else 1),
                ('fences-before', ['python3', '-B', str(HERE / 'before_fences.py')], 0),
                ('review-before', ['python3', '-B', str(HERE / 'before_review.py')], 0),
                ('hygiene', ['bash', str(HERE / 'hygiene.sh')], 0),
                ('spec', ['bash', 'scripts/check_spec_ready.sh', '.', CONTRACT], 0),
                ('grammar', ['bash', 'scripts/check_provodka.sh', '--grammar', '.', CONTRACT], 0),
                ('threat', ['bash', 'scripts/check_threat_model.sh', '.', CONTRACT], 0),
                ('precision', ['bash', 'scripts/check_precision_gate.sh', str(ROOT), CONTRACT], 0),
                ('compatibility', ['bash', RUNNER, '--compat', '--repo', '.'], 0),
                ('sdacha', ['bash', 'scripts/check_sdacha.sh', '.', CONTRACT, '--run'], 0)]
    evidence, failures = [], []
    if args.sdacha_only:
        evidence = [row for row in json.loads((HERE / 'evidence.json').read_text()) if row['name'] != 'sdacha']
        commands = [row for row in commands if row[0] == 'sdacha']
    for name, command, expected in commands:
        scratch = Path(tempfile.mkdtemp(prefix='verify258-', dir='/tmp'))
        home = scratch / 'home'
        home.mkdir()
        env = {'PATH': os.environ['PATH'], 'HOME': str(home), 'TMPDIR': str(scratch),
               'PYTHONDONTWRITEBYTECODE': '1', 'LANG': 'C.UTF-8',
               'VALIDATE_STD_SHELLCHECK': os.environ.get('VALIDATE_STD_SHELLCHECK', '/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck'),
               'SDACHA_TIMEOUT_SEK': '1800', 'SDACHA_BUDZHET_SEK': '3500'}
        try:
            p = subprocess.run(command, cwd=ROOT, env=env, capture_output=True, text=True, timeout=3600)
            row = dict(name=name, command=command, expected=expected, rc=p.returncode, stdout=p.stdout, stderr=p.stderr)
        except subprocess.TimeoutExpired as error:
            row = dict(name=name, command=command, expected=expected, rc=124,
                       stdout=(error.stdout or b'').decode(errors='replace'), stderr=(error.stderr or b'').decode(errors='replace'))
        evidence.append(row)
        (HERE / 'evidence.json').write_text(json.dumps(evidence, ensure_ascii=False, indent=2) + '\n')
        (HERE / 'evidence.txt').write_text(''.join('\n$ ' + ' '.join(r['command']) + '\n' + r['stdout'] + r['stderr']
                                                 + '\nRC=' + str(r['rc']) + ' EXPECTED=' + str(r['expected']) + '\n' for r in evidence))
        print(name, 'RC', row['rc'], 'EXPECTED', expected, flush=True)
        if row['rc'] != expected: failures.append(name)
        if name.startswith('production-'):
            green, red = cell_sets(row['stdout'])
            d = definitions()
            expected_green = set(d['CELLS']) if args.after else {'done-quoted-class', 'done-fenced-class', 'done-prose-class', 'done-ordinary', 'done-risky', 'done-no-class', 'done-dirty-card'}
            if not args.after:
                expected_green |= {
                    'make-brief', 'make-no-class', 'make-ordinary', 'make-risky', 'make-prose',
                    'make-fenced', 'make-quoted', 'make-protected', 'make-scope-unknown',
                    'make-semantic-risk', 'make-short', 'make-long', 'make-foreign-branch',
                    'make-dirty-card', 'make-duplicate-class', 'spawn-fast', 'spawn-no-manifest',
                    'lock-fast', 'lock-limit', 'lock-below-limit', 'lock-not-isolated',
                    'lock-duplicate', 'lock-release', 'lock-wrong-holder', 'lock-live-release',
                    'done-test-ordinary', 'done-test-risky',
                }
            expected_red = set(d['CELLS']) - expected_green
            row['observed_red'] = sorted(red)
            row['expected_red'] = sorted(expected_red)
            if green != expected_green or red != expected_red:
                failures.append('exact-production-cell-set')
        # Stop on a broken author check, so a paid full loop is never the debugger.
        if row['rc'] != expected:
            print(row['stdout'] + row['stderr'])
            break
    if {'model', 'stabs'} <= {r['name'] for r in evidence} and not counts(evidence):
        failures.append('independent-counts')
    (HERE / 'evidence.json').write_text(json.dumps(evidence, ensure_ascii=False, indent=2) + '\n')
    print('AUTHOR_FAILURES', failures)
    return int(bool(failures))


if __name__ == '__main__':
    sys.exit(main())
