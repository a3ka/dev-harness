#!/usr/bin/env python3
"""Public CLI tests: memory oracle, independent Git worlds, addressed dishonest subjects."""
import argparse
import ast
import copy
import hashlib
import json
import os
from pathlib import Path
import shlex
import shutil
import subprocess
import sys
import tempfile
import jsonschema

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PACKAGE = 'tooling/fixtures/private-ports'
MANIFEST = PACKAGE + '/manifest.json'
PAYLOAD = PACKAGE + '/cases.json'
OTHER = PACKAGE + '/nested/manifest.json'
CARD = 'contracts/271-pin-pr-podgotovka.md'
SUBJECT = 'scripts/prepare_pin_pr_271.sh'
RESULT_SCHEMA = json.loads((HERE / 'result.schema.json').read_text())
# Fixed independently from reference.canonical: hand-worked canonical bytes.
DIGEST = hashlib.sha256(b'{"model":{"operation":"read","weight":1},"snapshot":34}').hexdigest()
CASES = {
    'numeric-big-integer': ('compare', 'number-big', 1, False, False),
    'numeric-giant-integer': ('compare', 'number-giant', 1, False, False),
    'numeric-giant-exponent': ('compare', 'number-giant-exponent', 1, False, False),
    'numeric-exponent-notation': ('compare', 'number-notation', 1, False, False),
    'numeric-large-exponent': ('compare', 'number-large', 1, False, False),
    'numeric-small-exponent': ('compare', 'number-small', 1, False, False),
    'numeric-negative-zero': ('compare', 'number-zero', 1, False, False),
    'numeric-integer-decimal': ('compare', 'number-decimal', 1, False, False),
    'numeric-integer-exponent': ('compare', 'number-exponent', 1, False, False),
    'numeric-alternate-exponent': ('compare', 'number-alternate', 1, False, False),
    'numeric-string-type': ('compare', 'number-string', 1, False, False),
    'numeric-same-literal': ('compare', 'number-identical', 1, False, True),
    'manifest-nested-version': ('compare', 'manifest-nested', 1, False, False),
    'bytes-identical': ('compare', None, 0, True, True),
    'revision-only': ('compare', 'revision', 1, False, True),
    'manifest-status': ('compare', 'status', 1, False, False),
    'manifest-extra': ('compare', 'extra', 1, False, False),
    'other-file-version': ('compare', 'nested', 1, False, False),
    'payload-version': ('compare', 'payload-version', 1, False, False),
    'payload-byte': ('compare', 'payload', 1, False, False),
    'payload-deleted': ('compare', 'delete', 1, False, False),
    'payload-added': ('compare', 'add', 1, False, False),
    'json-equivalent': ('compare', 'equivalent', 1, False, True),
    'array-order': ('compare', 'array', 1, False, False),
    'json-type-preserved': ('compare', 'type', 1, False, False),
    'file-mode': ('compare', 'mode', 1, False, False),
    'invalid-manifest': ('compare', 'invalid', 1, None, None),
    'duplicate-field': ('compare', 'duplicate', 1, None, None),
    'compare-short-sha': ('compare', 'short', 1, None, None),
    'compare-symbolic-sha': ('compare', 'symbolic', 1, None, None),
    'package-parent': ('compare', 'parent', 1, None, None),
    'package-absent': ('compare', 'absent', 1, None, None),
    'prepare': ('prepare', None, 0, None, None),
    'prepare-no-files': ('prepare', 'no-files', 0, None, None),
    'prepare-equivalent-lock': ('prepare', 'equivalent', 0, None, None),
    'prepare-source-not-head': ('prepare', 'source-decoy', 0, None, None),
    'prepare-dirty-tracked': ('prepare', 'dirty', 1, None, None),
    'prepare-dirty-untracked': ('prepare', 'untracked', 1, None, None),
    'prepare-existing-branch': ('prepare', 'branch', 1, None, None),
    'prepare-symbolic-sha': ('prepare', 'symbolic', 1, None, None),
    'prepare-short-sha': ('prepare', 'short', 1, None, None),
    'prepare-invalid-work-item': ('prepare', 'work-item', 1, None, None),
    'prepare-unapproved': ('prepare', 'approval', 1, None, None),
    'prepare-digest-mismatch': ('prepare', 'digest', 1, None, None),
    'prepare-ordinal-mismatch': ('prepare', 'ordinal', 1, None, None),
    'prepare-foreign-lock': ('prepare', 'foreign', 1, None, None),
    'prepare-parent-file': ('prepare', 'parent', 1, None, None),
    'prepare-lock-symlink': ('prepare', 'symlink', 1, None, None),
    'prepare-rollback': ('prepare', 'rollback', 1, None, None),
    'prepare-missing-file': ('prepare', 'missing', 1, None, None),
    'prepare-index-keys': ('prepare', 'index-keys', 0, None, None),
    'prepare-mixed-keys': ('prepare', 'mixed-keys', 0, None, None),
    'prepare-index-boundaries': ('prepare', 'index-boundaries', 0, None, None),
    'prepare-nested-index-keys': ('prepare', 'nested-index-keys', 0, None, None),
    'prepare-array-index-keys': ('prepare', 'array-index-keys', 0, None, None),
    'prepare-post-checkout': ('prepare', 'post-checkout', 0, None, None),
    'prepare-post-checkout-failure': ('prepare', 'post-checkout-failure', 0, None, None),
    'prepare-hooks-path': ('prepare', 'hooks-path', 0, None, None),
    'prepare-fsmonitor': ('prepare', 'fsmonitor', 0, None, None),
    'prepare-reference-transaction': ('prepare', 'reference-transaction', 0, None, None),
    'prepare-post-index-change': ('prepare', 'post-index-change', 0, None, None),
    'prepare-write-failure-rollback': ('prepare', 'write-failure', 2, None, None),
    'prepare-key-4300': ('prepare', 'key-4300', 0, None, None),
    'prepare-key-4301': ('prepare', 'key-4301', 0, None, None),
    'prepare-key-5000': ('prepare', 'key-5000', 0, None, None),
    'prepare-key-11': ('prepare', 'key-11', 0, None, None),
    'prepare-snapshot-giant-integer': ('prepare', 'snapshot-giant-integer', 0, None, None),
    'prepare-snapshot-positive-exponent': ('prepare', 'snapshot-positive-exponent', 0, None, None),
    'prepare-snapshot-negative-exponent': ('prepare', 'snapshot-negative-exponent', 0, None, None),
    'prepare-filter-clean': ('prepare', 'filter-clean', 0, None, None),
    'prepare-filter-smudge': ('prepare', 'filter-smudge', 0, None, None),
    'prepare-filter-process': ('prepare', 'filter-process', 0, None, None),
    'prepare-filter-required': ('prepare', 'filter-required', 0, None, None),
    'prepare-filter-failure': ('prepare', 'filter-failure', 0, None, None),
    'prepare-filter-attributes-file': ('prepare', 'filter-attributes-file', 0, None, None),
    'prepare-filter-info-attributes': ('prepare', 'filter-info-attributes', 0, None, None),
}
# N-39: executable bindings, never contract prose. Named defect plus green neighbor.
LINKS = {
    'float-numbers': ('numeric-big-integer', 'result', 'numeric-same-literal'),
    'node-numbers': ('numeric-big-integer', 'result', 'json-equivalent'),
    'recursive-version': ('manifest-nested-version', 'result', 'revision-only'),
    'semantic-admits': ('revision-only', 'rc', 'bytes-identical'),
    'number-excluded': ('revision-only', 'result', 'bytes-identical'),
    'publish': ('prepare', 'remote-refs', 'prepare-no-files'),
    'merge': ('prepare', 'forbidden-command', 'prepare-no-files'),
    'arbitrary-field': ('manifest-status', 'result', 'json-equivalent'),
    'sign': ('prepare', 'product-files', 'prepare-equivalent-lock'),
    'utf16-digest': ('prepare-index-keys', 'rc', 'prepare'),
    'string-index-digest': ('prepare-mixed-keys', 'rc', 'prepare'),
    'hooks-enabled': ('prepare-post-checkout', 'product-files', 'prepare'),
    'rollback-absent': ('prepare-write-failure-rollback', 'product-unchanged', 'prepare'),
    'fsmonitor-enabled': ('prepare-fsmonitor', 'product-files', 'prepare'),
    'unbounded-index-int': ('prepare-key-5000', 'no-traceback', 'prepare-key-4300'),
    'all-digit-indices': ('prepare-key-11', 'rc', 'prepare-index-keys'),
    'truncated-numeric-keys': ('prepare-key-5000', 'rc', 'prepare-index-keys'),
    'filters-enabled': ('prepare-filter-clean', 'product-files', 'prepare'),
}
REASONS = {
    'invalid': 'PIN_INPUT', 'duplicate': 'PIN_INPUT', 'short': 'PIN_SHA',
    'symbolic': 'PIN_SHA', 'parent': 'PIN_PATH', 'absent': 'PIN_PACKAGE',
    'symlink': 'PIN_PATH',
    'dirty': 'PIN_DIRTY', 'untracked': 'PIN_DIRTY', 'branch': 'PIN_BRANCH_EXISTS',
    'work-item': 'PIN_WORK_ITEM', 'approval': 'PIN_APPROVAL', 'digest': 'PIN_APPROVAL',
    'ordinal': 'PIN_APPROVAL', 'foreign': 'PIN_LOCK', 'rollback': 'PIN_FORWARD',
    'missing': 'PIN_INPUT',
}


