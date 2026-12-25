"""Independent frozen-document oracle; never learn expected data from the subject."""
from copy import deepcopy
import json

import yaml

MANIFEST_PATH = 'scripts/qualified_runners_259/contexts/manifest.json'
OLD_COMMAND = 'npm ci --no-audit --no-fund'
# Zero-based YAML step positions, not source line numbers. Five steps are unnamed:
# their semantic names below identify the root install before the named consumer.
ROOT_STEPS = (
    ('harness-fixtures', 2, 'root install before check_harness_fixtures.py', None),
    ('arch', 7, 'root install before pip validation requirements', None),
    ('backend', 3, 'root install before backend lane', None),
    ('postgres', 7, 'root install before postgres lane', None),
    ('checks', 4, 'root install before checks lane', None),
    ('runtime-r0', 4, 'Install root PG driver', 'Install root PG driver'),
)
JOBS = tuple(row[0] for row in ROOT_STEPS)
CASES = tuple('canon-root-' + job for job in JOBS) + (
    'canon-complete', 'canon-manifest', 'canon-yaml-equivalent', 'canon-manifest-equivalent')


def expected(historical):
    import catalog
    document = yaml.safe_load(historical(catalog.CANON_PATH))
    for job, index, label, name in ROOT_STEPS:
        step = document['jobs'][job]['steps'][index]
        if step.get('name') != name or step.get('run') != OLD_COMMAND:
            raise RuntimeError('NOT_IMPLEMENTED: pinned root address ' + job + '/' + label)
        step['run'] = catalog.COMMAND
    manifest = json.loads(historical(MANIFEST_PATH))
    return document, manifest


def mutate(document, mutation):
    """All mutants start from the complete honest reference, including other jobs."""
    document = deepcopy(document)
    selected = None
    if mutation == 'partial-postgres':
        selected = {'postgres'}
    elif mutation == 'partial-last':
        selected = {JOBS[-1]}
    elif mutation == 'partial-first-3':
        selected = set(JOBS[:3])
    elif mutation.startswith('missing-root-'):
        selected = set(JOBS) - {mutation.removeprefix('missing-root-')}
    for job, index, _, _ in ROOT_STEPS:
        step = document['jobs'][job]['steps'][index]
        if selected is not None and job not in selected:
            step['run'] = OLD_COMMAND
        if job == JOBS[-1]:
            if mutation == 'extra-root':
                document['jobs'][job]['steps'].append({'name': 'extra unsafe root install', 'run': OLD_COMMAND})
            elif mutation == 'last-after-separator':
                step['run'] = OLD_COMMAND + ' -- --ignore-scripts'
            elif mutation == 'last-npm-install':
                step['run'] = 'npm install --ignore-scripts --no-audit --no-fund'
    return document


def manifest_projection(document):
    # Provenance prose may be updated by implementer. Every binding field,
    # registration and runner pin remains independently compared to the snapshot.
    result = deepcopy(document)
    for record in result.get('contexts', []):
        record.pop('provenance', None)
    return result


def evaluate(target, door, case, oracle, manifest_raw):
    import catalog
    expected_document, expected_manifest = oracle
    document = yaml.safe_load((target / catalog.CANON_PATH).read_bytes())
    failures = []
    if case.startswith('canon-root-'):
        job = case.removeprefix('canon-root-')
        _, index, label, _ = next(row for row in ROOT_STEPS if row[0] == job)
        try:
            observed = document['jobs'][job]['steps'][index]
        except (KeyError, IndexError, TypeError):
            observed = None
        if observed != expected_document['jobs'][job]['steps'][index]:
            failures.append('CANON_ROOT_COMMAND:' + job)
        effect = {'job': job, 'step': label, 'observed': observed,
                  'command_expected': catalog.COMMAND}
    elif case in ('canon-manifest', 'canon-manifest-equivalent'):
        observed = json.loads(manifest_raw)
        if case == 'canon-manifest-equivalent':
            observed = json.loads(json.dumps(observed, sort_keys=True))
            for record in observed['contexts']:
                record['provenance'] = 'updated v4 provenance; bindings unchanged'
        if manifest_projection(observed) != manifest_projection(expected_manifest):
            failures.append('CANON_MANIFEST_BINDINGS')
        effect = {'manifest': observed}
    else:
        if case == 'canon-yaml-equivalent':
            document = yaml.safe_load('# equivalent YAML\n' + yaml.safe_dump(document, sort_keys=False))
        if document != expected_document:
            failures.append('CANON_COMPLETE')
        effect = {'whole_document': True, 'yaml_equivalent': case == 'canon-yaml-equivalent'}
    return {'cell': door + '/' + case, 'expected': 0, 'rc': int(bool(failures)),
            'output': '', 'failures': failures, 'effect': effect}


def links():
    result = {}
    for mutation, selected in (
            ('partial-postgres', {'postgres'}), ('partial-last', {JOBS[-1]}),
            ('partial-first-3', set(JOBS[:3]))):
        names = tuple('canon-root-' + job for job in JOBS if job not in selected)
        result[mutation] = (names + ('canon-complete',), 'canon-root-' + next(job for job in JOBS if job in selected))
    for job in JOBS:
        result['missing-root-' + job] = (('canon-root-' + job, 'canon-complete'), 'canon-manifest')
    for mutation in ('extra-root', 'last-after-separator', 'last-npm-install'):
        names = ('canon-complete',) if mutation == 'extra-root' else ('canon-root-' + JOBS[-1], 'canon-complete')
        result[mutation] = (names, 'canon-manifest')
    result['manifest-runner-pin'] = (('canon-manifest',), 'canon-complete')
    result['manifest-context-binding'] = (('canon-manifest',), 'canon-complete')
    return result
