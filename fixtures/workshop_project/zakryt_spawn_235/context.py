#!/usr/bin/env python3
"""Live highest-frozen census; saved evidence is not the product oracle."""
import argparse
import fnmatch
import hashlib
import json
import re
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
ZONES = {
    'architect': ['contracts/235-zakryt-spawn.md', 'fixtures/workshop_project/zakryt_spawn_235/'],
    'implementer': ['scripts/check_closed_subject.sh', 'scripts/lib_closed_subject.sh',
                    'scripts/zamok_predmeta.sh', 'scripts/make_task.sh', 'scripts/spawn_agent.sh',
                    'scripts/pre_judge.sh', 'scripts/connect_project.sh', '.omp/extensions/spawn-guard.ts'],
    'critic': ['verdicts/critic/'], 'adversary': ['verdicts/adversary/'],
    'reviewer': ['verdicts/review/'], 'arbiter': ['verdicts/arbitration/'],
    'orchestrator': ['registry/ci-steps.tsv', 'registry/ci-zamery.tsv', '.github/workflows/ci.yml'],
}


def g(*args):
    return subprocess.check_output(['git', '-C', str(ROOT), *args], text=True)


def overlaps(a, b):
    a, b = a.rstrip('/'), b.rstrip('/')
    return (a == b or a.startswith(b + '/') or b.startswith(a + '/') or
            fnmatch.fnmatchcase(a, b) or fnmatch.fnmatchcase(b, a))


def census():
    latest = {}
    for tag in g('tag', '-l', 'frozen/contracts/*/*').splitlines():
        _, _, n, v = tag.split('/')
        if v.isdigit() and int(v) > int(latest.get(n, ('', '0'))[1]): latest[n] = (tag, v)
    records, intersections = [], set()
    for n, (tag, _) in sorted(latest.items()):
        commit = g('rev-parse', tag + '^{commit}').strip()
        paths = [p for p in g('ls-tree', '-r', '--name-only', commit, '--', 'contracts/').splitlines()
                 if Path(p).name.startswith(n + '-') and p.endswith('.md')]
        for p in paths:
            text = g('show', tag + '^{commit}:' + p)
            matched = []
            for line in text.splitlines():
                if not line.startswith('ЗОНА '): continue
                for old in line.split(':', 1)[1].split():
                    for role, news in ZONES.items():
                        # Verdict directories are shared append-only channels, not foreign files.
                        if role in ('critic', 'adversary', 'reviewer', 'arbiter'): continue
                        for new in news:
                            if overlaps(new, old):
                                intersections.add((role, new, n))
                                matched.append(line)
            if matched or n == '018':
                clauses = [{'line': i, 'text': line} for i, line in enumerate(text.splitlines(), 1)
                           if re.search(r'И-15|arbiter|прочие|PROCESS-EKRANY|манифест|закрыт|без записей|ПРОВОДКА|И-5 повтор|И-3 субагентный|Точка и порядок|Срез 2', line)]
                records.append({'tag': tag, 'commit': commit, 'path': p,
                                'sha256': hashlib.sha256(text.encode()).hexdigest(),
                                'zones': sorted(set(matched)), 'clauses': clauses})
    if not records: raise RuntimeError('empty frozen census')
    rows = ['ПЕРЕСЕЧЕНИЕ %s: %s — %s только 235; остальное неизменно' % x
            for x in sorted(intersections)]
    return records, rows


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    records, rows = census()
    payload = json.dumps(records, ensure_ascii=False, indent=2) + '\n'
    contract = ROOT / 'contracts/235-zakryt-spawn.md'
    begin, end = '<!-- BEGIN FROZEN CENSUS -->', '<!-- END FROZEN CENSUS -->'
    text = contract.read_text()
    _, rest = text.split(begin, 1)
    if args.write:
        (HERE / 'context.json').write_text(payload)
        (HERE / 'intersections.txt').write_text('\n'.join(rows) + '\n')
        # A frozen contract's historical census is immutable. New freezes belong
        # in the live evidence files, never in the already-frozen contract.
    else:
        assert (HERE / 'context.json').read_text() == payload, 'frozen context drift'
        assert (HERE / 'intersections.txt').read_text() == '\n'.join(rows) + '\n', 'intersection drift'
        frozen = g('show', 'frozen/contracts/235/1^{commit}:contracts/235-zakryt-spawn.md')
        canonical = frozen.split(begin, 1)[1].split(end, 1)[0]
        assert rest.split(end, 1)[0] == canonical, 'frozen contract intersection drift'
    print(f'FROZEN_SOURCES={len(records)} INTERSECTIONS={len(rows)}')
