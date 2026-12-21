#!/usr/bin/env python3
"""Explicit assignment verification, sequential, raw evidence and load-aware skips."""
import argparse
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import time

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CARD = 'contracts/263-dver-181-m1-pereimenovannyj-fail.md'
RUNNER = 'fixtures/workshop_project/dver_181_m1_263/red_dver_181_m1_263.sh'
CONTEXT = 'fixtures/workshop_project/dver_181_m1_263/check_context.sh'
COMMANDS = {
    'f9k': [('model', ['bash', RUNNER, '--model'], 0, True),
            ('stabs', ['bash', RUNNER, '--stabs'], 0, True),
            ('catalog', ['bash', RUNNER, '--catalog'], 0, False),
            ('syntax', ['bash', RUNNER, '--sintaksis'], 0, False),
            ('production-red', ['bash', RUNNER, '--repo', '.'], 1, True),
            ('context', ['bash', CONTEXT], 0, False)],
    'battery': [('repo-before', ['bash', RUNNER, '--repo', '.'], 1, True),
                ('model', ['bash', RUNNER, '--model'], 0, True),
                ('legacy-before', ['bash', 'fixtures/workshop_project/remont_dverej_181/red_remont_181.sh', '--repo', '.'], 0, True),
                ('stabs', ['bash', RUNNER, '--stabs'], 0, True),
                ('catalog', ['bash', RUNNER, '--catalog'], 0, False),
                ('syntax', ['bash', RUNNER, '--sintaksis'], 0, False),
                ('context', ['bash', CONTEXT], 0, False)],
    'forms': [(label, ['bash', 'scripts/' + script, *args], expected, heavy)
              for label, script, args, expected, heavy in (
        ('spec', 'check_spec_ready.sh', ['.', CARD], 0, False),
        ('precision', 'check_precision_gate.sh', ['.', CARD], 0, False),
        ('grammar', 'check_provodka.sh', ['--grammar', '.', CARD], 0, False),
        ('full-provodka-before', 'check_provodka.sh', ['.', CARD], 1, False),
        ('threat', 'check_threat_model.sh', ['.', CARD], 0, False),
        ('ceilings', 'check_ceilings.sh', ['.'], 0, False),
        ('sdacha', 'check_sdacha.sh', ['.', CARD, '--run'], 0, True))],
    'forward': [('forward235', ['bash', CONTEXT, '--forward'], 0, True)],
    'final': [('syntax-final', ['bash', RUNNER, '--sintaksis'], 0, False),
              ('context-final', ['bash', CONTEXT], 0, False)],
    'zones': [('zones', ['bash', 'scripts/check_zones.sh'], 0, False)],
    'staged': [('check-staged', ['bash', 'scripts/check_staged.sh', str(ROOT)], 0, False)],
}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('stage', choices=COMMANDS)
    args = parser.parse_args()
    f9k = args.stage == 'f9k'
    path = HERE / ('evidence-v2-f9k.txt' if f9k else 'evidence.json')
    records = [] if f9k else json.loads(path.read_text()) if path.exists() else []
    env = dict(os.environ)
    env.update(SDACHA_TIMEOUT_SEK='1800', SDACHA_BUDZHET_SEK='3600',
               VALIDATE_STD_SHELLCHECK='/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck')
    env.update(TMPDIR=str(ROOT / 'tmp/j'), PYTHONDONTWRITEBYTECODE='1')
    errors = 0
    start_at = len(records)
    for label, argv, expected, heavy in COMMANDS[args.stage]:
        load = float(Path('/proc/loadavg').read_text().split()[0])
        record = {'label': label, 'command': argv, 'expected': expected, 'load1': load,
                  'candidate': ('Adv263a cells over production a3108cf7dbf86f3dcc9dfff707277d46250b3a66'
                                if f9k else 'Crit263c-fix over 8da5d210f280d7eb17a1b861083b73a0865ef4b3')}
        if heavy and load >= 24:
            record.update(status='NOT_RUN', reason='load1 >= 24')
            errors += 1
        else:
            start = time.monotonic()
            try:
                p = subprocess.run(['nice', '-n', '10', *argv], cwd=ROOT, env=env, capture_output=True, timeout=3600)
                record.update(status='RAN', rc=p.returncode, stdout=p.stdout.decode(), stderr=p.stderr.decode(),
                              seconds=round(time.monotonic() - start, 3))
                errors += p.returncode != expected
            except subprocess.TimeoutExpired as error:
                record.update(status='NOT_IMPLEMENTED', reason='TIMEOUT', stdout=(error.stdout or b'').decode(),
                              stderr=(error.stderr or b'').decode())
                errors += 1
        records.append(record)
        if not f9k:
            path.write_text(json.dumps(records, ensure_ascii=False, indent=2) + '\n')
        (path if f9k else HERE / 'evidence.txt').write_text('\n'.join(
            json.dumps({k: v for k, v in r.items() if k not in ('stdout', 'stderr')}, ensure_ascii=False) +
            '\nSTDOUT\n' + r.get('stdout', '') + '\nSTDERR\n' + r.get('stderr', '') for r in records))
        print(label, record['status'], 'RC', record.get('rc'), 'EXPECTED', expected, 'LOAD1', load, flush=True)
        if record.get('rc') != expected:
            print(record.get('stdout', ''), record.get('stderr', ''), flush=True)
    # Independent census: actual emitted cells must equal the Python catalog,
    # not merely agree with another count copied from its summary.
    if args.stage in ('battery', 'f9k'):
        spec = importlib.util.spec_from_file_location('battery263', HERE / 'probe.py')
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        for record in reversed(records[start_at:]):
            if record['label'] in ('repo-before', 'production-red') and record['status'] == 'RAN':
                lines = record['stdout'].splitlines()
                seen = [line.split()[1] for line in lines if line.startswith(('GREEN ', 'RED '))]
                red = [line.split()[1] for line in lines if line.startswith('RED ')]
                if len(seen) != len(set(seen)) or set(seen) != set(module.CELLS):
                    raise RuntimeError('EXECUTED_CATALOG_DIFFERS')
                print('INDEPENDENT_CENSUS', len(seen), 'RED', len(red), 'GREEN', len(seen) - len(red))
                print('RED_NAMES', ','.join(red))
                break
    return int(errors != 0)


if __name__ == '__main__':
    raise SystemExit(main())
