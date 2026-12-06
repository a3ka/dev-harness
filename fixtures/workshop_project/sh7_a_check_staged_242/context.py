#!/usr/bin/env python3
"""242: live author-time census, immutable commit/blob verification thereafter."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CONTRACT = 'contracts/242-sh7-a-check-staged-vetka.md'
ZONES = {
    'architect': (CONTRACT, 'fixtures/workshop_project/sh7_a_check_staged_242/'),
    'implementer': ('scripts/check_staged.sh',
                    'fixtures/check_staged/case_vetka_chuzhaja_wip.sh',
                    'fixtures/check_staged/case_vetka_pohozhaja_wip.sh'),
    'orchestrator': ('registry/ci-steps.tsv', 'registry/ci-zamery.tsv', '.github/workflows/ci.yml'),
}
REQUIRED = {'018', '031', '071', '080', '087', '094', '095', '098', '122',
            '140', '187', '193', '203', '218', '241'}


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
                            result.add(f'ПЕРЕСЕЧЕНИЕ {role}: {ours} — {row["number"]} дверь A 242')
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
    print('FROZEN_SOURCES', len(rows), 'INTERSECTIONS', len(expected.splitlines()))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--snapshot', action='store_true')
    parser.add_argument('--write', action='store_true')
    parser.add_argument('--obligations', action='store_true')
    args = parser.parse_args()
    if args.snapshot:
        snapshot()
    elif args.write:
        path = ROOT / CONTRACT
        text = path.read_text()
        start = text.index('## Пересечения\n') + len('## Пересечения\n')
        end = text.index('\n## ', start)
        rows = json.loads((HERE / 'source.json').read_text())
        path.write_text(text[:start] + '\n' + render(rows) + text[end:])
        verify()
    elif args.obligations:
        for row in json.loads((HERE / 'source.json').read_text()):
            if row['number'] in ('018', '080'):
                lines = git('show', row['commit'] + ':' + row['path']).decode().splitlines()
                print('FROZEN', row['ref'], row['commit'], row['path'])
                for index, line in enumerate(lines, 1):
                    if row['number'] == '018' and (25 <= index <= 60 or 90 <= index <= 123 or 169 <= index <= 177):
                        print(f'{index}:{line}')
                    elif row['number'] == '080' and ('Б-1' in line or 'known' in line):
                        print(f'{index}:{line}')
    else:
        verify()


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, KeyError, RuntimeError, subprocess.SubprocessError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        sys.exit(2)
