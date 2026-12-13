#!/usr/bin/env python3
"""254/v3: configuration witnesses, NOT HTTP/seed/tunnel delivery evidence.

YAML/JSON use standard parsers. Adapter build/env run at the existing intercepted
command seam. Seed inspection deliberately promises only reachable route literals
and lexical phase ordering, not execution, idempotency, or secret non-disclosure.
"""
import argparse
import ast
import copy
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from unittest.mock import patch
import urllib.parse

import jsonschema
import yaml
from regressions import load_module
from image_closure import mount

HERE = Path(__file__).resolve().parent
CASES = ('env-migrations', 'env-bootstrap', 'env-pg18', 'env-api-role',
         'env-export', 'env-checkout', 'env-trusted-proxy', 'robot-seed-structure',
         'same-origin-build', 'external-origin', 'provider-email', 'probe-origins')
# Stub -> one distinguishing cell and a genuinely unaffected neighbour.
MUTATIONS = {
    'missing-migrations': ('env-migrations', 'env-pg18'),
    'missing-migration-url': ('env-bootstrap', 'env-pg18'),
    'pg17-mount': ('env-pg18', 'env-migrations'),
    'superuser-api': ('env-api-role', 'env-pg18'),
    'repo-root-export': ('env-export', 'same-origin-build'),
    'shared-metro-cache': ('env-export', 'same-origin-build'),
    'operator-checkout': ('env-checkout', 'env-pg18'),
    'untrusted-proxy': ('env-trusted-proxy', 'external-origin'),
    'unreachable-seed': ('robot-seed-structure', 'provider-email'),
    'seed-after-browser': ('robot-seed-structure', 'provider-email'),
    'cross-origin-build': ('same-origin-build', 'env-export'),
    'missing-external-origin': ('external-origin', 'env-trusted-proxy'),
    'missing-provider-file': ('provider-email', 'env-pg18'),
    'api-only-probe': ('probe-origins', 'env-pg18'),
}


def controls():
    migration = 'postgres://${PG_USER}:${PG_PASSWORD}@pg:5432/${PG_DB}'
    role = {'MIGRATION_DATABASE_URL': migration, 'ROLE_NAME': '${API_ROLE_NAME}',
            'ROLE_PASSWORD': '${API_ROLE_PASSWORD}'}
    compose = {'services': {
        'bootstrap': {'environment': dict(role), 'volumes': ['${BACK_CHECKOUT}/migrations:/app/migrations:ro']},
        'role-bootstrap': {'environment': dict(role)},
        'pg': {'volumes': ['pgdata:/var/lib/postgresql']},
        'api': {'environment': {'DATABASE_URL': 'postgres://${API_ROLE_NAME}:${API_ROLE_PASSWORD}@pg:5432/${PG_DB}',
                                'NODE_ENV': 'development'},
                'env_file': ['${API_ENV_FILE}', '${EMAIL_ENV_FILE}']}}}
    # Full deployment shape is shared with the public production schema.
    schema = {'type': 'object', 'required': ['apiRoleName', 'apiRolePassword', 'emailEnvFile'],
              'properties': {'apiRoleName': {'type': 'string', 'minLength': 1},
                             'apiRolePassword': {'type': 'string', 'minLength': 1},
                             'emailEnvFile': {'type': 'string', 'pattern': '^/'}}}
    return {'compose': compose, 'schema': schema,
            'source': (HERE / 'environment_model.py').read_text(),
            'adapter': HERE / 'environment_model.py',
            'example': {'backCheckout': '/home/harness/stend-src/Complior-back',
                        'mobCheckout': '/home/harness/stend-src/Complior-mob',
                        'mobileRoot': '/home/harness/stend-src/Complior-mob/mobile'},
            'probe': None}


def bundle(root):
    folder = root / 'ops/server/stend'
    adapter = folder / 'adapter/stend_adapter.py'
    return {'compose': yaml.safe_load((folder / 'compose/docker-compose.candidate.yml').read_text()),
            'schema': json.loads((folder / 'adapter/deploy.schema.json').read_text()),
            'source': adapter.read_text(), 'adapter': adapter,
            'example': json.loads((folder / 'config/deploy.json.example').read_text()),
            'probe': folder / 'probe/login_home.cjs'}


