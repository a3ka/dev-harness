#!/usr/bin/env python3
"""Offline Git worlds; literal expectations captured before invoking real CLIs."""
import argparse
import ast
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
from stabs import LINKS
import lifecycle
import test_requirement
import fences
import model
import reviewer_259

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BASE = 'e81b6b4dae200c523fa4c60571b9b7cb324a8b20'
# Unlike source BASE=e81b6b4d, this snapshot includes the lawful 254/256 fixture moves.
COMPAT_BASE = 'aa7bfee13d520981bc42c6aa0b65049c1c36b262'
CARD = '.harness/contracts/777-card.md'
TAG = 'done/contracts/777/1'
# Literal oracles, independent of subject implementation and disk after execution.
CELLS = {
    'scope-safe': (0, ''), 'scope-protected': (1, 'PROTECTED_PATH'),
    'scope-space': (1, 'PROTECTED_PATH'), 'scope-dash': (1, 'PROTECTED_PATH'),
    'scope-delete': (1, 'PROTECTED_PATH'), 'scope-rename-out': (1, 'PROTECTED_PATH'),
    'scope-rename-in': (1, 'PROTECTED_PATH'), 'scope-glob-deep': (1, 'PROTECTED_PATH'),
    'scope-glob-zero': (1, 'PROTECTED_PATH'), 'scope-case-sensitive': (0, ''),
    'scope-crlf': (0, ''), 'scope-empty-diff': (0, ''),
    'scope-empty-policy': (2, 'NOT_DETERMINED'), 'scope-missing-policy': (2, 'NOT_DETERMINED'),
    'scope-bad-json': (2, 'NOT_DETERMINED'), 'scope-duplicate-key': (2, 'NOT_DETERMINED'),
    'scope-two-json': (2, 'NOT_DETERMINED'), 'scope-wrong-type': (2, 'NOT_DETERMINED'),
    'scope-profile-symlink': (2, 'NOT_DETERMINED'),
    'scope-head-policy-bad': (2, 'NOT_DETERMINED'), 'scope-no-profile': (2, 'NOT_DETERMINED'),
    'scope-negation': (2, 'NOT_DETERMINED'), 'scope-absolute-pattern': (2, 'NOT_DETERMINED'),
    'scope-dotdot-pattern': (2, 'NOT_DETERMINED'), 'scope-cr-pattern': (2, 'NOT_DETERMINED'),
    'scope-question-pattern': (2, 'NOT_DETERMINED'), 'scope-invalid-glob': (2, 'NOT_DETERMINED'),
    'scope-duplicate-pattern': (2, 'NOT_DETERMINED'),
    'scope-bad-base': (2, 'NOT_DETERMINED'), 'scope-bad-head': (2, 'NOT_DETERMINED'),
    'scope-nonancestor': (2, 'NOT_DETERMINED'),
    'scope-protected-link': (1, 'PROTECTED_PATH'), 'scope-safe-link': (2, 'NOT_DETERMINED'),
    'scope-gitlink': (2, 'NOT_DETERMINED'),
    'scope-newline-path': (2, 'NOT_DETERMINED'), 'scope-absolute-ref': (2, 'NOT_DETERMINED'),
    'scope-worktree-policy': (1, 'PROTECTED_PATH'),
    'scope-policy-change': (1, 'PROTECTED_PATH'), 'scope-charter': (1, 'PROTECTED_PATH'),
    'done-green': (0, ''), 'done-crlf-card': (0, ''), 'done-card-15': (0, ''),
    'done-card-30': (0, ''), 'done-future-tags': (0, ''),
    'done-protected': (1, 'FAST_TRACK_SCOPE'), 'done-no-review': (1, 'FAST_TRACK_REVIEW'),
    'done-stale-review': (1, 'FAST_TRACK_REVIEW'), 'done-self-review': (1, 'FAST_TRACK_REVIEW'),
    'done-changes-requested': (1, 'FAST_TRACK_REVIEW'), 'done-dismissed': (1, 'FAST_TRACK_REVIEW'),
    'done-other-pr-review': (1, 'FAST_TRACK_REVIEW'), 'done-duplicate-review': (2, 'NOT_DETERMINED'),
    'done-reviews-truncated': (2, 'NOT_DETERMINED'), 'done-wrong-pr-head': (1, 'FAST_TRACK_PR'),
    'done-wrong-pr-base': (1, 'FAST_TRACK_PR'), 'done-foreign-repo': (1, 'FAST_TRACK_PR'),
    'done-unmerged': (1, 'FAST_TRACK_PR'), 'done-ambiguous-pr': (1, 'FAST_TRACK_PR'),
    'done-api-failure': (1, 'FAST_TRACK_PR'), 'done-api-malformed': (1, 'FAST_TRACK_PR'),
    'done-ci-red': (1, 'FAST_TRACK_CI'), 'done-ci-missing': (1, 'FAST_TRACK_CI'),
    'done-ci-foreign-head': (1, 'FAST_TRACK_CI'), 'done-not-on-main': (1, 'FAST_TRACK_PR'),
    'done-card-short': (1, 'FAST_TRACK_CARD'), 'done-card-long': (1, 'FAST_TRACK_CARD'),
    'done-missing-test': (1, 'FAST_TRACK_CARD'), 'done-unit-test': (1, 'FAST_TRACK_CARD'),
    'done-duplicate-field': (1, 'FAST_TRACK_CARD'), 'done-duplicate-class': (1, 'FAST_TRACK_CLASS'),
    'done-conflicting-class': (1, 'FAST_TRACK_CLASS'),
    'done-quoted-class': (1, ''), 'done-fenced-class': (1, ''), 'done-prose-class': (1, ''),
    'done-ordinary': (1, ''), 'done-risky': (1, ''), 'done-no-class': (1, ''),
    'done-dirty-card': (1, ''), 'done-existing-tag': (1, 'FAST_TRACK_TAG_EXISTS'),
    'done-fence-mixed': (1, ''), 'done-fence-short-close': (1, ''),
    'done-fence-text-close': (1, ''), 'done-fence-tilde-mixed': (1, ''),
    'done-fence-mixed-crlf': (1, ''), 'done-fence-unclosed-mixed': (1, ''),
    'done-fence-closed': (0, ''), 'done-fence-longer-close': (0, ''),
    'done-fence-indented-close': (0, ''), 'done-fence-single-unclosed': (1, ''),
    'done-fence-same-inside': (1, ''), 'done-fence-heading-boundary': (1, ''),
    'done-fence-bt-info': (1, ''), 'done-fence-u2028': (1, ''),
    'done-fence-fs': (1, ''), 'done-fence-lazy-quote': (1, ''),
    'done-fence-lazy-quote-crlf': (1, ''), 'done-fence-tilde-bt-info-inside': (1, ''),
    'done-fence-tilde-bt-info-closed': (0, ''), 'done-fence-quote-blank': (0, ''),
    'done-fence-quote-blank-crlf': (0, ''), 'done-fence-single': (0, ''),
    'done-fence-u2028-lf': (0, ''), 'done-fence-close-four': (1, ''),
    'done-fence-close-three': (0, ''),
    'scope-protected-env-literal': (1, 'PROTECTED_PATH'), 'scope-safe-env-literal': (0, ''),
    'done-protected-env-literal': (1, 'FAST_TRACK_SCOPE'), 'done-green-env-literal': (0, ''),
    'scope-protected-env-glob': (1, 'PROTECTED_PATH'), 'scope-safe-env-glob': (0, ''),
    'done-protected-env-glob': (1, 'FAST_TRACK_SCOPE'), 'done-green-env-glob': (0, ''),
    'scope-protected-env-noglob': (1, 'PROTECTED_PATH'), 'scope-safe-env-noglob': (0, ''),
    'done-protected-env-noglob': (1, 'FAST_TRACK_SCOPE'), 'done-green-env-noglob': (0, ''),
    'scope-protected-env-icase': (1, 'PROTECTED_PATH'), 'scope-safe-env-icase': (0, ''),
    'done-protected-env-icase': (1, 'FAST_TRACK_SCOPE'), 'done-green-env-icase': (0, ''),
    'done-empty-policy': (2, 'NOT_DETERMINED'), 'norms': (0, '')
}
CELLS.update(lifecycle.CELLS)
CELLS.update(test_requirement.CELLS)


