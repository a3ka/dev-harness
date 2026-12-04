#!/usr/bin/env python3
"""Только fixture: кеширует результат настоящего парсера, не решение ODIN-KLASS."""
import hashlib
import json
import sqlite3
import subprocess

DEPENDENCIES = ('scripts/lib_karta_sdachi.sh', 'scripts/karta_registry.py',
                'registry/karta-exceptions.json', 'registry/karta-exceptions.schema.json')


def cached_karta(parser, root, repo, path, blob, state, object_id):
    if object_id is None:
        return parser(root, repo, path, blob)
    head = subprocess.check_output(['git', '-C', str(repo), 'rev-parse', 'HEAD']).decode().strip()
    history = subprocess.check_output(['git', '-C', str(repo), 'rev-list', '--all']).decode().splitlines()
    composition = [(p, hashlib.sha256((root / p).read_bytes()).hexdigest()
                    if (root / p).is_file() else None) for p in DEPENDENCIES]
    key_data = [str(repo.resolve()), object_id, head, sorted(history), path, blob, composition]
    key = hashlib.sha256(json.dumps(key_data, ensure_ascii=False).encode()).hexdigest()
    directory = state / 'karta-cache'
    connection = None
    try:
        directory.mkdir(parents=True, exist_ok=True)
        connection = sqlite3.connect(directory / 'maps.sqlite3')
        connection.execute('CREATE TABLE IF NOT EXISTS maps (key TEXT PRIMARY KEY, stdout TEXT NOT NULL)')
        row = connection.execute('SELECT stdout FROM maps WHERE key = ?', (key,)).fetchone()
        if row is not None:
            return subprocess.CompletedProcess([], 0, row[0], '')
    except (OSError, sqlite3.Error):
        if connection is not None:
            connection.close()
        connection = None
    result = parser(root, repo, path, blob)
    if connection is not None:
        try:
            if result.returncode == 0:
                connection.execute('INSERT OR REPLACE INTO maps VALUES (?, ?)', (key, result.stdout))
                connection.commit()
        except sqlite3.Error:
            pass
        finally:
            connection.close()
    return result
