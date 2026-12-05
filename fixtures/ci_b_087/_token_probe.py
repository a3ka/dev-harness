#!/usr/bin/env python3
"""087 И-3: public dokaz effect; synthetic token, never the session credential.

Canonical HTTPS uses the family's PATH-curl seam. Loopback and redirects use real
curl and HTTP servers: a double cannot establish where a redirect sends headers.
Expected authorization is literal case data, independent of the model predicate.
"""
import contextlib
import http.server
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import threading


# (base, authorized); URL grammar decisions are acceptance inputs, not a parser.
BASES = {
    'canonical': ('https://api.github.com/repos/toy/repo', True),
    'port443': ('https://api.github.com:443/repos/toy/repo', True),
    'case': ('HTTPS://API.GITHUB.COM/repos/toy/repo', True),
    'suffix': ('https://api.github.com.evil.example/repos/toy/repo', False),
    'http': ('http://api.github.com/repos/toy/repo', False),
    'port': ('https://api.github.com:444/repos/toy/repo', False),
    'userinfo': ('https://user@api.github.com/repos/toy/repo', False),
    'userinfo-host': ('https://api.github.com@evil.example/repos/toy/repo', False),
    'dot': ('https://api.github.com./repos/toy/repo', False),
    'idn': ('https://аpi.github.com/repos/toy/repo', False),  # Cyrillic а
    'punycode': ('https://xn--pi-6kc.github.com/repos/toy/repo', False),
    'empty-token': ('https://api.github.com/repos/toy/repo', False),
    'repository': ('https://api.github.com/repos/toy/repo', True),
    'api-url': ('http://api.github.com/repos/toy/repo', False),
    'origin': ('https://api.github.com/repos/toy/repo', True),
}


def fake_curl():
    # Match the existing transport (-H argv). No new secret-in-argv obligation:
    # production and the pre-v3 model already pass the header in argv, not -K.
    args = sys.argv[1:]
    headers = [args[i + 1] for i, a in enumerate(args[:-1])
               if a in ('-H', '--header')]
    Path(os.environ['T87_TOKEN_LOG']).write_text(json.dumps({
        'argv': args, 'headers': headers, 'url': args[-1]}))
    sys.stdout.write(os.environ['T87_TOKEN_BODY'])
    return 0


