#!/usr/bin/env python3
"""Адресный снимок frozen-зон; постоянная сверка не зависит от будущих refs."""
import argparse
import fnmatch
import json
from pathlib import Path
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CONTRACT = 'contracts/239-kesh-karty-sudit.md'
OWN = [('architect', CONTRACT), ('architect', 'fixtures/workshop_project/kesh_karty_239/'),
       *[('implementer', p) for p in ('scripts/zamok_predmeta.sh', 'scripts/lib_klass_nahodki.py',
                                     'scripts/lib_karta_sdachi.sh')],
       *[('orchestrator', p) for p in ('registry/ci-steps.tsv', 'registry/ci-zamery.tsv', '.github/workflows/ci.yml')]]


def git(*args):
    return subprocess.check_output(['git', '-C', str(ROOT), *args]).decode().strip()


def census():
    latest = {}
    for ref in git('for-each-ref', '--format=%(refname:short)', 'refs/tags/frozen/contracts/').splitlines():
        match = re.fullmatch(r'frozen/contracts/([0-9]{3})/([1-9][0-9]*)', ref)
        if match and match[1] != '239' and (match[1] not in latest or int(match[2]) > latest[match[1]][0]):
            latest[match[1]] = int(match[2]), ref
    sources, declarations = [], set()
    for number, (_, ref) in sorted(latest.items()):
        paths = [p for p in git('ls-tree', '-r', '--name-only', ref, '--', 'contracts/').splitlines()
                 if re.fullmatch('contracts/' + number + r'-[^/]+\.md', p)]
        if len(paths) != 1:
            raise RuntimeError('AMBIGUOUS_FROZEN ' + ref)
        lines = git('show', ref + ':' + paths[0]).splitlines()
        zones = []
        for line in lines:
            match = re.fullmatch(r'ЗОНА ([^:]+): (.+)', line)
            if not match:
                continue
            for old in match[2].split():
                for author, path in OWN:
                    if (path == old or old.endswith('/') and path.startswith(old)
                            or path.endswith('/') and old.startswith(path) or fnmatch.fnmatchcase(path, old)):
                        zones.append(line)
                        if match[1] != author or author == 'implementer':
                            declarations.add(f'ПЕРЕСЕЧЕНИЕ {author}: {path} — {number} только кеш карты 239; остальные обязательства сохранены')
        if zones:
            sources.append(dict(ref=ref, tagObject=git('rev-parse', ref), path=paths[0],
                                blob=git('rev-parse', ref + ':' + paths[0]), zoneLines=sorted(set(zones))))
    if not sources or not declarations:
        raise RuntimeError('EMPTY_CENSUS')
    # Эти соседи прочитаны независимо от наличия пересечения путей.
    neighbours = []
    for number in ('140', '172', '186', '193', '204', '232', '171'):
        ref = latest[number][1]
        path = next(p for p in git('ls-tree', '-r', '--name-only', ref, '--', 'contracts/').splitlines()
                    if re.fullmatch('contracts/' + number + r'-[^/]+\.md', p))
        neighbours.append(dict(ref=ref, tagObject=git('rev-parse', ref), path=path,
                               blob=git('rev-parse', ref + ':' + path)))
    return dict(base=git('rev-parse', 'HEAD'), sources=sources, neighbours=neighbours,
                declarations=sorted(declarations))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--snapshot', action='store_true')
    parser.add_argument('--write', action='store_true')
    parser.add_argument('--live', action='store_true')
    parser.add_argument('--neighbours', action='store_true')
    args = parser.parse_args()
    if args.snapshot:
        (HERE / 'source.json').write_text(json.dumps(census(), ensure_ascii=False, indent=2) + '\n')
    snapshot = json.loads((HERE / 'source.json').read_text())
    for source in snapshot['sources'] + snapshot['neighbours']:
        actual = git('show', source['tagObject'] + ':' + source['path'])
        if git('rev-parse', source['tagObject'] + ':' + source['path']) != source['blob']:
            raise RuntimeError('SNAPSHOT_BLOB_CHANGED')
        if not set(source.get('zoneLines', [])).issubset(actual.splitlines()):
            raise RuntimeError('SNAPSHOT_ZONE_CHANGED')
        if args.neighbours and source in snapshot['neighbours']:
            print('SOURCE', source['ref'], source['blob'])
            print(actual)
    expected = (census() if args.live else snapshot)['declarations']
    contract = ROOT / CONTRACT
    if args.write:
        text = contract.read_text()
        before, tail = text.split('<!-- BEGIN FROZEN CENSUS -->\n')
        _, after = tail.split('<!-- END FROZEN CENSUS -->')
        contract.write_text(before + '<!-- BEGIN FROZEN CENSUS -->\n' + '\n'.join(expected)
                            + '\n<!-- END FROZEN CENSUS -->' + after)
    if contract.exists() and not args.snapshot:
        actual = [line for line in contract.read_text().splitlines() if line.startswith('ПЕРЕСЕЧЕНИЕ ')]
        if sorted(actual) != expected:
            raise RuntimeError('DECLARATIONS_DIFFER')
    print('ИСТОЧНИКИ', len(snapshot['sources']), 'ПЕРЕСЕЧЕНИЯ', len(expected))
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        sys.exit(2)
