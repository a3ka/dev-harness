#!/usr/bin/env python3
"""Mint a frozen census once; ordinary acceptance reads only pinned Git objects."""
import argparse
import fnmatch
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CONTRACT = 'contracts/246-bjudzhet-krugov-ne-ostanavlivaet-pochinku.md'


def git(*args):
    return subprocess.run(['git', '-C', str(ROOT), *args], capture_output=True, check=True).stdout


def zones(text):
    return [(role, path) for role, body in re.findall(r'^ЗОНА ([A-Za-z0-9_-]+): (.*)$', text, re.M)
            for path in body.split() if not path.startswith('verdicts/')]


def overlaps(a, b):
    a, b = a.rstrip('/'), b.rstrip('/')
    return (a == b or a.startswith(b + '/') or b.startswith(a + '/')
            or fnmatch.fnmatchcase(a, b) or fnmatch.fnmatchcase(b, a))


def intersections(own, sources):
    return sorted({f'ПЕРЕСЕЧЕНИЕ {role}: {path} — {row["number"]} только граница 246; прочее сохранено'
                   for row in sources for role, path in own
                   if any(overlaps(path, other) for _, other in row['zones'])})


def snapshot(text):
    latest = {}
    for tag in git('tag', '-l', 'frozen/contracts/*').decode().splitlines():
        match = re.fullmatch(r'frozen/contracts/(\d{3})/(\d+)', tag)
        if match and match[1] != '246' and int(match[2]) > latest.get(match[1], (0, ''))[0]:
            latest[match[1]] = (int(match[2]), tag)
    sources = []
    for number, (_, ref) in sorted(latest.items()):
        paths = [p for p in git('ls-tree', '-r', '--name-only', ref, '--', 'contracts').decode().splitlines()
                 if re.fullmatch('contracts/' + number + r'-[^/]+\.md', p)]
        if len(paths) != 1:
            raise RuntimeError('FROZEN_AMBIGUOUS ' + ref)
        path = paths[0]
        raw = git('show', ref + ':' + path)
        sources.append({'number': number, 'ref': ref, 'path': path,
                        'commit': git('rev-parse', ref + '^{commit}').decode().strip(),
                        'blob': git('rev-parse', ref + ':' + path).decode().strip(),
                        'sha256': hashlib.sha256(raw).hexdigest(), 'zones': zones(raw.decode())})
    if not sources:
        raise RuntimeError('EMPTY_FROZEN_CENSUS')
    return {'base': git('rev-parse', 'HEAD').decode().strip(), 'sources': sources,
            'declarations': intersections(zones(text), sources)}


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--snapshot', action='store_true')
    a = p.parse_args()
    contract = ROOT / CONTRACT
    text = contract.read_text()
    if a.snapshot:
        data = snapshot(text)
        (HERE / 'source.json').write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
        declarations = '\n'.join(data['declarations']) + '\n'
        before, tail = text.split('<!-- BEGIN FROZEN CENSUS -->\n')
        _, after = tail.split('<!-- END FROZEN CENSUS -->')
        contract.write_text(before + '<!-- BEGIN FROZEN CENSUS -->\n' + declarations
                            + '<!-- END FROZEN CENSUS -->' + after)
        (HERE / 'intersections.txt').write_text(declarations)
        text = contract.read_text()
    data = json.loads((HERE / 'source.json').read_bytes())
    if not data['sources']:
        raise RuntimeError('EMPTY_FROZEN_CENSUS')
    if git('rev-parse', data['base'] + '^{commit}').decode().strip() != data['base']:
        raise RuntimeError('INSTALLATION_BASE_DRIFT')
    for row in data['sources']:
        raw = git('show', row['commit'] + ':' + row['path'])
        if hashlib.sha256(raw).hexdigest() != row['sha256'] or zones(raw.decode()) != [tuple(x) for x in row['zones']]:
            raise RuntimeError('FROZEN_SOURCE_DRIFT ' + row['path'])
        if git('rev-parse', row['commit'] + ':' + row['path']).decode().strip() != row['blob']:
            raise RuntimeError('BLOB_DRIFT')
    expected = intersections(zones(text), data['sources'])
    actual = [line for line in text.splitlines() if line.startswith('ПЕРЕСЕЧЕНИЕ ')]
    missing = set(expected) - set(actual)
    print('FROZEN', len(data['sources']), 'INTERSECTIONS', len(expected), 'MISSING', len(missing))
    if expected != actual or expected != data['declarations']:
        raise RuntimeError('CENSUS_DECLARATIONS_DRIFT')
    if (HERE / 'intersections.txt').read_text() != '\n'.join(expected) + '\n':
        raise RuntimeError('GENERATED_DRIFT')
    return 0


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        raise SystemExit(2)
