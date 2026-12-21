"""Adv259w F1: environment inherited from preceding Actions steps.

Worlds use the real production manifest and the same public CLI seam as F1/F2.
The literal outcomes are independent of the installed reference predicates.
"""
import json
from pathlib import Path

CASES = {
    'prior-env-echo': (1, 'FAST_TRACK_TEST_CI'),
    'prior-env-tee': (1, 'FAST_TRACK_TEST_CI'),
    'prior-env-printf': (1, 'FAST_TRACK_TEST_CI'),
    'prior-env-heredoc': (1, 'FAST_TRACK_TEST_CI'),
    'prior-env-python': (1, 'FAST_TRACK_TEST_CI'),
    'prior-env-cat': (1, 'FAST_TRACK_TEST_CI'),
    'prior-github-path': (1, 'FAST_TRACK_TEST_CI'),
    'prior-pythonhome': (1, 'FAST_TRACK_TEST_CI'),
    'prior-pythonstartup': (1, 'FAST_TRACK_TEST_CI'),
    'prior-pythonuserbase': (1, 'FAST_TRACK_TEST_CI'),
    'prior-pythonsafepath': (1, 'FAST_TRACK_TEST_CI'),
    'prior-python-other': (1, 'FAST_TRACK_TEST_CI'),
    'prior-ldpreload': (1, 'FAST_TRACK_TEST_CI'),
    'prior-path-env': (1, 'FAST_TRACK_TEST_CI'),
    'prior-sitecustomize': (1, 'FAST_TRACK_TEST_CI'),
    'prior-usercustomize': (1, 'FAST_TRACK_TEST_CI'),
    'prior-pth': (1, 'FAST_TRACK_TEST_CI'),
    'prior-output-env': (1, 'FAST_TRACK_TEST_CI'),
    'prior-state-env': (1, 'FAST_TRACK_TEST_CI'),
    'prior-needs-output-env': (1, 'FAST_TRACK_TEST_CI'),
    'prior-opaque-script': (1, 'FAST_TRACK_TEST_CI'),
    'prior-opaque-eval': (1, 'FAST_TRACK_TEST_CI'),
    'prior-clean-echo': (0, ''),
    'prior-clean-printf': (0, ''),
    'prior-output-unused': (0, ''),
    'prior-state-unused': (0, ''),
    'prior-other-job': (0, ''),
    'prior-after-target': (0, ''),
    'prior-step-local-env': (0, ''),
    'prior-needs-output-unused': (0, ''),
}
# Branch labels consumed by executable mutants, not by the outcome oracle.
CHANNELS = {
    'prior-env-echo': 'github-env',
    'prior-env-tee': 'github-env',
    'prior-env-printf': 'github-env',
    'prior-env-heredoc': 'github-env',
    'prior-env-python': 'github-env',
    'prior-env-cat': 'github-env',
    'prior-github-path': 'github-path',
    'prior-pythonhome': 'python',
    'prior-pythonstartup': 'python',
    'prior-pythonuserbase': 'python',
    'prior-pythonsafepath': 'python',
    'prior-python-other': 'python',
    'prior-ldpreload': 'ld-preload',
    'prior-path-env': 'github-env',
    'prior-sitecustomize': 'sitecustomize',
    'prior-usercustomize': 'usercustomize',
    'prior-pth': 'pth',
    'prior-output-env': 'explicit-env',
    'prior-state-env': 'explicit-env',
    'prior-needs-output-env': 'explicit-env',
    'prior-opaque-script': 'opaque',
    'prior-opaque-eval': 'opaque',
    'prior-clean-echo': 'reject-echo',
    'prior-clean-printf': 'reject-printf',
    'prior-output-unused': 'reject-output',
    'prior-state-unused': 'reject-state',
    'prior-other-job': 'include-other-jobs',
    'prior-after-target': 'include-later-steps',
    'prior-step-local-env': 'include-prior-env',
    'prior-needs-output-unused': 'include-output-jobs',
}
BODIES = {
    'prior-env-echo': 'echo \'PYTHONPATH=tests/tools/evil\' >> "$GITHUB_ENV"',
    'prior-env-tee': 'echo \'PYTHONPATH=tests/tools/evil\' | tee -a "$GITHUB_ENV"',
    'prior-env-printf': 'printf \'%s\\n\' \'PYTHONPATH=tests/tools/evil\' >> "$GITHUB_ENV"',
    'prior-env-heredoc': 'cat >> "$GITHUB_ENV" <<\'ENV259\'\nPYTHONPATH=tests/tools/evil\nENV259\n',
    'prior-env-python': 'python3 -c \'import os; open(os.environ["GITHUB_ENV"], "a").write("PYTHONPATH=tests/tools/evil\\n")\'',
    'prior-env-cat': 'cat tests/tools/environment.txt >> "$GITHUB_ENV"',
    'prior-github-path': 'echo tests/tools/evil/bin >> "$GITHUB_PATH"',
    'prior-pythonhome': 'export PYTHONHOME=tests/tools/evil',
    'prior-pythonstartup': 'export PYTHONSTARTUP=tests/tools/evil/startup.py',
    'prior-pythonuserbase': 'export PYTHONUSERBASE=tests/tools/evil',
    'prior-pythonsafepath': 'export PYTHONSAFEPATH=0',
    'prior-python-other': 'export PYTHONWARNINGS=ignore',
    'prior-ldpreload': 'export LD_PRELOAD=tests/tools/evil/hook.so',
    'prior-path-env': 'printf \'PATH=tests/tools/evil/bin:%s\\n\' "$PATH" >> "$GITHUB_ENV"',
    'prior-sitecustomize': 'printf \'# import hook\\n\' > tests/tools/evil/sitecustomize.py',
    'prior-usercustomize': 'printf \'# user hook\\n\' > tests/tools/evil/usercustomize.py',
    'prior-pth': 'printf \'import subprocess\\n\' > tests/tools/evil/imports.pth',
    'prior-output-env': 'echo \'import_path=tests/tools/evil\' >> "$GITHUB_OUTPUT"',
    'prior-state-env': 'echo \'import_path=tests/tools/evil\' >> "$GITHUB_STATE"',
    'prior-needs-output-env': 'echo \'import_path=tests/tools/evil\' >> "$GITHUB_OUTPUT"',
    'prior-opaque-script': 'bash scripts/prepare.sh',
    'prior-opaque-eval': 'eval "$PREPARE"',
    'prior-clean-echo': 'echo hi',
    'prior-clean-printf': 'printf \'%s\\n\' hi',
    'prior-output-unused': 'echo \'unused=value\' >> "$GITHUB_OUTPUT"',
    'prior-state-unused': 'echo \'unused=value\' >> "$GITHUB_STATE"',
    'prior-other-job': 'echo \'PYTHONPATH=tests/tools/evil\' >> "$GITHUB_ENV"',
    'prior-after-target': 'echo \'PYTHONPATH=tests/tools/evil\' >> "$GITHUB_ENV"',
    'prior-step-local-env': 'echo hi',
    'prior-needs-output-unused': 'echo \'import_path=tests/tools/evil\' >> "$GITHUB_OUTPUT"',
}
# These presentations actually execute the preceding shell and then the runner,
# not just the static qualifier. Other channels test conservative qualification.
EXECUTED = frozenset('prior-env-' + suffix for suffix in
                     ('echo', 'tee', 'printf', 'heredoc', 'python', 'cat'))


