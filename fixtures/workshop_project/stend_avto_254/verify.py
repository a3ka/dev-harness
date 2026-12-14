#!/usr/bin/env python3
"""Sequential author checks with unmodified stdout/stderr/rc evidence."""
from pathlib import Path
import os
import subprocess
import sys
import regressions
import installation_cases
import environment_cases
import runtime_auth_cases
import probe

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
COMMANDS = [
    ('model', ['bash', str(HERE / 'red_stend_avto_254.sh'), '--model'], 0),
    ('stabs', ['bash', str(HERE / 'red_stend_avto_254.sh'), '--stabs'], 0),
    ('catalog', ['bash', str(HERE / 'red_stend_avto_254.sh'), '--catalog'], 0),
    ('syntax', ['bash', str(HERE / 'red_stend_avto_254.sh'), '--sintaksis'], 0),
    ('live-without-env', ['bash', str(HERE / 'red_stend_avto_254.sh'), '--live'], 2),
    ('installation-after-B2', ['bash', str(HERE / 'red_stend_avto_254.sh'), '--installation'], 0),
    ('context', [sys.executable, '-B', str(HERE / 'context.py')], 0),
    ('production-after-implementation', ['bash', str(HERE / 'red_stend_avto_254.sh'), '--repo', str(ROOT)], 0),
    *[('production-cell-' + case,
       ['bash', str(HERE / 'red_stend_avto_254.sh'), '--repo', str(ROOT), '--case', case], 0)
      for case in (*[name for name in regressions.WRITE_FAILURES if name != 'checkpoint-failed'],
                   'candidate-slot-collision', 'station-ports-mismatch',
                   'installed-executables', 'installed-deploy-environment', 'installed-source-canonical',
                   'installed-source-owner-only', 'installed-source-other-only',
                   *runtime_auth_cases.CASES)],
    ('production-slot-mutant', [sys.executable, '-B', str(HERE / 'regressions.py'), str(ROOT)], 0),
    ('ceilings', ['bash', str(ROOT / 'scripts/check_ceilings.sh')], 0),
    ('image-closure-controls', [sys.executable, '-B', str(HERE / 'image_closure.py'), '--selftest'], 0),
    ('environment-controls', [sys.executable, '-B', str(HERE / 'environment_cases.py'), '--selftest'], 0),
    ('hygiene', ['bash', str(HERE / 'hygiene.sh')], 0),
    ('consumer', ['bash', str(ROOT / 'scripts/check_spec_ready.sh'), str(ROOT), 'contracts/254-stend-avto.md'], 0),
    ('grammar', ['bash', str(ROOT / 'scripts/check_provodka.sh'), '--grammar', str(ROOT), 'contracts/254-stend-avto.md'], 0),
    ('threat', ['bash', str(ROOT / 'scripts/check_threat_model.sh'), str(ROOT), 'contracts/254-stend-avto.md'], 0),
]

def main():
    failures = 0
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
    if sys.argv[1:] == ['--sdacha']:
        command = ['bash', str(ROOT / 'scripts/check_sdacha.sh'), str(ROOT), 'contracts/254-stend-avto.md', '--run']
        r = subprocess.run(command, cwd=ROOT, env=env, text=True, capture_output=True, timeout=3600)
        (HERE / 'evidence-sdacha.txt').write_text('$ ' + ' '.join(command) + '\nSTDOUT:\n' + r.stdout + '\nSTDERR:\n' + r.stderr + '\nRC: ' + str(r.returncode) + '\n')
        print(r.stdout, end='')
        print(r.stderr, end='', file=sys.stderr)
        return r.returncode
    red_only = sys.argv[1:] == ['--red-cases']
    image_red = sys.argv[1:] == ['--image-red']
    independent = sys.argv[1:] == ['--independent']
    arbitration_red = sys.argv[1:] == ['--arbitration-red']
    compose_canon = sys.argv[1:] == ['--compose-canon']
    if sys.argv[1:] and not (red_only or image_red or independent or arbitration_red or compose_canon):
        raise SystemExit('usage: verify.py [--sdacha | --red-cases | --image-red | --independent | --arbitration-red | --compose-canon]')
    commands = [(name, command, expected) for name, command, expected in COMMANDS
                if (not red_only or name.startswith('production-cell-'))
                and (not image_red or name == 'production-after-implementation')
                and (not independent or name in ('model', 'stabs', 'catalog', 'syntax', 'context'))]
    evidence = 'evidence-independent.txt' if independent else 'evidence.txt'
    if arbitration_red:
        cases = (*runtime_auth_cases.compose_email_cases.CASES, *runtime_auth_cases.seed_cleanup_cases.CASES)
        commands = [('arbitration-red-' + case,
                     ['bash', str(HERE / 'red_stend_avto_254.sh'), '--repo', str(ROOT), '--case', case], 1)
                    for case in cases]
        commands += [('honest-neighbor-' + case,
                      ['bash', str(HERE / 'red_stend_avto_254.sh'), '--repo', str(ROOT), '--case', case], 0)
                     for case in ('robot-seed-fresh', 'robot-seed-repeat-cooldown')]
        evidence = 'evidence-arbitration-red.txt'
    if compose_canon:
        commands = [('compose-canonical', [sys.executable, '-B', str(HERE / 'compose_email_cases.py')], 0)]
        evidence = 'evidence-compose-canon.txt'
    with (HERE / evidence).open('a' if red_only or image_red else 'w') as stream:
        for name, command, expected in commands:
            r = subprocess.run(command, cwd=ROOT, env=env, text=True, capture_output=True, timeout=1800)
            stream.write('$ ' + ' '.join(command) + '\nSTDOUT:\n' + r.stdout + '\nSTDERR:\n' + r.stderr + '\nRC: ' + str(r.returncode) + '\n')
            stream.flush()
            print(name, 'rc', r.returncode, 'expected', expected, flush=True)
            failures += r.returncode != expected
            if arbitration_red:
                cells = [line for line in r.stdout.splitlines() if line.startswith('CELL ')]
                polarity = 'RED' if expected else 'GREEN'
                failures += len(cells) != 1 or len(cells[0].split()) < 3 or cells[0].split()[2] != polarity
                print('\n'.join(cells), flush=True)
            if name == 'live-without-env':
                failures += r.stdout != 'UNMEASURABLE: NEEDS_ENV: CANDIDATE_MEASUREMENT\n' or bool(r.stderr)
            if name == 'production-after-implementation':
                lines = r.stdout.splitlines()
                actual_red = {line.split()[1] for line in lines
                              if line.startswith('CELL ') and line.split()[2] == 'RED'}
                expected_red = set()
                failures += actual_red != expected_red
                print('EXACT_RED', sorted(actual_red), 'EXPECTED', sorted(expected_red), flush=True)
                expected_summary = f'CELLS {len(probe.CASES)} FAILURES 0'
                actual_summaries = [line for line in lines if line.startswith('CELLS ')]
                failures += actual_summaries != [expected_summary]
                print('EXACT_SUMMARY', actual_summaries, 'EXPECTED', expected_summary, flush=True)
                expected_green = {'image-closure', 'image-back-checkout', *environment_cases.CASES, *runtime_auth_cases.CASES}
                missing_green = {case for case in expected_green if f'CELL {case} GREEN' not in lines}
                failures += bool(missing_green)
                print('MISSING_GREEN', sorted(missing_green), flush=True)
    print('AUTHOR_CHECK_FAILURES', failures)
    return int(bool(failures))

if __name__ == '__main__':
    raise SystemExit(main())
