#!/usr/bin/env python3
"""Independent literals, isolated Git worlds, real judge tools, no network."""
import argparse
import ast
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import shutil
import build as build260
from pinned import ROOT, SUBJECT, probe252 as old, blob

HERE = Path(__file__).resolve().parent
SOURCE = 'governance/decisions/architecture-merges.json'
OWNER_SNAPSHOT = 'governance/decisions/L2-R-1126.json'
REPO = old.REPOSITORY
CELLS = {
    'l1': (0, None), 'exception-r': (0, None), 'exception-sankcija': (0, None),
    'l1-l2-phase': (1, 'CRITIC_VERDICT_INVALID'),
    'exception-text': (1, 'CRITIC_VERDICT_INVALID'),
    'exception-r-short': (1, 'CRITIC_VERDICT_INVALID'),
    'exception-r-suffix': (1, 'CRITIC_VERDICT_INVALID'),
    'l2-owner': (0, None), 'l2-source-ancestor': (0, None),
    'l2-no-record': (1, 'L2_OWNER_APPROVAL_BINDING_MISMATCH'),
    'l2-no-source': (1, 'L2_OWNER_APPROVAL_REQUIRED'),
    'l2-other-head-record': (1, 'L2_OWNER_APPROVAL_BINDING_MISMATCH'),
    'l2-other-pr-record': (1, 'L2_OWNER_APPROVAL_BINDING_MISMATCH'),
    'l2-other-repo-record': (1, 'L2_OWNER_APPROVAL_BINDING_MISMATCH'),
    'l2-stale-before': (1, 'L2_OWNER_APPROVAL_BINDING_MISMATCH'),
    'l2-stale-after': (1, 'L2_OWNER_APPROVAL_BINDING_MISMATCH'),
    'l2-stale-delta': (1, 'L2_OWNER_APPROVAL_BINDING_MISMATCH'),
    'l2-pr-record-only': (1, 'L2_OWNER_APPROVAL_BINDING_MISMATCH'),
    'l2-duplicate-record': (1, 'L2_OWNER_APPROVAL_BINDING_MISMATCH'),
    'l2-invalid-record': (1, 'L2_OWNER_APPROVAL_INVALID'),
    'l2-final-fail': (1, 'BASELINE_NOT_PASS'),
    'l2-base-outside-protected': (1, 'L2_OWNER_APPROVAL_BINDING_MISMATCH'),
    'l2-owner-snapshot-differs': (1, 'BASELINE_NOT_PASS'),
    'l2-schema-empty': (2, 'DOOR_INFRA_ERROR'),
    'l2-schema-type-invalid': (2, 'DOOR_INFRA_ERROR'),
    'l2-schema-array': (2, 'DOOR_INFRA_ERROR'),
    'l2-schema-string': (2, 'DOOR_INFRA_ERROR'),
    'l2-schema-null': (2, 'DOOR_INFRA_ERROR'),
    'l2-schema-object-only': (2, 'DOOR_INFRA_ERROR'),
    'l2-schema-invalid-keyword': (2, 'DOOR_INFRA_ERROR'),
    'l2-schema-empty-file': (2, 'DOOR_INFRA_ERROR'),
    'l2-nonbaseline-error': (1, 'BASELINE_NOT_PASS'),
    'l2-ci-red': (1, 'CI_NOT_GREEN_ON_HEAD'),
    'l2-files-stale': (1, 'CI_NOT_GREEN_ON_HEAD'),
    'l2-page-two-red': (1, 'CI_NOT_GREEN_ON_HEAD'),
    'l2-classified-l3': (1, 'L3_OWNER_APPROVAL_REQUIRED'),
    'l2-classified-l1': (1, 'BASELINE_LEVEL_MISMATCH'),
    'l2-no-approval': (1, 'L2_OWNER_APPROVAL_REQUIRED'),
    'other-head': old.CELLS['other-head'], 'trace-other-head': old.CELLS['trace-other-head'],
    'ci-red': old.CELLS['ci-red'], 'critic-is-author': old.CELLS['critic-is-author'],
    'merger-is-critic': old.CELLS['merger-is-critic'],
    'baseline-fail': old.CELLS['baseline-fail'], 'l2': old.CELLS['l2'], 'l3': old.CELLS['l3'],
}

