#!/usr/bin/env python3
"""252 v2 source/catalog check and canonical inherited-census rendering."""
import argparse
import json
from pathlib import Path
import sys
import red_actors_252_context as historical
import report_model
import report_probe

HERE = Path(__file__).resolve().parent


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--write-draft-census', action='store_true')
    args = p.parse_args()
    source = json.loads((HERE / 'report-source.json').read_text())
    if (source['commit'] != report_probe.CLI_HEAD or source['sha256'] != report_probe.CLI_HASHES
            or source['cells'] != list(report_probe.CELLS)
            or source['stabs'] != list(report_model.LINKS)):
        raise RuntimeError('REPORT_SOURCE_CATALOG_DRIFT')
    draft = HERE / 'contract-v2-draft.md'
    text = draft.read_text()
    pinned = json.loads((HERE / 'context.json').read_text())
    canonical = historical.BEGIN + '\n' + '\n'.join(sorted(historical.rows(pinned['sources'], text))) + '\n' + historical.END
    before, _, remaining = text.partition(historical.BEGIN)
    _, marker, after = remaining.partition(historical.END)
    if not marker:
        raise RuntimeError('DRAFT_CENSUS_BOUNDARY_ABSENT')
    rendered = before + canonical + after
    if args.write_draft_census:
        draft.write_text(rendered)
    elif text != rendered:
        raise RuntimeError('DRAFT_CENSUS_DRIFT')
    print('REPORT_SOURCE', source['commit'], 'CELLS', len(source['cells']),
          'STABS', len(source['stabs']), 'CENSUS', len(historical.rows(pinned['sources'], text)))
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, ValueError, RuntimeError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        sys.exit(2)
