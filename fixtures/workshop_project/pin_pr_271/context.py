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


class ContextDrift(RuntimeError):
    pass


def require_snapshot(expected, actual):
    if actual != expected:
        raise ContextDrift('CONTEXT_DRIFT')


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
    else:
        require_snapshot((saved['records'], '\n' + canonical, canonical),
                         (records, current, (HERE / 'intersections.txt').read_text()))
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
            # A real, conforming neighbor selects the previous frozen version
            # already INSIDE the saved boundary. All objects and sources exist.
            latest, previous = 'frozen/contracts/186/3', 'frozen/contracts/186/2'
            neighbor = dict(pins)
            del neighbor[latest]
            neighbor_result = census(neighbor, clone)
            selected = [record for record in neighbor_result[0] if record['tag'] == previous]
            if len(selected) != 1 or selected[0]['commit'] != pins[previous] \
                    or neighbor_result == before_future:
                raise RuntimeError('HONEST_NEIGHBOR_INSENSITIVE')
            print('HONEST_NEIGHBOR', previous, selected[0]['commit'], selected[0]['sha256'])
            # Rebinding a pinned source to a DIFFERENT EXISTING frozen commit
            # is a subject mismatch, not a missing-object/system failure.
            altered = dict(pins)
            altered[latest] = pins[previous]
            altered_result = census(altered, clone)
            try:
                require_snapshot(before_future, altered_result)
            except ContextDrift as error:
                print('PINNED_SOURCE_CONTROL_RED', str(error))
            else:
                raise RuntimeError('PINNED_SOURCE_CONTROL_INSENSITIVE')
        print('FUTURE_REFS_UNCHANGED')
    print('FROZEN_SOURCES', len(records), 'INTERSECTIONS', len(rows), 'PINNED_TAGS', len(pins))
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except ContextDrift as error:
        print(str(error), file=sys.stderr)
        sys.exit(1)
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as error:
        print('NOT_IMPLEMENTED: ' + str(error), file=sys.stderr)
        sys.exit(2)
