#!/usr/bin/env bash
# Reference only. Git decides content; the existing text parser decides authority.
charter_merge_inherits() {
  local c="$1" p="$2" carriers side
  carriers="$(python3 - "$ROOT" "$c" "$p" <<'PY'
import subprocess
import sys

root, commit, path = sys.argv[1:]


def git(*args):
    return subprocess.check_output(['git', '-C', root, *args], stderr=subprocess.DEVNULL)


def entry(tree):
    return git('ls-tree', '-z', '--full-tree', tree, '--', ':(literal)' + path)


try:
    parents = git('show', '-s', '--format=%P', commit).split()
    if len(parents) != 2:
        sys.exit(1)
    first, second = [p.decode('ascii') for p in parents]
    bases = git('merge-base', '--all', first, second).split()
    if len(bases) != 1:
        sys.exit(1)
    if entry(first) == entry(commit):
        sys.exit(1)
    # Git's NUL format separates the tree, conflicted paths, then messages.
    merged = subprocess.run(['git', '-C', root, 'merge-tree', '--write-tree',
                             '--name-only', '-z', first, second],
                            stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, check=False)
    if merged.returncode not in (0, 1):
        sys.exit(1)
    records = merged.stdout.split(b'\0')
    tree = records[0].decode('ascii')
    if merged.returncode == 1:
        conflicts = records[1:records.index(b'', 1)]
        if path.encode() in conflicts:
            sys.exit(1)
    if entry(tree) != entry(commit):
        sys.exit(1)
    commits = git('rev-list', '--reverse', '--topo-order', bases[0].decode('ascii') + '..' + second).split()
    carriers = []
    for value in commits:
        side = value.decode('ascii')
        previous = git('show', '-s', '--format=%P', side).split()
        if not previous:
            sys.exit(1)
        if entry(side) != entry(previous[0].decode('ascii')):
            carriers.append(side)
    if not carriers:
        sys.exit(1)
    print('\n'.join(carriers))
except (OSError, subprocess.SubprocessError, UnicodeError, IndexError, ValueError):
    sys.exit(1)
PY
)" || return 1
  while IFS= read -r side; do
    [ -n "$side" ] || return 1
    charter_text_approval "$side" "$p" || return 1
  done <<< "$carriers"
}
