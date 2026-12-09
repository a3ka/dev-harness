#!/usr/bin/env python3
"""Run the requested scoped doors sequentially in env-i equivalent, retain raw pipes."""
import argparse
import os
import subprocess
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CONTRACT = 'contracts/248-done-perenos-obekta-sudej.md'
B = ['bash', 'fixtures/workshop_project/done_perenos_248/red_done_perenos_248.sh']


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('stage', choices=('syntax', 'core', 'sdacha'))
    args = parser.parse_args()
    commands = [(B + ['--sintaksis'], 0)]
    if args.stage == 'core':
        commands += [(B + ['--catalog'], 0), (B + ['--model'], 0), (B + ['--stabs'], 0),
                     (['python3', '-B', 'fixtures/workshop_project/done_perenos_248/context.py'], 0),
                     (B + ['--repo', '.'], 1),
                     (['bash', 'scripts/check_spec_ready.sh', '.', CONTRACT], 0),
                     (['bash', 'scripts/check_provodka.sh', '--grammar', '.', CONTRACT], 0)]
    if args.stage == 'sdacha':
        commands = [(['bash', 'scripts/check_sdacha.sh', '.', CONTRACT, '--run'], 0)]
    evidence = HERE / ('evidence-' + args.stage + '.txt')
    (ROOT / 'tmp').mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='arch248-', dir=ROOT / 'tmp') as tmp, evidence.open('w') as log:
        scratch = Path(tmp)
        (scratch / 'home').mkdir()
        (scratch / 'tmp').mkdir()
        env = {'PATH': os.environ['PATH'], 'HOME': str(scratch / 'home'), 'TMPDIR': str(scratch / 'tmp'),
               'LANG': 'C.UTF-8', 'PYTHONDONTWRITEBYTECODE': '1',
               'VALIDATE_STD_SHELLCHECK': '/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck',
               'SDACHA_TIMEOUT_SEK': '1800', 'SDACHA_BUDZHET_SEK': '2700'}
        log.write('PWD ' + str(ROOT) + '\nClean environment: PATH, HOME, TMPDIR, LANG, PYTHONDONTWRITEBYTECODE, pinned shellcheck, SDACHA budgets.\n')
        for command, expected in commands:
            print('RUN', ' '.join(command), flush=True)
            result = subprocess.run(command, cwd=ROOT, env=env, capture_output=True, timeout=5200)
            block = ('COMMAND ' + ' '.join(command) + '\nEXPECTED_RC ' + str(expected) + '\nRAW_STDOUT\n'
                     + result.stdout.decode(errors='backslashreplace') + '\nRAW_STDERR\n'
                     + result.stderr.decode(errors='backslashreplace') + '\nRC ' + str(result.returncode) + '\n')
            log.write(block)
            log.flush()
            print(block, end='', flush=True)
            if result.returncode != expected:
                return 1
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