FAKE_NODE = r'''#!/usr/bin/env python3
import hashlib, json, os, pathlib, sys
args = sys.argv[1:]
if args[0] not in ('-p', 'tooling/checks/cli.js', 'tooling/checks/approval-channel.js'):
    os.execv(os.environ['TOY_REAL_NODE'], [os.environ['TOY_REAL_NODE']] + args)
s = json.loads(pathlib.Path(os.environ['TOY_STATE']).read_text())
def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode()).hexdigest()
with open(os.environ['TOY_EVENTS'], 'a') as f: f.write(json.dumps(['node'] + args) + '\n')
if args[0] == '-p':
    print(digest(json.loads(pathlib.Path(args[-1]).read_text())))
    sys.exit(0)
if args[0] == 'tooling/checks/approval-channel.js':
    assert args[1] == '--out' and len(args) == 3
    pathlib.Path(args[2]).write_text('{}\n')
    sys.exit(0)
assert args[0] == 'tooling/checks/cli.js'
a = args[1:]
current = json.loads(pathlib.Path('governance/current.json').read_text())
if a[0] == 'snapshot':
    assert a[1] == '--out' and len(a) == 3
    pathlib.Path(a[2]).write_text(json.dumps(current))
    print(json.dumps({'digest': digest(current), 'approval': 'NOT_GRANTED'}))
    sys.exit(0)
assert a[0] == 'check'
assert a[1::2] == ['--base', '--base-digest', '--approval-trust', '--report']
base, pin, trust, report_path = a[2::2]
assert pathlib.Path(trust).is_file()
b = json.loads(pathlib.Path(base).read_text())
m = [k for k in sorted(set(b) | set(current)) if b.get(k) != current.get(k)]
findings = [{'code': 'BASELINE_MISMATCH', 'section': k, 'severity': 'error'} for k in m]
if digest(b) != pin: findings = [{'code': 'BASELINE_DIGEST_MISMATCH', 'severity': 'error'}]
base_findings = list(findings)
if s.get('nonbaseline_error') and m: findings.append({'code': 'MODULE_INVALID', 'severity': 'error'})
fail = bool(findings) or (s.get('final_fail') and not m)
result = {'baselineStatus': 'FAIL' if fail else 'PASS', 'requiredModelGate': 'FAIL' if fail else 'PASS',
          'incompatibleContracts': [], 'findings': findings,
          'changeClassification': {'minimumLevel': 'L3' if 'resources' in m else 'L2' if m else 'L1'}}
pathlib.Path(report_path).write_text(json.dumps({'baseline': {'findings': base_findings}}))
print(json.dumps(result))
sys.exit(1 if fail else 0)
'''


def canonical(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode()).hexdigest()


