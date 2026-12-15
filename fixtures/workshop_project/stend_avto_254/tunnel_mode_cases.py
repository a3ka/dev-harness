#!/usr/bin/env python3
"""254/Б1: execute the tunnel entrypoint; only cloudflared is synthetic.

The complete ordinary-permission domain is 0000..0777: all owner digits and
all 64 group/other combinations. 0700 is private, not a negative input.
No content/type/readability rule is added to И11's permission obligation.
The fake cloudflared never reads the token or contacts Cloudflare. Adapter
parity calls the real check_tunnel, not a reimplementation of its predicate.
"""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

from regressions import load_module

HERE = Path(__file__).resolve().parent
MODES = tuple(range(0o1000))
PRIVATE_MODES = (0o400, 0o600, 0o700)
CONTROL = 'tunnel-token-private-modes'
INPUTS = {
    'tunnel-token-other-read': (0o400, 0o600, 0o604, 0o640, 0o644),
    'tunnel-token-other-write': (0o400, 0o600, 0o602, 0o606, 0o620, 0o660),
    'tunnel-token-mode-matrix': MODES,
    'tunnel-token-mode-parity': MODES,
    CONTROL: PRIVATE_MODES,
}
CASES = tuple(name for name in INPUTS if name != CONTROL)
# Code owns the distinguishing input and the honest, executable neighbour.
MUTATIONS = {
    'tunnel-token-group-only': ('tunnel-token-other-read', CONTROL),
    'tunnel-token-other-only': ('tunnel-token-mode-matrix', CONTROL),
    'tunnel-token-mask-007': ('tunnel-token-mode-parity', CONTROL),
    'tunnel-token-owner-only': ('tunnel-token-other-write', CONTROL),
}
PREDICATE = 'if (( (8#$mode & 8#077) != 0 )); then'
EDITS = {
    'tunnel-token-group-only': 'if [[ "$mode" == *[1-7][0-7] ]]; then',
    'tunnel-token-other-only': 'if [[ "$mode" == *[1-7] ]]; then',
    'tunnel-token-mask-007': 'if (( (8#$mode & 8#007) != 0 )); then',
    'tunnel-token-owner-only': 'if [[ "$(stat -c %u -- "$token_file")" != "$(id -u)" ]]; then',
}
DENIAL = 'ОТКАЗ: файл токена tunnel доступен не только владельцу\n'


def check(script, adapter, name, folder):
    # Freeze all expected classifications/argv before invoking either subject.
    expected = tuple((mode, not bool(mode & 0o077)) for mode in INPUTS[name])
    token = folder / 'token'
    token.write_bytes(b'synthetic-tunnel-token-254\n')
    token.chmod(0o600)
    deploy = {'tunnelId': 'tunnel-synthetic-254', 'tunnelTokenFile': str(token)}
    config = folder / 'deploy.json'
    config.write_text(json.dumps(deploy))
    launch = folder / 'cloudflared-launch.json'
    argv = ['tunnel', '--no-autoupdate', '--token-file', str(token), 'run', deploy['tunnelId']]
    tools = folder / 'bin'
    tools.mkdir()
    fake = tools / 'cloudflared'
    fake.write_text('#!' + sys.executable + '\n'
                    'import json, os, sys\n'
                    'from pathlib import Path\n'
                    'Path(os.environ["TUNNEL_TEST_LAUNCH"]).write_text(json.dumps(sys.argv[1:]))\n')
    fake.chmod(0o755)
    env = {**os.environ, 'PATH': str(tools) + ':/usr/bin:/bin',
           'STEND_AVTO_DEPLOY': str(config), 'TUNNEL_TEST_LAUNCH': str(launch)}
    module = load_module(adapter) if name == 'tunnel-token-mode-parity' else None
    errors = []
    for mode, private in expected:
        token.chmod(mode)
        launch.unlink(missing_ok=True)
        result = subprocess.run(['bash', str(script)], env=env, cwd=folder,
                                capture_output=True, text=True, timeout=15)
        launched = launch.exists()
        prefix = f'TUNNEL_TOKEN_MODE_{mode:04o}_'
        if private:
            if result.returncode != 0 or result.stdout or result.stderr:
                errors.append(prefix + 'PRIVATE_LAUNCH_REQUIRED')
            if not launched or json.loads(launch.read_text()) != argv:
                errors.append(prefix + 'CLOUDFLARED_ARGV_REQUIRED')
        else:
            if result.returncode != 2 or result.stdout or result.stderr != DENIAL:
                errors.append(prefix + 'NEEDS_ENV_REQUIRED')
            if launched:
                errors.append(prefix + 'CLOUDFLARED_STARTED')
        if module is not None:
            accepted = True
            try:
                module.check_tunnel(dict(deploy))
            except module.NeedsEnv:
                accepted = False
            if accepted != private:
                errors.append(prefix + 'ADAPTER_PRIVATE_PREDICATE_REQUIRED')
            if accepted != (result.returncode == 0 and launched):
                errors.append(prefix + 'ADAPTER_TUNNEL_PARITY_REQUIRED')
    return errors


def judge(command, name, base):
    entry = Path(command[-1])
    if entry.name == 'stend-avto':
        root = entry.parents[3] / 'ops/server/stend'
        script, adapter = root / 'tunnel/stend-avto-tunnel', root / 'adapter/stend_adapter.py'
    else:
        script, adapter = HERE / 'tunnel_mode_model.sh', HERE / 'tunnel_mode_model.py'
    with tempfile.TemporaryDirectory(prefix='tunnel-mode254-', dir=base) as temp:
        return check(script, adapter, name, Path(temp))


def catalog():
    print('TUNNEL_MODES', len(MODES), 'DOMAIN', '0000..0777', 'MASK', '0077')
    print('TUNNEL_CONTROL', CONTROL, 'MODES', ','.join(f'{mode:04o}' for mode in PRIVATE_MODES))
    for name, (case, neighbour) in MUTATIONS.items():
        print('TUNNEL_STAB', name, 'CASE', case, 'NEIGHBOUR', neighbour)
    print('TUNNEL_STABS', len(MUTATIONS))


def selftest():
    failures = 0
    base = Path(os.environ.get('TMPDIR') or '/tmp/dev-harness-verify')
    source = (HERE / 'tunnel_mode_model.sh').read_text()
    adapter = HERE / 'tunnel_mode_model.py'
    with tempfile.TemporaryDirectory(prefix='tunnel-stabs254-', dir=base) as temp:
        root = Path(temp)
        for name, (case, neighbour) in MUTATIONS.items():
            if source.count(PREDICATE) != 1:
                raise RuntimeError('TUNNEL_MUTATION_ANCHOR:' + name)
            script = root / (name + '.sh')
            script.write_text(source.replace(PREDICATE, EDITS[name]))
            red_folder, green_folder = root / (name + '-red'), root / (name + '-green')
            red_folder.mkdir()
            green_folder.mkdir()
            red = check(script, adapter, case, red_folder)
            green = check(script, adapter, neighbour, green_folder)
            failures += not (red and not green)
            print('TUNNEL_STAB', name, 'CASE', case, 'NAMED_RED', bool(red),
                  'HONEST_NEIGHBOR', not green, 'ERRORS', ','.join(red),
                  'NEIGHBOR_ERRORS', ','.join(green))
    print('TUNNEL_STABS', len(MUTATIONS), 'ZHIVYH', failures)
    return int(bool(failures))
