#!/usr/bin/env python3
"""241: capture live highest frozen sources; verify immutable object snapshots."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CONTRACT = 'contracts/241-sh7-b-check-zones-istorija.md'
ZONES = {
    'architect': (CONTRACT, 'fixtures/workshop_project/sh7_b_check_zones_241/'),
    'implementer': ('scripts/check_zones.sh', 'fixtures/check_zones/case_kommit_vne_zony.sh',
                    'fixtures/check_zones/case_dver_minta_priznanie.sh'),
    'orchestrator': ('registry/ci-steps.tsv', 'registry/ci-zamery.tsv', '.github/workflows/ci.yml'),
}
REQUIRED = {'015', '016', '031', '038', '062', '177', '195', '207', '228', '236'}
OBLIGATIONS = {
    '003': '116-120,211-214', '012': '166-167', '013': '141-143,147-149,180-181',
    '021': '117-124', '023': '244-248', '031': '111-116,224-229',
    '036': '288-289,302-307', '040': '221-225,399',
    '047': '92-95,100-102,177', '049': '61-71,78-79,169',
    '073': '71-77', '177': '34',
}
REQUIRED |= OBLIGATIONS.keys()


def git(*args):
    return subprocess.run(['git', '-C', str(ROOT), *args], check=True,
                          capture_output=True).stdout


def overlap(a, b):
    return a == b or a.endswith('/') and b.startswith(a) or b.endswith('/') and a.startswith(b)


def render(rows):
    result = set()
    for row in rows:
        for line in row['zones']:
            match = re.fullmatch(r'ЗОНА ([^: ]+):\s*(.*)', line)
            if match:
                for role, paths in ZONES.items():
                    for ours in paths:
                        if any(overlap(ours, theirs) for theirs in match[2].split()):
                            result.add(f'ПЕРЕСЕЧЕНИЕ {role}: {ours} — {row["number"]} дверь B 241')
    return '\n'.join(sorted(result)) + '\n'


def snapshot():
    tags = {}
    for ref in git('tag', '--list', 'frozen/contracts/*').decode().splitlines():
        match = re.fullmatch(r'frozen/contracts/([0-9]{3})/([1-9][0-9]*)', ref)
        if match and (match[1] not in tags or int(match[2]) > tags[match[1]][0]):
            tags[match[1]] = int(match[2]), ref
    if not REQUIRED.issubset(tags):
        raise RuntimeError('FROZEN_NEIGHBOR_MISSING ' + repr(REQUIRED - tags.keys()))
    rows = []
    for number, (_, ref) in sorted(tags.items()):
        commit = git('rev-parse', ref + '^{commit}').decode().strip()
        paths = [p for p in git('ls-tree', '-r', '--name-only', commit, '--', 'contracts/').decode().splitlines()
                 if re.fullmatch(r'contracts/' + number + r'-[^/]+\.md', p)]
        if len(paths) != 1:
            if number in REQUIRED:
                raise RuntimeError('FROZEN_PATH_AMBIGUOUS ' + ref)
            continue
        path = paths[0]
        data = git('show', commit + ':' + path)
        row = dict(number=number, ref=ref, commit=commit, path=path,
                   blob=git('rev-parse', commit + ':' + path).decode().strip(),
                   sha256=hashlib.sha256(data).hexdigest(),
                   zones=[line for line in data.decode().splitlines() if line.startswith('ЗОНА ')])
        if number in REQUIRED or render([row]).strip():
            rows.append(row)
    (HERE / 'source.json').write_text(json.dumps(rows, ensure_ascii=False, indent=2) + '\n')
    (HERE / 'intersections.txt').write_text(render(rows))
    print('FROZEN_SOURCES', len(rows), 'INTERSECTIONS', len(render(rows).splitlines()))


def obligation_table(rows):
    sources = {r['number']: r for r in rows}
    lines = [
        'Перечень для описания PR по ADR §2–3. Заменяется ТОЛЬКО обязательность отказа «коммит вне зоны» для принятой истории (И2); для свежего входа и всех иных причин прежнее обязательство сохраняется. Запрет редактирования старых клеток заменяется только для ветвей следующего раздела. Frozen-тексты не изменяются.',
        '', '| Frozen-источник | Контракт:строки → И2 |', '| --- | --- |',
    ]
    for number, ranges in OBLIGATIONS.items():
        row = sources[number]
        lines.append(f'| {row["ref"]} | {row["path"]}:{ranges} |')
    return '\n'.join(lines) + '\n'


def section_body(text, heading):
    start = text.index(heading + '\n') + len(heading + '\n')
    end = text.index('\n## ', start)
    return start, end


def verify():
    rows = json.loads((HERE / 'source.json').read_text())
    if not rows or not REQUIRED.issubset({r['number'] for r in rows}):
        raise RuntimeError('EMPTY_FROZEN_CENSUS')
    for row in rows:
        data = git('show', row['commit'] + ':' + row['path'])
        blob = git('rev-parse', row['commit'] + ':' + row['path']).decode().strip()
        if hashlib.sha256(data).hexdigest() != row['sha256'] or blob != row['blob']:
            raise RuntimeError('FROZEN_CONTENT_CHANGED ' + row['ref'])
        if [line for line in data.decode().splitlines() if line.startswith('ЗОНА ')] != row['zones']:
            raise RuntimeError('FROZEN_ZONE_CHANGED ' + row['ref'])
    expected = render(rows)
    actual = ''.join(line + '\n' for line in (ROOT / CONTRACT).read_text().splitlines()
                     if line.startswith('ПЕРЕСЕЧЕНИЕ '))
    if actual != expected or (HERE / 'intersections.txt').read_text() != expected:
        raise RuntimeError('INTERSECTION_CANON_MISMATCH')
    text = (ROOT / CONTRACT).read_text()
    start, end = section_body(text, '## Замена frozen-обязательств')
    if text[start:end] != '\n' + obligation_table(rows):
        raise RuntimeError('OBLIGATION_CANON_MISMATCH')
    print('FROZEN_SOURCES', len(rows), 'INTERSECTIONS', len(expected.splitlines()))


def obligations():
    rows = {r['number']: r for r in json.loads((HERE / 'source.json').read_text())}
    for number, ranges in OBLIGATIONS.items():
        row = rows[number]
        text = git('show', row['commit'] + ':' + row['path']).decode().splitlines()
        print('FROZEN', row['ref'], row['commit'], row['path'], 'SHA256', row['sha256'])
        for part in ranges.split(','):
            ends = part.split('-')
            start, end = int(ends[0]), int(ends[-1])
            if not 1 <= start <= end <= len(text):
                raise RuntimeError('OBLIGATION_RANGE_INVALID ' + number + ':' + part)
            for index in range(start, end + 1):
                print(str(index) + ':' + text[index - 1])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--snapshot', action='store_true')
    parser.add_argument('--write', action='store_true')
    parser.add_argument('--obligations', action='store_true')
    args = parser.parse_args()
    if args.snapshot:
        snapshot()
    elif args.obligations:
        obligations()
    elif args.write:
        path = ROOT / CONTRACT
        text = path.read_text()
        rows = json.loads((HERE / 'source.json').read_text())
        for heading, body in [('## Пересечения', render(rows)),
                              ('## Замена frozen-обязательств', obligation_table(rows))]:
            start, end = section_body(text, heading)
            text = text[:start] + '\n' + body + text[end:]
        path.write_text(text)
        verify()
    else:
        verify()


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, KeyError, RuntimeError, subprocess.SubprocessError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        sys.exit(2)