def call(argv, cwd=None, env=None):
    return reviewer_259.adapter.waited_run(list(map(str, argv)), cwd=cwd, env=env)


def git(root, *args):
    # Мир и оракул не наследуют ENV субъекта, включая --compat.
    env = {k: v for k, v in os.environ.items() if not k.startswith('GIT_')}
    env.update(GIT_CONFIG_GLOBAL='/dev/null', GIT_CONFIG_SYSTEM='/dev/null')
    p = call(['git', '-C', root, *args], env=env)
    if p.returncode:
        raise RuntimeError('GIT_WORLD: ' + p.stderr.decode(errors='replace'))
    return p.stdout.decode().strip()


def put(root, path, text):
    file = root / path
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_text(text)
    return file


def commit(root, message):
    git(root, 'add', '-A')
    git(root, '-c', 'user.name=Fixture', '-c', 'user.email=fixture@local', 'commit', '-qm', message)
    return git(root, 'rev-parse', 'HEAD')


def card(case):
    lines = ['# Fast 777', 'КЛАСС РИСКА: быстрый', 'ЦЕЛЬ: visible integration result',
             'КОД: app/ui.js', 'ТЕСТ: integration node test/integration.cjs',
             'SCOPE: pending recheck', '', '## Предмет', 'Change a visible screen.',
             '## Проверка', 'Use real transport.', 'No fake response.',
             '## Наблюдение', 'Real outcome in CI.', 'Reviewer checks the same HEAD.',
             'No frozen evidence.', 'One PR.', 'One closure.']
    if case == 'done-quoted-class': lines[1] = '> ' + lines[1]
    if case == 'done-fenced-class': lines[1:2] = ['```text', lines[1], '```']
    if case == 'done-prose-class': lines[1] = 'Example: ' + lines[1]
    if case == 'done-no-class': lines[1] = 'No risk declaration.'
    if case == 'done-ordinary': lines[1] = 'КЛАСС РИСКА: обычный'
    if case == 'done-risky': lines[1] = 'КЛАСС РИСКА: рисковый'
    if case == 'done-duplicate-class': lines.insert(2, lines[1])
    if case == 'done-conflicting-class': lines.insert(2, 'КЛАСС РИСКА: рисковый')
    if case == 'done-missing-test': lines[4] = 'No test field.'
    if case == 'done-unit-test': lines[4] = 'ТЕСТ: unit node test/unit.cjs'
    if case == 'done-test-ordinary': lines[1] = 'КЛАСС РИСКА: обычный'
    if case == 'done-test-risky': lines[1] = 'КЛАСС РИСКА: рисковый'
    if case.startswith('done-test-registry'):
        lines[4] = 'ТЕСТ: integration ' + test_requirement.REGISTRY_COMMAND
    if case == 'done-duplicate-field': lines.insert(5, lines[4])
    if case == 'done-card-short': lines = lines[:14]
    if case == 'done-card-15': lines = lines[:15]
    if case in ('done-card-long', 'done-card-30'):
        lines += ['Additional observable detail.'] * ((31 if case.endswith('long') else 30) - len(lines))
    fences.apply(lines, case)
    return ('\r\n' if case == 'done-crlf-card' or case.endswith('-crlf') else '\n').join(lines) + '\n'


