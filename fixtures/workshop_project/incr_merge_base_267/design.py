#!/usr/bin/env python3
"""Read-only historical cost/range census, not a live verdict oracle or CI SLA.

--capture records the author's Git sources once. Acceptance reads only those
commit IDs, never mutable future tags. This cannot prove a pull_request speedup:
frozen 218 deliberately bypasses the restored cache on that event.
"""
import json
from pathlib import Path
import re
import subprocess
import sys
import time

import reference

HERE = Path(__file__).resolve().parent
SOURCES = HERE / 'design_sources.json'


def g(*args):
    return subprocess.check_output(['git', '-C', str(reference.ROOT), *args],
                                   stderr=subprocess.DEVNULL).decode().strip()


def ancestor(a, b):
    p = subprocess.run(['git', '-C', str(reference.ROOT), 'merge-base', '--is-ancestor', a, b],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if p.returncode not in (0, 1):
        raise RuntimeError('DESIGN_HISTORY_UNREADABLE')
    return p.returncode == 0


def capture():
    head = reference.BASE
    paths = ['AGENTS.md', 'ROADMAP.md', 'registry/owner-overrides.tsv']
    paths += g('ls-tree', '-r', '--name-only', head, '--', 'plans', 'contracts').splitlines()
    sources = []
    for path in paths:
        if path in ('AGENTS.md', 'ROADMAP.md', 'registry/owner-overrides.tsv'):
            since = 'ustav/1'
        else:
            match = re.fullmatch(r'(plans|contracts)/([0-9]{3})-[^/]+\.md', path)
            if not match:
                continue
            since = 'frozen/' + match[1] + '/' + match[2] + '/1'
        try:
            sha = g('rev-parse', '--verify', since + '^{commit}')
        except subprocess.CalledProcessError:
            continue  # draft, not registered at this snapshot
        if ancestor(sha, head):
            sources.append({'path': path, 'since_ref': since, 'since': sha})
    if not sources:
        raise RuntimeError('EMPTY_DESIGN_SOURCES')
    SOURCES.write_text(json.dumps({'head': head, 'base': g('rev-parse', head + '~500'),
                                  'sources': sources}, ensure_ascii=False, indent=2) + '\n')


def main():
    if '--capture' in sys.argv:
        capture()
    pinned = json.loads(SOURCES.read_text())
    head, base = pinned['head'], pinned['base']
    if head != reference.BASE or not ancestor(base, head):
        raise RuntimeError('DESIGN_SNAPSHOT_MISMATCH')
    rows = []
    for source in pinned['sources']:
        path, since = source['path'], source['since']
        if not ancestor(since, base):
            continue
        commits = g('log', '--format=%H', '-s', '--no-renames', '--diff-filter=MD',
                    '--diff-merges=first-parent', since + '..' + base, '--', ':(literal)' + path).splitlines()
        rows.append({'path': path, 'since': since, 'judged_prefix_commits': len(commits),
                     'effective': since if commits else base,
                     'full_count': int(g('rev-list', '--count', since + '..' + head)),
                     'window_count': int(g('rev-list', '--count', base + '..' + head))})
    started = time.monotonic()
    index = subprocess.check_output(['git', '-C', str(reference.ROOT), 'log', '-z', '--format=%x00%H',
        '--name-only', '--no-renames', '--diff-filter=MD', '--diff-merges=first-parent', head])
    seconds = time.monotonic() - started
    narrow = [r for r in rows if r['effective'] == base]
    retained = [r for r in rows if r['effective'] != base]
    result = {'snapshot': head, 'base': base, 'documents_examined': len(rows),
              'narrowable': len(narrow), 'retained_full': len(retained),
              'all_since_full_counts': sum(r['full_count'] for r in rows),
              'selected_range_counts': sum(r['window_count'] if r['effective'] == base else r['full_count'] for r in rows),
              'single_log_seconds': seconds, 'single_log_bytes': len(index),
              'roots': [r for r in rows if r['path'] in ('AGENTS.md', 'ROADMAP.md')],
              'narrowable_example': narrow[:2],
              'scope': 'push/dispatch only: PR_ACTIVE ignores cache under frozen 218; no PR latency claim'}
    print(json.dumps(result, ensure_ascii=False))
    return int(not rows or not narrow or not retained or
               result['selected_range_counts'] >= result['all_since_full_counts'])


if __name__ == '__main__':
    raise SystemExit(main())
