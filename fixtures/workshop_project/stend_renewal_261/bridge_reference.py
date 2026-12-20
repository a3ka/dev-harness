"""Honest integration control, fed the original stand-entry, never production output."""
from copy import deepcopy
from pathlib import Path
import subprocess
import reference


def stage(adapter, deploy, target, image):
    if deploy.get('agentConfigFile') and not deploy.get('renewalSecretFile'):
        raise adapter.NeedsEnv('renewalSecretFile')
    if not deploy.get('renewalSecretFile'):
        return adapter.stage(deploy, target, image)
    values = adapter.compose_values(deploy, target, image)
    folder = Path(values['WEB_DIR']).parent
    folder.mkdir(parents=True, exist_ok=True)
    base = folder / 'compose.candidate.yml'
    base.write_text(adapter.render(adapter.COMPOSE_SOURCE.read_text(), values))
    if deploy.get('agentConfigFile'):
        adapter.check_agent_profile(deploy)
    try:
        reference.prepare({'version': 1, 'candidateDir': str(folder), 'composeFile': str(base),
                           'secretFile': deploy['renewalSecretFile']})
    except reference.Refusal as error:
        if error.rc == 2:
            raise adapter.NeedsEnv('renewalSecretFile') from None
        raise adapter.PhaseFailed('STAGE_FAILED') from None
    result = subprocess.run(['docker', 'compose', '--project-name', values['PROJECT'],
        '--file', str(base), '--file', str(folder / 'compose.renewal.yml'), 'up', '--detach'],
        capture_output=True, text=True, timeout=1800)
    if result.returncode:
        raise adapter.PhaseFailed('STAGE_FAILED')
    if deploy.get('agentConfigFile'):
        adapter.invoke_agent(deploy, values, 'prepare')


def agent_api(original, plan):
    api = deepcopy(original)
    renewal = plan['services']['api']
    api['command'] = ['node', reference.MOUNT + '/runtime.cjs', 'api', '--', *original['command']]
    api['user'] = renewal['user']
    api['secrets'] = deepcopy(renewal['secrets'])
    api['volumes'] = deepcopy(renewal['volumes']) + api['volumes']
    api['depends_on'] = deepcopy(renewal['depends_on'])
    return api


def compose(config, *args):
    argv = ['docker', 'compose', '--project-name', config['project'], '--file', config['composeFile'],
            '--file', str(Path(config['candidateDir']) / 'compose.renewal.yml'),
            '--file', str(Path(config['candidateDir']) / 'compose.agent.yml'), *args]
    subprocess.run(argv, capture_output=True, text=True, timeout=config['timeoutSeconds'])


def deploy_schema(original):
    schema = deepcopy(original)
    schema['properties']['renewalSecretFile'] = {'$ref': '#/$defs/path'}
    return schema
