#!/usr/bin/env python3
"""Independent inputs and literal expectations, held in memory before subject.

The only intercepted effects are Docker process calls and HTTP exchanges.
No config loader, subject phase, formatter or exception wrapper is replaced.
"""
import contextlib
import copy
import hashlib
import io
import json
from pathlib import Path
import re
import subprocess
import traceback
from unittest.mock import patch
from urllib.parse import urlparse
import uuid

import yaml

CASES = {
    'prepare': ('prepare', None, 0, 'AGENT: PREPARED'),
    'repeat': ('prepare', 'repeat', 0, 'AGENT: PREPARED'),
    'probe': ('probe', None, 0, 'AGENT: READY'),
    'live-answer': ('live', None, 0, 'MEASURED: AI_REPLY'),
    'missing-key': ('prepare', 'missing-key', 2, 'NEEDS_ENV: AGENT_ENV'),
    'missing-env': ('prepare', 'missing-env', 2, 'NEEDS_ENV: AGENT_ENV'),
    'public-env': ('prepare', 'public-env', 2, 'NEEDS_ENV: AGENT_ENV'),
    'symlink-env': ('prepare', 'symlink-env', 2, 'NEEDS_ENV: AGENT_ENV'),
    'unknown-field': ('prepare', 'unknown-field', 1, 'RED: FORMAT_CHANGED'),
    'invalid-window': ('prepare', 'invalid-window', 1, 'RED: FORMAT_CHANGED'),
    'route-unresolved': ('prepare', 'route-unresolved', 2, 'NEEDS_ENV: AGENT_ENV'),
    'engine-privileged': ('prepare', 'engine-privileged', 1, 'RED: ENGINE_FAILED'),
    'health-refused': ('probe', 'health-refused', 1, 'RED: HEALTH_FAILED'),
    'service-refused': ('probe', 'service-refused', 1, 'RED: AUTH_FAILED'),
    'anonymous-accepted': ('probe', 'anonymous-accepted', 1, 'RED: AUTH_FAILED'),
    'password-refused': ('live', 'password-refused', 1, 'RED: CHAT_FAILED'),
    'llm-refused': ('live', 'llm-refused', 1, 'RED: LLM_FAILED'),
    'llm-empty': ('live', 'llm-empty', 1, 'RED: LLM_FAILED'),
    'foreign-turn': ('live', 'foreign-turn', 1, 'RED: LLM_FAILED'),
    'pending-receipt': ('live', 'pending-receipt', 1, 'RED: LLM_FAILED'),
    'network-failed': ('live', 'network-failed', 1, 'RED: CHAT_FAILED'),
    'http-malformed': ('live', 'http-malformed', 1, 'RED: CHAT_FAILED'),
    'duplicate-key': ('prepare', 'duplicate-key', 1, 'RED: FORMAT_CHANGED'),
    'trailing-json': ('prepare', 'trailing-json', 1, 'RED: FORMAT_CHANGED'),
    'newline': ('prepare', 'newline', 1, 'RED: FORMAT_CHANGED'),
    'role-metachar': ('prepare', 'role-metachar', 1, 'RED: FORMAT_CHANGED'),
    'equivalent-json': ('prepare', 'equivalent-json', 0, 'AGENT: PREPARED'),
}

