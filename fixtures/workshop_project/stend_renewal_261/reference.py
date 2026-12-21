#!/usr/bin/env python3
"""Honest station model; prepares files only, never starts a container."""
import argparse
import json
import math
import os
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

import jsonschema
import yaml

HERE = Path(__file__).resolve().parent
SCHEMA = json.loads((HERE / 'renewal.schema.json').read_text())
MOUNT = '/run/stend-renewal'


class Refusal(Exception):
    def __init__(self, reason, rc=1):
        self.reason, self.rc = reason, rc


def pairs(items):
    value = {}
    for key, item in items:
        if key in value:
            raise ValueError('duplicate')
        value[key] = item
    return value


def private_json(path):
    try:
        p = Path(path)
        if not p.is_file() or p.is_symlink() or p.stat().st_mode & 0o077:
            raise Refusal('SECRET_FILE', 2)
        return json.loads(p.read_text(), object_pairs_hook=pairs)
    except Refusal:
        raise
    except OSError:
        raise Refusal('SECRET_FILE', 2) from None
    except (ValueError, UnicodeError):
        raise Refusal('SECRET_FORMAT') from None


def validate_secret(value):
    try:
        jsonschema.Draft202012Validator({'$ref': '#/$defs/secret', '$defs': SCHEMA['$defs']}).validate(value)
        urls = []
        for key in ('renewalUrl', 'authorizerUrl'):
            raw = value[key]
            if not re.fullmatch(SCHEMA['$defs']['urlShape']['pattern'], raw):
                raise ValueError('url')
            url = urlsplit(raw)
            if not re.fullmatch(r'[a-z][a-z0-9_]{0,62}', unquote(url.username, errors='strict')):
                raise ValueError('username')
            unquote(url.password, errors='strict')
            urls.append(url)
        if not re.fullmatch(r'[\x21-\x7e]{32,128}', unquote(urls[0].password)):
            raise ValueError('password')
        if unquote(urls[0].username) == unquote(urls[1].username) or urls[0].path != urls[1].path:
            raise ValueError('isolation')
    except (ValueError, TypeError, KeyError, jsonschema.ValidationError):
        raise Refusal('SECRET_FORMAT') from None


def stable_private(path, data):
    if path.exists() and path.read_text() == data:
        path.chmod(0o600)
        return
    fd = os.open(path, os.O_CREAT | os.O_WRONLY | os.O_TRUNC, 0o600)
    with os.fdopen(fd, 'w') as stream:
        stream.write(data)
    path.chmod(0o600)


def materialize_private(folder, payloads):
    """Preflight both targets; undo a partial two-file write on refusal."""
    snapshots = {}
    for path in payloads:
        snapshots[path] = (path.read_bytes(), path.stat()) if path.exists() else None
    folder_before = folder.stat() if folder.exists() else None
    missing = []
    parent = folder
    while not parent.exists():
        missing.append(parent)
        parent = parent.parent
    try:
        folder.mkdir(parents=True, exist_ok=True, mode=0o700)
        folder.chmod(0o700)
        for path, data in payloads.items():
            stable_private(path, data)
    except OSError:
        for path, before in snapshots.items():
            if before is None:
                if path.exists():
                    path.unlink()
            else:
                data, stat = before
                if path.read_bytes() != data:
                    path.write_bytes(data)
                path.chmod(stat.st_mode & 0o777)
                os.utime(path, ns=(stat.st_atime_ns, stat.st_mtime_ns))
        for parent in missing:
            if parent.exists():
                parent.rmdir()
        if folder_before is not None:
            folder.chmod(folder_before.st_mode & 0o777)
            os.utime(folder, ns=(folder_before.st_atime_ns, folder_before.st_mtime_ns))
        raise