@reviewer_259.adapter.contextmanager
def world(case, attach_review=True):
    with reviewer_259.adapter.temporary_directory('fast258-') as outer:
        yield build_world(case, attach_review, outer)


def build_world(case, attach_review, outer):
    case = case.split('-env-', 1)[0]
    root = outer / 'repo'
    root.mkdir()
    git(root, 'init', '-q', '-b', 'main')
    git(root, 'config', 'commit.gpgsign', 'false')
    git(root, 'remote', 'add', 'origin', 'https://github.com/fixture/fast258.git')
    profile = {'schemaVersion': 1, 'repoId': 'Complior-mob', 'language': 'typescript',
               'projectLayer': {'version': '1', 'profilePath': '.harness/project-layer.json'},
               'workflowPaths': {x: '.harness/' + x for x in ('contracts', 'verdicts', 'registry', 'fixtures')},
               'commands': dict.fromkeys(('test', 'build', 'typecheck', 'lint'), 'true'),
               'git': {'canonicalRemote': 'https://github.com/fixture/fast258.git'},
               'ci': {'workflow': '.github/workflows/test.yml'},
               'protectedPaths': ['secure/**', 'private space/**', '-guard/**', '**/auth.js']}
    policies = {'scope-negation': ['!secure/**'], 'scope-absolute-pattern': ['/secure/**'],
                'scope-dotdot-pattern': ['secure/../app/**'], 'scope-cr-pattern': ['secure\r/**'],
                'scope-question-pattern': ['secure/?'], 'scope-invalid-glob': ['sec**ure/**'],
                'scope-duplicate-pattern': ['secure/**', 'secure/**'],
                'scope-empty-policy': [], 'done-empty-policy': [], 'scope-wrong-type': 'secure/**'}
    if case in policies: profile['protectedPaths'] = policies[case]
    if case == 'scope-missing-policy': profile.pop('protectedPaths')
    raw = json.dumps(profile)
    if case == 'scope-bad-json': raw += '{broken'
    if case == 'scope-two-json': raw += '{}'
    if case == 'scope-duplicate-key': raw = raw[:-1] + ',"protectedPaths":["app/**"]}'
    if case == 'scope-crlf': raw = json.dumps(profile, indent=2).replace('\n', '\r\n')
    put(root, 'harness.project.json', raw)
    if case == 'scope-profile-symlink':
        (root / 'harness.project.json').unlink()
        put(root, 'policy.json', raw)
        (root / 'harness.project.json').symlink_to('policy.json')
    put(root, '.harness/project-layer.json', json.dumps({'schemaVersion': 1, 'version': '1', 'projectId': 'toy', 'workspaceId': 'toy', 'defaults': {}}))
    put(root, 'STRUCTURE.md', '# Test structure\n')
    put(root, '.github/workflows/test.yml', 'name: test\non: push\njobs:\n  integration:\n    runs-on: ubuntu-latest\n    steps:\n      - run: node test/integration.cjs\n')
    put(root, CARD, card(case))
    for name in ('app/ui.js', 'secure/auth.js', 'private space/key.js', '-guard/key.js'):
        put(root, name, 'old\n')
    test_requirement.base_files(root, case, put)
    b = commit(root, 'base')
    if case == 'scope-head-policy-bad': put(root, 'harness.project.json', '{broken')
    if case == 'scope-no-profile': (root / 'harness.project.json').unlink()
    changed = 'app/ui.js'
    if case in ('scope-protected', 'scope-worktree-policy', 'done-protected'): changed = 'secure/auth.js'
    if case == 'scope-space': changed = 'private space/key.js'
    if case == 'scope-dash': changed = '-guard/key.js'
    if case == 'scope-case-sensitive': changed = 'Secure/key.js'
    if case == 'scope-glob-deep': changed = 'app/deep/auth.js'
    if case == 'scope-glob-zero': changed = 'auth.js'
    if case == 'scope-charter': changed = 'AGENTS.md'
    if case == 'scope-newline-path': changed = 'app/new\nline.js'
    if case == 'scope-delete':
        (root / 'secure/auth.js').unlink()
    elif case == 'scope-rename-out':
        (root / 'secure/auth.js').rename(root / 'app/moved.js')
    elif case == 'scope-rename-in':
        (root / 'app/ui.js').rename(root / 'secure/new.js')
    elif case in ('scope-protected-link', 'scope-safe-link'):
        changed = 'secure/link' if case == 'scope-protected-link' else 'app/link'
        (root / changed).symlink_to(outer / 'PRIVATE_SECRET_PATH')
    elif case == 'scope-policy-change':
        profile['protectedPaths'] = ['app/new/**']
        put(root, 'harness.project.json', json.dumps(profile))
    else:
        put(root, changed, 'new\n')
    test_requirement.head_files(root, case, put)
    h = commit(root, 'candidate')
    if case == 'scope-gitlink':
        git(root, 'update-index', '--add', '--cacheinfo', '160000,' + b + ',app/submodule')
        git(root, '-c', 'user.name=Fixture', '-c', 'user.email=fixture@local', 'commit', '-qm', 'gitlink')
        h = git(root, 'rev-parse', 'HEAD')
    git(root, 'update-ref', 'refs/remotes/origin/main', b if case == 'done-not-on-main' else h)
    if case == 'scope-empty-diff': b = h
    if case == 'scope-bad-base': b = 'no-such-base'
    if case == 'scope-bad-head': h = 'no-such-head'
    if case == 'scope-absolute-ref': b = '/PRIVATE_SECRET_PATH/unavailable'
    if case == 'scope-nonancestor': b, h = h, b
    if case == 'done-test-dirty-ci':
        put(root, '.github/workflows/test.yml', 'jobs:\n  integration:\n    steps:\n      - run: node test/integration.cjs\n')
    if case == 'done-test-dirty-file':
        put(root, test_requirement.TEST, 'uncommitted test change\n')
    if case == 'scope-worktree-policy': put(root, 'harness.project.json', '{"protectedPaths":["none/**"]}')
    if case == 'done-dirty-card': put(root, CARD, card(case) + 'uncommitted\n')
    if case == 'done-existing-tag':
        git(root, '-c', 'user.name=Fixture', '-c', 'user.email=fixture@local', 'tag', '-a', TAG, '-m', 'prior')
    if case == 'done-future-tags':
        git(root, 'tag', 'frozen/contracts/777/99')
        git(root, 'tag', 'frozen/contracts/999/99')
    pr = {'number': 42, 'merged': True, 'merged_at': '2026-12-14T01:00:00Z', 'user': {'login': 'author'},
          'head': {'sha': h, 'repo': {'full_name': 'fixture/fast258'}},
          'base': {'sha': b, 'ref': 'main', 'repo': {'full_name': 'fixture/fast258'}}}
    detail = json.loads(json.dumps(pr))
    pr.pop('merged')  # Real commits/H/pulls omits this detail-only field.
    if case == 'done-wrong-pr-head': detail['head']['sha'] = b
    if case == 'done-wrong-pr-base': detail['base']['sha'] = h
    if case == 'done-foreign-repo': detail['base']['repo']['full_name'] = 'other/repository'
    if case == 'done-unmerged': pr['merged_at'] = None
    pulls = [pr, dict(pr, number=43)] if case == 'done-ambiguous-pr' else [pr]
    reviews = [{'id': 5, 'state': 'APPROVED', 'commit_id': h, 'user': {'login': 'reviewer'}}]
    if case in ('done-no-review', 'done-other-pr-review'): reviews = []
    if case == 'done-stale-review': reviews[0]['commit_id'] = b
    if case == 'done-self-review': reviews[0]['user']['login'] = 'author'
    if case in ('done-changes-requested', 'done-dismissed'):
        reviews.append(dict(reviews[0], id=6, state='CHANGES_REQUESTED' if case.endswith('requested') else 'DISMISSED'))
    if case == 'done-duplicate-review': reviews += reviews
    if case == 'done-reviews-truncated': reviews = [dict(reviews[0], id=i) for i in range(100)]
    checks = {'total_count': 1, 'check_runs': [{'id': 7, 'name': 'integration', 'status': 'completed', 'conclusion': 'success', 'head_sha': h}]}
    execution = test_requirement.ci_evidence(case, h, b, checks)
    if case == 'done-ci-red':
        checks['check_runs'].append(dict(checks['check_runs'][0], id=8, name='other', conclusion='failure'))
        checks['total_count'] += 1
    if case == 'done-ci-foreign-head':
        checks['check_runs'].append(dict(checks['check_runs'][0], id=8, name='other', head_sha=b))
        checks['total_count'] += 1
    if case == 'done-ci-missing': checks = {'total_count': 0, 'check_runs': []}
    api_dir = outer / 'api'
    api_dir.mkdir()
    for file, data in [('pulls.json', pulls), ('pr.json', detail), ('reviews.json', reviews), ('checks.json', checks)]:
        put(api_dir, file, json.dumps(data))
    for file, data in execution.items():
        put(api_dir, file, json.dumps(data))
    if case == 'done-api-malformed': put(api_dir, 'pulls.json', json.dumps(pulls) + '{}')
    # curl transport lives OUTSIDE the subject repository; no expected rc stored here.
    shim = outer / 'bin'
    shim.mkdir()
    curl = put(shim, 'curl', '''#!/usr/bin/env python3
import json, os, pathlib, sys
args = sys.argv[1:]
url = next((x for x in args if x.startswith('https://api.github.com/')), '')
base = pathlib.Path(os.environ['FAST258_API'])
with (base / 'calls.jsonl').open('a') as f: f.write(json.dumps(url) + '\\n')
if os.environ.get('FAST258_API_FAILURE') == '1': sys.exit(22)
if '/check-runs' in url: file = 'checks.json'
elif '/actions/runs/19/jobs' in url: file = 'jobs.json'
elif '/actions/runs?' in url: file = 'runs.json'
elif '/reviews' in url: file = 'reviews.json' if '/pulls/42/' in url else 'other.json'
elif '/commits/' in url and '/pulls' in url: file = 'pulls.json'
elif '/pulls/42' in url: file = 'pr.json'
else: sys.exit(22)
raw = (base / file).read_bytes() if (base / file).exists() else b'[]'
if '-o' in args: pathlib.Path(args[args.index('-o') + 1]).write_bytes(raw)
else: sys.stdout.buffer.write(raw)
''')
    curl.chmod(0o755)
    put(api_dir, 'other.json', json.dumps([{'id': 9, 'state': 'APPROVED', 'commit_id': h, 'user': {'login': 'reviewer'}}]))
    env = {k: v for k, v in os.environ.items() if not k.startswith(('GIT_', 'GH_', 'GITHUB_', 'FAST258_'))}
    env.update(PATH=str(shim) + ':' + os.environ['PATH'], HOME=str(outer / 'home'),
               TMPDIR=str(outer / 'scratch'), FAST258_API=str(api_dir), PYTHONDONTWRITEBYTECODE='1',
               GIT_CONFIG_GLOBAL='/dev/null', GIT_CONFIG_SYSTEM='/dev/null', GIT_OPTIONAL_LOCKS='0')
    (outer / 'home').mkdir()
    (outer / 'scratch').mkdir()
    if case == 'done-api-failure': env['FAST258_API_FAILURE'] = '1'
    protected = changed if CELLS[case][1] == 'PROTECTED_PATH' else None
    if case in ('scope-delete', 'scope-rename-out'): protected = 'secure/auth.js'
    if case == 'scope-rename-in': protected = 'secure/new.js'
    if case == 'scope-policy-change': protected = 'harness.project.json'
    w = dict(root=root, outer=outer, base=b, head=h, env=env, protected=protected, api=api_dir)
    if attach_review and case.startswith('done-'):
        try:
            # Скрытый fence-класс не должен маскировать мутанта отсутствием review.
            # Честный класс остаётся на полном пути; ordinary/risky review не получают.
            attach_review = (model.card_class(card(case)) or case == 'done-quoted-class'
                             or case.startswith('done-fence-'))
        except model.Refusal:
            attach_review = False
    return reviewer_259.attach(w, case, git) if attach_review else w


