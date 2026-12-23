"""Adv268a's exact mutations of a pinned product in disposable Git clones."""
import json
from pathlib import Path
import tempfile
import subprocess

import worlds

# Historical production witness, not the current candidate or a moving ref.
PRODUCTION = 'f29961ae7241e0cb92d56c65a8a0407ff4629387'
PRODUCTION_FILES = ('scripts/lib_fast_track.py', 'scripts/zamok_predmeta.sh')

MUTATIONS = {
    'admit-on-merge': (
        'judge-admit-on-merge-not-head/alpha',
        (('    result = admit(trusted, card, base, head_sha)',
          '    result = admit(trusted, card, base, merge)'),)),
    'merge-policy-skip': (
        'judge-merge-policy-not-read/alpha',
        (('def scope(repo, base, head):', 'def scope(repo, base, head, omit_head=False):'),
         ("patterns = protected_paths(repo, b, 'base') + protected_paths(repo, h, 'head')",
          "patterns = protected_paths(repo, b, 'base') + ([] if omit_head else protected_paths(repo, h, 'head'))"),
         ('    scope(trusted, base, merge)\n', '    scope(trusted, base, merge, omit_head=True)\n'))),
}


def run(root, here, cells):
    failures = 0
    for name, (expected_red, replacements) in MUTATIONS.items():
        with tempfile.TemporaryDirectory(prefix='mutations268-', dir=root / 'tmp/j') as tmp:
            repo = Path(tmp) / 'repo'
            clone = worlds.run(['git', 'clone', '--local', '--no-hardlinks', '-q', root, repo])
            if clone.returncode:
                raise RuntimeError('NOT_IMPLEMENTED: MUTATION_CLONE')
            for relative in PRODUCTION_FILES:
                blob = worlds.run(['git', '-C', root, 'show', PRODUCTION + ':' + relative])
                if blob.returncode:
                    raise RuntimeError('NOT_IMPLEMENTED: MUTATION_SNAPSHOT ' + relative)
                (repo / relative).write_bytes(blob.stdout)
            path = repo / 'scripts/lib_fast_track.py'
            source = path.read_text()
            for old, new in replacements:
                if source.count(old) != 1:
                    raise RuntimeError('NOT_IMPLEMENTED: MUTATION_ANCHOR ' + name)
                source = source.replace(old, new)
            path.write_text(source)
            result = subprocess.run(['nice', '-n', '10', 'bash',
                                     here / 'red_fast_sudja_slitaya_268.sh', '--repo', repo],
                                    env=worlds.environment(), capture_output=True, timeout=1200)
            stdout, stderr = result.stdout.decode(), result.stderr.decode()
            print('MUTATION', name, 'SUBJECT_SUITE_RC', result.returncode, flush=True)
            print(stdout, end='', flush=True)
            print(stderr, end='', flush=True)
            red = [line.split()[1] for line in stdout.splitlines() if line.startswith('RED ')]
            green = [line.split()[1] for line in stdout.splitlines() if line.startswith('GREEN ')]
            ok = result.returncode == 1 and red == [expected_red] and set(green) == set(cells) - {expected_red}
            print('MUTATION_RESULT', json.dumps(dict(mutation=name, red=red,
                  honest_neighbors=all('merged-safe/' + v in green for v in ('alpha', 'beta')),
                  matched=ok)), flush=True)
            failures += not ok
    print('MUTATIONS', len(MUTATIONS), 'FAILURES', failures)
    return int(bool(failures))
