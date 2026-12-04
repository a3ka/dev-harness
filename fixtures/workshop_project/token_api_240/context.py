#!/usr/bin/env python3
"""240: pinned frozen ownership, separate live pre-publication census."""
import argparse
import json
from pathlib import Path
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CONTRACT = 'contracts/240-token-api-vne-argv.md'
SCRIPTS = ('check_ci_gate.sh', 'ci_diag.sh', 'ci_klass.sh', 'done_contract.sh', 'gitw_preflight_071.sh')
OWN = [('architect', CONTRACT), ('architect', 'fixtures/workshop_project/token_api_240/'),
       ('architect', 'fixtures/parsing_hygiene_battery/profiles/token_api_240.sh'),
       *[('implementer', 'scripts/' + p) for p in (*SCRIPTS, 'github_api_240.py')],
       *[('orchestrator', p) for p in ('registry/ci-steps.tsv', 'registry/ci-zamery.tsv', '.github/workflows/ci.yml')]]


def git(*args):
    return subprocess.run(['git', '-C', str(ROOT), *args], check=True, capture_output=True).stdout.decode().strip()


def census():
    latest = {}
    for ref in git('for-each-ref', '--format=%(refname:short)', 'refs/tags/frozen/contracts/').splitlines():
        m = re.fullmatch(r'frozen/contracts/([0-9]{3})/([1-9][0-9]*)', ref)
        if m and m[1] != '240' and (m[1] not in latest or int(m[2]) > latest[m[1]][0]):
            latest[m[1]] = int(m[2]), ref
    sources, declarations = [], set()
    for n, (_, ref) in sorted(latest.items()):
        paths = [p for p in git('ls-tree', '-r', '--name-only', ref, '--', 'contracts/').splitlines()
                 if re.fullmatch('contracts/' + n + r'-[^/]+\.md', p)]
        if len(paths) != 1:
            raise RuntimeError('AMBIGUOUS_FROZEN ' + ref)
        text = git('show', ref + '^{commit}:' + paths[0])
        relevant = set()
        for line in text.splitlines():
            m = re.fullmatch(r'ЗОНА ([^:]+): (.+)', line)
            if not m:
                continue
            for old in m[2].split():
                for author, path in OWN:
                    if old == path or old.endswith('/') and path.startswith(old) or path.endswith('/') and old.startswith(path):
                        relevant.add(line)
                        if m[1] != author or author == 'implementer':
                            declarations.add(f'ПЕРЕСЕЧЕНИЕ {author}: {path} — {n} только транспорт 240, остальное сохранено')
        if relevant:
            sources.append(dict(ref=ref, tagObject=git('rev-parse', ref), path=paths[0],
                                blob=git('rev-parse', ref + ':' + paths[0]), zoneLines=sorted(relevant)))
    if not sources or not declarations:
        raise RuntimeError('EMPTY_CENSUS')
    return dict(base=git('rev-parse', 'HEAD'), sources=sources, declarations=sorted(declarations))


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--snapshot', action='store_true')
    p.add_argument('--print', action='store_true')
    p.add_argument('--live', action='store_true')
    a = p.parse_args()
    if a.snapshot:
        (HERE / 'source.json').write_text(json.dumps(census(), ensure_ascii=False, indent=2) + '\n')
    snapshot = json.loads((HERE / 'source.json').read_text())
    for s in snapshot['sources']:
        text = git('show', s['tagObject'] + '^{commit}:' + s['path'])
        if git('rev-parse', s['tagObject'] + ':' + s['path']) != s['blob'] or not set(s['zoneLines']).issubset(text.splitlines()):
            raise RuntimeError('SNAPSHOT_ZONE_MISMATCH')
    expected = set((census() if a.live else snapshot)['declarations'])
    if a.print:
        print('\n'.join(sorted(expected)))
    print('ИСТОЧНИКИ', len(snapshot['sources']), 'ДЕКЛАРАЦИИ', len(expected))
    if not a.snapshot:
        declared = {s for s in (ROOT / CONTRACT).read_text().splitlines() if s.startswith('ПЕРЕСЕЧЕНИЕ ')}
        if expected != declared:
            print('НЕТ_ПЕРЕСЕЧЕНИЙ', '\n'.join(sorted(expected - declared)))
            print('ЛИШНИЕ_ПЕРЕСЕЧЕНИЯ', '\n'.join(sorted(declared - expected)))
            return 1
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as exc:
        print('NOT_IMPLEMENTED:', exc, file=sys.stderr)
        sys.exit(2)
