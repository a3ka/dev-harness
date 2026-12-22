#!/usr/bin/env python3
"""267: census235 against a fixed historical ref-to-commit snapshot."""
import argparse
import json
from pathlib import Path
import subprocess
import sys
import types

import reference

HERE = Path(__file__).resolve().parent
ROOT = reference.ROOT
CARD = 'contracts/267-incr-okno-merge-base.md'
ZONES = {
    'architect': [CARD, 'fixtures/workshop_project/incr_merge_base_267/',
                  'fixtures/ci_gen_083/red_ci_a_083.sh', 'fixtures/charter_fast_113/'],
    'implementer': ['scripts/lib_incr.sh', 'scripts/check_charter.sh', 'scripts/check_zones.sh',
                    'scripts/check_ids.sh', 'scripts/check_protected.sh', 'scripts/run_ci_lane.sh'],
    'orchestrator': ['registry/ci-steps.tsv', 'registry/ci-zamery.tsv', '.github/workflows/ci.yml'],
}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    m = types.ModuleType('census235_267')
    m.__file__ = str(ROOT / 'fixtures/workshop_project/zakryt_spawn_235/context.py')
    exec(compile(reference.blob('fixtures/workshop_project/zakryt_spawn_235/context.py'), m.__file__, 'exec'), m.__dict__)
    m.ZONES = ZONES
    path = HERE / 'context.json'
    if args.write:
        pins = {tag: m.g('rev-parse', tag + '^{commit}').strip() for tag in m.frozen_tags()}
    else:
        payload = json.loads(path.read_text())
        pins = payload['pins']
    if not pins:
        raise RuntimeError('EMPTY_FROZEN_SNAPSHOT')
    original_g = m.g

    def pinned_git(*argv):
        rewritten = [next((oid + value[len(tag):] for tag, oid in pins.items()
                          if value == tag or value.startswith(tag + '^') or value.startswith(tag + ':')), value)
                     for value in argv]
        return original_g(*rewritten)

    m.g = pinned_git
    records, rows = m.census(list(pins))
    canonical = '\n'.join(row.replace('только 235; остальное неизменно',
        'только предмет 267; остальные обязательства сохранены') for row in rows) + '\n'
    begin, end = '<!-- BEGIN FROZEN CENSUS -->', '<!-- END FROZEN CENSUS -->'
    card = ROOT / CARD
    before, tail = card.read_text().split(begin, 1)
    _, after = tail.split(end, 1)
    if args.write:
        path.write_text(json.dumps({'base': reference.BASE, 'pins': pins, 'records': records}, ensure_ascii=False, indent=2) + '\n')
        (HERE / 'intersections.txt').write_text(canonical)
        card.write_text(before + begin + '\n' + canonical + end + after)
    elif payload['records'] != records or (HERE / 'intersections.txt').read_text() != canonical or tail.split(end, 1)[0] != '\n' + canonical:
        raise RuntimeError('FROZEN_CONTEXT_DRIFT')
    print('FROZEN_SOURCES', len(records), 'INTERSECTIONS', len(rows), 'PINNED_TAGS', len(pins))
    for row in records:
        if row['tag'] in ('frozen/contracts/083/3', 'frozen/contracts/113/1', 'frozen/contracts/087/2'):
            print('SOURCE', row['tag'], row['commit'], row['path'], row['sha256'])
            print('\n'.join(row['zones']))
    return 0


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except (OSError, RuntimeError, ValueError, subprocess.SubprocessError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        raise SystemExit(2)
