#!/usr/bin/env python3
"""Предреализационная сдача 128/v2: запускает двери и хранит сырые трубы.

Не меняет production/refs/внешние каталоги. evidence.txt дописывается, не скрывает
первые неудачные попытки. Полный дорогой pre_critic запускает только orchestrator.
"""
import datetime
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
B = ['bash', str(HERE / 'red_wait_guard_128.sh')]
DRAFT = str((HERE / 'CONTRACT-v2-draft.md').relative_to(ROOT))
CONTRACT = 'contracts/128-wait-guard.md'


def residual():
    """О-1/О-1a после реализации: честные контроли и m1 на настоящем production."""
    env = {k: v for k, v in os.environ.items() if not k.startswith('GIT_')}
    env['PYTHONDONTWRITEBYTECODE'] = '1'
    scratch = ROOT / 'tmp' / 'j'
    scratch.mkdir(parents=True, exist_ok=True)
    failures = 0
    with (HERE / 'evidence.txt').open('a', encoding='utf-8') as report:
        report.write('\nRESIDUAL_O1 ' + datetime.datetime.now(datetime.timezone.utc).isoformat() + '\n')

        def run(name, command, expected):
            nonlocal failures
            p = subprocess.run(command, cwd=ROOT, env=env, text=True,
                               capture_output=True, timeout=900)
            record = (f'COMMAND {name} ' + ' '.join(map(str, command)) + '\n' +
                      f'EXPECTED {expected} RC {p.returncode}\nSTDOUT\n{p.stdout}\nSTDERR\n{p.stderr}\n')
            report.write(record)
            report.flush()
            print(record, end='', flush=True)
            failures += p.returncode != expected
            return p

        for name, args in [('Candidate', ['--candidate', str(ROOT)]),
                           ('Model', ['--model']), ('Stabs', ['--stabs']),
                           ('Catalog', ['--catalog'])]:
            run(name, B + args + ['--seed', '42'], 0)
        with tempfile.TemporaryDirectory(prefix='m1-production-', dir=scratch) as parent:
            clone = Path(parent) / 'repo'
            cloned = run('Clone', ['git', 'clone', '--no-hardlinks', '--quiet', str(ROOT), str(clone)], 0)
            if cloned.returncode:
                return 2
            guard = clone / '.omp/extensions/wait-guard.ts'
            original = guard.read_text(encoding='utf-8')
            read = '    const own = await readOwnRepo();\n'
            tablo = '    const t = await readTablo();\n'
            if original.count(read) != 1 or original.count(tablo) != 1:
                raise ValueError('NOT_IMPLEMENTED: m1 production anchor')
            expected_red = {'c10-tablo-net', 'c11-tablo-rc', 'c12-pustoj',
                            'c13-bez-itoga', 'c14-zavis'}
            guard.write_text(original.replace(read, '').replace(tablo, read + tablo), encoding='utf-8')
            p = run('M1Production', B + ['--candidate', str(clone), '--seed', '42'], 1)
            observed = {line.split()[1] for line in p.stdout.splitlines()
                        if line.startswith('РАСХОЖДЕНИЕ ')}
            exact = observed == {cid + ':0:origin-reads-0-fakt-1' for cid in expected_red}
            record = f'M1_NAMED_RED expected={sorted(expected_red)} observed={sorted(observed)} exact={exact}\n'
            report.write(record)
            print(record, end='', flush=True)
            failures += not exact
            # Честная эквивалентная запись условия пригодности, не ослабление проверки.
            guard.write_text(original.replace('if (!t.usable)', 'if (t.usable === false)'), encoding='utf-8')
            run('EquivalentProduction', B + ['--candidate', str(clone), '--seed', '42'], 0)
        report.write(f'RESIDUAL_FAILURES {failures}\n')
    print('RESIDUAL_FAILURES', failures, flush=True)
    return int(bool(failures))


