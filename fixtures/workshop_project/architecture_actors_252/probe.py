#!/usr/bin/env python3
"""CLI acceptance: real Git, models_actual and check_sud_model; fake network/npm only."""
import argparse
import ast
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import build
import report_model

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
REPOSITORY = 'a3ka/CompliorOS-architecture'

# Literal oracle known before any subject runs. Every negative also has the
# same conformant one-account world as its neighbor; representation neighbors
# are separate positive cells, not blanket normalization exceptions.
CELLS = {
    'one-account': (0, None), 'detached': (0, None),
    'steward-author': (0, None), 'renamed-sessions': (0, None),
    'same-model-actors': (0, None), 'registry-permuted': (0, None),
    'evidence-ancestor': (0, None), 'worktree-shadow': (0, None),
    'sud-field-order': (0, None), 'sud-tab-separator': (0, None),
    'narrative-prose': (0, None), 'narrative-unicode': (0, None),
    'repeat-sud-tight': (1, 'CRITIC_VERDICT_INVALID'),
    'repeat-sud-space': (1, 'CRITIC_VERDICT_INVALID'),
    'repeat-sud-blank': (1, 'CRITIC_VERDICT_INVALID'),
    'verdict-invalid-utf8': (1, 'CRITIC_VERDICT_INVALID'),
    'verdict-nul': (1, 'CRITIC_VERDICT_INVALID'),
    'verdict-bom': (1, 'CRITIC_VERDICT_INVALID'),
    'verdict-symlink': (1, 'NO_COMMITTED_CRITIC_VERDICT'),
    'verdict-executable': (1, 'NO_COMMITTED_CRITIC_VERDICT'),
    'gh-missing': (2, 'DOOR_INFRA_ERROR:'),
    'other-head': (1, 'VERDICT_OBJECT_MISMATCH'),
    'fail': (1, 'NO_CRITIC_ACCEPT_ON_HEAD'),
    'escalate': (1, 'NO_CRITIC_ACCEPT_ON_HEAD'),
    'critic-is-author': (1, 'ACTORS_NOT_INDEPENDENT'),
    'merger-is-author': (1, 'ACTORS_NOT_INDEPENDENT'),
    'merger-is-critic': (1, 'ACTORS_NOT_INDEPENDENT'),
    'model-foreign': (1, 'CRITIC_MODEL_MISMATCH'),
    'model-bare': (1, 'CRITIC_MODEL_MISMATCH'),
    'model-padding': (1, 'CRITIC_MODEL_MISMATCH'),
    'model-delimiter': (1, 'CRITIC_VERDICT_INVALID'),
    'invalid-session': (1, 'EVIDENCE_ARGUMENT_INVALID'),
    'no-verdict': (1, 'NO_COMMITTED_CRITIC_VERDICT'),
    'worktree-only': (1, 'NO_COMMITTED_CRITIC_VERDICT'),
    'worktree-repair': (1, 'NO_CRITIC_ACCEPT_ON_HEAD'),
    'unreachable-ref': (1, 'EVIDENCE_REF_NOT_AUTHORIZED'),
    'not-in-head': (1, 'EVIDENCE_REF_NOT_AUTHORIZED'),
    'verdict-after-ref': (1, 'NO_COMMITTED_CRITIC_VERDICT'),
    'wrong-author-binding': (1, 'VERDICT_BINDING_MISMATCH'),
    'wrong-pr-binding': (1, 'VERDICT_BINDING_MISMATCH'),
    'trace-other-head': (1, 'ACTOR_TRACE_MISMATCH'),
    'author-base-object': (0, None), 'merger-unbound': (0, None),
    'trace-author-denied': (1, 'ACTOR_TRACE_MISMATCH'),
    'trace-critic-wrong-role': (1, 'ACTOR_TRACE_MISMATCH'),
    'trace-critic-foreign-model': (1, 'ACTOR_TRACE_MISMATCH'),
    'trace-missing': (2, 'DOOR_INFRA_ERROR:'),
    'duplicate-model-field': (1, 'CRITIC_VERDICT_INVALID'),
    'foreign-model-field': (1, 'CRITIC_VERDICT_INVALID'),
    'registry-unresolved': (1, 'CRITIC_MODEL_UNRESOLVED'),
    'ci-red': (1, 'CI_NOT_GREEN_ON_HEAD'),
    'ci-page-two-red': (1, 'CI_NOT_GREEN_ON_HEAD'),
    'architecture-missing': (1, 'CI_NOT_GREEN_ON_HEAD'),
    'architecture-foreign-app': (1, 'CI_NOT_GREEN_ON_HEAD'),
    'checkout-main': (1, 'CHECKOUT_NOT_AT_PR_HEAD'),
    'checkout-dirty': (1, 'CHECKOUT_DIRTY'),
    'baseline-fail': (1, 'BASELINE_NOT_PASS'),
    'l2': (1, 'L2_OWNER_APPROVAL_REQUIRED'),
    'l3': (1, 'L3_OWNER_APPROVAL_REQUIRED'),
    'no-work-item': (1, 'NO_COMPLIOR_ID'),
}
for argument in ('ref', 'path', 'session', 'flag', 'pr'):
    for availability in ('failed', 'missing'):
        CELLS['argument-' + argument + '-gh-' + availability] = (1, 'EVIDENCE_ARGUMENT_INVALID')