def seed_shape(source):
    tree = ast.parse(source)
    functions = {node.name: node for node in tree.body if isinstance(node, ast.FunctionDef)}
    routes = {'/api/auth/sign-up/email', '/api/auth/send-verification-email', '/api/auth/verify-email'}
    def expand(node, seen=()):
        result = []
        for call in sorted((n for n in ast.walk(node) if isinstance(n, ast.Call)), key=lambda n: (n.lineno, n.col_offset)):
            if isinstance(call.func, ast.Name):
                name = call.func.id
                result.append(name)
                if name in functions and name not in seen:
                    result += expand(functions[name], (*seen, name))
        return result
    main = functions.get('main')
    if main is None:
        return False
    seeds = set()
    for name, function in functions.items():
        if name == 'main':
            continue
        reachable = {name, *expand(function, (name,))}
        literals = {n.value for f in reachable if f in functions
                    for n in ast.walk(functions[f]) if isinstance(n, ast.Constant) and isinstance(n.value, str)}
        if routes <= literals and {'AUTH_EMAIL_CHANNEL', 'synthetic', 'provider', 'AUTH_EMAIL_SINK', 'secretFile'} <= literals:
            seeds.add(name)
    # Independent requests execute phases in I3 order. Only lexical source shape
    # is asserted here; condition truth and finally restoration remain --live.
    calls = []
    for phase in ('stage', 'ready', 'login'):
        for node in ast.walk(main):
            if (isinstance(node, ast.If) and isinstance(node.test, ast.Compare)
                    and isinstance(node.test.left, ast.Name) and node.test.left.id == 'operation'
                    and any(isinstance(c, ast.Constant) and c.value == phase for c in node.test.comparators)):
                for statement in node.body:
                    calls += expand(statement, ('main',))
    return any(name in calls and 'browser' in calls and calls.index(name) < calls.index('browser') for name in seeds)


def deploy(folder):
    return {'version': 1, 'project': 'env254', 'apiUrl': 'http://127.0.0.1:18083',
            'previewUrl': 'https://candidate.example.test/preview', 'apiPort': 18083, 'previewPort': 18084,
            'upstreamFile': str(folder / 'upstream'), 'backCheckout': str(folder / 'back checkout'),
            'mobCheckout': str(folder / 'mob checkout'), 'mobileRoot': str(folder / 'mob checkout/mobile'),
            'chromium': '/usr/bin/chromium', 'evidenceDir': str(folder / 'evidence'),
            'buildDir': str(folder / 'build'), 'image': 'synthetic:env254',
            'pgUser': 'migrator', 'pgPassword': 'fixture-migrator', 'pgDb': 'fixture',
            'apiRoleName': 'narrow_api', 'apiRolePassword': 'fixture-api',
            'emailEnvFile': str(folder / 'private-email.env'),
            'apiEnv': {'ALLOWED_ORIGINS': 'https://preserved.example.test',
                       'AUTH_EMAIL_CHANNEL': 'provider'}}


def observe(data, folder):
    module = load_module(data['adapter'])
    document = deploy(folder)
    targets = [{'back': 'a' * 40, 'mob': 'b' * 40}, {'back': 'c' * 40, 'mob': 'd' * 40}]
    exports = []
    def run(argv, reason, **kwargs):
        if 'export' in argv:
            exports.append((list(argv), kwargs.get('cwd'), dict(kwargs.get('env') or {})))
        return subprocess.CompletedProcess(argv, 0, '', '')
    with patch.object(module, 'run', run, create=True):
        for target in targets:
            module.build(document, target)
    values = module.compose_values(document, targets[0], document['image'])
    environment = module.candidate_environment(document, values)
    return document, values, environment, exports


