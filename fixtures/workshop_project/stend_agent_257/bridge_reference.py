#!/usr/bin/env python3
"""Synthetic stand adapter solely for exercising the integration oracle."""
import json
from pathlib import Path
import subprocess

DEFECT = None


class NeedsEnv(Exception):
    pass


class PhaseFailed(Exception):
    pass


def compose_values(deploy, target, image):
    folder = Path(deploy['buildDir']) / (target['back'][:12] + target['mob'][:12])
    return {'PROJECT': deploy['project'] + '-candidate', 'WEB_DIR': str(folder / 'web'),
            'API_PORT': 19181}


def candidate_url(values, key):
    return 'http://127.0.0.1:' + str(values['API_PORT'])


def invoke(deploy, target, operation):
    if DEFECT == 'skip':
        return
    values = compose_values(deploy, target, deploy['image'])
    folder = Path(values['WEB_DIR']).parent
    folder.mkdir(parents=True, exist_ok=True)
    profile = json.loads(Path(deploy['agentConfigFile']).read_text())
    profile.update(candidateDir=str(folder), composeFile=str(folder / 'compose.candidate.yml'),
                   project=values['PROJECT'], backendUrl=candidate_url(values, 'apiUrl'))
    path = folder / 'agent-config.json'
    path.write_text(json.dumps(profile))
    path.chmod(0o600)
    result = subprocess.run(['python3', '/synthetic/ops/server/stend/agent/stend_agent.py', operation,
                             '--config', str(path)], capture_output=True, text=True, timeout=120)
    if result.returncode == 2:
        if DEFECT == 'swallow-needs-env':
            return
        raise NeedsEnv()
    if result.returncode:
        if DEFECT == 'swallow-failed':
            return
        raise PhaseFailed()


def stage(deploy, target, image):
    if deploy.get('agentConfigFile') or DEFECT == 'force-enabled':
        invoke(deploy, target, 'prepare')


def ready(deploy, target):
    if deploy.get('agentConfigFile'):
        invoke(deploy, target, 'probe')