def world(tmp, name, files):
    l2 = name.startswith('l2-') and name != 'l2-no-approval'
    old_case = ('l3' if name == 'l2-classified-l3' else 'one-account' if name == 'l2-classified-l1'
                else 'l2' if l2 or name == 'l2-no-approval' else name if name in old.CELLS else 'one-account')
    p, h, env, argv, sha = old.world(tmp, old_case, files[SUBJECT])
    env['TOY_REAL_NODE'] = shutil.which('node')
    # Installation corruption, not an untrusted owner record; keep a valid act.
    schemas = {'l2-schema-empty': '{}', 'l2-schema-type-invalid': '{"type":123}',
               'l2-schema-array': '[]', 'l2-schema-string': '"schema"',
               'l2-schema-null': 'null', 'l2-schema-object-only': '{"type":"object"}',
               'l2-schema-empty-file': ''}
    if name in schemas or name == 'l2-schema-invalid-keyword':
        files = dict(files)
        if name == 'l2-schema-invalid-keyword':
            schema = json.loads((HERE / 'approval.schema.json').read_text())
            # Ignored by instance validation, but forbidden by the metaschema.
            schema['title'] = 123
            files['config/architecture_l2.schema.json'] = json.dumps(schema)
        else:
            files['config/architecture_l2.schema.json'] = schemas[name]
    for path, body in files.items():
        if path != SUBJECT:
            old.write(h, path, body)
    old.write(tmp, 'bin/node', FAKE_NODE).chmod(0o755)
    argv = list(map(str, argv))
    path = argv[7]
    text = (h / path).read_text()
    if l2: text = text.replace('фаза=L1;', 'фаза=L2;')
    if name == 'l1-l2-phase': text = text.replace('фаза=L1;', 'фаза=L2;')
    exception = {'exception-r': 'R-1126', 'exception-sankcija': 'SANKCIJA-owner.1',
                 'exception-text': 'anything', 'exception-r-short': 'R-126',
                 'exception-r-suffix': 'R-1126-extra'}.get(name)
    if exception: text = text.replace('исключение=нет;', 'исключение=' + exception + ';')
    old.write(h, path, text)
    evidence = old.commit(h, '260 evidence and installation', 'critic')
    old.git(h, 'update-ref', 'refs/remotes/origin/main', evidence)
    argv[5] = evidence
    if l2: argv += ['--level', 'L2']
    if l2:
        base = old.git(p, 'rev-parse', sha + '^')
        baseline = json.loads(old.git(p, 'show', base + ':governance/baseline/approved.json'))
        current = json.loads((p / 'governance/current.json').read_text())
        delta = subprocess.run(['git', '-C', str(p), 'diff', '--binary', '--full-index', '--no-ext-diff',
                                '--no-renames', base, sha, '--'], capture_output=True, check=True).stdout
        record = {'decision': 'R-1126', 'repository': REPO, 'pr': 42, 'head': sha, 'baseCommit': base,
                  'beforeDigest': canonical(baseline), 'afterDigest': canonical(current),
                  'deltaSha256': hashlib.sha256(delta).hexdigest(), 'snapshot': OWNER_SNAPSHOT}
        local_record = dict(record)
        if name == 'l2-other-head-record': record['head'] = base
        if name == 'l2-other-pr-record': record['pr'] = 43
        if name == 'l2-other-repo-record': record['repository'] = 'another/architecture'
        for case, field in [('l2-stale-before', 'beforeDigest'), ('l2-stale-after', 'afterDigest'), ('l2-stale-delta', 'deltaSha256')]:
            if name == case: record[field] = 'f' * 64
        if name == 'l2-invalid-record': record['unexpected'] = True
        records = [] if name in ('l2-no-record', 'l2-pr-record-only') else [record]
        if name == 'l2-duplicate-record': records.append(dict(record))
        old.git(p, 'switch', '-q', 'main')
        if name == 'l2-base-outside-protected':
            # Separate publication history; base remains an ancestor of head,
            # but cannot be an ancestor of this protected root.
            old.git(p, 'switch', '--orphan', 'owner-publication')
            old.write(p, 'governance/baseline/approved.json', json.dumps(baseline))
        if name != 'l2-no-source':
            old.write(p, SOURCE, json.dumps({'format': 'complior.architecture-merge-approvals/1', 'approvals': records}))
        old.write(p, OWNER_SNAPSHOT, json.dumps(baseline if name == 'l2-owner-snapshot-differs' else current))
        protected = old.commit(p, 'protected owner publication')
        if name == 'l2-source-ancestor':
            old.write(p, 'later.txt', 'unrelated owner publication\n')
            protected = old.commit(p, 'later own version')
            old.git(p, 'tag', 'frozen/contracts/999/99', protected)
        old.git(p, 'update-ref', 'refs/remotes/origin/main', protected)
        old.git(p, 'switch', '-q', 'pr-42')
        if name == 'l2-pr-record-only':
            old.write(p, '.git/info/exclude', SOURCE + '\n')
            old.write(p, SOURCE, json.dumps({'format': 'complior.architecture-merge-approvals/1', 'approvals': [local_record]}))
    state = json.loads((tmp / 'state.json').read_text())
    if name in ('l2-ci-red', 'l2-files-stale'):
        state['pages'][0]['check_runs'].append({'name': 'FILES.sha256' if name == 'l2-files-stale' else 'quality',
                                               'status': 'completed', 'conclusion': 'failure'})
    if name == 'l2-page-two-red':
        state['pages'].append({'check_runs': [{'name': 'integrity', 'status': 'completed', 'conclusion': 'failure'}]})
    state['final_fail'] = name == 'l2-final-fail'
    state['nonbaseline_error'] = name == 'l2-nonbaseline-error'
    old.write(tmp, 'state.json', json.dumps(state))
    return p, h, env, argv, sha


def cell(files, name):
    with tempfile.TemporaryDirectory(prefix='architecture-260-') as directory:
        tmp = Path(directory)
        p, h, env, argv, sha = world(tmp, name, files)
        before, installation = old.fingerprint(p), old.fingerprint(h)
        expected, reason = CELLS[name]
        result = old.call(argv, p, env)
        events = [json.loads(line) for line in (tmp / 'events.jsonl').read_text().splitlines()] if (tmp / 'events.jsonl').exists() else []
        merges = [e for e in events if e[:3] == ['gh', 'pr', 'merge']]
        if expected == 0:
            parents = old.git(p, 'rev-list', '--parents', '-n', '1', 'HEAD').split()
            ok = (result.returncode == 0 and merges == [['gh', 'pr', 'merge', '42', '-R', REPO,
                   '--merge', '--match-head-commit', sha]] and len(parents) == 3 and parents[2] == sha)
        else:
            diagnostic = (reason in result.stdout.splitlines() if expected != 2 else
                          any(line.startswith(reason + ':') for line in result.stderr.splitlines()))
            ok = (result.returncode == expected and diagnostic
                  and not merges and old.fingerprint(p) == before)
        ok = ok and old.fingerprint(h) == installation and 'Traceback' not in result.stderr
        return ok, result


