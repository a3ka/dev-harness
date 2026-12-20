"""Honest integration control, not a second station deployment engine."""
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


def agent_api(api):
    api['command'] = ['node', reference.MOUNT + '/runtime.cjs', 'api', '--', *api['command']]
    return api


def deploy_schema(schema):
    schema['properties']['renewalSecretFile'] = {'$ref': '#/$defs/path'}
    return schema