def snapshot(root, all_git=False):
    return {str(p.relative_to(root)): ('link', os.readlink(p)) if p.is_symlink() else ('file', hashlib.sha256(p.read_bytes()).hexdigest())
            for p in root.rglob('*') if (p.is_symlink() or p.is_file())
            and (all_git or '.git' not in p.relative_to(root).parts)}


def evaluate(case, repo=None, mutation=''):
    if mutation.startswith('review-'):
        repo = fences.mutant(ROOT, mutation.split('/', 1)[0].removeprefix('review-'))
        mutation = ''
    if mutation.startswith('fence-boolean-') or mutation == 'scope-stderr':
        repo = fences.mutant(ROOT, 'stderr' if mutation == 'scope-stderr' else 'boolean')
        mutation = ''
    if case in lifecycle.CELLS:
        return lifecycle.evaluate(case, repo, mutation)
    if case in ('route-five-steps', 'reviewer-real-test'):
        return test_requirement.norm_case(case, repo, mutation, ROOT)
    if case == 'norms':
        norms = json.loads((HERE / 'norms.json').read_text())
        tree = repo or ROOT
        missing = [key for key, value in norms.items()
                   if (reviewer_259.migrated_norm(value) if repo is not None else value)
                   not in (tree / key.split(' §', 1)[0]).read_text()]
        if repo is None:
            missing = [key for key, value in norms.items()
                       if value not in (ROOT / 'contracts/258-fast-track.md').read_text()]
        return not missing, 'NORMS_MISSING' if missing else '', {'rc': int(bool(missing)), 'stdout': '', 'stderr': ''}
    with world(case) as w:
        return evaluate_world(case, w, repo, mutation)


