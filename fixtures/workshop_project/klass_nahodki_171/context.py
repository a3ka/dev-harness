#!/usr/bin/env python3
"""Census uses canonical zones_load, which reads highest live frozen Git blobs."""
from pathlib import Path
import fnmatch
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[3]
CONTRACT = ROOT / 'contracts/171-odin-klass-povtor-klassa-nahodki.md'


def main():
    text = CONTRACT.read_text()
    own = {(role, path) for role, body in re.findall(r'^ЗОНА (\w+): (.*)$', text, re.M) for path in body.split()}
    # zones_declare_rows/zones_load, not a second parser of frozen contracts.
    code = '''source "$1/scripts/lib_zones.sh"
LIB_ZONES_ROOT="$1"
trap __lib_zones_cleanup EXIT
out="$(zones_load "$1")" || exit "$?"
cat "$out/zones_scoped"
'''
    p = subprocess.run(['bash', '-c', code, 'zones171', str(ROOT)], capture_output=True, text=True, timeout=90)
    if p.returncode:
        print(p.stderr, file=sys.stderr)
        return p.returncode
    rows = [row.split('\t') for row in p.stdout.splitlines() if row]
    if not rows:
        raise RuntimeError('EMPTY_FROZEN_SAMPLE')
    found = {(role, path, number) for role, path in own for author, other, number in rows
             if number != '171' and (author != role or role == 'implementer')
             and (path == other or (other.endswith('/') and path.startswith(other)) or fnmatch.fnmatchcase(path, other))}
    rendered = '\n'.join(f'ПЕРЕСЕЧЕНИЕ {role}: {path} — {number} дельта 171, прочее сохранено.'
                         for role, path, number in sorted(found))
    if '--emit' in sys.argv:
        print(rendered)
        return 0
    if '--write' in sys.argv:
        before, tail = text.split('## Пересечения\n', 1)
        _, after = tail.split('## Подключение\n', 1)
        CONTRACT.write_text(before + '## Пересечения\n\n' + rendered + '\n\n## Подключение\n' + after)
        print(f'GENERATED_OVERLAPS={len(found)}')
        return 0
    declared = set(re.findall(r'^ПЕРЕСЕЧЕНИЕ (\w+): ([^ ]+) — (\d{3}) ', text, re.M))
    missing = found - declared
    print(f'FROZEN_ZONE_ROWS={len(rows)} OVERLAPS={len(found)} MISSING={len(missing)}')
    for row in sorted(missing):
        print('MISSING', *row)
    return int(bool(missing))


if __name__ == '__main__':
    sys.exit(main())
