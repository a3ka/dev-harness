"""254 installed I7 seam; synthetic HOME, no service manager or real build.

The only intercepted command is the first build checkout (named BUILD_FAILED).
Source discovery/fetch still uses real Git. Deployment delivery is read from the
installed unit/example, never inherited from the author's shell. The deploy
cell repairs executable bits ONLY in its disposable world to distinguish B1/2
from B1/1; the executable cell does not repair them.
"""
import configparser
import json
import os
from pathlib import Path
import shlex
import shutil
import tempfile

HERE = Path(__file__).resolve().parent
CASES = ('installed-executables', 'installed-deploy-environment')
MUTATIONS = {
    'installed-adapter-no-exec': ('installed-executables', 'installed-deploy-environment'),
    'installed-no-deploy-delivery': ('installed-deploy-environment', 'installed-executables'),
}


def service_values(path):
    # Standard INI reader, not a validator for arbitrary systemd syntax.
    # The fixture exercises the trusted canonical unit and its env directives.
    parser = configparser.ConfigParser(interpolation=None, strict=False)
    parser.optionxform = str
    parser.read(path)
    return parser['Service']


def service_shape(data):
    # Environment delivery may vary; all pre-existing canonical bytes remain.
    return b''.join(line for line in data.splitlines(keepends=True)
                    if not line.startswith((b'Environment=', b'EnvironmentFile=')))


def relocate(value, home):
    # systemd expands %h, NOT shell variables such as $HOME in Environment=.
    return value.replace('%h', str(home)).replace('/home/harness', str(home))


def service_environment(unit, runtime, home):
    values = service_values(unit)
    environment = {}
    for item in shlex.split(values.get('Environment', '')):
        key, value = item.split('=', 1)
        environment[key] = relocate(value, home)
    for item in shlex.split(values.get('EnvironmentFile', '')):
        path = Path(relocate(item.removeprefix('-'), home))
        if not path.is_relative_to(home):
            raise RuntimeError('FIXTURE_ENVIRONMENT_FILE_OUTSIDE_HOME')
        # Operator copies the delivered sample; never synthesize its contents.
        examples = list(runtime.rglob(path.name + '.example'))
        if not path.exists() and len(examples) == 1:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(relocate(examples[0].read_text(), home))
        if not path.exists():
            if item.startswith('-'):
                continue
            return environment
        for line in path.read_text().splitlines():
            if line.strip() and not line.lstrip().startswith('#'):
                key, value = line.split('=', 1)
                words = shlex.split(value)
                environment[key] = words[0] if words else ''
    return environment


def model_install(home, runtime, bins, units, mutation):
    runtime.mkdir(parents=True)
    bins.mkdir(parents=True)
    units.mkdir(parents=True)
    for source, target in (('reference.py', 'stend_avto.py'),
                           ('protocol.schema.json', 'protocol.schema.json'),
                           ('installed_adapter_model.py', 'adapter/stend_adapter.py')):
        destination = runtime / target
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(HERE / source, destination)
    (runtime / 'adapter/stend_adapter.py').chmod(
        0o644 if mutation == 'installed-adapter-no-exec' else 0o755)
    entry = bins / 'stend-avto'
    entry.write_text('#!/usr/bin/env bash\nexport STEND_AVTO_CONFIG="$3"\nexec python3 -B "$HOME/.local/state/dev-harness/stend/stend_avto.py" "$@"\n')
    entry.chmod(0o755)
    config = runtime / 'config'
    config.mkdir()
    (config / 'stend.json.example').write_text(json.dumps({
        'version': 1, 'stateDir': str(home / 'state'),
        'back': str(home / 'back'), 'mob': str(home / 'mob'),
        'adapter': str(runtime / 'adapter/stend_adapter.py'),
        'previewUrl': 'https://preview.example.test', 'apiUrl': 'https://api.example.test',
        'email': 'fixture@example.test', 'credentialRef': 'private-fixture',
        'secretFile': str(home / 'secret')}))
    (config / 'deploy.json.example').write_text(json.dumps({'version': 1}))
    unit = (HERE / 'stend-avto.service').read_text()
    if mutation == 'equivalent-env-file':
        (config / 'stend.env.example').write_text(
            f'STEND_AVTO_DEPLOY="{home}/.config/dev-harness/stend-deploy.json"\n')
        unit += 'EnvironmentFile=%h/.config/dev-harness/stend.env\n'
    elif mutation != 'installed-no-deploy-delivery':
        unit += 'Environment="STEND_AVTO_DEPLOY=%h/.config/dev-harness/stend-deploy.json"\n'
    (units / 'stend-avto.service').write_text(unit)


