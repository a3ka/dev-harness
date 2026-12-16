#!/usr/bin/env python3
"""Операторский шов prepare: литералы двух файлов, секреты, HTTPS origin."""
import contextlib
import copy
import io
import json
from pathlib import Path
import subprocess
from unittest.mock import patch
import uuid

import yaml
from cases import World

HERE = Path(__file__).resolve().parent
DAILY_HEADING = '### Суточный лимит AGENT-HOST\n\n'
DAILY_TEXT = ('AGENT-HOST не исполняет суточный лимит $2. Его limits.maxCostMinor=1\n'
              'ограничивает только одну попытку суммой $0.01; llmPolicy.dailyUsd=2\n'
              'не является агентским суточным счётчиком. Жёсткий суточный лимит scope\n'
              'STEND-CHAT подтверждает оператор/консультант до live и enable.\n')
CASES = {'host-root-literals': None, 'host-root-secrets': None, 'host-manifest-missing': 'missing',
         'host-backend-http': ('backend', 'http://127.0.0.1:19081'),
         'host-model-http': ('model', 'http://127.0.0.1:19082'),
         'host-root-path': ('endpoint', 'https://proxy.example.test/api/v1'),
         'host-root-query': ('endpoint', 'https://proxy.example.test/?x=1'),
         'host-root-userinfo': ('endpoint', 'https://private@proxy.example.test'),
         'host-prompt-relative': ('prompt', 'relative.json'),
         'host-secret-literal': ('secret', 'PRIVATE_' + 'NOT_A_LOCATOR')}
for label, field, value in (
        ('assignment', 'assignment', 'env:AGENT_ASSIGNMENT_REF'),
        ('prompt', 'prompt', 'env:AGENT_PROMPT_FILE'),
        ('model', 'model', 'env:AGENT_MODEL_PROXY_ORIGIN'),
        ('backend', 'backend', 'env:AGENT_BACKEND_ENDPOINT')):
    CASES['host-env-' + label] = (field, value)
DOC_CASE = 'host-daily-documentation'
STABS = {
    'host-literals': ('host-env-assignment', 'host-root-literals', 'HOST_LITERAL_REQUIRED'),
    'host-tls': ('host-backend-http', 'host-root-literals', 'HOST_TLS_REQUIRED'),
    'host-endpoint': ('host-root-path', 'host-root-literals', 'HOST_ENDPOINT_INVALID'),
    'host-secrets': ('host-secret-literal', 'host-root-secrets', 'HOST_SECRET_LOCATOR_REQUIRED'),
    'host-prompt': ('host-prompt-relative', 'host-root-literals', 'HOST_PROMPT_PATH_REQUIRED'),
    'host-unwired': ('host-root-literals', 'host-manifest-missing', 'AGENT_HOST_FILE_NOT_WIRED'),
    'host-daily-claim': (DOC_CASE, 'host-root-literals', 'DAILY_LIMIT_CLAIM_CHANGED'),
}
for name, diagnosis in (
        ('host-manifest-missing', 'HOST_LITERAL_REQUIRED'),
        ('host-backend-http', 'HOST_TLS_REQUIRED'), ('host-model-http', 'HOST_TLS_REQUIRED'),
        ('host-root-path', 'HOST_ENDPOINT_INVALID'), ('host-root-query', 'HOST_ENDPOINT_INVALID'),
        ('host-root-userinfo', 'HOST_ENDPOINT_INVALID'),
        ('host-prompt-relative', 'HOST_PROMPT_PATH_REQUIRED'),
        ('host-secret-literal', 'HOST_SECRET_LOCATOR_REQUIRED'),
        ('host-env-assignment', 'HOST_LITERAL_REQUIRED'), ('host-env-prompt', 'HOST_LITERAL_REQUIRED'),
        ('host-env-model', 'HOST_LITERAL_REQUIRED'), ('host-env-backend', 'HOST_LITERAL_REQUIRED')):
    STABS['host-no-validation:' + name] = (name, 'host-root-literals', diagnosis)
STABS['host-unwired:secrets'] = ('host-root-secrets', 'host-manifest-missing', 'AGENT_HOST_FILE_NOT_WIRED')


def check_document(text):
    # Каноническая секция, а не угадывание смысла запретительными regex.
    sections = text.split(DAILY_HEADING)
    if len(sections) != 2 or sections[1].split('\n#', 1)[0].strip() != DAILY_TEXT.strip():
        return ['DAILY_LIMIT_CLAIM_CHANGED']
    return []


