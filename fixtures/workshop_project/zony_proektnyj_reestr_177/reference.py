#!/usr/bin/env python3
"""Reference inventory and explicit, non-CI historical evidence capture."""
import base64
import json
from pathlib import Path
import subprocess
import sys

sys.dont_write_bytecode = True
import build

PREFIXES = ('27d9ce14', '3b2bcac6', '49738b44', '20a1ebb0', 'b8444543', 'b3455bae', '91bd2fb0')


def capture(repo):
    rows = [line for line in build.base('registry/owner-overrides.tsv').splitlines(keepends=True)
            if line.split('\t')[0] == 'check_zones/process' and line.split('\t')[1][:8] in PREFIXES]
    objects = {}
    queries = []
    for prefix in PREFIXES:
        selected = [r.split('\t') for r in rows if r.split('\t')[1].startswith(prefix)]
        if not selected:
            raise RuntimeError('HISTORICAL_ROW_ABSENT: ' + prefix)
        sha = selected[0][1]
        path = selected[0][2].removesuffix('/*')
        if selected[0][2].endswith('/*'):
            path += '/fixture.txt'
        queries.append([sha, path])
        def git(*args):
            return subprocess.check_output(['git', '-C', str(repo), *args])
        commit = git('cat-file', 'commit', sha)
        tree_sha = commit.splitlines()[0].decode().split(' ')[1]
        profile_sha = git('rev-parse', sha + ':harness.project.json').decode().strip()
        for typ, oid in (('commit', sha), ('tree', tree_sha), ('blob', profile_sha)):
            raw = git('cat-file', typ, oid)
            objects[oid] = {'type': typ, 'sha': oid, 'data': base64.b64encode(raw).decode()}
        profile = json.loads(git('show', sha + ':harness.project.json'))
        if profile['repoId'] != 'Complior-agent':
            raise RuntimeError('HISTORICAL_REPO_ID')
    dest = build.HERE / 'historical.json'
    dest.write_text(json.dumps({'origin': 'R-0330 immutable historical profile evidence',
                                'rows': rows, 'queries': queries, 'objects': list(objects.values())}, indent=2) + '\n')
    print('HISTORICAL_SHAS', len(queries), 'ROWS', len(rows), 'OBJECTS', len(objects))


def context():
    root = build.ROOT
    own = {'architect': ['contracts/177-zones-proektnyj-reestr.md', 'fixtures/workshop_project/zony_proektnyj_reestr_177/'],
           'implementer': ['scripts/lib_owner.sh', 'scripts/check_zones.sh'],
           'orchestrator': ['registry/ci-steps.tsv', 'registry/ci-zamery.tsv', '.github/workflows/ci.yml'],
           'critic': ['verdicts/critic/'], 'adversary': ['verdicts/adversary/'], 'reviewer': ['verdicts/review/']}
    refs = subprocess.check_output(['git', '-C', str(root), 'for-each-ref', '--format=%(refname)', 'refs/tags/frozen/contracts/']).decode().splitlines()
    latest = {}
    for ref in refs:
        n, v = ref.split('/')[-2:]
        if n.isdigit() and v.isdigit() and (n not in latest or int(v) > latest[n][0]):
            latest[n] = int(v), ref
    if not latest:
        raise RuntimeError('FROZEN_EMPTY')
    result = set()
    count = 0
    for n, (_, ref) in sorted(latest.items()):
        commit = subprocess.check_output(['git', '-C', str(root), 'rev-parse', ref + '^{commit}']).decode().strip()
        paths = subprocess.check_output(['git', '-C', str(root), 'ls-tree', '-r', '--name-only', commit, '--', 'contracts']).decode().splitlines()
        paths = [p for p in paths if Path(p).name.startswith(n + '-') and p.endswith('.md')]
        if len(paths) != 1:
            raise RuntimeError('FROZEN_CONTRACT_PATH: ' + ref)
        subprocess.check_output(['git', '-C', str(root), 'show', ref + '^{commit}:' + paths[0]])
        count += 1
        if sys.argv[1:] != ['--context-missing'] and n in ('228', '996', '207', '217', '218', '031', '083', '992'):
            print('FROZEN', n, ref, commit, paths[0])
    program = 'set -euo pipefail; . "$1/scripts/lib_zones.sh"; LIB_ZONES_ROOT="$1"; zdir="$(zones_load "$1")"; cat "$zdir/zones_scoped"; __lib_zones_cleanup'
    rows = subprocess.check_output(['bash', '-c', program, 'context177', str(root)], cwd=root).decode().splitlines()
    if not rows:
        raise RuntimeError('ZONES_CENSUS_EMPTY')
    for row in rows:
        other, zone, n = row.split('\t')
        for author, targets in own.items():
            for target in targets:
                if other != author and n != '177' and (target == zone or zone.endswith('/') and target.startswith(zone) or target.endswith('/') and zone.startswith(target)):
                    result.add((author, target, n))
    for author, path, n in sorted(result):
        if sys.argv[1:] != ['--context-missing']:
            print(f'ПЕРЕСЕЧЕНИЕ {author}: {path} — {n} только источник исключений 177; прежние области, окна и чужие клетки сохранены.')
    print('FROZEN_CONTRACTS', count, 'INTERSECTIONS', len(result))
    declared = (root / 'contracts/177-zones-proektnyj-reestr.md').read_text().splitlines()
    for author, path, n in sorted(result):
        prefix = f'ПЕРЕСЕЧЕНИЕ {author}: {path} — {n} '
        if not any(line.startswith(prefix) for line in declared):
            print('MISSING', prefix)
    return sorted(result)


if __name__ == '__main__':
    if len(sys.argv) == 3 and sys.argv[1] == '--capture-history':
        capture(Path(sys.argv[2]))
    elif sys.argv[1:] in (['--context'], ['--context-missing']):
        context()
    else:
        raise SystemExit('usage: reference.py --context | --capture-history R')
