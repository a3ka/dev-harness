#!/usr/bin/env python3
"""240: real public CLIs, /proc observer + real curl + local TLS wire witness."""
import argparse
import ast
import hashlib
import http.server
import importlib.util
import io
import json
import os
from pathlib import Path
import re
import secrets
import shutil
import socketserver
import ssl
import subprocess
import sys
import tarfile
import tempfile
import threading
import time
from urllib.parse import urlsplit

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BASE = '3b86400f232c57892f9be537f1aef5d93ff28566'
TRANSPORT = 'scripts/github_api_240.py'
# Each omitted migration is observed independently through its own real CLI.
SITES = ('gate', 'writer', 'diag', 'logs', 'klass', 'compare', 'arch', 'preflight')
DIRECT = ('transport', 'gh-fallback', 'primary-token', 'origin-equivalent',
          'foreign-host', 'http-origin', 'userinfo', 'host-suffix', 'foreign-port',
          'token-newline', 'token-punctuation', 'tokenless-seam', 'redirect', 'redirect-same',
          'redirect-http', 'redirect-chain-https', 'redirect-chain-http',
          'loopback', 'loopback-https', 'loopback-localhost', 'loopback-ipv6',
          'loopback-redirect', 'loopback-redirect-plain',
          'http-error', 'http-body')
SEAMS = ('klass-seam', 'klass-github-api-seam', 'preflight-seam', 'future-refs', 'diag-dotenv',
         'klass-loopback', 'klass-github-api-loopback', 'preflight-loopback')
CASES = (*SITES, *DIRECT, *SEAMS)
LINKS = {**{'legacy-' + s: (s,) for s in SITES},
         'argv': ('transport',), 'no-auth': ('transport',),
         'any-host': ('foreign-host', 'http-origin', 'userinfo', 'host-suffix', 'foreign-port'),
         'wrong-token': ('primary-token',), 'no-seam': ('tokenless-seam',),
         'redirect-auth': ('redirect',),
         'no-loopback': ('loopback', 'loopback-https', 'loopback-localhost', 'loopback-ipv6',
                         'klass-loopback', 'klass-github-api-loopback', 'preflight-loopback'),
         'loopback-redirect': ('loopback-redirect', 'loopback-redirect-plain'),
         'no-proto-redir': ('redirect-chain-http',),
         'proof-output': ('klass-loopback', 'klass-github-api-loopback')}
NEIGHBORS = {'argv': ('tokenless-seam',), 'no-auth': ('tokenless-seam',),
             'any-host': ('transport', 'origin-equivalent'),
             'wrong-token': ('gh-fallback',), 'no-seam': ('transport',),
             'redirect-auth': ('transport',),
             'no-loopback': ('transport', 'tokenless-seam'),
             'loopback-redirect': ('loopback', 'preflight-loopback'),
             'no-proto-redir': ('redirect-chain-https',),
             'proof-output': ('preflight-loopback',)}


def run(cmd, cwd=None, env=None, check=True):
    p = subprocess.run([str(x) for x in cmd], cwd=cwd, env=env, capture_output=True, timeout=40)
    if check and p.returncode:
        raise RuntimeError('COMMAND_FAILED ' + str(cmd[:3]) + ': ' + p.stderr.decode(errors='replace')[:500])
    return p


def git(root, *args):
    return run(['git', '-C', root, *args]).stdout.decode().strip()


def put(root, path, text):
    dest = root / path
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(text)
    return dest


def commit(root, message):
    git(root, 'add', '-A')
    git(root, '-c', 'user.name=Fixture', '-c', 'user.email=fixture@local',
        '-c', 'commit.gpgsign=false', 'commit', '-qm', message)
    return git(root, 'rev-parse', 'HEAD')


def init(root):
    root.mkdir(parents=True, exist_ok=True)
    git(root, 'init', '-q', '-b', 'main')
    git(root, 'config', 'core.hooksPath', '/dev/null')


