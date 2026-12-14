#!/usr/bin/env python3
"""Regenerate post-255 family evidence sequentially in a clean environment.

--step1 records 247 before its immutable snapshot is committed. The default
runs the requested cross-family acceptance, including literal CI run commands
with only the shellcheck download replaced by the installed pinned validator.
"""
import ast
import argparse
import json
import os
from pathlib import Path
import re
import shlex
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[3]
FAMILIES = {
    '247': ('done_metki_247', 'red_done_metki_247.sh', '247-done-nechislovye-metki-vyzova.md'),
    '231': ('done_round_compat_231', 'red_done_round_compat_231.sh', '231-sovmestimost-doski-224.md'),
    '224': ('svezhest_verdikta_done_224', 'red_svezhest_verdikta_done_224.sh', '224-svezhest-verdikta-done.md'),
    '255': ('done_chislovaja_metka_255', 'red_done_chislovaja_metka_255.sh', '255-done-chislovaja-metka-protivorechit-imeni.md'),
}
VALIDATOR = '/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck'
CI_NAMES = {
    '247': 'check:done-metki-247-family-selftest',
    '231': 'check:done-round-compat-231-family-selftest',
    '224': 'check:svezhest-verdikta-done-224-family-selftest',
}


def preservation():
    base = 'ca6ea29912e95312ea1c1713e8df55fdb789581e'
    prefix = 'fixtures/workshop_project/done_metki_247/'
    def original(path):
        return subprocess.run(['git', '-C', str(ROOT), 'show', base + ':' + prefix + path],
                              check=True, capture_output=True).stdout
    before = ast.parse(original('probe.py'))
    after = ast.parse((Path(__file__).parent / 'probe.py').read_bytes())
    def cases(tree):
        return next(ast.literal_eval(node.value) for node in tree.body
                    if isinstance(node, ast.Assign)
                    and any(isinstance(target, ast.Name) and target.id == 'CASES' for target in node.targets))
    old_cases, new_cases = cases(before), cases(after)
    if not set(old_cases) <= set(new_cases):
        raise RuntimeError('REMOVED_CASE')
    def oracle(tree):
        return ast.dump(next(node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name == 'suite'))
    if oracle(before) != oracle(after):
        raise RuntimeError('CHANGED_EFFECT_ORACLE')
    old_source = json.loads(original('source.json'))
    new_source = json.loads((Path(__file__).parent / 'source.json').read_text())
    if not all(link in new_source['stab_vhod'] for link in old_source['stab_vhod']):
        raise RuntimeError('REMOVED_STAB_LINK')
    for path, digest in old_source['nositeli'].items():
        if path != 'model/karta-exceptions.schema.json' and new_source['nositeli'].get(path) != digest:
            raise RuntimeError('CHANGED_OLD_CARRIER ' + path)
    return ('PRESERVATION CASES {0}/{0} LINKS {1}/{1} '
            'EFFECT_ORACLE_UNCHANGED OLD_CARRIERS_UNCHANGED\n').format(
                len(old_cases), len(old_source['stab_vhod']))


def commands(step1):
    for number in (('247',) if step1 else ('247', '231', '224', '255')):
        folder, launcher, contract = FAMILIES[number]
        base = ['bash', str(ROOT / 'fixtures/workshop_project' / folder / launcher)]
        for mode in ('repo', 'model', 'stabs', 'catalog', 'sintaksis'):
            yield number, mode, base + (['--repo', str(ROOT)] if mode == 'repo' else ['--' + mode])
        if not step1 and number in CI_NAMES:
            rows = [line.split('\t', 3)[3] for line in (ROOT / 'registry/ci-steps.tsv').read_text().splitlines()
                    if line.startswith('step\t' + CI_NAMES[number] + '\t')]
            if len(rows) != 1:
                raise RuntimeError('CI_STEP_NOT_UNIQUE ' + number)
            command, count = re.subn(r'SC=\$\(mktemp -d\) && curl -fsSL [^ ]+ \| tar -xz -C "\$SC" && ', '', rows[0])
            if count != (0 if number == '224' else 1):
                raise RuntimeError('CI_DOWNLOAD_ANCHOR ' + number)
            command = command.replace('$SC/shellcheck-v0.11.0/shellcheck', VALIDATOR)
            yield number, 'ci-run', ['bash', '-c', command]
        if not step1:
            yield number, 'sdacha', ['bash', str(ROOT / 'scripts/check_sdacha.sh'), str(ROOT),
                                     'contracts/' + contract, '--run']
    if not step1:
        yield '255', 'context', ['python3', '-B', str(ROOT / 'fixtures/workshop_project/done_chislovaja_metka_255/context.py')]
        for folder, launcher in (('karta_krome_232', 'red_karta_krome_232.sh'), ('karta_utf8_249', 'red_karta_utf8_249.sh')):
            yield '255', folder, ['bash', str(ROOT / 'fixtures/workshop_project' / folder / launcher), '--repo', str(ROOT)]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--step1', action='store_true')
    parser.add_argument('--sdacha-only', action='store_true')
    parser.add_argument('--family', choices=tuple(FAMILIES))
    args = parser.parse_args()
    evidence = {'247': bytearray(preservation().encode())}
    rows = []
    suffix = '-step1' if args.step1 else '-sdacha' if args.sdacha_only else ''
    if args.family:
        suffix += '-' + args.family
    with tempfile.TemporaryDirectory(prefix='acceptance255-', dir='/tmp') as scratch:
        home = Path(scratch) / 'home'
        home.mkdir()
        temp = Path(scratch) / 'tmp'
        temp.mkdir()
        env = dict(PATH=os.environ['PATH'], HOME=str(home), TMPDIR=str(temp),
                   PYTHONDONTWRITEBYTECODE='1', LANG='C.UTF-8', VALIDATE_STD_SHELLCHECK=VALIDATOR,
                   SDACHA_TIMEOUT_SEK='1800', SDACHA_BUDZHET_SEK='2700')
        for number, name, command in commands(args.step1):
            if args.sdacha_only and name != 'sdacha':
                continue
            if args.family and number != args.family:
                continue
            try:
                process = subprocess.run(command, cwd=ROOT, env=env, capture_output=True, timeout=3600)
                rc, stdout, stderr = process.returncode, process.stdout, process.stderr
            except subprocess.TimeoutExpired as error:
                rc, stdout, stderr = 124, error.stdout or b'', error.stderr or b''
            row = dict(family=number, name=name, command=command, rc=rc)
            rows.append(row)
            heading = ('$ ' + shlex.join(command) + '\n').encode()
            evidence.setdefault(number, bytearray()).extend(heading + stdout + stderr + f'\nRC {rc}\n'.encode())
            family = ROOT / 'fixtures/workshop_project' / FAMILIES[number][0]
            (family / ('evidence-post255' + suffix + '.txt')).write_bytes(evidence[number])
            (Path(__file__).parent / ('results-post255' + suffix + '.json')).write_text(json.dumps(rows, indent=2) + '\n')
            print(number, name, 'RC', rc, flush=True)
            for line in (stdout + stderr).decode(errors='replace').splitlines():
                if ' RED ' in line or line.startswith(('KLETKI ', 'STABY ', 'SINTAKSIS ', 'NOT_IMPLEMENTED', 'СДАЧА:', 'ОТКАЗ')):
                    print(line, flush=True)
    return int(any(row['rc'] != 0 for row in rows))


if __name__ == '__main__':
    raise SystemExit(main())
