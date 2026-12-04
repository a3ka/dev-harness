#!/usr/bin/env python3
"""181: источник = LIVE высшие frozen-блобы; после снимка проверяются точные объекты."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
CONTRACT = 'contracts/181-remont-dverej-sdachi-done.md'
ZONES = {
    'architect': (CONTRACT, 'fixtures/workshop_project/remont_dverej_181/'),
    'implementer': ('scripts/lib_karta_sdachi.sh', 'scripts/done_contract.sh', 'scripts/check_consumers.sh'),
    'orchestrator': ('registry/ci-steps.tsv', 'registry/ci-zamery.tsv', '.github/workflows/ci.yml'),
}
REQUIRED = {'193', '204', '232', '224', '231', '201', '223', '038', '062', '178', '195', '236'}


def git(*args):
    p = subprocess.run(['git', '-C', str(ROOT), *args], capture_output=True, check=True)
    return p.stdout.decode()


def overlap(a, b):
    return a == b or a.endswith('/') and b.startswith(a) or b.endswith('/') and a.startswith(b)


def render(rows):
    lines = set()
    for row in rows:
        for line in row['zones']:
            match = re.fullmatch(r'ЗОНА ([^: ]+):\s*(.*)', line)
            if not match:
                continue
            for role, paths in ZONES.items():
                for ours in paths:
                    if any(overlap(ours, theirs) for theirs in match[2].split()):
                        lines.add(f'ПЕРЕСЕЧЕНИЕ {role}: {ours} — {row["number"]} ремонт 181')
    return '\n'.join(sorted(lines)) + '\n'


def snapshot():
    tags = {}
    for ref in git('tag', '--list', 'frozen/contracts/*').splitlines():
        match = re.fullmatch(r'frozen/contracts/([0-9]{3})/([1-9][0-9]*)', ref)
        if match and (match[1] not in tags or int(match[2]) > tags[match[1]][0]):
            tags[match[1]] = (int(match[2]), ref)
    if not REQUIRED.issubset(tags):
        raise RuntimeError('FROZEN_NEIGHBOR_MISSING ' + repr(REQUIRED - tags.keys()))
    rows = []
    for number, (_, ref) in sorted(tags.items()):
        commit = git('rev-parse', ref + '^{commit}').strip()
        paths = [p for p in git('ls-tree', '-r', '--name-only', commit, '--', 'contracts/').splitlines()
                 if re.fullmatch(r'contracts/' + number + r'-[^/]+\.md', p)]
        if len(paths) != 1:
            if number in REQUIRED:
                raise RuntimeError('FROZEN_PATH_AMBIGUOUS ' + ref)
            continue
        path = paths[0]
        # Именно требуемый git show frozen/...^{commit}:contracts/<file>.
        text = git('show', ref + '^{commit}:' + path)
        zones = [line for line in text.splitlines() if line.startswith('ЗОНА ')]
        row = dict(number=number, ref=ref, commit=commit, path=path,
                   blob=git('rev-parse', ref + ':' + path).strip(),
                   sha256=hashlib.sha256(text.encode()).hexdigest(), zones=zones)
        if number in REQUIRED or render([row]).strip():
            rows.append(row)
        if number in REQUIRED:
            print('FROZEN', ref, commit, path, row['blob'])
            for line in zones:
                print(line)
            for line in text.splitlines():
                if re.match(r'^(И-?[1-9]|Б[1-9]|В[1-9]|[1-9]\. |## (Инварианты|Предмет))', line):
                    print(line)
    (HERE / 'source.json').write_text(json.dumps(rows, ensure_ascii=False, indent=2) + '\n')
    (HERE / 'intersections.txt').write_text(render(rows))
    print('FROZEN_SOURCES', len(rows), 'INTERSECTIONS', len(render(rows).splitlines()))


def verify():
    rows = json.loads((HERE / 'source.json').read_text())
    if not rows or not REQUIRED.issubset({r['number'] for r in rows}):
        raise RuntimeError('EMPTY_FROZEN_CENSUS')
    for row in rows:
        text = git('show', row['commit'] + ':' + row['path'])
        if hashlib.sha256(text.encode()).hexdigest() != row['sha256']:
            raise RuntimeError('FROZEN_CONTENT_CHANGED ' + row['ref'])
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
    else:
        verify()


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        sys.exit(2)