def replace(text, old, new, count=1):
    if text.count(old) != count:
        raise RuntimeError('MODEL_ANCHOR_CHANGED ' + old[:65])
    return text.replace(old, new)


def migrate(tools, mutant):
    # Model-only transformations, exact anchors in pinned source; production is
    # NEVER patched by --repo. Kept dead arrays are removed as part of migration.
    p = tools / 'scripts/check_ci_gate.sh'
    text = p.read_text()
    for site, start, end in (('writer', '  auth=()\n', '  total='),
                             ('gate', '\nauth=()\n', 'total=')):
        i = text.index(start)
        j = text.index(end, i)
        if mutant != 'legacy-' + site:
            block = text[i:j]
            c = block.index('if ! body=')
            block = block[c:]
            block = block.replace('curl -fsS -m 20', 'python3 "$SELF_DIR/github_api_240.py" --fail --timeout 20')
            block = block.replace("-H 'Accept: application/vnd.github+json'", '')
            block = block.replace("-H 'X-GitHub-Api-Version: 2022-11-28'", '')
            block = block.replace('"${auth[@]}"', '')
            text = text[:i] + block + text[j:]
    p.write_text(text)
    p = tools / 'scripts/ci_diag.sh'
    text = p.read_text()
    if mutant != 'legacy-diag':
        i, j = text.index('api() {'), text.index('\n\n# Запушен ли:')
        text = text[:i] + 'api() { GITHUB_TOKEN="$TOKEN" python3 "$SELF_DIR/github_api_240.py" --fail --timeout 25 "$@"; }' + text[j:]
    if mutant != 'legacy-logs':
        old = 'curl -fsSL -m 40 -H "Authorization: Bearer $TOKEN" -H \'Accept: application/vnd.github+json\''
        text = replace(text, old, 'GITHUB_TOKEN="$TOKEN" python3 "$SELF_DIR/github_api_240.py" --fail --logs --timeout 40')
    p.write_text(text)
    p = tools / 'scripts/ci_klass.sh'
    text = p.read_text()
    if mutant != 'legacy-klass':
        text = replace(text, 'exec python3 - "$@"', 'exec python3 - "$(dirname "${BASH_SOURCE[0]}")/github_api_240.py" "$@"')
        text = replace(text, 'import hashlib, json, os, re, subprocess, sys',
                       'import hashlib, json, os, re, subprocess, sys\ntransport = sys.argv.pop(1)')
        i = text.index("    cmd = ['curl'")
        j = text.index('    cmd.append(', i)
        text = text[:i] + "    cmd = [sys.executable, transport, '--fail', '--timeout', '20']\n" + text[j:]
        # A successful request alone must not replace the frozen dokaz output.
        if mutant == 'proof-output':
            text = replace(text, "print('dokaz %s' % why)", "print('dokaz')")
    p.write_text(text)
    p = tools / 'scripts/done_contract.sh'
    text = p.read_text()
    for site, var in (('arch', '_a187'), ('compare', '_cmp')):
        if mutant != 'legacy-' + site:
            # Removing the only two credential-bearing argument producers is
            # separate from replacing their invocation.
            text = re.sub(r'^\s*' + re.escape(var) + r'_args=\(.*\)\n', '\n', text, flags=re.M)
            text = re.sub(r'^\s*\[ -n "\$' + re.escape(var) + r'_tok" \] && .*\n', '\n', text, flags=re.M)
            text = replace(text, 'curl "${' + var + '_args[@]}"',
                           'python3 "$SELF_DIR/github_api_240.py" --timeout 30')
    p.write_text(text)
    p = tools / 'scripts/gitw_preflight_071.sh'
    text = p.read_text()
    if mutant != 'legacy-preflight':
        i = text.index('    gh_args=')
        j = text.index('    if ! body=', i)
        text = text[:i] + text[j:]
        text = replace(text, 'curl -fsS -m 20 \\\n          "${gh_args[@]}"', 'python3 "$SELF_DIR/github_api_240.py" --fail --timeout 20')
    p.write_text(text)
    shutil.copyfile(HERE / 'model_transport.py', tools / TRANSPORT)


