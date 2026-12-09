#!/usr/bin/env python3
"""248: symmetric zone census from immutable highest-frozen snapshot, plus draft 247.

--capture is an authoring operation. Ordinary checks never rescan future refs.
"""
import argparse
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CONTRACT = 'contracts/248-done-perenos-obekta-sudej.md'
DRAFT247 = 'db3b81eeb90fd8c6c38a7c29121058e36244076c'
ROLE = r'[A-Za-z0-9_-]+'
START, END = '<!-- BEGIN FROZEN CENSUS -->', '<!-- END FROZEN CENSUS -->'


def git(*args):
    return subprocess.run(['git', '-C', str(ROOT), *args], capture_output=True, check=True).stdout.decode()


def zones(text):
    return {(role, path) for role, body in re.findall(r'^ЗОНА (' + ROLE + r'): (.*)$', text, re.M)
            for path in body.split() if not path.startswith('verdicts/')}


def overlap(a, b):
    a, b = a.rstrip('/'), b.rstrip('/')
    return a == b or a.startswith(b + '/') or b.startswith(a + '/')


def declaration(role, path, number):
    return f'ПЕРЕСЕЧЕНИЕ {role}: {path} — {number} только перенос объекта 248; прочие обязательства и чужие строки сохраняются'


def capture(text):
    latest = {}
    for tag in git('tag', '-l', 'frozen/contracts/*').splitlines():
        match = re.fullmatch(r'frozen/contracts/(\d{3})/(\d+)', tag)
        if match:
            number, version = match.groups()
            if int(version) > latest.get(number, (0, ''))[0]:
                latest[number] = int(version), tag
    if not latest:
        raise RuntimeError('EMPTY_FROZEN_SAMPLE')
    records = []
    own = zones(text)
    for number, (_version, tag) in sorted(latest.items()):
        if number == '248':
            continue
        commit = git('rev-parse', tag + '^{commit}').strip()
        names = [name for name in git('ls-tree', '-r', '--name-only', commit, 'contracts').splitlines()
                 if re.fullmatch('contracts/' + number + r'-[^/]+\.md', name)]
        if len(names) != 1:
            raise RuntimeError('FROZEN_CONTRACT_AMBIGUOUS ' + tag)
        name = names[0]
        content = git('show', commit + ':' + name)
        if any(overlap(a, b) for _, a in own for _, b in zones(content)):
            records.append({'number': number, 'ref': tag, 'commit': commit, 'path': name,
                            'blob': git('rev-parse', commit + ':' + name).strip(),
                            'sha256': hashlib.sha256(content.encode()).hexdigest()})
    name = 'contracts/247-done-nechislovye-metki-vyzova.md'
    content = git('show', DRAFT247 + ':' + name)
    # Store only relevant draft facts as a snapshot. Its commit need not become
    # reachable from main to execute the permanent census after integration.
    draft = {'number': '247', 'commit': DRAFT247, 'path': name,
             'blob': git('rev-parse', DRAFT247 + ':' + name).strip(),
             'sha256': hashlib.sha256(content.encode()).hexdigest(), 'zones': sorted(zones(content))}
    return {'frozen_sample': len(latest), 'sources': records, 'draft': draft}


def rows_for(source, text):
    found = set()
    for record in source['sources']:
        content = git('show', record['commit'] + ':' + record['path'])
        if hashlib.sha256(content.encode()).hexdigest() != record['sha256'] or git('rev-parse', record['commit'] + ':' + record['path']).strip() != record['blob']:
            raise RuntimeError('PINNED_SOURCE_CHANGED ' + record['path'])
        for role, path in zones(text):
            if any(overlap(path, other) for _, other in zones(content)):
                found.add((role, path, record['number']))
    for role, path in zones(text):
        if any(overlap(path, other) for _, other in source['draft']['zones']):
            found.add((role, path, '247'))
    return found


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--capture', action='store_true')
    args = parser.parse_args()
    path = ROOT / CONTRACT
    text = path.read_text()
    if args.capture:
        source = capture(text)
        (HERE / 'context.json').write_text(json.dumps(source, ensure_ascii=False, indent=2) + '\n')
        rows = rows_for(source, text)
        if text.count(START) != 1 or text.count(END) != 1:
            raise RuntimeError('CENSUS_MARKERS')
        before, after = text.split(START)[0], text.split(END)[1]
        path.write_text(before + START + '\n' + '\n'.join(declaration(*row) for row in sorted(rows)) + '\n' + END + after)
        print('CAPTURED', source['frozen_sample'], 'SOURCES', len(source['sources']), 'INTERSECTIONS', len(rows))
        return 0
    source = json.loads((HERE / 'context.json').read_text())
    found = rows_for(source, text)
    expected = {declaration(*row) for row in found}
    declared = {line for line in text.splitlines() if line.startswith('ПЕРЕСЕЧЕНИЕ ')}
    missing, extra = expected - declared, declared - expected
    print('FROZEN', source['frozen_sample'], 'SOURCES', len(source['sources']), 'INTERSECTIONS', len(found),
          'MISSING', len(missing), 'EXTRA', len(extra))
    for line in sorted(missing):
        print('MISSING', line)
    for line in sorted(extra):
        print('EXTRA', line)
    if not found or not source['sources']:
        raise RuntimeError('EMPTY_CENSUS')
    for record in source['sources']:
        content = git('show', record['commit'] + ':' + record['path'])
        owners = sorted(role for role, path in zones(content) if path == 'scripts/done_contract.sh')
        if owners:
            print('DONE_OWNER', record['ref'], ','.join(owners), record['commit'], record['blob'])
    return int(bool(missing or extra))


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except (OSError, RuntimeError, ValueError, subprocess.SubprocessError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        raise SystemExit(2)
