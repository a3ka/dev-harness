#!/usr/bin/env python3
"""External-object adapter exercising the existing setup/verdict and model doors."""
import argparse
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile


def deny(code):
    print(code)
    raise SystemExit(1)


def call(argv, cwd, accepted=(0,)):
    p = subprocess.run(list(map(str, argv)), cwd=cwd, text=True, capture_output=True)
    if p.returncode not in accepted:
        print('DOOR_INFRA_ERROR: external object tool', file=sys.stderr)
        raise SystemExit(2)
    return p


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('mode', choices=['architecture-prepare', 'architecture-verdict'])
    ap.add_argument('--repo', required=True, type=Path)
    ap.add_argument('--project', required=True, type=Path)
    ap.add_argument('--repository', required=True)
    ap.add_argument('--pr', required=True)
    ap.add_argument('--head', required=True)
    ap.add_argument('--file', type=Path)
    ap.add_argument('--critic-session')
    a = ap.parse_args()
    if (not re.fullmatch('[A-Za-z0-9._-]+/[A-Za-z0-9._-]+', a.repository)
            or not re.fullmatch('[1-9][0-9]*', a.pr) or not re.fullmatch('[0-9a-f]{40}', a.head)):
        deny('EXTERNAL_OBJECT_ARGUMENT_INVALID')
    pr = json.loads(call(['gh', 'pr', 'view', a.pr, '-R', a.repository,
                          '--json', 'title,headRefOid'], a.project).stdout)
    if pr.get('headRefOid') != a.head:
        deny('EXTERNAL_OBJECT_MISMATCH')
    work = re.findall(r'\bCOMPLIOR-([0-9]{3})\b', pr.get('title', ''))
    if len(work) != 1:
        deny('NO_COMPLIOR_ID')
    actual = call(['git', 'rev-parse', 'HEAD'], a.project).stdout.strip()
    if actual != a.head:
        deny('EXTERNAL_OBJECT_MISMATCH')
    scripts = Path(__file__).resolve().parent
    if a.mode == 'architecture-prepare':
        # setup is the genuine 229 entry, against the external judge's own clone.
        ready = call(['bash', scripts / 'pre_judge.sh', 'setup', '--repo', a.project,
                      '--object', a.head, '--subject', work[0], '--role', 'critic'], a.repo, (0, 1, 2))
        if ready.returncode:
            print(ready.stdout, end='')
            print(ready.stderr, end='', file=sys.stderr)
            return ready.returncode
        print('REPOSITORY=' + a.repository)
        print('PR=' + a.pr)
        print(ready.stdout, end='')
        return 0
    if not a.file or not a.critic_session:
        deny('EXTERNAL_OBJECT_ARGUMENT_INVALID')
    lines = a.file.read_text().split('\n')
    if (len(lines) < 7 or lines[1:4] != ['OBJECT=' + a.head,
            'REPOSITORY=' + a.repository, 'PR=' + a.pr]):
        deny('VERDICT_BINDING_MISMATCH')
    branch = call(['bash', scripts / 'pre_judge.sh', 'verdict', '--repo', a.repo,
                   '--file', a.file], a.repo, (0, 1, 2))
    if branch.returncode:
        print(branch.stdout, end='')
        print(branch.stderr, end='', file=sys.stderr)
        return branch.returncode
    rows = call(['bash', scripts / 'models_actual.sh', '--tsv', '--bind',
                 '--session', a.critic_session], a.repo).stdout
    with tempfile.TemporaryDirectory(prefix='external-260-') as directory:
        trace = Path(directory) / 'trace.tsv'
        trace.write_text(rows)
        gate = call(['bash', scripts / 'check_sud_model.sh', '--verdict', 'critic', '--trace', trace,
                     '--object', a.head, '--session', a.critic_session, '--root', a.repo], a.repo, (0, 1, 2))
    if gate.returncode:
        deny('CRITIC_TRACE_REJECTED')
    print('EXTERNAL_VERDICT_READY')
    return 0


if __name__ == '__main__':
    sys.exit(main())
