#!/usr/bin/env python3
"""175: exact canonical lines in the named README section, not keyword hits.

readme_canon.json is the single source: implementer copies its values as
standalone lines into the section. Other README paragraphs remain unconstrained.
"""
import argparse
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
HEADING = '## Табло потоков ведущей сессии (orch-tablo)'


def matches(text, expected):
    lines = text.splitlines()
    if lines.count(HEADING) != 1:
        return False
    start = lines.index(HEADING) + 1
    end = next((i for i in range(start, len(lines)) if lines[i].startswith('## ')), len(lines))
    return lines[start:end].count(expected) == 1


def main():
    # Capture the oracle before reading the candidate.
    canon = json.loads((HERE / 'readme_canon.json').read_text(encoding='utf-8'))
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--property', choices=tuple(canon), required=True)
    parser.add_argument('--readme', type=Path, default=ROOT / 'ops/server/README.md')
    args = parser.parse_args()
    if not args.readme.is_file():
        print('175 README_ABSENT')
        return 2
    ok = matches(args.readme.read_text(encoding='utf-8'), canon[args.property])
    print(f'175 README {args.property} {"ok" if ok else "CANON_MISMATCH"}')
    return 0 if ok else 1


if __name__ == '__main__':
    raise SystemExit(main())
