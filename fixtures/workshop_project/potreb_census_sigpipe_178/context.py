#!/usr/bin/env python3
"""Frozen-zone census; same snapshot convention as okna_istorii_236/context.py."""
import json
from pathlib import Path
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CONTRACT = 'contracts/178-sigpipe-check-consumers.md'
OWN = [('architect', CONTRACT), ('architect', 'fixtures/workshop_project/potreb_census_sigpipe_178/'),
       ('implementer', 'scripts/check_consumers.sh'),
       ('implementer', 'fixtures/workshop_project/potreb_census_sigpipe_178/'),
       *[('orchestrator', p) for p in ('registry/ci-steps.tsv', 'registry/ci-zamery.tsv', '.github/workflows/ci.yml')]]


def git(*args):
    return subprocess.check_output(['git', *args], cwd=ROOT, text=True).strip()


def census():
    latest = {}
    for ref in git('for-each-ref', '--format=%(refname:short)', 'refs/tags/frozen/contracts/').splitlines():
        match = re.fullmatch(r'frozen/contracts/([0-9]{3})/([1-9][0-9]*)', ref)
        if match:
            n, v = match.groups()
            if n != '178' and (n not in latest or int(v) > latest[n][0]):
                latest[n] = int(v), ref
    declarations, sources = set(), []
    for n, (_, ref) in sorted(latest.items()):
        paths = [p for p in git('ls-tree', '-r', '--name-only', ref, '--', 'contracts/').splitlines()
                 if re.fullmatch('contracts/' + n + r'-[^/]+\.md', p)]
        if len(paths) != 1:
            raise RuntimeError('AMBIGUOUS_FROZEN ' + ref)
        text = git('show', ref + '^{commit}:' + paths[0])
        relevant = []
        for line in text.splitlines():
            match = re.fullmatch(r'ЗОНА ([^:]+): (.+)', line)
            if not match:
                continue
            author, old_paths = match.groups()
            for old in old_paths.split():
                for own_author, path in OWN:
                    if old == path or (old.endswith('/') and path.startswith(old)) or (path.endswith('/') and old.startswith(path)):
                        relevant.append(line)
                        if author != own_author or path == 'scripts/check_consumers.sh':
                            declarations.add(f'ПЕРЕСЕЧЕНИЕ {own_author}: {path} — {n} только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены')
        if relevant:
            sources.append(dict(ref=ref, tagObject=git('rev-parse', ref), commit=git('rev-parse', ref + '^{commit}'),
                                path=paths[0], blob=git('rev-parse', ref + ':' + paths[0]), zoneLines=sorted(set(relevant))))
    if not sources or not declarations:
        raise RuntimeError('EMPTY_CENSUS')
    return dict(base=git('rev-parse', 'HEAD'), own=OWN, sources=sources, declarations=sorted(declarations))


def main():
    if '--snapshot' in sys.argv:
        (HERE / 'source.json').write_text(json.dumps(census(), ensure_ascii=False, indent=2) + '\n')
    snapshot = json.loads((HERE / 'source.json').read_text())
    for source in snapshot['sources']:
        if git('rev-parse', source['tagObject'] + ':' + source['path']) != source['blob']:
            raise RuntimeError('SNAPSHOT_OBJECT_MISMATCH')
        text = git('show', source['tagObject'] + ':' + source['path'])
        if not set(source['zoneLines']).issubset(text.splitlines()):
            raise RuntimeError('SNAPSHOT_ZONE_MISMATCH')
    expected = set((census() if '--live' in sys.argv else snapshot)['declarations'])
    if '--print' in sys.argv:
        print('\n'.join(sorted(expected)))
    if '--snapshot' not in sys.argv:
        declared = set(line for line in (ROOT / CONTRACT).read_text().splitlines() if line.startswith('ПЕРЕСЕЧЕНИЕ '))
        if not expected.issubset(declared):
            print('MISSING', '\n'.join(sorted(expected - declared)))
            return 1
    print('ИСТОЧНИКИ', len(snapshot['sources']), 'ДЕКЛАРАЦИИ', len(expected))
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as error:
        print('INFRASTRUCTURE:', error, file=sys.stderr)
        sys.exit(2)