def judge(command, name, base, mutation=None):
    from probe import World, put, run
    with tempfile.TemporaryDirectory(prefix='installed254-', dir=base) as temp:
        folder = Path(temp)
        world = World(folder)
        world.merge('back')
        home = folder / 'home'
        runtime = home / '.local/state/dev-harness/stend'
        bins = home / 'bin'
        units = home / '.config/systemd/user'
        env = dict(world.env, OPS_SERVER_BIN_DST=str(bins),
                   OPS_SERVER_STEND_DST=str(runtime), OPS_SERVER_STEND_UNIT_DST=str(units))
        if Path(command[-1]).name == 'stend-avto':
            repo = Path(command[-1]).parents[3]
            result = run(['bash', repo / 'ops/server/install.sh', 'stend-avto'], env=env, check=False)
            if result.returncode:
                return ['INSTALLED_SETUP_FAILED']
        else:
            model_install(home, runtime, bins, units, mutation)
        config = json.loads(relocate((runtime / 'config/stend.json.example').read_text(), home))
        # Operator-owned values are the same real independent Git world as old cells.
        config.update({key: world.config[key] for key in ('stateDir', 'back', 'mob', 'secretFile')})
        adapter = Path(config['adapter'])
        if not adapter.is_relative_to(home) or not adapter.is_file():
            return ['INSTALLED_SAMPLE_ADAPTER_MISSING']
        if name == 'installed-deploy-environment':
            adapter.chmod(adapter.stat().st_mode | 0o100)
        config_path = home / '.config/dev-harness/stend.json'
        config_path.parent.mkdir(parents=True, exist_ok=True)
        put(config_path, config)
        deployed = json.loads(relocate((runtime / 'config/deploy.json.example').read_text(), home))
        # Valid private operator inputs; no Docker/browser is needed to reach build.
        for key in ('backCheckout', 'mobCheckout'):
            if key in deployed:
                deployed[key] = world.config['back' if key == 'backCheckout' else 'mob']
        delivery = service_environment(units / 'stend-avto.service', runtime, home)
        env.update(delivery)
        if name == 'installed-executables':
            env['STEND_AVTO_DEPLOY'] = str(home / '.config/dev-harness/stend-deploy.json')
        # Also provision the documented conventional config-file locations so a
        # runtime/config based delivery need not use systemd Environment at all.
        destinations = {home / '.config/dev-harness/stend-deploy.json', runtime / 'deploy.json',
                        runtime / 'config/deploy.json'}
        if env.get('STEND_AVTO_DEPLOY'):
            destinations.add(Path(env['STEND_AVTO_DEPLOY']))
        for destination in destinations:
            if not destination.is_relative_to(home):
                raise RuntimeError('FIXTURE_DEPLOY_OUTSIDE_HOME')
            destination.parent.mkdir(parents=True, exist_ok=True)
            put(destination, deployed)
            destination.chmod(0o600)
        # Stop exactly at the external build boundary after load_deploy/config.
        # All discovery Git commands remain real; checkout must not touch a repo.
        real_git = shutil.which('git')
        tool = folder / 'boundary-tools/git'
        tool.write_text('#!/usr/bin/env python3\nimport os,sys\nfrom pathlib import Path\nif "checkout" in sys.argv:\n    Path(__file__).parent.parent.joinpath("build-entered").write_text("checkout\\n")\n    raise SystemExit(1)\nos.execv(' + repr(real_git) + ', [' + repr(real_git) + '] + sys.argv[1:])\n')
        tool.chmod(0o755)
        before = {path: path.read_bytes() for path in
                  (folder / 'active.json', folder / 'active-db',
                   folder / 'state/preview.json', folder / 'state/checkpoint.json')}
        result = run(['bash', bins / 'stend-avto', 'reconcile', '--config', config_path],
                     env=env, cwd=folder, check=False)
        errors = []
        if name == 'installed-executables':
            # Files used via an interpreter (node/python/bash argv) need read,
            # not x. The adapter and service entry are directly executable.
            for executable in (adapter, bins / 'stend-avto'):
                if not executable.stat().st_mode & 0o100 or not os.access(executable, os.X_OK):
                    errors.append('INSTALLED_NOT_EXECUTABLE_' + executable.name)
        if (result.returncode, result.stdout, result.stderr) != (1, 'RED: BUILD_FAILED\n', ''):
            errors.append('INSTALLED_SEAM_' + name.upper().replace('-', '_'))
        if not (folder / 'build-entered').is_file():
            errors.append('INSTALLED_BUILD_NOT_REACHED')
        if any(path.read_bytes() != data for path, data in before.items()):
            errors.append('INSTALLED_FAILED_BUILD_CHANGED_RELEASE')
        if (folder / 'forbidden-effects').exists():
            errors.append('INSTALLED_EXTERNAL_BOUNDARY_BYPASSED')
        return errors
