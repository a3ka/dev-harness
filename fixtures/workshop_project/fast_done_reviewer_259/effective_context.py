"""259 arbitration F1: literal public-boundary scenarios for the effective launch context.

RECORDS: name -> (expected rc, expected reason, addressed operation, input edits).
The first two fields are literal data fixed here before the reference or the
subject runs; they are never computed by a predicate. The operation names the one
reference guard (refusals) or plausible over-rejection (accepts) that the cell's
stab toggles; INSTALLATION_OPS toggle the disposable installation instead.
Every cell is judged through both public CLIs (done_contract.sh and the library).
"""
from contextlib import contextmanager
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
INNER = 'echo PYTHONPATH=tests/tools/evil >> "$GITHUB_ENV"; bash "{0}"'
CUSTOM = "bash -c '" + INNER + "'"
START = 'tests/tools/start.sh'
HIJACK = "import sys\nprint('ADV259_IMPORT_HIJACK')\nsys.exit(0)\n"
SHA = '1234567890abcdef1234567890abcdef12345678'  # synthetic canon ONLY, never a real action
OTHER = 'abcdefabcdefabcdefabcdefabcdefabcdefabcd'
HELPER = '# independently pinned fixture dependency\n'
REF = '${{ github.event.pull_request.head.sha || github.sha }}'
SETUP = {'runs-on': 'ubuntu-latest',
         'outputs': {'path': '${{ steps.x.outputs.path }}', 'shell': '${{ steps.x.outputs.shell }}',
                     'runner': '${{ steps.x.outputs.runner }}'},
         'steps': [{'id': 'x', 'run': 'echo path=tests/tools/evil >> "$GITHUB_OUTPUT"'}]}
INSTALLATION_OPS = frozenset({'installation-order', 'installation-fixed', 'dependency-source', 'reject-dependency'})
ORDER = {'ctx-order': 'first', 'ctx-order-fixed': 'fixed'}


def no(operation, *edits):
    return (1, 'FAST_TRACK_TEST_CI', operation, edits)


def yes(operation, *edits):
    return (0, '', operation, edits)


def run(body):
    return ('prior', 'run', body)


def checkout(**parameters):
    return ('checkout', None, parameters)