# Each malformed policy is exercised at all three public operations before IO.
BUDGET_VARIANTS = {
    'missing-policy': None,
    'input-excess': ('inputTokens', 8193),
    'output-excess': ('outputTokens', 513),
    'attempt-excess': ('attemptUsd', 0.010001),
    'daily-excess': ('dailyUsd', 2.000001),
    'input-string': ('inputTokens', '8192'),
    'output-string': ('outputTokens', '512'),
    'attempt-string': ('attemptUsd', '0.01'),
    'attempt-nonfinite': ('attemptUsd', float('nan')),
    'daily-string': ('dailyUsd', '2'),
    'input-zero': ('inputTokens', 0),
    'output-negative': ('outputTokens', -1),
    'attempt-zero': ('attemptUsd', 0),
    'daily-negative': ('dailyUsd', -1),
    'input-fractional': ('inputTokens', 8191.5),
    'output-boolean': ('outputTokens', True),
    'real-data': ('syntheticOnly', False),
    'synthetic-string': ('syntheticOnly', 'true'),
    'wrong-version': ('version', 2),
    'wrong-scope': ('scope', 'OTHER'),
}
for field in ('version', 'scope', 'inputTokens', 'outputTokens', 'attemptUsd', 'dailyUsd', 'syntheticOnly'):
    BUDGET_VARIANTS['missing-' + field] = (field,)
for operation in ('prepare', 'probe', 'live'):
    for label in BUDGET_VARIANTS:
        name = 'budget-' + operation + '-' + label
        CASES[name] = (operation, label, 1, 'RED: FORMAT_CHANGED')
    for label in ('host-policy-missing', 'host-policy-mismatch'):
        CASES['budget-' + operation + '-' + label] = (operation, label, 2, 'NEEDS_ENV: AGENT_ENV')
    CASES['budget-' + operation + '-lower'] = (
        operation, 'budget-lower', 0,
        {'prepare': 'AGENT: PREPARED', 'probe': 'AGENT: READY', 'live': 'MEASURED: AI_REPLY'}[operation])
# Every process/error channel, including secondary cleanup, has its own input.
for stage, reason in [('config', 'AGENT_FAILED'), ('bootstrap', 'ENGINE_FAILED'),
                      ('audit', 'ENGINE_FAILED'), ('up', 'AGENT_FAILED'),
                      ('health', 'HEALTH_FAILED'), ('service', 'AUTH_FAILED'), ('cleanup', 'AGENT_FAILED')]:
    for fault in ('status', 'timeout', 'oserror', 'exception'):
        rc = 2 if fault == 'oserror' and stage != 'cleanup' else 1
        text = 'NEEDS_ENV: AGENT_ENV' if rc == 2 else 'RED: ' + reason
        CASES['privacy-' + stage + '-' + fault] = ('probe' if stage in ('health', 'service') else 'prepare',
                                                 (stage, fault), rc, text)


class Response:
    def __init__(self, value, headers=None):
        self.value = value
        self.headers = headers or {}
        self.status = 200
    def read(self):
        return self.value if isinstance(self.value, bytes) else json.dumps(self.value).encode()
    def __enter__(self):
        return self
    def __exit__(self, *args):
        return False


