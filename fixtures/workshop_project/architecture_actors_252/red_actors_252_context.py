#!/usr/bin/env python3
"""Explicit capture, then immutable Git-object census (not a moving refs oracle)."""
import argparse
import fnmatch
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import build
from probe import CELLS

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CONTRACT = 'contracts/252-architecture-actors.md'
BEGIN, END = '<!-- BEGIN FROZEN CENSUS -->', '<!-- END FROZEN CENSUS -->'
INPUTS = (build.SUBJECT, *build.DEPENDENCIES, 'config/agent_models.json',
          'contracts/186-hranitel-arhitektury.md',
          'fixtures/workshop_project/architecture_steward_186/door_probe.py',
          'fixtures/workshop_project/architecture_steward_186/door_control.py')


def git(*args):
    p = subprocess.run(['git', '-C', str(ROOT), *args], capture_output=True, check=True)
    return p.stdout.decode('utf-8')


def zones(text):
    # Existing first-colon/whitespace-list convention of the 235/250 census.
    result = set()
    for line in text.splitlines():
        if line.startswith('ЗОНА '):
            author, delimiter, paths = line[5:].partition(':')
            if not delimiter or not author.strip() or '\t' in author:
                raise ValueError('INVALID_ZONE_AUTHOR')
            result.update((author, path) for path in paths.split() if not path.startswith('verdicts/'))
    return result


def overlap(a, b):
    a, b = a.rstrip('/'), b.rstrip('/')
    return (a == b or a.startswith(b + '/') or b.startswith(a + '/')
            or fnmatch.fnmatchcase(a, b) or fnmatch.fnmatchcase(b, a))


def record(commit, path):
    raw = git('show', commit + ':' + path)
    return {'commit': commit, 'path': path, 'blob': git('rev-parse', commit + ':' + path).strip(),
            'sha256': hashlib.sha256(raw.encode()).hexdigest()}


def rows(records, text):
    result = set()
    for item in records:
        body = git('show', item['commit'] + ':' + item['path'])
        for role, path in zones(text):
            if any(overlap(path, other) for _, other in zones(body)):
                caveat = ('адресная замена только шагов 2–3 двери 186 по слову владельца; остальные ограничения сохраняются'
                          if item['number'] == '186' and path == build.SUBJECT else
                          'только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются')
                result.add(f'ПЕРЕСЕЧЕНИЕ {role}: {path} — {item["number"]} {caveat}')
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--capture', action='store_true')
    parser.add_argument('--refresh-catalog', action='store_true',
                        help='Refresh only source.json; never recapture frozen refs or edit the contract.')
    args = parser.parse_args()
    manifest = {'base': build.BASE, 'inputs': [record(build.BASE, path) for path in INPUTS],
                'cells': dict(CELLS), 'links': {name: list(value[:2]) for name, value in build.LINKS.items()}}
    contract = ROOT / CONTRACT
    text = contract.read_text()
    if args.refresh_catalog:
        (HERE / 'source.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n')
    if args.capture:
        (HERE / 'source.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n')
        latest = {}
        for tag in git('tag', '-l', 'frozen/contracts/*').splitlines():
            match = re.fullmatch(r'frozen/contracts/(\d{3})/([1-9][0-9]*)', tag)
            if match:
                number, version = match.groups()
                if int(version) > latest.get(number, (0, ''))[0]: latest[number] = int(version), tag
        if not latest: raise RuntimeError('EMPTY_FROZEN_SAMPLE')
        records = []
        for number, (_, tag) in sorted(latest.items()):
            if number == '252': continue
            commit = git('rev-parse', tag + '^{commit}').strip()
            names = [name for name in git('ls-tree', '-r', '--name-only', commit, 'contracts').splitlines()
                     if re.fullmatch('contracts/' + number + r'-[^/]+\.md', name)]
            if len(names) != 1: raise RuntimeError('FROZEN_CONTRACT_AMBIGUOUS ' + tag)
            item = record(commit, names[0])
            body = git('show', commit + ':' + names[0])
            if any(overlap(a, b) for _, a in zones(text) for _, b in zones(body)):
                item.update(number=number, ref=tag)
                records.append(item)
        context = {'frozen_sample': len(latest), 'sources': records}
        (HERE / 'context.json').write_text(json.dumps(context, ensure_ascii=False, indent=2) + '\n')
        before, after = text.split(BEGIN)[0], text.split(END)[1]
        contract.write_text(before + BEGIN + '\n' + '\n'.join(sorted(rows(records, text))) + '\n' + END + after)
    if json.loads((HERE / 'source.json').read_text()) != json.loads(json.dumps(manifest)):
        raise RuntimeError('SOURCE_CATALOG_DRIFT')
    context = json.loads((HERE / 'context.json').read_text())
    for item in context['sources']:
        if any(record(item['commit'], item['path'])[key] != item[key] for key in ('blob', 'sha256')):
            raise RuntimeError('CONTEXT_DRIFT ' + item['path'])
    expected = rows(context['sources'], contract.read_text())
    declared = {line for line in contract.read_text().splitlines() if line.startswith('ПЕРЕСЕЧЕНИЕ ')}
    missing, extra = expected - declared, declared - expected
    print('FROZEN', context['frozen_sample'], 'SOURCES', len(context['sources']),
          'INTERSECTIONS', len(expected), 'MISSING', len(missing), 'EXTRA', len(extra))
    for line in sorted(missing | extra): print(line)
    own = [r for r in context['sources'] if r['number'] == '186']
    for item in own:
        for n, line in enumerate(git('show', item['commit'] + ':' + item['path']).splitlines(), 1):
            if line.startswith('4. **Маршрут решений'): print('FROZEN186_DOOR_LINE', n)
    if not expected or not context['sources']: raise RuntimeError('EMPTY_CENSUS')
    return int(bool(missing or extra))


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        sys.exit(2)
