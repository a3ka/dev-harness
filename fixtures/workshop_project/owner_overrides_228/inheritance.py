#!/usr/bin/env python3
"""v+1: authority observed at the real check_charter CLI, never a Git double."""

CARRIER = 'registry/owner-overrides.tsv'
# Values are fixture choices, not a second implementation of the decision.
CASES = {
    'roadmap-one': ('ROADMAP.md', 'one', True),
    'agents-one': ('AGENTS.md', 'one', True),
    'plan-one': ('plans/002-fixture.md', 'one', True),
    'contract-one': ('contracts/001-fixture.md', 'one', True),
    'carrier-multiple': (CARRIER, 'multiple', True),
    'roadmap-multiple': ('ROADMAP.md', 'multiple', True),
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
}


def approval(path, reason='fixture approval', quoted=False):
    name = '"' + path + '"' if quoted else path
    return '\n\nРАЗРЕШИЛ-ВЛАДЕЛЕЦ: ' + name + ' ' + reason + '\n'


def world(p, work, name):
    path, variant, allowed = CASES[name]
    repo = work / ('inherit-' + name)
    p.new_world(repo)
    if path == CARRIER and variant != 'evil-introduction':
        p.put(repo / path, b'')
    if path.startswith('plans/'):
        p.put(repo / path, '# Plan\n')
    if variant == 'unrelated-conflict':
        p.put(repo / 'conflict.txt', 'initial\n')
    if variant == 'clean-both':
        p.put(repo / path, ''.join(f'line {n}\n' for n in range(20)))
    p.commit(repo, 'fixture setup' + approval(path))
    if path.startswith('plans/'):
        p.git(repo, 'tag', '-a', 'frozen/plans/002/1', '-m', 'fixture plan')
    base = p.git(repo, 'rev-parse', 'HEAD')
    main = p.git(repo, 'symbolic-ref', '--short', 'HEAD')
    initial = (repo / path).read_bytes() if (repo / path).exists() else b''
    values = [p.registry(p.ROWS[:n]) if path == CARRIER
              else initial + ('side change ' + str(n) + '\n').encode() for n in (1, 2, 3)]
    if variant == 'clean-both':
        values[0] = initial.replace(b'line 0\n', b'side first line\n')
    p.git(repo, 'checkout', '-q', '-b', 'side')
    if variant in ('nested', 'nested-approved'):
        p.put(repo / 'side-note.txt', 'side\n')
        fork = p.commit(repo, 'side fork\n')
        p.git(repo, 'checkout', '-q', '-b', 'inner', fork)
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
    if variant not in ('none', 'first-missing'):
        body += approval('AGENTS.md' if variant == 'wrong-path' else path,
                         '' if variant == 'empty-reason' else 'fixture approval',
                         quoted=variant == 'quoted')
    first_side = p.commit(repo, body)
    denied = {first_side} if variant in ('none', 'first-missing', 'wrong-path', 'empty-reason') else set()
    if variant in ('multiple', 'first-missing', 'last-missing'):
        p.put(repo / path, values[1])
        last_side = p.commit(repo, 'second carrier' + ('' if variant == 'last-missing' else approval(path)))
        if variant == 'last-missing':
            denied.add(last_side)
    elif variant == 'unrelated':
        p.put(repo / 'unrelated.txt', 'no carrier, no approval needed\n')
        p.commit(repo, 'unrelated\n')
    elif variant in ('nested', 'nested-approved'):
        p.git(repo, 'checkout', '-q', 'side')
        p.put(repo / 'side-extra.txt', 'divergence\n')
        p.commit(repo, 'side divergence\n')
        p.git(repo, 'merge', '--no-ff', '-m', 'inner merge' + (approval(path) if variant == 'nested-approved' else ''), 'inner')
    side = p.git(repo, 'rev-parse', 'HEAD')
    p.git(repo, 'checkout', '-q', main)
    p.put(repo / 'README.md', 'main divergence\n')
    if variant == 'conflict':
        p.put(repo / path, values[2])
    if variant == 'unrelated-conflict':
        p.put(repo / 'conflict.txt', 'main\n')
    if variant == 'clean-both':
        p.put(repo / path, initial.replace(b'line 19\n', b'main last line\n'))
    first = p.commit(repo, 'main' + (approval(path) if variant in ('conflict', 'clean-both') else '\n'))
    if variant in ('conflict', 'unrelated-conflict'):
        # A real conflicting merge, followed by a manual, third resolution.
        rc, _, _ = p.run(['git', '-C', repo, 'merge', '--no-ff', '--no-commit', 'side'])
        if rc != 1:
            raise RuntimeError('EXPECTED_REAL_MERGE_CONFLICT')
        if variant == 'conflict':
            p.put(repo / path, values[1])
        else:
            p.put(repo / 'conflict.txt', 'manual noncarrier resolution\n')
    else:
        p.git(repo, 'merge', '--no-ff', '--no-commit', 'side')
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


def exercise(p, subject, work, name):
    path, _, allowed = CASES[name]
    repo, head, denied = world(p, work, name)
    before = p.git(repo, 'rev-parse', head + '^{tree}')
    observations = []
    ok = True
    # All expectations are in memory before invoking either CLI mode.
    wanted = {s[:8].encode() for s in denied}
    prefix = ('  FAIL уставной документ изменён без разрешения владельца: ' + path + ' в ').encode()
    for options in ((), ('--oracle',)):
        got = p.cli(subject, repo, 'check_charter', options)
        failures = got[2].splitlines()
        actual = {line[len(prefix):].split(b' ', 1)[0] for line in failures if line.startswith(prefix)}
        clean = all(not line or line.startswith((b'  ok   ', b'  FAIL ', 'уставных документов: '.encode())) for line in failures)
        ok &= got[0] == (0 if allowed else 1) and not got[1] and clean and actual == wanted
        ok &= not allowed or not any(line.startswith(b'  FAIL ') for line in failures)
        ok &= p.git(repo, 'rev-parse', 'HEAD') == head
        ok &= p.git(repo, 'rev-parse', 'HEAD^{tree}') == before
        observations.append(got)
    return p.check(ok, repr({'denied': sorted(wanted), 'results': observations}))


def cells(p):
    return {'inherit:' + name: lambda s, w, n=name: exercise(p, s, w, n) for name in CASES}
