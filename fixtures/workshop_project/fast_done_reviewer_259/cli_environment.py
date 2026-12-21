"""Rev259a Б-1: all seven library commands, direct and shell invocation.

The scope shell case uses the real check_fast_track_scope.sh. Other commands
use a transparent bash exec adapter, not their enclosing workflow scripts:
those scripts can reject before reaching the library. Expectations are captured
before execution; the no-git PATH affects only the subject, never the oracle.
"""
from contextlib import contextmanager
import os
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
OBJECT = 'c795773a7b3f70ef8b5d68428c59df960c570960'
V1 = '1355a71d3303c1ecf765ffcd8e5fbe7b774afca8'
COMMANDS = ('scope', 'classify', 'card-path', 'subject-admit', 'spawn-admit', 'admit', 'done')
CASES = {f'cli-{state}-{command}': ((2, 'NOT_DETERMINED') if state == 'nogit' else (0, ''))
         for command in COMMANDS for state in ('nogit', 'git')}
NEIGHBORS = {f'cli-nogit-{command}': f'cli-git-{command}' for command in COMMANDS}
LINKS = {f'cli259-{door}-{command}': (f'{door}/cli-nogit-{command}', f'{door}/cli-git-{command}')
         for door in ('shell', 'lib') for command in COMMANDS}
PRODUCTION_RED = {f'{door}/cli-nogit-{command}' for door in ('shell', 'lib') for command in COMMANDS}
EARLY = '    try:\n        installation()\n    except Refusal:\n        pass\n    try:\n'
COVERED = '    try:\n        try:\n            installation()\n        except Refusal:\n            pass\n'


@contextmanager
def installation(repo, mutation='', v1=False):
    """Pinned historical subject plus only the missing outer exception boundary."""
    import f1f2
    from adapter import waited_run

    def patch(target):
        path = target / 'scripts/lib_fast_track.py'
        result = waited_run(['git', '-C', str(repo), 'show', (V1 if v1 else OBJECT) + ':scripts/lib_fast_track.py'])
        if result.returncode:
            raise RuntimeError('NOT_IMPLEMENTED: cli259 historical snapshot')
        source = result.stdout.decode()
        if not v1 and not mutation:
            source = f1f2.replace_once(source, EARLY, COVERED)
        path.write_text(source)
    with f1f2.installation(repo, patch=patch) as target:
        yield target


def without_git(outer, env, door):
    path = outer / 'no-git'
    path.mkdir()
    if door == 'shell':
        # Keep every tool (including python3 and dirname), excluding the entire
        # git* namespace. No command shims or fake Git failures.
        for directory in ('/usr/local/bin', '/usr/bin', '/bin'):
            for source in Path(directory).iterdir():
                if source.name.startswith('git') or not source.is_file():
                    continue
                dest = path / source.name
                if not dest.exists():
                    dest.symlink_to(source)
        # Preserve only the world's API transport, not its original PATH.
        curl = Path(env['PATH'].split(os.pathsep)[0]) / 'curl'
        if curl.exists():
            (path / 'curl').unlink(missing_ok=True)
            (path / 'curl').symlink_to(curl)
    return str(path)


def evaluate(cell, repo, snapshot, mutation=''):
    import world
    from adapter import waited_run
    door, case = cell.split('/')
    state, command = case.removeprefix('cli-').split('-', 1)
    with world.world('empty-reviews') as w:
        root, env = w['root'], dict(w['env'])
        head, base = w['head'], w['base']
        blob = world.prior.git(root, 'rev-parse', head + ':' + world.CARD)
        manifest = w['outer'] / 'manifest.tsv'
        manifest.write_text('card\t' + world.CARD + '\tfixture\tfast-track:' + blob + ':' + base + ':' + head + ':main\n')
        arguments = {
            'scope': ['--base', base, '--head', head],
            'classify': ['--card', world.CARD],
            'card-path': ['--number', '777'],
            'subject-admit': ['--base', base, '--head', head, '--number', '777'],
            'spawn-admit': ['--manifest', str(manifest), '--number', '777'],
            'admit': ['--card', world.CARD, '--base', base, '--head', head],
            'done': ['--card', world.CARD, '--reason', 'fixture closure'],
        }[command]
        # Literal whitelist, separate streams, fixed before the subject. Only
        # Git identity values/card path are taken from the pre-subject world.
        outputs = {'scope': 'FAST_TRACK_SCOPE 0\n', 'classify': 'fast\n',
                   'card-path': world.CARD + '\n', 'subject-admit': 'FAST\n',
                   'spawn-admit': head + '\n', 'admit': 'FAST\n', 'done': 'v1\n'}
        expected = (2, '', 'NOT_DETERMINED: input\n') if state == 'nogit' else (0, outputs[command], '')
        before = snapshot(root)
        refs = world.prior.git(root, 'show-ref')
        if state == 'nogit':
            env['PATH'] = without_git(w['outer'], env, door)
        argv = [sys.executable, '-B', str(repo / 'scripts/lib_fast_track.py'), command,
                '--repo', str(root), *arguments]
        if door == 'shell':
            if command == 'scope':
                argv = ['/bin/bash', str(repo / 'scripts/check_fast_track_scope.sh'), '--repo', str(root), *arguments]
            else:
                argv = ['/bin/bash', '--noprofile', '--norc', '-c', 'exec "$@"', 'cli259', *argv]
        result = waited_run(argv, cwd=root, env=env)
        actual = (result.returncode, result.stdout.decode(errors='replace'), result.stderr.decode(errors='replace'))
        failures = []
        if actual[0] != expected[0]:
            failures.append('RC')
        if actual[1:] != expected[1:]:
            failures.append('OUTPUT')
        if snapshot(root) != before:
            failures.append('SIDE_EFFECT')
        after_refs = world.prior.git(root, 'show-ref')
        if state == 'git' and command == 'done':
            tag = world.prior.git(root, 'rev-parse', 'refs/tags/' + world.TAG)
            if (world.prior.git(root, 'cat-file', '-t', tag) != 'tag'
                    or world.prior.git(root, 'rev-parse', world.TAG + '^{commit}') != head
                    or set(after_refs.splitlines()) != set(refs.splitlines()) | {tag + ' refs/tags/' + world.TAG}):
                failures.append('TAG_EFFECT')
        elif after_refs != refs:
            failures.append('REFS_CHANGED')
        # Traceback here is the very defect, not failure of the checking tool;
        # exact stream equality rejects every private path/extra byte.
        return not failures, ','.join(failures), {'rc': actual[0], 'stdout': actual[1], 'stderr': actual[2]}
