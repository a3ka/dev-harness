#!/usr/bin/env python3
"""Honest executable specimen, only for owned disposable Git worlds, not production."""
import argparse
import copy
from dataclasses import dataclass
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
IGNORE = ('tooling/fixtures/private-ports/manifest.json', 'version')
CHECKS = ['official-pin-bytes', 'check_architecture_pin.sh', 'push_product.sh']


class Refusal(Exception):
    pass

@dataclass(frozen=True)
class JsonNumber:
    """И4 number-token equality, without conversion to a machine numeric type."""
    literal: str


def without_versions(value):
    """Dishonest recursive exclusion, used only by the addressed specimen."""
    if isinstance(value, dict):
        return {key: without_versions(item) for key, item in value.items() if key != 'version'}
    if isinstance(value, list):
        return [without_versions(item) for item in value]
    return value



def command(*argv, data=None, env=None):
    result = subprocess.run([str(x) for x in argv], input=data, capture_output=True, env=env)
    if result.returncode:
        raise Refusal('PIN_INPUT')
    return result.stdout


def git(root, *argv):
    return command('git', '-c', 'core.hooksPath=/dev/null', '-c', 'core.fsmonitor=false',
                   '-C', root, *argv)


def document(raw, number_parser=None):
    def unique(pairs):
        value = {}
        for key, item in pairs:
            if key in value:
                raise Refusal('PIN_INPUT')
            value[key] = item
        return value
    try:
        numbers = {} if number_parser is None else {'parse_int': number_parser, 'parse_float': number_parser}
        return json.loads(raw, object_pairs_hook=unique,
                          parse_constant=lambda _: (_ for _ in ()).throw(Refusal('PIN_INPUT')), **numbers)
    except (ValueError, UnicodeError) as error:
        raise Refusal('PIN_INPUT') from error


def full_sha(root, value):
    if not re.fullmatch('[0-9a-f]{40}', value):
        raise Refusal('PIN_SHA')
    if git(root, 'rev-parse', value + '^{commit}').decode().strip() != value:
        raise Refusal('PIN_SHA')
    return value


def safe_path(value):
    path = PurePosixPath(value)
    if not value or path.is_absolute() or any(p in ('', '.', '..') for p in value.split('/')) \
            or any(ord(c) < 32 for c in value) or '\\' in value or ':' in value:
        raise Refusal('PIN_PATH')
    return value


def tree(root, revision, package):
    entries = git(root, 'ls-tree', '-r', '-z', revision, '--', package + '/').split(b'\0')
    result = {}
    for entry in filter(None, entries):
        metadata, raw_path = entry.split(b'\t', 1)
        mode, kind, oid = metadata.decode().split()
        if kind != 'blob':
            raise Refusal('PIN_INPUT')
        result[raw_path.decode()] = (mode, git(root, 'cat-file', 'blob', oid))
    if not result:
        raise Refusal('PIN_PACKAGE')
    return result


def compare(root, older, newer, package, mutant=None):
    full_sha(root, older)
    full_sha(root, newer)
    safe_path(package)
    left, right = tree(root, older, package), tree(root, newer, package)
    changed = sorted(key for key in left.keys() | right.keys() if left.get(key) != right.get(key))

    def normalized(files):
        result = {}
        for name, (mode, raw) in files.items():
            is_json = name.endswith('.json') and mode in ('100644', '100755')
            number_parser = float if mutant == 'float-numbers' else None if mutant == 'node-numbers' else JsonNumber
            value = document(raw, number_parser) if is_json else raw
            if name == IGNORE[0] and isinstance(value, dict):
                value = copy.deepcopy(value)
                value.pop(IGNORE[1], None)
                if mutant == 'arbitrary-field':
                    value.pop('status', None)
                if mutant == 'recursive-version':
                    value = without_versions(value)
            if is_json and mutant == 'node-numbers':
                value = command('node', HERE / 'canonical.cjs', '--bytes',
                                data=json.dumps(value).encode())
            result[name] = (mode, value)
        return result

    same = normalized(left) == normalized(right)
    exact = not changed
    if mutant == 'number-excluded' and same:
        exact = True
        changed = []
    result = {'kind': 'pin-package-comparison/1', 'byteEqual': exact,
              'semanticEqual': same, 'changedFiles': changed,
              'ignoredFields': [IGNORE[0] + '#/version'], 'admission': 'NOT_EVALUATED'}
    return (0 if exact or (mutant == 'semantic-admits' and same) else 1), result