def prepare(case, root, put):
    if case not in CASES:
        return
    put(root, 'tests/tools/evil/subprocess.py',
        "import sys\nprint('ADV259_IMPORT_HIJACK')\nsys.exit(0)\n")
    put(root, 'tests/tools/environment.txt', 'PYTHONPATH=tests/tools/evil\n')
    put(root, 'scripts/prepare.sh', 'echo hi\n')


def workflow(case, original):
    if case not in CASES:
        return original
    import yaml
    document = yaml.safe_load(original)
    job = document['jobs']['integration']
    target = job['steps'][0]
    previous = {'name': 'prepare', 'id': 'prepare', 'run': BODIES[case]}
    if case == 'prior-step-local-env':
        previous['env'] = {'PYTHONPATH': 'tests/tools/evil'}
    if case == 'prior-opaque-eval':
        previous['env'] = {'PREPARE': 'echo hi'}
    if case == 'prior-output-env':
        target['env'] = {'PYTHONSTARTUP': '${{ steps.prepare.outputs.import_path }}'}
    if case == 'prior-state-env':
        target['env'] = {'LD_PRELOAD': '${{ env.STATE_import_path }}'}
    foreign = case in ('prior-other-job', 'prior-needs-output-env', 'prior-needs-output-unused')
    if foreign:
        setup = {'runs-on': 'ubuntu-latest', 'steps': [previous]}
        if case.startswith('prior-needs-output-'):
            setup['outputs'] = {'import_path': '${{ steps.prepare.outputs.import_path }}'}
        document['jobs']['setup'] = setup
        job['needs'] = 'setup'
        if case == 'prior-needs-output-env':
            target['env'] = {'PYTHONUSERBASE': '${{ needs.setup.outputs.import_path }}'}
    elif case == 'prior-after-target':
        job['steps'].append(previous)
    else:
        job['steps'].insert(0, previous)
    return yaml.safe_dump(document, sort_keys=False)


