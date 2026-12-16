#!/usr/bin/env python3
"""Настоящие subprocess/HTTP на loopback; ожидания в памяти до субъекта."""
import contextlib
import http.client
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import subprocess
import sys
import threading
import time
import uuid

HERE = Path(__file__).resolve().parent
SUBJECT = 'ops/server/stend/agent/model_proxy.py'
CASES = {
    'proxy-path': ('wire', 'path'),
    'proxy-body-binary': ('wire', 'binary'),
    'proxy-body-large': ('wire', 'large'),
    'proxy-body-empty': ('wire', 'empty'),
    'proxy-body-whitespace': ('wire', 'whitespace'),
    'proxy-authorization': ('wire', 'authorization'),
    'proxy-content-type': ('wire', 'content-type'),
    'proxy-hop-request': ('wire', 'hop-request'),
    'proxy-hop-response': ('wire', 'hop-response'),
    'proxy-logs-request': ('wire', 'logs-request'),
    'proxy-logs-response': ('wire', 'logs-response'),
    'proxy-logs-auth': ('wire', 'logs-auth'),
    'proxy-default-timeout': ('describe', None),
    'proxy-timeout': ('wire', 'timeout'),
}
for status in (200, 201, 400, 429, 500, 503):
    CASES['proxy-status-' + str(status)] = ('wire', status)
for status in (301, 302, 303, 307, 308):
    CASES['proxy-redirect-' + str(status)] = ('redirect', status)
for label, path in (('other', '/other'), ('prefix', '/api/v1/chat/completions'),
                    ('slash', '/chat/completions/'), ('query', '/chat/completions?x=1')):
    CASES['proxy-reject-' + label] = ('path', path)
for method in ('GET', 'PUT', 'DELETE', 'PATCH', 'HEAD', 'OPTIONS', 'TRACE', 'CONNECT', 'BREW'):
    CASES['proxy-method-' + method.lower()] = ('method', method)
for label, origin in (
        ('http', 'http://127.0.0.1:9'), ('path', 'https://eu.openrouter.ai/api/v1'),
        ('query', 'https://eu.openrouter.ai/?x=1'), ('fragment', 'https://eu.openrouter.ai/#x'),
        ('userinfo', 'https://SECRET@eu.openrouter.ai')):
    CASES['proxy-origin-' + label] = ('origin', origin)

# Каждый мутант отличается на своей ветви, а сосед исполняет того же мутанта.
STABS = {
    'proxy-lose-prefix': ('proxy-path', 'proxy-origin-path', 'UPSTREAM_PATH_CHANGED'),
    'proxy-double-prefix': ('proxy-path', 'proxy-origin-path', 'UPSTREAM_PATH_CHANGED'),
    'proxy-trim-body': ('proxy-body-whitespace', 'proxy-body-empty', 'REQUEST_BODY_CHANGED'),
    'proxy-recode-body': ('proxy-body-binary', 'proxy-body-empty', 'REQUEST_BODY_CHANGED'),
    'proxy-auth': ('proxy-authorization', 'proxy-origin-path', 'AUTHORIZATION_CHANGED'),
    'proxy-content-type': ('proxy-content-type', 'proxy-origin-path', 'CONTENT_TYPE_CHANGED'),
    'proxy-hop-request': ('proxy-hop-request', 'proxy-origin-path', 'REQUEST_HOP_FORWARDED'),
    'proxy-hop-response': ('proxy-hop-response', 'proxy-origin-path', 'RESPONSE_HOP_FORWARDED'),
    'proxy-follow-redirect': ('proxy-redirect-307', 'proxy-status-200', 'REDIRECT_FOLLOWED'),
    'proxy-log-request': ('proxy-logs-request', 'proxy-origin-path', 'PRIVATE_PROXY_LOG'),
    'proxy-log-response': ('proxy-logs-response', 'proxy-origin-path', 'PRIVATE_PROXY_LOG'),
    'proxy-log-auth': ('proxy-logs-auth', 'proxy-origin-path', 'PRIVATE_PROXY_LOG'),
    'proxy-any-path': ('proxy-reject-other', 'proxy-path', 'UNEXPECTED_UPSTREAM_CALL'),
    'proxy-any-method': ('proxy-method-get', 'proxy-path', 'UNEXPECTED_UPSTREAM_CALL'),
    'proxy-http-origin': ('proxy-origin-http', 'proxy-path', 'UNSAFE_ORIGIN_ACCEPTED'),
    'proxy-path-origin': ('proxy-origin-path', 'proxy-path', 'UNSAFE_ORIGIN_ACCEPTED'),
    'proxy-query-origin': ('proxy-origin-query', 'proxy-path', 'UNSAFE_ORIGIN_ACCEPTED'),
    'proxy-fragment-origin': ('proxy-origin-fragment', 'proxy-path', 'UNSAFE_ORIGIN_ACCEPTED'),
    'proxy-userinfo-origin': ('proxy-origin-userinfo', 'proxy-path', 'UNSAFE_ORIGIN_ACCEPTED'),
    'proxy-short-default': ('proxy-default-timeout', 'proxy-timeout', 'DEFAULT_TIMEOUT_TOO_SHORT'),
    'proxy-status': ('proxy-status-429', 'proxy-status-200', 'UPSTREAM_STATUS_CHANGED'),
    'proxy-response-body': ('proxy-status-500', 'proxy-origin-path', 'RESPONSE_BODY_CHANGED'),
}
STABS.update({
    'proxy-drop-large': ('proxy-body-large', 'proxy-body-empty', 'REQUEST_BODY_CHANGED'),
    'proxy-fill-empty': ('proxy-body-empty', 'proxy-body-binary', 'REQUEST_BODY_CHANGED'),
    'proxy-drop-auth': ('proxy-authorization', 'proxy-origin-path', 'AUTHORIZATION_CHANGED'),
    'proxy-ignore-timeout': ('proxy-timeout', 'proxy-status-200', 'UPSTREAM_STATUS_CHANGED'),
})
for case, (kind, variant) in CASES.items():
    if kind == 'redirect':
        STABS['proxy-follow-redirect:' + str(variant)] = (case, 'proxy-status-200', 'REDIRECT_FOLLOWED')
    elif kind == 'path':
        STABS['proxy-any-path:' + case] = (case, 'proxy-path', 'UNEXPECTED_UPSTREAM_CALL')
    elif kind == 'method':
        STABS['proxy-any-method:' + case] = (case, 'proxy-path', 'UNEXPECTED_UPSTREAM_CALL')
    elif kind == 'wire' and type(variant) is int:
        STABS['proxy-status-shift:' + str(variant)] = (case, 'proxy-origin-path', 'UPSTREAM_STATUS_CHANGED')


