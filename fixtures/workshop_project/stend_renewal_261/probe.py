#!/usr/bin/env python3
"""261 offline acceptance. Expectations stay in checker memory before the subject."""
import argparse
import ast
from copy import deepcopy
import base64
import hashlib
import hmac
import re
import contextlib
import importlib.util
import io
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
from unittest.mock import patch
from urllib.parse import quote, urlsplit
import uuid

import yaml
import jsonschema

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SUBJECT = 'ops/server/stend/agent/renewal.py'
RUNTIME = 'ops/server/stend/agent/renewal-runtime.cjs'
ADAPTER = 'ops/server/stend/adapter/stend_adapter.py'
AGENT = 'ops/server/stend/agent/stend_agent.py'
FLAGS = ('rolsuper', 'rolcreatedb', 'rolcreaterole', 'rolreplication', 'rolbypassrls', 'rolinherit')
# Malformed base Compose and failed materialization refuse without file effects.
COMPOSE_VALUES = {
    'compose-format-image-empty': ('image', ''),
    'compose-format-image-null': ('image', None),
    'compose-format-image-nonstring': ('image', 42),
    'compose-format-migration-empty': ('migration', ''),
    'compose-format-migration-null': ('migration', None),
    'compose-format-migration-nonstring': ('migration', []),
    'compose-format-command-nonstring-arg': ('command', ['node', None]),
}
COMPOSE_FORMAT = ('compose-format-no-effects', 'compose-format-missing-api',
                  'compose-format-missing-migration', 'compose-format-environment-list',
                  'compose-format-command-string', 'compose-format-command-not-node',
                  'compose-format-command-empty', *COMPOSE_VALUES)
COMPOSE_WRITE = ('compose-format-overlay-is-directory', 'compose-format-overlay-write-failure')
SECRET_MODES = {'public-secret': 0o644, 'secret-group-readable': 0o640,
                'secret-other-readable': 0o604}
# Schema end-anchor regression through prepare, with independently declared outcomes.
LINE_FIELDS = ('principalId', 'commandId', 'candidateDir', 'composeFile', 'secretFile')
LINE_CASES = {f'line-{field}-{variant}': (field, variant)
              for field in LINE_FIELDS
              for variant in ('lf-tail', 'cr-tail', 'lf-head', 'lf-middle', 'plain')}
PREPARE = ('prepare', 'equivalent-json', 'repeat-files', 'preserve-command', 'missing-secret',
           *SECRET_MODES, 'bad-json', 'duplicate-secret', 'unknown-secret', 'invalid-url',
           'role-injection', 'same-login', 'different-database', 'bad-principal', 'bad-command',
           'config-unknown', 'config-newline', 'compose-failure', *COMPOSE_FORMAT,
           *COMPOSE_WRITE, 'compose-values-valid', *LINE_CASES)
ROLE = ('role-create', 'role-create-encoded', 'role-repeat', 'role-extra-membership', 'role-no-login',
        *(f'role-{flag}' for flag in FLAGS), 'role-admin', 'role-inherit', 'role-no-set',
        'role-connect-failure', 'role-query-failure', 'api-secret-boundary')
# Each URL identity input is exercised independently at prepare, bootstrap and execve.
# The boolean is a literal contract oracle, not computed from subject URL parsing.
IDENTITY = {
    'same-raw': False,
    'same-encoded-authorizer': False, 'same-encoded-renewal': False,
    'different-encoded-authorizer': True, 'different-encoded-renewal': True,
    'same-password-encoded': False, 'different-password-encoded': True,
    'same-host-encoded': False, 'different-host-encoded': False,
    **{f'{side}-{kind}': False for side in ('renewal', 'authorizer')
       for kind in ('empty', 'nul', 'slash', 'double', 'uppercase', 'space', 'bad-percent')},
}
# Only decision/diagnostic mismatches and tightened raw-URL boundaries from the audit.
# Already-agreeing IDN/path/port-zero negatives are recorded in SDACHA, not duplicated.
URL_VARIANTS = {
    'scheme-postgresql': (True, lambda u: u.replace('postgres:', 'postgresql:')),
    'scheme-uppercase': (False, lambda u: u.replace('postgres:', 'POSTGRES:')),
    'password-percent': (True, lambda u: u.replace('@pg', '%25%40%3A@pg')),
    'password-unicode': (True, lambda u: u.replace('@pg', '%C3%A9@pg')),
    'password-bad-percent': (False, lambda u: u.replace('@pg', '%ZZ@pg')),
    'password-bad-utf8': (False, lambda u: u.replace('@pg', '%FF@pg')),
    'host-uppercase': (False, lambda u: u.replace('@pg', '@PG')),
    'host-userinfo': (False, lambda u: u.replace('@pg', '@other@pg')),
    'port-absent': (True, lambda u: u.replace(':5432/', '/')),
    'port-empty': (False, lambda u: u.replace(':5432/', ':/')),
    'port-zeros': (False, lambda u: u.replace(':5432/', ':05432/')),
    'port-range': (False, lambda u: u.replace(':5432/', ':65536/')),
    'port-text': (False, lambda u: u.replace(':5432/', ':abc/')),
    'query-empty': (False, lambda u: u + '?'),
    'fragment-empty': (False, lambda u: u + '#'),
    'space-leading': (False, lambda u: ' ' + u),
    'space-password': (False, lambda u: u.replace('@pg', ' @pg')),
    'nul-leading': (False, lambda u: '\0' + u),
    'tab-host': (False, lambda u: u.replace('@pg', '@p\tg')),
    'newline-host': (False, lambda u: u.replace('@pg', '@p\ng')),
    'cr-trailing': (False, lambda u: u + '\r'),
}
IDENTITY.update({f'url-{side}-{kind}': accepted
                 for side in ('renewal', 'authorizer')
                 for kind, (accepted, _) in URL_VARIANTS.items()
                 if not (side == 'renewal' and kind in ('password-bad-utf8', 'space-password', 'password-unicode'))})
IDENTITY_CASES = {f'identity-{seam}-{variant}': (seam, variant, accepted)
                  for seam in ('prepare', 'bootstrap', 'api')
                  for variant, accepted in IDENTITY.items()}
MEMBERSHIP = {
    'role-wrong-membership': 'brokeros_authorizer',
    'role-membership-case': 'BROKEROS_SERVICE_RENEWAL',
    'role-membership-space': 'brokeros_service_renewal ',
    'role-membership-nul': 'brokeros_service_renewal\0',
    'role-membership-encoded': 'brokeros_service_%72enewal',
}
LOG = ('tick-good', 'tick-mixed', 'tick-empty', 'tick-old', 'tick-failed', 'tick-substring',
       'tick-other-role', 'tick-numeric', 'tick-nonobject', 'observe-nonjson-constant',
       'observe-since-boundary', 'observe-empty-log')
CASES = (*PREPARE, *ROLE, *MEMBERSHIP, *IDENTITY_CASES, *LOG, 'bridge-enabled', 'bridge-disabled', 'bridge-agent-command',
         'bridge-missing-secret', 'bridge-agent-requires-secret', 'bridge-agent-with-secret',
         'bridge-agent-unread-profile', 'deploy-config-field', 'schema-canon')
