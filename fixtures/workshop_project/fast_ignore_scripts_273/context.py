#!/usr/bin/env python3
"""Historical frozen census via the existing 235 mechanism; no future-ref oracle."""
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
CONTRACT = ROOT / 'contracts/273-fast-ignore-scripts-v4.md'


def future_refs():
    scratch = ROOT / 'tmp/j'
    scratch.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='context273-', dir=scratch) as directory:
        clone = Path(directory) / 'repo'
        subprocess.run(['git', 'clone', '--local', '--no-hardlinks', '--no-checkout',
                        str(ROOT), str(clone)], check=True, capture_output=True)
        target = clone / HERE.relative_to(ROOT)
        shutil.copytree(HERE, target, ignore=shutil.ignore_patterns('__pycache__'))
        for source in (CONTRACT, HERE.parent / 'zakryt_spawn_235/context.py'):
            destination = clone / source.relative_to(ROOT)
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, destination)
        command = [sys.executable, '-B', str(target / 'context.py')]
        before = subprocess.run(command, cwd=clone, capture_output=True)
        snapshot = (target / 'context.json').read_bytes()
        if before.returncode:
            raise RuntimeError('FUTURE_REFS_CONTROL: ' + before.stderr.decode())
        for tag in ('frozen/contracts/273/99', 'frozen/contracts/999/99'):
            subprocess.run(['git', '-C', str(clone), 'tag', tag, 'HEAD'],
                           check=True, capture_output=True)
        after = subprocess.run(command, cwd=clone, capture_output=True)
        if (after.returncode or (before.stdout, before.stderr) != (after.stdout, after.stderr)
                or (target / 'context.json').read_bytes() != snapshot):
            raise RuntimeError('FUTURE_REFS_DRIFT')
        print(before.stdout.decode().strip())
        print('OWN_FUTURE_REF True FOREIGN_FUTURE_REF True')
    return 0


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--capture', action='store_true')
    p.add_argument('--render', action='store_true')
    p.add_argument('--future-refs', action='store_true')
    args = p.parse_args()
    if args.future_refs:
        return future_refs()
    spec = importlib.util.spec_from_file_location('census235_273', ROOT / 'fixtures/workshop_project/zakryt_spawn_235/context.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.ROOT = ROOT
    template = (HERE / 'contract.in').read_text()
    module.ZONES = {}
    for role, path, _ in module.zone_rows(template):
        module.ZONES.setdefault(role, []).append(path)
    path = HERE / 'context.json'
    if args.capture:
        tags = module.frozen_tags()
        if not tags:
            raise RuntimeError('EMPTY_FROZEN_CENSUS')
        records, rows = module.census(tags)
        rows = [row.replace('только 235', 'только 273') for row in rows]
        # Peeled historical commits, not tag-object authenticity. The delivered
        # clone may carry lightweight tags; no claim about origin is made here.
        commits = {tag: subprocess.check_output(['git', '-C', str(ROOT), 'rev-parse', tag + '^{commit}'], text=True).strip()
                   for tag in tags}
        data = {'tags': commits, 'records': records, 'rows': rows,
                'template_sha256': hashlib.sha256(template.encode()).hexdigest()}
        path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
    data = json.loads(path.read_text())
    if args.render:
        data['template_sha256'] = hashlib.sha256(template.encode()).hexdigest()
        path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
    if not data['records'] or not data['rows'] or not data['tags']:
        raise RuntimeError('EMPTY_PINNED_CONTEXT')
    original_git = module.g

    def pinned_git(*arguments):
        mapped = []
        for argument in arguments:
            ref, separator, suffix = argument.partition('^{commit}')
            mapped.append(data['tags'].get(ref, ref) + separator + suffix)
        return original_git(*mapped)

    module.g = pinned_git
    records, rows = module.census(data['tags'])
    rows = [row.replace('только 235', 'только 273') for row in rows]
    if records != data['records'] or rows != data['rows']:
        raise RuntimeError('PINNED_CENSUS_DRIFT')
    if data['template_sha256'] != hashlib.sha256(template.encode()).hexdigest():
        raise RuntimeError('TEMPLATE_DRIFT')
    rendered = template.replace('@@CENSUS@@', '<!-- BEGIN FROZEN CENSUS -->\n' + '\n'.join(rows) + '\n<!-- END FROZEN CENSUS -->')
    if args.capture or args.render:
        CONTRACT.write_text(rendered)
        (HERE / 'intersections.txt').write_text('\n'.join(rows) + '\n')
    if CONTRACT.read_text() != rendered or (HERE / 'intersections.txt').read_text() != '\n'.join(rows) + '\n':
        raise RuntimeError('GENERATED_CONTRACT_DRIFT')
    print('FROZEN_SOURCES', len(records), 'INTERSECTIONS', len(rows), 'PINNED_TAGS', len(data['tags']))
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        sys.exit(2)
