#!/usr/bin/env python3
"""Reuse census235; capture once, then compare only the immutable snapshot."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import sys

import catalog

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--write', action='store_true')
    parser.add_argument('--render', action='store_true')
    args = parser.parse_args()
    spec = importlib.util.spec_from_file_location('census235_274',
        HERE.parent / 'zakryt_spawn_235/context.py')
    census = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(census)
    census.ROOT = ROOT
    template = (HERE / 'contract.in').read_text()
    census.ZONES = {}
    for role, path, _ in census.zone_rows(template):
        census.ZONES.setdefault(role, []).append(path)
    saved = HERE / 'context.json'
    if args.write:
        tags = census.frozen_tags()
        if not tags:
            raise RuntimeError('EMPTY_FROZEN_CENSUS')
        records, rows = census.census(tags)
        rows = [line.replace('только 235', 'только 274') for line in rows]
        data = {'tags': {tag: census.g('rev-parse', tag + '^{commit}').strip() for tag in tags},
                'records': records, 'rows': rows,
                'template_sha256': hashlib.sha256(template.encode()).hexdigest()}
        saved.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
        (HERE / 'intersections.txt').write_text('\n'.join(rows) + '\n')
        (ROOT / catalog.CONTRACT).write_text(template.replace('@@CENSUS@@',
            '<!-- BEGIN FROZEN CENSUS -->\n' + '\n'.join(rows) + '\n<!-- END FROZEN CENSUS -->'))
    data = json.loads(saved.read_text())
    if args.render:
        data['template_sha256'] = hashlib.sha256(template.encode()).hexdigest()
        saved.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
        (ROOT / catalog.CONTRACT).write_text(template.replace('@@CENSUS@@',
            '<!-- BEGIN FROZEN CENSUS -->\n' + '\n'.join(data['rows']) + '\n<!-- END FROZEN CENSUS -->'))
    if not data['records'] or not data['rows'] or not data['tags']:
        raise RuntimeError('EMPTY_PINNED_CONTEXT')
    if data['template_sha256'] != hashlib.sha256(template.encode()).hexdigest():
        raise RuntimeError('TEMPLATE_DRIFT')
    for tag, commit in data['tags'].items():
        if census.g('rev-parse', tag + '^{commit}').strip() != commit:
            raise RuntimeError('PINNED_COMMIT_CHANGED ' + tag)
    records, rows = census.census(data['tags'])
    rows = [line.replace('только 235', 'только 274') for line in rows]
    if records != data['records'] or rows != data['rows']:
        raise RuntimeError('PINNED_CENSUS_DRIFT')
    rendered = template.replace('@@CENSUS@@', '<!-- BEGIN FROZEN CENSUS -->\n' +
                                '\n'.join(rows) + '\n<!-- END FROZEN CENSUS -->')
    if (ROOT / catalog.CONTRACT).read_text() != rendered:
        raise RuntimeError('GENERATED_CONTRACT_DRIFT')
    if (HERE / 'intersections.txt').read_text() != '\n'.join(rows) + '\n':
        raise RuntimeError('INTERSECTION_DRIFT')
    for n in ('258', '259', '264', '268', '273'):
        expected = 'ПЕРЕСЕЧЕНИЕ implementer: scripts/lib_fast_track.py — ' + n + ' только 274; остальное неизменно'
        if expected not in rows:
            raise RuntimeError('REQUIRED_INTERSECTION_MISSING ' + n)
    print('FROZEN_SOURCES', len(records), 'INTERSECTIONS', len(rows), 'PINNED_TAGS', len(data['tags']))
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        sys.exit(2)