# Each mutant is attached to an input on which its defect is observable, not all inputs.
# tuple = (source, old, new, distinguishing cell, honest neighbour, checker diagnosis)
STABS = {
    'missing-secret-wrong-reason': ('reference.py', "        if not p.is_file() or p.is_symlink() or p.stat().st_mode & 0o077:\n            raise Refusal('SECRET_FILE', 2)", "        if not p.is_file() or p.is_symlink() or p.stat().st_mode & 0o077:\n            raise Refusal('SECRET_FILE', 1)", 'missing-secret', 'prepare', 'RC_OR_OUTPUT'),
    'public-secret-accepted': ('reference.py', 'or p.stat().st_mode & 0o077', '', 'public-secret', 'prepare', 'RC_OR_OUTPUT'),
    'secret-not-validated': ('reference.py', '    validate_secret(secret)', '    pass', 'unknown-secret', 'prepare', 'RC_OR_OUTPUT'),
    'secret-in-compose': ('reference.py', "'user': f'{os.getuid()}:{os.getgid()}', 'volumes': mounts, 'secrets': [secret_mount]", "'environment': {'SERVICE_RENEWAL_DATABASE_URL': secret['renewalUrl']}, 'user': f'{os.getuid()}:{os.getgid()}', 'volumes': mounts, 'secrets': [secret_mount]", 'prepare', 'tick-good', 'SECRET_DISCLOSED'),
    'no-bootstrap-dependency': ('reference.py', "'depends_on': {'renewal-bootstrap': {'condition': 'service_completed_successfully'}}", "'depends_on': {}", 'prepare', 'tick-good', 'BOOTSTRAP_NOT_BEFORE_API'),
    'ignore-original-command': ('reference.py', "*original]", "'node', 'server/main.js']", 'preserve-command', 'prepare', 'COMMAND_CHANGED'),
    'rewrite-on-repeat': ('reference.py', 'if path.exists() and path.read_text() == data:', 'if False:', 'repeat-files', 'prepare', 'REPEAT_CHANGED_FILES'),
    'root-api': ('reference.py', "'user': f'{os.getuid()}:{os.getgid()}', 'volumes': mounts", "'user': '0:0', 'volumes': mounts", 'prepare', 'tick-good', 'SECRET_UID_UNREADABLE'),
    'role-superuser': ('renewal-runtime.cjs', 'LOGIN NOSUPERUSER', 'LOGIN SUPERUSER', 'role-create', 'role-repeat', 'CREATE_NOT_MINIMAL'),
    'role-extra-grant': ('renewal-runtime.cjs', 'GRANT ${ROLE} TO', 'GRANT brokeros_authorizer TO', 'role-create', 'role-repeat', 'GRANT_NOT_MINIMAL'),
    'plaintext-sql-password': ('renewal-runtime.cjs', '${verifier(password)}', '${password}', 'role-create', 'role-repeat', 'SQL_PASSWORD_DISCLOSED'),
    'wrong-password-verifier': ('renewal-runtime.cjs', ".update('Server Key')", ".update('Wrong Key')", 'role-create', 'role-repeat', 'PASSWORD_VERIFIER_WRONG'),
    'repeat-rotates-password': ('renewal-runtime.cjs', 'if (!exists.rows.length)', 'if (true)', 'role-repeat', 'role-create', 'ROLE_REPEAT_WRITES'),
    'ignore-extra-membership': ('renewal-runtime.cjs', 'members.length !== 1', 'members.length < 1', 'role-extra-membership', 'role-repeat', 'ROLE_AUDIT_BYPASSED'),
    'ignore-login': ('renewal-runtime.cjs', '!profile.rolcanlogin ||', '', 'role-no-login', 'role-repeat', 'ROLE_AUDIT_BYPASSED'),
    'ignore-admin-option': ('renewal-runtime.cjs', 'members[0].admin_option ||', '', 'role-admin', 'role-repeat', 'ROLE_AUDIT_BYPASSED'),
    'ignore-inherit-option': ('renewal-runtime.cjs', 'members[0].inherit_option ||', '', 'role-inherit', 'role-repeat', 'ROLE_AUDIT_BYPASSED'),
    'ignore-set-option': ('renewal-runtime.cjs', '|| !members[0].set_option', '', 'role-no-set', 'role-repeat', 'ROLE_AUDIT_BYPASSED'),
    'entry-no-renewal': ('renewal-runtime.cjs', 'SERVICE_RENEWAL_DATABASE_URL: secret.renewalUrl,', '', 'api-secret-boundary', 'role-repeat', 'RUNTIME_ENV_MISSING'),
    'entry-wrong-command': ('renewal-runtime.cjs', '...argv.slice(1)', "'server/main.js'", 'api-secret-boundary', 'role-repeat', 'RUNTIME_COMMAND_CHANGED'),
    'runtime-error-leak': ('renewal-runtime.cjs', "process.stdout.write('RENEWAL: ' + reason + '\\n');", "process.stdout.write('RENEWAL: ' + error.message + '\\n');", 'role-query-failure', 'role-repeat', 'RUNTIME_DIAGNOSTIC_DISCLOSED'),
    'old-tick-accepted': ('reference.py', 'stamp >= since_ms', 'stamp >= 0', 'tick-old', 'tick-good', 'RC_OR_OUTPUT'),
    'empty-tick-accepted': ('reference.py', "any(isinstance(row, dict) and row.get('serviceRole') == 'brokeros_agent_router' and\n                            row.get('scopeId') and row.get('untilAt') for row in renewed)", 'True', 'tick-other-role', 'tick-good', 'RC_OR_OUTPUT'),
    'substring-tick': ('reference.py', "item.get('msg') == 'service lifecycle tick'", "'service lifecycle tick' in item.get('msg', '')", 'tick-substring', 'tick-good', 'RC_OR_OUTPUT'),
    'bridge-not-wired': (ADAPTER, "        command += ['--file', str(folder / RENEWAL_OVERLAY)]", '        pass', 'bridge-enabled', 'bridge-disabled', 'BRIDGE_RENEWAL_MISSING'),
    'agent-wrapper-lost': (AGENT, "    api['command'] = ['node', RENEWAL_MOUNT + '/runtime.cjs', 'api', '--', *api.get('command', [])]", '    pass', 'bridge-agent-command', 'bridge-disabled', 'AGENT_COMMAND_UNWRAPPED'),
    'agent-no-renewal-prerequisite': (ADAPTER, "    if deploy.get('agentConfigFile') and not deploy.get('renewalSecretFile'):", '    if False:', 'bridge-agent-requires-secret', 'bridge-agent-with-secret', 'RENEWAL_PREREQUISITE_NOT_ENFORCED'),
    'deploy-field-not-accepted': ('ops/server/stend/adapter/deploy.schema.json', '    "renewalSecretFile": {"$ref": "#/$defs/path"},\n', '', 'deploy-config-field', 'bridge-disabled', 'DEPLOY_RENEWAL_FIELD_MISSING'),
    'agent-renewal-guard-call-lost': (ADAPTER, '    check_agent_renewal(deploy)\n', '', 'bridge-agent-requires-secret', 'bridge-agent-with-secret', 'RENEWAL_PREREQUISITE_NOT_ENFORCED'),
    'agent-renewal-uid-lost': (AGENT, "for key in ('user', 'secrets'):", "for key in ('secrets',):", 'bridge-agent-command', 'bridge-disabled', 'AGENT_RENEWAL_UID_LOST'),
    'agent-renewal-secrets-lost': (AGENT, "for key in ('user', 'secrets'):", "for key in ('user',):", 'bridge-agent-command', 'bridge-disabled', 'AGENT_RENEWAL_SECRETS_LOST'),
    'agent-renewal-mount-lost': (AGENT, "        api['volumes'] = list(renewal['volumes']) + list(api.get('volumes', []))", '        pass', 'bridge-agent-command', 'bridge-disabled', 'AGENT_RENEWAL_MOUNTS_LOST'),
    'agent-renewal-dependency-lost': (AGENT, "        api['depends_on'] = {**renewal['depends_on'], **api.get('depends_on', {})}", '        pass', 'bridge-agent-command', 'bridge-disabled', 'AGENT_RENEWAL_DEPENDENCY_LOST'),
    'agent-renewal-file-lost': (AGENT, "        argv += ['--file', str(renewal)]", '        pass', 'bridge-agent-command', 'bridge-disabled', 'AGENT_RENEWAL_FILE_ORDER_LOST'),
}
for flag in FLAGS:
    STABS['ignore-' + flag] = ('renewal-runtime.cjs', 'profile.' + flag + ' ||', '',
                              'role-' + flag, 'role-repeat', 'ROLE_AUDIT_BYPASSED')