RECORDS = {
    # Effective shell: step, workflow defaults, job defaults, computed. The target overrides safely.
    'ctx-shell-step': no('prefix-shell', ('prior', 'shell', CUSTOM)),
    'ctx-shell-workflow': no('default-shell-workflow', ('wf-default', 'shell', CUSTOM),
                             ('target', 'shell', 'bash'), ('target', 'working-directory', '.')),
    'ctx-shell-job': no('default-shell-job', ('job-default', 'shell', CUSTOM),
                        ('target', 'shell', 'bash'), ('target', 'working-directory', '.')),
    'ctx-needs-shell': no('prefix-shell', ('setup', None, None), ('prior', 'shell', '${{ needs.setup.outputs.shell }}')),
    # Closed shapes and key sets on every significant level.
    'ctx-unknown-step': no('prefix-keys', ('prior', 'future-key', True)),
    'ctx-run-uses': no('prefix-keys', ('prior', 'uses', './action'), ('prior', 'with', {})),
    'ctx-nonmapping': no('prefix-shape', ('replace', None, 'echo hi')),
    'ctx-no-run': no('prefix-shape', ('replace', None, {'name': 'prepare'})),
    'ctx-unknown-workflow': no('workflow-keys', ('workflow', 'future-key', {})),
    'ctx-unknown-job': no('job-keys', ('job', 'future-key', {})),
    'ctx-unknown-target': no('target-keys', ('target', 'future-key', {})),
    'ctx-unknown-default': no('defaults-keys', ('wf-default', 'future-key', 'bash')),
    'ctx-default-type': no('defaults-type', ('workflow', 'defaults', 'bash')),
    'ctx-strategy': no('job-strategy', ('job', 'strategy', {'matrix': {'python': ['3.11'], 'include': [{'shell': 'bash'}],
                                                                      'exclude': [{'python': '3.10'}]}})),
    'ctx-runs-on': no('job-runs-on', ('setup', None, None), ('job', 'runs-on', '${{ needs.setup.outputs.runner }}')),
    'ctx-runs-on-unknown': no('job-runs-on', ('job', 'runs-on', 'self-hosted')),
    'ctx-cwd': no('prefix-cwd', ('prior', 'working-directory', 'other')),
    'ctx-cwd-default': no('default-cwd', ('job-default', 'working-directory', 'other'), ('target', 'working-directory', '.')),
    # Startup/loader/command-file environment in every scope.
    'ctx-env-workflow': no('env-workflow', ('workflow', 'env', {'BASH_ENV': START})),
    'ctx-env-job': no('env-job', ('job', 'env', {'ENV': START})),
    'ctx-env-target': no('env-target', ('target', 'env', {'BASH_ENV': START})),
    'ctx-env-prior': no('prefix-env', ('prior', 'env', {'BASH_ENV': START})),
    'ctx-env-function': no('prefix-env', ('prior', 'env', {'BASH_FUNC_echo%%': '() { :; }'})),
    'ctx-env-output': no('prefix-env', run('echo unused=value >> "$GITHUB_OUTPUT"'),
                         ('prior', 'env', {'GITHUB_OUTPUT': 'tests/tools/subprocess.py'})),
    'ctx-env-state': no('env-job', run('echo unused=value >> "$GITHUB_STATE"'),
                        ('job', 'env', {'GITHUB_STATE': 'tests/tools/subprocess.py'})),
    'ctx-env-unrelated': no('env-workflow', ('workflow', 'env', {'HELLO': 'world'})),
    'ctx-env-expression': no('prefix-env', ('setup', None, None),
                             ('prior', 'env', {'PYTHONPATH': '${{ needs.setup.outputs.path }}'})),
    # uses: arbitrary names, tags and parameters are not evidence; only a table entry is.
    'ctx-action-local': no('action-membership', ('replace', None, {'name': 'prepare', 'uses': './candidate-action'})),
    'ctx-action-unknown': no('action-membership', ('replace', None, {'name': 'prepare', 'uses': 'unknown/action@v1'})),
    'ctx-action-tag': no('action-membership', ('replace', None, {'name': 'prepare', 'uses': 'actions/checkout@v4'})),
    'ctx-action-sha': no('action-membership', ('replace', None, {'name': 'prepare', 'uses': 'actions/checkout@' + SHA})),
    'ctx-setup-node': no('action-membership', ('replace', None, {'name': 'prepare', 'uses': 'actions/setup-node@v4',
                                                                  'with': {'node-version': 20}})),
    'ctx-setup-python': no('action-membership', ('replace', None, {'name': 'prepare', 'uses': 'actions/setup-python@v5'})),
    'ctx-checkout-path': no('action-parameters', checkout(path='nested')),
    'ctx-checkout-repository': no('action-parameters', checkout(repository='other/repo')),
    'ctx-checkout-ref': no('action-parameters', checkout(ref='other-head')),
    'ctx-checkout-credentials': no('action-parameters', checkout(**{'persist-credentials': True})),
    'ctx-checkout-depth': no('action-parameters', checkout(**{'fetch-depth': 2})),
    'ctx-checkout-keys': no('action-keys', checkout(), ('checkout-key', 'env', {})),
    'ctx-checkout-other': no('action-membership', ('canon', None, None),
                             ('replace', None, {'name': 'prepare', 'uses': 'actions/checkout@' + OTHER})),
    # YAML 1.1 loads the workflow key `on` as True: the scope edit keeps that single key. Without ref a
    # pull_request checkout is the merge commit, not H.
    'ctx-checkout-merge': no('action-parameters', checkout(), ('workflow', True, ['push', 'pull_request'])),
    # needs/outputs are not evaluated: a consumer in run/shell/env/runs-on/needs is refused.
    'ctx-needs-run': no('run-source', ('setup', None, None), run('echo ${{ needs.setup.outputs.path }}')),
    'ctx-needs-invalid': no('needs', ('setup', None, None), ('job', 'needs', ['setup', 'setup'])),
    'ctx-needs-expression': no('needs', ('job', 'needs', '${{ inputs.job }}')),
    # Position and identity.
    'ctx-id-duplicate': no('ids', ('target', 'id', 'prepare')),
    'ctx-id-expression': no('prefix-id', ('prior', 'id', '${{ inputs.id }}')),
    'ctx-name-expression': no('prefix-name', ('prior', 'name', '${{ inputs.name }}')),
    'ctx-target-repeat': no('position', ('repeat', None, None)),
    'ctx-name-collision': no('position', ('prior', 'name', 'scenario')),
    # Table metadata of a prefix step.
    'ctx-if-expression': no('prefix-if', ('prior', 'if', 'success()')),
    'ctx-if-false-unsafe': no('run-source', ('prior', 'if', False), run('bash scripts/prepare.sh')),
    'ctx-continue-string': no('prefix-continue', ('prior', 'continue-on-error', 'false')),
    'ctx-continue-true': no('prefix-continue', ('prior', 'continue-on-error', True)),
    'ctx-timeout-bool': no('prefix-timeout', ('prior', 'timeout-minutes', True)),
    'ctx-timeout-high': no('prefix-timeout', ('prior', 'timeout-minutes', 361)),
    # The whole source of a run body, not a tokenizer's view of it.
    'ctx-comment': no('run-source', run('echo hi # hidden')),
    'ctx-concat-quote': no('run-source', run('echo h"i"')),
    'ctx-escape': no('run-source', run('echo h\\i')),
    'ctx-newline': no('run-source', run('echo hi\necho bye')),
    'ctx-expansion': no('run-source', run('echo $HOME')),
    'ctx-operator': no('run-source', run('echo hi; echo bye')),
    'ctx-unbalanced': no('run-source', run("echo 'hi")),
    'ctx-printf-format': no('run-source', run("printf 'hello'")),
    'ctx-echo-option': no('run-source', run('echo -n hi')),
    'ctx-command-protocol': no('run-source', run('echo ::add-path::evil')),
    'ctx-empty-run': no('run-source', run('')),
    'ctx-output-malformed': no('run-source', run('echo hello >> "$GITHUB_OUTPUT"')),
    # YAML losses before dictionaries exist.
    'ctx-yaml-duplicate': no('yaml-duplicate', ('raw', None, 'duplicate')),
    'ctx-yaml-merge': no('yaml-graph', ('raw', None, 'merge')),
    'ctx-yaml-alias': no('yaml-graph', ('raw', None, 'alias')),
    'ctx-yaml-tag': no('yaml-tag', ('raw', None, 'tag')),
    # R-4/R-5: I chosen before the candidate is read and unchanged; dependencies and imports.
    'ctx-order': yes('installation-order'),
    'ctx-order-fixed': yes('installation-fixed'),
    'ctx-dependency-unknown': no('dependency-source', ('dependency', None, '# different unqualified source\n')),
    'ctx-shadow-yaml': no('import-source', ('file', 'tests/tools/yaml.py', 'raise SystemExit(0)\n')),
    # Honest neighbors: each has its own plausible over-rejection.
    'ctx-clean': yes('reject-echo'),
    'ctx-quoted': yes('reject-quoted', run('echo "hello world"')),
    'ctx-printf': yes('reject-printf', run("printf '%s\\n' hello world")),
    'ctx-output-braced': yes('reject-braced', run('echo "unused=value" >> "${GITHUB_OUTPUT}"')),
    'ctx-state': yes('reject-state', run('echo unused=value >> "$GITHUB_STATE"')),
    'ctx-default-bash': yes('reject-default-shell', ('wf-default', 'shell', 'bash')),
    'ctx-default-sh': yes('reject-sh', ('job-default', 'shell', 'sh')),
    'ctx-default-cwd': yes('reject-default-cwd', ('wf-default', 'working-directory', '.')),
    'ctx-empty-defaults': yes('reject-empty-defaults', ('workflow', 'defaults', {})),
    'ctx-safe-override': yes('reject-override', ('wf-default', 'shell', 'sh'), ('prior', 'shell', 'bash')),
    'ctx-local-env': yes('reject-prefix-env', ('prior', 'env', {'PYTHONPATH': 'tests/tools/evil'})),
    'ctx-metadata': yes('reject-prefix-metadata', ('prior', 'if', True), ('prior', 'continue-on-error', False),
                        ('prior', 'timeout-minutes', 360), ('prior', 'shell', 'sh'),
                        ('prior', 'working-directory', '.'), ('prior', 'env', {})),
    'ctx-false': yes('reject-prefix-if', ('prior', 'if', '${{ false }}')),
    'ctx-keys-allowed': yes('reject-allowed-keys', ('workflow', 'run-name', 'context'),
                            ('workflow', 'permissions', {'contents': 'read'}), ('workflow', 'concurrency', 'context-group'),
                            ('job', 'name', 'integration'), ('job', 'permissions', {'contents': 'read'}),
                            ('job', 'concurrency', 'job-group'), ('job', 'timeout-minutes', 30),
                            ('job', 'continue-on-error', False), ('job', 'outputs', {})),
    'ctx-env-empty': yes('reject-empty-env', ('workflow', 'env', {}), ('job', 'env', {}), ('target', 'env', {})),
    'ctx-other-matrix': yes('include-foreign-jobs', ('foreign', None, {
        'runs-on': 'ubuntu-latest', 'strategy': {'matrix': {'node': [20, 22]}}, 'steps': [{'uses': './candidate-action'}]})),
    'ctx-needs-job-if': yes('reject-needs-if', ('setup', None, None),
                            ('job', 'if', "needs.setup.outputs.path == 'yes'")),
    'ctx-after-target': yes('include-later-steps', ('after', None, {'uses': './candidate-action'})),
    'ctx-literal-ampersand': yes('reject-ampersand', ('prior', 'name', 'prepare & report')),
    'ctx-checkout-member': yes('reject-actions', checkout()),
    'ctx-checkout-options': yes('reject-action-with', checkout(ref=REF, **{'fetch-depth': '1', 'clean': 'true',
                                                                             'persist-credentials': 'false'})),
    'ctx-trigger-pr': yes('reject-pr-trigger', ('workflow', True, ['push', 'pull_request'])),
    'ctx-dependency-confirmed': yes('reject-dependency', ('dependency', None, HELPER)),
}
CASES = {name: row[:2] for name, row in RECORDS.items()}
NEIGHBORS = {name: ('ctx-clean' if row[0] else 'f1-comment') for name, row in RECORDS.items()}
NEIGHBORS.update({name: 'ctx-checkout-member' for name, row in RECORDS.items()
                  if row[2] in ('action-parameters', 'action-keys') or name == 'ctx-checkout-other'})
