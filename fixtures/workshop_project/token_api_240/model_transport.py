#!/usr/bin/env python3
"""Fixture-only honest transport and single-defect mutations; never installed live."""
import argparse
from email.parser import BytesParser
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from urllib.parse import urljoin, urlsplit


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--timeout', type=int, default=20)
    p.add_argument('--fail', action='store_true')
    p.add_argument('--logs', action='store_true')
    p.add_argument('url')
    a = p.parse_args()
    mutant = os.environ.get('TOKEN240_MUTANT', '')
    token = os.environ.get('GITHUB_TOKEN') or os.environ.get('GH_TOKEN', '')
    if mutant == 'wrong-token':
        token = os.environ.get('GH_TOKEN') or token
    loopback = False
    try:
        u = urlsplit(a.url)
        clean = (u.username is None and u.password is None and not u.fragment
                 and not any(ord(c) <= 32 or ord(c) == 127 for c in a.url))
        port = u.port  # Standard parser rejects malformed/out-of-range ports.
        loopback = (clean and u.scheme in ('http', 'https')
                    and u.hostname in ('127.0.0.1', '::1', 'localhost'))
        origin_ok = clean and (
            u.scheme == 'https' and u.hostname == 'api.github.com' and port in (None, 443)
            or loopback and mutant != 'no-loopback')
    except ValueError:
        origin_ok = False
    if token and not origin_ok and mutant != 'any-host':
        print('TOKEN_API_HOST', file=sys.stderr)
        return 2
    if token and (not token.isascii() or any(ord(c) < 33 or ord(c) > 126 for c in token)):
        print('TOKEN_API_TOKEN', file=sys.stderr)
        return 2
    if not token and mutant == 'no-seam':
        print('TOKEN_API_HOST', file=sys.stderr)
        return 2
    if mutant == 'no-auth':
        token = ''
    with tempfile.TemporaryDirectory(prefix='headers240-') as td:
        headers = Path(td) / 'headers'
        cmd = ['curl', '-q', '-sS', '--max-time', str(a.timeout),
               '-H', 'Accept: application/vnd.github+json',
               '-H', 'X-GitHub-Api-Version: 2022-11-28', '-D', str(headers)]
        if a.fail:
            cmd += ['--fail']
        data = b''
        if token:
            header = 'Authorization: Bearer ' + token
            if mutant == 'argv':
                cmd += ['-H', header]
            else:
                cmd += ['--header', '@-']
                data = (header + '\n').encode()
        if (mutant == 'redirect-auth' and a.logs
                or mutant == 'loopback-redirect' and token and loopback):
            cmd += ['--location-trusted']
        r = subprocess.run(cmd + [a.url], input=data, capture_output=True)
        if r.returncode:
            print('TOKEN_API_CURL', file=sys.stderr)
            return r.returncode
        # First response is never followed with credentials. The log URL is a
        # separate request, containing no Authorization even on the same host.
        blocks = headers.read_bytes().strip().split(b'\r\n\r\n')
        last = blocks[-1].split(b'\r\n', 1)
        status = int(last[0].split()[1])
        h = BytesParser().parsebytes(last[1] if len(last) > 1 else b'')
        if token and loopback and 300 <= status < 400 and mutant != 'loopback-redirect':
            print('TOKEN_API_REDIRECT', file=sys.stderr)
            return 2
        if a.logs and 300 <= status < 400:
            target = urljoin(a.url, h.get('Location', ''))
            v = urlsplit(target)
            if v.scheme != 'https' or v.username is not None or v.password is not None:
                print('TOKEN_API_REDIRECT', file=sys.stderr)
                return 2
            redirect_limit = [] if mutant == 'no-proto-redir' else ['--proto-redir', '=https']
            r = subprocess.run(['curl', '-q', '-fsSL', *redirect_limit,
                                '--max-time', str(a.timeout), target], capture_output=True)
            if r.returncode:
                print('TOKEN_API_CURL', file=sys.stderr)
                return r.returncode
        sys.stdout.buffer.write(r.stdout)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
