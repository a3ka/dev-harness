#!/usr/bin/env python3
"""237: later own and foreign freezes cannot redefine the historical oracle."""
import contextlib
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile

import context
import design
import reference
from probe import git


def main():
    root = reference.ROOT
    objects = Path(git(root, 'rev-parse', '--path-format=absolute', '--git-common-dir')) / 'objects'
    card = (root / context.CARD).read_bytes()
    scratch = root / 'tmp/j'
    scratch.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='refs267.', dir=scratch) as temporary:
        world = Path(temporary)
        git(world, 'init', '-q', '-b', 'main')
        alternate = world / '.git/objects/info/alternates'
        alternate.write_text(str(objects) + '\n')
        target = world / context.CARD
        target.parent.mkdir(parents=True)
        target.write_bytes(card)
        reference.ROOT = world
        context.ROOT = world
        saved_argv = sys.argv
        sys.argv = ['context.py']
        try:
            before = io.StringIO()
            with contextlib.redirect_stdout(before):
                rc_before = context.main()
            design_before = io.StringIO()
            with contextlib.redirect_stdout(design_before):
                design_rc_before = design.main()
            tree = git(world, 'rev-parse', reference.BASE + '^{tree}')
            later = git(world, 'commit-tree', tree, '-p', reference.BASE, '-m', 'later own version')
            git(world, 'tag', '-a', 'frozen/contracts/267/99', later, '-m', 'later own freeze')
            git(world, 'tag', '-a', 'frozen/contracts/777/99', later, '-m', 'foreign freeze')
            after = io.StringIO()
            with contextlib.redirect_stdout(after):
                rc_after = context.main()
            design_after = io.StringIO()
            with contextlib.redirect_stdout(design_after):
                design_rc_after = design.main()
        finally:
            sys.argv = saved_argv
            reference.ROOT = root
            context.ROOT = root
        ok = rc_before == rc_after == 0 and before.getvalue() == after.getvalue()
        d_before = json.loads(design_before.getvalue())
        d_after = json.loads(design_after.getvalue())
        d_before.pop('single_log_seconds')
        d_after.pop('single_log_seconds')
        design_ok = design_rc_before == design_rc_after == 0 and d_before == d_after
        ok = ok and design_ok
        print(before.getvalue(), end='')
        print('LATER_OWN_VERSION', later, 'FOREIGN_FROZEN', 'frozen/contracts/777/99')
        print('FUTURE_TAG_INVARIANCE', ok, 'BEFORE_RC', rc_before, 'AFTER_RC', rc_after)
        print('DESIGN_FUTURE_TAG_INVARIANCE', design_ok)
        return int(not ok)


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except (OSError, RuntimeError, ValueError, subprocess.SubprocessError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        raise SystemExit(2)
