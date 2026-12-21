"""Disposable repositories with real merges; no GIT_DIR/GIT_WORK_TREE indirection."""
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'fast_done_reviewer_259'))
import world as previous
from adapter import commit_verdict, rehead, text, contextmanager

CARD, TAG, VERDICT = previous.CARD, previous.TAG, previous.VERDICT


@contextmanager
def world(case):
    p = previous.prior
    with p.world('done-green', attach_review=False) as w:
        root, g = w['root'], p.git
        w['git'] = g
        old_head, old_base = w['head'], w['base']
        test = g(root, 'show', old_head + ':test/integration.cjs') + '\n'
        g(root, 'checkout', '--detach', '-q', old_base)
        shared = ''.join('line %02d\n' % i for i in range(30))
        p.put(root, 'app/shared.txt', shared)
        p.put(root, 'app/remove.txt', 'remove on main\n')
        p.put(root, 'app/mode.sh', 'echo fixture\n')
        (root / 'app/blob.bin').write_bytes(b'\x00base\xff')
        common = p.commit(root, 'common base')
        p.put(root, 'app/ui.js', 'new\n')
        p.put(root, 'test/integration.cjs', test)
        p.put(root, 'app/shared.txt', shared.replace('line 25\n', 'reviewed 25\n'))
        obj = p.commit(root, 'reviewed code and test')
        rehead(w, old_head, obj)
        for path in w['api'].glob('*.json'):
            path.write_text(path.read_text().replace(old_base, common))
        author = 'Fixture' if case == 'self-carrier' else 'reviewer'
        declared = obj
        if case == 'nonancestor':
            g(root, 'checkout', '--detach', '-q', common)
            p.put(root, '.harness/verdicts/other.md', 'other\n')
            declared = p.commit(root, 'unrelated object')
            g(root, 'checkout', '--detach', '-q', obj)
        if case == 'missing-object':
            declared = 'f' * 40
        first = commit_verdict(w, VERDICT, text(declared), author)
        if case == 'late-fail':
            first = commit_verdict(w, VERDICT.replace('vyzov1', 'vyzov2'), text(obj, 'FAIL', 2))
        if case == 'code-before-merge':
            p.put(root, 'app/unreviewed.txt', 'before merge\n')
            first = p.commit(root, 'unreviewed before sync')
        if case == 'verdict-only':
            rehead(w, obj, first)
            (w['api'] / 'reviews.json').write_text('[]')
            yield w
            return
        g(root, 'checkout', '--detach', '-q', common)
        p.put(root, 'app/upstream.txt', 'main only\n')
        if case in ('sync-main-same-file', 'conflict-resolution'):
            old = 'line 25\n' if case == 'conflict-resolution' else 'line 03\n'
            p.put(root, 'app/shared.txt', shared.replace(old, 'main edit\n'))
        if case in ('sync-main-binary', 'evil-binary'):
            (root / 'app/blob.bin').write_bytes(b'\x00main\xfe')
        if case in ('sync-main-delete', 'evil-delete'):
            (root / 'app/remove.txt').unlink()
        if case in ('sync-main-mode', 'evil-mode'):
            (root / 'app/mode.sh').chmod(0o755)
        if case == 'sync-main-space':
            p.put(root, 'app/main space.txt', 'main spaced\n')
        main = p.commit(root, 'authoritative main base')
        second = main
        if case == 'foreign-parent':
            g(root, 'checkout', '--detach', '-q', common)
            p.put(root, 'app/foreign.txt', 'not main\n')
            second = p.commit(root, 'foreign branch')
        g(root, 'checkout', '--detach', '-q', first)
        if case == 'foreign-parent':
            g(root, '-c', 'user.name=Fixture', '-c', 'user.email=fixture@local',
              'merge', '--no-ff', '-qm', 'legitimate earlier sync', main)
            first = g(root, 'rev-parse', 'HEAD')
        result = p.call(['git', '-C', root, '-c', 'user.name=Fixture', '-c', 'user.email=fixture@local',
                         'merge', '--no-ff', '--no-commit', second])
        if result.returncode and case != 'conflict-resolution':
            raise RuntimeError('NOT_IMPLEMENTED: unexpected fixture merge conflict')
        if case == 'conflict-resolution':
            if result.returncode != 1:
                raise RuntimeError('NOT_IMPLEMENTED: fixture did not conflict')
            p.put(root, 'app/shared.txt', shared.replace('line 25\n', 'manual resolution\n'))
        if case == 'evil-merge':
            p.put(root, 'app/injected.txt', 'absent from both parents\n')
        if case == 'evil-main-drop':
            (root / 'app/upstream.txt').unlink()
        if case == 'evil-reviewed-drop':
            p.put(root, 'app/ui.js', 'old\n')
        if case == 'evil-mode':
            (root / 'app/mode.sh').chmod(0o644)
        if case == 'evil-binary':
            (root / 'app/blob.bin').write_bytes(b'\x00evil\xfe')
        if case == 'evil-delete':
            p.put(root, 'app/remove.txt', 'remove on main\n')
        g(root, 'add', '-A')
        who = 'reviewer' if case == 'reviewer-merge' else 'Fixture'
        g(root, '-c', 'user.name=' + who, '-c', 'user.email=' + who + '@local', 'commit', '-qm', 'sync main')
        tail = g(root, 'rev-parse', 'HEAD')
        if case in ('reversed-parents', 'octopus'):
            tree = g(root, 'rev-parse', tail + '^{tree}')
            parents = [second, first] if case == 'reversed-parents' else [first, second, common]
            args = ['-c', 'user.name=Fixture', '-c', 'user.email=fixture@local', 'commit-tree', tree]
            for parent in parents:
                args += ['-p', parent]
            tail = g(root, *args, '-m', 'wrong topology')
            g(root, 'checkout', '--detach', '-q', tail)
        if case == 'sync-main-twice':
            g(root, 'checkout', '--detach', '-q', main)
            p.put(root, 'app/main-later.txt', 'second sync\n')
            main = p.commit(root, 'later main')
            g(root, 'checkout', '--detach', '-q', tail)
            g(root, '-c', 'user.name=Fixture', '-c', 'user.email=fixture@local', 'merge', '--no-ff', '-qm', 'second sync', main)
            tail = g(root, 'rev-parse', 'HEAD')
        if case == 'code-after-merge':
            p.put(root, 'app/after.txt', 'unreviewed after sync\n')
            tail = p.commit(root, 'post sync code')
        if case == 'sync-main-after-note':
            tail = commit_verdict(w, '.harness/verdicts/other.md', 'accounting after sync\n')
        rehead(w, obj, tail)
        # B is the independently confirmed base.sha of the authoritative main PR.
        for path in w['api'].glob('*.json'):
            path.write_text(path.read_text().replace(common, main))
        w['base'] = main
        published = tail
        if case in ('foreign-parent', 'sync-main-ancestor'):
            # Keep H <= M without allowing the final M ancestry to certify a foreign Q.
            g(root, 'checkout', '--detach', '-q', tail)
            if case == 'foreign-parent':
                g(root, '-c', 'user.name=Fixture', '-c', 'user.email=fixture@local', 'merge', '--no-ff', '-qm', 'publish after main', main)
            else:
                p.put(root, 'app/main-future.txt', 'later publication\n')
                p.commit(root, 'main after accepted PR')
            published = g(root, 'rev-parse', 'HEAD')
            g(root, 'checkout', '--detach', '-q', tail)
        g(root, 'update-ref', 'refs/remotes/origin/main', published)
        (w['api'] / 'reviews.json').write_text('[]')
        yield w