def main():
    import judge_probe
    all_cells = {**CELLS, **judge_probe.CELLS}
    def evaluate(files, name):
        return (judge_probe.cell if name in judge_probe.CELLS else cell)(files, name)
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    for option in ('model', 'stabs', 'catalog', 'sintaksis'): g.add_argument('--' + option, action='store_true')
    g.add_argument('--repo', type=Path)
    ap.add_argument('--case', choices=all_cells)
    ap.add_argument('--production-residuals', action='store_true',
                    help='exercise the two adversary residual mutations against --repo')
    args = ap.parse_args()
    if args.production_residuals and (not args.repo or args.case):
        ap.error('--production-residuals requires --repo without --case')
    if not os.environ.get('TMPDIR'):
        (ROOT / 'tmp').mkdir(exist_ok=True)
        os.environ['TMPDIR'] = str(ROOT / 'tmp')
        tempfile.tempdir = str(ROOT / 'tmp')
    if not args.catalog and not args.sintaksis:
        from verify import capacity
        capacity()
    if args.catalog:
        for name, value in all_cells.items(): print('CELL', name, *value)
        for name, (bad, good, *_) in build260.LINKS.items():
            assert bad in all_cells and good in all_cells
            print('LINK', name, bad, good)
        print('CELLS', len(all_cells), 'STABS', len(build260.LINKS))
        return 0
    files = build260.files()
    if args.repo:
        files = {path: (args.repo.resolve() / path).read_text() for path in files if (args.repo.resolve() / path).is_file()}
    if args.production_residuals:
        failures = 0
        for name in ('base-not-protected', 'candidate-is-baseline'):
            bad, good, *_ = build260.LINKS[name]
            honest, _ = evaluate(files, bad)
            bad_ok, result = evaluate(build260.mutated(name, files), bad)
            neighbor, _ = evaluate(build260.mutated(name, files), good)
            caught = honest and not bad_ok and neighbor and result.returncode == 0
            print('PRODUCTION_STAB', name, 'NAMED_RED', caught, 'HONEST_CONTROL', honest,
                  'HONEST_NEIGHBOR', neighbor, 'rc=' + str(result.returncode),
                  json.dumps({'stdout': result.stdout, 'stderr': result.stderr}, ensure_ascii=False))
            failures += not caught
        print('FAILURES', failures)
        return int(bool(failures))
    if args.sintaksis:
        for p in HERE.glob('*.py'): ast.parse(p.read_text(), filename=str(p))
        ast.parse(build260.files()['scripts/architecture_l2.py'])
        with tempfile.TemporaryDirectory(prefix='syntax-260-') as t:
            p = old.write(Path(t), 'model.sh', files[SUBJECT])
            subprocess.run(['bash', '-n', p], check=True)
            if os.environ.get('VALIDATE_STD_SHELLCHECK'):
                subprocess.run([os.environ['VALIDATE_STD_SHELLCHECK'], '-s', 'bash', str(p)], check=True)
        print('SYNTAX 0')
        return 0
    failures = 0
    for name in [args.case] if args.case else all_cells:
        ok, result = evaluate(files, name)
        print('CELL', name, 'OK' if ok else 'RED', 'rc=' + str(result.returncode),
              json.dumps({'stdout': result.stdout, 'stderr': result.stderr}, ensure_ascii=False))
        failures += not ok
    if args.stabs and not failures:
        for name, (bad, good, *_) in build260.LINKS.items():
            mutated = build260.mutated(name)
            bad_ok, bad_result = evaluate(mutated, bad)
            neighbor, _ = evaluate(mutated, good)
            precise_wrong_refusal = (name in ('self-author', 'self-merger') and bad_result.returncode == 1
                                     and bad_result.stdout == 'ACTOR_TRACE_MISMATCH\n' and not bad_result.stderr)
            precise_schema_refusal = (name == 'schema-error-is-record' and bad_result.returncode == 1
                                      and bad_result.stdout == 'L2_OWNER_APPROVAL_INVALID\n' and not bad_result.stderr)
            caught = not bad_ok and neighbor and (bad_result.returncode == 0 or precise_wrong_refusal or precise_schema_refusal)
            print('STAB', name, 'NAMED_RED', caught, 'HONEST_NEIGHBOR', neighbor)
            failures += not caught
    print('FAILURES', failures)
    return int(bool(failures))


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, ValueError, RuntimeError, AssertionError, subprocess.SubprocessError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        sys.exit(2)