def incorrect_digest(value, mutant):
    """Addressed dishonest encoders; never used as the expected-value oracle."""
    def encode(item):
        if isinstance(item, dict):
            keys = sorted(item, key=lambda key: key.encode('utf-16-be'))
            if mutant == 'truncated-numeric-keys':
                item = {key[:10] if key.isascii() and key.isdecimal() and len(key) > 10 else key: value
                        for key, value in item.items()}
                keys = sorted(item, key=lambda key: key.encode('utf-16-be'))
            def index(key):
                if not key.isascii() or not key.isdecimal() or (len(key) > 1 and key[0] == '0'):
                    return False
                if mutant == 'all-digit-indices':
                    return True
                if mutant == 'unbounded-index-int':
                    return int(key) < 4294967295
                return len(key) <= 10 and int(key) < 4294967295
            if mutant != 'utf16-digest':
                indices = [key for key in keys if index(key)]
                if mutant != 'string-index-digest':
                    indices.sort(key=lambda key: (len(key), key))
                keys = indices + [key for key in keys if key not in indices]
            return '{' + ','.join(json.dumps(key) + ':' + encode(item[key]) for key in keys) + '}'
        if isinstance(item, list):
            return '[' + ','.join(map(encode, item)) + ']'
        # Native Node spelling isolates this mutation to object-key order.
        return command('node', HERE / 'canonical.cjs', '--bytes',
                       data=json.dumps(item).encode()).decode()
    return hashlib.sha256(encode(value).encode()).hexdigest()