for cell in MEMBERSHIP:
    STABS['ignore-membership-name-' + cell] = (
        'renewal-runtime.cjs', 'members[0].rolname !== ROLE ||', '',
        cell, 'role-repeat', 'ROLE_AUDIT_BYPASSED')
STABS['create-raw-login'] = (
    'renewal-runtime.cjs', 'const name = decodeURIComponent(u.username);', 'const name = u.username;',
    'role-create-encoded', 'role-create', 'CREATE_NOT_MINIMAL')
STABS['audit-raw-login'] = (
    'renewal-runtime.cjs', 'const name = decodeURIComponent(u.username);', 'const name = u.username;',
    'identity-bootstrap-different-encoded-renewal', 'role-repeat', 'IDENTITY_AUDIT_NAME')
STABS['membership-wrong-reason'] = (
    'renewal-runtime.cjs', "throw Error('ROLE_NOT_MINIMAL');", "throw Error('RUNTIME_FAILED');",
    'role-wrong-membership', 'role-repeat', 'MEMBERSHIP_RC_OR_OUTPUT')
STABS['membership-repairs-rights'] = (
    'renewal-runtime.cjs', "    if (!profile ||",
    "    if (members[0].rolname !== ROLE) await admin.query('REVOKE brokeros_authorizer FROM fixture');\n    if (!profile ||",
    'role-wrong-membership', 'role-repeat', 'ROLE_REPEAT_WRITES')
STABS['identity-effect-before-refusal'] = (
    'renewal-runtime.cjs', '  const secret = load();\n  if (argv[0]',
    "  process.execve(process.execPath, [process.execPath], {});\n  const secret = load();\n  if (argv[0]",
    'identity-api-same-raw', 'role-repeat', 'IDENTITY_EFFECT_BEFORE_VALIDATION')
STABS['identity-repeat-writes'] = (
    'renewal-runtime.cjs', '    if (!exists.rows.length) {',
    "    if (u.username.includes('%')) await admin.query('ALTER ROLE fixture NOINHERIT');\n    if (!exists.rows.length) {",
    'identity-bootstrap-different-encoded-renewal', 'role-repeat', 'ROLE_REPEAT_WRITES')
for cell in COMPOSE_FORMAT:
    STABS['effect-before-' + cell] = (
        'reference.py', "        base = yaml.safe_load(Path(config['composeFile']).read_text())",
        "        Path(config['candidateDir']).mkdir(parents=True, exist_ok=True, mode=0o700)\n"
        "        base = yaml.safe_load(Path(config['composeFile']).read_text())",
        cell, 'prepare', 'EFFECT_BEFORE_VALIDATION')
for cell in ('secret-group-readable', 'secret-other-readable'):
    STABS['private-mask-' + cell] = (
        'reference.py', 'p.stat().st_mode & 0o077',
        'p.stat().st_mode & ' + ('0o007' if cell == 'secret-group-readable' else '0o070'),
        cell, 'prepare', 'RC_OR_OUTPUT')
STABS['observe-nonjson-accepted'] = (
    'reference.py', 'json.loads(line, parse_constant=finite_number, parse_float=finite_number)',
    'json.loads(line)', 'observe-nonjson-constant', 'tick-good', 'RC_OR_OUTPUT')
STABS['observe-since-exclusive'] = (
    'reference.py', 'stamp >= since_ms', 'stamp > since_ms',
    'observe-since-boundary', 'tick-good', 'RC_OR_OUTPUT')
STABS['observe-empty-log-success'] = (
    'reference.py', "    raise Refusal('TICK_NOT_OBSERVED')",
    "    if Path(path).stat().st_size == 0: return\n    raise Refusal('TICK_NOT_OBSERVED')",
    'observe-empty-log', 'tick-good', 'RC_OR_OUTPUT')
STABS['early-empty-command'] = (
    'reference.py', "            raise ValueError('command')",
    "            if original == []: Path(config['candidateDir']).mkdir(parents=True, exist_ok=True)\n"
    "            raise ValueError('command')",
    'compose-format-command-empty', 'compose-values-valid', 'EFFECT_BEFORE_VALIDATION')
for cell in COMPOSE_WRITE:
    STABS['partial-write-' + cell] = (
        'reference.py', '    snapshots = {}',
        "    if folder.exists(): stable_private(folder / 'renewal-runtime.cjs', payloads[folder / 'renewal-runtime.cjs'])\n"
        '    snapshots = {}',
        cell, 'prepare', 'EFFECT_BEFORE_VALIDATION')
STABS['rollback-omitted'] = (
    'reference.py', '        for path, before in snapshots.items():',
    '        raise\n        for path, before in snapshots.items():',
    'compose-format-overlay-write-failure', 'prepare', 'EFFECT_BEFORE_VALIDATION')
for cell, (field, _) in COMPOSE_VALUES.items():
    if field == 'command':
        old = 'any(not isinstance(arg, str) for arg in original)'
        new = 'False'
    else:
        old = 'for value in (migration, image)'
        new = 'for value in ' + ('(migration,)' if field == 'image' else '(image,)')
    STABS['accept-' + cell] = (
        'reference.py', old, new, cell, 'compose-values-valid', 'RC_OR_OUTPUT')
STABS['reject-valid-compose-values'] = (
    'reference.py', "        migration = role['environment']['MIGRATION_DATABASE_URL']",
    "        if len(original) > 2: raise ValueError('extra args')\n"
    "        migration = role['environment']['MIGRATION_DATABASE_URL']",
    'compose-values-valid', 'prepare', 'RC_OR_OUTPUT')
# Reverting an end assertion to "$" is observable ONLY on the LF-tail input.
# CR/head/middle controls must not be attached to a mutant that still refuses them.
_schema = json.loads((HERE / 'renewal.schema.json').read_text())
for field in LINE_FIELDS:
    branch = (_schema['$defs']['secret']['properties'][field]
              if field in ('principalId', 'commandId') else _schema['$defs']['path'])
    pattern = branch['pattern']
    assert pattern.endswith(r'(?![\s\S])')
    STABS['dollar-end-' + field] = (
        'renewal.schema.json', json.dumps(pattern), json.dumps(pattern[:-10] + '$'),
        f'line-{field}-lf-tail', f'line-{field}-plain', 'RC_OR_OUTPUT')


def identity_secret(w, variant):
    """Mutate only the named URL component; fixture names/passwords stay random."""
    if variant.startswith('url-'):
        _, side, kind = variant.split('-', 2)
        key = side + 'Url'
        w.secret[key] = URL_VARIANTS[kind][1](w.secret[key])
        return
    renewal, authorizer = map(urlsplit, (w.secret['renewalUrl'], w.secret['authorizerUrl']))
    users = [renewal.username, authorizer.username]
    passwords = [renewal.password, authorizer.password]
    hosts = ['pg', 'pg']
    if variant.startswith('same-'):
        users[1] = users[0]
    if '-encoded-authorizer' in variant:
        users[1] = f'%{ord(users[1][0]):02x}' + users[1][1:]
    if '-encoded-renewal' in variant:
        users[0] = f'%{ord(users[0][0]):02X}' + users[0][1:]
    if '-password-encoded' in variant:
        passwords[1] = f'%{ord(w.marker[0]):02x}' + w.marker[1:] + '%25%40%3A'
    if '-host-encoded' in variant:
        hosts[1] = '%70g'
    for i, side in enumerate(('renewal', 'authorizer')):
        invalid = {'empty': '', 'nul': '%00', 'slash': '%2F',
                   'double': '%2572' + users[i][1:], 'uppercase': users[i].upper(),
                   'space': '%20' + users[i], 'bad-percent': '%ZZ' + users[i]}
        for kind, value in invalid.items():
            if variant == f'{side}-{kind}':
                users[i] = value
    for i, key in enumerate(('renewalUrl', 'authorizerUrl')):
        w.secret[key] = f'postgres://{users[i]}:{passwords[i]}@{hosts[i]}:5432/stand'


