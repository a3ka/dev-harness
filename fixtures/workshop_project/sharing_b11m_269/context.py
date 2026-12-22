#!/usr/bin/env python3
"""Reuse census235, rewriting frozen refs to immutable commit IDs on all reads."""
import argparse
import importlib.util
import json
from pathlib import Path
import subprocess
import sys

import reference as ref

HERE = Path(__file__).resolve().parent
CARD = 'contracts/269-sharing-b11m-determinizm.md'
ZONES = {'architect': [CARD, 'fixtures/workshop_project/sharing_b11m_269/'],
         'implementer': [ref.BATTERY]}


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--write', action='store_true')
    args = p.parse_args()
    path = HERE / 'context.json'
    spec = importlib.util.spec_from_file_location('census235_269',
        ref.ROOT / 'fixtures/workshop_project/zakryt_spawn_235/context.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.ZONES = ZONES
    if args.write:
        pins = {t: module.g('rev-parse', t + '^{commit}').strip() for t in module.frozen_tags()}
    else:
        saved = json.loads(path.read_text())
        pins = saved['pins']
    if not pins:
        raise RuntimeError('EMPTY_FROZEN_SNAPSHOT')
    git = module.g

    def pinned(*argv):
        return git(*(next((oid + value[len(tag):] for tag, oid in pins.items()
                          if value == tag or value.startswith(tag + '^') or value.startswith(tag + ':')),
                         value) for value in argv))

    module.g = pinned
    records, rows = module.census(list(pins))
    canonical = '\n'.join(r.replace('только 235; остальное неизменно',
        'только предмет 269; остальные обязательства сохранены') for r in rows) + '\n'
    begin, end = '<!-- BEGIN FROZEN CENSUS -->', '<!-- END FROZEN CENSUS -->'
    card = ref.ROOT / CARD
    head, tail = card.read_text().split(begin)
    _, rest = tail.split(end)
    if args.write:
        path.write_text(json.dumps({'base': ref.BASE, 'pins': pins, 'records': records},
                                  ensure_ascii=False, indent=2) + '\n')
        (HERE / 'intersections.txt').write_text(canonical)
        card.write_text(head + begin + '\n' + canonical + end + rest)
    elif saved['records'] != records or (HERE / 'intersections.txt').read_text() != canonical or tail.split(end)[0] != '\n' + canonical:
        raise RuntimeError('FROZEN_CONTEXT_DRIFT')
    print('FROZEN_SOURCES', len(records), 'INTERSECTIONS', len(rows), 'PINNED_TAGS', len(pins))
    return 0


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        raise SystemExit(2)
