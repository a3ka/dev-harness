#!/usr/bin/env python3
"""Run the current battery against the pinned defective production in a clone."""
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import probe

OBJECT = '135798746ca5461dbdf4c52fe668be2bcbf6b39b'


def main():
    # Freeze the expected distinguishing set before invoking any subject.
    red = {door + '-fence-' + suffix for door in ('done', 'make') for suffix in (
        'mixed', 'short-close', 'text-close', 'tilde-mixed', 'mixed-crlf',
        'unclosed-mixed')}
    # Новые клетки не меняют прежние предъявления: исторический boolean-парсер
    # также ошибается на Б1 и на корректном закрывающем с тремя пробелами.
    red |= {door + '-fence-' + suffix for door in ('done', 'make') for suffix in (
        'bt-info', 'u2028', 'fs', 'lazy-quote', 'lazy-quote-crlf', 'close-three')}
    snapshot = subprocess.run(['git', '-C', str(probe.ROOT), 'show', OBJECT + ':scripts/lib_fast_track.py'], capture_output=True)
    if snapshot.returncode:
        print('NOT_IMPLEMENTED: pinned production snapshot', file=sys.stderr)
        return 2
    target = Path(tempfile.mkdtemp(prefix='before258-', dir=os.environ.get('TMPDIR', '/tmp')))
    subprocess.run(['git', 'clone', '--shared', '--quiet', str(probe.ROOT), str(target)], check=True, capture_output=True)
    shutil.copytree(probe.ROOT / 'scripts', target / 'scripts', dirs_exist_ok=True)
    (target / 'scripts/lib_fast_track.py').write_bytes(snapshot.stdout)
    # The runner/oracle is ours; only the --repo production is historical.
    command = ['bash', str(probe.HERE / 'red_fast_track_258.sh'), '--repo', str(target)]
    result = subprocess.run(command, cwd=probe.ROOT, capture_output=True, text=True)
    print('$', ' '.join(command))
    print(result.stdout, end='')
    print(result.stderr, end='', file=sys.stderr)
    print('BEFORE_SUBJECT_RC', result.returncode)
    observed = {line.split()[1] for line in result.stdout.splitlines()
                if line.startswith('CELL ') and line.split()[2] == 'RED'}
    green = {line.split()[1] for line in result.stdout.splitlines()
             if line.startswith('CELL ') and line.split()[2] == 'GREEN'}
    print('EXPECTED_RED', ' '.join(sorted(red)))
    print('BEFORE_RED', len(observed), 'BEFORE_GREEN', len(green))
    return int(result.returncode != 1 or observed != red or green != set(probe.CELLS) - red)


if __name__ == '__main__':
    sys.exit(main())
