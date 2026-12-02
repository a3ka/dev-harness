#!/usr/bin/env python3
"""236: Git-миры, внешние ожидания, настоящие CLI и адресные мутации."""
import argparse
import ast
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
MODEL_BASE = json.loads((HERE / 'source.json').read_text())['base']
CONTRACT = 'contracts/777-window.md'
OTHER = 'contracts/778-other.md'
WRITER = 'scripts/done_contract.sh'
WINDOWS = ('own-land', 'foreign-owner', 'owner-no-body', 'owner-wrong-path',
           'forged-offmain', 'wrong-subject', 'edit-revert', 'side-before-land',
           'evil-land', 'no-land', 'main-advanced', 'owner-github', 'wrong-version', 'empty-window')
PUSHES = ('linear', 'split', 'split-tag', 'public-split', 'stale-tracking',
          'merge-live', 'merge-ours', 'merge-reversed', 'merge-stale', 'merge-charter')
IMPORTS = ('owner-path', 'owner-other-path', 'owner-new-local', 'owner-evil', 'owner-offmain')
import integration
import reference
# Привязки Н-39 принадлежат исполняемому коду, не контракту.
MUTATIONS = {
    'skip-identity': ('push/split', 'push/split-tag', 'push/stale-tracking'),
    'identity-marker-only': ('push/split', 'push/split-tag', 'push/stale-tracking'),
    'identity-no-ref': ('push/split', 'push/split-tag', 'push/stale-tracking'),
    'identity-short-sha': ('push/split', 'push/split-tag', 'push/stale-tracking'),
    'identity-no-author': ('push/split', 'push/split-tag', 'push/stale-tracking'),
    'identity-no-committer': ('push/split', 'push/split-tag', 'push/stale-tracking'),
    'reject-merge': ('push/merge-live',),
    'allow-ours': ('push/merge-ours',),
    'old-window': ('window/own-land', 'window/foreign-owner'),
    'all-main': ('window/owner-no-body', 'window/evil-land'),
    'endpoint-only': ('window/edit-revert',),
    'all-owner': ('import/owner-other-path', 'import/owner-new-local'),
    'main-cache-no-root': ('cache/k01-a-b',),
    'main-rc-no-root': ('cache/k02-failure-success',),
    'main-cache-sha-only': ('cache/same-main-two-roots',),
    'main-cache-none': ('cache/many-pairs',),
    'main-root-change-stale': ('cache/return-a-b-a',),
    'commit-point-c-only': ('cache/commit-point-a-b-a', 'cache/commit-point-b-a-b'),
    'commit-batch-c-only': ('cache/commit-batch-a-b-a', 'cache/commit-batch-b-a-b'),
    'commit-all-c-only': ('cache/commit-batch-a-b-a', 'cache/commit-batch-b-a-b'),
    'commit-no-cache': ('cache/commit-repeat-a', 'cache/commit-batch-a-b-a'),
    'commit-root-only': ('cache/commit-point-two-commits', 'cache/commit-batch-two-commits'),
    'no-import': ('import/owner-path',),
}
MUTATIONS.update(integration.LINKS)
CONTROLS = {
    'skip-identity': ('push/linear',), 'reject-merge': ('push/linear',),
    'allow-ours': ('push/merge-live',), 'old-window': ('window/no-land',),
    'all-main': ('window/own-land',), 'endpoint-only': ('window/empty-window',),
    'all-owner': ('import/owner-path',), 'no-import': ('import/owner-other-path',),
    'no-consumer-wire': ('consumer/no-land',), 'no-charter-wire': ('charter/owner-new-local',),
    'no-live-collision': ('live/declared-overlap',), 'no-zones-wire': ('zones/new-local-full',),
    'empty-on-error': ('window/no-land',),
    'identity-marker-only': ('push/linear', 'push/public-split'),
    'identity-no-ref': ('push/linear', 'push/public-split'),
    'identity-short-sha': ('push/linear', 'push/public-split'),
    'identity-no-author': ('push/linear', 'push/public-split'),
    'identity-no-committer': ('push/linear', 'push/public-split'),
    'disabled-import': ('charter/owner-new-local', 'charter/owner-new-local-oracle'),
    'main-cache-no-root': ('cache/repeat-a-a',),
    'main-rc-no-root': ('cache/repeat-a-a',),
    'main-cache-sha-only': ('cache/repeat-a-a',),
    'main-cache-none': ('cache/k01-a-b',),
    'main-root-change-stale': ('cache/repeat-a-a',),
    'commit-point-c-only': ('cache/commit-cold-a', 'cache/commit-cold-b'),
    'commit-batch-c-only': ('cache/commit-cold-a', 'cache/commit-cold-b'),
    'commit-all-c-only': ('cache/commit-cold-a', 'cache/commit-cold-b'),
    'commit-no-cache': ('cache/commit-cold-a', 'cache/commit-cold-b'),
    'commit-root-only': ('cache/commit-cold-a', 'cache/commit-cold-b'),
    'bypass-charter-import': ('charter/owner-path', 'charter/owner-path-oracle'),
}