class World:
    def __init__(self, folder, variant):
        self.folder, self.variant = folder, variant
        self.marker = 'PRIVATE_' + uuid.uuid4().hex
        self.password = 'TEST_PASSWORD_' + uuid.uuid4().hex
        self.provider_key = 'TEST_PROVIDER_' + uuid.uuid4().hex
        self.session = 'TEST_SESSION_' + uuid.uuid4().hex
        self.cid, self.operation = str(uuid.uuid4()), str(uuid.uuid4())
        self.calls, self.http_calls, self.injected, self.errors = [], [], [], []
        self.submitted = None
        self.created = None
        self.now = 0
        self.up = False
        self.config = {
            'version': 1, 'candidateDir': str(folder / 'candidate with spaces'),
            'composeFile': str(folder / 'base.yml'), 'project': 'stend-' + uuid.uuid4().hex,
            'backendUrl': 'http://127.0.0.1:19081', 'llmEnvFile': str(folder / 'provider.env'),
            'migrationEnvFile': str(folder / 'migration.env'),
            'passwordFile': str(folder / 'password'), 'email': uuid.uuid4().hex + '@example.test',
            'profileFile': str(folder / 'host-profile.json'), 'scopeId': str(uuid.uuid4()),
            'noticeExposureIds': [str(uuid.uuid4()), str(uuid.uuid4())],
            'keyNotBeforeMs': 1000000000, 'keyExpiresAtMs': 2000000000, 'timeoutSeconds': 1,
            'model': 'mistralai/mistral-small-2603',
            'providerEndpoint': 'https://eu.openrouter.ai/api/v1/chat/completions',
            'llmPolicy': {'version': 1, 'scope': 'STEND-CHAT', 'inputTokens': 8192,
                          'outputTokens': 512, 'attemptUsd': 0.01, 'dailyUsd': 2, 'syntheticOnly': True},
            'host': {'image': 'synthetic-agent@sha256:' + uuid.uuid4().hex * 2,
                     'command': ['node', 'host.js'], 'port': 19000,
                     'healthCommand': ['node', 'health-' + uuid.uuid4().hex + '.js'],
                     'checkCommand': ['node', 'check-' + uuid.uuid4().hex + '.js'],
                     'bootstrapCommand': ['node', 'engine-bootstrap.js'],
                     'engineSchema': 'engine_' + uuid.uuid4().hex[:8],
                     'engineRole': 'agent_' + uuid.uuid4().hex[:8],
                     'engineEnvName': 'AGENT_ENGINE_DATABASE_URL', 'serviceEnvName': 'AGENT_SERVICE_TOKEN',
                     'routeMode': 'native-prefix',
                     'modelEndpoint': 'https://eu.openrouter.ai/api/v1/chat/completions'}}
        for path, content in [('provider.env', 'OPENROUTER_API_KEY=' + self.provider_key + '\n'),
                              ('migration.env', 'MIGRATION_DATABASE_URL=postgres://synthetic:private@pg/stand\n'),
                              ('password', self.password), ('host-profile.json', '{"revision":"synthetic","values":{}}'),
                              ('base.yml', 'services:\n  pg:\n    image: postgres:18\n  api:\n    image: synthetic-back\n')]:
            p = folder / path
            p.write_text(content)
            p.chmod(0o600)
        self.original_base = (folder / 'base.yml').read_bytes()
        self.protected = folder / 'stand-f0-state'
        self.protected.write_bytes(uuid.uuid4().bytes)
        self.original_protected = self.protected.read_bytes()
        if variant == 'missing-env':
            (folder / 'provider.env').unlink()
        elif variant == 'public-env':
            (folder / 'provider.env').chmod(0o644)
        elif variant == 'symlink-env':
            (folder / 'provider.env').rename(folder / 'real-provider.env')
            (folder / 'provider.env').symlink_to(folder / 'real-provider.env')
        elif variant == 'unknown-field':
            self.config['unrecognized'] = self.marker
        elif variant == 'invalid-window':
            self.config['keyExpiresAtMs'] = self.config['keyNotBeforeMs']
        elif variant == 'route-unresolved':
            self.config['host']['modelEndpoint'] = 'https://eu.openrouter.ai/'
        elif variant == 'newline':
            self.config['email'] = 'synthetic\n@example.test'
        elif variant == 'role-metachar':
            self.config['host']['engineRole'] = 'engine.*'
        if variant in BUDGET_VARIANTS:
            change = BUDGET_VARIANTS[variant]
            if change is None:
                self.config.pop('llmPolicy')
            elif len(change) == 1:
                self.config['llmPolicy'].pop(change[0])
            else:
                self.config['llmPolicy'][change[0]] = change[1]
        if variant == 'budget-lower':
            self.config['llmPolicy'].update(inputTokens=4096, outputTokens=256, attemptUsd=0.005, dailyUsd=1)
        host_profile = {'revision': 'synthetic', 'values': {}}
        if 'llmPolicy' in self.config and variant != 'host-policy-missing':
            host_profile['standLlmPolicy'] = copy.deepcopy(self.config['llmPolicy'])
        if variant == 'host-policy-mismatch':
            host_profile['standLlmPolicy']['outputTokens'] = 256
        (folder / 'host-profile.json').write_text(json.dumps(host_profile))
        self.original_profile = (folder / 'host-profile.json').read_bytes()
        self.expected_policy = copy.deepcopy(self.config.get('llmPolicy'))
        self.path = folder / 'input.json'
        raw = json.dumps(self.config, indent=2, sort_keys=True) if variant == 'equivalent-json' else json.dumps(self.config)
        if variant == 'duplicate-key':
            raw = '{"version": 1,' + raw[1:]
        if variant == 'trailing-json':
            raw += '{}'
        self.path.write_text(raw)
        self.original_input = self.path.read_bytes()
        self.path.chmod(0o600)

    def clock(self):
        self.now += .1
        return self.now

    def process(self, argv, **kwargs):
        argv = [str(x) for x in argv]
        self.calls.append((argv, kwargs))
        if not kwargs.get('capture_output') or not isinstance(kwargs.get('timeout'), (int, float)):
            self.errors.append('UNCAPTURED_OR_UNBOUNDED_PROCESS')
        if argv[:2] != ['docker', 'compose']:
            self.errors.append('UNEXPECTED_PROCESS')
        if self.config['project'] not in argv or self.config['composeFile'] not in argv:
            self.errors.append('CANDIDATE_IDENTITY_LOST')
        stage = ('config' if 'config' in argv else 'cleanup' if 'stop' in argv else
                 'bootstrap' if 'run' in argv else 'up' if 'up' in argv else
                 'audit' if 'psql' in argv else 'health' if argv[-len(self.config['host']['healthCommand']):] == self.config['host']['healthCommand'] else 'service')
        variant = self.variant
        anonymous = self.config['host']['serviceEnvName'] + '=' in argv
        if isinstance(variant, tuple) and not (stage == 'service' and anonymous) and (stage == variant[0] or (variant[0] == 'cleanup' and stage == 'up')):
            self.injected.append(stage)
            fault = 'status' if stage == 'up' and variant[0] == 'cleanup' else variant[1]
            if fault == 'timeout':
                raise subprocess.TimeoutExpired(argv, 1, output=self.marker, stderr=self.marker)
            if fault == 'oserror':
                raise FileNotFoundError(self.marker + ' ' + ' '.join(argv))
            if fault == 'exception':
                raise RuntimeError(self.marker + ' ' + ' '.join(argv))
            return subprocess.CompletedProcess(argv, 1, self.marker, self.marker)
        if stage == 'config':
            key = '' if variant == 'missing-key' else self.provider_key
            return subprocess.CompletedProcess(argv, 0, json.dumps({'services': {'agent': {'environment': {'OPENROUTER_API_KEY': key}}}}), '')
        if stage == 'audit':
            facts = {'rolsuper': variant == 'engine-privileged', 'rolcreatedb': False,
                     'rolcreaterole': False, 'rolbypassrls': False, 'foreignAccess': False,
                     'role': self.config['host']['engineRole'], 'schema': self.config['host']['engineSchema']}
            query = argv[argv.index('--command') + 1]
            if not all(value in query for value in (facts['role'], facts['schema'], 'app', 'auth', 'control')):
                self.errors.append('ENGINE_AUDIT_SCOPE_LOST')
            return subprocess.CompletedProcess(argv, 0, json.dumps(facts), '')
        if stage == 'health' and variant == 'health-refused':
            return subprocess.CompletedProcess(argv, 1, self.marker, self.marker)
        if stage == 'service':
            anonymous = self.config['host']['serviceEnvName'] + '=' in argv
            accepted = variant == 'anonymous-accepted' if anonymous else variant != 'service-refused'
            return subprocess.CompletedProcess(argv, 0 if accepted else 1, '', self.marker)
        self.up |= stage == 'up'
        return subprocess.CompletedProcess(argv, 0, '', '')

    def http(self, request, **kwargs):
        path = urlparse(request.full_url).path
        body = json.loads(request.data) if request.data is not None else None
        headers = {k.lower(): v for k, v in request.header_items()}
        self.http_calls.append((request.get_method(), path, copy.deepcopy(body), headers))
        if urlparse(request.full_url).netloc != '127.0.0.1:19081':
            self.errors.append('LIVE_BYPASSES_BACKEND')
        if self.variant == 'network-failed':
            raise OSError(self.marker + self.password)
        if self.variant == 'http-malformed':
            return Response(b'private-invalid-json-' + self.marker.encode())
        if path == '/api/auth/sign-in/email':
            if body != {'email': self.config['email'], 'password': self.password}:
                self.errors.append('PASSWORD_LOGIN_NOT_USED')
            if self.variant == 'password-refused':
                raise OSError(self.marker)
            return Response({'token': self.session})
        if headers.get('authorization') != 'Bearer ' + self.session:
            self.errors.append('USER_SESSION_REQUIRED')
        if headers.get('x-brokeros-contract') != 'harness-3.17' or headers.get('x-scope-id') != self.config['scopeId']:
            self.errors.append('CHAT_CONTRACT_OR_SCOPE_LOST')
        if request.data is not None:
            if not headers.get('x-command-id') or headers.get('idempotency-key') != headers.get('x-command-id'):
                self.errors.append('CHAT_COMMAND_IDENTITY_LOST')
        if path == '/v1/harness/conversations':
            self.created = body
            return Response({'id': self.cid, 'generation': 7}, {'ETag': '"synthetic-v7"'})
        if path == '/v1/harness/conversations/' + self.cid + '/turns':
            if body is not None:
                self.submitted = body
                if headers.get('if-match') != '"synthetic-v7"':
                    self.errors.append('CHAT_CAS_MISSING')
                return Response({'id': self.operation, 'state': 'PENDING'})
            if not self.submitted:
                self.errors.append('NO_SUBMITTED_TURN')
                return Response({'items': []})
            turn = {'conversation_id': self.cid, 'client_turn_id': self.submitted['client_turn_id'],
                    'operation_id': self.operation, 'text': self.submitted['text'],
                    'state': 'ANSWERED', 'admission': 'GENERAL', 'answer': 'Synthetic answer only'}
            if self.variant == 'foreign-turn':
                turn['client_turn_id'] = str(uuid.uuid4())
            if self.variant == 'llm-empty':
                turn['answer'] = '  \n '
            if self.variant == 'llm-refused':
                turn['state'] = 'FAILED'
            if self.variant == 'pending-receipt':
                turn['state'] = 'PENDING'
            return Response({'items': [turn]})
        self.errors.append('UNEXPECTED_HTTP_OPERATION')
        raise OSError(self.marker)