FAKE_GH = '''#!/usr/bin/env python3
import json, os, pathlib, subprocess, sys
s = json.loads(pathlib.Path(os.environ['TOY_STATE']).read_text())
a = sys.argv[1:]
with open(os.environ['TOY_EVENTS'], 'a') as f: f.write(json.dumps(['gh'] + a) + '\\n')
if a[:2] == ['pr', 'view']: print(json.dumps(s['pr']))
elif a == ['api', 'user']: print(json.dumps({'login': 'a3ka'}))
elif a[0] == 'api' and a[-1].endswith('/reviews'): print('[]')
elif a[0] == 'api' and a[-1].endswith('/check-runs'):
    for page in s['pages'] if '--paginate' in a else s['pages'][:1]: print(json.dumps(page))
elif a[:2] == ['pr', 'merge']:
    # The fixture doesn't enforce match-head: the observer must catch its absence.
    subprocess.run(['git', 'switch', '-q', 'main'], check=True)
    subprocess.run(['git', '-c', 'user.name=orchestrator', '-c', 'user.email=orchestrator@dev-harness.local',
                    'merge', '-q', '--no-ff', 'pr-42', '-m', 'toy merge'], check=True)
else: sys.exit(43)
'''
FAKE_NPM = '''#!/usr/bin/env python3
import json, os, pathlib, sys
with open(os.environ['TOY_EVENTS'], 'a') as f: f.write(json.dumps(['npm'] + sys.argv[1:]) + '\\n')
expected = ['run', 'check', '--', '--base', 'governance/baseline/approved.json', '--report']
if sys.argv[1:7] != expected or len(sys.argv) not in (7, 8): sys.exit(43)
b = json.loads(pathlib.Path('governance/baseline/approved.json').read_text())
c = json.loads(pathlib.Path('governance/current.json').read_text())
m = [k for k in sorted(set(b) | set(c)) if b.get(k) != c.get(k)]
s = json.loads(pathlib.Path(os.environ['TOY_STATE']).read_text())
print(json.dumps({'baselineStatus': 'FAIL' if m or s['baseline_fail'] else 'PASS',
 'findings': [{'code': 'BASELINE_MISMATCH', 'section': k} for k in m],
 'contractReadiness': {'incompatibleContracts': []}}))
if len(sys.argv) == 8:
    pathlib.Path(sys.argv[7]).write_text(json.dumps({
        'format': 'complioros-architecture-report/2.3',
        'baseline': {'status': 'FAIL' if m or s['baseline_fail'] else 'PASS',
                     'findings': [{'code': 'BASELINE_MISMATCH', 'section': k} for k in m],
                     'compatibility': {'metrics': {'incompatibleContracts': []}}},
        'contractReadiness': {'incompatibleContracts': []}}))
sys.exit(2)
'''


def call(argv, cwd, env=None):
    return subprocess.run(list(map(str, argv)), cwd=cwd, env=env, capture_output=True, text=True)


def git(root, *args):
    p = call(['git', '-C', root, *args], root)
    if p.returncode:
        raise RuntimeError('GIT_WORLD ' + repr(args) + ' ' + p.stderr)
    return p.stdout.strip()