def evaluate_world(case, w, repo, mutation):
    root, env = w['root'], w['env']
    expected_rc, reason = CELLS[case]
    scope_case = case.startswith('scope-')
    env.update(fences.subject_env(case))
    before = snapshot(root, all_git=scope_case)
    index = (root / '.git/index').read_bytes()
    refs_before = git(root, 'show-ref')
    expected_path = 'secure/auth.js' if case.startswith('done-protected-env-') else w['protected']
    if '-fence-' in case:
        # Independent fixture model consumes the input before the subject runs.
        modeled_rc = 0 if model.card_class(card(case)) else 1
        if modeled_rc != expected_rc:
            raise RuntimeError('FENCE_ORACLE: ' + case)
    # A closed output alphabet, fixed before execution: not a blacklist of leaks.
    scope_output = {0: {'FAST_TRACK_SCOPE 0\n'},
                    1: {'PROTECTED_PATH: ' + json.dumps(expected_path, ensure_ascii=False) + '\n'},
                    2: {'NOT_DETERMINED: ' + place + '\n' for place in (
                        'refs.base', 'refs.head', 'profile.base', 'profile.head',
                        'protectedPaths', 'diff', 'git',
                        json.dumps('app/link'), json.dumps('app/submodule'))}}
    if mutation: env['FAST258_MUTATION'] = mutation
    if repo is None:
        command = ['python3', '-B', HERE / 'model.py', 'scope' if scope_case else 'done', '--repo', root]
        command += ['--base', w['base'], '--head', w['head']] if scope_case else ['--card', CARD]
    elif scope_case:
        subject = repo / 'scripts/check_fast_track_scope.sh'
        if not subject.is_file():
            return False, 'SUBJECT_MISSING', None
        command = ['bash', subject, '--repo', root, '--base', w['base'], '--head', w['head']]
    else:
        command = ['bash', repo / 'scripts/done_contract.sh', CARD, 'fixture closure', root]
    p = call(command, cwd=root, env=env)
    output = (p.stdout + p.stderr).decode(errors='replace')
    failures = []
    if p.returncode != expected_rc: failures.append('RC')
    if reason and reason not in output: failures.append('REASON')
    if scope_case and output not in scope_output[expected_rc]:
        failures.append('SCOPE_OUTPUT')
    if any(x in output for x in ('Traceback (most recent call last)', 'SyntaxError', 'command not found')):
        failures.append('TOOL_FAILURE')
    if expected_path:
        path_line = 'PROTECTED_PATH: ' + json.dumps(expected_path, ensure_ascii=False)
        if not any(line in (path_line, 'FAST_TRACK_SCOPE ' + path_line, 'done: FAST_TRACK_SCOPE ' + path_line) for line in output.splitlines()):
            failures.append('NAMED_PATH')
    if str(w['outer']) in output or 'PRIVATE_SECRET_PATH' in output:
        failures.append('PRIVATE_OUTPUT')
    if snapshot(root, all_git=scope_case) != before: failures.append('SIDE_EFFECT')
    if (root / '.git/index').read_bytes() != index: failures.append('INDEX')
    if not scope_case:
        tag = call(['git', '-C', root, 'rev-parse', '--verify', 'refs/tags/' + TAG])
        if expected_rc == 0:
            if tag.returncode or git(root, 'rev-parse', TAG + '^{commit}') != w['head'] or git(root, 'cat-file', '-t', 'refs/tags/' + TAG) != 'tag':
                failures.append('TAG_EFFECT')
            calls = [json.loads(x) for x in (w['api'] / 'calls.jsonl').read_text().splitlines()] if (w['api'] / 'calls.jsonl').exists() else []
            if not any('/pulls/42/reviews' in x for x in calls): failures.append('REVIEW_NOT_QUERIED')
            if not any('/commits/' + w['head'] + '/check-runs' in x for x in calls): failures.append('CI_NOT_QUERIED')
        elif case != 'done-existing-tag' and tag.returncode == 0:
            failures.append('TAG_BEFORE_DENIAL')
        if git(root, 'rev-parse', 'HEAD') != w['head']: failures.append('HEAD_CHANGED')
        refs_after = git(root, 'show-ref')
        if expected_rc != 0 and refs_after != refs_before: failures.append('REFS_CHANGED')
    return not failures, ','.join(failures), {'rc': p.returncode, 'stdout': p.stdout.decode(errors='replace'), 'stderr': p.stderr.decode(errors='replace')}


