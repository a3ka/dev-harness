#!/usr/bin/env python3
"""236: снимок прочитанных frozen-зон; без записи контрактов и без live-ретросуда."""
import argparse
import json
from pathlib import Path
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CONTRACT = 'contracts/236-okna-istorii.md'
OWN = [('architect', CONTRACT), ('architect', 'fixtures/workshop_project/okna_istorii_236/'),
       *[('implementer', p) for p in ('.githooks/pre-push', 'scripts/land_agent.sh',
         'scripts/check_consumers.sh', 'scripts/check_charter.sh', 'scripts/lib_zones.sh',
         'scripts/check_zones.sh', 'scripts/done_contract.sh')],
       *[('orchestrator', p) for p in ('registry/ci-steps.tsv', 'registry/ci-zamery.tsv', '.github/workflows/ci.yml')]]


def git(*args):
    p = subprocess.run(['git', '-C', str(ROOT), *args], capture_output=True, check=True)
    return p.stdout.decode().strip()


def census():
    latest = {}
    for ref in git('for-each-ref', '--format=%(refname:short)', 'refs/tags/frozen/contracts/').splitlines():
        match = re.fullmatch(r'frozen/contracts/([0-9]{3})/([1-9][0-9]*)', ref)
        if match:
            n, v = match.groups()
            if n != '236' and (n not in latest or int(v) > latest[n][0]):
                latest[n] = int(v), ref
    declarations, sources = set(), []
    for n, (_, ref) in sorted(latest.items()):
        paths = [p for p in git('ls-tree', '-r', '--name-only', ref, '--', 'contracts/').splitlines()
                 if re.fullmatch('contracts/' + n + r'-[^/]+\.md', p)]
        if len(paths) != 1:
            raise RuntimeError('AMBIGUOUS_FROZEN ' + ref)
        text = git('show', ref + '^{commit}:' + paths[0])
        lines = [line for line in text.splitlines() if line.startswith('ЗОНА ')]
        relevant = []
        for line in lines:
            match = re.fullmatch(r'ЗОНА ([^:]+): (.+)', line)
            if not match:
                continue
            author, old_paths = match.groups()
            for old in old_paths.split():
                for own_author, path in OWN:
                    overlaps = old == path or (old.endswith('/') and path.startswith(old)) or (path.endswith('/') and old.startswith(path))
                    if overlaps:
                        relevant.append(line)
                        # Все семь production-путей; для CI/семьи — чужой автор, как precision.
                        if author != own_author or own_author == 'implementer':
                            declarations.add(f'ПЕРЕСЕЧЕНИЕ {own_author}: {path} — {n} окно 236; прочие гарантии сохранены')
        if relevant:
            sources.append({'ref': ref, 'tagObject': git('rev-parse', ref),
                            'commit': git('rev-parse', ref + '^{commit}'), 'path': paths[0],
                            'zoneLines': sorted(set(relevant)),
                            'blob': git('rev-parse', ref + ':' + paths[0])})
    if not sources or not declarations:
        raise RuntimeError('EMPTY_CENSUS')
    return {'base': git('rev-parse', 'HEAD'), 'own': OWN,
            'sources': sources, 'declarations': sorted(declarations)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--snapshot', action='store_true')
    parser.add_argument('--print', action='store_true')
    parser.add_argument('--live', action='store_true')
    args = parser.parse_args()
    if args.snapshot:
        snapshot = census()
        (HERE / 'source.json').write_text(json.dumps(snapshot, ensure_ascii=False, indent=2) + '\n')
    snapshot = json.loads((HERE / 'source.json').read_text())
    # Объекты основания читаются адресно: новые будущие теги не подменяют эту выборку.
    for source in snapshot['sources']:
        blob = git('rev-parse', source['tagObject'] + ':' + source['path'])
        if blob != source['blob']:
            raise RuntimeError('SNAPSHOT_OBJECT_MISMATCH')
        text = git('show', source['tagObject'] + ':' + source['path'])
        if not all(line in text.splitlines() for line in source['zoneLines']):
            raise RuntimeError('SNAPSHOT_ZONE_MISMATCH')
    declared = set(line for line in (ROOT / CONTRACT).read_text().splitlines() if line.startswith('ПЕРЕСЕЧЕНИЕ '))
    expected = set((census() if args.live else snapshot)['declarations'])
    if args.print:
        print('\n'.join(snapshot['declarations']))
        for source in snapshot['sources']:
            print('ИСТОЧНИК', source['ref'], source['tagObject'], source['path'])
            print('\n'.join(source['zoneLines']))
    print('ИСТОЧНИКИ', len(snapshot['sources']), 'ДЕКЛАРАЦИИ', len(snapshot['declarations']))
    if not args.snapshot and not expected.issubset(declared):
        print('НЕТ_ПЕРЕСЕЧЕНИЙ', '\n'.join(sorted(expected - declared)))
        return 1
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, ValueError, RuntimeError, subprocess.CalledProcessError) as error:
        print('НЕЧЕМ_ПРОВЕРИТЬ_CENSUS:', error, file=sys.stderr)
        sys.exit(2)