def run(args, cwd=None, env=None, data=None):
    return subprocess.run([str(a) for a in args], cwd=cwd, env=env, input=data,
                          capture_output=True, timeout=90)


def checked(args, cwd=None, env=None, data=None):
    p = run(args, cwd, env, data)
    if p.returncode:
        raise RuntimeError((args, p.returncode, p.stdout, p.stderr))
    return p.stdout


def g(root, *args, data=None):
    return checked(['git', '-C', root, *args], data=data).decode().strip()


def put(root, path, text):
    p = root / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text)


def commit(root, path, text, name='implementer', committer=None, message=None):
    put(root, path, text)
    g(root, 'add', '-f', '--', path)
    env = dict(os.environ, GIT_AUTHOR_NAME=name, GIT_AUTHOR_EMAIL=name + '@fixture.invalid',
               GIT_COMMITTER_NAME=committer or name,
               GIT_COMMITTER_EMAIL=(committer or name) + '@fixture.invalid')
    checked(['git', '-C', root, 'commit', '-qm', message or 'фикстура ' + path], env=env)
    return g(root, 'rev-parse', 'HEAD')


def merge(root, p1, p2, message, author='orchestrator', committer=None, tree=None):
    if tree is None:
        tree = g(root, 'merge-tree', '--write-tree', p1, p2).splitlines()[0]
    env = dict(os.environ, GIT_AUTHOR_NAME=author, GIT_AUTHOR_EMAIL=author + '@fixture.invalid',
               GIT_COMMITTER_NAME=committer or author,
               GIT_COMMITTER_EMAIL=(committer or author) + '@fixture.invalid')
    return checked(['git', '-C', root, 'commit-tree', tree, '-p', p1, '-p', p2, '-m', message], env=env).decode().strip()


def seed(work, source):
    root = work / 'seed'
    checked(['git', 'init', '-q', '-b', 'main', root])
    g(root, 'config', 'user.name', 'implementer')
    g(root, 'config', 'user.email', 'implementer@fixture.invalid')
    put(root, '.gitignore', 'tmp/\n')
    text = ('# Мир 777\nЗОНА implementer: scripts/done_contract.sh src/\n'
            'ЗОНА architect: contracts/777-window.md\nЗОНА orchestrator: registry/\n')
    put(root, CONTRACT, text)
    put(root, OTHER, '# Мир 778\nЗОНА implementer: scripts/done_contract.sh\n')
    put(root, 'ROADMAP.md', 'исходный устав\n')
    # Настоящие скрипты кандидата, не шими git/ls-remote.
    shutil.copytree(source / 'scripts', root / 'scripts')
    shutil.copytree(source / '.githooks', root / '.githooks')
    shutil.rmtree(root / 'scripts/consumers.d')
    (root / 'scripts/consumers.d').mkdir()
    put(root, '.git/info/exclude', 'scripts/\n.githooks/\n')
    g(root, 'add', '.')
    g(root, 'add', '-f', WRITER)
    g(root, 'commit', '-qm', 'основание')
    for tag in ('ustav/1', 'frozen/contracts/777/1', 'frozen/contracts/778/1'):
        g(root, 'tag', '-a', tag, '-m', tag)
    return root


