"""Offline replay of unchanged historical H, card, workflow, API and reviewer refs."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

from adapter import temporary_directory, waited_run

HERE = Path(__file__).resolve().parent
PREFIX = 'https://api.github.com/repos/a3ka/Complior-back/'
TRANSPORT = '''#!/usr/bin/env python3
import json, os, pathlib, sys
args = sys.argv[1:]
url = next((arg for arg in args if arg.startswith('https://api.github.com/')), '')
base = pathlib.Path(os.environ['CI259_SAVED'])
mapping = json.loads(os.environ['CI259_ROUTES'])
if url not in mapping: sys.exit(22)
raw = (base / mapping[url]).read_bytes() if isinstance(mapping[url], str) else json.dumps(mapping[url]).encode()
if '-o' in args: pathlib.Path(args[args.index('-o') + 1]).write_bytes(raw)
else: sys.stdout.buffer.write(raw)
'''


def git(root, *args, data=None):
    p = subprocess.run(['git', '-C', str(root), *map(str, args)], input=data, capture_output=True,
                       env={k: v for k, v in os.environ.items() if not k.startswith('GIT_')})
    if p.returncode:
        raise RuntimeError('HISTORICAL_GIT: ' + p.stderr.decode(errors='replace'))
    return p.stdout.decode().strip()


def snapshot(root):
    # Compact in-memory oracle; hashing is not part of the subject's trust proof.
    return {str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).digest()
            for p in root.rglob('*') if p.is_file() and '.git' not in p.relative_to(root).parts}


def cell(target, door, record, number):
    saved = HERE / 'saved' / number
    # Capture all expectations and API bytes before invoking the candidate.
    head, card = record['head'], record['card']
    refs_data = json.loads((saved / 'refs.json').read_text())
    run = json.loads((saved / 'run.json').read_text())
    pr = json.loads((saved / 'pr.json').read_text())
    job_id = record['merge_ref_evidence']['job_id']
    routes = {
        PREFIX + 'commits/' + head + '/pulls': 'pulls.json',
        PREFIX + 'pulls/' + str(pr['number']): 'pr.json',
        PREFIX + 'pulls/' + str(pr['number']) + '/reviews?per_page=100': 'reviews.json',
        PREFIX + 'commits/' + head + '/check-runs?per_page=100': 'checks.json',
        PREFIX + 'actions/runs?head_sha=' + head + '&per_page=100': 'runs.json',
        PREFIX + 'actions/runs/' + str(run['id']) + '/jobs?per_page=100': 'jobs.json',
        PREFIX + 'actions/jobs/' + str(job_id) + '/logs': 'job-' + str(job_id) + '.log',
    }
    for branch, evidence in refs_data['published'].items():
        routes[PREFIX + 'git/ref/heads/' + branch] = evidence
    with temporary_directory('historical259-') as outer:
        root = outer / 'product'
        root.mkdir()
        git(root, 'init', '-q')
        git(root, 'unpack-objects', '-q', data=(saved / 'history.pack').read_bytes())
        git(root, 'update-ref', 'refs/remotes/origin/main', refs_data['main'])
        for branch, evidence in refs_data['published'].items():
            git(root, 'update-ref', 'refs/remotes/origin/' + branch, evidence['object']['sha'])
        git(root, 'remote', 'add', 'origin', 'https://github.com/a3ka/Complior-back.git')
        git(root, 'checkout', '--detach', '-q', head)
        shim = outer / 'bin'
        shim.mkdir()
        curl = shim / 'curl'
        curl.write_text(TRANSPORT)
        curl.chmod(0o755)
        home, scratch = outer / 'home', outer / 'scratch'
        home.mkdir()
        scratch.mkdir()
        env = {k: v for k, v in os.environ.items() if not k.startswith(('GIT_', 'GH_', 'GITHUB_', 'FAST258_', 'CI259_'))}
        env.update(PATH=str(shim) + ':' + os.environ['PATH'], HOME=str(home), TMPDIR=str(scratch),
                   PYTHONDONTWRITEBYTECODE='1', CI259_SAVED=str(saved), CI259_ROUTES=json.dumps(routes),
                   GIT_CONFIG_GLOBAL='/dev/null', GIT_CONFIG_SYSTEM='/dev/null', GIT_OPTIONAL_LOCKS='0')
        before, refs = snapshot(root), git(root, 'show-ref').splitlines()
        index = (root / '.git/index').read_bytes()
        command = (['bash', target / 'scripts/done_contract.sh', card, 'historical fixture closure', root]
                   if door == 'shell' else
                   [sys.executable, '-B', target / 'scripts/lib_fast_track.py', 'done', '--repo', root,
                    '--card', card, '--reason', 'historical fixture closure'])
        result = waited_run(list(map(str, command)), cwd=root, env=env)
        output = (result.stdout + result.stderr).decode(errors='replace')
        failures = []
        if result.returncode != 0: failures.append('RC')
        if output != 'v1\n': failures.append('OUTPUT')
        if before != snapshot(root) or index != (root / '.git/index').read_bytes(): failures.append('SIDE_EFFECT')
        tag = 'refs/tags/done/contracts/' + number + '/1'
        probe = waited_run(['git', '-C', str(root), 'rev-parse', '--verify', '--quiet', tag])
        if probe.returncode:
            failures.append('TAG_EFFECT')
        else:
            after = git(root, 'show-ref').splitlines()
            if set(after) != set(refs) | {probe.stdout.decode().strip() + ' ' + tag}: failures.append('REFS_CHANGED')
            if git(root, 'cat-file', '-t', tag) != 'tag' or git(root, 'rev-parse', tag + '^{commit}') != head:
                failures.append('TAG_EFFECT')
        return {'cell': door + '/historical-' + number, 'expected': 0, 'rc': result.returncode,
                'output': output, 'head': head, 'failures': failures}


def run(target):
    records = json.loads((HERE / 'context.json').read_text())
    failures = []
    for door in ('shell', 'lib'):
        result = cell(target, door, records['271'], '271')
        print(('RED' if result['failures'] else 'GREEN'), json.dumps(result, ensure_ascii=False))
        failures.extend(result['failures'])
    return int(bool(failures))
