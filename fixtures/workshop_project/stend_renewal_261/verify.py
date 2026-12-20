#!/usr/bin/env python3
"""Record actual offline commands/stdout/stderr/rc on the current fixture object."""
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
    p.add_argument('--before', choices=('main', 'impl'))
    p.add_argument('--regressions', action='store_true')
    a = p.parse_args()
    transcript, failures = [], 0
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
    env.setdefault('VALIDATE_STD_SHELLCHECK', '/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck')
    env.update(SDACHA_BUDZHET_SEK='7200', SDACHA_TIMEOUT_SEK='4200')

    def run(label, argv, expected, cwd=ROOT, timeout=4200):
        nonlocal failures
        load = os.getloadavg()[0]
        if load >= 24:
            transcript.append(f'{label}: NOT_RUN RESOURCE_PRECONDITION load1={load}\n')
            failures += 1
            return None
        result = subprocess.run(argv, cwd=cwd, env=env, capture_output=True, text=True, timeout=timeout)
        transcript.append('COMMAND ' + ' '.join(map(str, argv)) + '\nCWD ' + str(cwd) +
                          f'\nLOAD1 {load}\nSTDOUT\n' + result.stdout + '\nSTDERR\n' + result.stderr +
                          f'\nRC {result.returncode} EXPECTED {expected}\n')
        print(label, 'rc', result.returncode, 'expected', expected, flush=True)
        failures += result.returncode != expected
        return result

    sha = subprocess.run(['git', 'rev-parse', 'HEAD'], cwd=ROOT, check=True, capture_output=True, text=True).stdout.strip()
    transcript.append('OBJECT ' + sha + '\n')
    for name in ('probe.py', 'bridge_reference.py', 'verify.py', 'SDACHA.md'):
        blob = subprocess.run(['git', 'hash-object', str(HERE / name)], cwd=ROOT,
                              check=True, capture_output=True, text=True).stdout.strip()
        transcript.append('FIXTURE_BLOB ' + name + ' ' + blob + '\n')
    if a.sdacha:
        commands = [('sdacha', ['bash', 'scripts/check_sdacha.sh', str(ROOT), CONTRACT, '--run'], 0)]
        suffix = 'sdacha'
    elif a.regressions:
        commands = [('legacy-254', ['bash', 'fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh', '--repo', '.'], 0),
                    ('agent-257-integration-block', ['bash', 'fixtures/workshop_project/stend_agent_257/red_stend_agent_257.sh', '--repo', '.'], 1)]
        suffix = 'regressions'
    elif a.before:
        suffix = 'before-' + a.before
        (ROOT / 'tmp').mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(prefix='before-261-', dir=ROOT / 'tmp') as tmp:
            clone = Path(tmp) / 'repo'
            ref = 'origin/main' if a.before == 'main' else 'wip/261/impl'
            revision = subprocess.run(['git', 'rev-parse', ref], cwd=ROOT, check=True,
                                      capture_output=True, text=True).stdout.strip()
            transcript.append('BEFORE_REF ' + ref + ' ' + revision + '\n')
            created = run('clone', ['git', 'clone', '--no-hardlinks', '--no-checkout', str(ROOT), str(clone)], 0)
            if created and created.returncode == 0:
                selected = run('select-before', ['git', 'switch', '--detach', revision], 0, cwd=clone)
                if selected and selected.returncode == 0:
                    shutil.copytree(HERE, clone / B.rsplit('/', 1)[0], dirs_exist_ok=True,
                                    ignore=shutil.ignore_patterns('__pycache__', 'evidence*.txt', 'renewal-261-*', 'renewal-mutant-261-*'))
                    argv = ['bash', B, '--repo', '.']
                    if a.before == 'impl':
                        argv += ['--case', 'bridge-agent-requires-secret']
                    result = run('before-' + a.before, argv, 1, cwd=clone)
                    if result:
                        if a.before == 'main':
                            from probe import CASES
                            rows = [line.split() for line in result.stdout.splitlines() if line.startswith('CELL ')]
                            valid = ({row[1] for row in rows} == set(CASES) and
                                     {row[1] for row in rows if row[2] == 'GREEN'} == {'bridge-disabled'} and
                                     'SUBJECT_MISSING' in result.stdout and
                                     'BRIDGE_RENEWAL_MISSING' in result.stdout and
                                     'AGENT_COMMAND_UNWRAPPED' in result.stdout and
                                     'CHECKER_EXCEPTION' not in result.stdout)
                        else:
                            valid = ('CELL bridge-agent-requires-secret RED ' in result.stdout and
                                     'RENEWAL_PREREQUISITE_NOT_ENFORCED' in result.stdout and
                                     'CHECKER_EXCEPTION' not in result.stdout)
                        failures += not valid
                        transcript.append('BEFORE_NAMED_RED ' + str(valid) + '\n')
        commands = []
    else:
        suffix = 'doors'
        commands = [('production', ['bash', B, '--repo', '.'], 0),
                    ('model', ['bash', B, '--model'], 0),
                    ('stabs', ['bash', B, '--stabs'], 0),
                    ('catalog', ['bash', B, '--catalog'], 0),
                    ('syntax', ['bash', B, '--sintaksis'], 0),
                    ('precision', ['bash', 'scripts/check_precision_gate.sh', str(ROOT), CONTRACT], 0),
                    ('threat', ['bash', 'scripts/check_threat_model.sh', str(ROOT), CONTRACT], 0),
                    ('wiring', ['bash', 'scripts/check_provodka.sh', '--grammar', str(ROOT), CONTRACT], 0),
                    ('spec', ['bash', 'scripts/check_spec_ready.sh', str(ROOT), CONTRACT], 0),
                    ('ceilings', ['bash', 'scripts/check_ceilings.sh', str(ROOT)], 0)]
    for label, argv, expected in commands:
        result = run(label, argv, expected)
        if result and label == 'agent-257-integration-block':
            reds = {line.split()[1] for line in result.stdout.splitlines()
                    if line.startswith('CELL ') and ' RED ' in line}
            valid = reds == {'bridge-enabled', 'bridge-needs-env', 'bridge-failed'}
            failures += not valid
            transcript.append('EXACT_257_INTEGRATION_BLOCK ' + str(valid) + '\n')
    transcript.append(f'AUTHOR_CHECK_FAILURES {failures}\n')
    (HERE / ('evidence-fix2-' + suffix + '.txt')).write_text('\n'.join(transcript))
    print('AUTHOR_CHECK_FAILURES', failures)
    return int(bool(failures))


if __name__ == '__main__':
    raise SystemExit(main())
