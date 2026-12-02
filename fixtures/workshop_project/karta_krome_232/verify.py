#!/usr/bin/env python3
"""232: serial evidence on the fixed candidate in a fresh SSH-origin clone."""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parents[3]
FAMILY = 'fixtures/workshop_project/karta_krome_232'
CONTRACT = 'contracts/232-gramm-karta-krome.md'
BASE = '785401a49b0f01365a347179f20a83fe90548880'
ORIGIN = 'ssh://git@github.com/a3ka/dev-harness.git'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--prepare', action='store_true')
    parser.add_argument('--only', nargs='*')
    args = parser.parse_args()
    scratch = ROOT / 'tmp'
    scratch.mkdir(exist_ok=True)
    records = scratch / 'verify232f-results.json'
    state = scratch / 'verify232f-clone.json'
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1', TMPDIR=str(scratch),
               VALIDATE_STD_SHELLCHECK=os.environ.get('VALIDATE_STD_SHELLCHECK',
                   '/tmp/dev-harness-verify/sc/shellcheck-v0.11.0/shellcheck'),
               SDACHA_TIMEOUT_SEK='1200', SDACHA_BUDZHET_SEK='2400')
    results = json.loads(records.read_text()) if records.exists() else []

    def execute(name, argv, cwd, expected=0):
        start = time.monotonic()
        p = subprocess.run([str(x) for x in argv], cwd=cwd, env=env,
                           capture_output=True, timeout=3000)
        result = dict(name=name, argv=[str(x) for x in argv], cwd=str(cwd),
                      base=BASE, rc=p.returncode, expected=expected,
                      seconds=round(time.monotonic() - start, 2),
                      stdout=p.stdout.decode(errors='replace'), stderr=p.stderr.decode(errors='replace'))
        results.append(result)
        records.write_text(json.dumps(results, ensure_ascii=False, indent=2) + '\n')
        print('COMMAND', ' '.join(result['argv']), 'RC', p.returncode,
              'EXPECTED', expected, 'SECONDS', result['seconds'], flush=True)
        for stream in ('stdout', 'stderr'):
            print(stream.upper(), '\n'.join(result[stream].splitlines()[-12:]), flush=True)
        return p.returncode == expected

    if args.prepare:
        if state.exists():
            raise RuntimeError('STOP: verification clone already reserved: ' + str(state))
        container = Path(tempfile.mkdtemp(prefix='verify232f-ssh-', dir=env['TMPDIR']))
        destination = container / 'repo'
        if not execute('clone', ['git', 'clone', '--no-checkout', ORIGIN, destination], ROOT):
            return 2
        if not execute('checkout', ['git', '-C', destination, 'checkout', '--detach', BASE], ROOT):
            return 2
        state.write_text(json.dumps(dict(destination=str(destination))) + '\n')
    destination = Path(json.loads(state.read_text())['destination'])
    head = subprocess.run(['git', '-C', str(destination), 'rev-parse', 'HEAD'],
                          capture_output=True, check=True, text=True).stdout.strip()
    if head != BASE:
        raise RuntimeError('STOP: wrong verification base: ' + head)
    # Only the assigned fixture family is delivered. Never replace production,
    # contracts, verdicts or the regression batteries with local copies.
    old_family = destination / FAMILY
    if old_family.exists():
        shutil.rmtree(old_family)
    shutil.copytree(ROOT / FAMILY, old_family)
    b = ['bash', destination / FAMILY / 'red_karta_krome_232.sh']
    checks = [
        ('repo', b + ['--repo', destination], 1),
        ('model', b + ['--model'], 0),
        ('stabs', b + ['--stabs'], 0),
        ('catalog', b + ['--catalog'], 0),
        ('sintaksis', b + ['--sintaksis'], 0),
        ('regression172', ['python3', destination / 'fixtures/dver_pered_kritikom/predverie_172/red_predverie_172.py', '--repo'], 0),
        ('regression206', ['bash', destination / 'fixtures/workshop_project/sreda_sudji_206/red_sreda_sudji_206.sh', '--repo', destination], 0),
        ('regression185', ['bash', destination / 'fixtures/workshop_project/pre_judge_leak_185/red_pre_judge_leak_185.sh', '--repo'], 0),
        ('regression140', ['bash', destination / 'fixtures/workshop_project/odin_agent_140/red_odin_agent_140.sh', '--model'], 0),
        ('regression193', ['bash', destination / 'fixtures/workshop_project/sdacha_193/red_sdacha_193.sh', '--repo', destination], 0),
        ('regression224', ['bash', destination / 'fixtures/workshop_project/svezhest_verdikta_done_224/red_svezhest_verdikta_done_224.sh', '--repo', destination], 0),
        ('regression204', ['bash', destination / 'fixtures/workshop_project/karta_vyzova_204/red_karta_vyzova_204.sh', '--repo', destination], 0),
        ('sdacha', ['bash', destination / 'scripts/check_sdacha.sh', destination, CONTRACT, '--run'], 0),
    ]
    bad = 0
    selected = [check for check in checks if args.only is None or check[0] in args.only]
    unknown = set(args.only or []) - {check[0] for check in checks}
    if not selected or unknown:
        raise RuntimeError('EMPTY_OR_UNKNOWN_SELECTION: ' + repr(args.only))
    for name, argv, expected in selected:
        bad += not execute(name, argv, destination, expected)
    print('EVIDENCE', records, 'UNEXPECTED', bad, flush=True)
    return int(bad != 0)


if __name__ == '__main__':
    sys.exit(main())