def prepare(config):
    try:
        jsonschema.Draft202012Validator(SCHEMA).validate(config)
    except jsonschema.ValidationError:
        raise Refusal('CONFIG_FORMAT') from None
    secret = private_json(config['secretFile'])
    validate_secret(secret)
    try:
        base = yaml.safe_load(Path(config['composeFile']).read_text())
        role = base['services']['role-bootstrap']
        api = base['services']['api']
        if not isinstance(api, dict):
            raise ValueError('api')
        original = api.get('command', ['node', 'server/main.js'])
        if (not isinstance(original, list) or not original or original[0] != 'node' or
                any(not isinstance(arg, str) for arg in original)):
            raise ValueError('command')
        migration = role['environment']['MIGRATION_DATABASE_URL']
        image = role['image']
        if any(not isinstance(value, str) or not value.strip() for value in (migration, image)):
            raise ValueError('base value')
        folder = Path(config['candidateDir'])
        runtime = folder / 'renewal-runtime.cjs'
        runtime_payload = (HERE / 'renewal-runtime.cjs').read_text()
        mounts = [{'type': 'bind', 'source': str(runtime),
                   'target': MOUNT + '/runtime.cjs', 'read_only': True}]
        secret_mount = {'source': 'stend-renewal', 'target': 'stend-renewal.json'}
        overlay = {
            'secrets': {'stend-renewal': {'file': config['secretFile']}},
            'services': {
                'renewal-bootstrap': {
                    'image': image, 'restart': 'no', 'user': f'{os.getuid()}:{os.getgid()}',
                    'command': ['node', MOUNT + '/runtime.cjs', 'bootstrap'],
                    'environment': {'MIGRATION_DATABASE_URL': migration},
                    'volumes': mounts, 'secrets': [secret_mount], 'networks': ['stend'],
                    'depends_on': {'role-bootstrap': {'condition': 'service_completed_successfully'}}},
                'api': {'command': ['node', MOUNT + '/runtime.cjs', 'api', '--', *original],
                        'user': f'{os.getuid()}:{os.getgid()}', 'volumes': mounts, 'secrets': [secret_mount],
                        'depends_on': {'renewal-bootstrap': {'condition': 'service_completed_successfully'}}}}}
        overlay_payload = yaml.safe_dump(overlay, sort_keys=True)
        materialize_private(folder, {runtime: runtime_payload,
                                    folder / 'compose.renewal.yml': overlay_payload})
    except (OSError, ValueError, KeyError, TypeError, yaml.YAMLError):
        raise Refusal('COMPOSE_FORMAT') from None


def finite_number(raw):
    value = float(raw)
    if not math.isfinite(value):
        raise ValueError('nonfinite')
    return value


def observe(path, since_ms):
    try:
        with open(path) as stream:
            for line in stream:
                try:
                    item = json.loads(line, parse_constant=finite_number, parse_float=finite_number)
                except ValueError:
                    continue
                if not isinstance(item, dict):
                    continue
                stamp = item.get('time')
                renewed = item.get('renewed')
                if (item.get('msg') == 'service lifecycle tick' and
                        isinstance(stamp, (int, float)) and not isinstance(stamp, bool) and stamp >= since_ms and
                        isinstance(renewed, list) and renewed and
                        any(isinstance(row, dict) and row.get('serviceRole') == 'brokeros_agent_router' and
                            row.get('scopeId') and row.get('untilAt') for row in renewed)):
                    return
    except OSError:
        raise Refusal('LOG_FILE', 2) from None
    raise Refusal('TICK_NOT_OBSERVED')


def main(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument('operation', choices=('prepare', 'observe'))
    p.add_argument('--config')
    p.add_argument('--log-file')
    p.add_argument('--since-ms', type=int)
    a = p.parse_args(argv)
    try:
        if a.operation == 'prepare':
            try:
                config = json.loads(Path(a.config).read_text(), object_pairs_hook=pairs)
            except (OSError, ValueError, TypeError):
                raise Refusal('CONFIG_FORMAT') from None
            prepare(config)
            print('RENEWAL: PREPARED')
        else:
            if a.since_ms is None or a.since_ms < 0:
                raise Refusal('CONFIG_FORMAT')
            observe(a.log_file, a.since_ms)
            print('RENEWAL: OBSERVED')
        return 0
    except Refusal as error:
        print('RENEWAL: ' + error.reason)
        return error.rc
    except Exception:
        print('RENEWAL: INTERNAL_ERROR')
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
