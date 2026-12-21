#!/usr/bin/env python3
"""262: existing 235 zone census, once-pinned historical commitments."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import probe

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CARD = 'contracts/262-dver-perezapuska-proektov.md'
ZONES = {
    'architect': [CARD, 'fixtures/workshop_project/restart_project_262/'],
    'implementer': ['scripts/orch_restart.sh', 'roles/orchestrator.md', '.omp/agents/orchestrator.md'],
    'orchestrator': ['registry/ci-steps.tsv', 'registry/ci-zamery.tsv', '.github/workflows/ci.yml'],
}


def load_census():
    path = ROOT / 'fixtures/workshop_project/zakryt_spawn_235/context.py'
    spec = importlib.util.spec_from_file_location('census235', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.ZONES = ZONES
    return module


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    module = load_census()
    path = HERE / 'context.json'
    if args.write:
        tags = module.frozen_tags()
        records, _ = module.census(tags)
        records = [dict(tag=r['tag'], commit=r['commit'], path=r['path'],
                        sha256=r['sha256'], zones=r['zones'],
                        intersections=[{'line': i, 'text': l} for i, l in enumerate(
                            module.g('show', r['commit'] + ':' + r['path']).splitlines(), 1)
                            if l.startswith('ПЕРЕСЕЧЕНИЕ ') and 'scripts/orch_restart.sh' in l])
                   for r in records]
        candidate = '579e9d78c1731eafaac649b711c361c32e4bdbcb'
        sources = ('scripts/orch_restart.sh', 'scripts/next_id.sh',
                   'scripts/project_workflow.sh', 'scripts/connect_project.sh')
        payload = {'version': 2, 'tags': tags, 'records': records,
                   'sourceCommit': 'f4a59a861e8f0d40666475d27531f053fc967cae',
                   'candidateProductionCommit': candidate,
                   'candidateSources': {p: hashlib.sha256(module.g('show', candidate + ':' + p).encode()).hexdigest()
                                        for p in sources},
                   'catalog': {'cells': len(probe.CELLS), 'stabs': len(probe.LINKS)}}
        path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + '\n')
    payload = json.loads(path.read_text())
    assert payload['version'] == 2, 'CONTEXT_VERSION'
    assert payload['catalog'] == {'cells': len(probe.CELLS), 'stabs': len(probe.LINKS)}, 'CATALOG_CHANGED'
    assert all(hashlib.sha256(module.g('show', payload['candidateProductionCommit'] + ':' + p).encode()).hexdigest() == sha
               for p, sha in payload['candidateSources'].items()), 'CANDIDATE_SOURCE_CHANGED'
    expected, old_rows = module.census(payload['tags'])
    rows = [r.replace('только 235; остальное неизменно',
                     'только 262; старые нормы и станционные исходы неизменны') for r in old_rows]
    actual = payload['records']
    assert actual and len(actual) == len(expected), 'EMPTY_OR_CHANGED_CENSUS'
    for saved, live in zip(actual, expected):
        assert all(saved[k] == live[k] for k in ('tag', 'commit', 'path', 'sha256', 'zones'))
    if args.write:
        (HERE / 'intersections.txt').write_text('\n'.join(rows) + '\n')
        card = ROOT / CARD
        begin, end = '<!-- BEGIN FROZEN CENSUS -->', '<!-- END FROZEN CENSUS -->'
        before, tail = card.read_text().split(begin, 1)
        _, after = tail.split(end, 1)
        card.write_text(before + begin + '\n' + '\n'.join(rows) + '\n' + end + after)
    else:
        assert (HERE / 'intersections.txt').read_text() == '\n'.join(rows) + '\n'
        text = (ROOT / CARD).read_text()
        assert text.split('<!-- BEGIN FROZEN CENSUS -->\n')[1].split('<!-- END FROZEN CENSUS -->')[0] == '\n'.join(rows) + '\n'
    # The source subject is always a historical commit, not a future live ref.
    source = module.g('show', payload['sourceCommit'] + ':scripts/orch_restart.sh')
    print('SOURCE_SHA256', hashlib.sha256(source.encode()).hexdigest())
    print('FROZEN_SOURCES', len(actual), 'INTERSECTIONS', len(rows))
    for record in actual:
        if any('scripts/orch_restart.sh' in z for z in record['zones']):
            print(record['tag'], record['commit'])
            for zone in record['zones']: print('  ' + zone)
            for row in record['intersections']: print('  ' + row['text'])
    return 0


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except (OSError, ValueError, AssertionError, subprocess.SubprocessError) as error:
        print('NOT_IMPLEMENTED:', error)
        raise SystemExit(2)
