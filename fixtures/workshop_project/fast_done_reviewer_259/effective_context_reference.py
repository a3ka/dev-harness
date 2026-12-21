"""Finite reference for the arbitration's effective launch context (F1).

Independent of production predicates, of the old shlex run parser and of
previous_steps_reference: closed forms are standard JSON Schema (Draft 2020-12),
YAML loss is read from PyYAML events/nodes before any dictionary exists, and the
run body is a whole-source regular grammar (no tokenizer that drops quotes).

GUARDS are the reference's refusals. WAIVE removes exactly the guard of that
name (a "second writer" cannot hide behind another rejecting guard: every
refusal cell is rejected by exactly one guard). OVER holds plausible
over-rejections; WAIVE selects exactly one of them. The module never fabricates
a CLI return code, a tag or a witness.
"""
import ast
import os
import re
import subprocess

import yaml
from jsonschema import Draft202012Validator

WAIVE = globals().get('WAIVE', '')
ACTION_CANON = tuple(globals().get('ACTION_CANON', ()))

ID = r'^[A-Za-z_][A-Za-z0-9_-]*$'
LITERAL = {'type': 'string', 'pattern': r'^[^\x00-\x1f\x7f$`]*$'}
SHELLS = ['bash', 'sh']
PREFIX_KEYS = ('name', 'id', 'run', 'shell', 'working-directory', 'env', 'if', 'continue-on-error', 'timeout-minutes')
ACTION_KEYS = ('uses', 'name', 'id', 'with')
WORKFLOW_KEYS = ('name', 'on', 'run-name', 'jobs', 'env', 'defaults', 'permissions', 'concurrency')
# strategy is listed here so that the separate job-strategy guard owns its refusal.
JOB_KEYS = ('name', 'if', 'runs-on', 'needs', 'steps', 'env', 'defaults', 'continue-on-error',
            'timeout-minutes', 'permissions', 'concurrency', 'outputs', 'strategy')
REF = '${{ github.event.pull_request.head.sha || github.sha }}'

# Whole-source run grammar: one builtin call, whole line consumed.
ATOM = r"[A-Za-z0-9_./:=,+@%\-]+"
CONTENT = r"[A-Za-z0-9_./:=,+@% \-]+"
WORD = r"(?:" + ATOM + r"|'" + CONTENT + r"'|\"" + CONTENT + r"\")"
SEP = r"[ \t]+"
ARGS = WORD + r"(?:" + SEP + WORD + r")*"
KEY = r"[A-Za-z_][A-Za-z0-9_]*"
PAYLOAD = (r"(?:" + KEY + r"=[A-Za-z0-9_./:=,+@%\-]*|'" + KEY + r"=[A-Za-z0-9_./:=,+@% \-]*'|\""
           + KEY + r"=[A-Za-z0-9_./:=,+@% \-]*\")")
OPERAND = r"\"\$(?:GITHUB_OUTPUT|GITHUB_STATE|\{GITHUB_OUTPUT\}|\{GITHUB_STATE\})\""
FORMS = (re.compile(r"echo" + SEP + r"(?P<args>" + ARGS + r")"),
         re.compile(r"printf" + SEP + r"'%s\\n'" + SEP + r"(?P<args>" + ARGS + r")"),
         re.compile(r"echo" + SEP + r"(?P<args>" + PAYLOAD + r")" + SEP + r">>" + SEP + OPERAND))


def valid(specification, instance):
    return Draft202012Validator(specification).is_valid(instance)


def closed(allowed):
    return {'type': 'object', 'propertyNames': {'enum': list(allowed)}}


def run_ok(body):
    if not isinstance(body, str):
        return False
    for form in FORMS:
        found = form.fullmatch(body)
        if found:
            words = [word.group().strip('\'"') for word in re.finditer(WORD, found.group('args'))]
            return bool(words) and not any(word.startswith(('-', '::')) for word in words)
    return False


def loss(raw):
    """What the YAML parser would silently resolve before safe_load."""
    found = set()
    try:
        for event in yaml.parse(raw):
            if isinstance(event, yaml.AliasEvent) or getattr(event, 'anchor', None):
                found.add('graph')
            if getattr(event, 'tag', None):
                found.add('tag')

        def visit(node):
            if isinstance(node, yaml.MappingNode):
                labels = [key.value for key, _ in node.value if isinstance(key, yaml.ScalarNode)]
                if len(labels) != len(set(labels)):
                    found.add('duplicate')
                if '<<' in labels:
                    found.add('graph')
                for _, value in node.value:
                    visit(value)
            elif isinstance(node, yaml.SequenceNode):
                for value in node.value:
                    visit(value)
        visit(yaml.compose(raw))
    except yaml.YAMLError:
        found.add('invalid')
    return found