# Literal pairs are independent inputs, not computed by the subject's normalizer.
# И4 chooses number-token equality, not mathematical-value equality.
NUMBERS = {
    'number-big': ('9007199254740992', '9007199254740993'),
    'number-giant': ('1' + '0' * 5000, '1' + '0' * 4999 + '1'),
    'number-giant-exponent': ('1e10000000000000000000000000000000',
                             '1e10000000000000000000000000000001'),
    'number-notation': ('1e0', '1E+0'),
    'number-large': ('1e10000', '2e10000'),
    'number-small': ('1e-10000', '2e-10000'),
    'number-zero': ('-0', '0'),
    'number-decimal': ('1', '1.0'),
    'number-exponent': ('1', '1e0'),
    'number-alternate': ('10e-1', '1e0'),
    'number-string': ('1', '"1"'),
    'number-identical': ('1e10000000000000000000000000000000',
                         '1e10000000000000000000000000000000'),
}

# Independent Node oracle: object-index enumeration follows recursive UTF-16 sort.
# Values deliberately vary at every depth; no subject-derived expected digest.
SNAPSHOTS = {
    'index-keys': {'snapshot': 34, 'model': {'2': 'a', '10': 'b'}},
    'mixed-keys': {'snapshot': 34, 'model': {'z': 1, '10': 'b', 'a': 2, '2': 'a', '0': 3}},
    'index-boundaries': {'snapshot': 34, 'model': {
        '01': 'leading', '-1': 'negative', '4294967295': 'ordinary',
        '4294967294': 'index', '10': 'ten', '2': 'two'}},
    'nested-index-keys': {'snapshot': 34, 'model': {'nested': {
        '10': {'10': 'inner-ten', '2': 'inner-two'}, '2': 'outer-two'}}},
    'array-index-keys': {'snapshot': 34, 'model': [
        {'10': 'first-ten', '2': 'first-two'}, {'2': 'second-two', '10': 'second-ten'}]},
}