def clone(seed_root, dest):
    checked(['git', 'clone', '-q', '--no-hardlinks', seed_root, dest])
    g(dest, 'config', 'user.name', 'implementer')
    g(dest, 'config', 'user.email', 'implementer@fixture.invalid')
    shutil.copytree(seed_root / 'scripts', dest / 'scripts', dirs_exist_ok=True)
    shutil.copytree(seed_root / '.githooks', dest / '.githooks')
    put(dest, '.git/info/exclude', 'scripts/\n.githooks/\n')
    return dest


def live_origin(root, sha):
    origin = root.parent / (root.name + '-origin')
    checked(['git', 'clone', '-q', '--bare', '--no-hardlinks', root, origin])
    for line in g(origin, 'for-each-ref', '--format=%(refname)', 'refs/heads/').splitlines():
        g(origin, 'update-ref', '-d', line)
    g(origin, 'update-ref', 'refs/heads/main', sha)
    g(root, 'remote', 'set-url', 'origin', str(origin))
    return origin


def window_world(root, kind):
    base = g(root, 'rev-parse', 'HEAD')
    g(root, 'checkout', '-qb', 'wip/777/implementer')
    original = (root / WRITER).read_text()
    c = commit(root, WRITER, '# писатель изменён\n')
    extra = []
    if kind == 'edit-revert':
        extra.append(commit(root, WRITER, original))
    p2 = g(root, 'rev-parse', 'HEAD')
    g(root, 'checkout', '-q', 'main')
    p = commit(root, 'src/main', 'чужой main\n')
    owner = kind.startswith('owner-') or kind == 'foreign-owner'
    message = 'land: wip/777/implementer'
    actor, committer = 'orchestrator', None
    if owner:
        actor = 'owner'
        committer = 'GitHub' if kind == 'owner-github' else None
        permit = CONTRACT if kind not in ('owner-no-body', 'owner-wrong-path') else 'docs/unrelated.md'
        message = 'Merge pull request #91\n\n'
        if kind != 'owner-no-body':
            message += 'РАЗРЕШИЛ-ВЛАДЕЛЕЦ: ' + permit + ' тестовый импорт истории\n'
        if kind == 'foreign-owner':
            message += 'РАЗРЕШИЛ-ВЛАДЕЛЕЦ: ' + OTHER + ' тестовый импорт истории\n'
    if kind == 'wrong-subject':
        message = 'land: wip/779/implementer'
    tree = g(root, 'rev-parse', p + '^{tree}') if kind == 'evil-land' else None
    m = merge(root, p, p2, message, actor, committer, tree)
    g(root, 'reset', '--hard', m)
    g(root, 'checkout', '-q', 'wip/777/implementer')
    if kind not in ('no-land', 'edit-revert'):
        g(root, 'reset', '--hard', m)
    t = commit(root, 'src/tail', 'своя новая работа\n')
    main = m
    expected = {t}
    if kind in ('owner-no-body', 'owner-wrong-path', 'wrong-subject', 'evil-land', 'forged-offmain'):
        expected |= {p, c, m}
    if kind == 'foreign-owner':
        # Получатель 777 не должен брать долг поставки 778 даже при общей зоне писателя.
        message = 'Merge pull request #92\n\nРАЗРЕШИЛ-ВЛАДЕЛЕЦ: ' + OTHER + ' тестовый импорт истории'
        m2 = merge(root, p, p2, message, 'owner')
        g(root, 'checkout', '-q', 'main')
        g(root, 'reset', '--hard', m2)
        g(root, 'checkout', '-q', 'wip/777/implementer')
        g(root, 'reset', '--hard', m2)
        t = commit(root, 'src/tail', 'своя новая работа\n')
        main, expected = m2, {p, t}
    if kind == 'forged-offmain':
        main = p
    if kind == 'no-land':
        main, expected = p, {c, t}
    if kind == 'edit-revert':
        main, expected = p, {c, *extra, t}
    if kind == 'side-before-land':
        g(root, 'checkout', '-qb', 'side', base)
        u = commit(root, 'src/side', 'свой непокрытый боковой коммит\n')
        j = merge(root, t, u, 'своя боковая работа')
        g(root, 'checkout', '-q', 'wip/777/implementer')
        g(root, 'reset', '--hard', j)
        expected |= {u, j}
    if kind == 'main-advanced':
        head = g(root, 'rev-parse', 'HEAD')
        g(root, 'checkout', '-q', 'main')
        main = commit(root, 'src/later', 'поздний чужой main\n')
        g(root, 'checkout', '-q', 'wip/777/implementer')
        if g(root, 'rev-parse', 'HEAD') != head:
            raise RuntimeError('HEAD_CHANGED_BY_WORLD')
    version = '1'
    if kind == 'wrong-version':
        g(root, 'checkout', '-qb', 'v2', base)
        f2 = commit(root, 'src/v2', 'новая заморозка, не предок старой поставки\n')
        g(root, 'tag', '-a', 'frozen/contracts/777/2', '-m', 'v2')
        j = merge(root, t, f2, 'включение v2')
        g(root, 'checkout', '-q', 'wip/777/implementer')
        g(root, 'reset', '--hard', j)
        version, expected = '2', {p, c, m, t, j}
    if kind == 'empty-window':
        g(root, 'reset', '--hard', m)
        expected = set()
    return version, main, expected


