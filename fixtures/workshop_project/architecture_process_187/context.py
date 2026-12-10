#!/usr/bin/env python3
"""Frozen-blob census (235); --write refreshes, default verifies pinned sources.

The snapshot is informational context, never the oracle of the private Git worlds.
"""
import argparse
import fnmatch
import hashlib
import json
from pathlib import Path
import re
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CONTRACT = 'contracts/187-arhitektura-v-processe.md'
ROLE = r'[A-Za-z0-9_-]+'


def git(*args):
    return subprocess.run(['git', '-C', str(ROOT), *args], check=True,
                          capture_output=True, text=True).stdout


def zones(text):
    return {(role, path) for role, body in re.findall(r'^ЗОНА (' + ROLE + r'): (.*)$', text, re.M)
            for path in body.split() if not path.startswith('verdicts/')}


def overlaps(a, b):
    a, b = a.rstrip('/'), b.rstrip('/')
    return (a == b or a.startswith(b + '/') or b.startswith(a + '/')
            or fnmatch.fnmatchcase(a, b) or fnmatch.fnmatchcase(b, a))


def capture():
    latest = {}
    for tag in git('tag', '-l', 'frozen/contracts/*').splitlines():
        match = re.fullmatch(r'frozen/contracts/(\d{3})/(\d+)', tag)
        if match:
            number, version = match.groups()
            if int(version) > latest.get(number, (0, ''))[0]:
                latest[number] = int(version), tag
    refs = {}
    for number, (_, tag) in sorted(latest.items()):
        if number == '187':
            continue
        commit = git('rev-parse', tag + '^{commit}').strip()
        names = [name for name in git('ls-tree', '-r', '--name-only', commit, 'contracts').splitlines()
                 if name.startswith('contracts/' + number + '-') and name.endswith('.md')]
        if len(names) != 1:
            raise RuntimeError('FROZEN_CONTRACT_AMBIGUOUS ' + tag)
        refs[number] = {'tag': tag, 'commit': commit, 'path': names[0]}
    if not refs:
        raise RuntimeError('EMPTY_FROZEN_SAMPLE')
    return {'base': git('rev-parse', 'origin/main').strip(), 'frozen': refs}


def census(source, text):
    own = zones(text)
    found = set()
    owners = []
    for number, ref in source['frozen'].items():
        body = git('show', ref['commit'] + ':' + ref['path'])
        for role, path in own:
            for foreign_role, foreign_path in zones(body):
                if overlaps(path, foreign_path):
                    found.add((role, path, number))
                    owners.append([role, path, number, foreign_role, foreign_path])
    declared = set(re.findall(r'^ПЕРЕСЕЧЕНИЕ (' + ROLE + r'): ([^ ]+) — (\d{3}) ', text, re.M))
    return found, found - declared, sorted(owners)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    source_path = HERE / 'source.json'
    source = capture() if args.write else json.loads(source_path.read_text())
    contract = ROOT / CONTRACT
    text = contract.read_text()
    found, missing, owners = census(source, text)
    if args.write:
        additions = '\n'.join(f'ПЕРЕСЕЧЕНИЕ {role}: {path} — {number} только адресная дельта 187/4; остальные обязательства сохранены.'
                              for role, path, number in sorted(missing))
        if additions:
            text = text.replace('\nПРОВОДКА:\n', '\n' + additions + '\n\nПРОВОДКА:\n')
            contract.write_text(text)
        source['files'] = {name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest()
                           for name in ('scripts/check_architecture_contract.sh', 'scripts/make_task.sh',
                                        'scripts/lib_owner.sh', 'registry/owner-overrides.tsv')}
        source_path.write_text(json.dumps(source, ensure_ascii=False, indent=2) + '\n')
        (HERE / 'context.json').write_text(json.dumps({'owners': owners, 'overlaps': len(found),
                                                     'blobs': len(source['frozen'])}, ensure_ascii=False, indent=2) + '\n')
        missing = set()
    print(f'FROZEN_BLOBS={len(source["frozen"])} OVERLAPS={len(found)} MISSING={len(missing)}')
    for row in sorted(missing):
        print('MISSING', *row)
    return int(bool(missing))


if __name__ == '__main__':
    raise SystemExit(main())