def syntax():
    for path in HERE.glob('*.py'):
        ast.parse(path.read_text(), filename=str(path))
    import jsonschema
    schema = json.loads((HERE / 'fast_track.schema.json').read_text())
    jsonschema.Draft202012Validator.check_schema(schema)
    for path in sorted(HERE.glob('*.sh')):
        p = call(['bash', ROOT / 'scripts/validate_std.sh', 'bash', path])
        sys.stdout.buffer.write(p.stdout)
        sys.stderr.buffer.write(p.stderr)
        if p.returncode:
            return p.returncode
    return 0


def compatibility(repo):
    # Compare immutable fixtures, not a reconstruction of historical done facts.
    family_ids = {str(n) for n in range(250, 257)}
    # Name discovery is based on the historical tree, avoiding guessed family paths.
    names = git(repo, 'ls-tree', '-r', '--name-only', COMPAT_BASE, '--', 'fixtures').splitlines()
    selected = [n for n in names if len(n.split('/')) > 3 and n.split('/')[1] == 'workshop_project'
                and n.split('/')[2].rsplit('_', 1)[-1] in family_ids]
    covered = {n.split('/')[2].rsplit('_', 1)[-1] for n in selected}
    if covered != {'250', '251', '252', '254', '255', '256'}:
        raise RuntimeError('EMPTY_COMPAT_SAMPLE ' + repr(covered))
    for name in selected:
        expected = call(['git', '-C', repo, 'show', COMPAT_BASE + ':' + name]).stdout
        if not (repo / name).is_file() or (repo / name).read_bytes() != expected:
            print('COMPAT_CHANGED', name)
            return 1
    print('COMPAT_FILES', len(selected))
    for scope in ('done_contract', 'check_charter', 'check_contract_frozen', 'check_zones'):
        p = call(['bash', repo / 'scripts/verify_antiplacebo.sh', '--scope', scope], cwd=repo)
        sys.stdout.buffer.write(p.stdout)
        sys.stderr.buffer.write(p.stderr)
        if p.returncode: return p.returncode
    return 0


