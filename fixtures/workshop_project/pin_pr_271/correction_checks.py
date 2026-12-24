#!/usr/bin/env python3
"""Author-only correction evidence; disposable implementation clone, no production edits."""
import argparse
import ast
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
B = ['bash', 'fixtures/workshop_project/pin_pr_271/red_pin_pr_271.sh']
CARD = 'contracts/271-pin-pr-podgotovka.md'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--implementation-patch', type=Path, required=True)
    args = parser.parse_args()
    temporary = ROOT / 'tmp/j'
    temporary.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1', TMPDIR=str(temporary),
               VALIDATE_STD_SHELLCHECK='/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck',
               SDACHA_TIMEOUT_SEK='900', SDACHA_BUDZHET_SEK='2400')
    evidence_path = HERE / 'correction-checks.json'
    previous = json.loads(evidence_path.read_text()) if evidence_path.exists() else None
    checks = []
    def check(label, argv, cwd=ROOT, expected=0, data=None):
        result = subprocess.run(['nice', '-n', '10', *map(str, argv)], cwd=cwd, env=env,
                                capture_output=True, timeout=3000, input=data)
        row = dict(label=label, argv=list(map(str, argv)), cwd=str(cwd), expected_rc=expected,
                   rc=result.returncode, stdout=result.stdout.decode(errors='replace'),
                   stderr=result.stderr.decode(errors='replace'))
        checks.append(row)
        (HERE / 'correction-checks.json').write_text(json.dumps({'checks': checks}, ensure_ascii=False, indent=2) + '\n')
        print('RAW_RC', label, result.returncode, 'EXPECTED', expected, flush=True)
        return row
    for node in ast.parse((HERE / 'probe.py').read_text()).body:
        if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name) \
                and node.targets[0].id == 'SNAPSHOTS':
            for name, value in ast.literal_eval(node.value).items():
                check('node-canon-' + name, ['node', str(HERE / 'canonical.cjs'), '--bytes'],
                      data=json.dumps(value).encode())

    before = check('main-without-production', B + ['--repo', '.'], expected=1)
    model = check('reference', B + ['--model'])
    check('stabs', B + ['--stabs'])
    catalog = check('catalog', B + ['--catalog'])
    check('syntax', B + ['--sintaksis'])
    check('context', ['bash', str(HERE / 'check_context.sh')])
    check('future-refs', ['bash', str(HERE / 'check_context.sh'), '--future-refs'])
    check('parsing-reference', ['bash', str(HERE / 'parsing_hygiene.sh'), '--model'])
    with tempfile.TemporaryDirectory(prefix='correction-271-', dir=temporary) as directory:
        clone = Path(directory) / 'implementation'
        check('clone-implementation', ['git', 'clone', '--local', '--no-hardlinks', str(ROOT), str(clone)])
        # Include the authoring candidate even before its final evidence commit.
        shutil.copytree(HERE, clone / HERE.relative_to(ROOT), dirs_exist_ok=True)
        check('apply-implementation', ['git', 'apply', '--index', str(args.implementation_patch.resolve())], clone)
        production = check('impl271a', B + ['--repo', '.'], clone, expected=1)
        check('parsing-implementation', ['bash', 'fixtures/workshop_project/pin_pr_271/parsing_hygiene.sh', '--repo', '.'], clone)
    with tempfile.TemporaryDirectory(prefix='sdacha-271-', dir=temporary) as directory:
        clone = Path(directory) / 'clean'
        check('clone-clean-sdacha', ['git', 'clone', '--local', '--no-hardlinks', str(ROOT), str(clone)])
        check('sdacha', ['bash', 'scripts/check_sdacha.sh', '.', CARD, '--run'], clone)
    literals = {}
    for node in ast.parse((HERE / 'probe.py').read_text()).body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name) \
                and node.targets[0].id in ('CASES', 'LINKS'):
            literals[node.targets[0].id] = ast.literal_eval(node.value)
    payload, _ = json.JSONDecoder().raw_decode(catalog['stdout'])
    count = len(literals['CASES'])
    before_red = [line for line in before['stdout'].splitlines() if line.startswith('RED ')]
    missing_exact = len(before_red) == count and all(
        json.JSONDecoder().raw_decode(line.split(' ', 2)[2])[0] == ['MISSING_PRODUCTION'] for line in before_red)
    reds = [line.split(' ', 2)[1] for line in production['stdout'].splitlines() if line.startswith('RED ')]
    # The correction adds cells after the historical final case, without changing its selection.
    names = list(literals['CASES'])
    added = names[names.index('prepare-missing-file') + 1:]
    valid = (count > 0 and missing_exact and reds == added
             and set(payload['cells']) == set(literals['CASES'])
             and set(payload['stabs']) == set(literals['LINKS'])
             and model['stdout'].splitlines()[-1] == f'CELLS {count} FAILURES 0')
    report = {'checks': checks, 'independent_census': {'cells': count, 'stabs': len(literals['LINKS']),
              'before_exact': missing_exact, 'red_on_impl271a': reds, 'new_cells': added, 'matches': valid}}
    if previous is not None:
        report['previous_attempt'] = previous
    (HERE / 'correction-checks.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
    (HERE / 'evidence.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
    print('INDEPENDENT_CENSUS', json.dumps(report['independent_census']), flush=True)
    return int(not valid or any(row['rc'] != row['expected_rc'] for row in checks))


if __name__ == '__main__':
    raise SystemExit(main())