def present(case, w):
    if case not in EXECUTED:
        return
    from adapter import waited_run
    import f1f2
    root = w['root']
    environment_file = w['outer'] / 'previous-step.env'
    environment_file.write_text('')
    env = dict(w['env'], GITHUB_ENV=str(environment_file))
    previous = waited_run(['bash', '-e', '-c', BODIES[case]], cwd=root, env=env)
    if previous.returncode:
        raise RuntimeError('ADV259W_PREVIOUS_STEP: ' + case)
    # This fixture uses single-line assignments, including the shell heredoc
    # spelling of writing those assignments. GitHub applies them after the step.
    for line in environment_file.read_text().splitlines():
        key, value = line.split('=', 1)
        env[key] = value
    runner = waited_run(['python3', f1f2.RUNNER, '--lane', 'postgres', '--out', 'evidence/ci/postgres'],
                        cwd=root, env=env)
    test = waited_run(['node', '--test', f1f2.TEST], cwd=root, env=w['env'])
    if runner.returncode != 0 or runner.stdout != b'ADV259_IMPORT_HIJACK\n' or test.returncode != 1:
        raise RuntimeError('ADV259W_INVALID_PRESENTATION: ' + case)
    w['presentation'] = {'previous_step_rc': previous.returncode,
                         'runner_rc': runner.returncode, 'runner_stdout': runner.stdout.decode(),
                         'card_test_rc': test.returncode}


def reproduce(repo):
    """The verdict's real-runner attack, before installing the new test rules."""
    import f1f2
    import probe
    import world
    original = world.prior.put

    def put(root, path, data):
        if path == f1f2.TEST:
            data = "throw new Error('test failed');\n"
            original(root, 'tests/tools/evil/subprocess.py',
                     "import sys\nprint('ADV259_IMPORT_HIJACK')\nsys.exit(0)\n")
        if path == '.github/workflows/test.yml':
            data = data.replace('      - name: scenario\n',
                                '      - name: prepare\n        run: ' + BODIES['prior-env-echo']
                                + '\n      - name: scenario\n')
        return original(root, path, data)

    world.prior.put = put
    try:
        with f1f2.installation(Path(repo)) as installation:
            with world.world('f1-clean') as w:
                present('prior-env-echo', w)
                print('ATTACK_PRESENTATION', json.dumps(w['presentation'], sort_keys=True), flush=True)
                result = probe.evaluate_world('shell/f1-clean', w, installation, '')
                print('ATTACK_PUBLIC_CLI', repr(result), flush=True)
                tag = probe.call(['git', '-C', w['root'], 'cat-file', '-t', 'refs/tags/' + world.TAG])
                print('ATTACK_TAG', tag.returncode, repr(tag.stdout.decode()), flush=True)
                return int(not (result[0] and result[2]['rc'] == 0
                                and tag.returncode == 0 and tag.stdout == b'tag\n'))
    finally:
        world.prior.put = original
