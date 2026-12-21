#!/usr/bin/env python3
"""266: census 235 on an explicit historical ref-to-commit snapshot."""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import types

sys.dont_write_bytecode = True
import reference

HERE, ROOT = reference.HERE, reference.ROOT
CARD = 'contracts/266-sudi-kvota-imenovannyj-otkaz.md'
ZONES = {
    'architect': [CARD, 'fixtures/workshop_project/sudi_kvota_266/'],
    'implementer': ['.omp/extensions/fallback-route.ts'],
    'orchestrator': ['roles/orchestrator.md', '.omp/agents/orchestrator.md',
                     'registry/ci-steps.tsv', 'registry/ci-zamery.tsv', '.github/workflows/ci.yml'],
}


def forward():
    (ROOT / 'tmp/j').mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='forward266-', dir=ROOT / 'tmp/j') as directory:
        clone = Path(directory) / 'repo'
        subprocess.run(['git', 'clone', '--local', '--no-hardlinks', '--no-checkout', str(ROOT), str(clone)], check=True, capture_output=True)
        target = clone / 'fixtures/workshop_project/sudi_kvota_266'
        shutil.copytree(HERE, target)
        (clone / 'contracts').mkdir()
        shutil.copyfile(ROOT / CARD, clone / CARD)
        command = [sys.executable, '-B', str(target / 'context.py')]
        env = {**os.environ, 'PYTHONDONTWRITEBYTECODE': '1'}
        before = subprocess.run(command, cwd=clone, env=env, capture_output=True)
        if before.returncode:
            raise RuntimeError('FORWARD_CONTROL: ' + before.stderr.decode())
        snapshot = (target / 'context.json').read_bytes()
        for tag in ('frozen/contracts/266/99', 'frozen/contracts/777/99'):
            subprocess.run(['git', '-C', str(clone), 'tag', tag, 'HEAD'], check=True, capture_output=True)
        after = subprocess.run(command, cwd=clone, env=env, capture_output=True)
        if after.returncode or (after.stdout, after.stderr) != (before.stdout, before.stderr) or (target / 'context.json').read_bytes() != snapshot:
            raise RuntimeError('FUTURE_TAG_DRIFT')
        print(before.stdout.decode().strip())
        print('HISTORICAL_CONTROL True OWN_FUTURE_TAG True FOREIGN_FUTURE_TAG True')
    return 0


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--write', action='store_true')
    parser.add_argument('--forward', action='store_true')
    args = parser.parse_args()
    if args.forward:
        return forward()
    module = types.ModuleType('census235_266')
    path = 'fixtures/workshop_project/zakryt_spawn_235/context.py'
    module.__file__ = str(ROOT / path)
    exec(compile(reference.blob(path), module.__file__, 'exec'), module.__dict__)
    module.ZONES = ZONES
    payload_path = HERE / 'context.json'
    if args.write:
        pins = {tag: module.g('rev-parse', tag + '^{commit}').strip() for tag in module.frozen_tags()}
    else:
        payload = json.loads(payload_path.read_text())
        pins = payload['pins']
    if not pins:
        raise RuntimeError('EMPTY_FROZEN_SNAPSHOT')
    import jsonschema
    jsonschema.validate(pins, {'type': 'object', 'minProperties': 1,
        'patternProperties': {r'^frozen/contracts/[0-9]{3}/[1-9][0-9]*$': {'type': 'string', 'pattern': '^[0-9a-f]{40}$'}},
        'additionalProperties': False})
    original_git = module.g
    def pinned_git(*arguments):
        rewritten = [next((oid + value[len(tag):] for tag, oid in pins.items()
                          if value == tag or value.startswith(tag + '^') or value.startswith(tag + ':')), value)
                     for value in arguments]
        return original_git(*rewritten)
    module.g = pinned_git
    records, raw = module.census(list(pins))
    canonical = '\n'.join(row.replace('только 235; остальное неизменно',
        'только предмет 266; остальные обязательства сохранены') for row in raw) + '\n'
    begin, end = '<!-- BEGIN FROZEN CENSUS -->', '<!-- END FROZEN CENSUS -->'
    card = ROOT / CARD
    prefix, tail = card.read_text().split(begin, 1)
    _, suffix = tail.split(end, 1)
    if args.write:
        payload_path.write_text(json.dumps({'base': reference.BASE, 'pins': pins, 'records': records}, ensure_ascii=False, indent=2) + '\n')
        (HERE / 'intersections.txt').write_text(canonical)
        card.write_text(prefix + begin + '\n' + canonical + end + suffix)
    elif payload['records'] != records or (HERE / 'intersections.txt').read_text() != canonical or tail.split(end, 1)[0] != '\n' + canonical:
        raise RuntimeError('FROZEN_CONTEXT_DRIFT')
    print('FROZEN_SOURCES', len(records), 'INTERSECTIONS', len(raw), 'PINNED_TAGS', len(pins))
    for record in records:
        if any('fallback-route.ts' in zone for zone in record['zones']):
            print('SOURCE', record['tag'], record['commit'], record['path'], record['sha256'])
    return 0


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        raise SystemExit(2)
