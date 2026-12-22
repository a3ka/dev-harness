#!/usr/bin/env python3
"""Explicit read-only capture; normal acceptance is offline and hash-pinned."""
import argparse
import hashlib
import json
from pathlib import Path
import shlex
import subprocess
import sys

HERE = Path(__file__).resolve().parent
PRODUCT = Path('/home/harness/projects/Complior-back')
PREFIX = 'repos/a3ka/Complior-back/'
HEAD = '184a9a413e15cf7305ae7eb88d0716de184972f0'
CANDIDATES = ('276', '277', '278', '280', '283', '284', '287')


def command(args, data=None):
    p = subprocess.run(list(map(str, args)), input=data, capture_output=True)
    if p.returncode:
        raise RuntimeError('CAPTURE_FAILED: ' + p.stderr.decode(errors='replace'))
    return p.stdout


def api(path):
    return json.loads(command(['gh', 'api', PREFIX + path]))


def save(record, directory, name, raw, source):
    directory.mkdir(parents=True, exist_ok=True)
    (directory / name).write_bytes(raw)
    record['files'][name] = {'source': source, 'sha256': hashlib.sha256(raw).hexdigest()}


def json_bytes(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + '\n').encode()


def capture():
    records = json.loads((HERE / 'context.json').read_text())
    record = records['271']
    directory = HERE / 'saved/271'
    jobs = json.loads((directory / 'jobs.json').read_text())
    job = next(j for j in jobs['jobs'] if j['id'] == 153894206372)
    log_path = 'actions/jobs/' + str(job['id']) + '/logs'
    raw = command(['gh', 'api', PREFIX + log_path])
    save(record, directory, 'job-' + str(job['id']) + '.log', raw, 'GET ' + PREFIX + log_path)
    # Full Git object closure of the pinned tree/carrier and reviewer tips. No refs
    # or configuration in the read-only product repository are changed.
    snapshot = command(['git', '-C', PRODUCT, 'rev-parse', '7757d2e7^{commit}']).decode().strip()
    refs = command(['git', '-C', PRODUCT, 'for-each-ref', '--format=%(refname) %(objectname)',
                    'refs/remotes/origin/wip/271/']).decode().splitlines()
    published = {}
    for row in refs:
        ref, tip = row.split()
        branch = ref.removeprefix('refs/remotes/origin/')
        if branch.split('/')[-1].removeprefix('reviewer').isdigit() or branch.endswith('/reviewer'):
            evidence = api('git/ref/heads/' + branch)
            if evidence.get('object', {}).get('sha') == tip:
                published[branch] = evidence
    if not published:
        raise RuntimeError('CAPTURE_NO_PUBLISHED_REVIEWER')
    objects = [HEAD, snapshot] + [v['object']['sha'] for v in published.values()]
    pack = command(['git', '-C', PRODUCT, 'pack-objects', '--stdout', '--revs'],
                   ('\n'.join(objects) + '\n').encode())
    save(record, directory, 'history.pack', pack, 'git pack-objects immutable closure: ' + ','.join(objects))
    save(record, directory, 'refs.json', json_bytes({'main': snapshot, 'published': published}), 'Git plumbing + GitHub git/ref/heads')
    pr = json.loads((directory / 'pr.json').read_text())
    payloads = {
        'pulls.json': api('commits/' + HEAD + '/pulls'),
        'reviews.json': api('pulls/' + str(pr['number']) + '/reviews?per_page=100'),
    }
    for name, value in payloads.items():
        save(record, directory, name, json_bytes(value), 'GET GitHub API same committed H/PR')
    record['merge_ref_evidence'] = {'run_id': job['run_id'], 'job_id': job['id'], 'log': 'job-' + str(job['id']) + '.log',
                                    'boundary_decision': 'CHECKOUT_JOB_LOG_AND_BASE_ANCESTRY'}
    # Discover actual merged implementation PR heads, then inspect the unchanged
    # committed card at that head. A malformed TEST is a sufficient disqualifier;
    # it is never stripped to manufacture another historical green case.
    pulls = api('pulls?state=closed&per_page=100')
    listing = command(['git', '-C', PRODUCT, 'ls-tree', '-r', '--name-only', 'main', '.harness/contracts']).decode().splitlines()
    candidates = {}
    for number in CANDIDATES:
        matching = [p for p in pulls if p.get('head', {}).get('ref') == 'wip/' + number + '/implementer' and p.get('merged_at')]
        if len(matching) != 1:
            candidates[number] = {'reason': 'IMPLEMENTATION_PR_NOT_UNIQUE', 'count': len(matching)}
            continue
        pr = matching[0]
        head = pr['head']['sha']
        card = next(p for p in listing if Path(p).name.startswith(number + '-'))
        raw = command(['git', '-C', PRODUCT, 'show', head + ':' + card])
        test = next(line for line in raw.decode().splitlines() if line.startswith('ТЕСТ: '))
        argv = shlex.split(test[6:])[1:]
        candidates[number] = {'head': head, 'pr': pr['number'], 'card': card,
                               'test': test, 'argv': argv, 'reason': 'TEST_ARGV_NOT_TWO' if len(argv) != 2 else 'ELIGIBLE_FOR_RUN_SELECTION'}
        name = 'candidate-' + number + '.md'
        save(record, directory, name, raw, head + ':' + card)
        print('CANDIDATE', number, head, candidates[number]['reason'])
    save(record, directory, 'candidates.json', json_bytes(candidates), 'Committed cards at authoritative merged implementation PR heads')
    (HERE / 'context.json').write_bytes(json_bytes(records))
    print('CAPTURED', len(record['files']), 'SOURCES; PACK_BYTES', len(pack))