def call_window(root, version, main):
    return run(['bash', '-c', '. "$1/scripts/lib_zones.sh"; '
                'if ! declare -F delivery_window >/dev/null; then '
                'printf "NOT_IMPLEMENTED: delivery_window\\n" >&2; exit 2; fi; '
                'delivery_window "$1" 777 "$2" "$3" "$4"',
                '236', root, version, g(root, 'rev-parse', 'HEAD'), main], cwd=root)


def push_world(root, kind):
    base = g(root, 'rev-parse', 'HEAD')
    g(root, 'checkout', '-qb', 'wip/777/implementer')
    c = commit(root, 'src/work', 'работа\n', 'implementer',
               'orchestrator' if kind in ('split', 'split-tag', 'public-split', 'stale-tracking') else None)
    main = base
    if kind.startswith('merge-'):
        g(root, 'checkout', '-q', 'main')
        message = 'merge main'
        if kind == 'merge-charter':
            main = commit(root, 'ROADMAP.md', 'полномочная main-дельта\n', name='owner',
                          message='main owner\n\nРАЗРЕШИЛ-ВЛАДЕЛЕЦ: ROADMAP.md тестовый вход')
            sanctions = [line for line in g(root, 'show', '-s', '--format=%B', main).splitlines()
                         if line.startswith('РАЗРЕШИЛ-ВЛАДЕЛЕЦ:')]
            message += '\n\n' + '\n'.join(sanctions)
        else:
            main = commit(root, 'src/live-main', 'новое main\n')
        if kind == 'merge-reversed':
            m = merge(root, main, c, 'merge main')
        else:
            tree = g(root, 'rev-parse', c + '^{tree}') if kind == 'merge-ours' else None
            m = merge(root, c, main, message, tree=tree)
        g(root, 'checkout', '-q', 'wip/777/implementer')
        g(root, 'reset', '--hard', m)
        if kind == 'merge-stale':
            g(root, 'checkout', '-q', 'main')
            main = commit(root, 'src/next-main', 'ещё main\n')
            g(root, 'checkout', '-q', 'wip/777/implementer')
    origin = live_origin(root, c if kind == 'public-split' else main)
    if kind == 'stale-tracking':
        g(root, 'update-ref', 'refs/remotes/origin/ghost', c)
    ref = 'refs/heads/wip/777/implementer'
    sha = g(root, 'rev-parse', 'HEAD')
    if kind == 'split-tag':
        g(root, 'tag', '-a', 'probe/236', '-m', 'проверка тега')
        ref, sha = 'refs/tags/probe/236', g(root, 'rev-parse', 'refs/tags/probe/236')
    expected_rc = 1 if kind in ('split', 'split-tag', 'stale-tracking', 'merge-ours', 'merge-reversed', 'merge-stale') else 0
    before = g(origin, 'show-ref')
    before_local = g(root, 'show-ref'), g(root, 'rev-parse', 'HEAD')
    # Все конкретные значения оракула сняты до вызова hook; tag-object не SHA коммита.
    diagnostic = (ref, c, g(root, 'show', '-s', '--format=%an', c),
                  g(root, 'show', '-s', '--format=%cn', c))
    p = run(['bash', root / '.githooks/pre-push', 'origin', str(origin)], cwd=root,
            data=f'{ref} {sha} {ref} {"0" * 40}\n'.encode())
    return p, expected_rc, before == g(origin, 'show-ref') and before_local == (g(root, 'show-ref'), g(root, 'rev-parse', 'HEAD')), diagnostic