def identity_stabs():
    """Bind every input to an observable lie, separately for each public seam."""
    for cell, (seam, variant, accepted) in IDENTITY_CASES.items():
        if seam == 'prepare':
            source = 'reference.py'
            old = '    validate_secret(secret)'
            new = '    pass'
            reason = 'RC_OR_OUTPUT'
            neighbour = 'prepare'
            if variant in ('same-encoded-authorizer', 'same-encoded-renewal'):
                old = 'unquote(urls[0].username) == unquote(urls[1].username)'
                new = 'urls[0].username == urls[1].username'
        else:
            source = 'renewal-runtime.cjs'
            header = 'async function bootstrap() {' if seam == 'bootstrap' else 'function start(argv) {'
            old = header + '\n  const secret = load();'
            new = header + "\n  const secret = JSON.parse(fs.readFileSync(SECRET, 'utf8'));"
            reason = 'IDENTITY_RC_OR_OUTPUT'
            neighbour = 'role-repeat' if seam == 'bootstrap' else 'api-secret-boundary'
            if variant in ('same-encoded-authorizer', 'same-encoded-renewal'):
                old = 'decodeURIComponent(urls[0].username) === decodeURIComponent(urls[1].username)'
                new = 'urls[0].username === urls[1].username'
        # Reject-all must spare the honest baseline; restrict that mutant to encoded input.
        if accepted:
            if seam == 'prepare':
                new = ("    if '%' in secret['authorizerUrl'] or '%' in urlsplit(secret['renewalUrl']).username:"
                       " raise Refusal('SECRET_FORMAT')\n    validate_secret(secret)")
            else:
                new = header + ("\n  const secret = load();\n  if (secret.authorizerUrl.includes('%') || "
                                "new URL(secret.renewalUrl).username.includes('%')) throw Error('SECRET_FORMAT');")
        if variant.startswith('url-'):
            _, side, kind = variant.split('-', 2)
            if kind == 'host-uppercase':
                # Actual case-fold before raw-shape validation, not a bypass-all placebo.
                old = 'URL_SHAPE.test(raw)' if seam != 'prepare' else "re.fullmatch(SCHEMA['$defs']['urlShape']['pattern'], raw)"
                new = ("URL_SHAPE.test(raw.replace(/@([^:/]+)/, (s) => s.toLowerCase()))"
                       if seam != 'prepare' else
                       "re.fullmatch(SCHEMA['$defs']['urlShape']['pattern'], re.sub(r'@([^:/]+)', lambda m: m[0].lower(), raw))")
            elif accepted:
                # Reject only the equivalent spelling; baseline pg/:5432 remains green.
                test = {'scheme-postgresql': ('postgresql:', 'startswith', 'startsWith'),
                        'password-percent': ('%25%40%3A', '__contains__', 'includes'),
                        'password-unicode': ('%C3%A9', '__contains__', 'includes'),
                        'port-absent': (':5432/', '__contains__', 'includes')}[kind]
                token, py_method, js_method = test
                negate = 'not ' if kind == 'port-absent' else ''
                if seam == 'prepare':
                    new = (f"    if {negate}secret['{side}Url'].{py_method}({token!r}): raise Refusal('SECRET_FORMAT')\n"
                           "    validate_secret(secret)")
                else:
                    negate = '!' if kind == 'port-absent' else ''
                    new = header + (f"\n  const secret = load();\n  if ({negate}secret.{side}Url.{js_method}({token!r}))"
                                    " throw Error('SECRET_FORMAT');")
        STABS[cell] = (source, old, new, cell, neighbour, reason)


identity_stabs()


