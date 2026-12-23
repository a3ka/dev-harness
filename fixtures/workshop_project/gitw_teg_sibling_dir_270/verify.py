#!/usr/bin/env python3
"""Sequential measured doors on committed, local non-hardlinked clean clones."""
import argparse
import ast
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

import cases
import reference

ROOT = reference.ROOT
HERE = Path(__file__).resolve().parent
REL = str(HERE.relative_to(ROOT))
CARD = 'contracts/270-gitw-teg-130-sibling-dir.md'
B = ['bash', REL + '/red_gitw_teg_sibling_dir_270.sh']
EVIDENCE = HERE / 'evidence.json'


def environment():
    scratch = ROOT / 'tmp/j'
    scratch.mkdir(parents=True, exist_ok=True)
    return dict(os.environ, TMPDIR=str(scratch), PYTHONDONTWRITEBYTECODE='1',
                VALIDATE_STD_SHELLCHECK='/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck',
                SDACHA_BUDZHET_SEK='2400', SDACHA_TIMEOUT_SEK='900')


def record(stage, name, argv, expected=0, cwd=ROOT, input_bytes=None):
    p = subprocess.run(['nice', '-n', '10', *map(str, argv)], cwd=cwd,
                       env=environment(), capture_output=True, input=input_bytes, timeout=3600)
    row = dict(stage=stage, name=name, argv=list(map(str, argv)), cwd=str(cwd),
               rc=p.returncode, expected_rc=expected,
               stdout=p.stdout.decode(), stderr=p.stderr.decode())
    data = json.loads(EVIDENCE.read_text()) if EVIDENCE.exists() else []
    data.append(row)
    EVIDENCE.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps(row, ensure_ascii=False), flush=True)
    if p.returncode != expected:
        raise RuntimeError('DOOR_RC ' + name + ' actual=' + str(p.returncode))
    return row


def counts(row, expected_red=frozenset()):
    # Independent cardinality/identity measure: AST literal dictionary keys,
    # never the runtime CELLS product used to dispatch the subject.
    tree = ast.parse((HERE / 'cases.py').read_text())
    literals = {}
    for node in tree.body:
        if isinstance(node, ast.Assign) and isinstance(node.value, ast.Dict):
            for target in node.targets:
                if isinstance(target, ast.Name) and target.id in ('CASES', 'VARIANTS'):
                    literals[target.id] = [ast.literal_eval(k) for k in node.value.keys]
    expected = {name + '/' + variant for name in literals['CASES'] for variant in literals['VARIANTS']}
    marks = [line.split()[:2] for line in row['stdout'].splitlines()
             if line.startswith(('RED ', 'GREEN '))]
    names = [name for _, name in marks]
    reds = {name for color, name in marks if color == 'RED'}
    match = (bool(names) and set(names) == expected and len(names) == len(set(names))
             and reds == expected_red)
    print('INDEPENDENT_CENSUS', row['name'], 'CELLS', len(names), 'RED', len(reds), 'MATCH', match, flush=True)
    if not match:
        raise RuntimeError('INDEPENDENT_CENSUS_MISMATCH')


def hotfix():
    with tempfile.TemporaryDirectory(prefix='hotfix270-', dir=str(ROOT / 'tmp/j')) as tmp:
        clone = Path(tmp) / 'repo'
        record('hotfix', 'clone', ['git', 'clone', '--local', '--no-hardlinks', str(ROOT), str(clone)])
        patch = subprocess.run(['git', '-C', '/home/harness/dev-harness', 'show',
                                '6c88ecc0c', '--', 'scripts/gitw_teg_130.sh'], capture_output=True, check=True).stdout
        if b'diff --git a/scripts/gitw_teg_130.sh' not in patch:
            raise RuntimeError('NOT_IMPLEMENTED: HOTFIX_PATCH_EMPTY')
        record('hotfix', 'apply-hotfix', ['git', 'apply'], cwd=clone, input_bytes=patch)
        row = record('hotfix', 'selector-only', B + ['--repo', '.'], expected=1, cwd=clone)
        counts(row, cases.FAULT_RED)
        guard = clone / reference.GUARD
        guard.write_text(reference.repair_reads(guard.read_text()))
        row = record('hotfix', 'production-after-reference', B + ['--repo', '.'], cwd=clone)
        counts(row)
        record('hotfix', 'regress-130-repo', ['bash', 'fixtures/workshop_project/teg_posle_teksta_130/red_teg_posle_teksta_130.sh',
                                            '--repo', '.', '--seed', '7'], cwd=clone)
        record('hotfix', 'regress-130-ci', ['bash', 'fixtures/workshop_project/teg_posle_teksta_130/red_teg_posle_teksta_130.sh'], cwd=clone)


def all_in_clone():
    # Called after the correction commit. Evidence returns even on a failed door.
    with tempfile.TemporaryDirectory(prefix='verify270-', dir=str(ROOT / 'tmp/j')) as tmp:
        clone = Path(tmp) / 'repo'
        EVIDENCE.write_text('[]\n')
        record('setup', 'clean-clone', ['git', 'clone', '--local', '--no-hardlinks', str(ROOT), str(clone)])
        target = clone / REL / 'evidence.json'
        shutil.copyfile(EVIDENCE, target)
        try:
            for stage in ('battery', 'hotfix', 'forms', 'final'):
                p = subprocess.run(['nice', '-n', '10', 'python3', '-B', str(clone / REL / 'verify.py'), stage],
                                   cwd=clone, env=environment(), timeout=3600)
                if p.returncode:
                    return p.returncode
        finally:
            shutil.copyfile(target, EVIDENCE)
    return 0


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('stage', choices=('all', 'battery', 'hotfix', 'forms', 'final'))
    parser.add_argument('--only')
    args = parser.parse_args()
    environment()
    if args.stage == 'all':
        return all_in_clone()
    if args.stage == 'hotfix':
        hotfix()
        return 0
    if args.stage == 'battery':
        commands = [('model', B + ['--model'], 0), ('stabs', B + ['--stabs'], 0),
                    ('catalog', B + ['--catalog'], 0), ('syntax', B + ['--sintaksis'], 0),
                    ('before-exact', B + ['--repo', '.', '--before-implementation'], 0),
                    ('production-before', B + ['--repo', '.'], 1),
                    ('context', ['bash', REL + '/check_context.sh'], 0)]
    elif args.stage == 'forms':
        commands = [(name, ['bash', 'scripts/' + name + '.sh', *argv], 0) for name, argv in (
            ('check_spec_ready', ['.', CARD]), ('check_provodka', ['--grammar', '.', CARD]),
            ('check_threat_model', ['.', CARD]), ('check_precision_gate', ['.', CARD]),
            ('check_predposylki', ['.', CARD]), ('check_ceilings', ['.']))]
    else:
        commands = [('future-refs', ['bash', REL + '/check_context.sh', '--future-refs'], 0),
                    ('sdacha', ['bash', 'scripts/check_sdacha.sh', '.', CARD, '--run'], 0)]
    if args.only:
        commands = [c for c in commands if c[0] == args.only]
    if not commands:
        parser.error('empty command selection')
    for name, argv, expected in commands:
        row = record(args.stage, name, argv, expected)
        if name in ('model', 'production-before', 'before-exact'):
            counts(row, cases.BEFORE_RED if name != 'model' else frozenset())
    print('COMMANDS', len(commands), 'FAILURES 0')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
