#!/usr/bin/env python3
"""255: preparation census; permanent check reads pinned commit objects, never live refs."""
import argparse
import importlib.util
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CONTRACT = 'contracts/255-done-chislovaja-metka-protivorechit-imeni.md'
BASE = '230fe1d33ca97be500be5edb95d88c6297a0cbe6'
spec = importlib.util.spec_from_file_location('context247', HERE.parent / 'done_metki_247/context.py')
prior = importlib.util.module_from_spec(spec)
spec.loader.exec_module(prior)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--write', action='store_true', help='preparation only: regenerate pinned census')
    args = parser.parse_args()
    text = (ROOT / CONTRACT).read_text()
    own = {(r, p) for r, p in prior.zones(text) if not p.startswith('verdicts/')}
    if args.write:
        latest = {}
        for tag in prior.git(ROOT, 'tag', '-l', 'frozen/contracts/*').splitlines():
            m = re.fullmatch(r'frozen/contracts/(\d{3})/(\d+)', tag)
            if m and m[1] != '255' and int(m[2]) > latest.get(m[1], (0, ''))[0]:
                latest[m[1]] = (int(m[2]), tag)
        sources = []
        for number, (_version, tag) in sorted(latest.items()):
            commit = prior.git(ROOT, 'rev-parse', tag + '^{commit}').strip()
            names = [p for p in prior.git(ROOT, 'ls-tree', '-r', '--name-only', commit, 'contracts').splitlines()
                     if p.startswith('contracts/' + number + '-') and p.endswith('.md')]
            if len(names) != 1:
                raise RuntimeError('CONTRACT_AMBIGUOUS ' + tag)
            sources.append({'number': number, 'tag': tag, 'commit': commit, 'path': names[0]})
        data = {'base': BASE, 'scope': sorted([list(x) for x in own]), 'sources': sources}
        (HERE / 'context.json').write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
    else:
        data = json.loads((HERE / 'context.json').read_text())
        if data['scope'] != sorted([list(x) for x in own]):
            raise RuntimeError('SCOPE_CHANGED')
    if not data['sources']:
        raise RuntimeError('EMPTY_FROZEN_SAMPLE')
    found = set()
    for row in data['sources']:
        body = prior.git(ROOT, 'show', row['commit'] + ':' + row['path'])
        foreign = prior.zones(body)
        found.update((r, p, row['number']) for r, p in own
                     if any(prior.overlaps(p, q) for _author, q in foreign))
    rows = sorted(found)
    if args.write:
        block = '\n'.join(f'ПЕРЕСЕЧЕНИЕ {r}: {p} — {n} только адресный режим 255; прочие обязательства сохраняются'
                          for r, p, n in rows)
        start, end = '<!-- BEGIN FROZEN CENSUS -->', '<!-- END FROZEN CENSUS -->'
        if text.count(start) != 1 or text.count(end) != 1:
            raise RuntimeError('CENSUS_MARKERS')
        (ROOT / CONTRACT).write_text(text[:text.index(start)] + start + '\n' + block + '\n' + text[text.index(end):])
    else:
        declared = set(re.findall(r'^ПЕРЕСЕЧЕНИЕ ([A-Za-z0-9_-]+): ([^ ]+) — (\d{3}) ', text, re.M))
        if declared != found:
            raise RuntimeError('CENSUS_CHANGED missing=' + repr(found - declared) + ' extra=' + repr(declared - found))
    print('FROZEN_SNAPSHOT', len(data['sources']), 'OVERLAPS', len(rows), 'MISSING 0')
    return 0


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        raise SystemExit(2)
