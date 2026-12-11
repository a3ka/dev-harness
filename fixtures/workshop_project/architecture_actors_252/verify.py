#!/usr/bin/env python3
"""Assigned author checks, sequential and clean; never runs judges or production merge."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PREFIX = 'fixtures/workshop_project/architecture_actors_252/'
CONTRACT = 'contracts/252-architecture-actors.md'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--regression', action='store_true')
    args = parser.parse_args()
    home, temporary = ROOT / 'tmp/h', ROOT / 'tmp/t'
    home.mkdir(parents=True, exist_ok=True)
    temporary.mkdir(parents=True, exist_ok=True)
    environment = ['env', '-i', 'PATH=' + os.environ['PATH'], 'HOME=' + str(home), 'TMPDIR=' + str(temporary),
                   'LANG=C.UTF-8', 'GIT_CEILING_DIRECTORIES=' + str(ROOT / 'tmp'),
                   'VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck',
                   'SDACHA_TIMEOUT_SEK=1800', 'SDACHA_BUDZHET_SEK=3600']
    battery = ['bash', PREFIX + 'red_actors_252.sh']
    jobs = [(battery + ['--' + mode], 0) for mode in ('model', 'stabs', 'legacy', 'catalog', 'sintaksis')]
    jobs += [(battery + ['--repo', '.'], 1),
             (['fixtures/workshop_project/architecture_actors_252/red_actors_252_context.py'], 0),
             (['bash', 'scripts/check_threat_model.sh', '.', CONTRACT], 0),
             (['bash', 'fixtures/parsing_hygiene_battery/run_battery.sh',
               '../../workshop_project/architecture_actors_252/parsing_profile'], 0),
             (['bash', 'scripts/check_spec_ready.sh', '.', CONTRACT], 0),
             (['bash', 'scripts/check_provodka.sh', '--grammar', '.', CONTRACT], 0),
             (['bash', 'scripts/check_sdacha.sh', '.', CONTRACT, '--run'], 0),
             (['bash', 'scripts/check_provodka.sh', '.', CONTRACT], 0)]
    if args.regression:
        jobs = [(['bash', 'fixtures/workshop_project/architecture_steward_186/red_architecture_186.sh', '--repo', '.'], 0)]
    records = []
    for argv, expected in jobs:
        started = time.monotonic()
        p = subprocess.run(environment + argv, cwd=ROOT, capture_output=True, text=True, timeout=3600)
        records.append({'argv': argv, 'expected': expected, 'rc': p.returncode,
                        'seconds': round(time.monotonic() - started, 2), 'stdout': p.stdout, 'stderr': p.stderr})
        print('CHECK', ' '.join(argv), 'RC', p.returncode, 'EXPECTED', expected, flush=True)
    suffix = '-regression' if args.regression else ''
    (HERE / ('evidence' + suffix + '.json')).write_text(json.dumps(records, ensure_ascii=False, indent=2) + '\n')
    (HERE / ('evidence' + suffix + '.txt')).write_text('\n'.join(
        'COMMAND ' + ' '.join(r['argv']) + '\nRC ' + str(r['rc']) + '\nEXPECTED ' + str(r['expected']) +
        '\nSTDOUT\n' + r['stdout'] + '\nSTDERR\n' + r['stderr'] for r in records))
    unexpected = sum(r['rc'] != r['expected'] for r in records)
    print('UNEXPECTED', unexpected)
    return int(bool(unexpected))


if __name__ == '__main__':
    sys.exit(main())