def import_world(root, kind):
    g(root, 'checkout', '-qb', 'wip/777/implementer')
    c = commit(root, 'ROADMAP.md', 'полномочно импортируемая история\n')
    g(root, 'checkout', '-q', 'main')
    p = commit(root, 'src/main', 'main\n')
    message = ('Merge pull request #93\n\nРАЗРЕШИЛ-ВЛАДЕЛЕЦ: ' + CONTRACT + ' импорт\n'
               'РАЗРЕШИЛ-ВЛАДЕЛЕЦ: ROADMAP.md импорт\n')
    m = merge(root, p, c, message, 'owner', tree=g(root, 'rev-parse', p + '^{tree}') if kind == 'owner-evil' else None)
    g(root, 'reset', '--hard', m)
    main = p if kind == 'owner-offmain' else m
    target = 'AGENTS.md' if kind == 'owner-other-path' else 'ROADMAP.md'
    if kind == 'owner-new-local':
        c = commit(root, 'ROADMAP.md', 'новая неразрешённая своя правка\n')
    origin = live_origin(root, main)
    before = g(root, 'show-ref'), g(root, 'rev-parse', 'HEAD'), g(origin, 'show-ref')
    p = run(['bash', '-c', '. "$1/scripts/lib_zones.sh"; '
             'if ! declare -F delivery_import >/dev/null; then '
             'printf "NOT_IMPLEMENTED: delivery_import\\n" >&2; exit 2; fi; '
             'delivery_import "$1" "$2" "$3" "$4"', '236', root, c, target, main], cwd=root)
    unchanged = before == (g(root, 'show-ref'), g(root, 'rev-parse', 'HEAD'), g(origin, 'show-ref'))
    return p, 0 if kind == 'owner-path' else 1, unchanged