def main():
    scratch = ROOT / 'tmp' / 'j'
    scratch.mkdir(parents=True, exist_ok=True)
    env = {k: v for k, v in os.environ.items() if not k.startswith('GIT_')}
    env.update(TMPDIR=os.environ.get('TMPDIR', tempfile.gettempdir()), PYTHONDONTWRITEBYTECODE='1',
               VALIDATE_STD_SHELLCHECK='/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck',
               SDACHA_TIMEOUT_SEK='900', SDACHA_BUDZHET_SEK='3000')
    commands = [
        ('Catalog', B + ['--catalog'], 0),
        ('Syntax', B + ['--sintaksis'], 0),
        ('Before', B + ['--candidate', str(ROOT), '--seed', '42'], 1),
        ('Model', B + ['--model', '--seed', '42'], 0),
        ('Stabs', B + ['--stabs', '--seed', '42'], 0),
        ('Ceilings', ['bash', 'scripts/check_ceilings.sh', '.'], 0),
        ('Spec', ['bash', 'scripts/check_spec_ready.sh', '.', CONTRACT], 0),
        ('Precision', ['bash', 'scripts/check_precision_gate.sh', '.', CONTRACT], 0),
        ('Mirror', ['cmp', CONTRACT, DRAFT], 0),
        ('Threat', ['bash', 'scripts/check_threat_model.sh', '.', CONTRACT], 0),
        ('Wiring', ['bash', 'scripts/check_provodka.sh', '.', CONTRACT], 0),
        ('Grammar', ['bash', 'scripts/check_provodka.sh', '--grammar', '.', CONTRACT], 0),
        ('Sdacha', ['bash', 'scripts/check_sdacha.sh', '.', CONTRACT, '--run'], 0),
    ]
    failures = 0
    source = json.loads((HERE / 'source.json').read_text())
    new_ids = {c['id'] for c in source['cells'] if int(c['id'][1:3]) >= 21}
    # Независимый литеральный список меняющихся на v1 ветвей, зафиксирован ДО субъекта.
    expected_red = {'c21-pr-chuzhoj', 'c23-pr-smes', 'c24-pr-nerazobran',
                    'c25-origin-neizvesten', 'c27-pr-podstroka', 'c30-origin-svezhij'}
    with (HERE / 'evidence.txt').open('a', encoding='utf-8') as report:
        report.write('\nRUN ' + datetime.datetime.now(datetime.timezone.utc).isoformat() + '\n')
        for name, command, expected in commands:
            started = time.monotonic()
            try:
                p = subprocess.run(command, cwd=ROOT, env=env, text=True,
                                   capture_output=True, timeout=900)
            except (OSError, subprocess.SubprocessError) as error:
                report.write(f'{name} NOT_IMPLEMENTED {error}\n')
                report.flush()
                print(f'{name} NOT_IMPLEMENTED {error}', flush=True)
                return 2
            record = (f'COMMAND {name} ' + ' '.join(command) + '\n' +
                      f'EXPECTED {expected} RC {p.returncode} SECONDS {time.monotonic() - started:.2f}\n' +
                      'STDOUT\n' + p.stdout + '\nSTDERR\n' + p.stderr + '\n')
            report.write(record)
            report.flush()
            print(record, end='', flush=True)
            if p.returncode != expected:
                failures += 1
            if name == 'Before':
                observed = {line.split()[1].split(':')[0] for line in p.stdout.splitlines()
                            if line.startswith('РАСХОЖДЕНИЕ ')}
                exact = observed == expected_red and observed <= new_ids
                result = f'BASE_NAMED_RED expected={sorted(expected_red)} observed={sorted(observed)} exact={exact}\n'
                report.write(result)
                print(result, end='', flush=True)
                failures += not exact
    print('ACCEPTANCE_FAILURES', failures, flush=True)
    return int(bool(failures))


if __name__ == '__main__':
    sys.exit(residual() if sys.argv[1:] == ['--residual'] else main())