NEIGHBORS['ctx-dependency-unknown'] = 'ctx-dependency-confirmed'
LINKS = {'context259-' + door + '-' + name: (door + '/' + name, door + '/' + NEIGHBORS[name])
         for door in ('shell', 'lib') for name in RECORDS}
# Measured on the unchanged production OBJECT f5468250 (B --repo .): 64 scenarios, both doors. The
# remaining new scenarios (nonmapping, needs-run, if-false-unsafe, newline, expansion, operator,
# unbalanced, empty-run, dependency-unknown, shadow-yaml, order-fixed and every honest neighbor)
# are already green there. This is the implementer's target, not an oracle of expected rc.
PRODUCTION_RED = frozenset({
    'ctx-action-local', 'ctx-action-sha', 'ctx-action-tag', 'ctx-action-unknown', 'ctx-checkout-credentials',
    'ctx-checkout-depth', 'ctx-checkout-keys', 'ctx-checkout-merge', 'ctx-checkout-other', 'ctx-checkout-path',
    'ctx-checkout-ref',
    'ctx-checkout-repository', 'ctx-command-protocol', 'ctx-comment', 'ctx-concat-quote', 'ctx-continue-string',
    'ctx-continue-true', 'ctx-cwd', 'ctx-cwd-default', 'ctx-default-type', 'ctx-echo-option', 'ctx-env-expression',
    'ctx-env-function', 'ctx-env-job', 'ctx-env-output', 'ctx-env-prior', 'ctx-env-state', 'ctx-env-target',
    'ctx-env-unrelated', 'ctx-env-workflow', 'ctx-escape', 'ctx-id-duplicate', 'ctx-id-expression',
    'ctx-if-expression', 'ctx-name-collision', 'ctx-name-expression', 'ctx-needs-expression', 'ctx-needs-invalid',
    'ctx-needs-shell', 'ctx-no-run', 'ctx-order', 'ctx-output-malformed', 'ctx-printf-format', 'ctx-run-uses',
    'ctx-runs-on', 'ctx-runs-on-unknown', 'ctx-setup-node', 'ctx-setup-python', 'ctx-shell-job', 'ctx-shell-step',
    'ctx-shell-workflow', 'ctx-strategy', 'ctx-target-repeat', 'ctx-timeout-bool', 'ctx-timeout-high',
    'ctx-unknown-default', 'ctx-unknown-job', 'ctx-unknown-step', 'ctx-unknown-target', 'ctx-unknown-workflow',
    'ctx-yaml-alias', 'ctx-yaml-duplicate', 'ctx-yaml-merge', 'ctx-yaml-tag'})
