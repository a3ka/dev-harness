#!/usr/bin/env python3
"""Поведенческий контроль: одноразовые миры не переживают узкую клетку."""
import argparse
import os
from pathlib import Path
import sys

from adapter import temporary_directory, waited_run

HERE = Path(__file__).resolve().parent
PREFIXES = ('worker259-', 'verify259-', 'fast258-')


def directories(root):
    return {p.name for p in root.iterdir() if p.is_dir() and p.name.startswith(PREFIXES)}


def check(command):
    # Только наш TMPDIR: чужие запуски в /tmp не влияют на оракул/уборку.
    with temporary_directory('hygiene259-') as root:
        env = dict(os.environ, TMPDIR=str(root), PYTHONDONTWRITEBYTECODE='1')
        before = directories(root)
        result = waited_run(command, env=env, text=True)
        sys.stdout.write(result.stdout)
        sys.stderr.write(result.stderr)
        after = directories(root)
        print('HYGIENE_DIRS BEFORE', len(before), 'AFTER', len(after),
              'NEW', len(after - before), flush=True)
        return result.returncode, len(after - before)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--mutation-regression', action='store_true')
    parser.add_argument('--without-finally', action='store_true', help=argparse.SUPPRESS)
    parser.add_argument('--door-probe', action='store_true', help=argparse.SUPPRESS)
    args = parser.parse_args()
    if args.without_finally:
        # Адресный стаб: убрать finally-уборку мира, не его Git/CLI/ожидания.
        import probe
        probe.world.prior.reviewer_259.adapter.remove_directory = lambda path: None
        sys.argv = [str(HERE / 'probe.py'), '--model', '--case', 'shell/empty-reviews']
        return probe.main()
    if args.door_probe:
        import verify
        row, _, _ = verify.run_door('catalog', ['bash', verify.RUNNER, '--catalog'], 0)
        return row['rc']
    narrow = ['bash', str(HERE / 'red_fast_done_reviewer_259.sh'),
              '--model', '--case', 'shell/empty-reviews']
    if args.mutation_regression:
        honest = check(narrow)
        mutant = check([sys.executable, '-B', str(Path(__file__).resolve()), '--without-finally'])
        print('HYGIENE_MUTATION HONEST', honest, 'WITHOUT_FINALLY', mutant, flush=True)
        return int(honest != (0, 0) or mutant != (0, 1))
    commands = [narrow,
                ['bash', str(HERE / 'red_fast_done_reviewer_259.sh'),
                 '--model', '--shard', '1/153', '--jobs', '2'],
                [sys.executable, '-B', str(Path(__file__).resolve()), '--door-probe']]
    results = [check(command) for command in commands]
    return int(any(rc != 0 or count != 0 for rc, count in results))


if __name__ == '__main__':
    sys.exit(main())
