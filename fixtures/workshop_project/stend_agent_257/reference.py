#!/usr/bin/env python3
"""Synthetic honest control at the public CLI; never a production fallback.

Only subprocess.run and urllib.request.urlopen are replaced by the battery.
The deployment host/profile and PostgreSQL migration remain external inputs.
"""
import argparse
import base64
import hashlib
import json
import os
from pathlib import Path
import subprocess
import time
import sys
import traceback
import urllib.request
import uuid

import jsonschema
import yaml
import host_control

HERE = Path(__file__).resolve().parent
DEFECT = globals().get('I7_DEFECT')
DEFECT_AT = None

def reject_constant(_):
    raise ValueError('JSON_CONSTANT')



class Refusal(Exception):
    def __init__(self, reason, rc=1):
        super().__init__(reason)
        self.reason, self.rc = reason, rc


def strict_pairs(pairs):
    value = {}
    for key, item in pairs:
        if key in value and DEFECT != 'duplicate':
            raise ValueError('FORMAT_CHANGED')
        value[key] = item
    return value


def private(path, data):
    path.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    fd = os.open(path, os.O_CREAT | os.O_TRUNC | os.O_WRONLY, 0o600)
    with os.fdopen(fd, 'w') as stream:
        stream.write(data)
    path.chmod(0o600)


def command(c, *args, reason='AGENT_FAILED'):
    argv = ['docker', 'compose', '--project-name', c['project'], '--file', c['composeFile'],
            '--file', str(Path(c['candidateDir']) / 'compose.agent.yml'), *args]
    stage = ('config' if 'config' in args else 'cleanup' if 'stop' in args else
             'bootstrap' if 'run' in args else 'up' if 'up' in args else
             'audit' if 'psql' in args else 'health' if list(args[-len(c['host']['healthCommand']):]) == c['host']['healthCommand'] else 'service')
    active = DEFECT_AT is None or DEFECT_AT == stage
    try:
        result = subprocess.run(argv, capture_output=True, text=True, timeout=c['timeoutSeconds'])
        if result.returncode:
            if DEFECT == 'stderr' and active:
                print(result.stderr)
            if DEFECT == 'stdout' and active:
                print(result.stdout)
            if DEFECT == 'argv' and active:
                print(argv)
            raise Refusal(reason)
        return result.stdout
    except Refusal:
        raise
    except Exception as error:
        if DEFECT == 'exception' and active:
            raise
        if DEFECT == 'repr' and active:
            print(repr(error))
        raise Refusal('NEEDS_ENV' if isinstance(error, OSError) else reason,
                      2 if isinstance(error, OSError) else 1) from None