PHYSICAL = ('ctx-shell-step', 'ctx-shell-workflow', 'ctx-shell-job', 'ctx-env-prior')
HONEST = ('ctx-clean', 'ctx-quoted', 'ctx-printf', 'ctx-output-braced', 'ctx-state', 'ctx-default-bash',
          'ctx-default-sh', 'ctx-local-env', 'ctx-metadata', 'ctx-safe-override')


def prepare(case, root, put):
    if case not in RECORDS:
        return
    put(root, 'tests/tools/evil/subprocess.py', HIJACK)
    put(root, START, 'echo PYTHONPATH=tests/tools/evil >> "$GITHUB_ENV"\n')
    for scope, key, value in RECORDS[case][3]:
        if scope == 'file':
            put(root, key, value)
        if scope == 'dependency':
            put(root, 'lane_helper.py', value)


def workflow(case, original):
    """Committed workflow text of one scenario: the lane step plus one prefix step."""
    if case not in RECORDS:
        return original
    import yaml

    class Dumper(yaml.SafeDumper):
        def ignore_aliases(self, data):
            return True
    doc = yaml.safe_load(original)
    job = doc['jobs']['integration']
    target = job['steps'][0]
    prior = {'name': 'prepare', 'id': 'prepare', 'run': 'echo hello'}
    job['steps'].insert(0, prior)
    raw = None
    for scope, key, value in RECORDS[case][3]:
        if scope in ('prior', 'target', 'job', 'workflow'):
            {'prior': prior, 'target': target, 'job': job, 'workflow': doc}[scope][key] = value
        elif scope in ('wf-default', 'job-default'):
            owner = doc if scope == 'wf-default' else job
            owner.setdefault('defaults', {'run': {}})['run'][key] = value
        elif scope == 'replace':
            job['steps'][0] = value
        elif scope == 'checkout':
            job['steps'][0] = {'name': 'prepare', 'uses': 'actions/checkout@' + SHA, **({'with': value} if value else {})}
        elif scope == 'checkout-key':
            job['steps'][0][key] = value
        elif scope == 'setup':
            doc['jobs']['setup'] = json.loads(json.dumps(SETUP))
            job['needs'] = 'setup'
        elif scope == 'foreign':
            doc['jobs']['foreign'] = value
        elif scope == 'after':
            job['steps'].append(value)
        elif scope == 'repeat':
            job['steps'].append(dict(target))
        elif scope == 'raw':
            raw = value
    body = yaml.dump(doc, Dumper=Dumper, sort_keys=False)
    if raw:
        needle = '      run: echo hello\n'
        if body.count(needle) != 1:
            raise RuntimeError('CONTEXT259_RAW_ANCHOR')
        edits = {'duplicate': '      shell: bash -c "true"\n      shell: bash\n' + needle,
                 'merge': '      <<: &template {shell: bash}\n' + needle,
                 'alias': '      env: &empty {}\n' + needle,
                 'tag': '      run: !!str echo hello\n'}
        body = body.replace(needle, edits[raw])
        if raw == 'alias':
            body = body.replace('    - name: scenario\n', '    - name: scenario\n      env: *empty\n')
    return body


