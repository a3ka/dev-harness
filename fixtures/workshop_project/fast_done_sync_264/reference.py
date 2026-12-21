"""Fixture-only extension of the frozen 259 review checker, using real Git replay."""
import os
from pathlib import Path
import tempfile
import subprocess
import inspect

# These mutations deliberately remove one obligation, not fixture-specific answers.
TREE_BLIND = {'trust-merge', 'ignore-main-loss', 'ignore-review-loss', 'ignore-mode',
              'ignore-binary', 'ignore-delete'}


def clean_chain(repo, base, obj, head, directory, git, refusal, allowed, mutation):
    def deny():
        raise refusal(1, 'FAST_TRACK_REVIEW tail')

    current, saw_merge = head, False
    while current != obj:
        parents = git(repo, 'show', '-s', '--format=%P', current).decode().split()
        if not parents:
            if mutation == 'any-object':
                return
            deny()
        if len(parents) == 1:
            paths = git(repo, 'diff', '--no-renames', '--name-only', '-z', parents[0], current).split(b'\0')
            if any(not allowed(repo, p.decode(), parents[0], current, directory, git, '') for p in paths if p):
                if mutation not in ('allow-pre-code', 'allow-post-code'):
                    deny()
        else:
            saw_merge = True
            if len(parents) != 2 and mutation != 'any-arity':
                deny()
            first, second = parents[:2]
            ancestors = git(repo, 'rev-list', base).decode().splitlines()
            if second not in ancestors and mutation not in ('any-parent', 'any-order'):
                deny()
            if mutation == 'any-order' and first in ancestors:
                first, second = second, first
            if git(repo, 'show', '-s', '--format=%an', current).decode().strip() == 'reviewer' and mutation != 'ignore-merge-author':
                deny()
            # Replay has its own .git and object database. The product is read-only.
            with tempfile.TemporaryDirectory(prefix='replay264-') as scratch:
                env = {k: v for k, v in os.environ.items() if not k.startswith('GIT_')}
                env.update(GIT_CONFIG_GLOBAL='/dev/null', GIT_CONFIG_SYSTEM='/dev/null')
                init = subprocess.run(['git', 'init', '--bare', '-q', scratch], env=env, capture_output=True)
                if init.returncode:
                    raise refusal(2, 'NOT_DETERMINED: git')
                objects = git(repo, 'rev-parse', '--git-path', 'objects').decode().strip()
                objects = (Path(repo) / objects).resolve()
                (Path(scratch) / 'objects/info/alternates').write_text(str(objects) + '\n')
                result = subprocess.run(['git', '-C', scratch, '-c', 'core.hooksPath=/dev/null',
                                         'merge-tree', '--write-tree', first, second], env=env, capture_output=True)
                if result.returncode not in (0, 1):
                    raise refusal(2, 'NOT_DETERMINED: git')
                if result.returncode == 1 and mutation != 'allow-resolution':
                    deny()
                expected = result.stdout.split(b'\n', 1)[0].decode()
                actual = git(repo, 'rev-parse', current + '^{tree}').decode().strip()
                if expected != actual and mutation not in TREE_BLIND | {'allow-resolution'}:
                    deny()
            parents = [first, second]
        current = parents[0]
    if not saw_merge:
        deny()


def install(reference, mutation=''):
    original = reference.check
    if mutation == 'ignore-decision':
        source = inspect.getsource(original)
        predicate = "if mutation != 'exists-only' and text.split('\\n')[0] != 'accept':"
        if source.count(predicate) != 1:
            raise RuntimeError('NOT_IMPLEMENTED: decision mutation no longer matches')
        namespace = dict(original.__globals__)
        exec(compile(source.replace(predicate, 'if False:'), '<decision-mutant264>', 'exec'), namespace)
        original = namespace['check']

    def check(repo, base, head, number, git, refusal, ignored='', carrier_ref=None, reviewer_ref=None, merge=None):
        selected = {}
        def observed_git(root, *args):
            if args[:2] == ('cat-file', '-e') and args[2].endswith('^{commit}'):
                selected['obj'] = args[2][:-9]
            result = git(root, *args)
            if args[:3] == ('log', '-1', '--format=%H'):
                selected['carrier'] = result.decode().strip()
            if args[:3] == ('show', '-s', '--format=%an'):
                if mutation == 'ignore-carrier-author' and args[3] == selected.get('carrier'):
                    return b'reviewer\n'
                if mutation == 'ignore-merge-author' and len(git(root, 'show', '-s', '--format=%P', args[3]).split()) > 1:
                    return b'Fixture\n'
            return result
        old_mutation = 'stale-review' if mutation == 'any-object' else ''
        was_tail = False
        try:
            original(repo, base, head, number, observed_git, refusal, old_mutation,
                     carrier_ref, reviewer_ref, merge)
        except refusal as error:
            if mutation == 'swallow-unknown' and error.rc == 2:
                return
            if error.reason != 'FAST_TRACK_REVIEW tail' or carrier_ref:
                raise
            was_tail = True
        if carrier_ref or mutation == 'any-object':
            return
        obj = selected['obj']
        merges = observed_git(repo, 'rev-list', '--first-parent', '--min-parents=2', obj + '..' + head)
        if not was_tail and not merges.strip():
            return
        if mutation == 'reject-sync':
            raise refusal(1, 'FAST_TRACK_REVIEW tail')
        profile = __import__('json').loads(observed_git(repo, 'show', head + ':harness.project.json'))
        directory = profile['workflowPaths']['verdicts'].rstrip('/')
        clean_chain(repo, base, obj, head, directory, observed_git, refusal, reference.allowed_path, mutation)
        # A merge may erase every main-only path and masquerade as verdict-only.
        # Replay is mandatory even when the previous final-diff predicate passed.
        if was_tail:
            original(repo, base, head, number, observed_git, refusal, 'any-tail',
                     carrier_ref, reviewer_ref, merge)

    reference.check = check