# This observer never fabricates a response: it snapshots its own and the real
# curl child's /proc cmdline, reports to an external in-memory witness, and lets
# curl perform TLS/HTTP. Only DNS/TLS trust routing is controlled by the fixture.
OBSERVER = '''#!/usr/bin/env python3
import json, os, pathlib, socket, subprocess, sys, time
s = socket.socket(socket.AF_UNIX, socket.SOCK_DGRAM)
s.connect('\\0' + os.environ['TOKEN240_SOCKET'])
def record(pid):
    try:
        raw = pathlib.Path('/proc/%d/cmdline' % pid).read_bytes()
    except FileNotFoundError:
        return False
    if not raw:
        return False
    s.send(json.dumps({'pid': pid, 'argv': raw.decode(errors='replace').split('\\x00')[:-1]}).encode())
    return True
record(os.getpid())
port = os.environ['TOKEN240_PORT']
cmd = [os.environ['TOKEN240_CURL']] + sys.argv[1:] + ['--noproxy', '*', '--cacert', os.environ['TOKEN240_CA']]
for host in ('api.github.com', 'logs.fixture.invalid', 'foreign.fixture.invalid', 'api.github.com.evil'):
    for protoport in (443, 444, 80):
        cmd += ['--connect-to', '%s:%d:127.0.0.1:%s' % (host, protoport, port)]
cmd += ['--connect-to', '[::1]:%s:127.0.0.1:%s' % (os.environ['TOKEN240_PLAIN_PORT'], os.environ['TOKEN240_PLAIN_PORT'])]
p = subprocess.Popen(cmd)
for _ in range(1000):
    try:
        raw = pathlib.Path('/proc/%d/cmdline' % p.pid).read_bytes()
        if raw.split(b'\\x00')[0].endswith(b'curl') and record(p.pid):
            break
    except FileNotFoundError:
        pass
    if p.poll() is not None:
        break
    time.sleep(.001)
else:
    sys.exit(125)
sys.exit(p.wait())
'''


class Witness:
    def __init__(self, base):
        self.requests, self.argv = [], []
        self.reply = lambda path: (200, {}, b'{}')
        key, cert = base / 'key.pem', base / 'cert.pem'
        run(['openssl', 'req', '-x509', '-newkey', 'rsa:2048', '-nodes', '-days', '1',
             '-keyout', key, '-out', cert, '-subj', '/CN=api.github.com',
             '-addext', 'subjectAltName=DNS:api.github.com,DNS:logs.fixture.invalid,DNS:foreign.fixture.invalid,DNS:api.github.com.evil,IP:127.0.0.1'])
        outer = self

        class Handler(http.server.BaseHTTPRequestHandler):
            def do_GET(self):
                outer.requests.append((self.headers.get('Host'), self.path, self.headers.get_all('Authorization') or []))
                status, headers, body = outer.reply(self.path)
                # Give /proc observer a deterministic window before completion.
                time.sleep(.04)
                self.send_response(status)
                for k, v in headers.items():
                    self.send_header(k, v)
                self.end_headers()
                self.wfile.write(body)

            def log_message(self, *_):
                return

        self.server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), Handler)
        ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
        ctx.load_cert_chain(cert, key)
        self.server.socket = ctx.wrap_socket(self.server.socket, server_side=True)
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()
        self.plain = http.server.ThreadingHTTPServer(('127.0.0.1', 0), Handler)
        self.plain_thread = threading.Thread(target=self.plain.serve_forever, daemon=True)
        self.plain_thread.start()
        # Unix paths have a 108-byte OS limit; abstract namespace needs no file.
        address = '\0token240-' + secrets.token_hex(12)

        class Snapshot(socketserver.BaseRequestHandler):
            def handle(self):
                outer.argv.append(json.loads(self.request[0]))

        self.snap = socketserver.ThreadingUnixDatagramServer(address, Snapshot)
        self.snap_thread = threading.Thread(target=self.snap.serve_forever, daemon=True)
        self.snap_thread.start()
        bindir = base / 'bin'
        bindir.mkdir()
        shim = put(bindir, 'curl', OBSERVER)
        shim.chmod(0o755)
        self.env = dict(TOKEN240_SOCKET=address[1:], TOKEN240_PORT=str(self.server.server_port),
                        TOKEN240_PLAIN_PORT=str(self.plain.server_port),
                        TOKEN240_CURL=shutil.which('curl'), TOKEN240_CA=str(cert),
                        PATH=str(bindir) + os.pathsep + os.environ['PATH'])

    def close(self):
        self.server.shutdown()
        self.server.server_close()
        self.plain.shutdown()
        self.plain.server_close()
        self.snap.shutdown()
        self.snap.server_close()

    def reset(self):
        self.requests.clear()
        self.argv.clear()