def check(data, case, folder, mutation=None):
    services = data['compose']['services']
    if case == 'env-migrations':
        mounts = [mount(item) for item in services['bootstrap'].get('volumes', [])]
        return [] if ('${BACK_CHECKOUT}/migrations', '/app/migrations', True, True) in mounts else ['MIGRATIONS_NOT_CHECKOUT_RO']
    if case == 'env-bootstrap':
        url = 'postgres://${PG_USER}:${PG_PASSWORD}@pg:5432/${PG_DB}'
        required = {'MIGRATION_DATABASE_URL': url, 'ROLE_NAME': '${API_ROLE_NAME}', 'ROLE_PASSWORD': '${API_ROLE_PASSWORD}'}
        return [name + ':BOOTSTRAP_ENV' for name in ('bootstrap', 'role-bootstrap')
                if not required.items() <= services[name].get('environment', {}).items()]
    if case == 'env-pg18':
        mounts = [mount(item) for item in services['pg'].get('volumes', [])]
        return [] if any(item[:2] == ('pgdata', '/var/lib/postgresql') for item in mounts) else ['PG18_VOLUME_ROOT']
    if case == 'env-api-role':
        environment = services['api'].get('environment', {})
        errors = []
        if environment.get('DATABASE_URL') != 'postgres://${API_ROLE_NAME}:${API_ROLE_PASSWORD}@pg:5432/${PG_DB}':
            errors.append('API_NOT_NARROW_ROLE')
        if environment.get('NODE_ENV') not in ('development', 'test'):
            errors.append('API_HTTP_NODE_ENV')
        validator = jsonschema.Draft202012Validator(data['schema'])
        document = deploy(folder)
        if not validator.is_valid(document) or any(validator.is_valid({k: v for k, v in document.items() if k != field})
                                                  for field in ('apiRoleName', 'apiRolePassword')):
            errors.append('API_ROLE_SCHEMA')
        return errors
    if case == 'env-checkout':
        example = data['example']
        return [] if all(str(example.get(key, '')).startswith('/home/harness/stend-src/') for key in ('backCheckout', 'mobCheckout')) and example.get('mobileRoot') == example.get('mobCheckout', '') + '/mobile' else ['WRITABLE_STEND_CLONE_REQUIRED']
    if case == 'robot-seed-structure':
        return [] if seed_shape(data['source']) else ['PUBLIC_SEED_BEFORE_BROWSER_MISSING']
    if case == 'probe-origins':
        result = subprocess.run(['node', str(HERE / 'probe_origins.cjs'), str(data['probe']) if data['probe'] else '--control', mutation or 'none'],
                                capture_output=True, text=True, timeout=30)
        if result.returncode not in (0, 1):
            raise RuntimeError('PROBE_ORIGIN_UNMEASURABLE:' + result.stderr)
        return [] if result.returncode == 0 else ['PREVIEW_ORIGIN_NOT_OBSERVED']
    document, values, environment, exports = observe(data, folder)
    if case == 'env-export':
        errors = []
        if len(exports) != 2 or any(cwd != document['mobileRoot'] for _, cwd, _ in exports):
            errors.append('EXPORT_NOT_MOBILE_ROOT')
        caches = [env.get('TMPDIR', '') for _, _, env in exports]
        if len(set(caches)) != 2 or any(not value or not Path(value).is_relative_to(Path(document['buildDir'])) for value in caches):
            errors.append('METRO_CACHE_NOT_PRIVATE')
        return errors
    if case == 'same-origin-build':
        expected = ['http://127.0.0.1:' + str(load_module(data['adapter']).compose_values(document, target, document['image'])['PREVIEW_PORT'])
                    for target in ({'back': 'a' * 40, 'mob': 'b' * 40}, {'back': 'c' * 40, 'mob': 'd' * 40})]
        return [] if len(exports) == 2 and all(env.get('EXPO_PUBLIC_API_MODE') == 'http' and env.get('EXPO_PUBLIC_API_URL') == url
                                              for (_, _, env), url in zip(exports, expected)) else ['BUILD_API_NOT_SAME_ORIGIN']
    if case == 'external-origin':
        origins = set(environment.get('ALLOWED_ORIGINS', '').split(','))
        expected = {'https://candidate.example.test', 'https://preserved.example.test',
                    'http://127.0.0.1:' + str(values['PREVIEW_PORT'])}
        return [] if expected <= origins else ['EXTERNAL_ORIGIN_NOT_ALLOWED']
    if case == 'env-trusted-proxy':
        return [] if environment.get('TRUSTED_PROXIES') else ['CADDY_NOT_TRUSTED']
    if case == 'provider-email':
        validator = jsonschema.Draft202012Validator(data['schema'])
        invalid = dict(document, emailEnvFile='relative/email.env')
        missing = {key: value for key, value in document.items() if key != 'emailEnvFile'}
        files = services['api'].get('env_file', [])
        files = [item.get('path') if isinstance(item, dict) else item for item in files]
        return [] if (validator.is_valid(document) and not validator.is_valid(invalid) and not validator.is_valid(missing)
                      and files == ['${API_ENV_FILE}', '${EMAIL_ENV_FILE}']
                      and values.get('EMAIL_ENV_FILE') == document['emailEnvFile']
                      and environment.get('AUTH_EMAIL_CHANNEL') == 'provider') else ['PROVIDER_PRIVATE_ENV_NOT_WIRED']
    raise ValueError('UNKNOWN_ENV_CELL')