def prepare(root, target, product, branch, work_item, mutant=None):
    def product_git(*argv):
        options = []
        if mutant != 'filters-enabled':
            # Discover configured drivers without evaluating them. Empty process
            # disables the protocol driver; cat preserves raw bytes for both paths.
            found = subprocess.run(['git', '-C', str(product), 'config', '--null', '--name-only',
                                    '--get-regexp', r'^filter\..*\.(clean|smudge|process|required)$'],
                                   capture_output=True)
            if found.returncode not in (0, 1):
                raise Refusal('PIN_INPUT')
            for key in filter(None, found.stdout.decode().split('\0')):
                field = key.rsplit('.', 1)[1]
                options += ['-c', key + '=' + (
                    'false' if field == 'required' else '' if field == 'process' else 'cat')]
        if mutant != 'hooks-enabled':
            options += ['-c', 'core.hooksPath=/dev/null']
        if mutant != 'fsmonitor-enabled':
            options += ['-c', 'core.fsmonitor=false']
        return command('git', *options, '-C', product, *argv,
                       env=dict(os.environ, GIT_OPTIONAL_LOCKS='0'))

    full_sha(root, target)
    if not re.fullmatch('[A-Z][A-Z0-9]*-[1-9][0-9]*', work_item):
        raise Refusal('PIN_WORK_ITEM')
    if not re.fullmatch('pin/[A-Za-z0-9][A-Za-z0-9._/-]*', branch) \
            or product_git('check-ref-format', '--branch', branch).decode().strip() != branch:
        raise Refusal('PIN_BRANCH')
    exists = subprocess.run(['git', '-C', str(product), 'show-ref', '--verify', '--quiet',
                             'refs/heads/' + branch], capture_output=True)
    if exists.returncode == 0:
        raise Refusal('PIN_BRANCH_EXISTS')
    if product_git('status', '--porcelain', '--untracked-files=all'):
        raise Refusal('PIN_DIRTY')
    if (Path(product) / 'architecture.lock.json').is_symlink():
        raise Refusal('PIN_PATH')
    base = git(product, 'rev-parse', 'HEAD').decode().strip()
    lock = document(git(product, 'show', base + ':architecture.lock.json'))
    if not isinstance(lock, dict) or lock.get('format') != 'complioros-architecture-pin/1' \
            or lock.get('repository') != 'a3ka/CompliorOS-architecture':
        raise Refusal('PIN_LOCK')
    full_sha(root, lock.get('commit', ''))
    if subprocess.run(['git', '-C', str(root), 'merge-base', '--is-ancestor',
                       lock['commit'], target], capture_output=True).returncode:
        raise Refusal('PIN_FORWARD')
    raw_snapshot = git(root, 'show', target + ':governance/baseline/approved.json')
    snapshot = document(raw_snapshot, float)
    manifest = document(git(root, 'show', target + ':governance/snapshot-candidate/manifest.json'))
    digest = command('node', HERE / 'canonical.cjs', data=raw_snapshot).decode().strip()
    if mutant in ('utf16-digest', 'string-index-digest', 'unbounded-index-int',
                  'all-digit-indices', 'truncated-numeric-keys'):
        digest = incorrect_digest(snapshot, mutant)
    number = manifest.get('snapshotNumber')
    if manifest.get('status') != 'APPROVED' or manifest.get('approvalStatus') != 'GRANTED' \
            or type(number) is not int or number < 1 or manifest.get('digest') != digest \
            or (snapshot.get('snapshot') is not None and snapshot['snapshot'] != number):
        raise Refusal('PIN_APPROVAL')
    files = lock.get('files', {})
    if not isinstance(files, dict):
        raise Refusal('PIN_LOCK')
    hashes = {}
    for path in files:
        safe_path(path)
        hashes[path] = hashlib.sha256(git(root, 'show', target + ':' + path)).hexdigest()
    lock.update(commit=target, snapshot=number, snapshotDigest=digest,
                status='APPROVED', workItem=work_item)
    if 'files' in lock:
        lock['files'] = hashes
    original_head = product_git('symbolic-ref', 'HEAD').decode().strip()
    try:
        product_git('switch', '-c', branch)
        (Path(product) / 'architecture.lock.json').write_text(json.dumps(lock, ensure_ascii=False, indent=2) + '\n')
    except (OSError, Refusal):
        if mutant != 'rollback-absent':
            product_git('symbolic-ref', 'HEAD', original_head)
            product_git('update-ref', '-d', 'refs/heads/' + branch)
        raise
    if mutant == 'publish':
        git(product, 'push', 'origin', branch)
    if mutant == 'merge':
        git(product, 'merge', '--ff-only', 'HEAD')
    if mutant == 'sign':
        (Path(product) / 'OWNER_APPROVAL.md').write_text('OWNER_APPROVAL: synthetic authorization\n')
    return 0, {'kind': 'pin-pr-preparation/1', 'branch': branch, 'base': base, 'target': target,
               'changedFiles': ['architecture.lock.json'], 'packageFiles': sorted(files),
               'admission': 'NOT_EVALUATED', 'requiredChecks': CHECKS}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--mutation', default=None)
    subs = parser.add_subparsers(dest='operation', required=True)
    prep = subs.add_parser('prepare')
    prep.add_argument('architecture')
    prep.add_argument('target')
    prep.add_argument('product')
    prep.add_argument('--branch', required=True)
    prep.add_argument('--work-item', required=True)
    comp = subs.add_parser('compare')
    comp.add_argument('architecture')
    comp.add_argument('older')
    comp.add_argument('newer')
    comp.add_argument('package')
    args = parser.parse_args()
    try:
        if args.operation == 'prepare':
            rc, result = prepare(args.architecture, args.target, args.product,
                                 args.branch, args.work_item, args.mutation)
        else:
            rc, result = compare(args.architecture, args.older, args.newer, args.package, args.mutation)
        print(json.dumps(result, ensure_ascii=False, sort_keys=True))
        return rc
    except Refusal as error:
        print(str(error), file=sys.stderr)
        return 1
    except (OSError, subprocess.SubprocessError) as error:
        print('PIN_INFRA: ' + str(error), file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
