#!/usr/bin/env python3
"""Assigned author checks only, sequential, raw evidence; never freeze/pre_critic."""
import json
import os
from pathlib import Path
import subprocess
import sys
import time
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PRE_V2 = '--before-v2' in sys.argv
if PRE_V2:
    sys.argv.remove('--before-v2')
PREFIX = 'fixtures/workshop_project/odin_klass_dyry_245/'
B = PREFIX+'red_odin_klass_dyry_245.sh'
C = 'contracts/245-odin-klass-dyry-sessii.md'
COMMANDS = [
    (['python3','-B',PREFIX+'consumer_source.py'],0),
    (['bash',B,'--catalog'],0),
    (['bash',B,'--sintaksis'],0),
    (['bash',B,'--model'],0),
    (['bash',B,'--stabs'],0),
    (['bash',B,'--repo','.'],1 if PRE_V2 else 0),
    (['python3','-B',PREFIX+'context.py'],0),
    *([] if PRE_V2 else [
        (['bash','scripts/check_spec_ready.sh','.',C],0),
        (['bash','scripts/check_provodka.sh','--grammar','.',C],0),
        (['bash','scripts/check_provodka.sh','.',C],0),
        (['bash','scripts/check_ceilings.sh','.'],0),
        (['bash','scripts/check_sdacha.sh','.',C,'--run'],0),
    ]),
]


def main():
    env = os.environ.copy()
    scratch = Path(os.environ.get('TMPDIR', '/tmp'))
    env.update(TMPDIR=str(scratch),PYTHONDONTWRITEBYTECODE='1',
        SDACHA_TIMEOUT_SEK='1500',SDACHA_BUDZHET_SEK='3000',
        VALIDATE_STD_SHELLCHECK='/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck')
    scratch.mkdir(parents=True,exist_ok=True)
    start = int(sys.argv[1]) if len(sys.argv)>1 else 0
    # Preserve historical evidence while fixing the reported trailing spaces.
    evidence = HERE/'evidence.txt'
    evidence.write_text('\n'.join(line.rstrip() for line in evidence.read_text().splitlines())+'\n')
    failed = False
    with evidence.open('a') as log:
        log.write('\n245 V2 '+('BEFORE_IMPLEMENTATION' if PRE_V2 else 'IMPLEMENTED')+'\n')
        for command,expected in COMMANDS[start:]:
            at = time.monotonic()
            p = subprocess.run(command,cwd=ROOT,env=env,capture_output=True,timeout=3200)
            row = dict(command=command,expected=expected,rc=p.returncode,seconds=round(time.monotonic()-at,3))
            log.write(json.dumps(row,ensure_ascii=False)+'\nSTDOUT\n'+p.stdout.decode('utf-8','replace')+
                      '\nSTDERR\n'+p.stderr.decode('utf-8','replace')+'\nEND\n')
            log.flush()
            if PRE_V2 and command == ['bash',B,'--repo','.']:
                red = [line.split()[1] for line in p.stdout.decode().splitlines() if line.startswith('RED ')]
                if red != ['hook-bare-rc2','config-timeout-above-budget','hook-consumer-race','hook-abort-signal']:
                    print('UNEXPECTED_BEFORE_V2_CELLS',red,flush=True)
                    failed = True
            print(json.dumps(row,ensure_ascii=False),flush=True)
            if p.returncode != expected:
                failed = True
    return int(failed)


if __name__ == '__main__': sys.exit(main())
