#!/usr/bin/env python3
"""237: later own version and foreign freeze cannot amend the pinned census."""
import contextlib
import io
from pathlib import Path
import subprocess
import sys
import tempfile

import context
import reference
from probe import git, put


def main():
    root = reference.ROOT
    objects = Path(git(root, 'rev-parse', '--path-format=absolute', '--git-common-dir')) / 'objects'
    card = (root / context.CARD).read_bytes()
    scratch = root / 'tmp/j'
    scratch.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='refs265-', dir=scratch) as temporary:
        world = Path(temporary)
        git(world, 'init', '-q', '-b', 'main')
        # A separate object-writing world; the historical installation DB is read
        # only through Git alternates. No refs or objects of the source are edited.
        put(world, '.git/objects/info/alternates', str(objects) + '\n')
        put(world, context.CARD, card)
        reference.ROOT = world
        context.ROOT = world
        saved_argv = sys.argv
        sys.argv = ['context.py']
        try:
            before = io.StringIO()
            with contextlib.redirect_stdout(before):
                rc_before = context.main()
            tree = git(world, 'rev-parse', reference.BASE + '^{tree}')
            later = git(world, 'commit-tree', tree, '-p', reference.BASE, '-m', 'later own version')
            git(world, 'tag', '-a', 'frozen/contracts/265/99', later, '-m', 'later own freeze')
            git(world, 'tag', '-a', 'frozen/contracts/777/99', later, '-m', 'foreign freeze')
            after = io.StringIO()
            with contextlib.redirect_stdout(after):
                rc_after = context.main()
        finally:
            sys.argv = saved_argv
            reference.ROOT = root
            context.ROOT = root
        ok = rc_before == rc_after == 0 and before.getvalue() == after.getvalue()
        print(before.getvalue(), end='')
        print('LATER_OWN_VERSION', later, 'FOREIGN_FROZEN', 'frozen/contracts/777/99')
        print('FUTURE_TAG_INVARIANCE', ok, 'BEFORE_RC', rc_before, 'AFTER_RC', rc_after)
        return int(not ok)


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except (OSError, RuntimeError, ValueError, subprocess.SubprocessError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        raise SystemExit(2)