def run_stabs(selected, controls):
    # Только честный результат повторной клетки общий; мутант и его сосед
    # каждый раз исполняются в свежем Git-мире, без общего TMPDIR/репозитория.
    def honest(case):
        if case not in controls:
            controls[case] = evaluate(case)[0]
        return controls[case]
    failures = 0
    for name in selected:
        red, neighbor = LINKS[name]
        honest_red = honest(red)
        honest_neighbor = honest(neighbor)
        caught, why, result = evaluate(red, mutation=name)
        mutated_neighbor = evaluate(neighbor, mutation=name)[0]
        named = (not caught and result is not None and 'TOOL_FAILURE' not in why
                 and (result['rc'] != CELLS[red][0] or why in ('REASON', 'LEDGER_EFFECT', 'SCOPE_OUTPUT')))
        ok = honest_red and honest_neighbor and mutated_neighbor and named
        print('STAB', name, 'NAMED_RED', named, 'HONEST_NEIGHBOR', honest_neighbor and mutated_neighbor,
              'CONTROL', honest_red, 'REASON', why, flush=True)
        failures += not ok
    print('ZHIVYH', failures)
    return int(bool(failures))


def main():
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--repo', type=Path)
    group.add_argument('--model', action='store_true')
    group.add_argument('--stabs', action='store_true')
    group.add_argument('--catalog', action='store_true')
    group.add_argument('--sintaksis', action='store_true')
    parser.add_argument('--compat', action='store_true')
    parser.add_argument('--case', choices=CELLS)
    parser.add_argument('--shard', help='Детерминированная часть i/n каталога')
    parser.add_argument('--with-stabs', action='store_true', help='Модель и мутации с общими честными контролями')
    parser.add_argument('--jobs', type=int, choices=(1, 2), default=1)
    parser.add_argument('--i9', action='store_true', help='Select the launch-door delta only')
    args = parser.parse_args()
    if args.shard and (args.case or args.i9 or not (args.model or args.stabs)):
        parser.error('--shard требует --model или --stabs без --case/--i9')
    if args.with_stabs and (not args.model or args.case or args.i9 or args.compat):
        parser.error('--with-stabs требует --model без --case/--i9/--compat')
    if args.jobs == 2:
        if not args.shard:
            parser.error('--jobs 2 требует --shard')
        return reviewer_259.run_workers(Path(__file__).resolve(), sys.argv[1:])
    if args.catalog:
        print(json.dumps({'cells': CELLS, 'stabs': LINKS}, ensure_ascii=False, indent=2))
        print('CELLS', len(CELLS), 'STABS', len(LINKS))
        return 0 if CELLS and LINKS else 1
    if args.sintaksis: return syntax()
    if args.compat: return compatibility(args.repo.resolve())
    if args.stabs:
        return run_stabs(reviewer_259.select_shard(LINKS, args.shard), {})
    failed = 0
    controls = {}
    selected = [args.case] if args.case else (lifecycle.CELLS if args.i9 else reviewer_259.select_shard(CELLS, args.shard))
    for name in selected:
        ok, why, result = evaluate(name, args.repo.resolve() if args.repo else None)
        controls[name] = ok
        print('CELL', name, 'GREEN' if ok else 'RED', why, 'SUBJECT_RC', result['rc'] if result else '-')
        if not ok and result:
            print(result['stdout'] + result['stderr'])
        failed += not ok
    print('CELLS', len(selected), 'FAILURES', failed)
    stabs_failed = run_stabs([name for name, (red, _) in LINKS.items() if red in selected], controls) if args.with_stabs else 0
    return int(bool(failed or stabs_failed))


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (RuntimeError, OSError, ValueError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        sys.exit(2)