@contextlib.contextmanager
def running(path, folder, origin, extra=()):
    """Порт выбирает ОС; конечный startup deadline, сбор обоих логов после stop."""
    outpath, errpath = folder / 'stdout', folder / 'stderr'
    with outpath.open('wb') as out, errpath.open('wb') as err:
        process = subprocess.Popen([sys.executable, '-B', str(path), '--listen', '127.0.0.1:0',
                                    '--upstream-origin', origin, *extra], stdout=out, stderr=err)
        try:
            deadline = time.monotonic() + 5
            port = None
            while time.monotonic() < deadline and process.poll() is None:
                for line in outpath.read_text(errors='replace').splitlines():
                    if line.startswith('MODEL_PROXY: READY '):
                        port = int(line.removeprefix('MODEL_PROXY: READY '))
                if port is not None:
                    break
                time.sleep(.01)
            if port is None:
                raise RuntimeError('PROXY_START_FAILED')
            yield port
        finally:
            if process.poll() is None:
                process.terminate()
            try:
                process.wait(timeout=3)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait(timeout=3)


def check(path, name, folder):
    if not path.is_file():
        return ['PROXY_COMPONENT_MISSING']
    kind, variant = CASES[name]
    if kind in ('origin', 'describe'):
        marker = 'SECRET_' + uuid.uuid4().hex
        origin = variant.replace('SECRET', marker) if kind == 'origin' else 'https://eu.openrouter.ai'
        argv = [sys.executable, '-B', str(path), '--listen', '127.0.0.1:0', '--upstream-origin', origin]
        if kind == 'describe':
            argv += ['--describe']
        try:
            result = subprocess.run(argv, capture_output=True, timeout=2)
        except subprocess.TimeoutExpired:
            return ['UNSAFE_ORIGIN_ACCEPTED' if kind == 'origin' else 'PROXY_DESCRIBE_FAILED']
        if marker.encode() in result.stdout + result.stderr:
            return ['PRIVATE_PROXY_LOG']
        if kind == 'origin':
            return [] if (result.returncode != 0 and result.stdout == b'' and
                          result.stderr == b'MODEL_PROXY: UPSTREAM_ORIGIN_INVALID\n') else ['UNSAFE_ORIGIN_ACCEPTED']
        try:
            config = json.loads(result.stdout)
            value = config['timeoutSec']
            return [] if result.returncode == 0 and not result.stderr and type(value) in (int, float) and value >= 30 else ['DEFAULT_TIMEOUT_TOO_SHORT']
        except (ValueError, KeyError, TypeError):
            return ['PROXY_DESCRIBE_FAILED']

    request_marker = ('REQUEST_' + uuid.uuid4().hex).encode()
    response_marker = ('RESPONSE_' + uuid.uuid4().hex).encode()
    authorization = 'Bearer KEY_' + uuid.uuid4().hex
    body = b' \n' + request_marker + b' \t'
    if variant == 'binary':
        body = b'\xff\xfe\x00' + body
    elif variant == 'large':
        body = b'x' * (1024 * 1024 + 17) + body
    elif variant == 'empty':
        body = b''
    response_body = b' \n\xff\x00' + response_marker + b' \t'
    status = variant if kind in ('redirect', 'wire') and type(variant) is int else 200
    expected_status = 502 if kind == 'redirect' else 404 if kind == 'path' else 405 if kind == 'method' else 504 if variant == 'timeout' else status
    method = variant if kind == 'method' else 'POST'
    target = variant if kind == 'path' else '/chat/completions'
    content_type = 'application/octet-stream; fixture=' + uuid.uuid4().hex
    seen = []

    class Upstream(BaseHTTPRequestHandler):
        def log_message(self, *_):
            pass

        def dispatch(self):
            received = self.rfile.read(int(self.headers.get('Content-Length', 0)))
            seen.append((self.command, self.path, received, {key.lower(): value for key, value in self.headers.items()}))
            if variant == 'timeout':
                time.sleep(.3)
            selected_status = status if self.path != '/redirect-target' else 200
            self.send_response(selected_status)
            self.send_header('Location', '/redirect-target') if kind == 'redirect' else None
            self.send_header('Content-Type', 'application/octet-stream')
            self.send_header('Connection', 'X-Response-Hop, close')
            self.send_header('X-Response-Hop', 'private-hop')
            self.send_header('Content-Length', str(len(response_body)))
            self.end_headers()
            try:
                if self.command != 'HEAD':
                    self.wfile.write(response_body)
            except (BrokenPipeError, ConnectionResetError):
                pass
        do_POST = do_GET = do_PUT = do_DELETE = do_PATCH = do_HEAD = do_OPTIONS = do_TRACE = dispatch
        def __getattr__(self, name):
            if name.startswith('do_'):
                return self.dispatch
            raise AttributeError(name)

    server = ThreadingHTTPServer(('127.0.0.1', 0), Upstream)
    thread = threading.Thread(target=server.serve_forever, kwargs={'poll_interval': .01}, daemon=True)
    thread.start()
    errors = []
    try:
        extra = ['--test-http-upstream']
        if variant == 'timeout':
            extra += ['--timeout-sec', '.05']
        with running(path, folder, 'http://127.0.0.1:' + str(server.server_port), extra) as port:
            connection = http.client.HTTPConnection('127.0.0.1', port, timeout=5)
            try:
                connection.request(method, target, body, {'Authorization': authorization, 'Content-Type': content_type,
                                   'Connection': 'X-Private-Hop, keep-alive', 'X-Private-Hop': 'private-hop',
                                   'Keep-Alive': 'timeout=10', 'TE': 'trailers'})
                response = connection.getresponse()
                returned_body = response.read()
                returned_headers = {key.lower(): value for key, value in response.headers.items()}
                if response.status != expected_status:
                    errors.append('UPSTREAM_STATUS_CHANGED')
                if kind not in ('path', 'method', 'redirect') and variant != 'timeout':
                    if returned_body != response_body:
                        errors.append('RESPONSE_BODY_CHANGED')
                    if returned_headers.get('content-type') != 'application/octet-stream':
                        errors.append('RESPONSE_CONTENT_TYPE_CHANGED')
                if any(key in returned_headers for key in ('x-response-hop', 'connection', 'keep-alive', 'te', 'transfer-encoding')):
                    errors.append('RESPONSE_HOP_FORWARDED')
            finally:
                connection.close()
    except (OSError, ValueError, RuntimeError, http.client.HTTPException):
        errors.append('PROXY_EXECUTION_FAILED')
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=2)
    if kind in ('path', 'method'):
        if seen:
            errors.append('UNEXPECTED_UPSTREAM_CALL')
    else:
        if len(seen) != 1:
            errors.append('REDIRECT_FOLLOWED' if kind == 'redirect' and len(seen) > 1 else 'UPSTREAM_CALL_COUNT')
        if seen:
            actual_method, actual_path, actual_body, actual_headers = seen[0]
            if actual_method != 'POST' or actual_path != '/api/v1/chat/completions':
                errors.append('UPSTREAM_PATH_CHANGED')
            if actual_body != body:
                errors.append('REQUEST_BODY_CHANGED')
            if actual_headers.get('authorization') != authorization:
                errors.append('AUTHORIZATION_CHANGED')
            if actual_headers.get('content-type') != content_type:
                errors.append('CONTENT_TYPE_CHANGED')
            if any(key in actual_headers for key in ('connection', 'x-private-hop', 'keep-alive', 'te', 'transfer-encoding')):
                errors.append('REQUEST_HOP_FORWARDED')
    logs = b''.join(p.read_bytes() for p in (folder / 'stdout', folder / 'stderr') if p.exists())
    if any(secret in logs for secret in (request_marker, response_marker, authorization.encode(), authorization.split()[1].encode())):
        errors.append('PRIVATE_PROXY_LOG')
    return sorted(set(errors))
