#!/usr/bin/env python3
"""Opt-in 254 installation in disposable destinations; no real service manager."""
import hashlib
import os
from pathlib import Path
import subprocess
import tempfile


def check(repo):
    repo = Path(repo).resolve()
    sources = repo / 'ops/server/stend/agent'
    if not sources.is_dir() or not (sources / 'stend_agent.py').is_file():
        print('RED: AGENT_INSTALL_SOURCE_MISSING')
        return 1
    # Keep snapshots in memory BEFORE invoking the installer.
    expected = {p.relative_to(repo / 'ops/server/stend'): (p.read_bytes(), 0o755 if p.stat().st_mode & 0o100 else 0o644)
                for p in (repo / 'ops/server/stend').rglob('*') if p.is_file()}
    if not expected:
        print('RED: EMPTY_INSTALL_INVENTORY')
        return 1
    folder = Path(tempfile.mkdtemp(prefix='agent257-install-'))
    for name in ('bin', 'runtime', 'units', 'home', 'fake-bin'):
        (folder / name).mkdir()
    sentinel = b'SYNTHETIC_PROTECTED_UNIT\n'
    protected = [folder / 'units' / (n + '.service') for n in ('stand-f0-tunnel', 'expo-qr-go')]
    for p in protected:
        p.write_bytes(sentinel)
    manager = folder / 'fake-bin/systemctl'
    manager.write_text('#!/bin/sh\nexit 97\n')
    manager.chmod(0o755)
    env = dict(os.environ, HOME=str(folder / 'home'), OPS_SERVER_SRC=str(repo / 'ops/server'),
               OPS_SERVER_BIN_DST=str(folder / 'bin'), OPS_SERVER_STEND_DST=str(folder / 'runtime'),
               OPS_SERVER_STEND_UNIT_DST=str(folder / 'units'), OPS_SERVER_SYSTEMCTL=str(manager),
               PATH=str(folder / 'fake-bin') + ':' + os.environ.get('PATH', '/usr/bin:/bin'))
    installer = ['bash', str(repo / 'ops/server/install.sh')]
    failures = []

    def run(mode, rc):
        result = subprocess.run([*installer, mode], env=env, capture_output=True, timeout=60)
        if result.returncode != rc:
            failures.append('INSTALL_RC_' + mode)

    run('verify-stend-avto', 1)
    if list((folder / 'runtime').iterdir()):
        failures.append('VERIFY_INSTALLED_FILES')
    run('stend-avto', 0)
    run('verify-stend-avto', 0)
    for rel, (data, mode) in expected.items():
        p = folder / 'runtime' / rel
        if not p.is_file() or hashlib.sha256(p.read_bytes()).digest() != hashlib.sha256(data).digest():
            failures.append('INSTALLED_SHA256_MISMATCH')
            continue
        if p.stat().st_mode & 0o777 != mode:
            failures.append('INSTALLED_MODE_MISMATCH')
    for rel in sorted(p for p in expected if str(p).startswith('agent/')):
        p = folder / 'runtime' / rel
        if not p.is_file():
            continue
        data, mode = expected[rel]
        p.write_bytes(data + b'\nCORRUPTED\n')
        run('verify-stend-avto', 1)
        # Rollback is reinstall of the accepted source snapshot, not root rollback.
        run('stend-avto', 0)
        run('verify-stend-avto', 0)
        p.chmod(0o600 if mode != 0o600 else 0o644)
        run('verify-stend-avto', 1)
        run('stend-avto', 0)
    if any(p.read_bytes() != sentinel for p in protected):
        failures.append('PROTECTED_UNIT_MUTATED')
    print('INSTALL_FILES', len(expected), 'FAILURES', len(failures))
    for failure in sorted(set(failures)):
        print('RED:', failure)
    return int(bool(failures))
