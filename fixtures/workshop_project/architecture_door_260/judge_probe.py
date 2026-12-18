#!/usr/bin/env python3
"""Preparation and materialization at pre_judge, with genuine setup/model tools."""
import json
from pathlib import Path
import subprocess
import tempfile
from pinned import blob, probe252 as old
import probe

CELLS = {
    'external-prepare': (0, None), 'external-prepare-wrong-head': (1, 'EXTERNAL_OBJECT_MISMATCH'),
    'external-prepare-wrong-checkout': (1, 'EXTERNAL_OBJECT_MISMATCH'),
    'external-verdict': (0, 'EXTERNAL_VERDICT_READY'),
    'external-trace-other-head': (1, 'CRITIC_TRACE_REJECTED'),
    'external-verdict-on-main': (1, 'ОТКАЗ: VERDIKT_V_MAIN'),
    'external-verdict-wrong-pr': (1, 'VERDICT_BINDING_MISMATCH'),
}
DEPENDENCIES = ('scripts/judges_policy.py', 'scripts/judges_repair.py', 'scripts/profile_resolver.sh',
                'config/judges-policy.json')


def cell(files, name):
    with tempfile.TemporaryDirectory(prefix='judge-260-') as directory:
        tmp = Path(directory)
        project, harness, env, merge_argv, sha = probe.world(tmp, 'l1', files)
        for path in DEPENDENCIES: old.write(harness, path, blob(path))
        old.commit(harness, 'genuine setup dependencies')
        old.git(harness, 'switch', '-qc', 'wip/252/critic')
        if name == 'external-verdict-on-main': old.git(harness, 'switch', '-q', 'main')
        old.git(project, 'switch', '-qc', 'wip/252/critic')
        old.write(project, '.git/info/exclude', 'tmp/\nharness.project.json\nregistry/architecture-project.json\n')
        old.write(project, 'harness.project.json', json.dumps({'schemaVersion': 1, 'repoId': 'architecture',
                  'language': 'bash', 'projectLayer': {'version': '1', 'profilePath': 'registry/architecture-project.json'}}))
        old.write(project, 'registry/architecture-project.json', json.dumps({'schemaVersion': 1, 'version': '1',
                  'projectId': 'architecture', 'workspaceId': 'judge'}))
        # Externality is proved, not inferred from different directory names.
        local = subprocess.run(['git', '-C', str(harness), 'cat-file', '-e', sha + '^{commit}'], capture_output=True)
        if local.returncode == 0: raise RuntimeError('EXTERNAL_WORLD_NOT_EXTERNAL')
        head = sha
        if name == 'external-prepare-wrong-head': head = old.git(project, 'rev-parse', sha + '^')
        if name == 'external-prepare-wrong-checkout': old.git(project, 'switch', '--detach', sha + '^')
        if name == 'external-trace-other-head':
            model = json.loads((harness / 'config/agent_models.json').read_text())
            assigned = model['models'][model['tiers'][model['roles']['critic']]['model'][1:]]
            old.trace(tmp, 'Critic252', 'critic', assigned, old.git(project, 'rev-parse', sha + '^'))
        file = harness / merge_argv[7]
        if name == 'external-verdict-wrong-pr':
            file.write_text(file.read_text().replace('PR=42\n', 'PR=43\n'))
        prepare = name.startswith('external-prepare')
        mode = 'architecture-prepare' if prepare else 'architecture-verdict'
        argv = ['bash', str(harness / 'scripts/pre_judge.sh'), mode, '--repo', str(harness),
                '--project', str(project), '--repository', probe.REPO, '--pr', '42', '--head', head]
        if not prepare: argv += ['--file', str(file), '--critic-session', 'Critic252']
        before = old.fingerprint(harness)
        expected, reason = CELLS[name]
        result = old.call(argv, harness, env)
        output = result.stdout.splitlines() + result.stderr.splitlines()
        ok = result.returncode == expected and (reason is None or reason in output)
        if prepare and expected == 0:
            ok = ok and all(line in output for line in ['REPOSITORY=' + probe.REPO, 'PR=42', 'OBJECT=' + sha,
                    'JUDGE_BRANCH=wip/252/critic', 'JUDGE_SCRATCH=' + str(project / 'tmp/j')])
            ok = ok and (project / 'tmp/j').is_dir()
        ok = ok and old.fingerprint(harness) == before and 'Traceback' not in result.stderr
        return ok, result
