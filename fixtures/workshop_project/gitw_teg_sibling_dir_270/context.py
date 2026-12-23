#!/usr/bin/env python3
"""Reuse census235 on pinned commits; future tags never redefine this snapshot."""
import argparse
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import types

import reference

HERE = Path(__file__).resolve().parent
ROOT = reference.ROOT
CARD = 'contracts/270-gitw-teg-130-sibling-dir.md'
ZONES = {
    'architect': [CARD, 'fixtures/workshop_project/gitw_teg_sibling_dir_270/'],
    'implementer': ['scripts/gitw_teg_130.sh'],
    'orchestrator': ['registry/ci-steps.tsv', 'registry/ci-zamery.tsv', '.github/workflows/ci.yml'],
}
BEGIN, END = '<!-- BEGIN FROZEN CENSUS -->', '<!-- END FROZEN CENSUS -->'


def census_module(root):
    source = 'fixtures/workshop_project/zakryt_spawn_235/context.py'
    m = types.ModuleType('census235_270')
    m.__file__ = str(root / source)
    exec(compile(reference.pinned(source), m.__file__, 'exec'), m.__dict__)
    m.ZONES = ZONES
    return m


def census(root, pins):
    if not pins:
        raise RuntimeError('NOT_IMPLEMENTED: EMPTY_FROZEN_SNAPSHOT')
    m = census_module(root)
    original = m.g

    def pinned_git(*argv):
        rewritten = [next((oid + value[len(tag):] for tag, oid in pins.items()
                          if value == tag or value.startswith(tag + '^') or value.startswith(tag + ':')),
                         value) for value in argv]
        return original(*rewritten)

    m.g = pinned_git
    records, rows = m.census(list(pins))
    canonical = '\n'.join(row.replace('только 235; остальное неизменно',
        'только предмет 270; остальные обязательства сохранены') for row in rows) + '\n'
    if not any(row.startswith('ПЕРЕСЕЧЕНИЕ implementer: scripts/gitw_teg_130.sh — 130 ')
               for row in canonical.splitlines()):
        raise RuntimeError('NOT_IMPLEMENTED: REQUIRED_INTERSECTION_130')
    return records, rows, canonical


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--write', action='store_true')
    parser.add_argument('--future-refs', action='store_true')
    args = parser.parse_args()
    path = HERE / 'context.json'
    if args.write:
        m = census_module(ROOT)
        pins = {tag: m.g('rev-parse', tag + '^{commit}').strip() for tag in m.frozen_tags()}
    else:
        payload = json.loads(path.read_text())
        if payload['base'] != reference.BASE:
            raise RuntimeError('NOT_IMPLEMENTED: CENSUS_BASE_DRIFT')
        pins = payload['pins']
    records, rows, canonical = census(ROOT, pins)
    card = ROOT / CARD
    before, tail = card.read_text().split(BEGIN, 1)
    section, after = tail.split(END, 1)
    if args.write:
        path.write_text(json.dumps({'base': reference.BASE, 'pins': pins, 'records': records},
                                  ensure_ascii=False, indent=2) + '\n')
        (HERE / 'intersections.txt').write_text(canonical)
        card.write_text(before + BEGIN + '\n' + canonical + END + after)
    elif payload['records'] != records or (HERE / 'intersections.txt').read_text() != canonical \
            or section != '\n' + canonical:
        raise RuntimeError('FROZEN_CONTEXT_DRIFT')
    if args.future_refs:
        with tempfile.TemporaryDirectory(prefix='context270-', dir=str(ROOT / 'tmp/j')) as tmp:
            clone = Path(tmp) / 'repo'
            subprocess.run(['git', 'clone', '-q', '--shared', '--no-checkout', str(ROOT), str(clone)], check=True)
            baseline = census(clone, pins)
            for tag in ('frozen/contracts/270/999', 'frozen/contracts/999/999'):
                subprocess.run(['git', '-C', str(clone), 'update-ref', 'refs/tags/' + tag, reference.BASE], check=True)
            if baseline != census(clone, pins) or baseline != (records, rows, canonical):
                raise RuntimeError('FUTURE_REFS_CHANGED_SNAPSHOT')
            # Honest within-snapshot neighbor: altering a pinned source changes the census.
            altered = dict(pins)
            for tag in tuple(altered):
                if tag.startswith('frozen/contracts/130/'):
                    del altered[tag]
            try:
                census(clone, altered)
            except RuntimeError as error:
                if 'REQUIRED_INTERSECTION_130' not in str(error):
                    raise
            else:
                raise RuntimeError('PINNED_SOURCE_CONTROL_INSENSITIVE')
            print('FUTURE_REFS_UNCHANGED PINNED_SOURCE_CONTROL_RED')
    print('FROZEN_SOURCES', len(records), 'INTERSECTIONS', len(rows), 'PINNED_TAGS', len(pins))
    for record in records:
        if record['tag'].startswith('frozen/contracts/130/'):
            print('SOURCE', record['tag'], record['commit'], record['path'], record['sha256'])
            print('\n'.join(record['zones']))
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (RuntimeError, ValueError, KeyError, OSError, subprocess.SubprocessError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        sys.exit(2)
