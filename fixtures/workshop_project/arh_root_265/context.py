#!/usr/bin/env python3
"""265: reuse census 235 on an explicit historical ref->commit snapshot."""
import argparse
import json
from pathlib import Path
import subprocess
import sys
import types

import reference

HERE = Path(__file__).resolve().parent
ROOT = reference.ROOT
CARD = 'contracts/265-arh-model-registry-root.md'
ZONES = {
    'architect': [CARD, 'fixtures/workshop_project/arh_root_265/'],
    'implementer': ['scripts/architecture_object.py'],
    'orchestrator': ['registry/ci-steps.tsv', 'registry/ci-zamery.tsv', '.github/workflows/ci.yml'],
}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--write', action='store_true')
    a = parser.parse_args()
    m = types.ModuleType('census235_265')
    m.__file__ = str(ROOT / 'fixtures/workshop_project/zakryt_spawn_235/context.py')
    exec(compile(reference.blob('fixtures/workshop_project/zakryt_spawn_235/context.py'), m.__file__, 'exec'), m.__dict__)
    m.ZONES = ZONES
    path = HERE / 'context.json'
    if a.write:
        refs = m.frozen_tags()
        pins = {tag: m.g('rev-parse', tag + '^{commit}').strip() for tag in refs}
    else:
        payload = json.loads(path.read_text())
        pins = payload['pins']
    if not pins:
        raise RuntimeError('EMPTY_FROZEN_SNAPSHOT')
    # census calls genuine git show <tag>^{commit}:path; resolve pinned refs to
    # commits so later own/foreign tags cannot silently amend the old oracle.
    original_g = m.g
    def pinned_git(*args):
        rewritten = [next((oid + value[len(tag):] for tag, oid in pins.items()
                          if value == tag or value.startswith(tag + '^') or value.startswith(tag + ':')), value)
                     for value in args]
        return original_g(*rewritten)
    m.g = pinned_git
    records, raw = m.census(list(pins))
    canonical = '\n'.join(r.replace('только 235; остальное неизменно',
        'только предмет 265; остальные обязательства сохранены') for r in raw) + '\n'
    begin, end = '<!-- BEGIN FROZEN CENSUS -->', '<!-- END FROZEN CENSUS -->'
    card = ROOT / CARD
    before, tail = card.read_text().split(begin, 1)
    _, after = tail.split(end, 1)
    if a.write:
        path.write_text(json.dumps({'base': reference.BASE, 'pins': pins, 'records': records}, ensure_ascii=False, indent=2) + '\n')
        (HERE / 'intersections.txt').write_text(canonical)
        card.write_text(before + begin + '\n' + canonical + end + after)
    elif payload['records'] != records or (HERE / 'intersections.txt').read_text() != canonical or tail.split(end, 1)[0] != '\n' + canonical:
        raise RuntimeError('FROZEN_CONTEXT_DRIFT')
    print('FROZEN_SOURCES', len(records), 'INTERSECTIONS', len(raw), 'PINNED_TAGS', len(pins))
    for r in records:
        if any('scripts/architecture_object.py' in z for z in r['zones']):
            print('SOURCE', r['tag'], r['commit'], r['path'], r['sha256'])
            print('\n'.join(r['zones']))
    return 0


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except (OSError, RuntimeError, ValueError, subprocess.SubprocessError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        raise SystemExit(2)
