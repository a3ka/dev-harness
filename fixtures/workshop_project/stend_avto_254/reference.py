#!/usr/bin/env python3
"""Honest protocol model, never installed; Docker/UI remain external ports."""
import datetime
import fcntl
import json
import os
from pathlib import Path
import subprocess
import sys

import jsonschema

SCHEMA = json.loads((Path(__file__).parent / 'protocol.schema.json').read_text())


def pairs(items):
    result = {}
    for key, value in items:
        if key in result:
            raise ValueError('FORMAT_CHANGED')
        result[key] = value
    return result


def load(text):
    return json.loads(text, object_pairs_hook=pairs)


def valid(value, kind):
    jsonschema.Draft202012Validator({**SCHEMA, '$ref': '#/$defs/' + kind}).validate(value)
    return value


def git(repo, *args):
    r = subprocess.run(['git', '-C', repo, *args], capture_output=True, text=True, timeout=20)
    if r.returncode:
        raise ValueError('SOURCE_FAILED')
    return r.stdout.strip()


def save(path, data):
    temp = path.with_suffix('.tmp')
    fd = os.open(temp, os.O_CREAT | os.O_TRUNC | os.O_WRONLY, 0o600)
    with os.fdopen(fd, 'w') as stream:
        json.dump(data, stream)
        stream.write('\n')
    os.replace(temp, path)


def restore_bytes(path, data):
    temp = path.with_name(path.name + '.rollback')
    temp.write_bytes(data)
    os.replace(temp, path)


def reconcile(config):
    state = Path(config['stateDir'])
    state.mkdir(mode=0o700, parents=True, exist_ok=True)
    with (state / 'builder.lock').open('a') as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return 0, 'BUSY'
        old = load((state / 'checkpoint.json').read_text())
        target = dict(old)
        pending = []
        for name in ('back', 'mob'):
            repo = config[name]
            git(repo, 'fetch', '-q', 'origin', 'main')
            target[name] = git(repo, 'rev-parse', 'refs/remotes/origin/main')
            history = git(repo, 'rev-list', '--first-parent', target[name]).splitlines()
            if old[name] not in history:
                save(state / 'attempt.json', {'target': target, 'at': datetime.datetime.now(datetime.timezone.utc).isoformat(), 'rc': 1, 'reason': 'SOURCE_FAILED'})
                return 1, 'SOURCE_FAILED'
            commits = git(repo, 'rev-list', '--first-parent', '--reverse', old[name] + '..' + target[name]).splitlines()
            pending.extend({'repo': name, 'sha': sha} for sha in commits)
        if not pending:
            return 0, 'SKIP'
        journal = state / 'journal.jsonl'
        seen = [load(row) for row in journal.read_text().splitlines()] if journal.exists() else []
        with journal.open('a') as stream:
            for row in pending:
                if row not in seen:
                    stream.write(json.dumps(row) + '\n')
        # Reserve the checkpoint write before exposing any candidate effect.
        # The production transaction is independently exercised by the CLI cell.
        try:
            save(state / 'checkpoint.preflight', target)
            (state / 'checkpoint.preflight').unlink()
            for name in ('preview', 'attempt'):
                save(state / (name + '.preflight'), target)
                (state / (name + '.preflight')).unlink()
        except OSError:
            try:
                save(state / 'attempt.json', {'target': target, 'at': datetime.datetime.now(datetime.timezone.utc).isoformat(), 'rc': 1, 'reason': 'PROMOTE_FAILED'})
            except OSError:
                pass
            return 1, 'PROMOTE_FAILED'
        candidate = None
        reason, rc = 'OK', 0
        for operation in ('build', 'stage', 'ready', 'login', 'home', 'promote'):
            request = {'version': 1, 'operation': operation, 'target': target}
            r = subprocess.run([config['adapter']], input=json.dumps(request), capture_output=True, text=True, timeout=30)
            try:
                response = valid(load(r.stdout), 'response')
            except (ValueError, jsonschema.ValidationError):
                reason, rc = 'FORMAT_CHANGED', 1
                break
            if r.returncode or not response['ok']:
                reason = response['reason'] if response['reason'] != 'OK' else operation.upper() + '_FAILED'
                rc = 2 if reason == 'NEEDS_ENV' else 1
                break
            candidate = response['candidate']
        now = datetime.datetime.now(datetime.timezone.utc).isoformat()
        previous = {name: (state / (name + '.json')).read_bytes()
                    for name in ('preview', 'checkpoint')}
        promoted = not rc
        try:
            if not rc:
                publication = {'version': 1, **target, 'builtAt': now, 'previewUrl': config['previewUrl'], 'apiUrl': config['apiUrl'], 'login': {'email': config['email'], 'credentialRef': config['credentialRef']}}
                save(state / 'preview.json', publication)
                save(state / 'checkpoint.json', target)
            save(state / 'attempt.json', {'target': target, 'at': now, 'rc': rc, 'reason': reason})
        except OSError:
            restore_bytes(state / 'preview.json', previous['preview'])
            restore_bytes(state / 'checkpoint.json', previous['checkpoint'])
            if promoted:
                subprocess.run([config['adapter']], input=json.dumps({'version': 1, 'operation': 'promote', 'target': old}), capture_output=True, text=True, timeout=30)
            reason, rc = 'PROMOTE_FAILED', 1
            try:
                save(state / 'attempt.json', {'target': target, 'at': now, 'rc': 1, 'reason': reason})
            except OSError:
                pass
        if rc:
            if candidate:
                subprocess.run([config['adapter']], input=json.dumps({'version': 1, 'operation': 'discard', 'target': target}), capture_output=True, text=True, timeout=30)
            return rc, reason
        return 0, 'BUILT'


def main():
    try:
        if len(sys.argv) != 4 or sys.argv[1:3] != ['reconcile', '--config']:
            return 1, 'FORMAT_CHANGED'
        config = valid(load(Path(sys.argv[3]).read_text()), 'config')
        return reconcile(config)
    except (ValueError, jsonschema.ValidationError):
        return 1, 'FORMAT_CHANGED'


if __name__ == '__main__':
    code, message = main()
    prefix = 'UNMEASURABLE: ' if code == 2 else 'RED: ' if code else ''
    print(prefix + message)
    raise SystemExit(code)
