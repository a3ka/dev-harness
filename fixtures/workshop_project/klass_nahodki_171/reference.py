#!/usr/bin/env python3
"""Executable construction of the shared ODIN-KLASS door (not production)."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
from jsonschema import Draft202012Validator, ValidationError

HEX = r'[0-9a-f]{40}'
RECORD = {'type': 'object', 'additionalProperties': False,
          'required': ['scope', 'repoId', 'class', 'verdicts'],
          'properties': {'scope': {'type': 'string', 'pattern': '^[0-9a-f]{64}$'},
                         'repoId': {'type': 'string', 'minLength': 1},
                         'class': {'enum': [f'К-{n:02}' for n in range(1, 18)]},
                         'verdicts': {'type': 'array', 'minItems': 2, 'maxItems': 2,
                                      'uniqueItems': True,
                                      'items': {'type': 'string', 'pattern': '^' + HEX + '$'}}}}


def run(argv):
    p = subprocess.run(argv, capture_output=True, text=True, timeout=30)
    if p.returncode:
        raise RuntimeError('TOOL_UNAVAILABLE ' + repr(argv) + ': ' + p.stderr.strip())
    return p.stdout


def git(repo, *args):
    return run(['git', '-C', str(repo), *args]).rstrip('\n')


def resolved(root, repo):
    data = json.loads(run(['bash', str(root / 'scripts/profile_resolver.sh'), '--repo', str(repo)]))
    return data


def check(root, repo, state, role):
    if role == 'arbiter':  # arbiter-escape
        return 0
    if not state.is_dir():
        raise RuntimeError('STATE_UNAVAILABLE')
    profile = resolved(root, repo)
    repo_id = profile['repoId']['value']
    verdict_dir = profile['workflowPaths']['verdicts']['value']
    ledger = state / 'uchet.jsonl'
    if not ledger.exists() and not ledger.is_symlink():
        return 0
    events = [json.loads(line) for line in ledger.read_text().splitlines() if line]
    starts = [e for e in events if e.get('t') == 'START' and e.get('repoId') == repo_id
              and e.get('klass') == 'sudja']  # own-repo
    if not starts:
        return 0
    scope = hashlib.sha256(str(state.resolve(strict=True)).encode()).hexdigest()
    commits = git(repo, 'log', '--all', '--full-history', '--format=%H', '--', verdict_dir).splitlines()
    occurrences = {}
    receipts = []
    seen = set()
    for commit in commits:
        author = git(repo, 'show', '-s', '--format=%an', commit)
        paths = git(repo, 'diff-tree', '--root', '--diff-filter=d', '--no-commit-id', '--name-only', '-r', commit, '--', verdict_dir).splitlines()
        for path in paths:
            if not path.endswith('.md'):
                continue
            shown = subprocess.run(['git', '-C', str(repo), 'show', commit + ':' + path],
                                   capture_output=True, timeout=30)
            if shown.returncode:
                raise RuntimeError('TOOL_UNAVAILABLE git show: ' + shown.stderr.decode('utf-8', 'replace').strip())
            raw = shown.stdout
            text = raw.decode('utf-8', 'replace').rstrip('\n')
            if author == 'arbiter':  # arbiter-author
                if Path(path).is_relative_to(Path(verdict_dir) / 'arbitration'):  # receipt-path
                    for line in text.splitlines():
                        if line.startswith('ОДИН-КЛАСС: '):
                            record = json.loads(line.removeprefix('ОДИН-КЛАСС: '))
                            Draft202012Validator(RECORD).validate(record)
                            receipts.append((commit, record))
            if text.splitlines()[0:1] != ['FAIL']:  # fail-only
                continue
            fields = {}
            for line in text.splitlines():
                if line.startswith('СУД: '):
                    fields.update(item.strip().split('=', 1) for item in line[5:].split(';') if '=' in item)
            if fields.get('роль') != author:
                continue
            matching = [e for e in starts if e.get('holder') == fields.get('сессия')
                        and e.get('subjectId') == fields.get('предмет')
                        and e.get('rol') == author
                        and ('OBJECT=' + e.get('object', '')) in text.splitlines()]  # full-address
            if not matching:
                continue
            # The existing grammar, including committed-history link resolution, is the oracle.
            if '## Карта классов' not in text.splitlines():
                continue
            try:
                raw.decode('utf-8')
            except UnicodeDecodeError as error:  # owner word harness/ODIN-KLASS-UTF8
                print('ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED ' + json.dumps(
                    dict(commit=commit, path=path, reason='blob не UTF-8: ' + str(error)),
                    ensure_ascii=False, separators=(',', ':')), file=sys.stderr)  # non-utf8-warning
                continue  # non-utf8-skip-whole
            blob = git(repo, 'rev-parse', commit + ':' + path)
            p = subprocess.run(['bash', '-c',
                                'source "$1"; text="$(karta_tekst_bloha "$3" "$5")" || { printf "%s" "$text"; exit 1; }; '
                                'karta_proverit "$text" "$3" "$4" --content',
                                'karta171', str(root / 'scripts/lib_karta_sdachi.sh'), text, str(repo), path, blob],
                               capture_output=True, text=True, timeout=30)
            if p.returncode == 1 and p.stdout and not p.stderr:  # historical-invalid
                print('ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED ' + json.dumps(
                    {'commit': commit, 'path': path, 'reason': p.stdout.strip()},
                    ensure_ascii=False, separators=(',', ':')), file=sys.stderr)  # historical-warning
                continue  # historical-skip-whole
            if p.returncode:
                raise RuntimeError('KARTA_UNAVAILABLE ' + p.stdout + p.stderr)
            for line in p.stdout.splitlines():
                klass, status = line.split('\t')
                if status != 'блок':  # block-status
                    continue
                subject = fields['предмет']
                key = (klass, subject, commit)
                if key not in seen:  # distinct-subject
                    seen.add(key)
                    occurrences.setdefault(klass, []).append((subject, commit))
    blocked = []
    for klass, evidence in occurrences.items():
        if len({n for n, _ in evidence}) < 2:  # second-subject
            continue
        # Evidence pair order is immaterial; a receipt may cover any two distinct subjects.
        valid = False
        for commit, record in receipts:
            ids = record['verdicts']
            subjects = {n for n, sha in evidence if sha in ids}
            if (record['scope'] == scope and record['repoId'] == repo_id  # receipt-scope
                    and record['class'] == klass and len(subjects) == 2):  # receipt-class
                valid = True
        if not valid:
            blocked.append(klass)
    if blocked:
        print('ОТКАЗ: ODIN_KLASS ' + ','.join(sorted(blocked)), file=sys.stderr)  # class-diagnosis
        return 1
    return 0


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--repo', type=Path, required=True)
    p.add_argument('--sostojanie', type=Path, required=True)
    p.add_argument('--role', choices=['critic', 'adversary', 'reviewer', 'arbiter'], default='critic')
    args = p.parse_args()
    try:
        return check(Path(__file__).resolve().parents[1], args.repo, args.sostojanie, args.role)
    except (OSError, ValueError, RuntimeError, KeyError, ValidationError, subprocess.TimeoutExpired) as error:
        print('NOT_IMPLEMENTED: ODIN_KLASS_UNAVAILABLE ' + str(error), file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