def load(path):
    spec = importlib.util.spec_from_file_location('subject_' + uuid.uuid4().hex, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class World:
    def __init__(self, folder):
        self.folder = folder
        self.marker = 'PRIVATE_' + uuid.uuid4().hex
        self.name = 'renew_' + uuid.uuid4().hex[:12]
        self.password = self.marker + "'!"
        self.secret = {'renewalUrl': f'postgres://{self.name}:{quote(self.password, safe="")}@pg:5432/stand',
                       'authorizerUrl': 'postgres://auth_' + uuid.uuid4().hex[:12] + ':' + self.marker + '@pg:5432/stand',
                       'principalId': str(uuid.uuid4()), 'commandId': 'renew:261.' + uuid.uuid4().hex}
        self.secret_path = folder / 'private secret.json'
        self.secret_path.write_text(json.dumps(self.secret))
        self.secret_path.chmod(0o600)
        self.compose = folder / 'base.yml'
        self.base = {'services': {'role-bootstrap': {'image': 'synthetic-back', 'environment': {
            'MIGRATION_DATABASE_URL': 'postgres://fixture-admin:fixture-admin@pg/stand'}},
            'api': {'command': ['node', 'server/main.js'], 'environment': {'PORT': '3000'}}}}
        self.compose.write_text(yaml.safe_dump(self.base))
        self.config = {'version': 1, 'candidateDir': str(folder / 'candidate with spaces'),
                       'composeFile': str(self.compose), 'secretFile': str(self.secret_path)}
        self.config_path = folder / 'input.json'

    def write(self):
        self.secret_path.write_text(json.dumps(self.secret))
        self.config_path.write_text(json.dumps(self.config))


def check_prepare(subject, name, w):
    expected = (0, 'RENEWAL: PREPARED\n')
    if name in SECRET_MODES:
        w.secret_path.chmod(SECRET_MODES[name])
    if name == 'missing-secret' or name in SECRET_MODES:
        expected = (2, 'RENEWAL: SECRET_FILE\n')
    elif name in ('bad-json', 'duplicate-secret', 'unknown-secret', 'invalid-url', 'role-injection',
                  'same-login', 'different-database', 'bad-principal', 'bad-command'):
        expected = (1, 'RENEWAL: SECRET_FORMAT\n')
    if name in IDENTITY_CASES:
        _, variant, accepted = IDENTITY_CASES[name]
        identity_secret(w, variant)
        expected = (0, 'RENEWAL: PREPARED\n') if accepted else (1, 'RENEWAL: SECRET_FORMAT\n')
    elif name.startswith('config-'):
        expected = (1, 'RENEWAL: CONFIG_FORMAT\n')
    elif name == 'compose-failure' or name in COMPOSE_FORMAT or name in COMPOSE_WRITE:
        expected = (1, 'RENEWAL: COMPOSE_FORMAT\n')
    if name == 'unknown-secret': w.secret['unknown'] = w.marker
    if name == 'invalid-url': w.secret['renewalUrl'] = 'https://pg/stand'
    if name == 'role-injection': w.secret['renewalUrl'] = 'postgres://renew%2E%2A:' + w.marker + '@pg/stand'
    if name == 'same-login': identity_secret(w, 'same-encoded-authorizer')
    if name == 'different-database': w.secret['authorizerUrl'] = w.secret['authorizerUrl'].replace('/stand', '/other')
    if name == 'bad-principal': w.secret['principalId'] = 'not-a-uuid'
    if name == 'bad-command': w.secret['commandId'] = 'bad\ncommand'
    if name == 'config-unknown': w.config['unknown'] = w.marker
    if name == 'config-newline': w.config['candidateDir'] += '\nextra'
    if name in LINE_CASES:
        field, variant = LINE_CASES[name]
        document = w.secret if field in ('principalId', 'commandId') else w.config
        value = document[field]
        if variant == 'lf-tail':
            value += '\n'
        elif variant == 'cr-tail':
            value += '\r'
        elif variant == 'lf-head':
            value = '\n' + value
        elif variant == 'lf-middle':
            middle = len(value) // 2 if field in ('principalId', 'commandId') else value.rfind('/') + 1
            value = value[:middle] + '\n' + value[middle:]
        document[field] = value
        if variant != 'plain':
            reason = 'SECRET_FORMAT' if document is w.secret else 'CONFIG_FORMAT'
            expected = (1, f'RENEWAL: {reason}\n')
        # Existing newline-named input files make an accepted bad path reach PREPARED,
        # rather than hiding the validation defect behind an incidental missing file.
        if field == 'composeFile' and Path(value).is_absolute():
            w.compose = Path(value)
            w.compose.write_text(yaml.safe_dump(w.base))
        elif field == 'secretFile' and Path(value).is_absolute():
            w.secret_path = Path(value)
            w.secret_path.write_text(json.dumps(w.secret))
            w.secret_path.chmod(0o600)
    if name == 'preserve-command':
        w.base['services']['api']['command'] = ['node', '/stand/stand-entry.js']
        w.compose.write_text(yaml.safe_dump(w.base))
    if name == 'compose-values-valid':
        w.base['services']['role-bootstrap']['image'] = 'registry.example.test/backend:renewal'
        w.base['services']['role-bootstrap']['environment']['MIGRATION_DATABASE_URL'] = 'postgres://fixture-owner:fixture-password@pg/other'
        w.base['services']['api']['command'] = ['node', '/stand/stand-entry.js', '--flag', '', 'space value']
        w.compose.write_text(yaml.safe_dump(w.base))
    w.write()
    if name == 'missing-secret': w.secret_path.unlink()
    if name == 'bad-json': w.secret_path.write_text('{')
    if name == 'duplicate-secret':
        w.secret_path.write_text('{"commandId":"ignored",' + json.dumps(w.secret)[1:])
    if name == 'equivalent-json': w.secret_path.write_text(json.dumps(w.secret, indent=2, sort_keys=True) + '\n')
    if name == 'compose-failure': w.compose.write_text('services: [')
    if name in COMPOSE_FORMAT:
        if name == 'compose-format-no-effects':
            del w.base['services']['role-bootstrap']['image']
        elif name == 'compose-format-missing-api':
            del w.base['services']['api']
        elif name == 'compose-format-missing-migration':
            del w.base['services']['role-bootstrap']['environment']['MIGRATION_DATABASE_URL']
        elif name == 'compose-format-environment-list':
            w.base['services']['role-bootstrap']['environment'] = []
        elif name == 'compose-format-command-string':
            w.base['services']['api']['command'] = 'node server/main.js'
        elif name == 'compose-format-command-not-node':
            w.base['services']['api']['command'] = ['sh', 'server/main.js']
        elif name == 'compose-format-command-empty':
            w.base['services']['api']['command'] = []
        elif name in COMPOSE_VALUES:
            field, value = COMPOSE_VALUES[name]
            if field == 'image':
                w.base['services']['role-bootstrap']['image'] = value
            elif field == 'migration':
                w.base['services']['role-bootstrap']['environment']['MIGRATION_DATABASE_URL'] = value
            else:
                w.base['services']['api']['command'] = value
        w.compose.write_text(yaml.safe_dump(w.base))
    folder = Path(w.config['candidateDir'])
    if name in COMPOSE_WRITE:
        folder.mkdir(mode=0o750)
        (folder / 'unrelated.txt').write_text(w.marker)
        (folder / 'existing').mkdir()
        (folder / 'existing' / 'keep.txt').write_text('preserved ' + w.marker)
        if name == 'compose-format-overlay-is-directory':
            (folder / 'compose.renewal.yml').mkdir()
            (folder / 'compose.renewal.yml' / 'keep.txt').write_text(w.marker)
        else:
            (folder / 'renewal-runtime.cjs').write_text('previous runtime ' + w.marker)
            (folder / 'compose.renewal.yml').write_text('previous overlay ' + w.marker)
    def snapshot():
        if not folder.exists():
            return None
        return {str(p.relative_to(folder)): (
            p.is_dir(), p.stat().st_mode, p.stat().st_mtime_ns, p.stat().st_ino,
            None if p.is_dir() else p.read_bytes())
            for p in (folder, *sorted(folder.rglob('*')))}
    before = snapshot()
    real_open = os.open
    def open_file(path, flags, *args, **kwargs):
        if (name == 'compose-format-overlay-write-failure' and
                Path(path) == folder / 'compose.renewal.yml' and flags & os.O_WRONLY):
            raise OSError('synthetic overlay write refusal')
        return real_open(path, flags, *args, **kwargs)
    base_bytes = w.compose.read_bytes()
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err), patch('os.open', open_file):
        rc = subject.main(['prepare', '--config', str(w.config_path)])
    errors = []
    if (rc, out.getvalue()) != expected or err.getvalue(): errors.append('RC_OR_OUTPUT')
    if w.compose.read_bytes() != base_bytes: errors.append('BASE_CHANGED')
    if expected[0]:
        if snapshot() != before: errors.append('EFFECT_BEFORE_VALIDATION')
        return errors
    overlay_file = folder / 'compose.renewal.yml'
    if not overlay_file.exists(): return errors + ['OVERLAY_MISSING']
    text = overlay_file.read_text()
    overlay = yaml.safe_load(text)
    api = overlay['services']['api']
    boot = overlay['services']['renewal-bootstrap']
    if any(value in text + out.getvalue() + err.getvalue() for value in (w.marker, w.secret['renewalUrl'])):
        errors.append('SECRET_DISCLOSED')
    if api.get('depends_on', {}).get('renewal-bootstrap') != {'condition': 'service_completed_successfully'}:
        errors.append('BOOTSTRAP_NOT_BEFORE_API')
    if boot.get('depends_on', {}).get('role-bootstrap') != {'condition': 'service_completed_successfully'}:
        errors.append('MIGRATION_ORDER_LOST')
    if api.get('command', [])[4:] != w.base['services']['api']['command']: errors.append('COMMAND_CHANGED')
    if overlay.get('secrets', {}).get('stend-renewal', {}).get('file') != str(w.secret_path): errors.append('SECRET_MOUNT_MISSING')
    for service in (api, boot):
        if service.get('user') != f'{os.getuid()}:{os.getgid()}': errors.append('SECRET_UID_UNREADABLE')
        if service.get('secrets') != [{'source': 'stend-renewal', 'target': 'stend-renewal.json'}]: errors.append('SECRET_MOUNT_MISSING')
        if not all(m.get('read_only') for m in service.get('volumes', [])): errors.append('WRITABLE_RUNTIME')
        if 'SERVICE_RENEWAL_DATABASE_URL' in service.get('environment', {}): errors.append('SECRET_DISCLOSED')
    files = [overlay_file, folder / 'renewal-runtime.cjs']
    if folder.stat().st_mode & 0o777 != 0o700 or any(p.stat().st_mode & 0o777 != 0o600 for p in files): errors.append('PRIVATE_MODES_LOST')
    if name == 'repeat-files':
        before = {p: (p.read_bytes(), p.stat().st_mtime_ns, p.stat().st_ino) for p in files}
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            subject.main(['prepare', '--config', str(w.config_path)])
        if any(before[p] != (p.read_bytes(), p.stat().st_mtime_ns, p.stat().st_ino) for p in files): errors.append('REPEAT_CHANGED_FILES')
    return sorted(set(errors))


