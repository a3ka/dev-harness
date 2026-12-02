#!/usr/bin/env python3
"""v+1: authority observed at the real check_charter CLI, never a Git double."""

CARRIER = 'registry/owner-overrides.tsv'
# Values are fixture choices, not a second implementation of the decision.
CASES = {
    'roadmap-one': ('ROADMAP.md', 'one', False),
    'agents-one': ('AGENTS.md', 'one', False),
    'plan-one': ('plans/002-fixture.md', 'one', False),
    'contract-one': ('contracts/001-fixture.md', 'one', False),
    'carrier-multiple': (CARRIER, 'multiple', True),
    'roadmap-multiple': ('ROADMAP.md', 'multiple', False),
    'carrier-unrelated-commit': (CARRIER, 'unrelated', True),
    'carrier-quoted-path': (CARRIER, 'quoted', True),
    'carrier-unrelated-conflict': (CARRIER, 'unrelated-conflict', True),
    'roadmap-clean-both': ('ROADMAP.md', 'clean-both', False),
    'carrier-evil-bytes': (CARRIER, 'evil', False),
    'roadmap-evil-bytes': ('ROADMAP.md', 'evil', False),
    'carrier-evil-introduction': (CARRIER, 'evil-introduction', False),
    'carrier-no-approval': (CARRIER, 'none', False),
    'roadmap-no-approval': ('ROADMAP.md', 'none', False),
    'carrier-first-missing': (CARRIER, 'first-missing', False),
    'carrier-last-missing': (CARRIER, 'last-missing', False),
    'carrier-wrong-path': (CARRIER, 'wrong-path', False),
    'roadmap-wrong-path': ('ROADMAP.md', 'wrong-path', False),
    'carrier-empty-reason': (CARRIER, 'empty-reason', False),
    'roadmap-empty-reason': ('ROADMAP.md', 'empty-reason', False),
    'carrier-conflict': (CARRIER, 'conflict', False),
    'roadmap-conflict': ('ROADMAP.md', 'conflict', False),
    'carrier-nested': (CARRIER, 'nested', False),
    'carrier-nested-approved': (CARRIER, 'nested-approved', True),
    'carrier-octopus': (CARRIER, 'octopus', False),
    'carrier-rename-out': (CARRIER, 'rename-out', True),
    'carrier-delete': (CARRIER, 'delete', True),
    'carrier-mode': (CARRIER, 'mode', True),
    'carrier-evil-mode': (CARRIER, 'evil-mode', False),
    'carrier-symlink': (CARRIER, 'symlink', True),
    'carrier-evil-symlink': (CARRIER, 'evil-symlink', False),
    'carrier-clean-both': (CARRIER, 'clean-both', False),
    'carrier-first-parent-changed': (CARRIER, 'first-parent-changed', False),
    'carrier-conflict-side-result': (CARRIER, 'conflict-side-result', False),
    'roadmap-conflict-side-result': ('ROADMAP.md', 'conflict-side-result', False),
    'carrier-incr': (CARRIER, 'incr', True),
    'roadmap-incr': ('ROADMAP.md', 'incr', False),
    'carrier-incr-evil': (CARRIER, 'incr-evil', False),
    'carrier-library': (CARRIER, 'library', True),
    'carrier-library-denied': (CARRIER, 'library-denied', False),
    'carrier-library-empty-set': (CARRIER, 'library-empty-set', False),
    'carrier-library-nested-inner-noline': (CARRIER, 'library-nested-inner-noline', False),
    'carrier-pr-clean': (CARRIER, 'pr-clean', True),
    'carrier-pr-evil': (CARRIER, 'pr-evil', False),
}


def approval(path, reason='fixture approval', quoted=False):
    name = '"' + path + '"' if quoted else path
    return '\n\nРАЗРЕШИЛ-ВЛАДЕЛЕЦ: ' + name + ' ' + reason + '\n'


