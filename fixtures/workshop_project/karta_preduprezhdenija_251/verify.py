#!/usr/bin/env python3
"""251: requested sequential clean-env checks, preserving complete raw channels."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
B = ['bash', 'fixtures/workshop_project/karta_preduprezhdenija_251/red_karta_preduprezhdenija_251.sh']
C = 'contracts/251-karta-preduprezhdenija-proboshenie.md'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--regressions', action='store_true')
    parser.add_argument('--capture', action='store_true')
    parser.add_argument('--fix1', action='store_true')
    parser.add_argument('--forms', action='store_true', help='resume only correction form gates')
    args = parser.parse_args()
    home, tmp = ROOT / 'tmp/h', ROOT / 'tmp/t'
    home.mkdir(parents=True, exist_ok=True); tmp.mkdir(parents=True, exist_ok=True)
    env = {'PATH': os.environ['PATH'], 'HOME': str(home), 'TMPDIR': str(tmp), 'LANG': 'C.UTF-8',
           'PYTHONDONTWRITEBYTECODE': '1', 'GIT_CEILING_DIRECTORIES': str(ROOT / 'tmp'),
           'VALIDATE_STD_SHELLCHECK': '/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck',
           'SDACHA_TIMEOUT_SEK': '1800', 'SDACHA_BUDZHET_SEK': '2700'}
    commands = [(B + ['--model'], 0), (B + ['--stabs'], 0), (B + ['--repo', '.'], 1),
                (B + ['--catalog'], 0), (B + ['--sintaksis'], 0),
                (['python3', '-B', str(HERE / 'context.py')], 0),
                (['bash', 'scripts/check_spec_ready.sh', '.', C], 0),
                (['bash', 'scripts/check_provodka.sh', '--grammar', '.', C], 0),
                (['bash', 'scripts/check_sdacha.sh', '.', C, '--run'], 0),
                (['bash', 'scripts/check_provodka.sh', '.', C], 1)]
    if args.capture:
        commands = [(['python3', '-B', str(HERE / 'context.py'), '--capture'], 0)]
    if args.regressions:
        commands = [(['bash', f'fixtures/workshop_project/{family}/red_{family}.sh', '--repo', '.'], 0)
                    for family in ('klass_nahodki_171', 'odin_klass_dyry_245')]
    if args.fix1:
        commands = commands[:3] + [
            (['bash', 'scripts/check_sdacha.sh', '.', C, '--run'], 0),
            (['bash', 'scripts/pre_critic.sh', '--repo', str(ROOT), C], 0)]
        if args.forms:
            commands = commands[3:]
    results = []
    suffix = ('-fix1-forms' if args.fix1 and args.forms else '-fix1' if args.fix1
              else '-regressions' if args.regressions else '-capture' if args.capture else '')
    for command, expected in commands:
        start = time.monotonic()
        p = subprocess.run(command, cwd=ROOT, env=env, capture_output=True, timeout=3000)
        row = dict(command=command, expected=expected, rc=p.returncode,
                   seconds=round(time.monotonic() - start, 2), stdout=p.stdout.decode(), stderr=p.stderr.decode())
        results.append(row)
        (HERE / ('evidence' + suffix + '.json')).write_text(json.dumps(results, ensure_ascii=False, indent=2) + '\n')
        (HERE / ('evidence' + suffix + '.txt')).write_text('\n'.join(
            '$ ' + ' '.join(x['command']) + '\nRC ' + str(x['rc']) + ' EXPECTED ' + str(x['expected'])
            + '\nSTDOUT\n' + x['stdout'] + '\nSTDERR\n' + x['stderr'] for x in results))
        print('COMMAND', ' '.join(command), 'RC', p.returncode, 'EXPECTED', expected, 'SECONDS', row['seconds'], flush=True)
        print('\n'.join((row['stdout'] + row['stderr']).splitlines()[-4:]), flush=True)
        if p.returncode != expected: return 1
    print('UNEXPECTED', sum(x['rc'] != x['expected'] for x in results), flush=True)
    return 0


if __name__ == '__main__':
    try: sys.exit(main())
    except (OSError, ValueError, subprocess.SubprocessError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr); sys.exit(2)
