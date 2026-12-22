#!/usr/bin/env python3
"""Fixture adapter for the real lock's Python admission child; never installed."""
from pathlib import Path
import sys

import reference
import worlds


def main(argv):
    old = reference.prior()
    if not argv or argv[0] != 'subject-admit':
        return old.main(argv)
    opts = old.options(argv[1:])
    if opts.get('klass') != 'sudja':
        return old.main(argv)
    root = Path(opts['main-repo'])
    w = dict(root=root, candidate=Path(opts['repo']), head=opts['head'],
             object=opts['object'], tip=worlds.git(root, 'rev-parse', 'origin/main'),
             case='cli')
    rc, out, err = reference.observe(w)
    sys.stdout.write(out)
    sys.stderr.write(err)
    return rc


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
