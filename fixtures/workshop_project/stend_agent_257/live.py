#!/usr/bin/env python3
"""Observe real CLI HTTP/process boundaries, never synthesize a live answer."""
import contextlib
import io
import json
from pathlib import Path
import subprocess
import urllib.request
from urllib.parse import urlparse
from unittest.mock import patch

import jsonschema
from cases import Response, load


def run(repo, config):
    if config is None:
        print('NOT_RUN: NEEDS_ENV: AGENT_ENV')
        return 2
    entry = Path(repo) / 'ops/server/stend/agent/stend_agent.py'
    try:
        c = json.loads(Path(config).read_text())
        schema = json.loads((Path(__file__).parent / 'profile.schema.json').read_text())
        jsonschema.Draft202012Validator(schema, format_checker=jsonschema.FormatChecker()).validate(c)
        host_profile = json.loads(Path(c['profileFile']).read_text())
        if host_profile.get('standLlmPolicy') != c['llmPolicy']:
            raise ValueError()
        if not entry.is_file() or not c.get('project', '').startswith('stend-'):
            raise ValueError()
        for field in ('llmEnvFile', 'passwordFile', 'profileFile', 'migrationEnvFile'):
            p = Path(c[field])
            if not p.is_file() or p.is_symlink() or p.stat().st_mode & 0o777 != 0o600:
                raise ValueError()
    except (OSError, ValueError, KeyError, jsonschema.ValidationError):
        print('NOT_RUN: NEEDS_ENV: AGENT_ENV')
        return 2
    original_http, original_process = urllib.request.urlopen, subprocess.run
    observed_http, processes = [], []
    output, diagnostic = io.StringIO(), io.StringIO()
    status = 1
    caught = False

    def http(request, **kwargs):
        body = json.loads(request.data) if request.data is not None else None
        with original_http(request, **kwargs) as result:
            data, headers = result.read(), dict(result.headers)
            observed_http.append((request.get_method(), request.full_url, body, json.loads(data)))
            response = Response(data, headers)
            response.status = result.status
            return response

    def process(argv, **kwargs):
        if not kwargs.get('capture_output') or not kwargs.get('timeout'):
            raise RuntimeError('UNSAFE_PROCESS_BOUNDARY')
        result = original_process(argv, **kwargs)
        processes.append((tuple(str(v) for v in argv), result.returncode))
        return result

    try:
        with contextlib.redirect_stdout(output), contextlib.redirect_stderr(diagnostic):
            subject = load(entry)
            with patch('urllib.request.urlopen', http), patch.object(subprocess, 'run', process):
                status = subject.main(['prepare', '--config', str(Path(config).resolve())])
                if status == 0:
                    status = subject.main(['live', '--config', str(Path(config).resolve())])
    except Exception:
        caught = True
    if status == 2 and not caught and not diagnostic.getvalue():
        print('NOT_RUN: NEEDS_ENV: AGENT_ENV')
        return 2
    valid = status == 0 and not caught and not diagnostic.getvalue()
    valid &= output.getvalue() == 'AGENT: PREPARED\nMEASURED: AI_REPLY\n'
    origin = urlparse(c['backendUrl']).netloc
    valid &= all(urlparse(url).netloc == origin for _, url, _, _ in observed_http)
    creates = [(body, result) for method, url, body, result in observed_http
               if method == 'POST' and urlparse(url).path == '/v1/harness/conversations']
    submits = [(url, body, result) for method, url, body, result in observed_http
               if method == 'POST' and urlparse(url).path.endswith('/turns')]
    valid &= len(creates) == 1 and len(submits) == 1
    matched = False
    if submits:
        text = submits[0][1].get('text', '')
        valid &= isinstance(text, str) and text.startswith('Synthetic stand check ')
    if valid:
        _, conversation = creates[0]
        _, submitted, receipt = submits[0]
        for method, url, _, page in observed_http:
            if method != 'GET' or urlparse(url).path != '/v1/harness/conversations/' + conversation['id'] + '/turns':
                continue
            for turn in page.get('items', []):
                matched |= (turn.get('conversation_id') == conversation['id'] and
                            turn.get('client_turn_id') == submitted.get('client_turn_id') and
                            turn.get('operation_id') == receipt.get('id') and turn.get('text') == submitted.get('text') and
                            turn.get('state') == 'ANSWERED' and turn.get('admission') == 'GENERAL' and
                            isinstance(turn.get('answer'), str) and bool(turn['answer'].strip()))
    valid &= matched and bool(processes)
    # No responses, request bodies, URLs, credentials or command diagnostics leave memory.
    print('MEASURED: AI_REPLY' if valid else 'RED: LIVE_MEASUREMENT_FAILED')
    return 0 if valid else 1
