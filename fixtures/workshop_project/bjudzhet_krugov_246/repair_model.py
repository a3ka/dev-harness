#!/usr/bin/env python3
"""Fixture-only reference for the shared Git proof; not an installation module."""
import argparse
import json
import os
import re
from pathlib import Path
import subprocess
import sys
from jsonschema import Draft202012Validator, ValidationError

INSTALL = Path(__file__).resolve().parents[1]


def git(repo, *args):
    p = subprocess.run(['git', '-C', str(repo), *args], capture_output=True, check=True)
    return p.stdout.decode('utf-8')

def require_ancestor(repo, ancestor, descendant):
    result = subprocess.run(['git', '-C', str(repo), 'merge-base', '--is-ancestor',
                             ancestor, descendant], capture_output=True)
    if result.returncode:
        raise ValueError('NOT_DESCENDANT')


def canonical(prefix, row):
    return prefix + json.dumps(row, sort_keys=True, separators=(',', ':'), ensure_ascii=False)


def record(lines, prefix, kind):
    selected = [line for line in lines if line.startswith(prefix)]
    if not selected:
        return None
    if len(selected) != 1:
        raise ValueError('DUPLICATE_RECORD')
    row = json.loads(selected[0][len(prefix):])
    schema = json.loads((INSTALL / 'config/judges-repair.schema.json').read_bytes())
    try:
        Draft202012Validator({'$ref': '#/$defs/' + kind, '$defs': schema['$defs']}).validate(row)
    except ValidationError as error:
        raise ValueError('SCHEMA ' + str(error)) from error
    if selected[0] != canonical(prefix, row):
        raise ValueError('NONCANONICAL_RECORD')
    for target in ([row['verdictPath']] if kind == 'repair' else row['paths']):
        if any(part in ('.', '..') for part in target.split('/')):
            raise ValueError('PATH_COMPONENT')
    return row


def classify(repo, role, obj, subject=None, repo_id=None, freeze_contract=None):
    """Only a committed, addressed correction gets the exception; no ledger writes."""
    if not re.fullmatch('[0-9a-f]{40}', obj):
        return 'ordinary'
    message = git(repo, 'show', '-s', '--format=%B', obj)
    row = record(message.splitlines(), 'JUDGES_REPAIR ', 'repair')
    if row is None:
        return 'ordinary'
    resolver = subprocess.run(['bash', str(INSTALL / 'scripts/profile_resolver.sh'),
                               '--repo', str(repo)], capture_output=True, check=True,
                              env={**os.environ, 'HARNESS_PROJECT_LAYER_ROOT': str(repo)})
    profile = json.loads(resolver.stdout)
    actual_repo = profile['repoId']['value']
    verdict_dir = profile['workflowPaths']['verdicts']['value'].rstrip('/')
    if (row['repoId'] != actual_repo or (repo_id is not None and row['repoId'] != repo_id)
            or (subject is not None and row['subjectId'] != subject)):
        raise ValueError('ADDRESS')
    proof_role = row['role']
    directory = {'critic': 'critic', 'adversary': 'adversary', 'reviewer': 'review'}[proof_role]
    path = row['verdictPath']
    if not path.startswith(verdict_dir + '/' + directory + '/') or not path.endswith('.md'):
        raise ValueError('VERDICT_PATH')
    commit = row['verdictCommit']
    require_ancestor(repo, commit, obj)
    if git(repo, 'show', '-s', '--format=%an', commit).strip() != proof_role:
        raise ValueError('VERDICT_AUTHOR')
    changed = git(repo, 'diff-tree', '--no-commit-id', '--name-only', '-r', commit).splitlines()
    if path not in changed:
        raise ValueError('VERDICT_NOT_WRITTEN')
    lines = git(repo, 'show', commit + ':' + path).splitlines()
    if lines[:1] != ['FAIL']:
        raise ValueError('NOT_FAIL')
    objects = [line[7:] for line in lines if line.startswith('OBJECT=')]
    if len(objects) != 1 or not re.fullmatch('[0-9a-f]{40}', objects[0]):
        raise ValueError('VERDICT_OBJECT')
    checked = objects[0]
    require_ancestor(repo, checked, commit)
    if checked == obj or commit == obj:
        raise ValueError('NO_NEW_OBJECT')
    court = [line for line in lines if line.startswith('СУД: ')]
    if len(court) != 1:
        raise ValueError('COURT_ROW')
    fields = dict(piece.strip().split('=', 1) for piece in court[0][5:].split(';') if '=' in piece)
    if any(fields.get(k) != v for k, v in
           [('repo', row['repoId']), ('предмет', row['subjectId']), ('роль', proof_role)]):
        raise ValueError('COURT_ADDRESS')
    # Each block is its own standard Markdown section, not a quoted substring.
    heading = '## БЛОК ' + row['blockId']
    if lines.count(heading) != 1:
        raise ValueError('BLOCK_ID')
    start = lines.index(heading) + 1
    end = next((i for i in range(start, len(lines)) if lines[i].startswith('## ')), len(lines))
    defect = record(lines[start:end], 'JUDGES_DEFECT ', 'defect')
    if defect is None or defect['id'] != row['blockId']:
        raise ValueError('DEFECT_RECORD')
    # The receipt must name the immediately preceding verdict of this class/subject.
    history = git(repo, 'log', '--format=%H', commit + '..' + obj, '--',
                  verdict_dir + '/' + directory + '/').splitlines()
    for newer in history:
        if git(repo, 'show', '-s', '--format=%an', newer).strip() != proof_role:
            continue
        for name in git(repo, 'diff-tree', '--no-commit-id', '--name-only', '-r', newer,
                        '--', verdict_dir + '/' + directory + '/').splitlines():
            body = git(repo, 'show', newer + ':' + name)
            for line in body.splitlines():
                if line.startswith('СУД: '):
                    address = dict(part.strip().split('=', 1) for part in line[5:].split(';')
                                   if '=' in part)
                    if address.get('предмет') == row['subjectId']:
                        raise ValueError('STALE_VERDICT')
    delta = git(repo, 'diff', '--name-only', '-z', commit, obj).split('\0')
    delta = set(filter(None, delta))
    if not delta or not delta.issubset(set(defect['paths'])):
        raise ValueError('UNADDRESSED_DIFF')
    if proof_role != role:
        return 'ordinary'
    if freeze_contract in delta:
        return 'ordinary'
    return 'repair'


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--repo', required=True)
    p.add_argument('--role', required=True, choices=['critic', 'adversary', 'reviewer'])
    p.add_argument('--object', required=True)
    p.add_argument('--subject')
    p.add_argument('--repo-id')
    p.add_argument('--freeze-contract')
    a = p.parse_args()
    try:
        print(classify(a.repo, a.role, a.object, a.subject, a.repo_id, a.freeze_contract))
        return 0
    except (ValueError, KeyError, OSError, subprocess.SubprocessError) as error:
        print('ОТКАЗ: JUDGES_REPAIR_INVALID ' + str(error), file=sys.stderr)
        return 1
    except Exception as error:
        if error.__class__.__module__.startswith('jsonschema'):
            print('ОТКАЗ: JUDGES_REPAIR_INVALID SCHEMA', file=sys.stderr)
            return 1
        raise


if __name__ == '__main__':
    raise SystemExit(main())