def check(module, name, folder):
    variant = CASES[name]
    world = World(folder, None)
    config = world.config
    config['host'].update(routeMode='root-adapter', modelEndpoint='https://model-' + uuid.uuid4().hex + '.example.test')
    config['backendUrl'] = 'https://backend.example.test'
    host = {'assignmentRef': 'assignment/' + uuid.uuid4().hex, 'workflowId': 'stand-dialogue',
            'historyPageLimit': 10, 'prompt': {'ref': 'stand-prompt', 'revision': 'one', 'sha256': 'a' * 64},
            'promptFile': '/run/agent/prompt.json', 'workerRole': 'dialogue',
            'roleRoutes': {'dialogue': 'stand-dialogue-eu'},
            'model': {'provider': 'eu.openrouter.ai', 'model': config['model'],
                      'endpoint': config['host']['modelEndpoint'], 'credentialRef': 'env:OPENROUTER_API_KEY'}}
    values = {'runtime.engineConnectionRef': 'env:' + config['host']['engineEnvName'],
              'ports.serviceCredentialRef': 'env:' + config['host']['serviceEnvName'],
              'ports.backendEndpoint': config['backendUrl']}
    profile = {'revision': 'synthetic', 'values': values, 'standLlmPolicy': copy.deepcopy(config['llmPolicy']),
               'standHost': host}
    if variant == 'missing':
        profile.pop('standHost')
    elif isinstance(variant, tuple):
        field, value = variant
        if field == 'assignment':
            host['assignmentRef'] = value
        elif field == 'prompt':
            host['promptFile'] = value
        elif field == 'backend':
            values['ports.backendEndpoint'] = value
        elif field == 'model':
            host['model']['endpoint'] = value
        elif field == 'secret':
            host['model']['credentialRef'] = value
        elif field == 'endpoint':
            host['model']['endpoint'] = config['host']['modelEndpoint'] = value
    expected_host, expected_values = copy.deepcopy(host), copy.deepcopy(values)
    expected_rc = 0 if variant is None else 2
    expected_output = 'AGENT: PREPARED\n' if expected_rc == 0 else 'NEEDS_ENV: AGENT_ENV\n'
    world.path.write_text(json.dumps(config))
    profile_path = Path(config['profileFile'])
    profile_path.write_text(json.dumps(profile))
    original_profile = profile_path.read_bytes()
    out, err = io.StringIO(), io.StringIO()
    with (patch.object(subprocess, 'run', world.process), patch('urllib.request.urlopen', world.http),
          contextlib.redirect_stdout(out), contextlib.redirect_stderr(err)):
        rc = module.main(['prepare', '--config', str(world.path)])
    errors = []
    if rc != expected_rc or out.getvalue() != expected_output or err.getvalue():
        diagnosis = ('HOST_TLS_REQUIRED' if name.endswith('-http') else 'HOST_ENDPOINT_INVALID' if name.startswith('host-root-') and variant is not None
                     else 'HOST_SECRET_LOCATOR_REQUIRED' if name == 'host-secret-literal' else
                     'HOST_PROMPT_PATH_REQUIRED' if name == 'host-prompt-relative' else 'HOST_LITERAL_REQUIRED')
        errors.append(diagnosis)
    if profile_path.read_bytes() != original_profile:
        errors.append('OPERATOR_PROFILE_MUTATED')
    if expected_rc:
        if world.calls or world.http_calls:
            errors.append('IO_BEFORE_HOST_ADMISSION')
        return errors
    try:
        overlay = yaml.safe_load((Path(config['candidateDir']) / 'compose.agent.yml').read_text())
        agent = overlay['services']['agent']
        mount = '/run/agent/host.json'
        if agent['environment'].get('AGENT_HOST_FILE') != mount:
            errors.append('AGENT_HOST_FILE_NOT_WIRED')
        matches = [item for item in agent['volumes'] if item.endswith(':' + mount + ':ro')]
        if len(matches) != 1:
            errors.append('AGENT_HOST_FILE_NOT_WIRED')
        else:
            actual_path = Path(matches[0].removesuffix(':' + mount + ':ro'))
            if json.loads(actual_path.read_text()) != expected_host:
                errors.append('HOST_MANIFEST_CHANGED')
            if actual_path.stat().st_mode & 0o777 != 0o600:
                errors.append('PUBLIC_HOST_MANIFEST')
        # Сохраняются именно литералы и именно secret locators в AGENT_CONFIG_FILE.
        if json.loads(profile_path.read_text())['values'] != expected_values:
            errors.append('HOST_CONFIG_CHANGED')
    except (OSError, KeyError, ValueError, TypeError):
        errors.append('AGENT_HOST_FILE_NOT_WIRED')
    return sorted(set(errors))
