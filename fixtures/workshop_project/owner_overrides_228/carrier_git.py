#!/usr/bin/env python3
"""Operational fault at the carrier enumeration only; all other Git stays real."""
import json
import os
from pathlib import Path
import sys


def main():
    config = json.loads(Path(os.environ['OWNER_228_GIT_INJECTION']).read_text())
    args = sys.argv[1:]
    prefix = ['-C', config['world'], 'log']
    targets = [prefix + ['--format=%H', flag, '--no-renames',
                        '--diff-merges=first-parent', 'ustav/1..HEAD', '--',
                        'registry/owner-overrides.tsv'] for flag in ('-s', '--no-patch')]
    event = None
    if args in targets:
        event = {'event': 'enumeration', 'argv': args,
                 'rc': config['rc'], 'stdout': config['stdout']}
    elif args == prefix + ['-1', '--format=%B', config['stdout'].removesuffix('\n')]:
        event = {'event': 'malformed-body-read', 'argv': args}
    if event:
        with Path(config['trace']).open('a') as stream:
            stream.write(json.dumps(event) + '\n')
    if args in targets:
        sys.stdout.buffer.write(config['stdout'].encode())
        return config['rc']
    os.execv(config['git'], [config['git'], *args])


if __name__ == '__main__':
    sys.exit(main())
