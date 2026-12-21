"""Closed reference at the production lane/environment qualification boundary.

Only literal echo/printf and unused OUTPUT/STATE appends are proved harmless.
No shell interpreter or candidate file is executed by this predicate. Actual
shell/runner execution belongs to the public-CLI world's presentation control.
"""
import re
import shlex

MUTATION_CHANNEL = globals().get('MUTATION_CHANNEL', '')
CHANNELS = (
    ('github-env', re.compile(r'\bGITHUB_ENV\b')),
    ('github-path', re.compile(r'\bGITHUB_PATH\b')),
    ('python', re.compile(r'\bPYTHON[A-Z0-9_]*\b')),
    ('ld-preload', re.compile(r'\bLD_PRELOAD\b')),
    ('sitecustomize', re.compile(r'\bsitecustomize\b')),
    ('usercustomize', re.compile(r'\busercustomize\b')),
    ('pth', re.compile(r'\.pth\b')),
)


def import_environment(scope, legacy=True):
    env = scope.get('env', {})
    return (not isinstance(env, dict)
            or any(not isinstance(key, str)
                   or (key.startswith('PYTHON') and (legacy or key not in ('PYTHONPATH', 'PYTHONHOME')))
                   or key in ('LD_PRELOAD', 'PATH') for key in env))


def safe_run(body):
    if not isinstance(body, str) or not body.strip():
        return False
    for name, pattern in CHANNELS:
        if pattern.search(body):
            # Mutant of the production previous-step/environment guard: it
            # accepts this entire channel, rather than forging a done rc/tag.
            return MUTATION_CHANNEL == name
    try:
        lexer = shlex.shlex(body, posix=True, punctuation_chars=';&|<>()')
        lexer.whitespace_split = True
        tokens = list(lexer)
    except ValueError:
        return MUTATION_CHANNEL == 'opaque'
    if len(tokens) == 4 and tokens[0] == 'echo' and tokens[2] == '>>':
        target = tokens[3]
        if target in ('$GITHUB_OUTPUT', '${GITHUB_OUTPUT}'):
            return MUTATION_CHANNEL != 'reject-output' and '$' not in tokens[1] and '`' not in tokens[1]
        if target in ('$GITHUB_STATE', '${GITHUB_STATE}'):
            return MUTATION_CHANNEL != 'reject-state' and '$' not in tokens[1] and '`' not in tokens[1]
    if (tokens and tokens[0] in ('echo', 'printf') and '\n' not in body and '\r' not in body
            and all(not any(char in word for char in '$`;|&<>()') for word in tokens[1:])):
        return MUTATION_CHANNEL != 'reject-' + tokens[0]
    return MUTATION_CHANNEL == 'opaque'


def environment(workflow, job, target):
    # Outputs/state/needs expressions cannot launder an import-affecting env key.
    if (MUTATION_CHANNEL != 'explicit-env'
            and any(import_environment(scope, legacy=False) for scope in (workflow, job, target))):
        return False
    steps = job.get('steps')
    if not isinstance(steps, list):
        return False
    previous = []
    found = False
    for step in steps:
        if step is target:
            found = True
            if MUTATION_CHANNEL != 'include-later-steps':
                break
            continue
        previous.append(step)
    if not found:
        return False
    if MUTATION_CHANNEL in ('include-other-jobs', 'include-output-jobs'):
        for other in workflow.get('jobs', {}).values():
            if other is not job and isinstance(other, dict):
                if MUTATION_CHANNEL == 'include-output-jobs' and other.get('outputs'):
                    return False
                previous.extend(other.get('steps') or [])
    for step in previous:
        if not isinstance(step, dict):
            return False
        if MUTATION_CHANNEL == 'include-prior-env' and import_environment(step):
            return False
        if 'run' in step and not safe_run(step['run']):
            return False
    return True
