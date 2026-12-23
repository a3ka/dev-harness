"""Install the fixture-only reference into a separate committed harness snapshot."""
import json
from pathlib import Path


HELPER = '''
def v3_log(prefix, job_id):
    argv = ['curl', '-fsSL', '--max-time', '20', '-H', 'Accept: application/vnd.github+json']
    token = os.environ.get('GITHUB_TOKEN') or os.environ.get('GH_TOKEN')
    if token:
        argv += ['-H', 'Authorization: Bearer ' + token]
    result = subprocess.run(argv + [prefix + '/actions/jobs/' + str(job_id) + '/logs'], capture_output=True)
    return None if result.returncode else result.stdout


def v3_context(raw, workflow, job, step, repo, head, prefix):
    global V3_RUNS, V3_JOBS, V3_REASON
    if job.get('name') != V3_CANON['jobs']['postgres']['name']:
        return False
    if not v3_qualified(raw, workflow, job, step, head, V3_CANON, context_yaml_findings, V3_MUTATION):
        V3_REASON = 'CONTEXT_NOT_QUALIFIED'
        return False
    if not v3_lifecycle_safe(repo, head, V3_MUTATION):
        V3_REASON = 'CONTEXT_NOT_QUALIFIED'
        return False
    rows = api(prefix + '/actions/runs?head_sha=' + head + '&per_page=100')
    runs = rows.get('workflow_runs')
    if not isinstance(runs, list) or type(rows.get('total_count')) is not int or rows['total_count'] != len(runs) or len(runs) >= 100:
        raise Refusal(1, 'FAST_TRACK_TEST_CI')
    prs = api(prefix + '/commits/' + head + '/pulls')
    selected = [pr for pr in prs if pr.get('head', {}).get('sha') == head and pr.get('merged_at')]
    if len(selected) != 1:
        return False
    number = selected[0]['number']
    V3_RUNS, V3_JOBS = set(), set()
    V3_REASON = 'CHECKOUT_MERGE_REF_UNPROVEN'
    for run in runs:
        if not isinstance(run, dict) or type(run.get('id')) is not int:
            continue
        data = api(prefix + '/actions/runs/' + str(run['id']) + '/jobs?per_page=100')
        jobs = data.get('jobs')
        if not isinstance(jobs, list) or type(data.get('total_count')) is not int or data['total_count'] != len(jobs) or len(jobs) >= 100:
            raise Refusal(1, 'FAST_TRACK_TEST_CI')
        for row in jobs:
            if row.get('name') != job['name']:
                continue
            reason = v3_checkout(repo, head, run, workflow, job, row, lambda ident: v3_log(prefix, ident), number, V3_MUTATION)
            if reason:
                V3_REASON = reason
            else:
                V3_RUNS.add(run['id'])
                V3_JOBS.add((run['id'], row['id']))
    return bool(V3_JOBS)

'''


def prepare(target, source, here, raw, mutation, replace):
    reference = (here / 'reference.py').read_text()
    if mutation == 'checkout-pr-number-skip':
        reference = replace(reference, ' or checkout[1] != str(number)', '')
    if mutation == 'run-attempt-skip':
        reference = replace(reference, "\n            or api_job.get('run_attempt') != run.get('run_attempt')", '')
    (target / 'scripts/ci259v3_reference.py').write_text(reference)
    (target / 'scripts/ci259v3.yml').write_bytes(raw)
    # Restore the already-qualified production runner entry for historical product
    # evidence alongside synthetic pins (trusted.installation replaces manifest).
    trust = target / 'scripts/qualified_runners_259'
    manifest = json.loads((trust / 'manifest.json').read_text())
    manifest['runners'].append({'canonicalRemote': 'https://github.com/a3ka/Complior-back.git',
        'profile': 'harness.project.json', 'path': 'tests/tools/run_backend_ci.py',
        'source': 'real.py', 'dependencies': [], 'provenance': 'existing production 259/2 pin 184a9a'})
    (trust / 'manifest.json').write_text(json.dumps(manifest))
    source = ('from pathlib import Path\nfrom ci259v3_reference import qualified as v3_qualified, checkout as v3_checkout, lifecycle_safe as v3_lifecycle_safe\n'
              'import yaml as v3_yaml\nV3_CANON = v3_yaml.safe_load((Path(__file__).parent / "ci259v3.yml").read_bytes())\n'
              'V3_RUNS = None\nV3_JOBS = None\nV3_REASON = ""\nV3_MUTATION = ' + repr(mutation) + '\n' + source)
    source = replace(source, 'def required_test(repo, base, head, text, profile, checks, prefix):\n', HELPER + 'def required_test(repo, base, head, text, profile, checks, prefix):\n')
    source = replace(source, "        if not active:\n            raise Refusal(1, 'FAST_TRACK_TEST_CI')\n", "        if not active:\n            raise Refusal(1, 'FAST_TRACK_TEST_CI' + (' ' + V3_REASON if V3_REASON else ''))\n")
    source = replace(source, '                if not qualified_previous_environment(workflow, job, step):\n',
                     '                v3_ok = v3_context(raw_workflow, workflow, job, step, repo, head, prefix)\n'
                     '                if not v3_ok and not qualified_previous_environment(workflow, job, step):\n')
    source = replace(source, '                if not qualified_effective_context(raw_workflow, workflow, job, step):\n',
                     '                if not v3_ok and not qualified_effective_context(raw_workflow, workflow, job, step):\n')
    if mutation not in ('witness-run-skip', 'witness-both-skip'):
        source = replace(source, "        if not same_head(run) or run.get('event') not in allowed or run.get('status') != 'completed':\n",
                         '        if V3_RUNS is not None and run.get("id") not in V3_RUNS:\n            continue\n'
                         "        if not same_head(run) or run.get('event') not in allowed or run.get('status') != 'completed':\n")
    if mutation not in ('witness-job-skip', 'witness-both-skip'):
        source = replace(source, '            if not same_head(job) or not complete(job):\n',
                         '            if V3_JOBS is not None and (run["id"], job.get("id")) not in V3_JOBS:\n                continue\n'
                         '            if not same_head(job) or not complete(job):\n')
    if mutation == 'ignore-runner':
        source = replace(source, '                if qualified_reference(raw, repo, head, profile, runner_path) is None:\n', '                if False:\n')
    if mutation == 'ignore-step':
        source = replace(source, '                if check and steps and all(complete(s) for s in steps):\n', '                if check and steps:\n')
    (target / 'scripts/lib_fast_track.py').write_text(source)