def prepare_tools(base, model, candidate, mutant):
    tools = base / 'tools'
    tools.mkdir()
    archive = run(['git', '-C', ROOT, 'archive', BASE]).stdout
    with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
        tar.extractall(tools, filter='data')
    # --repo uses current production, never a fixture model or a helper fallback.
    if not model:
        for path in ('scripts', 'config', 'ops/server/validators.tsv'):
            source, dest = candidate / path, tools / path
            if source.is_dir():
                shutil.rmtree(dest)
                shutil.copytree(source, dest)
            else:
                shutil.copyfile(source, dest)
    else:
        migrate(tools, mutant)
    init(tools)
    git(tools, 'add', 'config/done_forms.json', 'config/done_forms.schema.json', 'ops/server/validators.tsv')
    git(tools, '-c', 'user.name=Fixture', '-c', 'user.email=fixture@local', 'commit', '-qm', 'pinned forms')
    return tools


def simple_world(base):
    root = base / 'world'
    init(root)
    put(root, 'code.txt', secrets.token_hex(8) + '\n')
    put(root, 'registry/ci-steps.tsv', 'uchet\tHANDOFF.md\n')
    put(root, 'harness/policy', 'mandatory=toy\nciApp=github-actions\n')
    put(root, 'harness/checks/toy.cmd', 'true\n')
    sha = commit(root, 'baseline')
    git(root, 'remote', 'add', 'origin', 'https://github.com/toy/subject.git')
    git(root, 'update-ref', 'refs/remotes/origin/main', sha)
    return root, sha


