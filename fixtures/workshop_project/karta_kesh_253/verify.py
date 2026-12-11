#!/usr/bin/env python3
"""Requested solo env-i checks with complete, durable rc/stdout/stderr evidence."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
B = ['bash', 'fixtures/workshop_project/karta_kesh_253/red_karta_kesh_253.sh']
C = 'contracts/253-karta-kesh-kljuch.md'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--forms', action='store_true')
    parser.add_argument('--core', action='store_true')
    parser.add_argument('--forms-repaired', action='store_true')
    args = parser.parse_args()
    home, tmp = ROOT / 'tmp/h', ROOT / 'tmp/t'
    home.mkdir(parents=True, exist_ok=True); tmp.mkdir(parents=True, exist_ok=True)
    env = dict(PATH=os.environ['PATH'], HOME=str(home), TMPDIR=str(tmp), LANG='C.UTF-8',
               PYTHONDONTWRITEBYTECODE='1', GIT_CEILING_DIRECTORIES=str(ROOT / 'tmp'),
               VALIDATE_STD_SHELLCHECK='/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck',
               SDACHA_TIMEOUT_SEK='1800', SDACHA_BUDZHET_SEK='2700')
    core = [(B + ['--model'], 0), (B + ['--stabs'], 0), (B + ['--repo', '.'], 1),
            (B + ['--catalog'], 0), (B + ['--sintaksis'], 0),
            (['python3', '-B', str(HERE / 'context.py')], 0)]
    forms = [(['bash', 'scripts/check_sdacha.sh', '.', C, '--run'], 0),
             (['bash', 'scripts/check_fork_route.sh', '--root', '.'], 0),
             (['bash', 'scripts/pre_critic.sh', '--repo', str(ROOT), C], 0),
             (['bash', 'scripts/check_provodka.sh', '.', C], 0),
             (['bash', 'scripts/check_project_sources.sh', '--repo', str(ROOT),
               '--contract', C, '--stage', 'done'], 0)]
    repaired = [forms[0], forms[2], forms[4]]
    commands = repaired if args.forms_repaired else forms if args.forms else core if args.core else core + forms
    results = []
    suffix = '-forms-repaired' if args.forms_repaired else '-forms' if args.forms else '-core' if args.core else ''
    for command, expected in commands:
        start = time.monotonic()
        p = subprocess.run(command, cwd=ROOT, env=env, capture_output=True, timeout=3300)
        row = dict(command=command, expected=expected, rc=p.returncode,
                   seconds=round(time.monotonic() - start, 2),
                   stdout=p.stdout.decode('utf-8', 'replace'), stderr=p.stderr.decode('utf-8', 'replace'))
        results.append(row)
        (HERE / ('evidence' + suffix + '.json')).write_text(json.dumps(results, ensure_ascii=False, indent=2) + '\n')
        (HERE / ('evidence' + suffix + '.txt')).write_text('\n'.join(
            '$ ' + ' '.join(x['command']) + '\nRC ' + str(x['rc']) + ' EXPECTED ' + str(x['expected'])
            + '\nSTDOUT\n' + x['stdout'] + '\nSTDERR\n' + x['stderr'] for x in results))
        print('COMMAND', ' '.join(command), 'RC', p.returncode, 'EXPECTED', expected, 'SECONDS', row['seconds'], flush=True)
        print('\n'.join((row['stdout'] + row['stderr']).splitlines()[-5:]), flush=True)
        if p.returncode != expected and not args.forms:
            return 1
    unexpected = sum(x['rc'] != x['expected'] for x in results)
    print('UNEXPECTED', unexpected, flush=True)
    return int(bool(unexpected))


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, ValueError, subprocess.SubprocessError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr); sys.exit(2)
