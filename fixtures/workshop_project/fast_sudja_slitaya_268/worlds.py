"""Private Git DAGs: real --no-ff merges, independently published origin/main."""
from contextlib import contextmanager
import json
import os
from pathlib import Path
import subprocess
import tempfile

CARD = '.harness/contracts/761-launch.md'
NUMBER = '761'


def environment():
    env = {k: v for k, v in os.environ.items()
           if not k.startswith(('GIT_', 'HARNESS_', 'XDG_'))}
    env.update(GIT_CONFIG_GLOBAL='/dev/null', GIT_CONFIG_SYSTEM='/dev/null',
               GIT_AUTHOR_NAME='Fixture', GIT_AUTHOR_EMAIL='fixture@local',
               GIT_COMMITTER_NAME='Fixture', GIT_COMMITTER_EMAIL='fixture@local',
               PYTHONDONTWRITEBYTECODE='1')
    return env


def run(argv, env=None):
    return subprocess.run(list(map(str, argv)), env=env or environment(),
                          capture_output=True, timeout=90)


def git(root, *args):
    p = run(['git', '-C', root, *args])
    if p.returncode:
        raise RuntimeError('GIT_WORLD: ' + p.stderr.decode(errors='replace'))
    return p.stdout.decode().strip()


def put(root, path, text):
    p = root / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text)


def commit(root, message):
    git(root, 'add', '-A')
    git(root, 'commit', '-qm', message, '--allow-empty')
    return git(root, 'rev-parse', 'HEAD')


def merge(root, branch, message='publish merge'):
    git(root, 'merge', '--no-ff', '--no-edit', '-m', message, branch)
    return git(root, 'rev-parse', 'HEAD')


