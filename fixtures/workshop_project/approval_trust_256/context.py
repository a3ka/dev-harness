#!/usr/bin/env python3
"""Однократный capture источников; последующие проверки не смотрят живые refs."""
import argparse
import fnmatch
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import build
from probe import CELLS

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CONTRACT = 'contracts/256-door-187a-approval-trust.md'
BEGIN, END = '<!-- BEGIN FROZEN CENSUS -->', '<!-- END FROZEN CENSUS -->'
PIN = '0609cecf3417a7b66cdc3d4597e5ab56271a40ca'
CANON_HASH = 'ff2d895d7edd65a731a2b9fc1a07e4eda5a7ed3a9fd0ed48365236418ea32ced'
INPUTS = (build.SUBJECT, 'scripts/profile_resolver.sh',
          'contracts/187-arhitektura-v-processe.md',
          'contracts/226-arch-door-profile-key.md', 'contracts/252-architecture-actors.md')
PIN_INPUTS = ('tooling/checks/cli.js', 'tooling/checks/approval-channel.js',
              'tooling/checks/approvals.js', 'tooling/checks/test/approval-channel.test.js',
              'governance/decisions/approval-trust-source.json', 'package.json')


def git(root, *args):
    p = subprocess.run(['git', '-C', str(root), *args], check=True, capture_output=True)
    return p.stdout


def record(root, commit, path):
    raw = git(root, 'show', commit + ':' + path)
    return {'commit': commit, 'path': path,
            'blob': git(root, 'rev-parse', commit + ':' + path).decode().strip(),
            'sha256': hashlib.sha256(raw).hexdigest()}


def zones(text):
    return {(role, path) for role, body in re.findall(r'^ЗОНА ([^: ]+): (.*)$', text, re.M)
            for path in body.split() if not path.startswith('verdicts/')}


def overlap(a, b):
    a, b = a.rstrip('/'), b.rstrip('/')
    return (a == b or a.startswith(b + '/') or b.startswith(a + '/')
            or fnmatch.fnmatchcase(a, b) or fnmatch.fnmatchcase(b, a))


def rows(records, text):
    result = set()
    for item in records:
        body = git(ROOT, 'show', item['commit'] + ':' + item['path']).decode()
        for role, path in zones(text):
            if any(overlap(path, other) for _, other in zones(body)):
                result.add(f'ПЕРЕСЕЧЕНИЕ {role}: {path} — {item["number"]} только транспорт доверия 256; чужие строки и обязательства сохраняются')
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--capture', type=Path, help='Installed immutable model source, only for initial capture')
    parser.add_argument('--refresh-catalog', action='store_true',
                        help='Refresh only cells/links; keep captured pin and frozen census')
    args = parser.parse_args()
    contract = ROOT / CONTRACT
    text = contract.read_text()
    source = {'base': build.BASE, 'inputs': [record(ROOT, build.BASE, path) for path in INPUTS],
              'cells': {name: list(value) for name, value in CELLS.items()},
              'links': {name: list(value) for name, value in build.LINKS.items()}}
    if args.capture:
        source['pin'] = [record(args.capture, PIN, path) for path in PIN_INPUTS]
        (HERE / 'source.json').write_text(json.dumps(source, ensure_ascii=False, indent=2) + '\n')
        latest = {}
        for tag in git(ROOT, 'tag', '-l', 'frozen/contracts/*').decode().splitlines():
            m = re.fullmatch(r'frozen/contracts/(\d{3})/([1-9][0-9]*)', tag)
            if m:
                number, version = m.groups()
                if int(version) > latest.get(number, (0, ''))[0]:
                    latest[number] = int(version), tag
        if not latest:
            raise RuntimeError('EMPTY_FROZEN_SAMPLE')
        records = []
        for number, (_, tag) in sorted(latest.items()):
            if number == '256':
                continue
            commit = git(ROOT, 'rev-parse', tag + '^{commit}').decode().strip()
            names = [name for name in git(ROOT, 'ls-tree', '-r', '--name-only', commit, 'contracts').decode().splitlines()
                     if re.fullmatch('contracts/' + number + r'-[^/]+\.md', name)]
            if len(names) != 1:
                raise RuntimeError('FROZEN_CONTRACT_AMBIGUOUS ' + tag)
            body = git(ROOT, 'show', commit + ':' + names[0]).decode()
            if any(overlap(a, b) for _, a in zones(text) for _, b in zones(body)):
                records.append(dict(record(ROOT, commit, names[0]), number=number, ref=tag))
        context = {'frozen_sample': len(latest), 'sources': records}
        (HERE / 'context.json').write_text(json.dumps(context, ensure_ascii=False, indent=2) + '\n')
        before, after = text.split(BEGIN)[0], text.split(END)[1]
        contract.write_text(before + BEGIN + '\n' + '\n'.join(sorted(rows(records, text))) + '\n' + END + after)
    if args.refresh_catalog:
        saved = json.loads((HERE / 'source.json').read_text())
        saved.update(cells=source['cells'], links=source['links'])
        (HERE / 'source.json').write_text(json.dumps(saved, ensure_ascii=False, indent=2) + '\n')
    saved = json.loads((HERE / 'source.json').read_text())
    if {key: value for key, value in saved.items() if key != 'pin'} != {key: value for key, value in source.items() if key != 'pin'}:
        raise RuntimeError('SOURCE_CATALOG_DRIFT')
    if len(saved['pin']) != len(PIN_INPUTS) or any(row['commit'] != PIN for row in saved['pin']):
        raise RuntimeError('PIN_SOURCE_DRIFT')
    if hashlib.sha256((HERE / 'approval-channel.js').read_bytes()).hexdigest() != CANON_HASH:
        raise RuntimeError('CANON_BYTES_DRIFT')
    if next(row['sha256'] for row in saved['pin'] if row['path'].endswith('/approval-channel.js')) != CANON_HASH:
        raise RuntimeError('CANON_SOURCE_DRIFT')
    context = json.loads((HERE / 'context.json').read_text())
    for item in context['sources']:
        if any(record(ROOT, item['commit'], item['path'])[key] != item[key] for key in ('blob', 'sha256')):
            raise RuntimeError('CONTEXT_DRIFT ' + item['path'])
    expected = rows(context['sources'], contract.read_text())
    declared = {line for line in contract.read_text().splitlines() if line.startswith('ПЕРЕСЕЧЕНИЕ ')}
    missing, extra = expected - declared, declared - expected
    print('FROZEN', context['frozen_sample'], 'SOURCES', len(context['sources']),
          'INTERSECTIONS', len(expected), 'MISSING', len(missing), 'EXTRA', len(extra))
    for line in sorted(missing | extra):
        print(line)
    if not expected or not context['sources']:
        raise RuntimeError('EMPTY_CENSUS')
    return int(bool(missing or extra))


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        sys.exit(2)