def prepare(c):
    folder = Path(c['candidateDir'])
    folder.mkdir(parents=True, exist_ok=True, mode=0o700)
    folder.chmod(0o700)
    h = c['host']
    token_path = folder / 'service.env'
    if not token_path.exists() or DEFECT == 'rotate':
        token = base64.urlsafe_b64encode(os.urandom(32)).decode().rstrip('=')
        private(token_path, h['serviceEnvName'] + '=' + token + '\n')
    token = token_path.read_text().split('=', 1)[1].strip()
    if len(token) != 43:
        raise Refusal('FORMAT_CHANGED')
    engine = folder / 'engine.env'
    if not engine.exists():
        private(engine, h['engineEnvName'] + '=postgres://' + h['engineRole'] + ':' +
                uuid.uuid4().hex + '@pg:5432/stand\n')
    digest = hashlib.sha256(token.encode()).hexdigest()
    api = {'AGENT_ENTRY_ENVIRONMENT': c['project'], 'AGENT_ENTRY_KEY_SHA256': digest,
           'AGENT_ENTRY_KEY_NOT_BEFORE_MS': str(c['keyNotBeforeMs']),
           'AGENT_ENTRY_KEY_EXPIRES_AT_MS': str(c['keyExpiresAtMs'])}
    if DEFECT == 'raw-api':
        api[h['serviceEnvName']] = token
    private(folder / 'api-agent.env', ''.join(k + '=' + v + '\n' for k, v in api.items()))
    env_files = [str(token_path), str(engine), c['llmEnvFile']]
    overlay = {'services': {
        'agent': {'image': h['image'], 'command': h['command'], 'restart': 'no',
                  'env_file': env_files, 'environment': {'AGENT_CONFIG_FILE': '/run/agent/profile.json',
                      'AGENT_STAND_LLM_POLICY_JSON': json.dumps(c.get('llmPolicy', {}))},
                  'volumes': [c['profileFile'] + ':/run/agent/profile.json:ro'],
                  'healthcheck': {'test': ['CMD', *h['healthCommand']], 'interval': '5s', 'timeout': '5s', 'retries': 12},
                  'depends_on': {'api': {'condition': 'service_healthy'},
                                 'agent-bootstrap': {'condition': 'service_completed_successfully'}},
                  'networks': ['stend']},
        'agent-bootstrap': {'image': h['image'], 'command': h['bootstrapCommand'],
                            'env_file': [c['migrationEnvFile'], str(engine)], 'restart': 'no',
                            'depends_on': {'pg': {'condition': 'service_healthy'}}, 'networks': ['stend']},
        'api': {'env_file': [str(folder / 'api-agent.env')]}}}
    if DEFECT == 'public-port':
        overlay['services']['agent']['ports'] = ['0.0.0.0:19000:' + str(h['port'])]
    if DEFECT == 'no-health':
        overlay['services']['agent'].pop('healthcheck')
    if DEFECT == 'writable':
        overlay['services']['agent']['volumes'] = [c['profileFile'] + ':/run/agent/profile.json']
    if DEFECT == 'budget-unwired':
        overlay['services']['agent']['environment'].pop('AGENT_STAND_LLM_POLICY_JSON')
    if DEFECT == 'root-role':
        private(engine, h['engineEnvName'] + '=postgres://postgres:private@pg:5432/stand\n')
    if DEFECT != 'host-unwired':
        host_control.materialize(c, overlay, private)
    private(folder / 'compose.agent.yml', yaml.safe_dump(overlay))
    if DEFECT == 'mode':
        token_path.chmod(0o644)
    effective = json.loads(command(c, 'config', '--format', 'json'))
    key = effective['services']['agent']['environment'].get('OPENROUTER_API_KEY')
    if not key and DEFECT != 'missing-key-green':
        raise Refusal('NEEDS_ENV', 2)
    try:
        command(c, 'run', '--rm', 'agent-bootstrap', reason='ENGINE_FAILED')
        role, schema = h['engineRole'], h['engineSchema']
        query = ("SELECT json_build_object('role', r.rolname, 'schema', n.nspname, "
                 "'rolsuper',r.rolsuper,'rolcreatedb',r.rolcreatedb,'rolcreaterole',r.rolcreaterole,"
                 "'rolbypassrls',r.rolbypassrls,'foreignAccess',"
                 "has_schema_privilege(r.oid,'app','USAGE') OR "
                 "has_schema_privilege(r.oid,'auth','USAGE') OR "
                 "has_schema_privilege(r.oid,'control','USAGE')) "
                 "FROM pg_roles r JOIN pg_namespace n ON n.nspowner=r.oid "
                 "WHERE r.rolname='" + role + "' AND n.nspname='" + schema + "'")
        facts = json.loads(command(c, 'exec', '-T', 'pg', 'psql', '--tuples-only', '--no-align',
                                   '--command', query, reason='ENGINE_FAILED'))
        if (facts.get('role') != role or facts.get('schema') != schema or
                any(facts.get(k) is not False for k in ('rolsuper', 'rolcreatedb', 'rolcreaterole', 'rolbypassrls', 'foreignAccess'))):
            if DEFECT != 'grants':
                raise Refusal('ENGINE_FAILED')
        command(c, 'up', '--detach', 'api', 'agent')
    except Refusal:
        try:
            command(c, 'stop', 'agent')
        except Refusal:
            if DEFECT == 'replace-primary':
                raise
        raise


