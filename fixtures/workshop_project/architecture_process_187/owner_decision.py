#!/usr/bin/env python3
"""187/4: published commit-body evidence, using real private Git histories."""
import hashlib
import json
import re

from probe import CONTRACT, git, put, run

SELECTOR = 'АРХИТЕКТУРА-РЕШЕНИЕ: '
PREFIX = 'РАЗРЕШИЛ-ВЛАДЕЛЕЦ: АРХИТЕКТУРА-L3 '
WORD = 'R-0830/V-0391'
# Each input is explicitly requested by R-0830 or is a preservation control.
SPECS = (
    ('valid', 0, ''), ('missing', 1, 'ARCH_OWNER'),
    ('foreign-subject', 1, 'ARCH_OWNER'), ('foreign-repo', 1, 'ARCH_OWNER'),
    ('stale-contract', 1, 'ARCH_OWNER'), ('stale-model', 1, 'ARCH_OWNER'),
    ('stale-snapshot', 1, 'ARCH_OWNER'), ('unpublished', 1, 'ARCH_OWNER'),
    ('forged-word', 1, 'ARCH_OWNER'), ('substring', 1, 'ARCH_OWNER'),
    ('extra-field', 1, 'ARCH_OWNER'), ('components', 1, 'ARCH_OWNER'),
    ('duplicate-record', 1, 'ARCH_OWNER'), ('subject-spoof', 1, 'ARCH_OWNER'),
    ('selector-mismatch', 1, 'ARCH_OWNER'),
    # Crit187a БЛОКИРУЕТ-1/СОВЕТ-1: публикация сама по себе не зелень —
    # валидная запись обязана лежать на first-parent линии origin/main,
    # а недоступность самих refs — именованный отказ, не исключение.
    ('merge-record', 1, 'ARCH_OWNER'), ('no-refs', 1, 'ARCH_OWNER'),
    ('revoked', 1, 'ARCH_OWNER'), ('reused', 0, ''),
    ('future-tags', 0, ''), ('equivalent-body', 0, ''),
    ('unmapped', 1, 'PATH_WITHOUT_COMPONENT'),
    ('foreign-zone', 1, 'ARCH_ZONE'), ('duplicate', 1, 'ARCH_LINE_MISSING'),
    ('l1', 0, ''), ('l2', 0, ''),
)
CASES = tuple((f'owner-{action}-{name}', action, f'owner-{name}', rc, reason, action)
              for action in ('task', 'freeze') for name, rc, reason in SPECS
              if action == 'task' or name not in ('subject-spoof', 'selector-mismatch'))
STABS = {
    'owner-unconditional': ('owner-task-missing', 'owner-unconditional'),
    'owner-substring': ('owner-task-substring', 'owner-substring'),
    'owner-subject-blind': ('owner-task-foreign-subject', 'owner-subject-blind'),
    'owner-repo-blind': ('owner-freeze-foreign-repo', 'owner-subject-blind'),
    'owner-edition-blind': ('owner-task-stale-contract', 'owner-edition-blind'),
    'owner-model-blind': ('owner-freeze-stale-model', 'owner-edition-blind'),
    'owner-snapshot-blind': ('owner-task-stale-snapshot', 'owner-edition-blind'),
    'owner-firstparent-blind': ('owner-task-merge-record', 'owner-firstparent-blind'),
    'owner-firstparent-blind-freeze': ('owner-freeze-merge-record', 'owner-firstparent-blind'),
    'owner-norefs-green': ('owner-task-no-refs', 'owner-norefs-green'),
    'owner-norefs-green-freeze': ('owner-freeze-no-refs', 'owner-norefs-green'),
    'owner-unpublished': ('owner-task-unpublished', 'owner-unpublished'),
    'owner-word-blind': ('owner-task-forged-word', 'owner-word-blind'),
    'owner-extra-field': ('owner-task-extra-field', 'owner-extra-field'),
    'owner-component-blind': ('owner-freeze-components', 'owner-component-blind'),
    'owner-revocation-blind': ('owner-freeze-revoked', 'owner-revocation-blind'),
    'owner-always-refuse': ('owner-task-valid', 'owner-always-refuse'),
}


def sha256(text):
    return hashlib.sha256(text.encode()).hexdigest()


