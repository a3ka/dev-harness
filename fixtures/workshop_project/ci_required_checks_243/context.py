#!/usr/bin/env python3
"""243: one-time live census; permanent verification uses pinned objects only."""
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BASE = '93a6a3d47584daa0562fba04724525761d4e14e2'
CONTRACT = 'contracts/243-sh5a-ci-required-checks.md'
ZONES = {
    'architect': (CONTRACT, 'fixtures/workshop_project/ci_required_checks_243/'),
    'implementer': ('scripts/check_ci_gate.sh', 'scripts/profile_resolver.sh',
                    'harness.project.json', 'fixtures/ci_b_087/_toy.sh',
                    'fixtures/ci_b_087/_orakul.py', 'fixtures/check_ci_gate/_repo.sh'),
    'orchestrator': ('registry/ci-steps.tsv', 'registry/ci-zamery.tsv', '.github/workflows/ci.yml'),
}
REQUIRED = {'054', '071', '087', '098', '122', '184', '226', '227', '229', '996'}


def git(*args):
    p = subprocess.run(['git', '-C', str(ROOT), *args], capture_output=True, check=True)
    return p.stdout


def overlaps(a, b):
    return a == b or a.endswith('/') and b.startswith(a) or b.endswith('/') and a.startswith(b)


def render(rows):
    result = set()
    for row in rows:
        for line in row['zones']:
            match = re.fullmatch(r'ЗОНА ([^: ]+):\s*(.*)', line)
            if match:
                for role, paths in ZONES.items():
                    for ours in paths:
                        if any(overlaps(ours, theirs) for theirs in match[2].split()):
                            result.add(f'ПЕРЕСЕЧЕНИЕ {role}: {ours} — {row["number"]} ci243 (§Совместимость)')
    return '\n'.join(sorted(result)) + '\n'


def snapshot():
    refs = {}
    for ref in git('tag', '--list', 'frozen/contracts/*').decode().splitlines():
        match = re.fullmatch(r'frozen/contracts/([0-9]{3})/([1-9][0-9]*)', ref)
        if match and (match[1] not in refs or int(match[2]) > refs[match[1]][0]):
            refs[match[1]] = int(match[2]), ref
    if not REQUIRED.issubset(refs):
        raise RuntimeError('FROZEN_MISSING ' + repr(REQUIRED - refs.keys()))
    rows = []
    for number, (_, ref) in sorted(refs.items()):
        commit = git('rev-parse', ref + '^{commit}').decode().strip()
        paths = [p for p in git('ls-tree', '-r', '--name-only', commit, '--', 'contracts').decode().splitlines()
                 if re.fullmatch('contracts/' + number + r'-[^/]+\.md', p)]
        if len(paths) != 1:
            if number in REQUIRED:
                raise RuntimeError('FROZEN_PATH ' + ref)
            continue
        data = git('show', commit + ':' + paths[0])
        row = dict(number=number, ref=ref, commit=commit, path=paths[0],
                   sha256=hashlib.sha256(data).hexdigest(),
                   blob=git('rev-parse', commit + ':' + paths[0]).decode().strip(),
                   zones=[s for s in data.decode().splitlines() if s.startswith('ЗОНА ')])
        if number in REQUIRED or render([row]).strip():
            rows.append(row)
    hits = git('grep', '-n', 'legkij', BASE, '--', 'scripts', 'fixtures', 'contracts').decode()
    consumers = sorted({line.split(':', 2)[1] for line in hits.splitlines()})
    census = dict(base=BASE, sources=rows, legkij_hits=hits, legkij_consumers=consumers,
                  wip=git('for-each-ref', '--format=%(refname) %(objectname)', 'refs/heads/wip/243', 'refs/remotes/origin/wip/243').decode())
    (HERE / 'source.json').write_text(json.dumps(census, ensure_ascii=False, indent=2) + '\n')
    (HERE / 'intersections.txt').write_text(render(rows))
    print('FROZEN_SOURCES', len(rows), 'INTERSECTIONS', len(render(rows).splitlines()), 'LEGKIJ_FILES', len(consumers))


def verify(write=False):
    data = json.loads((HERE / 'source.json').read_text())
    rows = data['sources']
    if not rows or not REQUIRED.issubset({r['number'] for r in rows}):
        raise RuntimeError('EMPTY_CENSUS')
    for row in rows:
        raw = git('show', row['commit'] + ':' + row['path'])
        if hashlib.sha256(raw).hexdigest() != row['sha256']:
            raise RuntimeError('SNAPSHOT_CHANGED ' + row['path'])
        if git('rev-parse', row['commit'] + ':' + row['path']).decode().strip() != row['blob']:
            raise RuntimeError('BLOB_CHANGED')
        if row['zones'] != [s for s in raw.decode().splitlines() if s.startswith('ЗОНА ')]:
            raise RuntimeError('ZONE_CHANGED')
    expected = render(rows)
    path = ROOT / CONTRACT
    text = path.read_text()
    if write:
        start = text.index('## Пересечения\n') + len('## Пересечения\n')
        end = text.index('\n## ', start)
        text = text[:start] + '\n' + expected + text[end:]
        path.write_text(text)
    actual = ''.join(s + '\n' for s in text.splitlines() if s.startswith('ПЕРЕСЕЧЕНИЕ '))
    if actual != expected or (HERE / 'intersections.txt').read_text() != expected:
        raise RuntimeError('INTERSECTION_CANON')
    print('FROZEN_SOURCES', len(rows), 'INTERSECTIONS', len(expected.splitlines()), 'LEGKIJ_FILES', len(data['legkij_consumers']))


if __name__ == '__main__':
    try:
        if sys.argv[1:] == ['--snapshot']:
            snapshot()
        else:
            verify(sys.argv[1:] == ['--write'])
    except (OSError, ValueError, KeyError, RuntimeError, subprocess.SubprocessError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        sys.exit(2)