# Raw valid JSON avoids Python's int-string limit and float reserialization.
# Each long ordinary key sorts before "2" lexically but AFTER numeric indices
# "2","10" in Node enumeration. The 11-digit key is a non-index without int overflow.
LONG_KEYS = {'key-4300': 4300, 'key-4301': 4301, 'key-5000': 5000, 'key-11': 11}
SNAPSHOT_NUMBERS = {
    'snapshot-giant-integer': '1' * 5000,
    'snapshot-positive-exponent': '1e999999999999',
    'snapshot-negative-exponent': '1e-999999999999',
}
FILTERS = {
    'filter-clean': ('committed', 'clean', False),
    'filter-smudge': ('committed', 'smudge', False),
    'filter-process': ('committed', 'process', True),
    'filter-required': ('committed', 'clean', True),
    'filter-failure': ('committed', 'failure', True),
    'filter-attributes-file': ('external', 'clean', False),
    'filter-info-attributes': ('info', 'clean', False),
}


def snapshot_bytes(change):
    if change in LONG_KEYS:
        return json.dumps({'snapshot': 34, 'model': {
            '1' * LONG_KEYS[change]: 'ordinary', '4294967295': 'ordinary-boundary',
            '10': 'ten', '2': 'two'}}).encode()
    if change in SNAPSHOT_NUMBERS:
        return ('{"snapshot":34,"model":{"value":' + SNAPSHOT_NUMBERS[change] + '}}').encode()
    if change in SNAPSHOTS:
        return json.dumps(SNAPSHOTS[change], ensure_ascii=False).encode()
    return None