def install_model(source, target, mutation=None):
    target.mkdir(parents=True, exist_ok=True)
    archive = checked(['git', '-C', source, 'archive', MODEL_BASE, 'scripts/', '.githooks/'])
    checked(['tar', '-xf', '-', '-C', target], data=archive)
    shutil.copy2(HERE / 'reference.py', target / 'scripts/_reference236.py')
    lib = target / 'scripts/lib_zones.sh'
    text = lib.read_text()
    text += '\n# Только исполняемый контроль батареи 236.\n'
    text += 'delivery_window() { python3 -B "$(dirname "${BASH_SOURCE[0]}")/_reference236.py" window "$@"; }\n'
    text += ('delivery_import() { return 1; }\n' if mutation == 'disabled-import' else
             'delivery_import() { delivery_commit_ok "$1" "$2" || { '
             'printf "DELIVERY_BASIS_INVALID: коммит не разрешим: %s\\n" "$2" >&2; return 2; }; '
             'python3 -B "$(dirname "${BASH_SOURCE[0]}")/_reference236.py" import "$@"; }\n')
    text += reference.cache_shell(mutation)
    text += reference.commit_cache_shell(mutation)
    lib.write_text(text)
    hook = target / '.githooks/pre-push'
    text = hook.read_text()
    anchor = '    delta_file="$(mktemp)" || exit 1\n'
    if text.count(anchor) != 1:
        raise RuntimeError('ANCHOR_PREPUSH')
    diagnostic = 'ref=%s %s author=%s committer=%s\\n" "$lref" "$c" "$identity_an" "$identity_cn"'
    diagnostics = {
        'identity-marker-only': '\\n"',
        'identity-no-ref': '%s author=%s committer=%s\\n" "$c" "$identity_an" "$identity_cn"',
        'identity-short-sha': 'ref=%s %s author=%s committer=%s\\n" "$lref" "${c:0:12}" "$identity_an" "$identity_cn"',
        'identity-no-author': 'ref=%s %s committer=%s\\n" "$lref" "$c" "$identity_cn"',
        'identity-no-committer': 'ref=%s %s author=%s\\n" "$lref" "$c" "$identity_an"',
        'identity-equivalent': 'committer=%s author=%s commit=%s ref=%s\\n" "$identity_cn" "$identity_an" "$c" "$lref"',
    }
    diagnostic = diagnostics.get(mutation, diagnostic)
    addition = ('    identity_an="$(git -C "$ROOT" log -1 --format=%an "$c")"\n'
                '    identity_cn="$(git -C "$ROOT" log -1 --format=%cn "$c")"\n'
                '    if [ "$identity_an" != "$identity_cn" ]; then\n'
                '      printf "ОТКАЗ: pre-push: identity расщеплена: ' + diagnostic + ' >&2\n'
                '      rc=1\n'
                '    fi\n')
    if mutation != 'skip-identity':
        text = text.replace(anchor, addition + anchor)
    if mutation == 'reject-merge':
        text = text.replace('  if merge_167_razreshen "$c" "$ref"; then', '  if false; then')
    if mutation == 'allow-ours':
        text = text.replace('[ "$auto1" = "$tree" ] || return 1', ': # мутация: не судить результат merge')
    hook.write_text(text)
    ref = target / 'scripts/_reference236.py'
    text = ref.read_text()
    changes = {
        'old-window': ('    for merge, p1, p2, other, version, _ in supplies(root, main):', '    for merge, p1, p2, other, version, _ in []:'),
        'all-main': ('    return sorted(selected)', '    selected -= reach(root, main)\n    return sorted(selected)'),
        'endpoint-only': ('    return sorted(selected)', '    return []'),
        'all-owner': ('def imported(root, commit, path, main):', 'def imported(root, commit, path, main):\n    return True'),
        'no-import': ('def imported(root, commit, path, main):', 'def imported(root, commit, path, main):\n    return False'),
        'empty-on-error': ('        sys.exit(2)', '        sys.exit(0)'),
    }
    if mutation in changes:
        old, new = changes[mutation]
        if text.count(old) != 1:
            raise RuntimeError('ANCHOR_' + mutation)
        text = text.replace(old, new)
    ref.write_text(text)
    integration.install(source, target, mutation)