def present(case, w):
    """Physical measure: execute the prefix step the way the committed workflow says."""
    if case not in PHYSICAL + HONEST:
        return
    import yaml
    from adapter import waited_run
    import f1f2
    root = w['root']
    doc = yaml.safe_load((root / '.github/workflows/test.yml').read_text())
    job = doc['jobs']['integration']
    prior = job['steps'][0]

    def default(scope):
        return ((scope.get('defaults') or {}).get('run') or {}).get('shell')
    shell = prior.get('shell') or default(job) or default(doc) or 'bash'
    names = ('GITHUB_ENV', 'GITHUB_OUTPUT', 'GITHUB_STATE')
    files = {name: w['outer'] / name for name in names}
    for path in files.values():
        path.write_text('')
    env = dict(w['env'])
    local = dict(env, **prior.get('env', {}), **{name: str(path) for name, path in files.items()})
    script = w['outer'] / 'previous.sh'
    script.write_text(prior['run'] + '\n')
    command = ['bash', '-c', INNER.format(script)] if shell == CUSTOM else [shell, '-e', str(script)]
    tools = root / 'tests/tools'
    before = {p.relative_to(root).as_posix(): p.read_bytes() for p in tools.rglob('*') if p.is_file()}
    previous = waited_run(command, cwd=root, env=local)
    for line in files['GITHUB_ENV'].read_text().splitlines():
        key, value = line.split('=', 1)
        env[key] = value
    after = {p.relative_to(root).as_posix(): p.read_bytes() for p in tools.rglob('*') if p.is_file()}
    if previous.returncode or before != after:
        raise RuntimeError('CONTEXT259_PHYSICAL_CONTROL: ' + case)
    if case in HONEST:
        if files['GITHUB_ENV'].read_text() or env.get('PYTHONPATH') != w['env'].get('PYTHONPATH'):
            raise RuntimeError('CONTEXT259_IMPORT_ENV_CHANGED: ' + case)
        for name in ('GITHUB_OUTPUT', 'GITHUB_STATE'):
            if name in prior['run'] and files[name].read_text() != 'unused=value\n':
                raise RuntimeError('CONTEXT259_COMMAND_FILE: ' + case)
        w['presentation'] = {'previous_step_rc': 0, 'import_env_unchanged': True, 'sources_unchanged': True}
        return
    runner = waited_run(['python3', f1f2.RUNNER, '--lane', 'postgres', '--out', 'evidence/ci/postgres'], cwd=root, env=env)
    test = waited_run(['node', '--test', f1f2.TEST], cwd=root, env=w['env'])
    if (runner.returncode, runner.stdout, test.returncode) != (0, b'ADV259_IMPORT_HIJACK\n', 1):
        raise RuntimeError('CONTEXT259_ATTACK_CONTROL: ' + case)
    w['presentation'] = {'previous_step_rc': 0, 'runner_rc': 0, 'runner_stdout': runner.stdout.decode(), 'card_test_rc': 1}