@contextmanager
def world(case, variant):
    with tempfile.TemporaryDirectory(prefix='fast268-', dir=os.environ['TMPDIR']) as tmp:
        outer = Path(tmp)
        root = outer / 'authority'
        root.mkdir()
        git(root, 'init', '-q', '-b', 'main')
        git(root, 'config', 'commit.gpgsign', 'false')
        git(root, 'remote', 'add', 'origin', 'https://github.com/fixture/Complior-mob.git')
        profile = {'schemaVersion': 1, 'repoId': 'Complior-mob', 'language': 'typescript',
                   'projectLayer': {'version': '1', 'profilePath': '.harness/project-layer.json'},
                   'workflowPaths': {x: '.harness/' + x for x in
                                     ('contracts', 'verdicts', 'registry', 'fixtures', 'state')},
                   'commands': dict.fromkeys(('test', 'build', 'lint', 'typecheck'), 'true'),
                   'git': {'canonicalRemote': 'https://github.com/fixture/Complior-mob.git'},
                   'ci': {'workflow': '.github/workflows/test.yml'},
                   'protectedPaths': ['secure/**']}
        put(root, 'harness.project.json', json.dumps(profile))
        put(root, '.harness/project-layer.json', json.dumps({'schemaVersion': 1, 'version': '1',
            'projectId': 'toy', 'workspaceId': 'toy', 'defaults': {}}))
        put(root, '.harness/registry/contracts.tsv', '')
        put(root, '.harness/registry/pauzy.tsv', '')
        put(root, '.github/workflows/test.yml',
            'name: test\non: push\njobs:\n  integration:\n    runs-on: ubuntu-latest\n'
            '    steps:\n      - run: node test/integration.cjs\n')
        put(root, CARD, '\n'.join(['# Fast 761', 'КЛАСС РИСКА: быстрый',
            'ЦЕЛЬ: visible integration result', 'КОД: app/ui.js',
            'ТЕСТ: integration node test/integration.cjs', 'SCOPE: pending recheck', '',
            '## Предмет', 'Visible screen.', 'Real transport.', '## Проверка',
            'Real result.', 'Independent reviewer.', 'Same HEAD.', 'One PR.',
            'One integration test.', 'No freeze.', 'One closure.']) + '\n')
        put(root, 'app/ui.js', 'base\n')
        put(root, 'secure/key.js', 'base\n')
        b = commit(root, 'base ' + variant)
        git(root, 'tag', '-a', 'id/CONTRACT/761', '-m', 'fixture mint')
        minted = git(root, 'rev-parse', 'id/CONTRACT/761')
        put(root, '.harness/registry/contracts.tsv', '761 → ' + minted + '\n')
        b = commit(root, 'mint manifest ' + variant)
        branch = 'wip/761/' + ('author' if variant == 'alpha' else 'renamed-author')
        git(root, 'switch', '-qc', branch)
        protected = case in ('protected-head', 'poison-author-base', 'poison-card-base',
                             'poison-worker-origin', 'unmerged-protected', 'scope-protected',
                             'judge-admit-on-merge-not-head', 'judge-ff-later-merge-protected',
                             'judge-ff-later-merge-y-from-b')
        if case == 'safe-symlink':
            (root / 'app/link').symlink_to('ui.js')
        elif case == 'safe-gitlink':
            git(root, 'update-index', '--add', '--cacheinfo', '160000,' + b + ',app/submodule')
        elif case == 'policy-removal':
            profile['protectedPaths'] = ['unrelated/**']
            put(root, 'harness.project.json', json.dumps(profile))
            put(root, 'secure/key.js', 'candidate\n')
        elif case == 'builtin':
            put(root, 'AGENTS.md', 'candidate\n')
        elif case == 'case-sensitive':
            put(root, 'Secure/key.js', 'candidate\n')
        elif case not in ('empty-merged', 'scope-empty'):
            put(root, 'secure/key.js' if protected else 'app/ui.js', 'candidate ' + variant + '\n')
        if case == 'poison-card-base':
            put(root, CARD, (root / CARD).read_text().replace('SCOPE: pending recheck',
                                                           'SCOPE: HEAD..HEAD'))
        if case == 'safe-gitlink':
            git(root, 'commit', '-qm', 'candidate gitlink')
            h = git(root, 'rev-parse', 'HEAD')
        else:
            h = commit(root, 'candidate ' + variant)
        second = h
        if case == 'merged-ancestor-second':
            put(root, 'app/second.js', 'second parent tip\n')
            second = commit(root, 'author followup')
        git(root, 'switch', '-q', 'main')
        main = b
        if case in ('base-not-ancestor', 'rebase', 'unreachable'):
            put(root, 'app/main.js', 'main advance\n')
            main = commit(root, 'advance before merge')
        m = ''
        if case.startswith('unmerged-') or case in ('unreachable', 'scope-safe', 'scope-empty', 'scope-protected'):
            tip = main
        elif case == 'rebase':
            git(root, 'cherry-pick', h)
            tip = git(root, 'rev-parse', 'HEAD')
        elif case == 'ff':
            git(root, 'merge', '--ff-only', h)
            tip = h
        elif case in ('judge-ff-later-merge-protected', 'judge-ff-later-merge-safe',
                      'judge-ff-later-merge-y-from-b'):
            # H is already on main; the subsequent PR must not certify its admission.
            git(root, 'merge', '--ff-only', h)
            fork = b if case == 'judge-ff-later-merge-y-from-b' else h
            other = 'wip/999/' + variant
            git(root, 'switch', '-qc', other, fork)
            put(root, 'app/other.js', 'later PR ' + variant + '\n')
            commit(root, 'later PR ' + variant)
            git(root, 'switch', '-q', 'main')
            m = merge(root, other, 'merge later PR')
            tip = m
        elif case == 'octopus':
            git(root, 'switch', '-qc', 'extra', b)
            put(root, 'app/extra.js', 'extra\n')
            extra = commit(root, 'extra parent')
            git(root, 'switch', '-q', 'main')
            git(root, 'merge', '--no-ff', '--no-edit', '-m', 'octopus', h, extra)
            tip = git(root, 'rev-parse', 'HEAD')
        elif case == 'off-mainline':
            git(root, 'switch', '-qc', 'side', b)
            merge(root, h, 'nested merge')
            side = git(root, 'rev-parse', 'HEAD')
            git(root, 'switch', '-q', 'main')
            put(root, 'app/main.js', 'main\n')
            commit(root, 'main line')
            tip = merge(root, side, 'outer merge')
        else:
            if case in ('evil-merge', 'evil-policy'):
                git(root, 'merge', '--no-ff', '--no-commit', h)
                if case == 'evil-merge':
                    put(root, 'secure/key.js', 'injected at merge\n')
                else:
                    profile['protectedPaths'] = ['unrelated/**']
                    put(root, 'harness.project.json', json.dumps(profile))
                m = commit(root, 'evil merge')
            else:
                m = merge(root, second)
            if case in ('judge-admit-on-merge-not-head', 'judge-merge-policy-not-read'):
                if case == 'judge-admit-on-merge-not-head':
                    # Preserve H's protected change, but undo it only in M.
                    original = run(['git', '-C', root, 'show', b + ':secure/key.js'])
                    if original.returncode:
                        raise RuntimeError('GIT_WORLD: base protected file')
                    (root / 'secure/key.js').write_bytes(original.stdout)
                else:
                    # B/H policies stay valid; only M is unreadable.
                    put(root, 'harness.project.json', '{broken')
                git(root, 'add', '-A')
                git(root, 'commit', '--amend', '-qm', 'addressed merge ' + variant)
                m = git(root, 'rev-parse', 'HEAD')
            tip = m
            if case == 'ambiguous':
                git(root, 'switch', '-qc', 'again', h)
                put(root, 'app/again.js', 'again\n')
                q = commit(root, 'second candidate')
                git(root, 'switch', '-q', 'main')
                tip = merge(root, q, 'merge again')
            if case == 'merged-later-main':
                put(root, 'app/later.js', 'later main only\n')
                tip = commit(root, 'main after merge')
        # Publication is an explicit ref in this independent .git, never installation refs.
        git(root, 'update-ref', 'refs/remotes/origin/main', tip)
        if case == 'future-tags':
            git(root, 'tag', 'frozen/contracts/268/99', tip)
            git(root, 'tag', 'frozen/contracts/999/99', tip)
        candidate = outer / 'candidate'
        result = run(['git', 'clone', '--local', '--no-hardlinks', '-q', root, candidate])
        if result.returncode:
            raise RuntimeError('CLONE_WORLD')
        git(candidate, 'remote', 'set-url', 'origin', 'https://github.com/fixture/Complior-mob.git')
        git(candidate, 'update-ref', 'refs/remotes/origin/main', tip)
        git(candidate, 'switch', '-q', '--detach', h)
        if case == 'poison-worker-origin':
            git(candidate, 'update-ref', 'refs/remotes/origin/main', h)
        if case == 'poison-author-base':
            git(candidate, 'update-ref', 'refs/heads/author-base', h)
        chosen = tip if case == 'gc-fallback' else h
        object_id = b if case == 'object-mismatch' else h
        yield dict(root=root, candidate=candidate, outer=outer, base=b, head=chosen,
                   object=object_id, tip=tip, merge=m, branch=branch, case=case, variant=variant)