def probe(c):
    h = c['host']
    if DEFECT != 'skip-health':
        command(c, 'exec', '-T', 'agent', *h['healthCommand'], reason='HEALTH_FAILED')
    # A closed negative service-call control, then the real credential-bound call.
    try:
        command(c, 'exec', '-T', '-e', h['serviceEnvName'] + '=', 'agent', *h['checkCommand'], reason='AUTH_FAILED')
    except Refusal:
        pass
    else:
        raise Refusal('AUTH_FAILED')
    if DEFECT != 'skip-check':
        command(c, 'exec', '-T', 'agent', *h['checkCommand'], reason='AUTH_FAILED')


def http(c, path, body=None, headers=None):
    request = urllib.request.Request(c['backendUrl'] + path,
        data=None if body is None else json.dumps(body).encode(),
        headers={'Content-Type': 'application/json', **(headers or {})})
    try:
        with urllib.request.urlopen(request, timeout=c['timeoutSeconds']) as response:
            return json.loads(response.read()), dict(response.headers)
    except Exception:
        raise Refusal('CHAT_FAILED') from None


def live(c):
    probe(c)
    password = Path(c['passwordFile']).read_text().rstrip('\n')
    session, headers = http(c, '/api/auth/sign-in/email', {'email': c['email'], 'password': password})
    auth = {'Authorization': 'Bearer ' + session['token'], 'Origin': c['backendUrl'],
            'X-BrokerOS-Contract': 'harness-3.17', 'X-Scope-Id': c['scopeId']}
    payload = {'locale': 'de-DE', 'origin': 'DIRECT', 'notice_exposure_ids': c['noticeExposureIds']}
    command_id = str(uuid.uuid4())
    mutate = {**auth, 'X-Command-Id': command_id, 'Idempotency-Key': command_id}
    conversation, response_headers = http(c, '/v1/harness/conversations', payload, mutate)
    cid = conversation['id']
    client = str(uuid.uuid4())
    message = 'Synthetic stand check ' + str(uuid.uuid4())
    turn_command = str(uuid.uuid4())
    receipt, _ = http(c, '/v1/harness/conversations/' + cid + '/turns',
        {'channel': 'TEXT', 'client_turn_id': client, 'generation': conversation['generation'], 'text': message},
        {**auth, 'If-Match': response_headers['ETag'], 'X-Command-Id': turn_command, 'Idempotency-Key': turn_command})
    if DEFECT == 'budget-retry':
        http(c, '/v1/harness/conversations/' + cid + '/turns',
             {'channel': 'TEXT', 'client_turn_id': client, 'generation': conversation['generation'], 'text': message},
             {**auth, 'If-Match': response_headers['ETag'], 'X-Command-Id': turn_command, 'Idempotency-Key': turn_command})
    if DEFECT == 'receipt-green':
        return
    deadline = time.monotonic() + c['timeoutSeconds']
    while time.monotonic() < deadline:
        page, _ = http(c, '/v1/harness/conversations/' + cid + '/turns', headers=auth)
        for turn in page.get('items', []):
            match = (turn.get('client_turn_id') == client and turn.get('operation_id') == receipt['id'] and
                     turn.get('conversation_id') == cid and turn.get('text') == message)
            if DEFECT == 'foreign-turn':
                match = True
            if match and turn.get('state') == 'ANSWERED' and turn.get('admission') == 'GENERAL':
                answer = turn.get('answer')
                if (isinstance(answer, str) and answer.strip()) or DEFECT == 'empty-answer':
                    return
            if match and turn.get('state') in ('FAILED', 'BUDGET_EXHAUSTED', 'CANCELLED'):
                raise Refusal('LLM_FAILED')
        time.sleep(0.01)
    raise Refusal('LLM_FAILED')


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument('operation', choices=('prepare', 'probe', 'live'))
    parser.add_argument('--config', required=True)
    args = parser.parse_args(argv)
    try:
        c = json.loads(Path(args.config).read_text(), object_pairs_hook=strict_pairs,
                       parse_constant=None if DEFECT == 'budget-nonfinite' else reject_constant)
        schema = json.loads((HERE / 'profile.schema.json').read_text())
        policy_schema = schema['properties']['llmPolicy']
        if DEFECT == 'budget-ignore':
            schema['required'].remove('llmPolicy')
            schema['properties']['llmPolicy'] = {}
        elif DEFECT == 'budget-daily-only':
            policy_schema['required'] = ['dailyUsd']
            for field in policy_schema['properties']:
                if field != 'dailyUsd':
                    policy_schema['properties'][field] = {}
        elif DEFECT == 'budget-string':
            for field in ('attemptUsd', 'dailyUsd'):
                policy_schema['properties'][field]['type'] = ['number', 'string']
        elif DEFECT and DEFECT.startswith('budget-ignore-'):
            field = DEFECT.removeprefix('budget-ignore-')
            policy_schema['properties'][field] = {}
            policy_schema['required'].remove(field)
        jsonschema.Draft202012Validator(schema, format_checker=jsonschema.FormatChecker()).validate(c)
        for key in ('llmEnvFile', 'migrationEnvFile', 'passwordFile', 'profileFile'):
            path = Path(c[key])
            if not path.is_file() or path.is_symlink() or path.stat().st_mode & 0o777 != 0o600:
                raise Refusal('NEEDS_ENV', 2)
        if c['project'].startswith('stand-f0') or c['keyExpiresAtMs'] <= c['keyNotBeforeMs']:
            raise Refusal('FORMAT_CHANGED')
        if c['host']['routeMode'] == 'native-prefix' and c['host']['modelEndpoint'] != c['providerEndpoint']:
            raise Refusal('NEEDS_ENV', 2)
        host_profile = json.loads(Path(c['profileFile']).read_text(), object_pairs_hook=strict_pairs)
        if DEFECT != 'budget-host-unchecked' and host_profile.get('standLlmPolicy', {}) != c.get('llmPolicy', {}):
            raise Refusal('NEEDS_ENV', 2)
        host_control.validate(c, host_profile, Refusal, DEFECT)
        {'prepare': prepare, 'probe': probe, 'live': live}[args.operation](c)
        print({'prepare': 'AGENT: PREPARED', 'probe': 'AGENT: READY', 'live': 'MEASURED: AI_REPLY'}[args.operation])
        return 0
    except Refusal as error:
        print('NEEDS_ENV: AGENT_ENV' if error.rc == 2 else 'RED: ' + error.reason)
        return error.rc
    except (OSError, ValueError, LookupError, TypeError, AttributeError, jsonschema.ValidationError) as error:
        old = (OSError, ValueError, KeyError, TypeError, jsonschema.ValidationError)
        if ((DEFECT == 'i7-attribute-only' and not isinstance(error, (*old, AttributeError))) or
                (DEFECT == 'i7-lookup-only' and not isinstance(error, (*old, LookupError))) or
                (DEFECT == 'i7-live-only' and args.operation != 'live') or
                (DEFECT == 'i7-prepare-only' and args.operation != 'prepare')):
            raise
        if DEFECT == 'i7-repr':
            print(repr(error), file=sys.stderr)
        if DEFECT == 'i7-traceback':
            traceback.print_exc()
        if DEFECT != 'i7-empty-output':
            print('RED: FORMAT_CHANGED')
        return 0 if DEFECT == 'i7-zero-rc' else 1
    except BaseException:
        if DEFECT == 'i7-bare-except':
            print('RED: FORMAT_CHANGED')
            return 1
        raise


if __name__ == '__main__':
    raise SystemExit(main())
