"""Synthetic honest adapter plan; never a Docker/browser implementation."""
import hashlib
import os
from pathlib import Path
import subprocess
import urllib.parse


class NeedsEnv(Exception):
    pass


def check_station_ports(document):
    for key, port_key in (('apiUrl', 'apiPort'), ('previewUrl', 'previewPort')):
        parts = urllib.parse.urlsplit(document[key])
        port = parts.port or {'http': 80, 'https': 443}[parts.scheme]
        if port != document[port_key]:
            raise NeedsEnv('NEEDS_ENV: URL_PORT_MISMATCH')


class PhaseFailed(Exception):
    def __init__(self, reason):
        self.reason = reason


def run(argv, reason, **kwargs):
    raise RuntimeError('EXTERNAL_RUNNER_REQUIRED')


def compose_values(deploy, target, image):
    identity = hashlib.sha256((target['back'] + target['mob']).encode()).hexdigest()
    slot = int(identity[:8], 16) % 20000
    project = deploy['project'] + '-' + identity
    return {'IDENTITY': identity, 'PROJECT': project, 'NETWORK': project + '-net', 'VOLUME': project + '-pgdata',
            'API_PORT': 20000 + slot, 'PREVIEW_PORT': 40000 + slot,
            'WEB_DIR': str(Path(deploy['buildDir']) / identity / 'web'), 'IMAGE': image,
            'BACK_CHECKOUT': deploy.get('backCheckout', '')}


def check_published_slot(deploy, values):
    for line in Path(deploy['upstreamFile']).read_text().splitlines():
        if line.startswith('# identity='):
            published = line.removeprefix('# identity=').split(' ')[0]
            if published != values['IDENTITY'] and int(published[:8], 16) % 20000 == int(values['IDENTITY'][:8], 16) % 20000:
                raise PhaseFailed('STAGE_FAILED')


def stage(deploy, target, image):
    values = compose_values(deploy, target, image)
    check_published_slot(deploy, values)
    folder = Path(values['WEB_DIR']).parent
    folder.mkdir(parents=True, exist_ok=True)
    plan = folder / 'compose.candidate.yml'
    plan.write_text('synthetic-plan')
    run(['docker', 'compose', '--project-name', values['PROJECT'], '--file', str(plan),
         'up', '--detach'], 'STAGE_FAILED')


def promote(deploy, target):
    upstream = Path(deploy['upstreamFile'])
    before = upstream.read_bytes()
    temp = upstream.with_suffix('.new')
    temp.write_text(str(compose_values(deploy, target, deploy['image'])))
    os.replace(temp, upstream)
    try:
        run(['reload'], 'PROMOTE_FAILED')
    except PhaseFailed:
        temp.write_bytes(before)
        os.replace(temp, upstream)
        raise


def discard(deploy, target):
    values = compose_values(deploy, target, deploy['image'])
    subprocess.run(['docker', 'compose', '--project-name', values['PROJECT'], '--file',
                    str(Path(values['WEB_DIR']).parent / 'compose.candidate.yml'),
                    'down', '--volumes'], capture_output=True, text=True)