def case_run(case, base, tools, builder, w, mutant):
    base.mkdir()
    w.reset()
    # Oracle inputs live in parent memory before the subject. Every token is a
    # fresh synthetic value; no ambient token or real endpoint is used.
    token, other = 'ghp_' + secrets.token_hex(20), 'gho_' + secrets.token_hex(20)
    env = dict(os.environ, **w.env, GITHUB_TOKEN=token, GH_TOKEN='', TOKEN240_MUTANT=mutant or '',
               CURL_HOME=str(base))
    cmd, expected_rc, reason, expected_auth = None, 0, None, [token]
    root, sha = simple_world(base)
    check = {'total_count': 1, 'check_runs': [{'id': 42, 'name': 'toy', 'status': 'completed',
             'conclusion': 'success', 'head_sha': sha, 'app': {'slug': 'github-actions'},
             'wfsha': hashlib.sha256(b'true\n').hexdigest()}]}
    responses = {}
    target_path = '/probe'
    effects = None
    if case in ('gate', 'writer', 'diag', 'logs', 'diag-dotenv'):
        target_path = '/check-runs?'
        if case in ('diag', 'logs', 'diag-dotenv'):
            (root / 'scripts').mkdir()
            for name in ('ci_diag.sh', 'github_api_240.py'):
                source = tools / 'scripts' / name
                if source.exists():
                    shutil.copyfile(source, root / 'scripts' / name)
            cmd = ['bash', root / 'scripts/ci_diag.sh', sha]
            if case == 'diag-dotenv':
                env['GITHUB_TOKEN'] = ''
                put(root, '.env', 'GITHUB_TOKEN=' + token + '\n')
            if case == 'logs':
                check['check_runs'][0]['conclusion'] = 'failure'
                responses['/actions/jobs/42/logs'] = (200, {}, b'ERROR fixture log reached\n')
                responses['/actions/jobs/42'] = (200, {}, b'{"steps":[]}')
                expected_rc = 1
                target_path = '/logs'
                expected_auth = [token, token, token]
        else:
            cmd = ['bash', tools / 'scripts/check_ci_gate.sh', root, sha]
            if case == 'writer':
                cmd += ['--check-row', 'a' * 64, 'toy']
                row = ('check\t' + 'a' * 64 + '\ttoy\tok\t42\t' + check['check_runs'][0]['wfsha']
                       + '\t' + git(root, 'rev-parse', sha + '^{tree}') + '\n').encode()
                journal = root / 'registry/candidates.tsv'
                effects = lambda: journal.is_file() and journal.read_bytes() == row
        responses['/check-runs?'] = (200, {}, json.dumps(check).encode())
    elif case in ('klass', 'klass-seam', 'klass-github-api-seam',
                  'klass-loopback', 'klass-github-api-loopback'):
        h = run(['bash', tools / 'scripts/ci_klass.sh', 'hash', sha], cwd=root).stdout.decode().strip()
        body = {'artifacts': [{'name': 'tyazhelyj-' + h, 'expired': False,
                'workflow_run': {'repository_id': 1, 'head_repository_id': 1, 'head_sha': sha}}]}
        responses['/actions/artifacts?'] = (200, {}, json.dumps(body).encode())
        target_path = '/actions/artifacts?'
        cmd = ['bash', tools / 'scripts/ci_klass.sh', 'dokaz', sha]
        if case != 'klass':
            if case in ('klass-seam', 'klass-github-api-seam'):
                env['GITHUB_TOKEN'] = ''
                expected_auth = [None]
            effects = lambda: result.stdout == ('dokaz ' + sha + '\n').encode()
            if case in ('klass-seam', 'klass-loopback'):
                env['CI_KLASS_API'] = 'http://127.0.0.1:%d/repos/toy/subject' % w.plain.server_port
            else:
                env.update(GITHUB_REPOSITORY='toy/subject', GITHUB_API_URL='http://127.0.0.1:%d' % w.plain.server_port)
    elif case in ('preflight', 'preflight-seam', 'preflight-loopback', 'future-refs'):
        remote = base / 'origin.git'
        git(root, 'init', '--bare', '-q', remote)
        git(root, 'push', '-q', str(remote), 'main')
        git(root, 'checkout', '-qb', 'wip/240/fixture')
        put(root, 'HANDOFF.md', 'fixture\n')
        tip = commit(root, 'accounting')
        git(root, 'checkout', '-q', 'main')
        git(root, '-c', 'user.name=Fixture', '-c', 'user.email=fixture@local',
            'merge', '--no-ff', '-qm', 'land: wip/240/fixture', tip)
        responses['/actions/runs?'] = (200, {}, b'{"workflow_runs":[{"event":"pull_request","conclusion":"success"}]}')
        target_path = '/actions/runs?'
        cmd = ['bash', tools / 'scripts/gitw_preflight_071.sh', str(remote), 'main']
        if case != 'preflight':
            if case != 'preflight-loopback':
                env['GITHUB_TOKEN'] = ''
                expected_auth = [None]
            env['GITW_PREFLIGHT_071_API'] = 'http://127.0.0.1:%d/repos/toy/subject' % w.plain.server_port
        if case == 'future-refs':
            git(root, 'tag', 'frozen/contracts/240/99')
            git(root, 'tag', 'frozen/contracts/995/99')
            git(root, 'push', '-q', str(remote), '--tags')
    elif case in ('compare', 'arch'):
        label, kind = ('b-vneshnij-produkt-vlit', 'station') if case == 'compare' else ('g-arch-tochno-imja', 'back')
        root, contract, facts = builder.build(base, label, kind)
        env.update(HARNESS_PROJECT_LAYER_ROOT=str(root), HARNESS_WORKFLOW_ROOT=str(root))
        if case == 'compare':
            responses['/compare/'] = (200, {}, facts['compare_file'].read_bytes())
        if case == 'arch':
            responses['/check-runs?'] = (200, {}, facts['checkrun_file'].read_bytes())
        target_path = '/compare/' if case == 'compare' else '/check-runs?'
        cmd = ['bash', tools / 'scripts/done_contract.sh', contract, 'fixture TOKEN-API', root]
        effects = lambda: bool(git(root, 'tag', '-l', 'done/contracts/777/1'))
    else:
        cmd = [sys.executable, tools / TRANSPORT, '--fail', 'https://api.github.com/probe']
        responses['/probe'] = (200, {}, b'{"fixture":240}')
        if case == 'gh-fallback':
            env.update(GITHUB_TOKEN='', GH_TOKEN=token)
        elif case == 'primary-token':
            env['GH_TOKEN'] = other
        elif case == 'origin-equivalent':
            cmd[-1] = 'https://API.GITHUB.COM:443/probe'
        elif case in ('foreign-host', 'http-origin', 'userinfo', 'host-suffix', 'foreign-port'):
            cmd[-1] = {'foreign-host': 'https://foreign.fixture.invalid/probe',
                       'http-origin': 'http://api.github.com/probe',
                       'userinfo': 'https://someone@api.github.com/probe',
                       'host-suffix': 'https://api.github.com.evil/probe',
                       'foreign-port': 'https://api.github.com:444/probe'}[case]
            expected_rc, reason, expected_auth = 2, 'TOKEN_API_HOST', []
        elif case == 'token-newline':
            env['GITHUB_TOKEN'] = token + '\nX-Injected: yes'
            expected_rc, reason, expected_auth = 2, 'TOKEN_API_TOKEN', []
        elif case == 'token-punctuation':
            token += '\"\\:;=$'
            env['GITHUB_TOKEN'] = token
            expected_auth = [token]
        elif case == 'tokenless-seam':
            env['GITHUB_TOKEN'] = ''
            cmd[-1] = 'http://127.0.0.1:%d/probe' % w.plain.server_port
            expected_auth = [None]
        elif case in ('redirect', 'redirect-same', 'redirect-http'):
            cmd.insert(2, '--logs')
            host = 'api.github.com' if case == 'redirect-same' else 'logs.fixture.invalid'
            responses['/probe'] = (302, {'Location': ('http' if case == 'redirect-http' else 'https') + '://' + host + '/signed-log'}, b'')
            responses['/signed-log'] = (200, {}, b'ERROR signed log\n')
            if case != 'redirect-http':
                expected_auth = [token, None]
            else:
                expected_rc, reason = 2, 'TOKEN_API_REDIRECT'
        elif case in ('redirect-chain-https', 'redirect-chain-http'):
            cmd.insert(2, '--logs')
            responses['/probe'] = (302, {'Location': 'https://logs.fixture.invalid/signed-log'}, b'')
            final = ('https://logs.fixture.invalid/final-log' if case == 'redirect-chain-https'
                     else 'http://127.0.0.1:%d/final-log' % w.plain.server_port)
            responses['/signed-log'] = (302, {'Location': final}, b'')
            responses['/final-log'] = (200, {}, b'ERROR signed log\n')
            expected_auth = [token, None, None] if case == 'redirect-chain-https' else [token, None]
            if case == 'redirect-chain-http':
                expected_rc, reason = 1, 'TOKEN_API_CURL'
        elif case in ('loopback', 'loopback-https', 'loopback-localhost', 'loopback-ipv6',
                      'loopback-redirect', 'loopback-redirect-plain'):
            host = {'loopback-localhost': 'localhost', 'loopback-ipv6': '[::1]'}.get(case, '127.0.0.1')
            scheme, port = ('https', w.server.server_port) if case == 'loopback-https' else ('http', w.plain.server_port)
            cmd[-1] = '%s://%s:%d/probe' % (scheme, host, port)
            if case in ('loopback-redirect', 'loopback-redirect-plain'):
                if case == 'loopback-redirect':
                    cmd.insert(2, '--logs')
                responses['/probe'] = (302, {'Location': 'https://foreign.fixture.invalid/signed-log'}, b'')
                responses['/signed-log'] = (200, {}, b'ERROR signed log\n')
                expected_rc, reason = 2, 'TOKEN_API_REDIRECT'
        elif case in ('http-error', 'http-body'):
            responses['/probe'] = (500, {}, b'failure')
            if case == 'http-error':
                expected_rc, reason = 22, 'TOKEN_API_CURL'
            else:
                cmd.remove('--fail')
    def reply(path):
        for key in sorted(responses, key=len, reverse=True):
            if key in path:
                return responses[key]
        return 404, {}, b'{"message":"unexpected fixture request"}'
    w.reply = reply
    if cmd[0] == sys.executable and not (tools / TRANSPORT).exists():
        return ['TRANSPORT_MISSING'], 2
    result = run(cmd, cwd=root, env=env, check=False)
    time.sleep(.02)
    errors = []
    if result.returncode != expected_rc:
        errors.append('RC')
    if reason and reason.encode() not in result.stderr:
        errors.append('REASON')
    if expected_auth == [] and w.argv:
        errors.append('POLICY_EXEC')
    if case in DIRECT:
        expected_body = (b'ERROR signed log\n' if case in ('redirect', 'redirect-same', 'redirect-chain-https') else
                         b'failure' if case == 'http-body' else
                         b'{"fixture":240}' if expected_rc == 0 else b'')
        # Closed output alphabet: no encoded/escaped credential echo can hide
        # behind a substring-only secret test.
        if result.stdout != expected_body:
            errors.append('BODY')
        if result.stderr != ((reason + '\n').encode() if reason else b''):
            errors.append('STDERR_ALPHABET')
    # Independent wire expectation: disabling Authorization cannot satisfy it.
    actual = [r[2] for r in w.requests]
    wanted = [[] if t is None else ['Bearer ' + t] for t in expected_auth]
    if actual != wanted:
        errors.append('WIRE_AUTH')
    if expected_auth and not any(target_path in r[1] for r in w.requests):
        errors.append('ROUTE_NOT_REACHED')
    if w.requests and (not w.argv or not any(Path(s['argv'][0]).name == 'curl' for s in w.argv)):
        errors.append('PROC_WITNESS_MISSING')
    secret_values = (token, other)
    if any(t in arg for s in w.argv for arg in s['argv'] for t in secret_values):
        errors.append('ARGV_LEAK')
    if any(t.encode() in result.stdout + result.stderr for t in secret_values):
        errors.append('OUTPUT_LEAK')
    if effects and result.returncode == expected_rc and not effects():
        errors.append('EFFECT')
    if errors and not any(x in errors for x in ('ARGV_LEAK', 'OUTPUT_LEAK')):
        print('SUBJECT', case, 'rc=' + str(result.returncode), ','.join(errors))
    return errors, result.returncode


