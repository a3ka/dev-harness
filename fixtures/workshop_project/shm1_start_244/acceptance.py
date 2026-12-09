#!/usr/bin/env python3
"""Assigned checks, sequential, raw rc and both complete streams retained."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CONTRACT = 'contracts/244-shm1-model-ne-zapiraet-start.md'
RUNNER = 'fixtures/workshop_project/shm1_start_244/red_shm1_start_244.sh'
CHECKS = [('catalog', ['bash', RUNNER, '--catalog'], 0),
          ('syntax', ['bash', RUNNER, '--sintaksis'], 0),
          ('model', ['bash', RUNNER, '--model'], 0),
          ('stabs', ['bash', RUNNER, '--stabs'], 0),
          ('production-after', ['bash', RUNNER, '--repo', '.'], 0),
          ('context', ['python3', '-B', str(HERE / 'context.py')], 0),
          ('ceilings', ['bash', 'scripts/check_ceilings.sh', '.'], 0),
          ('spec', ['bash', 'scripts/check_spec_ready.sh', '.', CONTRACT], 0),
          ('grammar', ['bash', 'scripts/check_provodka.sh', '--grammar', '.', CONTRACT], 0),
          ('wiring', ['bash', 'scripts/check_provodka.sh', '.', CONTRACT], 0)]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--submission', action='store_true')
    parser.add_argument('--form', action='store_true')
    parser.add_argument('--before-repair', action='store_true')
    parser.add_argument('--repair', action='store_true')
    parser.add_argument('--v2', action='store_true')
    args = parser.parse_args()
    environment = os.environ.copy()
    scratch = Path(environment.get('TMPDIR', '/tmp/dev-harness-verify/Architect244c/tmp')).resolve()
    if scratch == ROOT or ROOT in scratch.parents:
        raise RuntimeError('TMPDIR_MUST_BE_OUTSIDE_CHECKOUT')
    scratch.mkdir(parents=True, exist_ok=True)
    environment.update(TMPDIR=str(scratch), SDACHA_TIMEOUT_SEK='900',
                       SDACHA_BUDZHET_SEK='1800', PYTHONDONTWRITEBYTECODE='1')
    checks = [('submission', ['bash', 'scripts/check_sdacha.sh', '.', CONTRACT, '--run'], 0)] if args.submission else CHECKS[6:] if args.form else CHECKS[:6] if args.repair else CHECKS
    if args.v2:
        checks = [
            ('model', ['bash', RUNNER, '--model'], 0),
            ('stabs', ['bash', RUNNER, '--stabs'], 0),
            ('catalog', ['bash', RUNNER, '--catalog'], 0),
            ('syntax', ['bash', RUNNER, '--sintaksis'], 0),
            ('context', ['python3', '-B', str(HERE / 'context.py')], 0),
            ('production-after', ['bash', RUNNER, '--repo', '.'], 0),
            ('spec', ['bash', 'scripts/check_spec_ready.sh', '.', CONTRACT], 0),
            ('grammar', ['bash', 'scripts/check_provodka.sh', '--grammar', '.', CONTRACT], 0),
            ('neighbor-125', ['bash', 'fixtures/workshop_project/sessii_125/red_sessii_125.sh'], 0),
            ('neighbor-136', ['bash', 'fixtures/workshop_project/sessii_136/red_sessii_136.sh'], 0)]
    if args.before_repair:
        checks = [(('production-before' if name == 'production-after' else name), command,
                   1 if name == 'production-after' else expected) for name, command, expected in checks]
    catalog = json.loads((HERE / 'source.json').read_text())
    with (HERE / 'evidence.txt').open('ab' if args.submission or args.form or args.v2 else 'wb') as evidence:
        evidence.write(('PWD ' + str(ROOT) + '\nTMPDIR ' + str(scratch) + '\n').encode())
        evidence.write((catalog['boundary'] + '\n'
                        '085: причина красных л2/л9 у Adv244c при rc0 у других не установлена; '
                        'нагрузка не объявляется доказанной причиной. Батарея 085 здесь не изменялась '
                        'и не перезапускалась для подтверждения прежнего отказа.\n').encode())
        for revision in ('ab33301a0', '1a59694e3'):
            command = ['git', 'show', revision + ':ops/server/user/orch-loop']
            result = subprocess.run(command, cwd=ROOT, capture_output=True, check=True)
            source = result.stdout.decode()
            start = source.index('life=$(( $(date +%s) - start ))')
            evidence.write(('SOURCE_COMMAND ' + ' '.join(command) + '\nRAW_RC 0\n'
                            + source[start:] + '\nEND_SOURCE\n\n').encode())
        for name, command, expected in checks:
            evidence.write(('COMMAND ' + ' '.join(command) + '\n').encode())
            try:
                p = subprocess.run(command, cwd=ROOT, env=environment, capture_output=True, timeout=3600)
                rc, stdout, stderr = p.returncode, p.stdout, p.stderr
            except subprocess.TimeoutExpired as error:
                rc, stdout, stderr = 2, error.stdout or b'', error.stderr or b''
                stderr += b'\nNOT_IMPLEMENTED: ACCEPTANCE_TIMEOUT\n'
            evidence.write(('RAW_RC ' + str(rc) + '\nSTDOUT\n').encode())
            evidence.write(stdout)
            evidence.write(b'\nSTDERR\n' + stderr + b'\nEND_COMMAND\n\n')
            evidence.flush()
            ok = rc == expected
            if name in ('production-before', 'production-after', 'model'):
                red = {line.removeprefix('RED ') for line in stdout.decode().splitlines() if line.startswith('RED ')}
                green = {line.removeprefix('GREEN ') for line in stdout.decode().splitlines() if line.startswith('GREEN ')}
                required = {'loop-early-marker-rc1', 'loop-stop-file-rc1'} if name == 'production-before' else set()
                ok = (ok and red == required and green == set(catalog['cases']) - required
                      and b'NOT_IMPLEMENTED' not in stderr)
            print(name, 'RAW_RC', rc, 'EXPECTED', expected, flush=True)
            if not ok:
                return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
