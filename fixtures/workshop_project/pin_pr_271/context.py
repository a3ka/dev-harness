#!/usr/bin/env python3
"""Reuse census235 from an immutable base, retaining exact source identities."""
import argparse
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import types

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BASE = '3748a7d41ea7e52811505006455f18645ebff1a4'
CARD = 'contracts/271-pin-pr-podgotovka.md'
BEGIN, END = '<!-- BEGIN FROZEN CENSUS -->', '<!-- END FROZEN CENSUS -->'
ZONES = {'architect': [CARD, 'fixtures/workshop_project/pin_pr_271/'],
         'implementer': ['scripts/prepare_pin_pr_271.sh', 'scripts/lib_pin_pr_271.py'],
         'orchestrator': ['registry/ci-steps.tsv', 'registry/ci-zamery.tsv', '.github/workflows/ci.yml']}


def git(*args, root=ROOT):
    return subprocess.check_output(['git', '-C', str(root), *args], text=True)


def census(pins, root=ROOT):
    if not pins:
        raise RuntimeError('NOT_IMPLEMENTED EMPTY_CONTEXT')
    source = git('show', BASE + ':fixtures/workshop_project/zakryt_spawn_235/context.py')
    module = types.ModuleType('census235_271')
    module.__file__ = str(ROOT / 'fixtures/workshop_project/zakryt_spawn_235/context.py')
    exec(compile(source, module.__file__, 'exec'), module.__dict__)
    module.ZONES = ZONES

    def pinned(*argv):
        rewritten = [next((oid + value[len(tag):] for tag, oid in pins.items()
                           if value == tag or value.startswith(tag + '^')), value) for value in argv]
        return git(*rewritten, root=root)

    module.g = pinned
    records, rows = module.census(list(pins))
    canonical = '\n'.join(row.replace('только 235; остальное неизменно',
        'только предмет 271; остальные обязательства сохранены') for row in rows) + '\n'
    return records, rows, canonical


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--write', action='store_true')
    parser.add_argument('--future-refs', action='store_true')
    args = parser.parse_args()
    path = HERE / 'context.json'
    if args.write:
        # Authoring-time census only. Persistent acceptance never selects live refs.
        tags = git('tag', '-l', 'frozen/contracts/*/*').splitlines()
        pins = {tag: git('rev-parse', tag + '^{commit}').strip() for tag in tags}
    else:
        saved = json.loads(path.read_text())
        if saved['base'] != BASE:
            raise RuntimeError('NOT_IMPLEMENTED BASE_DRIFT')
        pins = saved['pins']
    records, rows, canonical = census(pins)
    text = (ROOT / CARD).read_text()
    before, tail = text.split(BEGIN, 1)
    current, after = tail.split(END, 1)
    if args.write:
        path.write_text(json.dumps({'base': BASE, 'pins': pins, 'records': records},
                                   ensure_ascii=False, indent=2) + '\n')
        (HERE / 'intersections.txt').write_text(canonical)
        (ROOT / CARD).write_text(before + BEGIN + '\n' + canonical + END + after)
    elif saved['records'] != records or current != '\n' + canonical \
            or (HERE / 'intersections.txt').read_text() != canonical:
        raise RuntimeError('CONTEXT_DRIFT')
    if args.future_refs:
        temporary = ROOT / 'tmp/pin271'
        temporary.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(prefix='context-', dir=temporary) as directory:
            clone = Path(directory) / 'repository'
            subprocess.run(['git', 'clone', '-q', '--shared', '--no-checkout', str(ROOT), str(clone)], check=True)
            before_future = census(pins, clone)
            for tag in ('frozen/contracts/271/999', 'frozen/contracts/999/999'):
                git('update-ref', 'refs/tags/' + tag, BASE, root=clone)
            if census(pins, clone) != before_future or before_future != (records, rows, canonical):
                raise RuntimeError('FUTURE_REFS_CHANGED_CONTEXT')
            # Same in-boundary data, nonconforming snapshot identity must fail, not disappear.
            broken = dict(pins)
            first = records[0]['tag']
            broken[first] = '0' * 40
            try:
                census(broken, clone)
            except subprocess.CalledProcessError:
                pass
            else:
                raise RuntimeError('PINNED_SOURCE_CONTROL_INSENSITIVE')
        print('FUTURE_REFS_UNCHANGED PINNED_SOURCE_CONTROL_RED')
    print('FROZEN_SOURCES', len(records), 'INTERSECTIONS', len(rows), 'PINNED_TAGS', len(pins))
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as error:
        print('NOT_IMPLEMENTED: ' + str(error), file=sys.stderr)
        sys.exit(2)