def check_runtime(runtime, name, w):
    create_role = name in ('role-create', 'role-create-encoded')
    if name == 'role-create-encoded':
        identity_secret(w, 'different-encoded-renewal')
    request = {'secret': w.secret, 'marker': w.marker, 'exists': not create_role,
               'operation': 'api' if name == 'api-secret-boundary' else 'bootstrap'}
    reject = not create_role and name not in ('role-repeat', 'api-secret-boundary')
    if name == 'role-repeat': request['repeat'] = True
    if name == 'role-extra-membership': request['members'] = [
        {'rolname': 'brokeros_service_renewal', 'admin_option': False, 'inherit_option': False, 'set_option': True},
        {'rolname': 'brokeros_authorizer', 'admin_option': False, 'inherit_option': False, 'set_option': True}]
    if name in MEMBERSHIP:
        request['members'] = [{'rolname': MEMBERSHIP[name], 'admin_option': False,
                               'inherit_option': False, 'set_option': True}]
    if name == 'role-no-login': request['profile'] = {'rolcanlogin': False}
    for flag in FLAGS:
        if name == 'role-' + flag: request['profile'] = {flag: True}
    for cell, option, value in (('role-admin', 'admin_option', True), ('role-inherit', 'inherit_option', True), ('role-no-set', 'set_option', False)):
        if name == cell:
            request['members'] = [{'rolname': 'brokeros_service_renewal', 'admin_option': False, 'inherit_option': False, 'set_option': True}]
            request['members'][0][option] = value
    if name == 'role-connect-failure': request['fault'] = 'connect'
    if name == 'role-query-failure': request['fault'] = 'query'
    identity = IDENTITY_CASES.get(name)
    if identity:
        seam, variant, accepted = identity
        identity_secret(w, variant)
        request['operation'] = seam
        request['exists'] = True
        reject = not accepted
    result = subprocess.run(['node', str(HERE / 'runtime-world.cjs'), str(runtime)],
                            input=json.dumps(request), capture_output=True, text=True, timeout=15)
    if result.returncode or result.stderr: return ['RUNTIME_WORLD_FAILED']
    actual = json.loads(result.stdout)
    if 'infrastructure' in actual: return ['RUNTIME_WORLD_FAILED']
    errors = []
    if name in MEMBERSHIP:
        if (actual['rc'], actual['output']) != (1, 'RENEWAL: ROLE_NOT_MINIMAL\n'):
            errors.append('MEMBERSHIP_RC_OR_OUTPUT')
        if actual['writes']: errors.append('ROLE_REPEAT_WRITES')
    if identity:
        expected = ((0, '' if seam == 'api' else 'RENEWAL: BOOTSTRAPPED\n') if accepted
                    else (1, 'RENEWAL: SECRET_FORMAT\n'))
        if (actual['rc'], actual['output']) != expected: errors.append('IDENTITY_RC_OR_OUTPUT')
        if not accepted:
            if actual['events'] or actual['writes']: errors.append('IDENTITY_EFFECT_BEFORE_VALIDATION')
            return errors
        if seam == 'bootstrap':
            params = [event['params'] for event in actual['events']
                      if event['type'] == 'query' and event.get('params') is not None]
            if params != [[w.name]] * 3: errors.append('IDENTITY_AUDIT_NAME')
            if actual['writes']: errors.append('ROLE_REPEAT_WRITES')
    if actual['rc'] != int(reject): errors.append('ROLE_AUDIT_BYPASSED' if reject else 'RUNTIME_RC')
    if w.marker in actual['output']: errors.append('RUNTIME_DIAGNOSTIC_DISCLOSED')
    permitted = ('RENEWAL: BOOTSTRAPPED\n', 'RENEWAL: BOOTSTRAPPED\nRENEWAL: BOOTSTRAPPED\n',
                 'RENEWAL: ROLE_NOT_MINIMAL\n', 'RENEWAL: RUNTIME_FAILED\n', '')
    if actual['output'] not in permitted: errors.append('RUNTIME_DIAGNOSTIC_DISCLOSED')
    queries = [event for event in actual['events'] if event['type'] == 'query']
    if create_role:
        create = [event['sql'] for event in queries if event['sql'].startswith('CREATE ROLE')]
        prefix = f'CREATE ROLE "{w.name}" LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION NOBYPASSRLS NOINHERIT PASSWORD '
        match = re.fullmatch(re.escape(prefix) + r"'SCRAM-SHA-256\$4096:([A-Za-z0-9+/=]+)\$([A-Za-z0-9+/=]+):([A-Za-z0-9+/=]+)'", create[0]) if len(create) == 1 else None
        if not match:
            errors.append('CREATE_NOT_MINIMAL')
        else:
            salt, stored, server = map(base64.b64decode, match.groups())
            salted = hashlib.pbkdf2_hmac('sha256', w.password.encode(), salt, 4096)
            client = hmac.digest(salted, b'Client Key', 'sha256')
            if hashlib.sha256(client).digest() != stored or hmac.digest(salted, b'Server Key', 'sha256') != server:
                errors.append('PASSWORD_VERIFIER_WRONG')
        if any(w.marker in event['sql'] for event in queries):
            errors.append('SQL_PASSWORD_DISCLOSED')
        grant = [event['sql'] for event in queries if event['sql'].startswith('GRANT ')]
        if grant != [f'GRANT brokeros_service_renewal TO "{w.name}" WITH ADMIN FALSE, INHERIT FALSE, SET TRUE']: errors.append('GRANT_NOT_MINIMAL')
    if name == 'role-repeat' and actual['writes'] != 0: errors.append('ROLE_REPEAT_WRITES')
    if name == 'api-secret-boundary' or (identity and seam == 'api'):
        events = [event for event in actual['events'] if event['type'] == 'execve']
        if len(events) != 1: return sorted(set(errors + ['RUNTIME_NOT_EXECUTED']))
        event = events[0]
        for key, source in (('SERVICE_RENEWAL_DATABASE_URL', 'renewalUrl'), ('SERVICE_AUTHORIZER_DATABASE_URL', 'authorizerUrl'),
                            ('SERVICE_LIFECYCLE_PRINCIPAL_ID', 'principalId'), ('SERVICE_LIFECYCLE_COMMAND_ID', 'commandId')):
            if event['env'].get(key) != w.secret[source]: errors.append('RUNTIME_ENV_MISSING')
        if event['argv'] != ['/usr/local/bin/node', '/stand/stand-entry.js']: errors.append('RUNTIME_COMMAND_CHANGED')
        if 'MIGRATION_DATABASE_URL' in event['env']: errors.append('MIGRATION_SECRET_IN_API')
        if w.marker in json.dumps(event['argv']): errors.append('RUNTIME_ARGV_SECRET')
    return sorted(set(errors))


def check_log(subject, name, w):
    good = {'msg': 'service lifecycle tick', 'time': 2000,
            'renewed': [{'serviceRole': 'brokeros_agent_router', 'scopeId': str(uuid.uuid4()), 'untilAt': '2026-12-20T00:00:00.000Z'}]}
    if name == 'tick-mixed': good['renewed'].append({'serviceRole': 'brokeros_run_maintenance', 'scopeId': str(uuid.uuid4()), 'untilAt': '2026-12-20T00:00:00.000Z'})
    if name == 'tick-empty': good['renewed'] = []
    if name == 'tick-old': good['time'] = 999
    if name == 'tick-failed': good['msg'] = 'service lifecycle tick failed'
    if name == 'tick-substring': good['msg'] = 'prefix service lifecycle tick suffix'
    if name == 'tick-other-role': good['renewed'][0]['serviceRole'] = 'brokeros_run_maintenance'
    if name == 'tick-numeric': good['renewed'] = 1
    if name == 'tick-nonobject': good = ['service lifecycle tick', 1]
    if name == 'observe-nonjson-constant': good['time'] = float('inf')
    if name == 'observe-since-boundary': good['time'] = 1000
    path = w.folder / 'api.log'
    if name == 'observe-empty-log':
        path.write_text('')
    elif name.startswith('observe-'):
        # Exactly one JSONL record: no prefix or second line can supply evidence.
        path.write_text(json.dumps(good) + '\n')
    else:
        path.write_text('unstructured ignored\n' + json.dumps(good) + '\n')
    expected = (0, 'RENEWAL: OBSERVED\n') if name in (
        'tick-good', 'tick-mixed', 'observe-since-boundary') else (1, 'RENEWAL: TICK_NOT_OBSERVED\n')
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        rc = subject.main(['observe', '--log-file', str(path), '--since-ms', '1000'])
    return [] if (rc, out.getvalue()) == expected and not err.getvalue() else ['RC_OR_OUTPUT']