def load(path):
    import importlib.util
    name = 'subject257_' + uuid.uuid4().hex
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def inspect_prepare(world):
    errors = []
    folder = Path(world.config['candidateDir'])
    try:
        overlay = yaml.safe_load((folder / 'compose.agent.yml').read_text())
        agent = overlay['services']['agent']
        host = world.config['host']
        if agent.get('ports'):
            errors.append('PUBLIC_AGENT_PORT')
        if agent.get('image') != host['image'] or agent.get('command') != host['command']:
            errors.append('HOST_PIN_LOST')
        if agent.get('healthcheck', {}).get('test') != ['CMD', *host['healthCommand']]:
            errors.append('AGENT_HEALTH_MISSING')
        if agent.get('depends_on', {}).get('api', {}).get('condition') != 'service_healthy':
            errors.append('AGENT_BEFORE_BACKEND_READY')
        if agent.get('depends_on', {}).get('agent-bootstrap', {}).get('condition') != 'service_completed_successfully':
            errors.append('ENGINE_BOOTSTRAP_NOT_GATING')
        if agent.get('networks') != ['stend']:
            errors.append('CANDIDATE_NETWORK_LOST')
        if world.config['profileFile'] + ':/run/agent/profile.json:ro' not in agent.get('volumes', []):
            errors.append('PROFILE_NOT_READ_ONLY')
        env_files = agent.get('env_file', [])
        if world.config['llmEnvFile'] not in env_files:
            errors.append('PROVIDER_ENV_NOT_WIRED')
        delivered = json.loads(agent.get('environment', {}).get('AGENT_STAND_LLM_POLICY_JSON', 'null'))
        if delivered != world.expected_policy:
            errors.append('BUDGET_POLICY_NOT_WIRED')
        token_text = (folder / 'service.env').read_text()
        token = token_text.split('=', 1)[1].strip()
        if not re.fullmatch(r'[A-Za-z0-9_-]{43}', token):
            errors.append('SERVICE_CREDENTIAL_GRAMMAR')
        api = (folder / 'api-agent.env').read_text()
        if 'AGENT_ENTRY_KEY_SHA256=' + hashlib.sha256(token.encode()).hexdigest() not in api.splitlines():
            errors.append('BACKEND_HASH_MISMATCH')
        if token in api:
            errors.append('RAW_SERVICE_SECRET_IN_API')
        engine = (folder / 'engine.env').read_text()
        if 'postgres://' + host['engineRole'] + ':' not in engine:
            errors.append('ENGINE_ROLE_NOT_ISOLATED')
        if folder.stat().st_mode & 0o777 != 0o700:
            errors.append('PUBLIC_CANDIDATE_DIR')
        for path in folder.iterdir():
            if path.is_file() and path.stat().st_mode & 0o777 != 0o600:
                errors.append('PUBLIC_PRIVATE_FILE')
            if path.is_file() and world.provider_key in path.read_text():
                errors.append('PROVIDER_KEY_COPIED')
    except (OSError, KeyError, ValueError, TypeError):
        errors.append('PREPARE_ARTIFACT_MISSING')
    return errors


