#!/usr/bin/env python3
"""Disposable PATH adapter: real Git except the requested failing operation."""
import json
import os
import sys


def main():
    args = sys.argv[1:]
    fault = os.environ.get('CERT267_FAULT', '')
    injected = 0
    if fault == 'index' and 'log' in args and '--name-only' in args:
        injected = 127
    if fault in ('any', 'S', 'B') and 'merge-base' in args and '--is-ancestor' in args:
        position = args.index('--is-ancestor')
        pair = args[position + 1:position + 3]
        if len(pair) == 2 and pair[0] == os.environ['CERT267_EVENT']:
            targets = (os.environ['CERT267_' + fault], 'frozen/plans/001/1') if fault == 'S' else (os.environ.get('CERT267_B'),)
            if fault == 'any' or pair[1] in targets:
                injected = 128
    with open(os.environ['CERT267_JOURNAL'], 'a', encoding='utf-8') as stream:
        stream.write(json.dumps({'args': args, 'injected_rc': injected}) + '\n')
    if injected:
        sys.stderr.write('fatal: fixture267 injected Git read error\n')
        return injected
    os.execv(os.environ['CERT267_REAL_GIT'], ['git', *args])


if __name__ == '__main__':
    raise SystemExit(main())
