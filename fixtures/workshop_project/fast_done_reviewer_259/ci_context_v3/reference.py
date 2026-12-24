"""Finite structured canon; fixture-only implementation installed before a candidate."""
from copy import deepcopy
import re
import json
import subprocess

REF = '${{ github.event.pull_request.head.sha || github.sha }}'
COMMAND = 'python3 tests/tools/run_backend_ci.py --lane postgres --out evidence/ci/postgres'
def lifecycle_safe(repo, head, mutation=''):
    """Minimal root-hook exclusion, NOT proof about dependencies/workspaces."""
    if mutation == 'lifecycle-skip':
        return True
    entry = subprocess.run(['git', '-C', str(repo), 'ls-tree', '-z', head, '--', 'package.json'],
                           capture_output=True, check=True).stdout
    if not entry:
        return True
    if not entry.startswith((b'100644 blob ', b'100755 blob ')):
        return False
    raw = subprocess.run(['git', '-C', str(repo), 'show', head + ':package.json'],
                         capture_output=True, check=True).stdout
    try:
        package = json.loads(raw)
        scripts = package.get('scripts', {})
        if not isinstance(scripts, dict):
            return False
        forbidden = {'install'} if mutation == 'lifecycle-install-only' else {
            'preinstall', 'install', 'postinstall', 'preprepare', 'prepare', 'postprepare',
            'predependencies', 'dependencies', 'postdependencies'}
        if mutation == 'lifecycle-dependencies-skip':
            forbidden -= {'predependencies', 'dependencies', 'postdependencies'}
        return not any(name in forbidden or
                       mutation != 'lifecycle-install-only' and name.startswith('prepublish')
                       for name in scripts)
    except (ValueError, AttributeError):
        return False




def projection(workflow, job, target):
    places = [i for i, step in enumerate(job.get('steps', [])) if step is target]
    if len(places) != 1:
        return None
    return ({k: v for k, v in workflow.items() if k != 'jobs'},
            {k: v for k, v in job.items() if k != 'steps'},
            deepcopy(job['steps'][:places[0] + 1]))


def qualified(raw, workflow, job, step, head, canon, yaml_findings, mutation=''):
    if yaml_findings(raw):
        return False
    if mutation == 'allow-all':
        return True
    candidate = projection(workflow, job, step)
    expected_job = canon['jobs']['postgres']
    expected_target = next(s for s in expected_job['steps'] if s.get('run') == COMMAND)
    expected = projection(canon, expected_job, expected_target)
    if not candidate:
        return False
    # These are the only intentional variants of the historical structural canon.
    ref = candidate[2][0].get('with', {}).get('ref')
    if ref is not None:
        if ref not in (head, REF) and mutation != 'ignore-ref':
            return False
        candidate[2][0]['with'].pop('ref', None)
    events_key = 'on' if 'on' in candidate[0] else True
    if candidate[0].get(events_key) == 'push':
        expected[0][events_key] = 'push'
    return candidate == expected


ACTION = 'actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1'
STAMP = re.compile(r'\ufeff?(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\.\d{7}Z) (.*)')
FETCH = re.compile(r'\[command\]/usr/bin/git -c protocol.version=2 fetch --no-tags --prune --no-recurse-submodules origin \+refs/heads/\*:refs/remotes/origin/\* \+refs/tags/\*:refs/tags/\* \+([0-9a-f]{40}):refs/remotes/pull/([1-9][0-9]*)/merge')
CHECKOUT = re.compile(r'\[command\]/usr/bin/git checkout --progress --force refs/remotes/pull/([1-9][0-9]*)/merge')
HEAD = re.compile(r'HEAD is now at ([0-9a-f]{8,40}) Merge ([0-9a-f]{40}) into ([0-9a-f]{40})')


