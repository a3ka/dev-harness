#!/usr/bin/env python3
"""Исторический census 235, source@sha256 и генерируемая миграция канона 258."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BASE = 'd6d67eb96438a29330de040af55555eb391969dc'
CONTRACT = ROOT / 'contracts/259-fast-done-reviewer-verdikt.md'


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, file)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


adapter = load('context_adapter259', HERE / 'adapter.py')


def g(*args):
    p = subprocess.run(['git', '-C', str(ROOT), *args], capture_output=True)
    if p.returncode:
        raise RuntimeError('NOT_IMPLEMENTED: historical Git context')
    return p.stdout.decode()


def replace(text, label, body):
    start, end = '<!-- BEGIN ' + label + ' -->', '<!-- END ' + label + ' -->'
    left, rest = text.split(start, 1)
    _, right = rest.split(end, 1)
    return left + start + '\n' + body + '\n' + end + right


def role_requests():
    norms = json.loads((HERE.parent / 'fast_track_258/norms.json').read_text())
    rows = []
    for key, before in norms.items():
        after = adapter.migrated_norm(before)
        if after != before:
            rows.append('### ' + key + '\n\nЗаменить весь блок FAST-TRACK R-1012 на первый абзац следующего канона; R-1018/таблица остаются прежними:\n\n' + after)
    if len(rows) != 2:
        raise RuntimeError('ROLE_REQUEST_COUNT')
    return '\n\n'.join(rows)


def source():
    paths = ('scripts/lib_fast_track.py', 'scripts/done_contract.sh', 'config/done_forms.json',
             'scripts/judge_gate.sh', 'scripts/check_sud_model.sh', 'roles/reviewer.md',
             'roles/orchestrator.md', 'fixtures/workshop_project/fast_track_258/probe.py',
             'fixtures/workshop_project/fast_track_258/model.py',
             'fixtures/workshop_project/fast_track_258/context.json')
    return [{'commit': BASE, 'path': p, 'sha256': hashlib.sha256(g('show', BASE + ':' + p).encode()).hexdigest()} for p in paths]


def catalog():
    cases = load('cases_context259', HERE / 'cases.py')
    stabs = load('stabs_context259', HERE / 'stabs.py')
    return {'cells': cases.CELLS, 'stabs': stabs.LINKS, 'before_red': sorted(cases.BEFORE_CELLS),
            'honest_neighbors': cases.NEIGHBORS}


def capture_tags():
    # Frozen на боковой ветке может отсутствовать среди предков BASE.
    # Наследуем известные refs из committed снимка 258, затем добавляем
    # предков BASE (включая заморозки самой 258 после её снимка).
    tags = set(json.loads(g('show', BASE + ':fixtures/workshop_project/fast_track_258/context.json'))['tags'])
    for tag in g('tag', '-l', 'frozen/contracts/*/*').splitlines():
        commit = g('rev-parse', tag + '^{commit}').strip()
        p = subprocess.run(['git', '-C', str(ROOT), 'merge-base', '--is-ancestor', commit, BASE], capture_output=True)
        if p.returncode == 0:
            tags.add(tag)
    if not tags:
        raise RuntimeError('EMPTY_FROZEN_SAMPLE')
    return sorted(tags)


def forward():
    # Same isolated future-tag proof as family 266; never touch installation refs.
    scratch = ROOT / 'tmp/j'
    scratch.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='forward259-', dir=scratch) as directory:
        clone = Path(directory) / 'repo'
        subprocess.run(['git', 'clone', '--local', '--no-hardlinks', '--no-checkout',
                        str(ROOT), str(clone)], check=True, capture_output=True)
        target = clone / HERE.relative_to(ROOT)
        shutil.copytree(HERE, target, ignore=shutil.ignore_patterns('ci_context_v3', '__pycache__'))
        for path in (CONTRACT, HERE.parent / 'fast_track_258/norms.json',
                     HERE.parent / 'zakryt_spawn_235/context.py'):
            destination = clone / path.relative_to(ROOT)
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(path, destination)
        command = [sys.executable, '-B', str(target / 'context.py')]
        before = subprocess.run(command, cwd=clone, capture_output=True)
        if before.returncode:
            raise RuntimeError('FORWARD_CONTROL: ' + before.stderr.decode())
        snapshot = (target / 'context.json').read_bytes()
        for tag in ('frozen/contracts/259/99', 'frozen/contracts/777/99'):
            subprocess.run(['git', '-C', str(clone), 'tag', tag, 'HEAD'],
                           check=True, capture_output=True)
        after = subprocess.run(command, cwd=clone, capture_output=True)
        if after.returncode or (after.stdout, after.stderr) != (before.stdout, before.stderr) or (target / 'context.json').read_bytes() != snapshot:
            raise RuntimeError('FUTURE_TAG_DRIFT')
        print(before.stdout.decode().strip())
        print('HISTORICAL_CONTROL True OWN_FUTURE_TAG True FOREIGN_FUTURE_TAG True')
    return 0


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--capture', action='store_true')
    parser.add_argument('--refresh-258', action='store_true')
    parser.add_argument('--refresh-catalog', action='store_true',
                        help='Обновить только каталог рабочих клеток, не frozen/source-снимок')
    parser.add_argument('--forward', action='store_true')
    args = parser.parse_args()
    if args.forward:
        return forward()
    module = load('census235_259', ROOT / 'fixtures/workshop_project/zakryt_spawn_235/context.py')
    module.ZONES = {}
    for role, path, _ in module.zone_rows(CONTRACT.read_text()):
        module.ZONES.setdefault(role, []).append(path)
    saved_path = HERE / 'context.json'
    if args.capture:
        tags = capture_tags()
        records, rows = module.census(tags)
        rows = [r.replace('только 235', 'только 259') for r in rows]
        data = {'base': BASE, 'tags': {t: g('rev-parse', t + '^{commit}').strip() for t in tags},
                'records': records, 'rows': rows, 'sources': source(), 'catalog': catalog()}
        saved_path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
        (HERE / 'intersections.txt').write_text('\n'.join(rows) + '\n')
        text = replace(CONTRACT.read_text(), 'FROZEN CENSUS', '\n'.join(rows))
        CONTRACT.write_text(replace(text, 'ROLE REQUESTS', role_requests()))
    data = json.loads(saved_path.read_text())
    if args.refresh_catalog:
        data['catalog'] = catalog()
        saved_path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
    if not data['tags']:
        raise RuntimeError('EMPTY_FROZEN_SAMPLE')
    for tag, commit in data['tags'].items():
        if g('rev-parse', tag + '^{commit}').strip() != commit:
            raise RuntimeError('PINNED_REF_CHANGED')
    records, rows = module.census(data['tags'])
    rows = [r.replace('только 235', 'только 259') for r in rows]
    current = {'base': BASE, 'tags': data['tags'], 'records': records, 'rows': rows, 'sources': source(), 'catalog': catalog()}
    if json.loads(json.dumps(current)) != data:
        raise RuntimeError('PINNED_CONTEXT_DRIFT')
    actual = [r for r in CONTRACT.read_text().splitlines() if r.startswith('ПЕРЕСЕЧЕНИЕ ')]
    if actual != rows or not rows:
        raise RuntimeError('INTERSECTION_DRIFT')
    if CONTRACT.read_text().split('<!-- BEGIN ROLE REQUESTS -->')[1].split('<!-- END ROLE REQUESTS -->')[0] != '\n' + role_requests() + '\n':
        raise RuntimeError('ROLE_REQUEST_DRIFT')
    if args.refresh_258:
        sys.path.insert(0, str(HERE.parent / 'fast_track_258'))
        old = load('context258_refresh259', HERE.parent / 'fast_track_258/context.py')
        (HERE.parent / 'fast_track_258/source.json').write_text(json.dumps(old.source(), ensure_ascii=False, indent=2) + '\n')
    print('FROZEN', len(data['tags']), 'INTERSECTIONS', len(rows), 'CELLS', len(catalog()['cells']), 'STABS', len(catalog()['stabs']))
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (RuntimeError, ValueError, OSError, subprocess.CalledProcessError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        sys.exit(2)