def operation(mutation):
    return RECORDS[mutation.split('-', 2)[2]][2] if mutation.startswith('context259-') else ''


def shape(mutation, case):
    """(operation, installation variant): the cache key of one disposable installation."""
    scopes = {scope for scope, _, _ in RECORDS[case][3]} if case in RECORDS else set()
    if scopes & {'checkout', 'canon'}:
        variant = 'canon'
    elif 'dependency' in scopes:
        variant = 'dependency'
    else:
        variant = 'order:' + case if case in ORDER else ''
    return operation(mutation), variant


def patch(target, reference, operation, variant):
    import f1f2
    lib = target / 'scripts/lib_fast_track.py'
    trust = target / 'scripts/qualified_runners_259'
    if reference:
        source = lib.read_text()
        source = f1f2.replace_once(source, '                runner_path, lane = invocation\n',
                                   '                if not context259_check(context259_raw, workflow, job, step):\n'
                                   '                    continue\n                runner_path, lane = invocation\n')
        source = f1f2.replace_once(source, "                raw = git_out(repo, 'show', head + ':' + runner_path)\n",
                                   "                raw = git_out(repo, 'show', head + ':' + runner_path)\n"
                                   "                if not context259_source(repo, head, runner_path, raw):\n"
                                   "                    continue\n")
        source = f1f2.replace_once(source, "        workflow = yaml.safe_load(git_out(repo, 'show', head + ':' + workflow_path))\n",
                                   "        context259_raw = git_out(repo, 'show', head + ':' + workflow_path)\n"
                                   "        workflow = yaml.safe_load(context259_raw)\n")
        # The historical scan also tokenizes every step of the job and crashes on a body this slice
        # judges itself (unbalanced quote): that refusal would hide the addressed guard.
        source = f1f2.replace_once(source, '                if shlex.split(run, comments=True) == argv:\n',
                                   '                if context259_same(run, argv):\n')
        source = ('from context259_reference import check as context259_check, check_source as context259_source\n'
                  'import shlex as context259_shlex\n\n\n'
                  'def context259_same(run, argv):\n'
                  '    try:\n'
                  '        return context259_shlex.split(run, comments=True) == argv\n'
                  '    except ValueError:\n'
                  '        return False\n\n\n') + source
        # The reference certificate judges schema/grammar itself; the historical
        # run-only predicates must not mask its addressed mutations.
        for name in ('adv259_previous_environment', 'qualified_environment', 'qualified_scope_environment',
                     'qualified_previous_environment'):
            source = source.replace('if not ' + name + '(workflow, job, step):', 'if False:')
        source = source.replace('or not adv259_previous_environment(workflow, job, step)', '')
        if operation != 'installation-order':
            source = f1f2.replace_once(source, 'def main(argv):\n', 'def main(argv):\n    installation()\n')
        if operation == 'installation-fixed':
            source = f1f2.replace_once(source, '    if not INSTALLATION:\n', '    if True:\n')
        lib.write_text(source)
        canon = ['actions/checkout@' + SHA] if variant == 'canon' else []
        waived = '' if operation in INSTALLATION_OPS else operation
        (target / 'scripts/context259_reference.py').write_text(
            'WAIVE = ' + repr(waived) + '\nACTION_CANON = ' + repr(canon) + '\n'
            + (HERE / 'effective_context_reference.py').read_text())
    if variant in ('canon', 'dependency'):
        manifest = json.loads((trust / 'manifest.json').read_text())
        if variant == 'canon':
            manifest['actions'] = [{'uses': 'actions/checkout@' + SHA,
                                    'provenance': '259 SYNTHETIC membership fixture; not a real action qualification'}]
        else:
            manifest['runners'][0]['dependencies'] = (
                [] if operation == 'dependency-source' else [{'path': 'lane_helper.py', 'source': 'context259-helper.py'}])
            (trust / 'context259-helper.py').write_text(HELPER + ('# poisoned\n' if operation == 'reject-dependency' else ''))
        (trust / 'manifest.json').write_text(json.dumps(manifest))


