#!/usr/bin/env python3
"""Record sequential, clean-environment evidence for the 187/4 preimplementation handoff."""
import os
from pathlib import Path
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CONTRACT = 'contracts/187-arhitektura-v-processe.md'
RUNNER = 'fixtures/workshop_project/architecture_process_187/red_architecture_process_187.sh'


def main():
    with tempfile.TemporaryDirectory(prefix='acceptance-187-') as scratch:
        base = Path(scratch)
        home, temp = base / 'home', base / 'tmp'
        home.mkdir()
        temp.mkdir()
        env = {'PATH': os.environ['PATH'], 'HOME': str(home), 'TMPDIR': str(temp),
               'LANG': 'C.UTF-8', 'PYTHONDONTWRITEBYTECODE': '1',
               'VALIDATE_STD_SHELLCHECK': os.environ['VALIDATE_STD_SHELLCHECK']}
        commands = [('context', ['python3', str(HERE / 'context.py')], 0),
                    *[(mode, ['bash', RUNNER, '--' + mode], 0)
                      for mode in ('sintaksis', 'catalog', 'model', 'stabs')],
                    ('repo-before-v4', ['bash', RUNNER, '--repo', '.'], 1),
                    ('spec', ['bash', 'scripts/check_spec_ready.sh', '.', CONTRACT], 0),
                    ('grammar', ['bash', 'scripts/check_provodka.sh', '--grammar', '.', CONTRACT], 0)]
        evidence = ['187/4; clean env; private Git worlds; production unchanged.\n']
        failed = []
        for name, command, expected in commands:
            result = subprocess.run(command, cwd=ROOT, env=env, capture_output=True,
                                    text=True, timeout=1800)
            evidence += ['\n$ ' + ' '.join(command) + '\n', result.stdout, result.stderr,
                         f'\nRC={result.returncode} EXPECTED={expected}\n']
            (HERE / 'evidence.txt').write_text(''.join(evidence))
            print(f'{name}: rc={result.returncode} expected={expected}', flush=True)
            if result.returncode != expected:
                failed.append(name)
            if name == 'repo-before-v4':
                red = [line.split(':', 1)[0].removeprefix('RED ')
                       for line in result.stdout.splitlines() if line.startswith('RED ')]
                expected_red = {f'owner-{action}-{name}' for action in ('task', 'freeze')
                                for name in ('valid', 'reused', 'future-tags', 'equivalent-body',
                                             'unmapped', 'foreign-zone')}
                if set(red) != expected_red:
                    failed.append('exact-new-red-set')
                evidence.append(f'EXACT_NEW_RED_SET={set(red) == expected_red}; COUNT={len(red)}\n')
        evidence.append('ACCEPTANCE_FAILURES=' + repr(failed) + '\n')
        (HERE / 'evidence.txt').write_text(''.join(evidence))
        return int(bool(failed))


if __name__ == '__main__':
    raise SystemExit(main())
