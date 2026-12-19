#!/usr/bin/env python3
"""Sequential author acceptance with bounded load waiting and owned scratch cleanup."""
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
HERE = Path(__file__).resolve().parent
CONTRACT = 'contracts/260-dver-arhitektury-l2-vneshnij-objekt.md'
B = ['bash', 'fixtures/workshop_project/architecture_door_260/red_architecture_260.sh']
BASE = '5c92b8c3c8b17b3e1cf65ae7c085ee1a8e33a962'


def capacity():
    disk = shutil.disk_usage(ROOT)
    if disk.used / disk.total >= .85:
        raise RuntimeError('BLOCK_ENV: disk >= 85%')
    for attempt in range(21):
        load = float(Path('/proc/loadavg').read_text().split()[0])
        print('LOAD', load, 'ATTEMPT', attempt, flush=True)
        if load < 24: return
        if attempt == 20: raise RuntimeError('BLOCK_ENV: load >= 24 for 40 minutes')
        time.sleep(120)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--zones', action='store_true')
    ap.add_argument('--capture', action='store_true')
    ap.add_argument('--resume-sdacha', action='store_true')
    ap.add_argument('--schema-repair', action='store_true',
                    help='measure the adversary schema defect before production repair')
    ap.add_argument('--production-residuals', action='store_true')
    a = ap.parse_args()
    (ROOT / 'tmp').mkdir(exist_ok=True)
    evidence = json.loads((HERE / 'evidence.json').read_text()) if a.resume_sdacha else []
    suffix = '-schema-repair' if a.schema_repair else '-production-residuals' if a.production_residuals else '-zones' if a.zones else ''
    with tempfile.TemporaryDirectory(prefix='verify-260-', dir=ROOT / 'tmp') as scratch:
        env = dict(os.environ, TMPDIR=scratch, PYTHONDONTWRITEBYTECODE='1',
                   VALIDATE_STD_SHELLCHECK='/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck')
        def run(name, argv, expected=0, heavy=True):
            if heavy: capacity()
            start = time.monotonic()
            r = subprocess.run(list(map(str, argv)), cwd=ROOT, env=env, text=True, capture_output=True)
            row = {'name': name, 'argv': list(map(str, argv)), 'expected': expected, 'rc': r.returncode,
                   'seconds': round(time.monotonic() - start, 3), 'stdout': r.stdout, 'stderr': r.stderr}
            evidence.append(row)
            (HERE / ('evidence' + suffix + '.json')).write_text(json.dumps(evidence, ensure_ascii=False, indent=2) + '\n')
            (HERE / ('evidence' + suffix + '.txt')).write_text('\n'.join(
                '$ ' + ' '.join(x['argv']) + '\nrc=' + str(x['rc']) + '\n' + x['stdout'] + x['stderr'] for x in evidence))
            print(name, 'RC', r.returncode, 'EXPECTED', expected, 'SECONDS', row['seconds'], flush=True)
            if r.returncode != expected:
                print(r.stdout, r.stderr, flush=True)
                raise RuntimeError('ACCEPTANCE_REFUSED: ' + name)
            return r
        if a.production_residuals:
            run('Production-residuals', B + ['--repo', str(ROOT), '--production-residuals'])
            return 0
        if a.zones:
            for name in ('check_zones', 'check_charter'):
                cache = Path(scratch) / (name + '.cache')
                cache.write_text(BASE + '\n')
                run(name, ['bash', 'scripts/' + name + '.sh', '--incr', cache, ROOT])
            return 0
        if a.capture:
            run('Capture', [sys.executable, '-B', HERE / 'context.py', '--capture'], heavy=False)
        for name, script, flags in [
            ('Spec', 'check_spec_ready.sh', []), ('Provodka-grammar', 'check_provodka.sh', ['--grammar']),
            ('Threat', 'check_threat_model.sh', []), ('Precision', 'check_precision_gate.sh', []),
            ('Sdacha', 'check_sdacha.sh', [])]:
            if a.resume_sdacha and name != 'Sdacha':
                continue
            run(name, ['bash', 'scripts/' + script, *flags, str(ROOT), CONTRACT] + (['--run'] if name == 'Sdacha' else []))
        result = run('Repo-before', B + ['--repo', str(ROOT)], expected=1)
        # Independent before-implementation oracle, not inferred from observed failure.
        sys.path.insert(0, str(HERE))
        import probe
        import judge_probe
        expected_red = {name for name in probe.CELLS if name.startswith('l2-') and name != 'l2-no-approval'} | {'exception-r'} | set(judge_probe.CELLS)
        if a.schema_repair:
            expected_red = {'l2-schema-empty', 'l2-schema-type-invalid', 'l2-schema-array',
                            'l2-schema-string', 'l2-schema-null', 'l2-schema-object-only',
                            'l2-schema-invalid-keyword'}
        red = {line.split()[1] for line in result.stdout.splitlines() if line.startswith('CELL ') and line.split()[2] == 'RED'}
        if red != expected_red:
            raise RuntimeError('BEFORE_RED_SET_MISMATCH missing=' + repr(expected_red-red) + ' extra=' + repr(red-expected_red))
        print('BEFORE_RED_EXACT', len(red), flush=True)
        run('Model', B + ['--model'])
        run('Stabs', B + ['--stabs'])
        run('Catalog', B + ['--catalog'], heavy=False)
        run('Syntax', B + ['--sintaksis'], heavy=False)
        if a.schema_repair:
            run('Context', [sys.executable, '-B', HERE / 'context.py'], heavy=False)
            run('Ceilings', ['bash', 'scripts/check_ceilings.sh', ROOT])
            print('ACCEPTANCE_COMMANDS', len(evidence), flush=True)
            return 0
        run('Regression252', ['bash', 'fixtures/workshop_project/architecture_actors_252/red_actors_252.sh', '--repo', str(ROOT)])
        run('Hygiene', ['bash', 'fixtures/parsing_hygiene_battery/run_battery.sh', '../../workshop_project/architecture_door_260/parsing_profile'])
        run('Real-checker', [sys.executable, '-B', HERE / 'real_checker.py', '--repo', '/tmp/dev-harness-verify/orch/arch63/repo'])
    print('ACCEPTANCE_COMMANDS', len(evidence), flush=True)
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, ValueError, RuntimeError) as error:
        print(error, file=sys.stderr)
        sys.exit(2)
