#!/usr/bin/env python3
"""Только эталонная сторона: проверка операторской поставки root-adapter."""
from pathlib import Path
from urllib.parse import urlsplit
import json
import re


def root_https(value):
    try:
        url = urlsplit(value)
        url.port
        return (url.scheme == 'https' and bool(url.hostname) and url.path in ('', '/')
                and not (url.username or url.password or url.query or url.fragment))
    except (ValueError, TypeError):
        return False


def validate(config, profile, refusal, defect):
    if config['host']['routeMode'] != 'root-adapter':
        return
    host = profile.get('standHost')
    if defect == 'host-no-validation':
        if isinstance(host, dict):
            config['_standHost'] = host
        return
    if not isinstance(host, dict):
        raise refusal('NEEDS_ENV', 2)
    values = profile.get('values', {})
    literal_fields = (host.get('assignmentRef'), host.get('promptFile'),
                      host.get('model', {}).get('endpoint'), values.get('ports.backendEndpoint'))
    if defect != 'host-literals' and any(not isinstance(value, str) or not value or value.startswith('env:') for value in literal_fields):
        raise refusal('NEEDS_ENV', 2)
    if defect != 'host-tls' and not root_https(values.get('ports.backendEndpoint')):
        raise refusal('NEEDS_ENV', 2)
    if defect != 'host-endpoint' and (not root_https(config['host']['modelEndpoint']) or
            not root_https(host.get('model', {}).get('endpoint')) or
            host['model']['endpoint'] != config['host']['modelEndpoint']):
        raise refusal('NEEDS_ENV', 2)
    if defect != 'host-secrets' and any(not isinstance(value, str) or not re.fullmatch(r'env:[A-Z_][A-Z0-9_]*', value) for value in (
            values.get('runtime.engineConnectionRef'), values.get('ports.serviceCredentialRef'),
            host.get('model', {}).get('credentialRef'))):
        raise refusal('NEEDS_ENV', 2)
    if defect != 'host-prompt' and not Path(host['promptFile']).is_absolute():
        raise refusal('NEEDS_ENV', 2)
    config['_standHost'] = host


def materialize(config, overlay, private):
    host = config.get('_standHost')
    if host is None:
        return
    path = Path(config['candidateDir']) / 'host.json'
    private(path, json.dumps(host) + '\n')
    agent = overlay['services']['agent']
    agent['environment']['AGENT_HOST_FILE'] = '/run/agent/host.json'
    agent['volumes'].append(str(path) + ':/run/agent/host.json:ro')
