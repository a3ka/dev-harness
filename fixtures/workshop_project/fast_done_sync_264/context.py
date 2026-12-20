#!/usr/bin/env python3
"""Generate the contract census through the existing 235 mechanism, then pin history."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CONTRACT = ROOT / 'contracts/264-fast-done-sync-main-posle-accept.md'


def load():
    spec = importlib.util.spec_from_file_location('census235_264', ROOT / 'fixtures/workshop_project/zakryt_spawn_235/context.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.ZONES = {}
    for role, path, _ in module.zone_rows((HERE / 'contract.in').read_text()):
        module.ZONES.setdefault(role, []).append(path)
    return module


def g(repo, *args):
    return subprocess.check_output(['git', '-C', str(repo), *args], text=True)


def render(rows):
    return (HERE / 'contract.in').read_text().replace('@@CENSUS@@',
        '<!-- BEGIN FROZEN CENSUS -->\n' + '\n'.join(rows) + '\n<!-- END FROZEN CENSUS -->')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--capture', type=Path, help='One disposable SSH clone with authentic frozen tags')
    parser.add_argument('--render', action='store_true', help='Regenerate from the existing pinned snapshot')
    args = parser.parse_args()
    module = load()
    saved = HERE / 'context.json'
    if args.capture:
        source = args.capture.resolve()
        module.ROOT = source
        tags = module.frozen_tags()
        if not tags:
            raise RuntimeError('EMPTY_FROZEN_CENSUS')
        records, rows = module.census(tags)
        rows = [r.replace('только 235', 'только 264') for r in rows]
        # Do not freeze future additions as requirements of a historical snapshot.
        data = {'installation': g(source, 'rev-parse', 'HEAD').strip(),
                'tags': {t: g(source, 'rev-parse', t + '^{commit}').strip() for t in tags},
                'records': records, 'rows': rows,
                'template_sha256': hashlib.sha256((HERE / 'contract.in').read_bytes()).hexdigest()}
        saved.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
        (HERE / 'intersections.txt').write_text('\n'.join(rows) + '\n')
        # Whole-file generated artifact, not a second hand-maintained census.
        CONTRACT.write_text(render(rows))
    data = json.loads(saved.read_text())
    if args.render:
        data['template_sha256'] = hashlib.sha256((HERE / 'contract.in').read_bytes()).hexdigest()
        saved.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
        CONTRACT.write_text(render(data['rows']))
    if data['template_sha256'] != hashlib.sha256((HERE / 'contract.in').read_bytes()).hexdigest():
        raise RuntimeError('TEMPLATE_DRIFT')
    if not data['tags'] or not data['records'] or not data['rows']:
        raise RuntimeError('EMPTY_PINNED_CONTEXT')
    for tag, commit in data['tags'].items():
        if g(ROOT, 'rev-parse', tag + '^{commit}').strip() != commit:
            raise RuntimeError('PINNED_COMMIT_CHANGED ' + tag)
    module.ROOT = ROOT
    records, rows = module.census(data['tags'])
    rows = [r.replace('только 235', 'только 264') for r in rows]
    if records != data['records'] or rows != data['rows']:
        raise RuntimeError('PINNED_CENSUS_DRIFT')
    if CONTRACT.read_text() != render(rows):
        raise RuntimeError('GENERATED_CONTRACT_DRIFT')
    if (HERE / 'intersections.txt').read_text() != '\n'.join(rows) + '\n':
        raise RuntimeError('INTERSECTION_DRIFT')
    required = {('implementer', 'scripts/lib_fast_track.py', n) for n in ('258', '259')}
    required |= {('orchestrator', p, '235') for p in
                 ('.github/workflows/ci.yml', 'registry/ci-steps.tsv', 'registry/ci-zamery.tsv')}
    for role, path, n in required:
        line = f'ПЕРЕСЕЧЕНИЕ {role}: {path} — {n} только 264; остальное неизменно'
        if line not in rows:
            raise RuntimeError('REQUIRED_INTERSECTION_MISSING ' + line)
    print('FROZEN_SOURCES', len(records), 'INTERSECTIONS', len(rows), 'PINNED_TAGS', len(data['tags']))
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, ValueError, RuntimeError, subprocess.CalledProcessError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        sys.exit(2)
