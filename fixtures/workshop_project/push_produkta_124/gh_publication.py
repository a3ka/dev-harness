#!/usr/bin/env python3
"""gh public subset for v3 worlds; GitHub uniqueness is ONLY head/base.

No duplicate-by-subject enforcement here: it is the subject under test.
Each operation locks its store like a server, but list/create are NOT atomic.
"""
import csv
import fcntl
import json
from pathlib import Path
import subprocess
import sys
import time

W = Path(sys.argv[0]).absolute().parent.parent
args = sys.argv[1:]


def option(name, default=None):
    return args[args.index(name) + 1] if name in args else default


def fail():
    print('fixture gh: service unavailable', file=sys.stderr)
    sys.exit(1)


def persist(rows):
    (W / 'gh/prs.json').write_text(json.dumps(rows))
    if (W / 'gh/prs.tsv').exists():
        with (W / 'gh/prs.tsv').open('w') as stream:
            writer = csv.writer(stream, delimiter='\t', lineterminator='\n')
            writer.writerows((r['repo'], r['number'], r['head']['ref'], r['base']['ref'],
                              r['state'], r['title']) for r in rows)


with (W / 'log/publication').open('a') as log:
    log.write(json.dumps(args) + '\n')
if args[:2] == ['auth', 'token']:
    print((Path(__file__).resolve().parent / 'dvoyniki/kanarejka.txt').read_text().strip())
    sys.exit(0)
if args[:2] == ['auth', 'status']:
    if (W / 'knob/gh_bez_vhoda').exists():
        fail()
    sys.exit(0)
if args[:2] == ['auth', 'git-credential']:
    sys.stdin.read()
    print('protocol=https\nhost=github.com\nusername=fixture\npassword=fixture')
    sys.exit(0)
if (W / 'knob/github-down').exists():
    fail()
if args and args[0] == 'api' and (W / 'knob/api-down').exists():
    fail()
# Deliberate server latency widens a real list/create race; no fixture ENV seam.
if args[:2] == ['pr', 'create']:
    time.sleep(0.15)
with (W / 'gh/store.lock').open('a') as lock:
    fcntl.flock(lock, fcntl.LOCK_EX)
    store = W / 'gh/prs.json'
    rows = json.loads(store.read_text())
    if args[0] == 'api':
        endpoint = next(a for a in args[1:] if a.startswith('repos/'))
        parts = endpoint.split('/')
        slug = '/'.join(parts[1:3])
        selected = [r for r in rows if r['repo'].lower() == slug.lower()]
        if '/comments?' in endpoint:
            number = int(parts[4])
            result = [[{'body': c} for r in selected if r['number'] == number for c in r['comments']]]
        elif '?state=open' in endpoint:
            selected = [r for r in selected if r['state'] == 'open']
            pages = [selected[i:i + 100] for i in range(0, len(selected), 100)] or [[]]
            result = pages if '--paginate' in args else pages[:1]
        else:
            result = next(r for r in selected if r['number'] == int(parts[4]))
        print(json.dumps(result))
        if '?state=open' in endpoint and (W / 'knob/race').exists():
            fcntl.flock(lock, fcntl.LOCK_UN)
            time.sleep(1)
        sys.exit(0)
    slug = option('--repo')
    selected = [r for r in rows if r['repo'].lower() == slug.lower()]
    if args[:2] == ['pr', 'list']:
        found = [r for r in selected if r['state'] == 'open' and
                 (option('--head') is None or r['head']['ref'] == option('--head')) and
                 (option('--base') is None or r['base']['ref'] == option('--base'))]
        if '--jq' in args:
            if found:
                print(found[0]['html_url'])
        else:
            print(json.dumps(found))
        sys.exit(0)
    if args[:2] in (['pr', 'comment'], ['pr', 'close']):
        row = next(r for r in selected if r['number'] == int(args[2]))
        if args[1] == 'comment':
            if (W / 'knob/comment-down').exists():
                fail()
            row['comments'].append(option('--body'))
        else:
            if (W / 'knob/close-down').exists():
                fail()
            row['state'] = 'closed'
        persist(rows)
        sys.exit(0)
    if args[:2] != ['pr', 'create']:
        print('fixture gh: unsupported argv ' + repr(args), file=sys.stderr)
        sys.exit(97)
    if (W / 'knob/create-down').exists():
        fail()
    branch, base = option('--head'), option('--base')
    if any(r['state'] == 'open' and r['head']['ref'] == branch and r['base']['ref'] == base for r in selected):
        fail()
    git = (W / 'real_git').read_text().strip()
    p = subprocess.run([git, '--git-dir=' + str(W / 'remotes' / (slug + '.git')),
                        'rev-parse', '--verify', 'refs/heads/' + branch], capture_output=True, text=True)
    if p.returncode:
        fail()
    number = max((r['number'] for r in selected), default=0) + 1
    body = Path(option('--body-file')).read_text() if '--body-file' in args else option('--body', '')
    row = {'repo': slug, 'number': number, 'state': 'open', 'body': body,
           'title': option('--title'), 'head': {'ref': branch, 'sha': p.stdout.strip()},
           'base': {'ref': base}, 'comments': [], 'merged_at': None,
           'html_url': f'https://github.com/{slug}/pull/{number}'}
    rows.append(row)
    persist(rows)
    print(row['html_url'])