def check():
    data = json.loads((HERE / 'context.json').read_text())
    if not data or '271' not in data:
        raise RuntimeError('EMPTY_OR_INCOMPLETE_SAMPLE')
    for number, record in data.items():
        for name, row in record['files'].items():
            if hashlib.sha256((HERE / 'saved' / number / name).read_bytes()).hexdigest() != row['sha256']:
                raise RuntimeError('SOURCE_DRIFT: ' + number + '/' + name)
    print('PINNED_CONTEXTS', len(data), 'SOURCES', sum(len(r['files']) for r in data.values()))
    return 0


def report():
    root = HERE.parents[3]
    saved = json.loads((HERE / 'context.json').read_text())
    results = json.loads((HERE / 'evidence/results.json').read_text())
    catalog = json.loads((HERE / 'evidence/catalog.stdout').read_text())
    red = [json.loads(line.split(' ', 1)[1])['cell'] for line in (HERE / 'evidence/production.stdout').read_text().splitlines() if line.startswith('RED ')]
    expected_rc = {name: 0 for name in results}
    expected_rc['production'] = 1  # Pre-implementation production must still refuse.
    output = {
        'status': 'ready_for_critic' if all(row['rc'] == expected_rc[name] for name, row in results.items()) else 'acceptance_failed',
        'pwd': str(root), 'base': command(['git', '-C', root, 'rev-parse', 'HEAD']).decode().strip(),
        'sha': command(['git', '-C', root, 'rev-parse', 'HEAD']).decode().strip(),
        'changed_files': ['contracts/259-fast-done-reviewer-verdikt.md', 'fixtures/workshop_project/fast_done_reviewer_259/context.py'] + sorted(str(p.relative_to(root)) for p in HERE.rglob('*') if p.is_file()),
        'cells': {'synthetic_count': len(catalog['synthetic_cells']), 'catalog': catalog,
                  'retained_context_checkout_count': sum(not name.endswith('/test-argv-not-two') for name in catalog['synthetic_cells']),
                  'parser_controls': [name for name in catalog['synthetic_cells'] if name.endswith('/test-argv-not-two')],
                  'total_count': len(catalog['synthetic_cells']) + 2 * len(catalog['historical_required']),
                  'historical_271': [json.loads(line.split(' ', 1)[1]) for line in (HERE / 'evidence/historical.stdout').read_text().splitlines() if line.startswith(('GREEN ', 'RED '))],
                  'production_red_count': len(red)},
        'stabs': {'count': len(catalog['stabs']), 'bindings': catalog['stabs'],
                  'raw': (HERE / 'evidence/stabs.stdout').read_text()},
        'production_red_cells': red,
        'checks_raw_rc': {name: result['rc'] for name, result in results.items()},
        'git_status_short': command(['git', '-C', root, 'status', '--short']).decode(),
        'design_finding': ['required_test:1578-1581 rejects real prefix/context; :1592-1593 raises FAST_TRACK_TEST_CI for active=[] (recorded consultant diagnosis).',
                           'All alternative committed TEST argv are inspected without rewriting: saved/271/candidates.json; the extra-argv synthetic neighbor still refuses.',
                           'Checkout proof now comes from the exact selected job log, not run.pull_requests or current PR base.',
                           'Requested check_context.sh --forward was absent (initial rc2); added the existing family-266 local-clone future-tag proof, without changing prior cases or expectations.'],
        'candidate_findings': json.loads((HERE / 'saved/271/candidates.json').read_text()),
        'merge_ref_evidence': dict(saved['271']['merge_ref_evidence'],
            raw_checkout_lines=[line for line in (HERE / 'saved/271/job-153894206372.log').read_text().splitlines()
                                if 'HEAD is now at ' in line or '[command]/usr/bin/git checkout --progress --force refs/remotes/pull/' in line
                                or ':refs/remotes/pull/1448/merge' in line and ' fetch ' in line]),
        'boundary_decision': 'Exact selected job/run log; primary product checkout only; M/H/B/PR coherence; reachable ancestor B <= H; log unavailable rc1 fail-closed.',
        'allowlist_design': {'zone': 'scripts/qualified_runners_259/contexts/', 'binding': 'manifest on installation I; canonicalRemote/profile/workflow/job/lane/source/provenance',
                             'canon': 'standard YAML structural comparison of metadata and ordered prefix through target', 'unchanged': 'runner/blob/lane/check/step/CI/scope/reviewer'},
        'zones_needing_owner_word': [],
        'residuals': ['No card/291 repair is permitted. A second card from 275–287 is a separate release /42 condition held by consultant, not v3 acceptance.',
                      'Production unchanged; this is a fixture reference, independent critic/adversary qualification remains required.',
                      'No commit/push; full committed-candidate pre_critic belongs to orchestrator.'],
        'existing_section_summary': 'Both public CLI, curl transport, existing Git worlds, whole runner trust pins, unchanged prior 259 regression.',
        'commits_created': False, 'push_performed': False,
    }
    (HERE / 'report.json').write_bytes(json_bytes(output))
    print(HERE / 'report.json')
    return 0


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--capture', action='store_true')
    parser.add_argument('--report', action='store_true')
    args = parser.parse_args()
    try:
        if args.capture:
            capture()
        sys.exit(report() if args.report else check())
    except (OSError, ValueError, KeyError, RuntimeError) as error:
        print('NOT_IMPLEMENTED:', error)
        sys.exit(2)