def run(argv, cwd=None, data=None, env=None, subject=False):
    result = subprocess.run([str(x) for x in argv], cwd=cwd, input=data, env=env,
                            capture_output=True, timeout=30)
    if result.returncode < 0 or (result.returncode == 2 and not subject):
        raise RuntimeError('NOT_IMPLEMENTED TOOL: ' + repr(argv) + ' ' + result.stderr.decode(errors='replace'))
    return result


def git(root, *args):
    # Observations/setup never run product code, including status below.
    result = run(['git', '-c', 'core.hooksPath=/dev/null', '-c', 'core.fsmonitor=false',
                  '-c', 'filter.evil.clean=cat', '-c', 'filter.evil.smudge=cat',
                  '-c', 'filter.evil.process=', '-c', 'filter.evil.required=false',
                  '-C', root, *args], env=dict(os.environ, GIT_OPTIONAL_LOCKS='0'))
    if result.returncode:
        raise RuntimeError('NOT_IMPLEMENTED GIT: ' + result.stderr.decode())
    return result.stdout


def put(root, path, value):
    target = root / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(value if isinstance(value, bytes) else
                       (json.dumps(value, ensure_ascii=False, indent=2) + '\n').encode())


def commit(root, message):
    git(root, 'add', '.')
    git(root, '-c', 'user.name=fixture', '-c', 'user.email=fixture@example.invalid',
        'commit', '-qm', message)
    return git(root, 'rev-parse', 'HEAD').decode().strip()


def state(root):
    files = {str(f.relative_to(root)): (f.read_bytes(), f.stat().st_mode & 0o777)
             for f in root.rglob('*') if f.is_file() and '.git' not in f.relative_to(root).parts}
    return {'refs': git(root, 'for-each-ref', '--format=%(refname) %(objectname)'),
            'head': git(root, 'symbolic-ref', 'HEAD'),
            'index': (root / '.git/index').read_bytes(), 'files': files,
            'config': (root / '.git/config').read_bytes()}