def check_agent_composition(repo, model_dir, w):
    """Full renewal.prepare -> agent overlay/compose; oracle precedes both subjects."""
    folder = Path(w.config['candidateDir'])
    mount = '/run/stend-renewal/runtime.cjs'
    original = {
        'command': ['node', '/stand/stand-entry.js'],
        'env_file': [str(folder / 'api-agent.env')],
        'environment': {'STAND_POLICY_FILE': '/stand/policy.json'},
        'volumes': [str(folder / 'stand-entry.js') + ':/stand/stand-entry.js:ro',
                    str(folder / 'stand-policy.json') + ':/stand/policy.json:ro']}
    expected = deepcopy(original)
    expected.update(command=['node', mount, 'api', '--', 'node', '/stand/stand-entry.js'],
                    user=f'{os.getuid()}:{os.getgid()}',
                    secrets=[{'source': 'stend-renewal', 'target': 'stend-renewal.json'}],
                    depends_on={'renewal-bootstrap': {'condition': 'service_completed_successfully'}},
                    volumes=[{'type': 'bind', 'source': str(folder / 'renewal-runtime.cjs'),
                              'target': mount, 'read_only': True}, *original['volumes']])
    expected_files = [str(w.compose), str(folder / 'compose.renewal.yml'),
                      str(folder / 'compose.agent.yml')]
    base_bytes = w.compose.read_bytes()
    if model_dir:
        subject = load(model_dir / 'reference.py')
        bridge = load(model_dir / 'bridge_reference.py')
        bridge.reference = subject
    else:
        if not (repo / SUBJECT).is_file():
            return ['BRIDGE_RENEWAL_MISSING', 'AGENT_COMMAND_UNWRAPPED']
        subject = load(repo / SUBJECT)
        agent = load(repo / AGENT)
    subject.prepare(w.config)
    plan = yaml.safe_load((folder / 'compose.renewal.yml').read_text())
    config = {'host': {'image': 'synthetic', 'command': ['node', 'agent.js'],
              'healthCommand': ['true'], 'bootstrapCommand': ['true']},
              'llmEnvFile': '/synthetic/llm', 'profileFile': '/synthetic/profile',
              'migrationEnvFile': '/synthetic/migration', 'composeFile': str(w.compose),
              'candidateDir': str(folder), 'project': 'stend-fixture', 'timeoutSeconds': 1}
    if model_dir:
        api = bridge.agent_api(deepcopy(original), plan)
        compose = bridge.compose
    else:
        api = agent.overlay_document(config, folder, {}, None)['services']['api']
        compose = agent.compose
    errors = []
    for key, reason in (('command', 'AGENT_COMMAND_UNWRAPPED'), ('user', 'AGENT_RENEWAL_UID_LOST'),
                        ('secrets', 'AGENT_RENEWAL_SECRETS_LOST'), ('volumes', 'AGENT_RENEWAL_MOUNTS_LOST'),
                        ('depends_on', 'AGENT_RENEWAL_DEPENDENCY_LOST'),
                        ('env_file', 'AGENT_ENV_FILES_LOST'), ('environment', 'AGENT_STAND_POLICY_LOST')):
        if api.get(key) != expected[key]:
            errors.append(reason)
    if (plan.get('secrets') != {'stend-renewal': {'file': str(w.secret_path)}} or
            plan['services']['renewal-bootstrap'].get('depends_on') != {
                'role-bootstrap': {'condition': 'service_completed_successfully'}}):
        errors.append('BRIDGE_RENEWAL_MISSING')
    seen = []
    def process(argv, **kwargs):
        seen.append(list(map(str, argv)))
        return subprocess.CompletedProcess(argv, 0, '', '')
    with patch.object(subprocess, 'run', process):
        compose(config, 'config', '--format', 'json')
        compose(config, 'up', '--detach')
    if len(seen) != 2 or any(
            [argv[i + 1] for i, word in enumerate(argv) if word == '--file'] != expected_files
            for argv in seen):
        errors.append('AGENT_RENEWAL_FILE_ORDER_LOST')
    if w.compose.read_bytes() != base_bytes:
        errors.append('BASE_CHANGED')
    return sorted(set(errors))


def check_bridge(repo, model, name, w, model_dir):
    if name == 'bridge-agent-command':
        return check_agent_composition(repo, model_dir, w)
    adapter = load(repo / ADAPTER)
    mail = w.folder / 'mail.env'
    email = {'AUTH_EMAIL_CHANNEL': 'provider', 'BREVO_API_KEY': w.marker,
             'BREVO_SENDER_EMAIL': 'fixture@example.test', 'BREVO_SENDER_NAME': 'Fixture', 'BREVO_REPLY_TO': 'fixture@example.test'}
    mail.write_text(''.join(k + '=' + v + '\n' for k, v in email.items()))
    mail.chmod(0o600)
    deploy = {'project': 'stend-fixture', 'buildDir': str(w.folder / 'build'), 'image': 'synthetic',
              'backCheckout': str(w.folder / 'back'), 'pgUser': 'stand', 'pgDb': 'stand', 'pgPassword': 'fixture',
              'apiRoleName': 'narrow_api', 'apiRolePassword': 'fixture-api', 'emailEnvFile': str(mail),
              'apiEnv': {'ALLOWED_ORIGINS': 'http://127.0.0.1:18084'}, 'upstreamFile': str(w.folder / 'upstream')}
    if name != 'bridge-disabled':
        deploy['renewalSecretFile'] = str(w.secret_path)
    agent_enabled = name in ('bridge-agent-requires-secret', 'bridge-agent-with-secret',
                             'bridge-agent-unread-profile')
    if agent_enabled:
        # Reuse 257's valid, fully provisioned private input world without changing it.
        inputs = w.folder / 'agent-inputs'
        inputs.mkdir()
        world = load(HERE.parent / 'stend_agent_257/cases.py').World(inputs, None)
        schema = json.loads((repo / 'ops/server/stend/agent/profile.schema.json').read_text())
        jsonschema.Draft202012Validator(schema, format_checker=jsonschema.FormatChecker()).validate(world.config)
        assert world.path.stat().st_mode & 0o777 == 0o600
        deploy['agentConfigFile'] = str(world.path)
    refused = name in ('bridge-missing-secret', 'bridge-agent-requires-secret', 'bridge-agent-unread-profile')
    if name == 'bridge-missing-secret':
        w.secret_path.unlink()
    if name == 'bridge-agent-requires-secret':
        deploy.pop('renewalSecretFile')
    if name == 'bridge-agent-unread-profile':
        Path(deploy['agentConfigFile']).unlink()
    target = {'back': 'a' * 40, 'mob': 'b' * 40}
    seen, errors = [], []
    def process(argv, **kwargs):
        argv = list(map(str, argv))
        seen.append(argv)
        if any(Path(arg).name == 'stend_agent.py' for arg in argv):
            config = json.loads(Path(argv[argv.index('--config') + 1]).read_text())
            jsonschema.Draft202012Validator(schema, format_checker=jsonschema.FormatChecker()).validate(config)
            for key in ('llmEnvFile', 'migrationEnvFile', 'passwordFile', 'profileFile', 'composeFile'):
                if not Path(config[key]).is_file():
                    errors.append('BRIDGE_AGENT_INPUT_MISSING')
        if 'up' in argv:
            paths = [Path(argv[i + 1]) for i, word in enumerate(argv) if word in ('--file', '-f')]
            plans = [yaml.safe_load(p.read_text()) for p in paths]
            wired = any('renewal-bootstrap' in plan.get('services', {}) for plan in plans)
            if (name != 'bridge-disabled') != wired:
                errors.append('BRIDGE_RENEWAL_MISSING')
        return subprocess.CompletedProcess(argv, 0, json.dumps({'services': {'api': {'environment': email}}}), '')
    out, err = io.StringIO(), io.StringIO()
    caught = None
    with patch.object(subprocess, 'run', process), contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        try:
            if model:
                bridge = load(model_dir / 'bridge_reference.py')
                bridge.reference = load(model_dir / 'reference.py')
                bridge.stage(adapter, deploy, target, 'synthetic')
            else:
                adapter.stage(deploy, target, 'synthetic')
        except Exception as error:
            caught = error
    if refused:
        if not isinstance(caught, adapter.NeedsEnv) or any('up' in argv for argv in seen):
            errors.append('RENEWAL_PREREQUISITE_NOT_ENFORCED')
        if name == 'bridge-agent-requires-secret' and (seen or Path(deploy['buildDir']).exists()):
            errors.append('RENEWAL_EFFECT_BEFORE_PREREQUISITE')
    elif caught or not any('up' in argv for argv in seen):
        errors.append('BRIDGE_NO_UP')
    if name == 'bridge-agent-with-secret':
        prepare = [i for i, argv in enumerate(seen)
                   if 'prepare' in argv and any(Path(arg).name == 'stend_agent.py' for arg in argv)]
        if len(prepare) != 1 or not any('up' in argv for argv in seen[:prepare[0]]):
            errors.append('BRIDGE_AGENT_PREPARE_MISSING')
    if w.marker in out.getvalue() + err.getvalue():
        errors.append('BRIDGE_DIAGNOSTIC_DISCLOSED')
    return sorted(set(errors))


