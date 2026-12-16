#!/usr/bin/env python3
"""Рабочий контроль HTTP-шва B4; не production и не fallback стенда."""
import argparse
import http.client
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import math
import socket
import sys
from urllib.parse import urlsplit

DEFECT = None
HOP = {'connection', 'keep-alive', 'proxy-authenticate', 'proxy-authorization',
       'te', 'trailer', 'transfer-encoding', 'upgrade'}


def clean_headers(headers):
    blocked = HOP | {part.strip().lower() for part in headers.get('Connection', '').split(',')}
    return {key: value for key, value in headers.items()
            if key.lower() not in blocked | {'host', 'content-length'}}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--listen', default='127.0.0.1:0')
    parser.add_argument('--upstream-origin', required=True)
    parser.add_argument('--timeout-sec', type=float, default=29 if DEFECT == 'short-default' else 30)
    parser.add_argument('--test-http-upstream', action='store_true')
    parser.add_argument('--describe', action='store_true')
    args = parser.parse_args()
    if DEFECT == 'ignore-timeout':
        args.timeout_sec = 30
    try:
        origin = urlsplit(args.upstream_origin)
        origin.port
        valid = (origin.scheme == 'https' or (args.test_http_upstream and origin.scheme == 'http'
                 and origin.hostname == '127.0.0.1') or (DEFECT == 'http-origin' and origin.scheme == 'http'))
        valid &= bool(origin.hostname)
        valid &= (not origin.path or origin.path == '/' or DEFECT == 'path-origin')
        valid &= (not origin.query or DEFECT == 'query-origin')
        valid &= (not origin.fragment or DEFECT == 'fragment-origin')
        valid &= (not origin.username and not origin.password or DEFECT == 'userinfo-origin')
        host, port = args.listen.rsplit(':', 1)
        valid &= host == '127.0.0.1' and math.isfinite(args.timeout_sec) and args.timeout_sec > 0
        if not valid:
            raise ValueError()
        if args.describe:
            print(json.dumps({'timeoutSec': args.timeout_sec}))
            return 0
        port = int(port)
    except (ValueError, TypeError):
        print('MODEL_PROXY: UPSTREAM_ORIGIN_INVALID', file=sys.stderr)
        return 2

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *_):
            pass

        def reply(self, status, data=b'', headers=None):
            self.send_response(status)
            for key, value in (headers or {}).items():
                self.send_header(key, value)
            self.send_header('Content-Length', str(len(data)))
            self.end_headers()
            if self.command != 'HEAD':
                self.wfile.write(data)

        def dispatch(self):
            if self.path != '/chat/completions' and DEFECT != 'any-path':
                return self.reply(404)
            if self.command != 'POST' and DEFECT != 'any-method':
                return self.reply(405)
            data = self.rfile.read(int(self.headers.get('Content-Length', '0')))
            if DEFECT == 'drop-large' and len(data) > 1024 * 1024:
                data = data[:1024 * 1024]
            if DEFECT == 'fill-empty' and not data:
                data = b'changed'
            if DEFECT == 'trim-body':
                data = data.strip()
            if DEFECT == 'recode-body':
                data = data.decode('utf-8', errors='replace').encode()
            headers = dict(self.headers) if DEFECT == 'hop-request' else clean_headers(self.headers)
            if DEFECT == 'auth':
                headers['Authorization'] = 'Bearer substituted'
            if DEFECT == 'drop-auth':
                headers.pop('Authorization', None)
            if DEFECT == 'content-type':
                headers['Content-Type'] = 'text/plain'
            if DEFECT == 'log-request':
                print(repr(data), flush=True)
            if DEFECT == 'log-auth':
                print(self.headers.get('Authorization'), flush=True)
            connection_type = http.client.HTTPSConnection if origin.scheme == 'https' else http.client.HTTPConnection
            connection = connection_type(origin.hostname, origin.port, timeout=args.timeout_sec)
            try:
                path = '/chat/completions' if DEFECT == 'lose-prefix' else '/api/v1/chat/completions'
                if DEFECT == 'double-prefix':
                    path = '/api/v1/api/v1/chat/completions'
                connection.request(self.command, path, data, headers)
                response = connection.getresponse()
                body = response.read()
                if 300 <= response.status < 400:
                    if DEFECT == 'follow-redirect':
                        connection.close()
                        connection = connection_type(origin.hostname, origin.port, timeout=args.timeout_sec)
                        connection.request('GET', response.getheader('Location'))
                        response = connection.getresponse()
                        body = response.read()
                    else:
                        return self.reply(502)
                if DEFECT == 'log-response':
                    print(repr(body), flush=True)
                status = 200 if DEFECT == 'status' else response.status
                if DEFECT == 'status-shift':
                    status = response.status + 1
                if DEFECT == 'response-body':
                    body = body.strip()
                forwarded = dict(response.headers) if DEFECT == 'hop-response' else clean_headers(response.headers)
                self.reply(status, body, forwarded)
            except (TimeoutError, socket.timeout):
                self.reply(504)
            except (OSError, http.client.HTTPException):
                self.reply(502)
            finally:
                connection.close()

        do_POST = do_GET = do_PUT = do_DELETE = do_PATCH = do_HEAD = do_OPTIONS = do_TRACE = dispatch
        def __getattr__(self, name):
            if name.startswith('do_'):
                return self.dispatch
            raise AttributeError(name)


    server = ThreadingHTTPServer((host, port), Handler)
    print('MODEL_PROXY: READY ' + str(server.server_port), flush=True)
    server.serve_forever()


if __name__ == '__main__':
    raise SystemExit(main())