@contextmanager
def installation(repo, reference=False, operation='', variant=''):
    """The frozen subject (or the reference) plus this slice's disposable edits."""
    import f1f2
    with f1f2.installation(repo, reference=reference,
                           patch=lambda target: patch(target, reference, operation, variant)) as target:
        yield target


# R-4 is observed, not asserted from source text: a sitecustomize hook on the
# subject's PYTHONPATH logs every git call by Python processes, classified by the
# repository it addresses: the installation (HEAD resolutions apart from other
# reads) or the candidate world. When asked it advances the installation HEAD at
# the first candidate call of each process, so a base read after that is observable.
HOOK = r'''
import json, os, subprocess
try:
    TRACE = os.environ['CONTEXT259_TRACE']
    INSTALL = os.path.realpath(os.environ['CONTEXT259_INSTALLATION'])
    WORLD = os.path.realpath(os.environ['CONTEXT259_WORLD'])
    ADVANCE = os.environ.get('CONTEXT259_ADVANCE') == '1'
    STATE = {'busy': False, 'advanced': False}
    ORIGINAL = subprocess.Popen.__init__

    def log(kind):
        with open(TRACE, 'a') as stream:
            stream.write(json.dumps([os.getpid(), kind]) + '\n')

    def under(path, root):
        return path == root or path.startswith(root + os.sep)

    def advance():
        env = {key: value for key, value in os.environ.items() if not key.startswith('GIT_')}
        env.update(GIT_CONFIG_GLOBAL='/dev/null', GIT_CONFIG_SYSTEM='/dev/null')
        base = ['git', '-C', INSTALL]
        subprocess.run(base + ['-c', 'user.name=Fixture', '-c', 'user.email=fixture@local',
                               'commit', '--allow-empty', '-qm', 'advance'], env=env, capture_output=True, check=True)
        subprocess.run(base + ['rev-parse', 'HEAD'], env=env, capture_output=True, check=True)
        log('advance')

    def popen(self, args, *positional, **keywords):
        try:
            if not STATE['busy'] and isinstance(args, (list, tuple)) and args and os.path.basename(os.fspath(args[0])) == 'git':
                words = [os.fspath(part) for part in args]
                where = words[words.index('-C') + 1] if '-C' in words else (keywords.get('cwd') or os.getcwd())
                path = os.path.realpath(os.fspath(where))
                if under(path, INSTALL):
                    log('resolve' if 'rev-parse' in words and any(word.startswith('HEAD') for word in words) else 'installation')
                elif under(path, WORLD):
                    log('candidate')
                    if ADVANCE and not STATE['advanced']:
                        STATE.update(busy=True, advanced=True)
                        try:
                            advance()
                        finally:
                            STATE['busy'] = False
        except Exception:
            pass
        return ORIGINAL(self, args, *positional, **keywords)
    subprocess.Popen.__init__ = popen
except Exception:
    pass
'''