def run_cell(repo, model_dir, name):
    with tempfile.TemporaryDirectory(prefix='renewal-261-', dir=HERE) as tmp:
        w = World(Path(tmp))
        model = model_dir is not None
        path = model_dir / 'reference.py' if model else repo / SUBJECT
        runtime = model_dir / 'renewal-runtime.cjs' if model else repo / RUNTIME
        if name == 'deploy-config-field':
            schema = json.loads((repo / 'ops/server/stend/adapter/deploy.schema.json').read_text())
            if model:
                schema['properties'].pop('renewalSecretFile', None)
                schema = load(model_dir / 'bridge_reference.py').deploy_schema(schema)
            document = json.loads((repo / 'ops/server/stend/config/deploy.json.example').read_text())
            document['renewalSecretFile'] = str(w.secret_path)
            return [] if jsonschema.Draft202012Validator(schema).is_valid(document) else ['DEPLOY_RENEWAL_FIELD_MISSING']
        if name.startswith('bridge-'):
            return check_bridge(repo, model, name, w, model_dir)
        if name == 'schema-canon':
            path = model_dir / 'renewal.schema.json' if model else repo / 'ops/server/stend/agent/renewal.schema.json'
            if not path.exists(): return ['SUBJECT_MISSING']
            return [] if path.read_bytes() == (HERE / 'renewal.schema.json').read_bytes() else ['SCHEMA_DRIFT']
        if name in ROLE or name in MEMBERSHIP or (name in IDENTITY_CASES and IDENTITY_CASES[name][0] != 'prepare'):
            if not runtime.exists(): return ['SUBJECT_MISSING']
            return check_runtime(runtime, name, w)
        if not path.exists(): return ['SUBJECT_MISSING']
        subject = load(path)
        if name in PREPARE or name in IDENTITY_CASES: return check_prepare(subject, name, w)
        return check_log(subject, name, w)


def cells(repo, model_dir, names):
    failures = 0
    for name in names:
        try: errors = run_cell(repo, model_dir, name)
        except Exception as error: errors = ['CHECKER_EXCEPTION:' + type(error).__name__]
        print('CELL', name, 'RED ' + ','.join(errors) if errors else 'GREEN')
        failures += bool(errors)
    print('CELLS', len(names), 'FAILURES', failures)
    return int(bool(failures))


def stabs(repo):
    survivors = 0
    for key, (source, old, new, cell, neighbour, reason) in STABS.items():
        with tempfile.TemporaryDirectory(prefix='renewal-mutant-261-', dir=HERE) as tmp:
            folder = Path(tmp)
            production = source.startswith('ops/')
            if production:
                # The mutated adapter imports its own sibling production modules and data.
                shutil.copytree(repo / 'ops/server/stend', folder / 'ops/server/stend')
            else:
                for filename in ('reference.py', 'bridge_reference.py', 'renewal-runtime.cjs', 'renewal.schema.json'):
                    shutil.copyfile(HERE / filename, folder / filename)
            path = folder / source
            text = path.read_text()
            if text.count(old) != 1:
                print('STAB', key, 'ANCHOR_NOT_UNIQUE', text.count(old))
                return 2
            path.write_text(text.replace(old, new))
            candidate, control = (folder, None) if production else (repo, folder)
            errors = run_cell(candidate, control, cell)
            neighbor_errors = run_cell(candidate, control, neighbour)
            caught = reason in errors and not any(e.startswith('CHECKER_') for e in errors)
            print('STAB', key, 'CELL', cell, 'NAMED_RED', caught, 'HONEST_NEIGHBOR', not neighbor_errors)
            survivors += not caught or bool(neighbor_errors)
    print('STABS', len(STABS), 'ZHIVYH', survivors)
    honest = cells(repo, HERE, CASES)
    return int(bool(survivors or honest))


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--repo', type=Path, default=ROOT)
    p.add_argument('--model', action='store_true')
    p.add_argument('--stabs', action='store_true')
    p.add_argument('--catalog', action='store_true')
    p.add_argument('--sintaksis', action='store_true')
    p.add_argument('--case', choices=CASES)
    a = p.parse_args()
    if a.catalog:
        for name in CASES: print('CASE', name)
        for name, row in STABS.items(): print('STAB', name, 'CELL', row[3], 'NEIGHBOR', row[4], 'REASON', row[5])
        print('CELLS', len(CASES), 'STABS', len(STABS))
        return 0
    if a.sintaksis:
        jsonschema.Draft202012Validator.check_schema(json.loads((HERE / 'renewal.schema.json').read_text()))
        pattern = json.loads((HERE / 'renewal.schema.json').read_text())['$defs']['urlShape']['pattern']
        embedded = subprocess.run(['node', '-e', 'process.stdout.write(require(process.argv[1]).URL_PATTERN)',
                                   str(HERE / 'renewal-runtime.cjs')], check=True, capture_output=True, text=True)
        if embedded.stdout != pattern:
            print('URL_GRAMMAR_DRIFT')
            return 1
        for path in HERE.glob('*.py'): ast.parse(path.read_text())
        for path in HERE.glob('*.cjs'):
            subprocess.run(['node', '--check', str(path)], check=True)
        for path in HERE.glob('*.sh'):
            subprocess.run(['bash', str(ROOT / 'scripts/validate_std.sh'), 'bash', str(path)],
                           check=True, env=dict(os.environ, SHELLCHECK_OPTS='-x'))
        return 0
    if a.stabs: return stabs(a.repo.resolve())
    return cells(a.repo.resolve(), HERE if a.model else None, (a.case,) if a.case else CASES)


if __name__ == '__main__':
    raise SystemExit(main())
