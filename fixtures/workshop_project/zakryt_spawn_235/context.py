#!/usr/bin/env python3
"""Pinned snapshot census of highest frozen contracts; later freezes are checked forward."""
import argparse
import fnmatch
import hashlib
import json
import re
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
ZONES = {
    'architect': ['contracts/235-zakryt-spawn.md', 'fixtures/workshop_project/zakryt_spawn_235/'],
    'implementer': ['scripts/check_closed_subject.sh', 'scripts/lib_closed_subject.sh',
                    'scripts/zamok_predmeta.sh', 'scripts/make_task.sh', 'scripts/spawn_agent.sh',
                    'scripts/pre_judge.sh', 'scripts/connect_project.sh', '.omp/extensions/spawn-guard.ts'],
    'critic': ['verdicts/critic/'], 'adversary': ['verdicts/adversary/'],
    'reviewer': ['verdicts/review/'], 'arbiter': ['verdicts/arbitration/'],
    'orchestrator': ['registry/ci-steps.tsv', 'registry/ci-zamery.tsv', '.github/workflows/ci.yml'],
}
# Verdict directories are shared append-only channels, not foreign files.
JUDGES = ('critic', 'adversary', 'reviewer', 'arbiter')


def g(*args):
    return subprocess.check_output(['git', '-C', str(ROOT), *args], text=True)


def overlaps(a, b):
    a, b = a.rstrip('/'), b.rstrip('/')
    return (a == b or a.startswith(b + '/') or b.startswith(a + '/') or
            fnmatch.fnmatchcase(a, b) or fnmatch.fnmatchcase(b, a))


def zone_rows(text):
    """Existing census grammar: literal author up to the first colon, whitespace path list."""
    for line in text.splitlines():
        if not line.startswith('ЗОНА '):
            continue
        role, delimiter, body = line[len('ЗОНА '):].partition(':')
        if not delimiter or not role.strip() or '\t' in role:
            raise ValueError('INVALID_ZONE_AUTHOR ' + line)
        for path in body.split():
            yield role, path, line


def census(tags=None):
    latest = {}
    for tag in (g('tag', '-l', 'frozen/contracts/*/*').splitlines() if tags is None else tags):
        _, _, n, v = tag.split('/')
        if v.isdigit() and int(v) > int(latest.get(n, ('', '0'))[1]): latest[n] = (tag, v)
    records, intersections = [], set()
    for n, (tag, _) in sorted(latest.items()):
        commit = g('rev-parse', tag + '^{commit}').strip()
        paths = [p for p in g('ls-tree', '-r', '--name-only', commit, '--', 'contracts/').splitlines()
                 if Path(p).name.startswith(n + '-') and p.endswith('.md')]
        for p in paths:
            text = g('show', tag + '^{commit}:' + p)
            matched = []
            for _, old, line in zone_rows(text):
                for role, news in ZONES.items():
                    # Verdict directories are shared append-only channels, not foreign files.
                    if role in JUDGES: continue
                    for new in news:
                        if overlaps(new, old):
                            intersections.add((role, new, n))
                            matched.append(line)
            if matched or n == '018':
                clauses = [{'line': i, 'text': line} for i, line in enumerate(text.splitlines(), 1)
                           if re.search(r'И-15|arbiter|прочие|PROCESS-EKRANY|манифест|закрыт|без записей|ПРОВОДКА|И-5 повтор|И-3 субагентный|Точка и порядок|Срез 2', line)]
                records.append({'tag': tag, 'commit': commit, 'path': p,
                                'sha256': hashlib.sha256(text.encode()).hexdigest(),
                                'zones': sorted(set(matched)), 'clauses': clauses})
    if not records: raise RuntimeError('empty frozen census')
    rows = ['ПЕРЕСЕЧЕНИЕ %s: %s — %s только 235; остальное неизменно' % x
            for x in sorted(intersections)]
    return records, rows


# Explicit snapshot of ref identities; live additions are checked forward.
def frozen_tags():
    return sorted(t for t in g('tag', '-l', 'frozen/contracts/*/*').splitlines()
                  if re.fullmatch(r'frozen/contracts/[0-9]{3}/[1-9][0-9]*', t))


def verify(snapshot, live, records, rows):
    import jsonschema
    jsonschema.validate(snapshot, {
        'type': 'object', 'minProperties': 1,
        'patternProperties': {r'^frozen/contracts/[0-9]{3}/[1-9][0-9]*$':
                              {'type': 'string', 'pattern': '^[0-9a-f]{40}$'}},
        'additionalProperties': False})
    for tag, oid in snapshot.items():
        if tag not in live or g('rev-parse', tag).strip() != oid:
            raise AssertionError('SNAPSHOT_TAG_CHANGED ' + tag)
    expected_records, expected_rows = census(list(snapshot))
    assert records == expected_records, 'frozen context drift'
    assert rows == expected_rows, 'intersection drift'
    for tag in sorted(set(live) - set(snapshot)):
        number = tag.split('/')[2]
        if number == '235':
            continue  # Later own versions do not amend this historical census.
        paths = [p for p in g('ls-tree', '-r', '--name-only', tag, '--', 'contracts/').splitlines()
                 if re.fullmatch('contracts/' + number + r'-[^/]+\.md', p)]
        assert len(paths) == 1, 'FROZEN_CONTRACT_AMBIGUOUS ' + tag
        text = g('show', tag + '^{commit}:' + paths[0])
        for role, path, _ in zone_rows(text):
            if role in JUDGES:
                continue
            if any(overlaps(path, own) for owner, own_paths in ZONES.items()
                   if owner not in JUDGES
                   for own in own_paths):
                pattern = r'^ПЕРЕСЕЧЕНИЕ ' + re.escape(role + ': ' + path) + r' — 235 [^\r\n]+$'
                assert re.search(pattern, text, re.M), 'NEW_INTERSECTION_MISSING ' + tag + ' ' + path


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    live = frozen_tags()
    assert live, 'EMPTY_FROZEN_CENSUS'
    snapshot_path = HERE / 'snapshot.json'
    if args.write:
        snapshot = {tag: g('rev-parse', tag).strip() for tag in live}
        records, rows = census(live)
        snapshot_path.write_text(json.dumps(snapshot, ensure_ascii=False, indent=2) + '\n')
        (HERE / 'context.json').write_text(json.dumps(records, ensure_ascii=False, indent=2) + '\n')
        (HERE / 'intersections.txt').write_text('\n'.join(rows) + '\n')
    else:
        snapshot = json.loads(snapshot_path.read_text())
        records = json.loads((HERE / 'context.json').read_text())
        rows = (HERE / 'intersections.txt').read_text().splitlines()
        verify(snapshot, live, records, rows)
    begin, end = '<!-- BEGIN FROZEN CENSUS -->', '<!-- END FROZEN CENSUS -->'
    text = (ROOT / 'contracts/235-zakryt-spawn.md').read_text()
    frozen = g('show', 'frozen/contracts/235/1^{commit}:contracts/235-zakryt-spawn.md')
    assert text.split(begin, 1)[1].split(end, 1)[0] == frozen.split(begin, 1)[1].split(end, 1)[0], 'frozen contract intersection drift'
    print(f'FROZEN_SOURCES={len(records)} INTERSECTIONS={len(rows)}')
