#!/usr/bin/env python3
"""250: immutable contextual evidence; capture is an explicit authoring step."""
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
CONTRACT = 'contracts/250-perepis-ustojchivost.md'
BEGIN, END = '<!-- BEGIN FROZEN CENSUS -->', '<!-- END FROZEN CENSUS -->'


def git(*args):
    return subprocess.run(['git', '-C', str(ROOT), *args], capture_output=True, check=True).stdout.decode()


def zones(text):
    return {(role, path) for role, body in re.findall(r'^ЗОНА ([A-Za-z0-9_-]+): (.*)$', text, re.M)
            for path in body.split() if not path.startswith('verdicts/')}


def overlap(a, b):
    a, b = a.rstrip('/'), b.rstrip('/')
    return (a == b or a.startswith(b + '/') or b.startswith(a + '/')
            or fnmatch.fnmatchcase(a, b) or fnmatch.fnmatchcase(b, a))


def rows(source, text):
    result = set()
    for record in source['sources']:
        body = git('show', record['commit'] + ':' + record['path'])
        if hashlib.sha256(body.encode()).hexdigest() != record['sha256'] \
                or git('rev-parse', record['commit'] + ':' + record['path']).strip() != record['blob']:
            raise RuntimeError('FROZEN_SOURCE_CHANGED')
        for role, path in zones(text):
            if any(overlap(path, other) for _, other in zones(body)):
                result.add(f'ПЕРЕСЕЧЕНИЕ {role}: {path} — {record["number"]} только устойчивость переписи 250; прочие обязательства и чужие строки сохраняются')
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--capture', action='store_true')
    args = parser.parse_args()
    body = git('show', build.BASE + ':' + build.SUBJECT)
    manifest = {'base': build.BASE, 'path': build.SUBJECT,
                'blob': git('rev-parse', build.BASE + ':' + build.SUBJECT).strip(),
                'sha256': hashlib.sha256(body.encode()).hexdigest(),
                'cells': list(CELLS), 'links': {name: list(pair) for name, pair in build.LINKS.items()}}
    contract = ROOT / CONTRACT
    text = contract.read_text()
    if args.capture:
        (HERE / 'source.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n')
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
            if number == '250':
                continue
            commit = git('rev-parse', tag + '^{commit}').strip()
            names = [name for name in git('ls-tree', '-r', '--name-only', commit, 'contracts').splitlines()
                     if re.fullmatch('contracts/' + number + r'-[^/]+\.md', name)]
            if len(names) != 1:
                raise RuntimeError('FROZEN_CONTRACT_AMBIGUOUS ' + tag)
            name = names[0]
            body = git('show', commit + ':' + name)
            if any(overlap(a, b) for _, a in zones(text) for _, b in zones(body)):
                records.append({'number': number, 'ref': tag, 'commit': commit, 'path': name,
                                'blob': git('rev-parse', commit + ':' + name).strip(),
                                'sha256': hashlib.sha256(body.encode()).hexdigest()})
        source = {'frozen_sample': len(latest), 'sources': records}
        (HERE / 'context.json').write_text(json.dumps(source, ensure_ascii=False, indent=2) + '\n')
        before, after = text.split(BEGIN)[0], text.split(END)[1]
        contract.write_text(before + BEGIN + '\n' + '\n'.join(sorted(rows(source, text))) + '\n' + END + after)
    if json.loads((HERE / 'source.json').read_text()) != manifest:
        raise RuntimeError('SOURCE_CATALOG_DRIFT')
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