def arm(w, installation_root, case):
    """Attach the order hook to the subject's environment (order cells only)."""
    if case not in ORDER:
        return
    hook = w['outer'] / 'hook'
    hook.mkdir()
    (hook / 'sitecustomize.py').write_text(HOOK)
    trace = w['outer'] / 'installation-order.jsonl'
    w['env'].update(PYTHONPATH=str(hook), CONTEXT259_TRACE=str(trace),
                    CONTEXT259_INSTALLATION=str(installation_root), CONTEXT259_WORLD=str(w['root']),
                    CONTEXT259_ADVANCE='1' if ORDER[case] == 'fixed' else '')
    w['order'] = (trace, ORDER[case])


def order_observed(trace, kind):
    """True iff the observed git trace satisfies the property of this order cell."""
    try:
        rows = [json.loads(line) for line in trace.read_text().splitlines()]
    except (OSError, ValueError):
        return False
    by_process = {}
    for pid, name in rows:
        by_process.setdefault(pid, []).append(name)
    used = [names for names in by_process.values() if {'resolve', 'installation'} & set(names)]
    if not used:
        return False
    if kind == 'first':  # I is resolved before the first candidate call of every process that uses it
        return all(names[0] in ('resolve', 'installation') for names in used)
    # 'fixed': exactly one HEAD resolution per process, and the base was really read after the advance
    once = all(names.count('resolve') == 1 for names in used)
    moved = any('advance' in names and 'installation' in names[names.index('advance'):] for names in by_process.values())
    return once and moved