@contextlib.contextmanager
def server(body, redirect=None):
    seen = []

    class Handler(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            seen.append((self.path, self.headers.get_all('Authorization') or []))
            self.send_response(302 if redirect else 200)
            if redirect:
                self.send_header('Location', redirect)
            self.end_headers()
            self.wfile.write(body.encode())

        def log_message(self, *_):
            pass

    httpd = http.server.ThreadingHTTPServer(('127.0.0.1', 0), Handler)
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    try:
        yield 'http://127.0.0.1:%d' % httpd.server_port, seen
    finally:
        httpd.shutdown()
        thread.join()
        httpd.server_close()


def probe(script, repo, scenario, sha, body):
    token = 'synthetic-087-token-not-a-credential'
    expected_rc = 0
    expected_out = 'dokaz ' + sha
    if scenario == 'loopback-net':
        body, expected_rc, expected_out = '{"artifacts":[]}', 1, ''
    elif scenario in ('loopback-json', 'redirect'):
        body, expected_rc, expected_out = 'not-json', 2, ''
    elif scenario == 'loopback-api':
        expected_rc, expected_out = 2, ''

    env = dict(os.environ)
    for key in ('CI_KLASS_API', 'GITHUB_REPOSITORY', 'GITHUB_API_URL',
                'GITHUB_TOKEN', 'GIT_DIR', 'GIT_WORK_TREE'):
        env.pop(key, None)
    env['GITHUB_TOKEN'] = '' if scenario == 'empty-token' else token
    # Real curl must never use a station proxy/default curlrc in these local probes.
    env['NO_PROXY'] = env['no_proxy'] = '*'
    with tempfile.TemporaryDirectory(prefix='token087.', dir=os.environ.get('TMPDIR')) as tmp:
        log = Path(tmp) / 'curl.json'
        env['T87_TOKEN_LOG'], env['T87_TOKEN_BODY'] = str(log), body
        with contextlib.ExitStack() as stack:
            if scenario.startswith('loopback') or scenario == 'redirect':
                real_curl = shutil.which('curl')
                if not real_curl:
                    raise AssertionError('NOT_IMPLEMENTED: real curl absent')
                # Separate hostname on redirect, even though both listeners are local.
                target, target_seen = stack.enter_context(server(body))
                location = target.replace('127.0.0.1', 'localhost') + '/redirect-target'
                base, seen = stack.enter_context(server(
                    body, location if scenario == 'redirect' else None))
                if scenario == 'loopback-api':
                    # No listener at the released port: real curl transport failure.
                    import socket
                    with socket.socket() as sock:
                        sock.bind(('127.0.0.1', 0))
                        base = 'http://127.0.0.1:%d' % sock.getsockname()[1]
                env['CI_KLASS_API'] = base + '/repos/toy/repo'
                # Own PATH directory leaves the rest of the real tools reachable.
                Path(tmp, 'curl').symlink_to(real_curl)
                env['CURL_HOME'] = tmp
            else:
                base, authorized = BASES[scenario]
                Path(tmp, 'curl').write_text('#!/usr/bin/env bash\nexec python3 ' +
                    __file__.__repr__() + ' --curl "$@"\n')
                Path(tmp, 'curl').chmod(0o755)
                if scenario in ('repository', 'api-url'):
                    env['GITHUB_REPOSITORY'] = 'toy/repo'
                    env['GITHUB_API_URL'] = base.split('/repos/')[0]
                elif scenario != 'origin':
                    env['CI_KLASS_API'] = base
            env['PATH'] = tmp + os.pathsep + os.environ['PATH']
            result = subprocess.run(['bash', script, 'dokaz', sha], cwd=repo,
                                    env=env, capture_output=True, text=True, timeout=30)
            problems = []
            if (result.returncode, result.stdout.strip()) != (expected_rc, expected_out):
                problems.append('dokaz rc/output differs: rc=%s expected=%s' %
                                (result.returncode, expected_rc))
            if scenario.startswith('loopback') or scenario == 'redirect':
                if scenario != 'loopback-api':
                    if len(seen) != 1:
                        problems.append('expected exactly one initial HTTP request')
                    if any(headers for _, headers in seen):
                        problems.append('AUTHORIZATION_TO_OTHER_ORIGIN')
                    if target_seen:
                        problems.append('REDIRECT_FOLLOWED')
            else:
                if not log.exists():
                    problems.append('curl request not observed')
                else:
                    observed = json.loads(log.read_text())
                    auth = [h for h in observed['headers']
                            if h.partition(':')[0].lower() == 'authorization']
                    if auth != (['Authorization: Bearer ' + token] if authorized else []):
                        problems.append('AUTHORIZATION_BOUNDARY')
                    expected_url = base + '/actions/artifacts?name=tyazhelyj-'
                    if not observed['url'].startswith(expected_url):
                        problems.append('API_BASE_CHANGED')
                    if token in observed['url']:
                        problems.append('TOKEN_IN_URL')
            if token in result.stdout or token in result.stderr:
                problems.append('TOKEN_IN_OUTPUT')
            if problems:
                raise AssertionError('; '.join(problems))


def main():
    if sys.argv[1:2] == ['--curl']:
        del sys.argv[1]
        return fake_curl()
    if sys.argv[1:2] == ['--cases']:
        print(' '.join(BASES) + ' loopback-ok loopback-net loopback-json loopback-api redirect')
        return 0
    script, repo, scenario, sha = sys.argv[1:5]
    try:
        probe(script, repo, scenario, sha, sys.stdin.read())
    except (AssertionError, OSError, subprocess.SubprocessError) as exc:
        print('token:%s: %s' % (scenario, exc))
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