def suite(source, selected=None, red_before=False):
    failures = []
    observed = {}
    scratch = ROOT / 'tmp'
    scratch.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='okna236-', dir=scratch) as directory:
        work = Path(directory)
        seed_root = seed(work, source)
        cases = [('window/' + n, n, 'window') for n in WINDOWS]
        cases += [('push/' + n, n, 'push') for n in PUSHES]
        cases += [('import/' + n, n, 'import') for n in IMPORTS]
        cases += [(name, name, 'integration') for name in integration.CASES]
        for name, kind, family in cases:
            if selected is not None and name not in selected:
                continue
            root = clone(seed_root, work / name.replace('/', '-'))
            before_refs = None
            if family == 'window':
                version, main, expected = window_world(root, kind)
                live_origin(root, main)
                head = g(root, 'rev-parse', 'HEAD')
                before_refs = g(root, 'show-ref')
                p = call_window(root, version, main)
                if not expected and p.stdout == b'':
                    valid_empty = True
                else:
                    valid_empty = False
                got = p.stdout.split(b'\0')
                valid = p.returncode == 0 and (valid_empty or (got[-1:] == [b''] and len(got[:-1]) == len(set(got[:-1]))))
                valid = valid and set(got[:-1]) == {s.encode() for s in expected}
                valid = valid and not p.stderr
            elif family == 'push':
                head = g(root, 'rev-parse', 'HEAD')
                p, expected_rc, unchanged, diagnostic = push_world(root, kind)
                head = g(root, 'rev-parse', 'HEAD')
                valid = p.returncode == expected_rc and unchanged
                if expected_rc == 1:
                    token = b'identity ' if kind in ('split', 'split-tag', 'stale-tracking') else 'merge main'.encode()
                    valid = valid and token in p.stderr and p.stdout == b''
                    if kind in ('split', 'split-tag', 'stale-tracking'):
                        # Имя роли в конце ref не заменяет отдельное значение identity.
                        valid = valid and all(re.search(rb'(?<![\w/.-])' + re.escape(value.encode()) +
                                                        rb'(?![\w/.-])', p.stderr)
                                              for value in diagnostic)
                else:
                    valid = valid and p.stdout == p.stderr == b''
            elif family == 'import':
                p, expected_rc, unchanged = import_world(root, kind)
                head = g(root, 'rev-parse', 'HEAD')
                valid = unchanged and p.returncode == expected_rc and p.stdout == p.stderr == b''
            else:
                p, valid = integration.execute(root, kind, sys.modules[__name__])
                head = g(root, 'rev-parse', 'HEAD')
            missing = b'NOT_IMPLEMENTED: delivery_' in p.stderr
            deliberate_invalid = family == 'integration' and kind.startswith('basis/') and b'DELIVERY_BASIS_INVALID:' in p.stderr
            if missing and red_before:
                print('ПРЕДМЕТ_НЕ_РЕАЛИЗОВАН', name, flush=True)
            elif (p.returncode == 2 and not deliberate_invalid) or b'NOT_IMPLEMENTED' in p.stderr or b'Traceback' in p.stderr:
                raise RuntimeError(('СРЕДА_ИЛИ_НЕТ_МЕХАНИЗМА', name, p.returncode, p.stderr))
            valid = valid and g(root, 'rev-parse', 'HEAD') == head
            if before_refs is not None:
                valid = valid and before_refs == g(root, 'show-ref')
            observed[name] = valid
            print(name, 'ЗЕЛЁНЫЙ' if valid else 'КРАСНЫЙ', 'СЫРОЙ_RC', p.returncode, flush=True)
            if not valid:
                print('ВЫХОД', repr(p.stdout), repr(p.stderr), flush=True)
                failures.append(name)
            shutil.rmtree(root)
            origin = work / (root.name + '-origin')
            if origin.exists():
                shutil.rmtree(origin)
    if not observed:
        raise RuntimeError('ПУСТАЯ_ВЫБОРКА')
    print('КЛЕТКИ', len(observed), 'КРАСНЫХ', len(failures), flush=True)
    return observed, failures