def world(p, work, name):
    path, variant, allowed = CASES[name]
    variant = {'incr': 'multiple', 'incr-evil': 'evil',
               'library': 'one', 'library-denied': 'evil',
               'library-empty-set': 'empty-set',
               'library-nested-inner-noline': 'nested-inner-noline',
               'pr-clean': 'one', 'pr-evil': 'evil'}.get(variant, variant)
    repo = work / ('inherit-' + name)
    p.new_world(repo)
    if path == CARRIER and variant != 'evil-introduction':
        p.put(repo / path, b'')
    if path.startswith('plans/'):
        p.put(repo / path, '# Plan\n')
    if variant == 'unrelated-conflict':
        p.put(repo / 'conflict.txt', 'initial\n')
    if variant in ('clean-both', 'first-parent-changed'):
        p.put(repo / path, p.registry(p.ROWS[:20]) if path == CARRIER
              else ''.join(f'line {n}\n' for n in range(20)))
    p.commit(repo, 'fixture setup' + approval(path))
    if path.startswith('plans/'):
        p.git(repo, 'tag', '-a', 'frozen/plans/002/1', '-m', 'fixture plan')
    base = p.git(repo, 'rev-parse', 'HEAD')
    main = p.git(repo, 'symbolic-ref', '--short', 'HEAD')
    initial = (repo / path).read_bytes() if (repo / path).exists() else b''
    values = [p.registry(p.ROWS[:n]) if path == CARRIER
              else initial + ('side change ' + str(n) + '\n').encode() for n in (1, 2, 3)]
    if variant in ('clean-both', 'first-parent-changed'):
        values[0] = (p.registry(p.ROWS[1:20]) if path == CARRIER
                     else initial.replace(b'line 0\n', b'side first line\n'))
    p.git(repo, 'checkout', '-q', '-b', 'side')
    if variant in ('nested', 'nested-approved', 'nested-inner-noline'):
        p.put(repo / 'side-note.txt', 'side\n')
        fork = p.commit(repo, 'side fork\n')
        p.git(repo, 'checkout', '-q', '-b', 'inner', fork)
    if variant == 'empty-set':
        p.put(repo / 'side-note.txt', 'side without carrier delta\n')
    else:
        p.put(repo / path, values[0])
    if variant in ('rename-out', 'delete'):
        (repo / path).unlink()
        if variant == 'rename-out':
            p.put(repo / 'registry/owner-moved.tsv', initial)
    if variant == 'mode':
        (repo / path).chmod(0o755)
    if variant == 'symlink':
        (repo / path).unlink()
        p.put(repo / 'registry/payload.tsv', values[0])
        (repo / path).symlink_to('payload.tsv')
    if variant == 'unrelated-conflict':
        p.put(repo / 'conflict.txt', 'side\n')
    body = 'side carrier'
    if variant not in ('none', 'first-missing', 'empty-set', 'nested-inner-noline'):
        body += approval('AGENTS.md' if variant == 'wrong-path' else path,
                         '' if variant == 'empty-reason' else 'fixture approval',
                         quoted=variant == 'quoted')
    first_side = p.commit(repo, body)
    denied = {first_side} if variant in (
        'none', 'first-missing', 'wrong-path', 'empty-reason', 'nested-inner-noline') else set()
    if variant in ('multiple', 'first-missing', 'last-missing'):
        p.put(repo / path, values[1])
        last_side = p.commit(repo, 'second carrier' + ('' if variant == 'last-missing' else approval(path)))
        if variant == 'last-missing':
            denied.add(last_side)
    elif variant == 'unrelated':
        p.put(repo / 'unrelated.txt', 'no carrier, no approval needed\n')
        p.commit(repo, 'unrelated\n')
    elif variant in ('nested', 'nested-approved', 'nested-inner-noline'):
        p.git(repo, 'checkout', '-q', 'side')
        p.put(repo / 'side-extra.txt', 'divergence\n')
        p.commit(repo, 'side divergence\n')
        p.git(repo, 'merge', '--no-ff', '-m', 'inner merge' + (
            approval(path) if variant in ('nested-approved', 'nested-inner-noline') else ''), 'inner')
    side = p.git(repo, 'rev-parse', 'HEAD')
    p.git(repo, 'checkout', '-q', main)
    p.put(repo / 'README.md', 'main divergence\n')
    if variant in ('conflict', 'conflict-side-result'):
        p.put(repo / path, values[2])
    if variant == 'unrelated-conflict':
        p.put(repo / 'conflict.txt', 'main\n')
    if variant in ('clean-both', 'first-parent-changed'):
        p.put(repo / path, initial + p.registry(p.ROWS[20:21]) if path == CARRIER
              else initial.replace(b'line 19\n', b'main last line\n'))
    first = p.commit(repo, 'main' + (approval(path) if variant in (
        'conflict', 'conflict-side-result', 'clean-both', 'first-parent-changed') else '\n'))
    if variant in ('conflict', 'conflict-side-result', 'unrelated-conflict'):
        # A real conflicting merge, followed by a manual, third resolution.
        rc, _, _ = p.run(['git', '-C', repo, 'merge', '--no-ff', '--no-commit', 'side'])
        if rc != 1:
            raise RuntimeError('EXPECTED_REAL_MERGE_CONFLICT')
        if variant in ('conflict', 'conflict-side-result'):
            p.put(repo / path, values[0] if variant == 'conflict-side-result' else values[1])
        else:
            p.put(repo / 'conflict.txt', 'manual noncarrier resolution\n')
    else:
        p.git(repo, 'merge', '--no-ff', '--no-commit', 'side')
    if variant == 'first-parent-changed':
        # Isolate first==base: result equals side, although main changed p.
        p.put(repo / path, values[0])
    if variant in ('evil', 'evil-introduction'):
        p.put(repo / path, values[1])
    elif variant == 'evil-mode':
        (repo / path).chmod(0o755)
    elif variant == 'evil-symlink':
        (repo / path).unlink()
        p.put(repo / 'registry/payload.tsv', values[0])
        (repo / path).symlink_to('payload.tsv')
    p.git(repo, 'add', '-A')
    tree = p.git(repo, 'write-tree')
    parents = ['-p', first, '-p', side]
    if variant == 'octopus':
        extra = p.git(repo, 'commit-tree', p.git(repo, 'rev-parse', base + '^{tree}'), '-p', base, data=b'extra branch\n')
        parents += ['-p', extra]
    head = p.git(repo, 'commit-tree', tree, *parents, data=b'merge without own approval\n')
    p.git(repo, 'update-ref', 'HEAD', head)
    if not allowed:
        denied.add(head)
    # The unapproved inner merge itself may inherit; the outer merge cannot
    # count its inherited authority as its OWN text approval.
    return repo, head, denied


