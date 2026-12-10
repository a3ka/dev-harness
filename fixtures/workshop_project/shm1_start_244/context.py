#!/usr/bin/env python3
"""Author-time census; permanent verification uses commit/blob, never live tags."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CONTRACT = 'contracts/244-shm1-model-ne-zapiraet-start.md'
BASE = 'd7dfd65fbb9740405cbe449592b6eef4aff269e1'
SUBJECTS = ('scripts/connect_project.sh', 'scripts/check_project_session.sh', 'workshop',
            'ops/server/user/orch-loop', 'roles/orchestrator.md')
ZONES = {'architect': (CONTRACT, 'fixtures/workshop_project/shm1_start_244/'),
         'implementer': SUBJECTS + ('ops/server/README.md', 'fixtures/workshop_project/sessii_125/',
                                    'fixtures/workshop_project/sessii_136/', 'fixtures/ops_server/',
                                    '.omp/agents/orchestrator.md'),
         'orchestrator': ('registry/ci-steps.tsv', 'registry/ci-zamery.tsv', '.github/workflows/ci.yml')}
CASES = ['trace-other', 'trace-same', 'trace-missing', 'trace-bad-config', 'trace-old-refusal',
         'session-model', 'session-cache', 'session-both', 'session-honest',
         'session-cache-link', 'session-installation', 'session-policy-bad',
         'session-role-bad', 'session-rules-bad', 'session-extension-bad',
         'session-config-bad', 'session-history-link', 'session-sev-missing',
         'session-dom', 'session-agent-db', 'session-models-missing',
         'launch-check', 'launch-integration', 'launch-model-switch', 'launch-refusal', 'launch-unverifiable',
         'launch-w8', 'launch-sev-missing', 'launch-fresh-no-models', 'launch-w8-no-models',
         'launch-empty-refusal', 'launch-fresh-no-agentdb', 'launch-r0', 'launch-dev',
         'loop-refusal', 'loop-crash', 'loop-clean', 'loop-early-marker-rc1',
         'loop-stop-file-rc1', 'loop-stale-marker', 'loop-marker-in-window',
         'loop-marker-after-publication', 'role-gate', 'future-trace-other',
         'future-session-installation']
LINKS = {'trace-no-record': ['trace-other', 'trace-same'],
         'trace-no-rewrite': ['trace-other', 'trace-missing'],
         'trace-old-refusal': ['trace-old-refusal', 'trace-same'],
         'trace-always-record': ['trace-same', 'trace-missing'],
         'model-hard': ['session-model', 'session-honest'],
         'cache-hard': ['session-cache', 'session-honest'],
         'cache-link-soft': ['session-cache-link', 'session-honest'],
         'station-policy': ['session-installation', 'session-policy-bad'],
         'policy-open': ['session-policy-bad', 'session-honest'],
         'launch-no-check': ['launch-check', 'trace-same'],
         'launch-ignores-check': ['launch-refusal', 'launch-check'],
         'launch-w8-continues': ['launch-w8', 'launch-w8-no-models', 'launch-integration'],
         'launch-empty-relinked': ['launch-empty-refusal', 'launch-r0'],
         'checker-warning-only': ['session-dom', 'session-agent-db', 'session-models-missing',
                                  'launch-w8', 'launch-integration'],
         'checker-missing-warning': ['session-sev-missing', 'launch-sev-missing',
                                     'launch-fresh-no-models', 'launch-w8-no-models',
                                     'launch-fresh-no-agentdb', 'launch-empty-refusal',
                                     'launch-integration'],
         'refusal-crashes': ['loop-refusal', 'loop-clean'],
         'crash-waits': ['loop-crash', 'loop-clean'],
         'refusal-counted': ['loop-refusal', 'loop-clean'],
         'refusal-priority': ['loop-early-marker-rc1', 'loop-stop-file-rc1', 'loop-refusal'],
         'stale-marker-permits': ['loop-stale-marker', 'loop-refusal'],
         'rm-after-log': ['loop-marker-after-publication', 'loop-refusal'],
         'publication-only': ['loop-marker-in-window', 'loop-marker-after-publication'],
         'role-old-gate': ['role-gate', 'trace-same']}
BOUNDARY = ('НЕ ЗАЩИЩАЕТ: от принятия нового маркера между выбором ветви ожидания и '
            'публикацией её диагностической строки; журнал не является атомарным барьером '
            'разрешения. Маркер после проверки — намеренный запрос следующего запуска; '
            'ловцы соблюдения этой границы — адресная клетка 244 в CI и reviewer.')


def git(*args):
    return subprocess.run(['git', '-C', str(ROOT), *args], check=True, capture_output=True).stdout


def render(rows):
    result = set()
    for row in rows:
        for line in row['zones']:
            match = re.fullmatch(r'ЗОНА ([^: ]+):\s*(.*)', line)
            if not match:
                continue
            for role, paths in ZONES.items():
                for ours in paths:
                    if any(ours == p or ours.endswith('/') and p.startswith(ours)
                           or p.endswith('/') and ours.startswith(p) for p in match[2].split()):
                        if role == 'implementer' and ours == 'workshop' and row['number'] == '058':
                            result.add('ПЕРЕСЕЧЕНИЕ implementer: workshop — 058 замена 058/1 И-1 R1/W8, C2 и Границы-5 только для живого launcher-а на fail-closed 244 И2/И3 (v2, R-0827); dev-режим/пилот и остальное 058 сохранены')
                        else:
                            result.add(f'ПЕРЕСЕЧЕНИЕ {role}: {ours} — {row["number"]} Ш-М1 244 (§Совместимость)')
    return '\n'.join(sorted(result)) + '\n'


def snapshot():
    tags = {}
    for ref in git('tag', '--list', 'frozen/contracts/*').decode().splitlines():
        m = re.fullmatch(r'frozen/contracts/([0-9]{3})/([1-9][0-9]*)', ref)
        if m and (m[1] not in tags or int(m[2]) > tags[m[1]][0]):
            tags[m[1]] = int(m[2]), ref
    rows = []
    for number, (_, ref) in sorted(tags.items()):
        commit = git('rev-parse', ref + '^{commit}').decode().strip()
        paths = [p for p in git('ls-tree', '-r', '--name-only', commit, '--', 'contracts').decode().splitlines()
                 if re.fullmatch('contracts/' + number + r'-[^/]+\.md', p)]
        if len(paths) != 1:
            continue
        data = git('show', commit + ':' + paths[0])
        row = dict(number=number, ref=ref, commit=commit, path=paths[0],
                   blob=git('rev-parse', commit + ':' + paths[0]).decode().strip(),
                   sha256=hashlib.sha256(data).hexdigest(),
                   zones=[l for l in data.decode().splitlines() if l.startswith('ЗОНА ')])
        if number in ('125', '136', '085', '093', '997') or render([row]).strip():
            rows.append(row)
    readers = [p.split(':', 1)[1] for p in git(
        'grep', '-l', '-e', 'trace.tsv', '-e', 'HARNESS_MODEL_TRACE',
        '-e', 'trassa-rashozhdenie', BASE, '--', '.', ':!verdicts').decode().splitlines()]
    doc = dict(base=BASE, subjects=list(SUBJECTS), cases=CASES, links=LINKS, boundary=BOUNDARY,
               frozen=rows, trace_consumers=readers,
               wip=git('for-each-ref', '--format=%(refname)', 'refs/heads/wip/244').decode().splitlines())
    (HERE / 'source.json').write_text(json.dumps(doc, ensure_ascii=False, indent=2) + '\n')
    (HERE / 'intersections.txt').write_text(render(rows))
    print('SNAPSHOT', len(rows), 'TRACE_CONSUMERS', len(readers))


def verify(write=False):
    doc = json.loads((HERE / 'source.json').read_text())
    if doc['cases'] != CASES or doc['links'] != LINKS or doc.get('boundary') != BOUNDARY:
        raise RuntimeError('CATALOG_CANON_MISMATCH')
    required = {'058', '125', '136', '085', '093', '997'}
    missing = required - {r['number'] for r in doc['frozen']}
    print('MISSING', len(missing))
    if missing:
        raise RuntimeError('FROZEN_NEIGHBOR_MISSING ' + ','.join(sorted(missing)))
    for row in doc['frozen']:
        data = git('show', row['commit'] + ':' + row['path'])
        if hashlib.sha256(data).hexdigest() != row['sha256'] or git('rev-parse', row['commit'] + ':' + row['path']).decode().strip() != row['blob']:
            raise RuntimeError('FROZEN_CONTENT_CHANGED')
        if [line for line in data.decode().splitlines() if line.startswith('ЗОНА ')] != row['zones']:
            raise RuntimeError('FROZEN_ZONE_CHANGED')
    expected = render(doc['frozen'])
    path = ROOT / CONTRACT
    text = path.read_text()
    if write:
        start = text.index('## Пересечения\n') + len('## Пересечения\n')
        end = text.index('\n## ', start)
        path.write_text(text[:start] + '\n' + expected + text[end:])
        text = path.read_text()
    actual = ''.join(l + '\n' for l in text.splitlines() if l.startswith('ПЕРЕСЕЧЕНИЕ '))
    if actual != expected or (HERE / 'intersections.txt').read_text() != expected:
        raise RuntimeError('INTERSECTION_CANON_MISMATCH')
    print('FROZEN_SOURCES', len(doc['frozen']), 'INTERSECTIONS', len(expected.splitlines()))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--snapshot', action='store_true')
    parser.add_argument('--write', action='store_true')
    parser.add_argument('--catalog-write', action='store_true')
    args = parser.parse_args()
    try:
        if args.catalog_write:
            doc = json.loads((HERE / 'source.json').read_text())
            doc.update(cases=CASES, links=LINKS, boundary=BOUNDARY)
            (HERE / 'source.json').write_text(json.dumps(doc, ensure_ascii=False, indent=2) + '\n')
            (HERE / 'intersections.txt').write_text(render(doc['frozen']))
        snapshot() if args.snapshot else verify(args.write)
    except (OSError, RuntimeError, subprocess.SubprocessError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        sys.exit(2)
