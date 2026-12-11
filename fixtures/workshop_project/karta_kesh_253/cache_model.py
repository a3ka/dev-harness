#!/usr/bin/env python3
"""Fixture-only: immutable direct map and context-certified reference map.

No second grammar: all misses run the unchanged installed karta171. Reference
certificates deliberately overapproximate the entire directory history, not
just the OIDs selected last time (a new ambiguous call must invalidate too).
"""
import hashlib
import json
from pathlib import Path
import sqlite3
import subprocess

DEPENDENCIES = ('scripts/lib_karta_sdachi.sh', 'scripts/karta_registry.py',
                'scripts/validate_std.sh', 'registry/karta-exceptions.json',
                'registry/karta-exceptions.schema.json', 'ops/server/validators.tsv')
VERSION = 'karta253-v1'


def digest(value):
    return hashlib.sha256(value).hexdigest()


def git(repo, *args):
    return subprocess.check_output(['git', '-C', str(repo), *args])


def key(root, repo, path, blob):
    composition = [(name, digest((root / name).read_bytes())
                    if (root / name).is_file() else None) for name in DEPENDENCIES]
    # Conservative classifier, NOT a parser. Registry 232 may normalize spelling,
    # but cannot introduce or change a reference absent from the source bytes.
    raw = git(repo, 'cat-file', '-p', blob)
    linked = 'без изменений'.encode() in raw
    context = None
    if linked:
        directory = str(Path(path).parent) + '/'
        # Same plumbing and order as karta_index: introduction author/parents,
        # blob identities, paths and phase precede selection. ls-tree is needed
        # for the HEAD-sensitive UTF8 exclusion of 249, including sibling dirs.
        history = git(repo, 'log', '--reverse', '--topo-order', '--full-history',
                      '-m', '--no-renames', '--root', '--raw', '--no-abbrev', '-z',
                      '--format=%H%x01%P%x01%an', 'HEAD', '--', directory)
        current = git(repo, 'ls-tree', '-r', 'HEAD', '--', 'verdicts/critic/')
        context = [str(repo.resolve()), path, digest(history), digest(current)]
    return VERSION + ':' + digest(json.dumps([blob, composition, context],
                                             ensure_ascii=False).encode())


def valid(payload, checksum):
    return bool(payload) and digest(payload.encode()) == checksum


def cached(parser, root, repo, path, blob, cache):
    if cache is None:
        return parser(root, repo, path, blob)
    entry_key = key(root, repo, path, blob)
    directory = cache.state / 'karta-cache'
    connection = None
    try:
        directory.mkdir(parents=True, exist_ok=True)
        connection = sqlite3.connect(directory / 'maps.sqlite3', timeout=30)
        connection.execute('CREATE TABLE IF NOT EXISTS maps253 '
                           '(key TEXT PRIMARY KEY, payload TEXT NOT NULL, digest TEXT NOT NULL)')
        row = connection.execute('SELECT payload, digest FROM maps253 WHERE key=?',
                                 (entry_key,)).fetchone()
        if row is not None and valid(*row):
            record = json.loads(row[0])
            if (isinstance(record, dict) and set(record) == {'rc', 'stdout', 'stderr'}
                    and type(record['rc']) is int and record['rc'] in (0, 1)
                    and isinstance(record['stdout'], str) and record['stdout']
                    and isinstance(record['stderr'], str)):
                connection.close()
                return subprocess.CompletedProcess([], record['rc'], record['stdout'], record['stderr'])
    except (OSError, sqlite3.Error, ValueError, TypeError):
        if connection is not None:
            connection.close()
        connection = None
    result = parser(root, repo, path, blob)
    warnings_only = all(not line.strip() or line.startswith(
        'ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED ') for line in result.stderr.splitlines())
    cacheable = result.stdout and (result.returncode == 0 or
                                  (result.returncode == 1 and warnings_only))
    if connection is not None:
        try:
            if cacheable:
                payload = json.dumps(dict(rc=result.returncode, stdout=result.stdout,
                                          stderr=result.stderr), ensure_ascii=False)
                connection.execute('INSERT OR REPLACE INTO maps253 VALUES (?, ?, ?)',
                                   (entry_key, payload, digest(payload.encode())))
                connection.commit()
        except sqlite3.Error:
            pass
        finally:
            connection.close()
    return result