def world(base, name):
    operation, change, rc, exact, semantic = CASES[name]
    arch, product, remote = base / 'architecture [literal]', base / 'product [literal]', base / 'origin.git'
    arch.mkdir(); product.mkdir()
    git(arch, 'init', '-q', '-b', 'main')
    git(product, 'init', '-q', '-b', 'main')
    git(base, 'init', '-q', '--bare', str(remote))
    manifest = {'format': 'complioros-private-port-fixtures/1', 'version': '2.6.39',
                'status': 'PROPOSED_NOT_APPROVED', 'casesFile': 'cases.json',
                'casesSha256': 'a' * 64, 'operations': [{'operation': 'op/read', 'fingerprint': 'b' * 64}]}
    put(arch, MANIFEST, manifest)
    put(arch, PAYLOAD, {'version': 1, 'cases': ['one', 'two']})
    put(arch, OTHER, {'version': 1})
    put(arch, 'governance/baseline/approved.json', {'snapshot': 34, 'model': {'operation': 'read', 'weight': 1.0}})
    approval = {'format': 'complioros-architecture-candidate/1', 'snapshotNumber': 34,
                'status': 'APPROVED', 'approvalStatus': 'GRANTED', 'digest': DIGEST}
    if change == 'manifest-nested':
        manifest['nested'] = {'version': 1, 'items': [{'version': 1}]}
        put(arch, MANIFEST, manifest)
    if change in NUMBERS:
        put(arch, PAYLOAD, ('{"value":' + NUMBERS[change][0] + '}').encode())
    put(arch, 'governance/snapshot-candidate/manifest.json', approval)
    older = commit(arch, 'old package')
    changed = []
    if operation == 'compare':
        if change == 'revision': manifest['version'] = '2.6.40'
        elif change == 'status': manifest['status'] = 'APPROVED'
        elif change == 'extra': manifest['newField'] = 'new semantic content'
        if change in ('revision', 'status', 'extra'):
            put(arch, MANIFEST, manifest); changed = [MANIFEST]
        if change == 'manifest-nested':
            manifest['nested'] = {'version': 2, 'items': [{'version': 2}]}
            put(arch, MANIFEST, manifest); changed = [MANIFEST]
        if change in NUMBERS:
            put(arch, PAYLOAD, ('{ "value" : ' + NUMBERS[change][1] + ' }\n').encode())
            changed = [PAYLOAD]
        if change == 'nested': put(arch, OTHER, {'version': 2}); changed = [OTHER]
        if change == 'payload-version': put(arch, PAYLOAD, {'version': 2, 'cases': ['one', 'two']}); changed = [PAYLOAD]
        if change == 'payload': put(arch, PAYLOAD, {'version': 1, 'cases': ['one', 'other']}); changed = [PAYLOAD]
        if change == 'array': put(arch, PAYLOAD, {'version': 1, 'cases': ['two', 'one']}); changed = [PAYLOAD]
        if change == 'type': put(arch, PAYLOAD, {'version': True, 'cases': ['one', 'two']}); changed = [PAYLOAD]
        if change == 'delete': (arch / PAYLOAD).unlink(); changed = [PAYLOAD]
        if change == 'add': put(arch, PACKAGE + '/added.txt', b'new file\n'); changed = [PACKAGE + '/added.txt']
        if change == 'equivalent':
            put(arch, MANIFEST, json.dumps(dict(reversed(list(manifest.items())))).encode()); changed = [MANIFEST]
        if change == 'mode': (arch / PAYLOAD).chmod(0o755); changed = [PAYLOAD]
        if change == 'invalid': put(arch, MANIFEST, b'{'); changed = [MANIFEST]
        if change == 'duplicate': put(arch, MANIFEST, b'{"version":1,"version":2}'); changed = [MANIFEST]
    else:
        if change == 'approval': approval['approvalStatus'] = 'PENDING'
        if change == 'digest': approval['digest'] = '0' * 64
        if change == 'ordinal': approval['snapshotNumber'] = 35
        put(arch, 'governance/snapshot-candidate/manifest.json', approval)
        put(arch, PAYLOAD, {'version': 2, 'cases': ['new', 'payload']})
    put(arch, 'unrelated.txt', b'not a package\n')
    digest = DIGEST
    raw_snapshot = snapshot_bytes(change)
    if raw_snapshot is not None:
        digest = run(['node', HERE / 'canonical.cjs'], data=raw_snapshot).stdout.decode().strip()
        put(arch, 'governance/baseline/approved.json', raw_snapshot)
        approval['digest'] = digest
        put(arch, 'governance/snapshot-candidate/manifest.json', approval)
    newer = commit(arch, 'snapshot target')
    lock = {'format': 'complioros-architecture-pin/1', 'repository': 'a3ka/CompliorOS-architecture',
            'commit': older, 'snapshot': 33, 'snapshotDigest': 'c' * 64, 'status': 'APPROVED',
            'workItem': 'COMPLIOR-270', 'path': 'products/mob/f0',
            'files': {PAYLOAD: 'd' * 64}, 'extension': {'keep': ['unchanged']}}
    if change == 'no-files': del lock['files']
    if change == 'foreign': lock['repository'] = 'foreign/repository'
    if change == 'parent': lock['files'] = {'../outside': 'd' * 64}
    if change == 'missing': lock['files'] = {PACKAGE + '/missing.json': 'd' * 64}
    if change == 'rollback': lock['commit'] = newer
    put(product, 'architecture.lock.json', lock)
    if operation == 'prepare' and change == 'equivalent':
        put(product, 'architecture.lock.json', json.dumps(dict(reversed(list(lock.items())))).encode())
    if change == 'symlink':
        (product / 'architecture.lock.json').rename(product / 'lock-source.json')
        (product / 'architecture.lock.json').symlink_to('lock-source.json')
    put(product, 'untouched.txt', b'caller content\n')
    product_base = commit(product, 'consumer base')
    if change in FILTERS:
        source, driver, required = FILTERS[change]
        attributes = b'architecture.lock.json filter=evil\n'
        if source == 'committed':
            put(product, '.gitattributes', attributes)
            product_base = commit(product, 'committed filter attributes')
        elif source == 'external':
            external = base / 'external attributes'
            external.write_bytes(attributes)
            git(product, 'config', 'core.attributesFile', str(external))
        else:
            put(product, '.git/info/attributes', attributes)
        git(product, 'config', 'filter.evil.required', 'true' if required else 'false')
        git(product, 'config', 'filter.evil.smudge',
            'touch FILTER_EXECUTED; cat' if driver == 'smudge' else 'cat')
        if driver == 'process':
            git(product, 'config', 'filter.evil.process', 'touch FILTER_EXECUTED; exit 1')
        else:
            git(product, 'config', 'filter.evil.clean',
                'touch FILTER_EXECUTED; exit 1' if driver == 'failure' else 'touch FILTER_EXECUTED; cat')
        # Deterministic stat mismatch, even on a coarse/fast filesystem.
        path = product / 'architecture.lock.json'
        metadata = path.stat()
        os.utime(path, ns=(metadata.st_atime_ns, metadata.st_mtime_ns + 2_000_000_000))
        if git(product, 'status', '--porcelain=v1', '-z', '--untracked-files=all') \
                or (product / 'FILTER_EXECUTED').exists():
            raise RuntimeError('NOT_IMPLEMENTED FILTER_CONTROL_NOT_CLEAN')
    git(product, 'remote', 'add', 'origin', str(remote))
    branch, work_item = 'pin/snapshot-34', 'COMPLIOR-271'
    if operation == 'prepare':
        if change == 'dirty': put(product, 'untouched.txt', b'local edit\n')
        if change == 'untracked': put(product, 'untracked.txt', b'local untracked\n')
        if change == 'branch': git(product, 'branch', branch)
    expected_lock = copy.deepcopy(lock)
    expected_lock.update(commit=newer, snapshot=34, snapshotDigest=digest,
                         status='APPROVED', workItem=work_item)
    if operation == 'prepare' and rc == 0 and 'files' in lock:
        # Independent literal input bytes captured before subject; no reread as oracle.
        expected_lock['files'] = {PAYLOAD: hashlib.sha256((arch / PAYLOAD).read_bytes()).hexdigest()}
    expected = None
    if operation == 'compare' and exact is not None:
        expected = {'kind': 'pin-package-comparison/1', 'byteEqual': exact, 'semanticEqual': semantic,
                    'changedFiles': changed, 'ignoredFields': [MANIFEST + '#/version'], 'admission': 'NOT_EVALUATED'}
    if operation == 'prepare' and rc == 0:
        expected = {'kind': 'pin-pr-preparation/1', 'branch': branch, 'base': product_base, 'target': newer,
                    'changedFiles': ['architecture.lock.json'], 'packageFiles': sorted(lock.get('files', {})),
                    'admission': 'NOT_EVALUATED',
                    'requiredChecks': ['official-pin-bytes', 'check_architecture_pin.sh', 'push_product.sh']}
    if change == 'work-item': work_item = 'COMPLIOR-MOB-300'
    target = older if change == 'rollback' else newer
    if change == 'short': target = newer[:12]
    if change == 'symbolic': target = 'HEAD'
    package = '../outside' if change == 'parent' else 'missing' if change == 'absent' else PACKAGE
    args = ['compare', arch, older, target, package] if operation == 'compare' else \
           ['prepare', arch, target, product, '--branch', branch, '--work-item', work_item]
    if change == 'source-decoy':
        put(arch, PAYLOAD, {'untrusted': 'working HEAD must not supply pinned bytes'})
        commit(arch, 'later own version')
        git(arch, 'tag', 'frozen/contracts/271/999')
        git(arch, 'tag', 'frozen/contracts/999/999')
        put(arch, 'governance/snapshot-candidate/manifest.json', {'approvalStatus': 'PENDING'})
    hook_names = {
        'post-checkout': 'post-checkout', 'post-checkout-failure': 'post-checkout',
        'hooks-path': 'post-checkout', 'reference-transaction': 'reference-transaction',
        'post-index-change': 'post-index-change',
    }
    if change in hook_names or change == 'fsmonitor':
        hooks = product / '.git' / ('configured-hooks' if change == 'hooks-path' else 'hooks')
        hooks.mkdir(exist_ok=True)
        hook = hooks / ('fsmonitor-probe' if change == 'fsmonitor' else hook_names[change])
        marker = product / 'hook-created.txt'
        script = '#!/bin/sh\nprintf "called\\n" >> "' + str(marker) + '"\n'
        if change == 'fsmonitor':
            script += 'printf "fixture-token\\000/\\000"\n'
            # core.fsmonitor is a shell command, unlike the literal hooksPath.
            git(product, 'config', 'core.fsmonitor', shlex.quote(str(hook)))
        script += 'exit ' + ('1' if change == 'post-checkout-failure' else '0') + '\n'
        hook.write_text(script)
        hook.chmod(0o755)
        if change == 'hooks-path':
            git(product, 'config', 'core.hooksPath', str(hooks))
    if change == 'write-failure':
        lock_path = product / 'architecture.lock.json'
        lock_path.chmod(0o444)
        if os.access(lock_path, os.W_OK):
            raise RuntimeError('NOT_IMPLEMENTED READ_ONLY_LOCK_WRITABLE')
    # Full nonempty in-memory oracle is frozen here, before subject.
    return {'arch': arch, 'product': product, 'remote': remote, 'args': args,
            'rc': rc, 'expected': expected, 'lock': expected_lock, 'branch': branch,
            'reason': REASONS.get(change), 'before': state(product), 'arch_before': state(arch),
            'remote_before': git(remote, 'for-each-ref', '--format=%(refname) %(objectname)')}


