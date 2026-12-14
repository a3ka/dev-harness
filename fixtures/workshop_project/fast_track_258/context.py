#!/usr/bin/env python3
"""Capture once; replay pinned Git context without observing future live refs."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import re
import subprocess
import sys
import probe
from stabs import LINKS

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CONTRACT = ROOT / 'contracts/258-fast-track.md'
BEGIN, END = '<!-- BEGIN FROZEN CENSUS -->', '<!-- END FROZEN CENSUS -->'


def load235():
    path = ROOT / 'fixtures/workshop_project/zakryt_spawn_235/context.py'
    spec = importlib.util.spec_from_file_location('context235', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.ZONES = {}
    for role, path, _ in module.zone_rows(CONTRACT.read_text()):
        module.ZONES.setdefault(role, []).append(path)
    return module


def replace(text, start, end, body):
    a, rest = text.split(start, 1)
    _, b = rest.split(end, 1)
    return a + start + '\n' + body + '\n' + end + b


def generated_sections():
    norms = json.loads((HERE / 'norms.json').read_text())
    products = json.loads((HERE / 'product_paths.json').read_text())
    n = '\n\n'.join('### ' + key + '\n\n' + value for key, value in norms.items())
    p = '\n'.join('- ' + key + ' harness.project.json protectedPaths: `' + json.dumps(value, ensure_ascii=False) + '`.' for key, value in products.items())
    return n, p


def source():
    inputs = ('scripts/done_contract.sh', 'scripts/check_ci_gate.sh', 'scripts/profile_resolver.sh',
              'scripts/check_charter.sh', 'config/done_forms.json', 'scripts/judge_gate.sh',
              'scripts/check_sud_model.sh', 'scripts/pre_critic.sh', 'scripts/freeze_contract.sh',
              'scripts/check_zones.sh', 'scripts/check_contract_frozen.sh')
    records = []
    for path in inputs:
        raw = subprocess.check_output(['git', '-C', ROOT, 'show', probe.BASE + ':' + path])
        records.append({'commit': probe.BASE, 'path': path, 'sha256': hashlib.sha256(raw).hexdigest()})
    return {'inputs': records, 'cells': probe.CELLS, 'links': LINKS}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--capture', action='store_true')
    args = parser.parse_args()
    module = load235()
    if args.capture:
        tags = module.frozen_tags()
        if not tags: raise RuntimeError('EMPTY_FROZEN_SAMPLE')
        records, rows = module.census(tags)
        rows = [x.replace('только 235', 'только 258') for x in rows]
        (HERE / 'context.json').write_text(json.dumps({'tags': tags, 'records': records, 'rows': rows}, ensure_ascii=False, indent=2) + '\n')
        (HERE / 'source.json').write_text(json.dumps(source(), ensure_ascii=False, indent=2) + '\n')
        text = replace(CONTRACT.read_text(), BEGIN, END, '\n'.join(rows))
        n, p = generated_sections()
        text = replace(text, '<!-- BEGIN NORMS -->', '<!-- END NORMS -->', n)
        text = replace(text, '<!-- BEGIN PRODUCT PATHS -->', '<!-- END PRODUCT PATHS -->', p)
        CONTRACT.write_text(text)
    saved = json.loads((HERE / 'source.json').read_text())
    current = json.loads(json.dumps(source()))
    if saved != current: raise RuntimeError('SOURCE_CATALOG_DRIFT')
    context = json.loads((HERE / 'context.json').read_text())
    records, rows = module.census(context['tags'])
    rows = [x.replace('только 235', 'только 258') for x in rows]
    if context['records'] != records or context['rows'] != rows:
        raise RuntimeError('PINNED_CONTEXT_DRIFT')
    declared = [line for line in CONTRACT.read_text().splitlines() if line.startswith('ПЕРЕСЕЧЕНИЕ ')]
    if declared != rows or not rows: raise RuntimeError('INTERSECTION_DRIFT')
    n, p = generated_sections()
    for start, end, body in [('<!-- BEGIN NORMS -->', '<!-- END NORMS -->', n),
                             ('<!-- BEGIN PRODUCT PATHS -->', '<!-- END PRODUCT PATHS -->', p)]:
        if CONTRACT.read_text().split(start)[1].split(end)[0] != '\n' + body + '\n':
            raise RuntimeError('GENERATED_TEXT_DRIFT')
    print('FROZEN', len(context['tags']), 'INTERSECTIONS', len(rows), 'CELLS', len(probe.CELLS), 'STABS', len(LINKS))
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (RuntimeError, ValueError, OSError, subprocess.CalledProcessError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        sys.exit(2)
