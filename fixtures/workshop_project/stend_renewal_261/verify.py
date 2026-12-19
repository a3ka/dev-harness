#!/usr/bin/env python3
"""Run the requested offline author checks; record actual stdout/stderr/rc."""
import argparse
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CONTRACT = 'contracts/261-stend-prodlenie-dopuskov.md'
B = 'fixtures/workshop_project/stend_renewal_261/red_stend_renewal_261.sh'


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--sdacha', action='store_true')
    a = p.parse_args()
    commands = [('stabs', ['bash', B, '--stabs'], 0),
                ('model', ['bash', B, '--model'], 0),
                ('catalog', ['bash', B, '--catalog'], 0),
                ('syntax', ['bash', B, '--sintaksis'], 0),
                ('production-before', ['bash', B, '--repo', '.'], 1),
                ('precision', ['bash', 'scripts/check_precision_gate.sh', str(ROOT), CONTRACT], 0),
                ('threat', ['bash', 'scripts/check_threat_model.sh', str(ROOT), CONTRACT], 0),
                ('wiring', ['bash', 'scripts/check_provodka.sh', '--grammar', str(ROOT), CONTRACT], 0),
                ('spec', ['bash', 'scripts/check_spec_ready.sh', str(ROOT), CONTRACT], 0),
                ('ceilings', ['bash', 'scripts/check_ceilings.sh', str(ROOT)], 0)]
    if a.sdacha:
        commands = [('sdacha', ['bash', 'scripts/check_sdacha.sh', str(ROOT), CONTRACT, '--run'], 0)]
    transcript, failures = [], 0
    usage = shutil.disk_usage(ROOT)
    allowed = os.getloadavg()[0] < 24 and usage.used / usage.total < .85
    for label, argv, expected in commands:
        if label in ('stabs', 'sdacha') and not allowed:
            transcript.append(label + ': NOT_RUN RESOURCE_PRECONDITION\n')
            failures += 1
            continue
        with tempfile.TemporaryDirectory(prefix='check-tmp-261-', dir=HERE) as tmp:
            env = dict(os.environ, TMPDIR=tmp, PYTHONDONTWRITEBYTECODE='1')
            env.setdefault('VALIDATE_STD_SHELLCHECK', '/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck')
            result = subprocess.run(argv, cwd=ROOT, env=env, capture_output=True, text=True, timeout=1000)
        transcript.append('COMMAND ' + ' '.join(argv) + '\nSTDOUT\n' + result.stdout +
                          '\nSTDERR\n' + result.stderr + f'\nRC {result.returncode} EXPECTED {expected}\n')
        print(label, 'rc', result.returncode, 'expected', expected, flush=True)
        failures += result.returncode != expected
        if label == 'production-before':
            # Wrong exceptions or a vacuous red are not the promised before-state.
            from probe import CASES
            lines = result.stdout.splitlines()
            expected_green = {'bridge-disabled'}
            green = {line.split()[1] for line in lines if line.startswith('CELL ') and line.endswith(' GREEN')}
            seen = {line.split()[1] for line in lines if line.startswith('CELL ')}
            if seen != set(CASES) or green != expected_green or 'CHECKER_EXCEPTION' in result.stdout:
                failures += 1
                transcript.append('BEFORE_STATE_SET_MISMATCH\n')
    transcript.append(f'AUTHOR_CHECK_FAILURES {failures}\n')
    (HERE / ('evidence-sdacha.txt' if a.sdacha else 'evidence.txt')).write_text('\n'.join(transcript))
    print('AUTHOR_CHECK_FAILURES', failures)
    return int(bool(failures))


if __name__ == '__main__':
    raise SystemExit(main())