def main():
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--repo', type=Path)
    group.add_argument('--model', action='store_true')
    group.add_argument('--stabs', action='store_true')
    group.add_argument('--catalog', action='store_true')
    group.add_argument('--sintaksis', action='store_true')
    group.add_argument('--regression', action='store_true')
    parser.add_argument('--case', action='append')
    args = parser.parse_args()
    if args.regression:
        command = ['bash', ROOT / 'fixtures/workshop_project/svezhest_verdikta_done_224/red_svezhest_verdikta_done_224.sh', '--repo', ROOT]
        result = subprocess.run(command, cwd=ROOT, timeout=1200)
        return result.returncode
    if args.catalog:
        # Независимая мера: литералы исходного AST, не загруженные коллекции.
        static_cases, static_mutations, static_links = 0, 0, 0
        for path in (HERE / 'probe.py', HERE / 'integration.py'):
            for node in ast.parse(path.read_text()).body:
                if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
                    name, value = node.targets[0].id, node.value
                elif isinstance(node, ast.AugAssign) and isinstance(node.target, ast.Name):
                    name, value = node.target.id, node.value
                else:
                    continue
                if name in ('WINDOWS', 'PUSHES', 'IMPORTS', 'CASES'):
                    static_cases += len(ast.literal_eval(value))
                if name in ('MUTATIONS', 'LINKS'):
                    mapping = ast.literal_eval(value)
                    static_mutations += len(mapping)
                    static_links += sum(len(cases) for cases in mapping.values())
        runtime = len(WINDOWS) + len(PUSHES) + len(IMPORTS) + len(integration.CASES), len(MUTATIONS), sum(map(len, MUTATIONS.values()))
        if runtime != (static_cases, static_mutations, static_links):
            raise RuntimeError('КАТАЛОГ_AST_РАСХОЖДЕНИЕ')
        print('АСТ_КЛЕТКИ', static_cases, 'АСТ_МУТАЦИИ', static_mutations, 'АСТ_СВЯЗИ', static_links)
        print('КЛЕТКИ', len(WINDOWS) + len(PUSHES) + len(IMPORTS) + len(integration.CASES), 'МУТАЦИИ', len(MUTATIONS),
              'СВЯЗИ', sum(map(len, MUTATIONS.values())))
        for name, cases in MUTATIONS.items():
            print(name, *cases)
        return 0
    if args.sintaksis:
        for path in HERE.glob('*.py'):
            ast.parse(path.read_text(), filename=str(path))
        checked(['bash', '-n', HERE / 'red_okna_istorii_236.sh'])
        shellcheck = os.environ.get('VALIDATE_STD_SHELLCHECK')
        if not shellcheck:
            raise RuntimeError('НЕТ_PINNED_SHELLCHECK')
        checked([shellcheck, HERE / 'red_okna_istorii_236.sh'])
        return 0
    if args.repo:
        _, failures = suite(args.repo.resolve(), set(args.case) if args.case else None, red_before=True)
        return 1 if failures else 0
    with tempfile.TemporaryDirectory(prefix='okna236-model-', dir=ROOT / 'tmp') as directory:
        source = Path(directory)
        install_model(ROOT, source)
        _, failures = suite(source, set(args.case) if args.case else None)
        if failures:
            return 1
        if args.stabs:
            equivalent = source / 'identity-equivalent'
            install_model(ROOT, equivalent, 'identity-equivalent')
            _, failed = suite(equivalent, {'push/split', 'push/split-tag', 'push/stale-tracking'})
            if failed:
                return 1
            for name, cases in MUTATIONS.items():
                target = source / name
                install_model(ROOT, target, name)
                controls = set(CONTROLS[name])
                _, control_failures = suite(target, controls)
                if control_failures:
                    print('ЛОЖНЫЙ_КРАСНЫЙ_КОНТРОЛЬ', name, control_failures)
                    return 1
                observed, failed = suite(target, set(cases))
                print('LINK', name, *cases, flush=True)
                if set(failed) != set(cases) or set(observed) != set(cases):
                    print('ЖИВАЯ_МУТАЦИЯ_ИЛИ_ЛОЖНЫЙ_КРАСНЫЙ', name, failed)
                    return 1
            print('МУТАЦИИ', len(MUTATIONS), 'ЖИВЫХ', 0)
    return 0


if __name__ == '__main__':
    try:
        (ROOT / 'tmp').mkdir(exist_ok=True)
        sys.exit(main())
    except (OSError, RuntimeError, subprocess.TimeoutExpired, ValueError) as error:
        print('НЕЧЕМ_ПРОВЕРИТЬ:', error, file=sys.stderr)
        sys.exit(2)