def write(root, path, text):
    target = root / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding='utf-8')
    return target


def commit(root, message, author='architect'):
    git(root, 'add', '.')
    git(root, '-c', 'user.name=' + author, '-c', 'user.email=' + author + '@dev-harness.local',
        'commit', '-qm', message)
    return git(root, 'rev-parse', 'HEAD')


def init(root):
    root.mkdir()
    git(root, 'init', '-q', '-b', 'main')


def trace(tmp, session, role, model, sha):
    events = [
        {'type': 'message', 'message': {'role': 'user', 'content': [{'type': 'text', 'text': 'OBJECT=' + sha}]}},
        {'agent': role},
        {'type': 'model_change', 'model': model, 'resolvedModelIsFallback': False},
    ]
    write(tmp, 'sessions/' + session + '.jsonl', '\n'.join(json.dumps(e, separators=(',', ':')) for e in events) + '\n')


def fingerprint(root):
    files = {str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest()
             for p in root.rglob('*') if p.is_file() and '.git' not in p.relative_to(root).parts}
    return (git(root, 'rev-parse', 'HEAD'), git(root, 'for-each-ref', '--format=%(refname) %(objectname)'),
            git(root, 'status', '--porcelain'), git(root, 'ls-files', '--stage'), files)


def world(tmp, case, script, project_factory=None):
    project, harness = tmp / 'architecture', tmp / 'harness'
    if project_factory is not None:
        sha, other = project_factory(project)
    else:
        init(project)
        base = {'moduleBoundaries': ['api'], 'resources': {'identity': 'owner'}}
        current = json.loads(json.dumps(base))
        write(project, 'governance/baseline/approved.json', json.dumps(base))
        write(project, 'governance/current.json', json.dumps(current))
        commit(project, 'baseline')
        git(project, 'switch', '-qc', 'pr-42')
        if case == 'l2': current['moduleBoundaries'].append('other')
        if case == 'l3': current['resources']['identity'] = 'public'
        write(project, 'governance/current.json', json.dumps(current))
        write(project, 'model.md', 'L1 relational correction\n' + case + '\n')
        sha = commit(project, 'arch(L1): COMPLIOR-252 ' + case)
        other = git(project, 'rev-parse', 'HEAD^')
    registry = json.loads(build.pinned('config/agent_models.json'))
    if case == 'registry-permuted':
        keys = list(registry['models'])
        values = list(registry['models'].values())
        registry['models'] = dict(zip(keys, values[1:] + values[:1]))
    assigned = registry['models'][registry['tiers'][registry['roles']['critic']]['model'][1:]]
    foreign = next(m for m in registry['models'].values() if m != assigned)
    sessions = ['Author252', 'Critic252', 'Merger252']
    if case == 'renamed-sessions': sessions = ['s.912-alpha', 's.913-beta', 's.914-gamma']
    if case == 'invalid-session': sessions[0] = 'Author[252]'
    if case == 'critic-is-author': sessions[1] = sessions[0]
    if case == 'merger-is-author': sessions[2] = sessions[0]
    if case == 'merger-is-critic': sessions[2] = sessions[1]
    a, c, m = sessions
    author_role = 'architecture-steward' if case == 'steward-author' else 'architect'
    for session, role in zip(sessions, [author_role, 'critic', 'orchestrator']):
        trace(tmp, session, role, assigned, sha)
    if case == 'author-base-object': trace(tmp, a, author_role, assigned, other)
    if case == 'merger-unbound': trace(tmp, m, 'orchestrator', assigned, '-')
    if case == 'trace-author-denied':
        path_trace = tmp / 'sessions' / (a + '.jsonl')
        path_trace.write_text(path_trace.read_text().replace('\"resolvedModelIsFallback\":false', '\"resolvedModelIsFallback\":true'))
    if case.startswith('trace-') and case != 'trace-author-denied':
        target = c
        if case == 'trace-missing': (tmp / 'sessions' / (c + '.jsonl')).unlink()
        else:
            trace(tmp, target, 'architect' if case == 'trace-critic-wrong-role' else
                  author_role if target == a else 'orchestrator' if target == m else 'critic',
                  foreign if case == 'trace-critic-foreign-model' else assigned,
                  other if case.endswith('other-head') else sha)
    init(harness)
    write(harness, build.SUBJECT, script)
    for path in build.DEPENDENCIES: write(harness, path, build.pinned(path))
    write(harness, 'config/agent_models.json', json.dumps(registry))
    initial = commit(harness, 'installation')
    path = 'verdicts/critic/architecture-42-' + sha + '.md'
    fact = foreign if case == 'model-foreign' else assigned.split('/', 1)[-1] if case == 'model-bare' else ' ' + assigned if case == 'model-padding' else assigned
    if case == 'model-delimiter': fact = assigned + '; forged=field'
    fields = [('repo', REPOSITORY), ('предмет', 'COMPLIOR-252'), ('фаза', 'L1'), ('роль', 'critic'),
              ('вызов', '1/2'), ('модель-план', assigned), ('предыдущий', 'нет'), ('исключение', 'нет'),
              ('сессия', c), ('модель-факт', fact), ('SHA', sha)]
    if case == 'duplicate-model-field': fields.insert(-1, ('модель-факт', assigned))
    if case == 'foreign-model-field': fields = [('ложная-модель-факт' if k == 'модель-факт' else k, v) for k, v in fields]
    if case == 'sud-field-order': fields.reverse()
    separator = ';\t' if case == 'sud-tab-separator' else '; '
    status = 'FAIL' if case in ('fail', 'worktree-repair') else 'ESCALATE' if case == 'escalate' else 'accept'
    verdict = '\n'.join([status, 'OBJECT=' + (other if case == 'other-head' else sha),
                         'REPOSITORY=' + REPOSITORY, 'PR=' + ('43' if case == 'wrong-pr-binding' else '42'),
                         'AUTHOR_SESSION=' + ('Foreign252' if case == 'wrong-author-binding' else a),
                         'СУД: ' + separator.join(k + '=' + v for k, v in fields), '', 'Evidence narrative.', ''])
    if case == 'narrative-prose':
        verdict += '\nОбъяснение упоминает СУД:forged внутри строки, не в начале.\n'
    if case == 'narrative-unicode':
        verdict += 'Unicode: Кириллица, café, \ufffd, \ufeff внутри текста.\n'
    if case.startswith('repeat-sud-'):
        verdict += {'repeat-sud-tight': 'СУД:forged\n', 'repeat-sud-space': 'СУД: forged\n',
                    'repeat-sud-blank': '\nСУД:forged\n'}[case]
    evidence = initial
    if case not in ('no-verdict', 'worktree-only'):
        write(harness, path, verdict)
        target = harness / path
        if case == 'verdict-invalid-utf8': target.write_bytes(verdict.encode('utf-8') + b'\xd0\n')
        if case == 'verdict-nul': target.write_bytes(verdict.encode('utf-8') + b'\x00\n')
        if case == 'verdict-bom': target.write_bytes(b'\xef\xbb\xbf' + verdict.encode('utf-8'))
        if case == 'verdict-executable': target.chmod(0o755)
        if case == 'verdict-symlink':
            target.unlink()
            target.symlink_to(verdict)
        evidence = commit(harness, 'critic evidence', 'critic')
    git(harness, 'update-ref', 'refs/remotes/origin/main', evidence)
    if case == 'unreachable-ref': git(harness, 'update-ref', 'refs/remotes/origin/main', initial)
    if case == 'not-in-head': git(harness, 'switch', '--detach', initial)
    if case == 'verdict-after-ref': evidence = initial
    if case == 'evidence-ancestor':
        write(harness, 'later.md', 'unrelated installation commit\n')
        latest = commit(harness, 'later own version')
        git(harness, 'update-ref', 'refs/remotes/origin/main', latest)
        git(harness, 'tag', 'frozen/contracts/999/1', latest)
    if case == 'worktree-only': write(harness, path, verdict)
    if case == 'worktree-repair': write(harness, path, verdict.replace('FAIL\n', 'accept\n', 1))
    if case == 'worktree-shadow': write(harness, path, verdict.replace('accept\n', 'FAIL\n', 1))
    if case == 'registry-unresolved':
        registry['roles'].pop('critic')
        write(harness, 'config/agent_models.json', json.dumps(registry))
    if case == 'detached': git(project, 'switch', '--detach', sha)
    if case == 'checkout-main': git(project, 'switch', 'main')
    if case == 'checkout-dirty': write(project, 'model.md', 'dirty\n')
    checks = [{'name': 'architecture', 'status': 'completed', 'conclusion': 'success', 'app': {'slug': 'github-actions'}}]
    if case == 'ci-red': checks[0]['conclusion'] = 'failure'
    if case == 'architecture-missing': checks[0]['name'] = 'unrelated'
    if case == 'architecture-foreign-app': checks[0]['app']['slug'] = 'foreign'
    pages = [{'check_runs': checks}]
    if case == 'ci-page-two-red': pages.append({'check_runs': [{'name': 'later', 'status': 'completed', 'conclusion': 'failure'}]})
    state = {'pr': {'title': 'arch(L1): ' + ('no identifier' if case == 'no-work-item' else 'COMPLIOR-252'),
                    'author': {'login': 'a3ka'}, 'headRefOid': sha, 'baseRefName': 'main'},
             'pages': pages, 'baseline_fail': case == 'baseline-fail'}
    write(tmp, 'state.json', json.dumps(state))
    for name, body in [('gh', FAKE_GH), ('npm', FAKE_NPM)]: write(tmp, 'bin/' + name, body).chmod(0o755)
    env = dict(os.environ, PATH=str(tmp / 'bin') + os.pathsep + os.environ['PATH'],
               TOY_STATE=str(tmp / 'state.json'), TOY_EVENTS=str(tmp / 'events.jsonl'),
               HARNESS_SESSION_HOME=str(tmp / 'sessions'))
    argv = ['bash', harness / build.SUBJECT, project, '42', '--evidence-ref', evidence,
            '--verdict', path, '--author-session', a, '--critic-session', c, '--merger-session', m]
    if case.startswith('argument-'):
        argument = case.split('-')[1]
        if argument == 'ref': argv[5] = 'bad'
        if argument == 'path': argv[7] = '../forbidden.md'
        if argument == 'session': argv[9] = 'Author[252]'
        if argument == 'flag': argv[4] = '--unknown'
        if argument == 'pr': argv[3] = '0'
        if case.endswith('-failed'):
            write(tmp, 'bin/gh', '#!/bin/sh\nprintf \'%s\\n\' \'["gh","unavailable"]\' >> "$TOY_EVENTS"\nexit 1\n').chmod(0o755)
    if case == 'gh-missing' or case.endswith('-gh-missing'):
        tools = tmp / 'tools'
        tools.mkdir()
        for name in ('bash', 'python3', 'readlink', 'dirname'):
            executable = shutil.which(name)
            if not executable: raise RuntimeError('REQUIRED_TOOL ' + name)
            (tools / name).symlink_to(executable)
        env['PATH'] = str(tools)
    return project, harness, env, argv, sha