def main():
    p = argparse.ArgumentParser()
    modes = p.add_mutually_exclusive_group(required=True)
    modes.add_argument('--repo', type=Path)
    modes.add_argument('--model', action='store_true')
    modes.add_argument('--stabs', action='store_true')
    modes.add_argument('--catalog', action='store_true')
    modes.add_argument('--sintaksis', action='store_true')
    p.add_argument('--case', choices=CASES)
    a = p.parse_args()
    if a.catalog:
        print('КЛЕТКИ', len(CASES), 'МУТАЦИИ', len(LINKS), 'СВЯЗИ', sum(map(len, LINKS.values())))
        return 0
    if a.sintaksis:
        for path in HERE.glob('*.py'):
            ast.parse(path.read_text())
        for path in HERE.glob('*.sh'):
            run(['bash', '-n', path])
            shellcheck = os.environ.get('VALIDATE_STD_SHELLCHECK') or shutil.which('shellcheck')
            if not shellcheck:
                raise RuntimeError('MISSING_SHELLCHECK')
            run([shellcheck, path])
        profile = ROOT / 'fixtures/parsing_hygiene_battery/profiles/token_api_240.sh'
        run(['bash', '-n', profile])
        run([shellcheck, '-s', 'bash', profile])
        return 0
    for binary in ('git', 'curl', 'jq', 'openssl', 'npm'):
        if not shutil.which(binary):
            raise RuntimeError('MISSING_TOOL ' + binary)
    # Remove ambient credentials/paths/identity before constructing any Git world.
    for key in list(os.environ):
        if key.startswith(('GIT_', 'GITHUB_', 'GH_', 'HARNESS_', 'CI_KLASS_', 'GITW_')):
            del os.environ[key]
    os.environ.update(GIT_CONFIG_GLOBAL='/dev/null', GIT_CONFIG_SYSTEM='/dev/null',
                      PYTHONDONTWRITEBYTECODE='1')
    scratch = ROOT / '.token240-scratch'
    scratch.mkdir(exist_ok=True)
    failures = 0
    try:
        with tempfile.TemporaryDirectory(dir=scratch) as td:
            base = Path(td)
            tools = prepare_tools(base, not bool(a.repo), a.repo.resolve() if a.repo else None, None)
            spec = importlib.util.spec_from_file_location('builder201', tools / 'fixtures/workshop_project/done_dver_soderzhatelnaja_201/dver_probe.py')
            builder = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(builder)
            witness = Witness(base)
            try:
                if a.stabs:
                    for n, (mutant, cases) in enumerate(LINKS.items()):
                        # Recreate the pinned model to avoid compound defects.
                        for name in ('check_ci_gate.sh', 'ci_diag.sh', 'ci_klass.sh', 'done_contract.sh', 'gitw_preflight_071.sh'):
                            data = run(['git', '-C', ROOT, 'show', BASE + ':scripts/' + name]).stdout
                            (tools / 'scripts' / name).write_bytes(data)
                        migrate(tools, mutant)
                        for i, case in enumerate(cases):
                            # Exact class, not arbitrary failure: eight callsites
                            # and argv mutant must die specifically on ARGV_LEAK.
                            errors, rc = case_run(case, base / ('m%d-%d' % (n, i)), tools, builder, witness, mutant)
                            required = ('ARGV_LEAK' if mutant.startswith('legacy-') or mutant == 'argv' else
                                        'POLICY_EXEC' if mutant == 'any-host' else
                                        'ROUTE_NOT_REACHED' if mutant == 'no-loopback' else
                                        'EFFECT' if mutant == 'proof-output' else 'WIRE_AUTH')
                            caught = required in errors
                            print('ПОЙМАН' if caught else 'ЖИВ', mutant, case, ','.join(errors), 'subject_rc=' + str(rc))
                            failures += not caught
                        neighbors = NEIGHBORS.get(mutant, ('transport',))
                        for i, case in enumerate(neighbors):
                            errors, _ = case_run(case, base / ('n%d-%d' % (n, i)), tools, builder, witness, mutant)
                            print('СОСЕД', mutant, case, 'зелён' if not errors else ','.join(errors))
                            failures += bool(errors)
                    print('МУТАЦИИ', len(LINKS), 'КРАСНЫХ', failures)
                else:
                    cases = (a.case,) if a.case else CASES
                    for i, case in enumerate(cases):
                        errors, rc = case_run(case, base / ('c%d' % i), tools, builder, witness, None)
                        print('КРАСНО' if errors else 'ЗЕЛЕНО', case, ','.join(errors) or 'наблюдено', 'subject_rc=' + str(rc))
                        failures += bool(errors)
                    print('КЛЕТКИ', len(cases), 'КРАСНЫХ', failures)
            finally:
                witness.close()
    finally:
        scratch.rmdir()
    return int(bool(failures))


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as exc:
        print('NOT_IMPLEMENTED:', exc, file=sys.stderr)
        raise SystemExit(2)