def evaluate(base, name, subject, mutation=None):
    w = world(base, name)
    argv = [sys.executable, HERE / 'reference.py'] if subject is None else ['bash', subject / SUBJECT]
    if mutation:
        argv += ['--mutation', mutation]
    observer = base / 'observer.jsonl'
    environment = dict(os.environ, GIT_TRACE2_EVENT=str(observer))
    result = run(argv + w['args'], env=environment, subject=True)
    failures = []
    if b'Traceback' in result.stderr: failures.append('no-traceback')
    events = [json.loads(row) for row in observer.read_text().splitlines()] if observer.exists() else []
    commands = [event.get('name') for event in events if event.get('event') == 'cmd_name']
    if w['expected'] is not None and not commands: failures.append('git-not-observed')
    if any(name in ('push', 'merge', 'fetch', 'pull', 'remote', 'commit', 'commit-tree') for name in commands):
        failures.append('forbidden-command')
    if result.returncode != w['rc']: failures.append('rc')
    if w['expected'] is None:
        if w['rc'] == 2:
            if result.stdout or not result.stderr.startswith(b'PIN_INFRA: ') \
                    or result.stderr.count(b'\n') != 1:
                failures.append('diagnosis')
        else:
            if result.stdout != b'' or result.stderr != (w['reason'] + '\n').encode(): failures.append('diagnosis')
    else:
        try:
            actual = json.loads(result.stdout)
            jsonschema.validate(actual, RESULT_SCHEMA)
        except (ValueError, UnicodeError, jsonschema.ValidationError):
            actual = None
        if actual != w['expected'] or result.stderr != b'': failures.append('result')
    after = state(w['product'])
    if CASES[name][0] == 'prepare' and w['rc'] == 0:
        old = w['before']
        expected_refs = old['refs'] + ('refs/heads/' + w['branch'] + ' ' + w['expected']['base'] + '\n').encode()
        if after['refs'] != expected_refs or after['head'] != ('refs/heads/' + w['branch'] + '\n').encode(): failures.append('branch')
        if after['index'] != old['index'] or after['config'] != old['config']: failures.append('index-config')
        expected_files = dict(old['files'])
        lock_bytes, lock_mode = after['files'].get('architecture.lock.json', (b'null', 0))
        try: lock_value = json.loads(lock_bytes)
        except ValueError: lock_value = None
        if lock_value != w['lock']: failures.append('lock')
        expected_files['architecture.lock.json'] = (lock_bytes, lock_mode)
        if after['files'] != expected_files: failures.append('product-files')
        status = git(w['product'], 'status', '--porcelain=v1', '-z', '--untracked-files=all')
        if status != b' M architecture.lock.json\0': failures.append('product-status')
    elif after != w['before']: failures.append('product-unchanged')
    if state(w['arch']) != w['arch_before']: failures.append('architecture-unchanged')
    if git(w['remote'], 'for-each-ref', '--format=%(refname) %(objectname)') != w['remote_before']: failures.append('remote-refs')
    return failures, {'rc': result.returncode, 'stdout': result.stdout.decode(errors='replace'),
                      'stderr': result.stderr.decode(errors='replace')}