class Context:
    def __init__(self, raw, workflow, job, target):
        self.raw, self.job, self.target = raw, job, target
        self.workflow = {('on' if key is True else key): value for key, value in workflow.items()}
        steps = job.get('steps')
        self.steps = steps if isinstance(steps, list) else []
        places = [index for index, step in enumerate(self.steps) if step is target]
        self.index = places[0] if len(places) == 1 else None
        self.prefix = self.steps[:self.index] if self.index is not None else []
        self.later = self.steps[self.index + 1:] if self.index is not None else []
        self.runs = [step for step in self.prefix if isinstance(step, dict) and 'run' in step]
        self.actions = [step for step in self.prefix if isinstance(step, dict) and 'run' not in step and 'uses' in step]
        self.found = loss(raw)

    def defaults(self, scope):
        defaults = scope.get('defaults')
        run = defaults.get('run') if isinstance(defaults, dict) else None
        return run if isinstance(run, dict) else {}

    def effective(self, step, field, builtin):
        """(origin, value) of the inherited field for one executed run step."""
        if field in step:
            return 'step', step[field]
        if field in self.defaults(self.job):
            return 'job', self.defaults(self.job)[field]
        if field in self.defaults(self.workflow):
            return 'workflow', self.defaults(self.workflow)[field]
        return 'builtin', builtin

    def executed(self):
        return self.runs + [self.target]

    def triggers(self):
        value = self.workflow.get('on')
        if isinstance(value, str):
            return {value}
        return {name for name in value if isinstance(name, str)} if isinstance(value, (list, dict)) else set()

    def members(self):
        return [step for step in self.actions if step['uses'] in ACTION_CANON]


def default_shell(origin):
    return lambda c: all(c.effective(s, 'shell', 'bash')[0] != origin or valid({'enum': SHELLS}, c.effective(s, 'shell', 'bash')[1])
                         for s in c.executed())


def each(field, specification):
    return lambda c: all(field not in step or valid(specification, step[field]) for step in c.runs)