LIBRARY = r'''
CHARTER_LIB=1 source "$1"
ROOT="$2"
g() { git -C "$ROOT" "$@"; }
fails=0
bad() { fails=$((fails + 1)); printf '  FAIL %s\n' "$*" >&2; }
if [ "$5" = pr ]; then
  PR_MAIN="$(g rev-parse "$3^1")"
  PR_COMMITS="$(g rev-list --reverse "$3" --not "$PR_MAIN")"
  pr_owner_carriers
else
  razreshil "$3" "$4"
fi
'''


def exercise(p, subject, work, name):
    path, variant, allowed = CASES[name]
    repo, head, denied = world(p, work, name)
    before = p.git(repo, 'rev-parse', head + '^{tree}')
    if variant.startswith('library') or variant in ('pr-clean', 'pr-evil'):
        (repo / 'tmp').mkdir(exist_ok=True)
        pr = variant.startswith('pr-')
        got = p.run(['bash', '-c', LIBRARY, 'inherit-library',
                     subject / 'scripts/check_charter.sh', repo, head, path,
                     'pr' if pr else 'approval'], cwd=repo)
        prefix = ('  FAIL уставной документ изменён без разрешения владельца: '
                  + path + ' в ' + head[:8]).encode()
        expected = prefix + b'\n' if pr and not allowed else b''
        ok = got == (0 if allowed else 1, b'', expected)
        ok &= p.git(repo, 'rev-parse', 'HEAD') == head
        ok &= p.git(repo, 'rev-parse', 'HEAD^{tree}') == before
        observations = {'library': got}
        if variant == 'library-empty-set':
            # A carrier-free merge needs no CLI sanction, but cannot inherit one.
            cli = p.cli(subject, repo, 'check_charter')
            failures = cli[2].splitlines()
            clean = all(not line or line.startswith((
                b'  ok   ', 'уставных документов: '.encode())) for line in failures)
            ok &= cli[0] == 0 and not cli[1] and clean
            ok &= p.git(repo, 'rev-parse', 'HEAD') == head
            ok &= p.git(repo, 'rev-parse', 'HEAD^{tree}') == before
            observations['cli'] = cli
        return p.check(ok, repr(observations))
    observations = []
    ok = True
    # All expectations are in memory before invoking either CLI mode.
    wanted = {s[:8].encode() for s in denied}
    prefix = ('  FAIL уставной документ изменён без разрешения владельца: ' + path + ' в ').encode()
    cache = work / (name + '.cache')
    first = p.git(repo, 'rev-parse', head + '^1')
    incr = variant.startswith('incr')
    count = p.git(repo, 'rev-list', '--count', first + '..' + head) if incr else None
    marker = f'incr: check_charter судит {first[:8]}..{head[:8]} ({count} '.encode()
    for mode in ((), ('--oracle',)):
        if incr:
            p.put(cache, first + '\n')
        options = (*mode, '--incr', str(cache)) if incr else mode
        got = p.cli(subject, repo, 'check_charter', options)
        failures = got[2].splitlines()
        actual = {line[len(prefix):].split(b' ', 1)[0] for line in failures if line.startswith(prefix)}
        clean = all(not line or line.startswith((b'  ok   ', b'  FAIL ', 'уставных документов: '.encode()))
                    or incr and line.startswith(marker) for line in failures)
        ok &= got[0] == (0 if allowed else 1) and not got[1] and clean and actual == wanted
        ok &= not allowed or not any(line.startswith(b'  FAIL ') for line in failures)
        if incr:
            ok &= any(line.startswith(marker) for line in failures)
            ok &= cache.read_bytes() == ((head if allowed else first) + '\n').encode()
        ok &= p.git(repo, 'rev-parse', 'HEAD') == head
        ok &= p.git(repo, 'rev-parse', 'HEAD^{tree}') == before
        observations.append(got)
    return p.check(ok, repr({'denied': sorted(wanted), 'results': observations}))


def cells(p):
    return {'inherit:' + name: lambda s, w, n=name: exercise(p, s, w, n) for name in CASES}
