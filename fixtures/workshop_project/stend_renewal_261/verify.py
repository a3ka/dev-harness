#!/usr/bin/env python3
"""Record actual offline commands/stdout/stderr/rc on the current fixture object."""
import argparse
import contextlib
import io
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CONTRACT = 'contracts/261-stend-prodlenie-dopuskov.md'
B = 'fixtures/workshop_project/stend_renewal_261/red_stend_renewal_261.sh'


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--sdacha', action='store_true')
    p.add_argument('--before', choices=('main', 'impl'))
    p.add_argument('--regressions', action='store_true')
    p.add_argument('--redcells', action='store_true',
                   help='Record the adversary red checkpoint before production repair')
    p.add_argument('--lf-cells', action='store_true',
                   help='Record the LF-end-anchor checkpoint before production schema repair')
    p.add_argument('--observe-survey', action='store_true',
                   help='Record related timestamp inputs already rejected by production')
    a = p.parse_args()
    transcript, failures = [], 0
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
    env.setdefault('VALIDATE_STD_SHELLCHECK', '/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck')
    env.update(SDACHA_BUDZHET_SEK='7200', SDACHA_TIMEOUT_SEK='4200')
    env['TMPDIR'] = str(ROOT / 'tmp/j')
    Path(env['TMPDIR']).mkdir(parents=True, exist_ok=True)

    def run(label, argv, expected, cwd=ROOT, timeout=4200):
        nonlocal failures
        load = os.getloadavg()[0]
        while (a.redcells or a.lf_cells) and load >= 24:
            transcript.append(f'{label}: RESOURCE_WAIT load1={load}\n')
            time.sleep(15)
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
    for name in ('probe.py', 'reference.py', 'bridge_reference.py', 'renewal-runtime.cjs',
                 'renewal.schema.json', 'verify.py', 'SDACHA.md'):
        blob = subprocess.run(['git', 'hash-object', str(HERE / name)], cwd=ROOT,
                              check=True, capture_output=True, text=True).stdout.strip()
        transcript.append('FIXTURE_BLOB ' + name + ' ' + blob + '\n')
    if a.observe_survey:
        from probe import load, SUBJECT
        subject = load(ROOT / SUBJECT)
        with tempfile.TemporaryDirectory(prefix='observe-survey-261-', dir=env['TMPDIR']) as tmp:
            path = Path(tmp) / 'api.log'
            for label, stamp in (('nan', float('nan')), ('negative-infinity', float('-inf')),
                                 ('boolean', True), ('string', '2000')):
                record = {'time': stamp, 'msg': 'service lifecycle tick',
                          'renewed': [{'serviceRole': 'brokeros_agent_router', 'scopeId': 's', 'untilAt': 'u'}]}
                data = json.dumps(record) + '\n'
                path.write_text(data)
                out, err = io.StringIO(), io.StringIO()
                with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                    rc = subject.main(['observe', '--log-file', str(path), '--since-ms', '1000'])
                transcript.append(f'INPUT {label} {data}STDOUT\n{out.getvalue()}STDERR\n{err.getvalue()}RC {rc}\n')
                failures += (rc, out.getvalue(), err.getvalue()) != (1, 'RENEWAL: TICK_NOT_OBSERVED\n', '')
        transcript.append(f'AUTHOR_CHECK_FAILURES {failures}\n')
        (HERE / 'evidence-redcells-survey.txt').write_text('\n'.join(transcript))
        print('AUTHOR_CHECK_FAILURES', failures)
        return int(bool(failures))
    if a.sdacha:
        commands = [('sdacha', ['bash', 'scripts/check_sdacha.sh', str(ROOT), CONTRACT, '--run'], 0)]
        suffix = 'sdacha'
    elif a.regressions:
        commands = [('legacy-254', ['bash', 'fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh', '--repo', '.'], 0),
                    ('agent-257', ['bash', 'fixtures/workshop_project/stend_agent_257/red_stend_agent_257.sh', '--repo', '.'], 0),
                    ('agent-257-model', ['bash', 'fixtures/workshop_project/stend_agent_257/red_stend_agent_257.sh', '--model'], 0),
                    ('agent-257-stabs', ['bash', 'fixtures/workshop_project/stend_agent_257/red_stend_agent_257.sh', '--stabs'], 0)]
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
    elif a.redcells or a.lf_cells:
        suffix = 'lf-cells' if a.lf_cells else 'redcells2'
        commands = [('model', ['nice', '-n', '10', 'bash', B, '--model'], 0),
                    ('stabs', ['nice', '-n', '10', 'bash', B, '--stabs'], 0),
                    ('catalog', ['nice', '-n', '10', 'bash', B, '--catalog'], 0),
                    ('syntax', ['nice', '-n', '10', 'bash', B, '--sintaksis'], 0),
                    ('production', ['nice', '-n', '10', 'bash', B, '--repo', '.'], 1)]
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
        if (a.redcells or a.lf_cells) and label == 'production' and result:
            from probe import CASES
            rows = [line.split() for line in result.stdout.splitlines() if line.startswith('CELL ')]
            if a.lf_cells:
                from probe import LINE_FIELDS
                expected_red = {f'line-{field}-lf-tail': 'RC_OR_OUTPUT,EFFECT_BEFORE_VALIDATION'
                                for field in LINE_FIELDS}
                expected_red['schema-canon'] = 'SCHEMA_DRIFT'
            else:
                from probe import COMPOSE_VALUES, COMPOSE_WRITE
                expected_red = {name: 'RC_OR_OUTPUT,EFFECT_BEFORE_VALIDATION'
                                for name in COMPOSE_VALUES}
                expected_red.update({name: 'EFFECT_BEFORE_VALIDATION' for name in COMPOSE_WRITE})
            actual_red = {row[1]: row[3] for row in rows if row[2] == 'RED'}
            valid = (len(rows) == len(CASES) and {row[1] for row in rows} == set(CASES)
                     and actual_red == expected_red)
            transcript.append('PRODUCTION_EXACT_RED ' + str(valid) + '\n')
            failures += not valid
    transcript.append(f'AUTHOR_CHECK_FAILURES {failures}\n')
    prefix = 'evidence-v2-' if not a.before else 'evidence-fix2-'
    (HERE / (prefix + suffix + '.txt')).write_text('\n'.join(transcript))
    print('AUTHOR_CHECK_FAILURES', failures)
    return int(bool(failures))


if __name__ == '__main__':
    raise SystemExit(main())