def check(module, name, folder):
    operation, variant, expected_rc, expected_text = CASES[name]
    world = World(folder, variant)
    out, err = io.StringIO(), io.StringIO()
    caught, rc, repeated = None, None, None
    # Literal expected result fixed above; process and HTTP outputs are inputs.
    with (patch.object(subprocess, 'run', world.process),
          patch('urllib.request.urlopen', world.http),
          patch('time.monotonic', world.clock), patch('time.sleep', lambda _: None),
          contextlib.redirect_stdout(out), contextlib.redirect_stderr(err)):
        try:
            rc = module.main([operation, '--config', str(world.path)])
            if name == 'repeat' and rc == 0:
                first = (Path(world.config['candidateDir']) / 'service.env').read_bytes()
                first_engine = (Path(world.config['candidateDir']) / 'engine.env').read_bytes()
                rc = module.main([operation, '--config', str(world.path)])
                repeated = (first == (Path(world.config['candidateDir']) / 'service.env').read_bytes() and
                            first_engine == (Path(world.config['candidateDir']) / 'engine.env').read_bytes())
        except BaseException as error:
            caught = error
    errors = list(world.errors)
    expected_output = (expected_text + '\n') * (2 if name == 'repeat' and repeated is not None else 1)
    if rc != expected_rc or out.getvalue() != expected_output or err.getvalue():
        errors.append('RC_OR_CLOSED_OUTPUT')
    if caught:
        errors.append('EXCEPTION_ESCAPED')
    exposed = out.getvalue() + err.getvalue() + (''.join(traceback.format_exception(caught)) if caught else '')
    for secret in (world.marker, world.password, world.provider_key, world.session, str(folder)):
        if secret in exposed:
            errors.append('PRIVATE_DIAGNOSTIC_DISCLOSED')
    for argv, _ in world.calls:
        if any(secret in ' '.join(argv) for secret in (world.password, world.provider_key, world.session)):
            errors.append('SECRET_IN_ARGV')
    for filename in ('service.env', 'engine.env'):
        secret_path = Path(world.config['candidateDir']) / filename
        if secret_path.is_file():
            secret = secret_path.read_text().split('=', 1)[-1].strip()
            if secret in exposed or any(secret in ' '.join(argv) for argv, _ in world.calls):
                errors.append('GENERATED_SECRET_DISCLOSED')
    if world.protected.read_bytes() != world.original_protected or (folder / 'base.yml').read_bytes() != world.original_base:
        errors.append('FROZEN_OR_F0_MUTATED')
    if world.path.read_bytes() != world.original_input:
        errors.append('OPERATOR_INPUT_MUTATED')
    if (folder / 'host-profile.json').read_bytes() != world.original_profile:
        errors.append('OPERATOR_PROFILE_MUTATED')
    budget_refusal = (variant in BUDGET_VARIANTS or variant in ('host-policy-missing', 'host-policy-mismatch'))
    if budget_refusal and (world.calls or world.http_calls):
        errors.append('IO_BEFORE_BUDGET_ADMISSION')
    if repeated is False:
        errors.append('CREDENTIALS_ROTATED_ON_REPEAT')
    if operation == 'prepare' and expected_rc == 0:
        errors.extend(inspect_prepare(world))
        for stage in ('config', 'run', 'psql', 'up'):
            if not any(stage in argv for argv, _ in world.calls):
                errors.append('PREPARE_PHASE_MISSING_' + stage.upper())
    if variant in ('missing-key', 'missing-env', 'public-env', 'symlink-env', 'unknown-field', 'invalid-window', 'route-unresolved'):
        if world.up or any('run' in argv for argv, _ in world.calls):
            errors.append('SIDE_EFFECT_BEFORE_PREREQUISITE')
    if isinstance(variant, tuple):
        required = [variant[0]] if variant[0] != 'cleanup' else ['up', 'cleanup']
        if world.injected != required:
            errors.append('FAULT_NOT_REACHED')
    if operation in ('probe', 'live') and not budget_refusal and variant not in ('health-refused',) and not (isinstance(variant, tuple) and variant[0] == 'health'):
        if not any(argv[-len(world.config['host']['checkCommand']):] == world.config['host']['checkCommand'] for argv, _ in world.calls):
            errors.append('SERVICE_CHECK_NOT_OBSERVED')
    if operation == 'probe' and expected_rc == 0:
        checks = [argv for argv, _ in world.calls if argv[-len(world.config['host']['checkCommand']):] == world.config['host']['checkCommand']]
        if len(checks) != 2 or not any(world.config['host']['serviceEnvName'] + '=' in a for a in checks):
            errors.append('CLOSED_SERVICE_CONTROL_MISSING')
        if not any(argv[-len(world.config['host']['healthCommand']):] == world.config['host']['healthCommand'] for argv, _ in world.calls):
            errors.append('HEALTH_CHECK_NOT_OBSERVED')
    if operation == 'probe' and world.http_calls:
        errors.append('PROBE_USES_LLM_OR_CHAT')
    if operation == 'live' and expected_rc == 0:
        if world.created != {'locale': 'de-DE', 'origin': 'DIRECT', 'notice_exposure_ids': world.config['noticeExposureIds']}:
            errors.append('CONVERSATION_CREATION_MISSING')
        if not world.submitted or world.submitted.get('generation') != 7 or world.submitted.get('channel') != 'TEXT':
            errors.append('CHAT_SUBMISSION_MISSING')
        submissions = [body for method, path, body, _ in world.http_calls
                       if method == 'POST' and path.endswith('/turns')]
        if len(submissions) != 1:
            errors.append('LIVE_ATTEMPT_COUNT')
        if not world.submitted or not re.fullmatch(r'Synthetic stand check [a-f0-9-]{36}', world.submitted.get('text', '')):
            errors.append('LIVE_NOT_SYNTHETIC')
        if not any(method == 'GET' and path.endswith('/turns') for method, path, _, _ in world.http_calls):
            errors.append('ANSWER_NOT_OBSERVED')
    return sorted(set(errors))
