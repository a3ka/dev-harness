#!/usr/bin/env python3
"""Reuse census235 against immutable commit:path, never future installation tags."""
import argparse
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import types

import reference
import worlds

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CARD = 'contracts/268-fast-sudja-slitaya-golova.md'
ZONES = {
    'architect': [CARD, 'fixtures/workshop_project/fast_sudja_slitaya_268/'],
    'implementer': ['scripts/lib_fast_track.py', 'scripts/zamok_predmeta.sh'],
    'orchestrator': ['registry/ci-steps.tsv', 'registry/ci-zamery.tsv', '.github/workflows/ci.yml'],
}


def future_refs():
    with tempfile.TemporaryDirectory(prefix='context268-', dir=str(ROOT / 'tmp/j')) as tmp:
        clone = Path(tmp) / 'repo'
        p = worlds.run(['git', 'clone', '--local', '--no-hardlinks', '-q', ROOT, clone])
        if p.returncode:
            raise RuntimeError('CONTEXT_CLONE')
        relative = HERE.relative_to(ROOT)
        shutil.copytree(HERE, clone / relative, dirs_exist_ok=True)
        shutil.copyfile(ROOT / CARD, clone / CARD)
        argv = ['python3', '-B', clone / relative / 'context.py']
        env = worlds.environment()
        first = worlds.run(argv, env)
        worlds.git(clone, 'tag', 'frozen/contracts/268/99')
        worlds.git(clone, 'tag', 'frozen/contracts/999/99')
        second = worlds.run(argv, env)
        if first.returncode or second.returncode or first.stdout != second.stdout or first.stderr != second.stderr:
            raise RuntimeError('FUTURE_CONTEXT_DRIFT')
        print('FUTURE_REFS_UNCHANGED')
    return 0


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--write', action='store_true')
    parser.add_argument('--future-refs', action='store_true')
    args = parser.parse_args()
    if args.future_refs:
        return future_refs()
    m = types.ModuleType('census235_268')
    source = 'fixtures/workshop_project/zakryt_spawn_235/context.py'
    p = worlds.run(['git', '-C', ROOT, 'show', reference.BASE + ':' + source])
    if p.returncode:
        raise RuntimeError('NOT_IMPLEMENTED: CENSUS_ANCHOR')
    m.__file__ = str(ROOT / source)
    exec(compile(p.stdout, m.__file__, 'exec'), m.__dict__)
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
        'только предмет 268; остальные обязательства сохранены') for row in rows) + '\n'
    begin, end = '<!-- BEGIN FROZEN CENSUS -->', '<!-- END FROZEN CENSUS -->'
    card = ROOT / CARD
    before, tail = card.read_text().split(begin, 1)
    _, after = tail.split(end, 1)
    if args.write:
        path.write_text(json.dumps({'base': reference.BASE, 'pins': pins, 'records': records},
                                   ensure_ascii=False, indent=2) + '\n')
        (HERE / 'intersections.txt').write_text(canonical)
        card.write_text(before + begin + '\n' + canonical + end + after)
    elif payload['records'] != records or (HERE / 'intersections.txt').read_text() != canonical \
            or tail.split(end, 1)[0] != '\n' + canonical:
        raise RuntimeError('FROZEN_CONTEXT_DRIFT')
    required = {('scripts/lib_fast_track.py', n) for n in ('258', '259', '264')}
    required.add(('scripts/zamok_predmeta.sh', '258'))
    for path, number in required:
        prefix = f'ПЕРЕСЕЧЕНИЕ implementer: {path} — {number} '
        if not any(row.startswith(prefix) for row in canonical.splitlines()):
            raise RuntimeError('REQUIRED_INTERSECTION_MISSING ' + prefix)
    print('FROZEN_SOURCES', len(records), 'INTERSECTIONS', len(rows), 'PINNED_TAGS', len(pins))
    for record in records:
        if record['tag'] in ('frozen/contracts/258/2', 'frozen/contracts/259/2', 'frozen/contracts/264/1'):
            print('SOURCE', record['tag'], record['commit'], record['path'], record['sha256'])
            print('\n'.join(record['zones']))
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        sys.exit(2)