def cell(script, case, legacy=False, setup=None, expectation=None, observe=None, project_factory=None):
    with tempfile.TemporaryDirectory(prefix='actors-252-', dir=os.environ.get('TMPDIR')) as directory:
        tmp = Path(directory)
        project, harness, env, argv, sha = world(tmp, case, script, project_factory)
        if setup is not None:
            setup(tmp, project, harness, env, argv, sha)
        before, installation = fingerprint(project), fingerprint(harness)
        result = call(argv[:4] if legacy else argv, project, env)
        events = [json.loads(line) for line in (tmp / 'events.jsonl').read_text().splitlines()] if (tmp / 'events.jsonl').exists() else []
        merges = [event for event in events if event[:3] == ['gh', 'pr', 'merge']]
        expected_rc, reason = ((1, 'AUTHOR_IS_MERGER') if legacy else
                               expectation if expectation is not None else CELLS[case])
        if expected_rc == 0:
            parents = git(project, 'rev-list', '--parents', '-n', '1', 'HEAD').split()
            ok = (result.returncode == 0 and merges == [['gh', 'pr', 'merge', '42', '-R', REPOSITORY,
                   '--merge', '--match-head-commit', sha]] and len(parents) == 3 and parents[2] == sha)
        else:
            channel = result.stderr if expected_rc == 2 else result.stdout
            found = any(line.startswith(reason) for line in channel.splitlines()) if expected_rc == 2 else reason in channel.splitlines()
            ok = result.returncode == expected_rc and found and not merges and fingerprint(project) == before
            ok = ok and not any(token in result.stderr for token in
                                ('Traceback', 'FileNotFoundError', 'UnicodeDecodeError'))
            if case.startswith('argument-'):
                ok = ok and not events
            if case in ('checkout-main', 'checkout-dirty'):
                ok = ok and not any(event[0] == 'npm' for event in events)
        ok = ok and fingerprint(harness) == installation
        if observe is not None:
            ok = observe(tmp, events, result) and ok
        return ok, result


