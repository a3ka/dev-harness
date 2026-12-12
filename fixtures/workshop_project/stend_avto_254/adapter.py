#!/usr/bin/env python3
"""Fixture-only release boundary, independent external effect/ordering witness."""
import json
from pathlib import Path
import sys
import time

world = Path(__file__).resolve().parent
request = json.load(sys.stdin)
operation, target = request['operation'], request['target']
settings = json.loads((world / 'settings.json').read_text())
with (world / 'events.jsonl').open('a') as stream:
    stream.write(json.dumps(request) + '\n')
if operation == 'build' and settings.get('hold'):
    (world / 'entered').touch()
    deadline = time.monotonic() + 15
    while not (world / 'release').exists():
        if time.monotonic() > deadline:
            raise RuntimeError('FIXTURE_SYNC_TIMEOUT')
        time.sleep(0.01)
if operation == 'home':
    # Snapshot before subject can publish; never re-read this as expected truth.
    (world / 'before-home.json').write_bytes((world / 'state/preview.json').read_bytes())
if operation == 'promote' and settings.get('failure') != operation:
    snapshot = world / 'active-before-promote'
    if not snapshot.exists():
        snapshot.write_bytes((world / 'active.json').read_bytes())
        if (world / 'upstream.caddy').exists():
            (world / 'upstream-before-promote').write_bytes((world / 'upstream.caddy').read_bytes())
    rollback = target == json.loads(snapshot.read_bytes())
    (world / 'active.json').write_bytes(snapshot.read_bytes() if rollback else json.dumps(target).encode())
    if (world / 'upstream.caddy').exists():
        (world / 'upstream.caddy').write_bytes(
            (world / 'upstream-before-promote').read_bytes() if rollback
            else ('release ' + json.dumps(target)).encode())
    blocked = settings.get('block_after_promote')
    if blocked and not (world / 'blocked-once').exists():
        (world / ('state/' + blocked + '.tmp')).mkdir()
        (world / 'blocked-once').touch()
if operation == 'build':
    # Separate candidate DB, old active DB must survive every phase.
    (world / 'candidate-db').write_text('candidate-only')
if settings.get('format') and operation == 'login':
    print(settings['format'])
    raise SystemExit(0)
failure = settings.get('failure') == operation
reason = settings.get('reason') if failure else 'OK'
print(json.dumps({'version': 1, 'ok': not failure, 'reason': reason or operation.upper() + '_FAILED', 'candidate': target['back'] + '-' + target['mob']}))
# Poisoned stderr must never be copied into public status/logs.
print((world / 'secret').read_text(), file=sys.stderr)
