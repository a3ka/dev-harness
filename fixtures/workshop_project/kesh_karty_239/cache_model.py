#!/usr/bin/env python3
"""Только fixture: кеширует результат настоящего парсера, не решение ODIN-KLASS."""
import hashlib
import json
import sqlite3
import subprocess

DEPENDENCIES = ('scripts/lib_karta_sdachi.sh', 'scripts/karta_registry.py',
                'registry/karta-exceptions.json', 'registry/karta-exceptions.schema.json')


def valid_entry(stdout, digest):
    return (isinstance(stdout, str) and bool(stdout) and isinstance(digest, str)
            and hashlib.sha256(stdout.encode()).hexdigest() == digest)


def cached_karta(parser, root, repo, path, blob, state, object_id):
    if object_id is None:
        return parser(root, repo, path, blob)
    head = subprocess.check_output(['git', '-C', str(repo), 'rev-parse', 'HEAD']).decode().strip()
    history = subprocess.check_output(['git', '-C', str(repo), 'rev-list', 'HEAD']).decode().splitlines()
    composition = [(p, hashlib.sha256((root / p).read_bytes()).hexdigest()
                    if (root / p).is_file() else None) for p in DEPENDENCIES]
    key_data = [str(repo.resolve()), object_id, head, sorted(history), path, blob, composition]
    key = hashlib.sha256(json.dumps(key_data, ensure_ascii=False).encode()).hexdigest()
    invalid_key = 'historical-invalid245:' + key
    directory = state / 'karta-cache'
    connection = None
    try:
        directory.mkdir(parents=True, exist_ok=True)
        connection = sqlite3.connect(directory / 'maps.sqlite3')
        connection.execute('CREATE TABLE IF NOT EXISTS maps '
                           '(key TEXT PRIMARY KEY, stdout TEXT NOT NULL, digest TEXT NOT NULL)')
        for entry_key, invalid in ((key, False), (invalid_key, True)):
            row = connection.execute('SELECT stdout, digest FROM maps WHERE key = ?', (entry_key,)).fetchone()
            if row is not None:
                if valid_entry(row[0], row[1]):
                    if not invalid:
                        connection.close()
                        return subprocess.CompletedProcess([], 0, row[0], '')
                    try:
                        record = json.loads(row[0])
                        if (isinstance(record, dict) and set(record) == {'rc', 'stdout', 'stderr'}
                                and type(record['rc']) is int and record['rc'] == 1
                                and isinstance(record['stdout'], str) and record['stdout']
                                and record['stderr'] == ''):
                            connection.close()
                            return subprocess.CompletedProcess([], 1, record['stdout'], '')
                    except (ValueError, TypeError):
                        pass
    except (OSError, sqlite3.Error):
        if connection is not None:
            connection.close()
        connection = None
    result = parser(root, repo, path, blob)
    if connection is not None:
        try:
            if result.returncode == 0:
                digest = hashlib.sha256(result.stdout.encode()).hexdigest()
                connection.execute('INSERT OR REPLACE INTO maps VALUES (?, ?, ?)', (key, result.stdout, digest))
                connection.commit()
            elif result.returncode == 1 and result.stdout and result.stderr == '':
                payload = json.dumps(dict(rc=1, stdout=result.stdout, stderr=''))
                digest = hashlib.sha256(payload.encode()).hexdigest()
                connection.execute('INSERT OR REPLACE INTO maps VALUES (?, ?, ?)', (invalid_key, payload, digest))
                connection.commit()
        except sqlite3.Error:
            pass
        finally:
            connection.close()
    return result
