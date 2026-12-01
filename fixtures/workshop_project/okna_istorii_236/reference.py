#!/usr/bin/env python3
"""Исполняемый контроль 236: настоящий Git; не устанавливается в production."""
import os
from pathlib import Path
import re
import subprocess
import sys


# Shell-состояние остаётся в вызывающем процессе; Python-оракул по-прежнему
# отвечает только за DAG. Ключ — корень, а не случайно совпавший SHA MAIN.
def cache_shell(mutation=None):
    text = r'''
declare -A DELIVERY_REF_MAIN=() DELIVERY_REF_RC=()
delivery_main_cached() {
  local root="$1" key="$1" out rc=0
  # MUTATION_KEY
  if [ -n "${DELIVERY_REF_RC[$key]+x}" ]; then
    DELIVERY_MAIN="${DELIVERY_REF_MAIN[$key]}"
    return "${DELIVERY_REF_RC[$key]}"
  fi
  out="$(git -C "$root" ls-remote origin refs/heads/main 2>/dev/null)" || rc=2
  out="${out%%[[:space:]]*}"
  [[ "$out" =~ ^[0-9a-f]{40}$ ]] || rc=2
  DELIVERY_REF_MAIN[$key]="$out"
  DELIVERY_REF_RC[$key]="$rc"
  DELIVERY_MAIN="$out"
  return "$rc"
}
delivery_import_pair() {
  delivery_main_cached "$1" >/dev/null || return $?
  delivery_import "$1" "$2" "$3" "$DELIVERY_MAIN"
}
'''
    changes = {
        'main-cache-no-root': ('  # MUTATION_KEY', '  key=global'),
        'main-rc-no-root': (
            '  # MUTATION_KEY',
            '  if [ "${DELIVERY_REF_FAILED:-0}" = 2 ]; then return 2; fi'),
        'main-cache-sha-only': (
            '  # MUTATION_KEY',
            '  key="$(git -C "$root" rev-parse refs/remotes/origin/main)" || return 2'),
        'main-cache-none': (
            '  if [ -n "${DELIVERY_REF_RC[$key]+x}" ]; then',
            '  if false; then'),
        'main-root-change-stale': (
            '  out="$(git -C "$root" ls-remote origin refs/heads/main 2>/dev/null)" || rc=2',
            '  if [ -n "${DELIVERY_MAIN:-}" ]; then out="$DELIVERY_MAIN"; else\n'
            '    out="$(git -C "$root" ls-remote origin refs/heads/main 2>/dev/null)" || rc=2\n'
            '  fi'),
    }
    if mutation == 'main-rc-no-root':
        text = text.replace('  DELIVERY_REF_RC[$key]="$rc"',
                            '  DELIVERY_REF_RC[$key]="$rc"\n'
                            '  if [ "$rc" = 2 ]; then DELIVERY_REF_FAILED=2; fi')
    if mutation in changes:
        old, new = changes[mutation]
        if text.count(old) != 1:
            raise RuntimeError('ANCHOR_' + mutation)
        text = text.replace(old, new)
    return text


def commit_cache_shell(mutation=None):
    """Контроль двух писателей разрешимости, не production-патч."""
    reader, point, batch = '$root|$c', '$root|$c', '$root|$sha'
    if mutation in ('commit-point-c-only', 'commit-all-c-only'):
        reader, point = '$c', '$c'
    if mutation in ('commit-batch-c-only', 'commit-all-c-only'):
        batch = '$sha'
    if mutation == 'commit-root-only':
        reader = point = batch = '$root'
    text = r'''
declare -A DELIVERY_REF_COMMIT=()
delivery_commit_ok() {
  local root="$1" c="$2"
  local reader="__READER__" point="__POINT__" rc=0
  if [ -n "${DELIVERY_REF_COMMIT[$reader]+x}" ]; then
    [ "${DELIVERY_REF_COMMIT[$reader]}" = 1 ]; return $?
  fi
  git -C "$root" rev-parse --verify --quiet "${c}^{commit}" >/dev/null 2>&1 || rc=1
  DELIVERY_REF_COMMIT[$point]="$((1 - rc))"
  return "$rc"
}
delivery_commits_resolve() {
  local root="$1" file="$2" sha rest key
  [ -s "$file" ] || return 0
  while read -r sha rest; do
    [[ "$sha" =~ ^[0-9a-f]{40}$ ]] || continue
    key="__BATCH__"
    DELIVERY_REF_COMMIT[$key]=0
    if [ "${rest%% *}" = commit ]; then DELIVERY_REF_COMMIT[$key]=1; fi
  done < <(git -C "$root" cat-file --batch-check < "$file" 2>/dev/null)
  return 0
}
'''
    text = text.replace('__READER__', reader).replace('__POINT__', point).replace('__BATCH__', batch)
    if mutation == 'commit-no-cache':
        text = text.replace('if [ -n "${DELIVERY_REF_COMMIT[$reader]+x}" ]; then', 'if false; then')
    return text

