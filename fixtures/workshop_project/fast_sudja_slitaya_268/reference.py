#!/usr/bin/env python3
"""Fixture-only merged-judge extension; unchanged admission/scope from pinned product."""
from functools import lru_cache
from pathlib import Path
import subprocess
import types

from worlds import CARD, git, run

ROOT = Path(__file__).resolve().parents[3]
BASE = 'aa2b55de0b44a1a1ada7154f39543c4a5c081b89'


@lru_cache(maxsize=1)
def prior():
    p = run(['git', '-C', ROOT, 'show', BASE + ':scripts/lib_fast_track.py'])
    if p.returncode:
        raise RuntimeError('NOT_IMPLEMENTED: SNAPSHOT_MISSING')
    module = types.ModuleType('fast268_pinned')
    module.__file__ = str(ROOT / 'scripts/lib_fast_track.py')
    exec(compile(p.stdout, module.__file__, 'exec'), module.__dict__)
    return module


def ancestor(repo, a, b):
    p = run(['git', '-C', repo, 'merge-base', '--is-ancestor', a, b])
    if p.returncode not in (0, 1):
        raise RuntimeError('NOT_IMPLEMENTED: GIT_ORACLE')
    return p.returncode == 0


def refuse(place):
    raise prior().Refusal(2, 'NOT_DETERMINED: refs.base:judge-' + place)


def subject(w, mutation=''):
    old = prior()
    root, repo = w['root'], w['candidate']
    h, t, case = w['head'], w['tip'], w['case']
    if mutation == 'always-admit':
        return 'FAST'
    if case.startswith('scope-'):
        b = w['base'] if case != 'scope-merged' else t
        if case == 'scope-empty':
            b = h
        old.scope(repo, b, h)
        return 'FAST_TRACK_SCOPE 0'
    worker = case == 'worker-merged'
    if worker and mutation != 'worker-too':
        return old.admit(repo, CARD, t, h)
    if h != w['object'] and mutation != 'ignore-object':
        refuse('head')
    if mutation == 'worker-origin' and case == 'poison-worker-origin':
        return old.admit(repo, CARD, git(repo, 'rev-parse', 'origin/main'), h)
    if t != h and ancestor(root, t, h):
        return old.admit(repo, CARD, t, h)
    if not ancestor(root, h, t):
        refuse('unreachable')
    if mutation == 'tip-without-ancestor':
        # Incorrectly judge tip..tip instead of proving and checking the PR window.
        return old.admit(root, CARD, t, t)
    candidates = []
    for m in git(root, 'rev-list', '--ancestry-path', '--min-parents=2', h + '..' + t).splitlines():
        parents = git(root, 'rev-list', '--parents', '-n', '1', m).split()[1:]
        if any(ancestor(root, h, parent) for parent in parents[1:]):
            if len(parents) != 2:
                refuse('octopus')
            candidates.append((m, parents[0]))
    if not candidates:
        if mutation == 'accept-ff':
            return old.admit(root, CARD, w['base'], h)
        refuse('no-merge')
    first_parent = set(git(root, 'rev-list', '--first-parent', t).splitlines())
    if any(m not in first_parent for m, _ in candidates):
        if mutation != 'ignore-mainline':
            refuse('mainline')
        candidates = [candidates[-1]]
    if len(candidates) != 1:
        if mutation != 'first-candidate':
            refuse('ambiguous')
        candidates = [candidates[-1]]
    m, b = candidates[0]
    if not ancestor(root, b, h):
        refuse('base')
    if mutation != 'accept-preexisting-head' and ancestor(root, h, b):
        refuse('no-merge')
    if mutation == 'author-base' and case == 'poison-author-base':
        b = git(repo, 'rev-parse', 'author-base')
    result = old.admit(root, CARD, b, m if mutation == 'admit-on-merge' else h)
    if mutation == 'merge-policy-skip':
        protected_paths = old.protected_paths

        def omit_merge_policy(repo, revision, side):
            return [] if revision == m and side == 'head' else protected_paths(repo, revision, side)

        old.protected_paths = omit_merge_policy
        try:
            old.scope(root, b, m)
        finally:
            old.protected_paths = protected_paths
    elif mutation != 'head-only':
        old.scope(root, b, m)
    return result


def observe(w, mutation=''):
    try:
        out = subject(w, mutation)
        return 0, out + '\n', ''
    except prior().Refusal as error:
        return error.rc, '', error.reason + '\n'
