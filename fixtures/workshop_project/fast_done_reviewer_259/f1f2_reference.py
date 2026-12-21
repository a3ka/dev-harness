"""Finite F1 reference predicates, installed outside the candidate repository.

This is a reference for the presented script-directory/PYTHONPATH cases, not a
new production registration policy or a proof about arbitrary Python packages.
"""
import os
import subprocess
import sys

MUTATION = globals().get('MUTATION', '')


def imports(repo, head, path):
    env = {k: v for k, v in os.environ.items() if not k.startswith('GIT_')}
    env.update(GIT_CONFIG_GLOBAL='/dev/null', GIT_CONFIG_SYSTEM='/dev/null')
    result = subprocess.run(['git', '-C', str(repo), 'ls-tree', '-r', '-z', '--name-only', head],
                            env=env, capture_output=True, check=True)
    directory = path.rsplit('/', 1)[0] + '/'
    for raw in result.stdout.split(b'\0'):
        name = raw.decode()
        if not name.startswith(directory):
            continue
        relative = name[len(directory):]
        module = relative.split('/', 1)[0].split('.', 1)[0]
        if MUTATION.endswith('-f1-shadow-' + module):
            continue
        if module in sys.stdlib_module_names or module in ('sitecustomize', 'usercustomize'):
            return False
    return True


def environment(workflow, job, step):
    # Reject import-affecting env at its own scope, even when a lower scope has
    # unrelated variables. This is intentionally not an env substring search.
    for scope, source in (('workflow', workflow), ('job', job), ('step', step)):
        if MUTATION.endswith('-f1-env-' + scope):
            continue
        env = source.get('env', {})
        if not isinstance(env, dict) or any(key in env for key in ('PYTHONPATH', 'PYTHONHOME')):
            return False
    return True
