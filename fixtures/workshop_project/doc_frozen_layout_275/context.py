#!/usr/bin/env python3
"""Reuse census235 and pin historical source identities; never census future refs on check."""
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
RELATED = {
    '027': ('frozen/contracts/027/3', 'contracts/027-doc-priemka.md'),
    '048': ('frozen/contracts/048/1', 'contracts/048-priemka-spec-odelix-i-konspektov.md'),
    '052': ('frozen/contracts/052/2', 'contracts/052-karta-perenosimosti.md'),
    '053': ('frozen/contracts/053/1', 'contracts/053-snimki-standartov-i-gistov.md'),
    '162': ('frozen/contracts/162/3', 'contracts/162-standart-koda-mob.md'),
}


def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    module = importlib.util.spec_from_file_location('census235_275',
        HERE.parent / 'zakryt_spawn_235/context.py')
    census = importlib.util.module_from_spec(module)
    module.loader.exec_module(census)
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
        rows = [line.replace('только 235', 'только 275') for line in rows]
        related = []
        for number, (tag, path) in RELATED.items():
            commit = census.g('rev-parse', tag + '^{commit}').strip()
            text = census.g('show', commit + ':' + path)
            zones = [line for line in text.splitlines() if line.startswith('ЗОНА ')]
            related.append({'number': number, 'tag': tag, 'commit': commit, 'path': path,
                            'sha256': digest(text), 'zones': zones})
        data = {'tags': {tag: census.g('rev-parse', tag + '^{commit}').strip() for tag in tags},
                'records': records, 'rows': rows, 'related': related,
                'template_sha256': digest(template)}
        saved.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
        (HERE / 'intersections.txt').write_text('\n'.join(rows) + '\n')
        (ROOT / catalog.CONTRACT).write_text(template.replace('@@CENSUS@@',
            '<!-- BEGIN FROZEN CENSUS -->\n' + '\n'.join(rows) + '\n<!-- END FROZEN CENSUS -->'))
    data = json.loads(saved.read_text())
    if not data['records'] or not data['rows'] or not data['tags'] or not data['related']:
        raise RuntimeError('EMPTY_PINNED_CONTEXT')
    if data['template_sha256'] != digest(template):
        raise RuntimeError('TEMPLATE_DRIFT')
    for tag, commit in data['tags'].items():
        if census.g('rev-parse', tag + '^{commit}').strip() != commit:
            raise RuntimeError('PINNED_COMMIT_CHANGED ' + tag)
    records, rows = census.census(data['tags'])
    rows = [line.replace('только 235', 'только 275') for line in rows]
    if records != data['records'] or rows != data['rows']:
        raise RuntimeError('PINNED_CENSUS_DRIFT')
    rendered = template.replace('@@CENSUS@@', '<!-- BEGIN FROZEN CENSUS -->\n' +
                                '\n'.join(rows) + '\n<!-- END FROZEN CENSUS -->')
    if (ROOT / catalog.CONTRACT).read_text() != rendered:
        raise RuntimeError('GENERATED_CONTRACT_DRIFT')
    if (HERE / 'intersections.txt').read_text() != '\n'.join(rows) + '\n':
        raise RuntimeError('INTERSECTION_DRIFT')
    for item in data['related']:
        text = census.g('show', item['commit'] + ':' + item['path'])
        if digest(text) != item['sha256']:
            raise RuntimeError('RELATED_SOURCE_DRIFT ' + item['number'])
        print('RELATED', item['number'], item['commit'] + ':' + item['path'], item['sha256'])
        matches = [line for line in rows if line.startswith('ПЕРЕСЕЧЕНИЕ implementer: scripts/doc_contract.ts — ' + item['number'] + ' ')]
        print('DOC_CONTRACT_ZONE', item['number'], matches or 'NO_INTERSECTION')
    if not any(line.startswith('ПЕРЕСЕЧЕНИЕ implementer: scripts/doc_contract.ts — 027 ') for line in rows):
        raise RuntimeError('REQUIRED_INTERSECTION_027_MISSING')
    print('FROZEN_SOURCES', len(records), 'INTERSECTIONS', len(rows), 'PINNED_TAGS', len(data['tags']))
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        sys.exit(2)
