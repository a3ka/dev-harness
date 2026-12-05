#!/usr/bin/env python3
"""Independently count logged cell/link records, not the battery's totals."""
import argparse
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--logs', type=Path, default=HERE / 'logs')
    p.add_argument('--repair-logs', type=Path)
    a = p.parse_args()
    results = json.loads((a.logs / 'results.json').read_text())
    if a.repair_logs:
        repairs = json.loads((a.repair_logs / 'results.json').read_text())
        replaced = {(r['phase'], r['key']) for r in repairs}
        results = [r for r in results if (r['phase'], r['key']) not in replaced] + repairs
    red = {}
    for r in results:
        folder = a.repair_logs if a.repair_logs and r in repairs else a.logs
        text = (folder / r['stdout']).read_text()
        names = sorted(set(re.findall(r'^(?:CELL|CASE) (\S+) KRASNO', text, re.M))
                       | set(re.findall(r'^KRASNAJA-KLETKA ([^:]+):', text, re.M)))
        r['redCells'] = names
        red[r['phase'] + '/' + r['key']] = len(names)
    catalog = (a.logs / 'after-235-catalog.stdout').read_text().splitlines()
    cells = [line.split()[1] for line in catalog if line.startswith('CELL ')]
    links = [line.split()[1:] for line in catalog if line.startswith('LINK ')]
    if not cells or len(cells) != len(set(cells)) or not links:
        raise RuntimeError('Empty or invalid observed catalog')
    counts = dict(cells=len(cells), links=len(links),
                  closureFirstLinks=sum(name.startswith('closure-first-') for name, _ in links))
    payload = dict(independentCatalogCount=counts, redCellCounts=red, results=results)
    (HERE / 'observed.json').write_text(json.dumps(payload, ensure_ascii=False, indent=2) + '\n')
    if any(r['rc'] or r['redCells'] for r in results if r['phase'] == 'after'):
        raise RuntimeError('Cannot label after cells green: failed final measurement')
    lines = ['# Клетка → красная до прототипа', '', '| Семья | Клетка | До | После |', '|---|---|---|---|']
    for r in results:
        if r['phase'] == 'before':
            lines += [f'| {r["key"]} | `{name}` | красная | зелёная |' for name in r['redCells']]
    (HERE / 'cells_red_before.md').write_text('\n'.join(lines) + '\n')
    print(json.dumps(dict(independentCatalogCount=counts, redCellCounts=red), ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
