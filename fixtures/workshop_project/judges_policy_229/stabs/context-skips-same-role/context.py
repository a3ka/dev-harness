#!/usr/bin/env python3
"""Latest-frozen overlap census; permanent regression cells use private Git worlds."""
import argparse
from pathlib import Path
import fnmatch
import re
import subprocess

ROOT = Path(__file__).resolve().parents[3]
CONTRACT = 'contracts/229-g1-g9-judges-policy.md'
ROLE = r'[A-Za-z0-9_-]+'


def git(root, *args):
    return subprocess.run(['git', '-C', str(root), *args], check=True,
                          capture_output=True, text=True).stdout


def zones(text):
    return {(role, path) for role, body in re.findall(r'^ЗОНА (' + ROLE + r'): (.*)$', text, re.M)
            for path in body.split()}


def overlaps(path, other):
    path, other = path.rstrip('/'), other.rstrip('/')
    return (path == other or path.startswith(other + '/') or other.startswith(path + '/')
            or fnmatch.fnmatchcase(path, other) or fnmatch.fnmatchcase(other, path))


def census(root, text):
    latest = {}
    for tag in git(root, 'tag', '-l', 'frozen/contracts/*').splitlines():
        match = re.fullmatch(r'frozen/contracts/(\d{3})/(\d+)', tag)
        if match:
            number, version = match.groups()
            if int(version) > latest.get(number, (0, ''))[0]:
                latest[number] = (int(version), tag)
    own = {(role, path) for role, path in zones(text) if not path.startswith('verdicts/')}
    found, checked = set(), 0
    for number, (_, tag) in sorted(latest.items()):
        if number == '229':
            continue
        names = [p for p in git(root, 'ls-tree', '-r', '--name-only', tag, 'contracts').splitlines()
                 if p.startswith('contracts/' + number + '-') and p.endswith('.md')]
        if len(names) != 1:
            raise RuntimeError('FROZEN_CONTRACT_AMBIGUOUS ' + tag)
        for name in names:
            checked += 1
            foreign = zones(git(root, 'show', tag + '^{commit}:' + name))
            found.update((role, path, number) for role, path in own
                         if any(overlaps(path, other) and role != author for author, other in foreign))
    if not checked:
        raise RuntimeError('EMPTY_FROZEN_SAMPLE')
    declared = set(re.findall(r'^ПЕРЕСЕЧЕНИЕ (' + ROLE + r'): ([^ ]+) — (\d{3}) ', text, re.M))
    return len(latest), checked, found, found - declared


def declaration(row):
    role, path, number = row
    return (f'ПЕРЕСЕЧЕНИЕ {role}: {path} — {number} только добавление адресного допуска '
            '229 v3 (если путь затрагивается); остальные обязательства сохранены')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--repo', type=Path, default=ROOT)
    parser.add_argument('--contract-ref')
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--emit', action='store_true')
    mode.add_argument('--write', action='store_true')
    args = parser.parse_args()
    if args.write and args.contract_ref:
        parser.error('--write requires the working contract')
    contract = args.repo / CONTRACT
    text = (git(args.repo, 'show', args.contract_ref + ':' + CONTRACT)
            if args.contract_ref else contract.read_text())
    frozen, checked, found, missing = census(args.repo, text)
    if args.emit:
        print('\n'.join(declaration(row) for row in sorted(found)))
        return 0
    if args.write and missing:
        before, after = text.split('\n## Проводка\n', 1)
        contract.write_text(before + '\n' + '\n'.join(declaration(row) for row in sorted(missing))
                            + '\n\n## Проводка\n' + after)
        print('ADDED', len(missing))
        return 0
    print('FROZEN', frozen, 'BLOBS', checked, 'OVERLAPS', len(found), 'MISSING', len(missing))
    for row in sorted(missing):
        print('MISSING', *row)
    return int(bool(missing))


if __name__ == '__main__':
    raise SystemExit(main())