def setup(root, task, variation):
    """All mutations precede invocation; decisions never modify contract bytes."""
    name = variation.removeprefix('owner-')
    level = {'l1': 'L1', 'l2': 'L2'}.get(name, 'L3')
    ids = 'api.identity,api.identity' if name == 'duplicate' else 'api.identity'
    contract = (root / CONTRACT).read_text().replace(
        'АРХИТЕКТУРА: L1 api.identity', f'АРХИТЕКТУРА: {level} {ids}')
    contract += SELECTOR + WORD + '\n'
    text = task.read_text().replace('L2 api.identity', f'{level} {ids}')
    text += SELECTOR + WORD + '\n'
    if name == 'subject-spoof':
        text = text.replace('SUBJECT=777', 'SUBJECT=778')
    if name == 'selector-mismatch':
        text = text.replace(WORD, 'R-9999/V-9999')
    if name == 'unmapped':
        contract = contract.replace('app/identity/model.js', 'server/src/auth/evil.js')
        text = text.replace('app/identity/', 'server/src/auth/')
    if name == 'foreign-zone':
        contract = contract.replace('app/identity/model.js', 'app/billing/evil.js')
        text = text.replace('app/identity/', 'app/billing/')
    put(root, CONTRACT, contract)
    task.write_text(text)
    git(root, 'add', '-A')
    git(root, 'commit', '-qm', 'candidate exact edition')
    lock = json.loads((root / 'architecture.lock.json').read_text())
    fields = [WORD, 'Complior-back/777', sha256(contract), lock['commit'],
              lock['snapshotDigest'], 'api.identity', 'allow']
    change = {'foreign-subject': (1, 'Complior-back/778'),
              'foreign-repo': (1, 'Complior-agent/777'),
              'stale-contract': (2, 'a' * 64), 'stale-model': (3, 'b' * 40),
              'stale-snapshot': (4, 'c' * 64), 'forged-word': (0, 'R-9999/V-9999'),
              'components': (5, 'api.billing')}.get(name)
    if change:
        fields[change[0]] = change[1]
    line = PREFIX + ' '.join(fields)
    if name == 'substring':
        line = 'quoted ' + line + ' extra'
    if name == 'extra-field':
        git(root, 'commit', '--allow-empty', '-qm', PREFIX + ' '.join(fields))
        line += ' extra'
    if name == 'duplicate-record':
        line += '\n' + line
    if name != 'missing':
        body = 'Owner decision\n\n' + line
        if name == 'equivalent-body':
            body = 'Unrelated prose before\n\n' + line + '\n\nUnrelated prose after\n'
        if name == 'merge-record':
            # Crit187a БЛОКИРУЕТ-1: валидная запись живёт ТОЛЬКО на боковой
            # ветке, влитой в main merge-коммитом --no-ff: история опубликована
            # в origin/main, но first-parent линия записи не несёт.
            git(root, 'branch', 'owner-side')
            git(root, 'checkout', '-q', 'owner-side')
            git(root, 'commit', '--allow-empty', '-qm', body)
            git(root, 'checkout', '-q', 'main')
            git(root, 'merge', '--no-ff', '--no-edit', '-q', 'owner-side')
        else:
            git(root, 'commit', '--allow-empty', '-qm', body)
    if name == 'revoked':
        fields[-1] = 'revoke'
        git(root, 'commit', '--allow-empty', '-qm', PREFIX + ' '.join(fields))
    if name == 'reused':
        git(root, 'commit', '--allow-empty', '-qm', 'Repeated gate, same edition')
    if name == 'future-tags':
        git(root, 'tag', 'frozen/contracts/187/999')
        git(root, 'tag', 'frozen/contracts/995/999')
    if name != 'unpublished':
        git(root, 'push', '-q', 'origin', 'main')
    if name == 'no-refs':
        # Crit187a СОВЕТ-1: опубликованный источник недоступен (нет самих
        # refs/remotes/origin/main) — честный читатель отказывает, не падает.
        git(root, 'update-ref', '-d', 'refs/remotes/origin/main')


def authorized(root, text, mutant=''):
    """Honest model; literal complete records, newest first on first-parent main.

    This is not the acceptance oracle: SPECS fixes expected rc/reason before
    any subject. Production is invoked through make_task/freeze, never this model.
    """
    if mutant == 'owner-unconditional':
        return True
    if mutant == 'owner-always-refuse':
        return False
    words = [line[len(SELECTOR):] for line in text.splitlines() if line.startswith(SELECTOR)]
    if len(words) != 1 or not re.fullmatch(r'R-[0-9]{4}/V-[0-9]{4}', words[0]):
        return False
    contract = (root / CONTRACT).read_text()
    contract_words = [line[len(SELECTOR):] for line in contract.splitlines()
                      if line.startswith(SELECTOR)]
    if contract_words != words:
        return False
    subjects = [line for line in text.splitlines() if line.startswith('SUBJECT=')]
    if subjects and subjects != ['SUBJECT=777']:
        return False
    lock = json.loads((root / 'architecture.lock.json').read_text())
    profile = json.loads((root / 'harness.project.json').read_text())
    architecture = next(line for line in text.splitlines() if line.startswith('АРХИТЕКТУРА:'))
    wanted = [words[0], profile['repoId'] + '/777', sha256(contract), lock['commit'],
              lock['snapshotDigest'], architecture.split()[-1], 'allow']
    ref = 'HEAD' if mutant == 'owner-unpublished' else 'refs/remotes/origin/main'
    if ref != 'HEAD' and run('git', '-C', root, 'rev-parse', '--verify', '--quiet',
                             ref).returncode:
        # Crit187a СОВЕТ-1: недоступность опубликованного источника — именованный
        # отказ ARCH_OWNER, не исключение и не молчаливое разрешение.
        return mutant == 'owner-norefs-green'
    log = (['log', '--format=%B%x00', ref] if mutant == 'owner-firstparent-blind'
           else ['log', '--first-parent', '--format=%B%x00', ref])
    bodies = git(root, *log).split('\x00')
    for body in bodies:
        lines = [line for line in body.splitlines() if line.startswith(PREFIX)]
        if mutant == 'owner-substring' and PREFIX + ' '.join(wanted) in body:
            return True
        ignored = {'owner-subject-blind': (1,), 'owner-edition-blind': (2, 3, 4),
                   'owner-word-blind': (0,), 'owner-component-blind': (5,)}.get(mutant, ())
        candidates = []
        for line in lines:
            fields = line[len(PREFIX):].split(' ')
            if mutant == 'owner-extra-field':
                fields = fields[:7]
            if len(fields) >= 2 and all(fields[i] == wanted[i] for i in (0, 1)
                                         if i not in ignored):
                candidates.append(fields)
        if not candidates:
            continue
        if len(candidates) != 1 or len(candidates[0]) != 7:
            return False
        fields = candidates[0]
        if fields[-1] == 'revoke' and mutant == 'owner-revocation-blind':
            continue
        return all(fields[i] == wanted[i] for i in range(7) if i not in ignored)
    return False
