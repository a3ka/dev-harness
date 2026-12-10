#!/usr/bin/env python3
"""249: immutable highest-frozen overlap census; --capture only when authoring."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
from build import BASE, LINKS
from probe import CELLS

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CONTRACT = 'contracts/249-karta-nedekodiruemyj-blob.md'
START, END = '<!-- BEGIN FROZEN CENSUS -->', '<!-- END FROZEN CENSUS -->'


def git(*args):
    return subprocess.run(['git', '-C', str(ROOT), *args], capture_output=True, check=True).stdout.decode()


def zones(text):
    return {(role, path) for role, body in re.findall(r'^ЗОНА ([A-Za-z0-9_-]+): (.*)$', text, re.M)
            for path in body.split() if not path.startswith('verdicts/')}


def overlaps(a, b):
    a, b = a.rstrip('/'), b.rstrip('/')
    return a == b or a.startswith(b + '/') or b.startswith(a + '/')


def rows(source, text):
    result = set()
    for record in source['sources']:
        body = git('show', record['commit'] + ':' + record['path'])
        if hashlib.sha256(body.encode()).hexdigest() != record['sha256'] \
                or git('rev-parse', record['commit'] + ':' + record['path']).strip() != record['blob']:
            raise RuntimeError('FROZEN_SOURCE_CHANGED')
        for role, path in zones(text):
            if any(overlaps(path, other) for _, other in zones(body)):
                result.add(f'ПЕРЕСЕЧЕНИЕ {role}: {path} — {record["number"]} только исторический UTF-8 249; прочие обязательства и чужие строки сохраняются')
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--capture', action='store_true')
    args = parser.parse_args()
    pinned = {}
    for path in ('scripts/lib_karta_sdachi.sh', 'scripts/karta_registry.py',
                 'scripts/lib_klass_nahodki.py', 'registry/karta-exceptions.json',
                 'registry/karta-exceptions.schema.json'):
        body = git('show', BASE + ':' + path)
        pinned[path] = {'blob': git('rev-parse', BASE + ':' + path).strip(),
                        'sha256': hashlib.sha256(body.encode()).hexdigest()}
    manifest = {'base': BASE, 'sources': pinned, 'cells': list(CELLS),
                'links': {name: list(pair) for name, pair in LINKS.items()}}
    if args.capture:
        (HERE / 'source.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n')
    elif json.loads((HERE / 'source.json').read_text()) != manifest:
        raise RuntimeError('SOURCE_OR_CATALOG_DRIFT')
    contract = ROOT / CONTRACT
    text = contract.read_text()
    if args.capture:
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
        for number, (_, tag) in sorted(latest.items()):
            if number == '249':
                continue
            commit = git('rev-parse', tag + '^{commit}').strip()
            names = [name for name in git('ls-tree', '-r', '--name-only', commit, 'contracts').splitlines()
                     if re.fullmatch('contracts/' + number + r'-[^/]+\.md', name)]
            if len(names) != 1:
                raise RuntimeError('FROZEN_CONTRACT_AMBIGUOUS ' + tag)
            name = names[0]
            body = git('show', commit + ':' + name)
            if any(overlaps(a, b) for _, a in zones(text) for _, b in zones(body)):
                records.append({'number': number, 'ref': tag, 'commit': commit, 'path': name,
                                'blob': git('rev-parse', commit + ':' + name).strip(),
                                'sha256': hashlib.sha256(body.encode()).hexdigest()})
        source = {'frozen_sample': len(latest), 'sources': records}
        (HERE / 'context.json').write_text(json.dumps(source, ensure_ascii=False, indent=2) + '\n')
        before, after = text.split(START)[0], text.split(END)[1]
        contract.write_text(before + START + '\n' + '\n'.join(sorted(rows(source, text))) + '\n' + END + after)
    source = json.loads((HERE / 'context.json').read_text())
    expected = rows(source, contract.read_text())
    declared = {line for line in contract.read_text().splitlines() if line.startswith('ПЕРЕСЕЧЕНИЕ ')}
    missing, extra = expected - declared, declared - expected
    print('FROZEN', source['frozen_sample'], 'SOURCES', len(source['sources']),
          'INTERSECTIONS', len(expected), 'MISSING', len(missing), 'EXTRA', len(extra))
    if not expected or not source['sources']:
        raise RuntimeError('EMPTY_CENSUS')
    for line in sorted(missing | extra):
        print(line)
    return int(bool(missing or extra))


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        sys.exit(2)