def mutate(data, name):
    data = copy.deepcopy(data)
    services = data['compose']['services']
    if name == 'missing-migrations':
        services['bootstrap']['volumes'] = []
    elif name == 'missing-migration-url':
        del services['role-bootstrap']['environment']['MIGRATION_DATABASE_URL']
    elif name == 'pg17-mount':
        services['pg']['volumes'] = ['pgdata:/var/lib/postgresql/data']
    elif name == 'superuser-api':
        services['api']['environment']['DATABASE_URL'] = 'postgres://${PG_USER}:${PG_PASSWORD}@pg:5432/${PG_DB}'
    elif name == 'operator-checkout':
        data['example']['backCheckout'] = '/home/harness/projects/Complior-back'
    elif name == 'unreachable-seed':
        data['source'] = data['source'].replace('        seed_robot(deploy, config, target)\n', '')
    elif name == 'seed-after-browser':
        data['source'] = data['source'].replace("        seed_robot(deploy, config, target)\n        browser(deploy, config, 'refusal', target)",
                                                "        browser(deploy, config, 'refusal', target)\n        seed_robot(deploy, config, target)")
    elif name == 'missing-provider-file':
        services['api']['env_file'] = ['${API_ENV_FILE}']
    edits = {
        'repo-root-export': ("cwd=deploy['mobileRoot']", "cwd=deploy['mobCheckout']"),
        'shared-metro-cache': ("str(folder / 'tmp')", "'/tmp/shared-metro'"),
        'cross-origin-build': ("'EXPO_PUBLIC_API_URL': candidate_url(values, 'previewUrl')",
                               "'EXPO_PUBLIC_API_URL': candidate_url(values, 'apiUrl')"),
        'missing-external-origin': ("origins += [candidate_url(values, 'previewUrl'), url.scheme + '://' + url.netloc]",
                                    "origins += [candidate_url(values, 'previewUrl')]"),
        'untrusted-proxy': ("    environment['TRUSTED_PROXIES'] = '172.16.0.0/12,127.0.0.1'", "    environment.pop('TRUSTED_PROXIES', None)"),
    }
    if name in edits:
        before, after = edits[name]
        if data['source'].count(before) != 1:
            raise RuntimeError('ENV_MUTATION_ANCHOR:' + name)
        data['source'] = data['source'].replace(before, after)
    return data


def judge(command, name, base):
    entry = Path(command[-1])
    data = bundle(entry.parents[3]) if entry.name == 'stend-avto' else controls()
    with tempfile.TemporaryDirectory(prefix='environment254-', dir=base) as temp:
        return check(data, name, Path(temp))


def selftest():
    failures = 0
    base = Path(os.environ.get('TMPDIR') or '/tmp/dev-harness-verify')
    with tempfile.TemporaryDirectory(prefix='env-controls254-', dir=base) as temp:
        folder = Path(temp)
        original = controls()
        for case in CASES:
            errors = check(original, case, folder)
            failures += bool(errors)
            print('ENV_CONTROL', case, 'GREEN', not errors, ','.join(errors))
        for name, (case, neighbour) in MUTATIONS.items():
            data = mutate(original, name)
            specimen = folder / (name + '.py')
            specimen.write_text(data['source'])
            data['adapter'] = specimen
            red = check(data, case, folder, name)
            green = check(data, neighbour, folder, name)
            failures += not (red and not green)
            print('ENV_STAB', name, 'CASE', case, 'NAMED_RED', bool(red), 'HONEST_NEIGHBOR', not green, ','.join(red + green))
        equivalent = copy.deepcopy(original)
        equivalent['compose']['services']['bootstrap']['volumes'] = [
            {'type': 'bind', 'source': '${BACK_CHECKOUT}/migrations', 'target': '/app/migrations', 'read_only': True}]
        equivalent['compose']['services']['api']['env_file'] = [{'path': '${API_ENV_FILE}'}, {'path': '${EMAIL_ENV_FILE}'}]
        equivalent['source'] = equivalent['source'].replace('seed_robot', 'provision_account').replace("'login'", '"login"')
        specimen = folder / 'equivalent.py'
        specimen.write_text(equivalent['source'])
        equivalent['adapter'] = specimen
        for case in CASES:
            errors = check(equivalent, case, folder)
            failures += bool(errors)
            print('ENV_EQUIVALENT', case, 'GREEN', not errors, ','.join(errors))
    print('ENVIRONMENT_FAILURES', failures)
    return int(bool(failures))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--selftest', action='store_true')
    parser.add_argument('--repo', type=Path)
    args = parser.parse_args()
    if args.selftest:
        return selftest()
    if not args.repo:
        parser.error('--repo or --selftest required')
    failures = 0
    base = Path(os.environ.get('TMPDIR') or '/tmp/dev-harness-verify')
    for case in CASES:
        errors = judge(['bash', str(args.repo.resolve() / 'ops/server/user/stend-avto')], case, base)
        failures += bool(errors)
        print('CELL', case, 'RED ' + ','.join(errors) if errors else 'GREEN')
    return int(bool(failures))


if __name__ == '__main__':
    raise SystemExit(main())