def syntax():
    for path in HERE.glob('*.py'): ast.parse(path.read_text(), filename=str(path))
    with tempfile.TemporaryDirectory(prefix='syntax-252-', dir=os.environ.get('TMPDIR')) as directory:
        scripts = [write(Path(directory), 'model.sh', report_model.model()), *HERE.glob('*.sh')]
        shellcheck = os.environ.get('VALIDATE_STD_SHELLCHECK') or shutil.which('shellcheck')
        for path in scripts:
            for argv in [argv for argv in (['bash', '-n', path],
                                           [shellcheck, '-s', 'bash', path] if shellcheck else None)
                         if argv is not None]:
                result = call(argv, ROOT)
                if result.returncode: raise RuntimeError('SYNTAX ' + result.stdout + result.stderr)
    print('SYNTAX 0')
    return 0


def main():
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group(required=True)
    for flag in ('model', 'stabs', 'catalog', 'sintaksis', 'legacy'): group.add_argument('--' + flag, action='store_true')
    group.add_argument('--repo', type=Path)
    parser.add_argument('--case', choices=CELLS)
    args = parser.parse_args()
    if args.catalog:
        for name, expectation in CELLS.items(): print('CELL', name, *expectation)
        for name, (bad, good, _, _) in build.LINKS.items():
            if bad not in CELLS or good not in CELLS: raise RuntimeError('BAD_LINK ' + name)
            print('LINK', name, bad, good)
        print('CELLS', len(CELLS), 'STABS', len(build.LINKS))
        return 0
    if args.sintaksis: return syntax()
    if args.legacy:
        ok, result = cell(build.pinned(build.SUBJECT), 'one-account', legacy=True)
        print('LEGACY', 'EXPECTED_REFUSAL' if ok else 'RED', 'rc=' + str(result.returncode), result.stdout.strip())
        return int(not ok)
    script = (args.repo.resolve() / build.SUBJECT).read_text() if args.repo else report_model.model()
    failures = 0
    cases = [args.case] if args.case else CELLS
    # Honest control is run first, in full, even for mutation mode.
    for case in cases:
        ok, result = cell(script, case)
        print('CELL', case, 'OK' if ok else 'RED', 'rc=' + str(result.returncode),
              json.dumps({'stdout': result.stdout, 'stderr': result.stderr}, ensure_ascii=False))
        failures += not ok
    if args.stabs and not failures:
        for name, (bad, good, _, _) in build.LINKS.items():
            changed = build.mutate(script, name)
            bad_ok, bad_result = cell(changed, bad)
            neighbor_ok, _ = cell(changed, good)
            # Removing independence exposes the real trace gate: a single
            # session cannot also have both author and critic roles. Its named
            # misclassification is the witness, not an arbitrary nonzero exit.
            wrong_named_refusal = (name == 'self-judge' and bad_result.returncode == 1
                                   and bad_result.stdout == 'ACTOR_TRACE_MISMATCH\n'
                                   and bad_result.stderr == '')
            caught = not bad_ok and (bad_result.returncode == 0 or wrong_named_refusal) and neighbor_ok
            print('STAB', name, 'NAMED_RED', caught, 'HONEST_NEIGHBOR', neighbor_ok)
            failures += not caught
        print('ЖИВЫХ', failures)
    print('CELLS', len(cases), 'STABS', len(build.LINKS) if args.stabs else 0, 'FAILURES', failures)
    return int(bool(failures))


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        sys.exit(2)