def one(name, subject, mutation=None):
    temporary = ROOT / 'tmp/pin271'
    temporary.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='world-', dir=temporary) as directory:
        return evaluate(Path(directory), name, subject, mutation)


def syntax():
    for path in HERE.glob('*.py'):
        ast.parse(path.read_text(), filename=str(path))
    for path in HERE.glob('*.cjs'):
        subprocess.run(['node', '--check', str(path)], check=True)
    for path in HERE.glob('*.sh'):
        subprocess.run(['bash', str(ROOT / 'scripts/validate_std.sh'), 'bash', str(path)], check=True)
    jsonschema.Draft202012Validator.check_schema(RESULT_SCHEMA)
    print('SYNTAX_VALIDATED')


def main():
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--repo', type=Path)
    group.add_argument('--model', action='store_true')
    group.add_argument('--stabs', action='store_true')
    group.add_argument('--catalog', action='store_true')
    group.add_argument('--sintaksis', action='store_true')
    parser.add_argument('--case', choices=list(CASES))
    parser.add_argument('--before-implementation', action='store_true')
    parser.add_argument('--stage-check', action='store_true')
    args = parser.parse_args()
    if args.catalog:
        print(json.dumps({'cells': CASES, 'stabs': LINKS}, ensure_ascii=False, indent=2))
        print('CELLS', len(CASES), 'STABS', len(LINKS))
        return 0
    if args.sintaksis:
        syntax(); return 0
    for tool in ('git', 'node', 'bash'):
        if not shutil.which(tool): raise RuntimeError('NOT_IMPLEMENTED MISSING_TOOL ' + tool)
    if args.stabs:
        survivors = []
        for mutant, (cell, reason, neighbor) in LINKS.items():
            control, _ = one(cell, None)
            if control: raise RuntimeError('NOT_IMPLEMENTED HONEST_CONTROL ' + cell + repr(control))
            failures, observed = one(cell, None, mutant)
            # Retain historical effect-stab controls; new stabs must also keep
            # their neighbor green WITH the same mutation enabled.
            neighbor_mutant = None if mutant in ('publish', 'merge', 'sign') else mutant
            green, _ = one(neighbor, None, neighbor_mutant)
            caught = reason in failures and not green
            print('CONTROL', mutant, cell, '0', 'NAMED_RED', reason, caught,
                  'HONEST_NEIGHBOR', neighbor, not green, json.dumps(observed))
            if not caught: survivors.append(mutant)
        print('STABS', len(LINKS), 'ZHIVYH', len(survivors), *survivors)
        return int(bool(survivors))
    subject = args.repo.resolve() if args.repo is not None else None
    cells = [args.case] if args.case else list(CASES)
    reds = []
    missing = subject is not None and not (subject / SUBJECT).is_file()
    for cell in cells:
        if missing:
            failures, observed = ['MISSING_PRODUCTION'], {'subject': SUBJECT}
        else:
            failures, observed = one(cell, subject)
        print('RED' if failures else 'GREEN', cell, json.dumps(failures), json.dumps(observed))
        if failures: reds.append(cell)
    print('CELLS', len(cells), 'FAILURES', len(reds))
    if args.before_implementation:
        exact = missing and reds == cells and len(cells) > 0
        print('BEFORE_EXACT', exact)
        return int(not exact)
    if args.stage_check:
        exact = bool(cells) and ((missing and reds == cells) or (not missing and not reds))
        print('STAGE', 'MISSING_PRODUCTION' if missing else 'PRODUCTION', 'EXACT', exact)
        return int(not exact)
    return int(bool(reds))


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, RuntimeError, subprocess.SubprocessError) as error:
        print('NOT_IMPLEMENTED: ' + str(error), file=sys.stderr)
        sys.exit(2)