def merge_log(raw, head, number, checkout_step, mutation=''):
    """Only the first product checkout step, never a later architecture checkout."""
    try:
        rows = [STAMP.fullmatch(line) for line in raw.decode('utf-8-sig').splitlines()]
    except UnicodeError:
        return None
    if not rows or any(row is None for row in rows):
        return None
    starts = [i for i, row in enumerate(rows) if row[2].startswith('##[group]Run ')]
    first = next((i for i in starts if rows[i][2] == '##[group]Run ' + ACTION), None)
    if first is None:
        return None
    stop = next((i for i in starts if i > first), None)
    if stop is None:
        return None
    if mutation == 'other-step':
        first = next((i for i in starts[1:] if rows[i][2] == '##[group]Run ' + ACTION), first)
        stop = next((i for i in starts if i > first), len(rows))
    seconds = rows[first][1][:19] + 'Z'
    if mutation != 'other-step' and not (checkout_step.get('started_at', '~') <= seconds <= checkout_step.get('completed_at', '')):
        return None
    block = [row[2] for row in rows[first:stop]]
    if mutation != 'other-step' and block.count('  repository: a3ka/Complior-back') != 1:
        return None
    if block.count('##[group]Checking out the ref') != 1:
        return None
    signals = [line for line in block if line.startswith('HEAD is now at ') or
               line.startswith('[command]/usr/bin/git ') and (' fetch ' in line or ' checkout ' in line)]
    if len(signals) != 3:
        return None
    fetch, checkout, checked = FETCH.fullmatch(signals[0]), CHECKOUT.fullmatch(signals[1]), HEAD.fullmatch(signals[2])
    if not fetch or not checkout or not checked:
        return None
    if (fetch[2] != str(number) or checkout[1] != str(number) or checked[2] != head
            or not fetch[1].startswith(checked[1])):
        return None
    return checked[3]


def checkout(repo, head, run, workflow, job, api_job, read_log, number, mutation=''):
    if mutation == 'ignore-ref':
        return ''
    if run.get('head_sha') != head:
        return 'CHECKOUT_MERGE_REF_UNPROVEN'
    ref = job['steps'][0].get('with', {}).get('ref')
    if ref in (head, REF):
        return '' if run.get('event') in ('push', 'pull_request') else 'CHECKOUT_MERGE_REF_UNPROVEN'
    events = workflow.get('on', workflow.get(True))
    triggers = {events} if isinstance(events, str) else set(events or ())
    if run.get('event') == 'push' and triggers == {'push'}:
        return ''
    if run.get('event') != 'pull_request':
        return 'CHECKOUT_MERGE_REF_UNPROVEN'
    if (api_job.get('run_id') != run.get('id') or api_job.get('head_sha') != head
            or api_job.get('run_attempt') != run.get('run_attempt')):
        return 'CHECKOUT_MERGE_REF_UNPROVEN'
    checkouts = [s for s in api_job.get('steps', []) if s.get('name') == 'Run ' + ACTION]
    if not checkouts or checkouts[0].get('conclusion') != 'success' or checkouts[0].get('status') != 'completed':
        return 'CHECKOUT_MERGE_REF_UNPROVEN'
    raw = read_log(api_job['id'])
    if raw is None:
        return 'CHECKOUT_MERGE_REF_LOG_UNAVAILABLE'
    base = merge_log(raw, head, number, checkouts[0])
    if base is None and mutation == 'other-step':
        base = merge_log(raw, head, number, checkouts[0], mutation)
    if base is None:
        return 'CHECKOUT_MERGE_REF_LOG_FORMAT'
    if mutation == 'ignore-base':
        return ''
    for commit in (base, head):
        exists = subprocess.run(['git', '-C', str(repo), 'cat-file', '-e', commit + '^{commit}'], capture_output=True)
        if exists.returncode:
            return 'CHECKOUT_MERGE_REF_UNPROVEN'
    ancestor = subprocess.run(['git', '-C', str(repo), 'merge-base', '--is-ancestor', base, head], capture_output=True)
    return '' if ancestor.returncode == 0 else 'CHECKOUT_MERGE_REF_BASE_NOT_ANCESTOR'