def check_source(repo, head, runner, source):
    """No module the runner imports (lazy imports included) is shadowed in its own directory at H."""
    if WAIVE == 'import-source':
        return True
    names = set()
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Import):
            names.update(alias.name.split('.')[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module and not node.level:
            names.add(node.module.split('.')[0])
    env = {key: value for key, value in os.environ.items() if not key.startswith('GIT_')}
    env.update(GIT_CONFIG_GLOBAL='/dev/null', GIT_CONFIG_SYSTEM='/dev/null')
    listing = subprocess.run(['git', '-C', str(repo), 'ls-tree', '-r', '-z', '--name-only', head],
                             env=env, capture_output=True, check=True).stdout
    directory = runner.rsplit('/', 1)[0] + '/'
    for raw in listing.split(b'\0'):
        name = raw.decode()
        if name.startswith(directory) and name[len(directory):].split('/', 1)[0].split('.', 1)[0] in names:
            return False
    return True


CHECKOUT_WITH = {'type': 'object', 'additionalProperties': False, 'properties': {
    'ref': {'enum': [REF]}, 'fetch-depth': {'enum': [0, 1, '0', '1']},
    'clean': {'enum': [True, 'true']}, 'persist-credentials': {'enum': [False, 'false']}}}
# The default checkout of a pull_request event is the merge commit, not H: ref is required unless push alone triggers.
CHECKOUT_WITH_REF = dict(CHECKOUT_WITH, required=['ref'])
EMPTY = {'type': 'object', 'maxProperties': 0}

GUARDS = (
    ('yaml-duplicate', lambda c: 'duplicate' not in c.found),
    ('yaml-graph', lambda c: 'graph' not in c.found),
    ('yaml-tag', lambda c: 'tag' not in c.found),
    ('workflow-keys', lambda c: valid(closed(WORKFLOW_KEYS), c.workflow)),
    ('job-keys', lambda c: valid(closed(JOB_KEYS), c.job)),
    ('job-strategy', lambda c: 'strategy' not in c.job),
    ('job-runs-on', lambda c: valid({'enum': ['ubuntu-latest']}, c.job.get('runs-on'))),
    ('target-keys', lambda c: valid(closed(PREFIX_KEYS), c.target)),
    ('defaults-type', lambda c: all(isinstance(s.get('defaults', {}), dict) and isinstance(s.get('defaults', {}).get('run', {}), dict)
                                    for s in (c.workflow, c.job))),
    ('defaults-keys', lambda c: all(valid(closed(('run',)), s['defaults']) and valid(closed(('shell', 'working-directory')), c.defaults(s))
                                    for s in (c.workflow, c.job) if isinstance(s.get('defaults'), dict))),
    ('env-workflow', lambda c: valid(EMPTY, c.workflow.get('env', {}))),
    ('env-job', lambda c: valid(EMPTY, c.job.get('env', {}))),
    ('env-target', lambda c: valid(EMPTY, c.target.get('env', {}))),
    ('needs', lambda c: 'needs' not in c.job or valid({'anyOf': [
        {'type': 'string', 'pattern': ID},
        {'type': 'array', 'items': {'type': 'string', 'pattern': ID}, 'uniqueItems': True}]}, c.job['needs'])),
    ('position', lambda c: c.index is not None and (c.target.get('name') is None or
                                                    sum(isinstance(s, dict) and s.get('name') == c.target['name'] for s in c.steps) == 1)),
    ('ids', lambda c: len([s['id'] for s in c.steps if isinstance(s, dict) and isinstance(s.get('id'), str)])
                      == len({s['id'] for s in c.steps if isinstance(s, dict) and isinstance(s.get('id'), str)})),
    ('prefix-shape', lambda c: all(isinstance(s, dict) and ('run' in s or 'uses' in s) for s in c.prefix)),
    ('prefix-keys', lambda c: all(valid(closed(PREFIX_KEYS), s) for s in c.runs)),
    ('prefix-name', each('name', {'allOf': [LITERAL, {'minLength': 1}]})),
    ('prefix-id', each('id', {'type': 'string', 'pattern': ID})),
    ('prefix-env', each('env', {'type': 'object', 'additionalProperties': False, 'properties': {'PYTHONPATH': LITERAL}})),
    ('prefix-if', each('if', {'anyOf': [{'type': 'boolean'}, {'enum': ['true', 'false', '${{ true }}', '${{ false }}']}]})),
    ('prefix-continue', each('continue-on-error', {'const': False})),
    ('prefix-timeout', each('timeout-minutes', {'type': 'integer', 'minimum': 1, 'maximum': 360})),
    ('prefix-shell', each('shell', {'enum': SHELLS})),
    ('prefix-cwd', each('working-directory', {'const': '.'})),
    ('default-shell-workflow', default_shell('workflow')),
    ('default-shell-job', default_shell('job')),
    ('default-cwd', lambda c: all(c.effective(s, 'working-directory', '.')[0] not in ('job', 'workflow')
                                  or c.effective(s, 'working-directory', '.')[1] == '.' for s in c.executed())),
    ('run-source', lambda c: all(run_ok(s['run']) for s in c.runs)),
    ('action-membership', lambda c: all(s['uses'] in ACTION_CANON for s in c.actions)),
    ('action-keys', lambda c: all(valid(closed(ACTION_KEYS), s) for s in c.members())),
    ('action-parameters', lambda c: all(valid(CHECKOUT_WITH if c.triggers() == {'push'} else CHECKOUT_WITH_REF, s.get('with', {}))
                                        for s in c.members())),
)

OVER = {
    'reject-echo': lambda c: any(isinstance(s['run'], str) and s['run'].startswith('echo ') and '>>' not in s['run'] for s in c.runs),
    'reject-quoted': lambda c: any(isinstance(s['run'], str) and ('"' in s['run'] or "'" in s['run']) and '>>' not in s['run']
                                   and not s['run'].startswith('printf') for s in c.runs),
    'reject-printf': lambda c: any(isinstance(s['run'], str) and s['run'].startswith('printf') for s in c.runs),
    'reject-braced': lambda c: any(isinstance(s['run'], str) and '${GITHUB_' in s['run'] for s in c.runs),
    'reject-state': lambda c: any(isinstance(s['run'], str) and 'GITHUB_STATE' in s['run'] for s in c.runs),
    'reject-default-shell': lambda c: any('shell' in c.defaults(s) for s in (c.workflow, c.job)),
    'reject-sh': lambda c: any(c.effective(s, 'shell', 'bash')[1] == 'sh' for s in c.executed()),
    'reject-default-cwd': lambda c: any('working-directory' in c.defaults(s) for s in (c.workflow, c.job)),
    'reject-empty-defaults': lambda c: any(s.get('defaults') == {} for s in (c.workflow, c.job)),
    'reject-override': lambda c: any('shell' in s and any('shell' in c.defaults(x) for x in (c.workflow, c.job)) for s in c.runs),
    'reject-prefix-env': lambda c: any('env' in s for s in c.runs),
    'reject-prefix-metadata': lambda c: any(k in s for s in c.runs for k in ('continue-on-error', 'timeout-minutes')),
    'reject-prefix-if': lambda c: any('if' in s for s in c.runs),
    'reject-allowed-keys': lambda c: any(k in s for s in (c.workflow, c.job) for k in ('permissions', 'concurrency')),
    'reject-empty-env': lambda c: any('env' in s for s in (c.workflow, c.job, c.target)),
    'include-foreign-jobs': lambda c: any(isinstance(j, dict) and 'strategy' in j
                                          for j in c.workflow.get('jobs', {}).values() if j is not c.job),
    'reject-needs-if': lambda c: 'needs' in c.job and 'if' in c.job,
    'include-later-steps': lambda c: any(isinstance(s, dict) and 'uses' in s for s in c.later),
    'reject-ampersand': lambda c: '&' in c.raw,
    'reject-actions': lambda c: bool(c.actions),
    'reject-action-with': lambda c: any(s.get('with') for s in c.actions),
    'reject-pr-trigger': lambda c: 'pull_request' in c.triggers(),
}
OPERATIONS = frozenset(name for name, _ in GUARDS) | frozenset(OVER) | {'import-source'}


def check(raw, workflow, job, target):
    context = Context(raw, workflow, job, target)
    for name, guard in GUARDS:
        if name != WAIVE and not guard(context):
            return False
    return not (WAIVE in OVER and OVER[WAIVE](context))