def git(root, *args):
    p = subprocess.run(['git', '-C', str(root), *args], capture_output=True)
    if p.returncode:
        raise RuntimeError(('git', args, p.returncode, p.stderr))
    return p.stdout


def ancestor(root, a, b):
    p = subprocess.run(['git', '-C', str(root), 'merge-base', '--is-ancestor', a, b], capture_output=True)
    if p.returncode not in (0, 1):
        raise RuntimeError(('ancestry', p.stderr))
    return p.returncode == 0


def reach(root, sha):
    return set(git(root, 'rev-list', sha).decode().splitlines())


def sanctioned(root, sha, path):
    # Грамматику разрешения читает настоящий lib-канал, не двойник парсера.
    p = subprocess.run(['bash', '-c',
        'CHARTER_LIB=1; . "$1/scripts/check_charter.sh"; ROOT="$1"; '
        'g() { git -C "$ROOT" "$@"; }; bad() { :; }; razreshil "$2" "$3"',
        '236', str(root), sha, path], capture_output=True,
        env=dict(os.environ, DELIVERY_REFERENCE_CHECK='1'))
    if p.returncode not in (0, 1):
        raise RuntimeError(('sanction', p.returncode, p.stderr))
    return p.returncode == 0


def supplies(root, main):
    # MAIN передаёт вызывающий, однажды удостоверив живым ls-remote.
    result = []
    tags = git(root, 'for-each-ref', '--format=%(refname:short)', 'refs/tags/frozen/contracts/').decode().splitlines()
    for merge in git(root, 'rev-list', '--first-parent', '--merges', main).decode().splitlines():
        parents = git(root, 'show', '-s', '--format=%P', merge).decode().split()
        if len(parents) != 2:
            continue
        p1, p2 = parents
        auto = subprocess.run(['git', '-C', str(root), 'merge-tree', '--write-tree', p1, p2], capture_output=True)
        if auto.returncode != 0 or auto.stdout.splitlines()[0] != git(root, 'rev-parse', merge + '^{tree}').strip():
            continue
        author, committer, subject = git(root, 'show', '-s', '--format=%an%n%cn%n%s', merge).decode().splitlines()
        regular = re.fullmatch(r'land: wip/([0-9]{3})/[^\s/]+', subject)
        for tag in tags:
            m = re.fullmatch(r'frozen/contracts/([0-9]{3})/([1-9][0-9]*)', tag)
            if not m or not ancestor(root, tag, p2):
                continue
            n, v = m.groups()
            paths = [p for p in git(root, 'ls-tree', '-r', '-z', '--name-only', tag, '--', 'contracts/').split(b'\0')
                     if re.fullmatch(rb'contracts/' + n.encode() + rb'-[^/]+\.md', p)]
            if len(paths) != 1:
                raise RuntimeError('DELIVERY_BASIS_INVALID')
            path = os.fsdecode(paths[0])
            blob = git(root, 'rev-parse', tag + ':' + path).strip()
            if git(root, 'rev-parse', p2 + ':' + path).strip() != blob or git(root, 'rev-parse', merge + ':' + path).strip() != blob:
                continue
            normal = bool(regular and regular.group(1) == n and author == committer == 'orchestrator')
            owner = author == 'owner' and committer in ('owner', 'GitHub') and sanctioned(root, merge, path)
            if normal or owner:
                result.append((merge, p1, p2, n, v, owner))
    return result


def window(root, n, v, head, main):
    frozen = f'frozen/contracts/{n}/{v}'
    selected = reach(root, head) - reach(root, frozen)
    for merge, p1, p2, other, version, _ in supplies(root, main):
        if not ancestor(root, merge, head):
            continue
        if other == n:
            if version == v:
                selected -= reach(root, merge)
        else:
            selected -= reach(root, p2) - reach(root, p1)
            selected.discard(merge)
    return sorted(selected)


def imported(root, commit, path, main):
    for merge, p1, p2, _, _, owner in supplies(root, main):
        if owner and commit in reach(root, p2) - reach(root, p1) and sanctioned(root, merge, path):
            return True
    return False


def main():
    operation, root, *args = sys.argv[1:]
    if operation == 'window':
        n, v, head, main_sha = args
        for commit in window(Path(root), n, v, head, main_sha):
            sys.stdout.buffer.write(commit.encode() + b'\0')
        return 0
    if operation == 'import':
        commit, path, main_sha = args
        return 0 if imported(Path(root), commit, path, main_sha) else 1
    raise RuntimeError('DELIVERY_ARGUMENT_INVALID')


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, RuntimeError, ValueError) as error:
        print('DELIVERY_BASIS_INVALID:', error, file=sys.stderr)
        sys.exit(2)
