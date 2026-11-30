#!/usr/bin/env python3
"""Адресные воспроизведения Crit236 на старой и исправленной батарее."""
import argparse
import importlib
from pathlib import Path
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BASE = '7e75eb709b02225dac848a9be77b72adea4bf770'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--baseline', action='store_true')
    args = parser.parse_args()
    with tempfile.TemporaryDirectory(prefix='critic236-', dir=ROOT / 'tmp') as directory:
        work = Path(directory)
        family = HERE
        if args.baseline:
            family = work / 'old-family'
            family.mkdir()
            for name in ('probe.py', 'integration.py', 'reference.py', 'source.json'):
                data = subprocess.check_output(['git', '-C', str(ROOT), 'show',
                                               BASE + ':' + str(HERE.relative_to(ROOT) / name)])
                (family / name).write_bytes(data)
        sys.path.insert(0, str(family))
        probe = importlib.import_module('probe')
        probe.ROOT = ROOT
        for attack in ('identity-diagnostic', 'charter-seam'):
            target = work / attack
            probe.install_model(ROOT, target)
            if attack == 'identity-diagnostic':
                path = target / '.githooks/pre-push'
                lines = path.read_text().splitlines(keepends=True)
                matches = [i for i, line in enumerate(lines)
                           if 'printf "ОТКАЗ: pre-push: identity расщеплена:' in line]
                if len(matches) != 1:
                    raise RuntimeError('ANCHOR_CRITIC_IDENTITY')
                lines[matches[0]] = '      printf "identity \\n" >&2\n'
                path.write_text(''.join(lines))
                selected = None
                expected = {'push/split', 'push/split-tag', 'push/stale-tracking'}
            else:
                path = target / 'scripts/lib_zones.sh'
                old = 'delivery_import() { python3 -B "$(dirname "${BASH_SOURCE[0]}")/_reference236.py" import "$@"; }'
                text = path.read_text()
                if text.count(old) != 1:
                    raise RuntimeError('ANCHOR_CRITIC_IMPORT')
                path.write_text(text.replace(old, 'delivery_import() { return 1; }'))
                selected = {name for name in probe.integration.CASES if name.startswith('charter/')}
                expected = {'charter/owner-path', 'charter/owner-path-oracle'}
            observed, failures = probe.suite(target, selected)
            print('ATTACK', attack, 'BASELINE', args.baseline,
                  'CELLS', len(observed), 'FAILURES', len(failures), flush=True)
            if set(failures) != (set() if args.baseline else expected):
                return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
