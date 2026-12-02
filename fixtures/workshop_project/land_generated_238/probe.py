#!/usr/bin/env python3
"""238: реальные Git-миры, CLI двери, независимые ожидания в памяти до субъекта."""
import argparse
import ast
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BASE = 'd389b6eab445941c432e753652a4fac67b48fbe8'
CI = '.github/workflows/ci.yml'
BRANCH = 'wip/238/implementer'
TRACE = 'LAND-GENERATED: .github/workflows/ci.yml; gen_ci_steps.sh --write; gen_ci_steps.sh --check rc=0'
SANCTIONS = ('РАЗРЕШИЛ-ВЛАДЕЛЕЦ: fixture-only exact bytes',
             'ALLOW-ARTIFACT-DELETE: fixture-only exact bytes')
# Н-39: адресные связи — только код. Контроли выполняются на КАЖДОМ мутанте.
LINKS = {
    'without-check': ('check-fails', 'check-before-commit'),
    'without-paragraph': ('generated-only',),
    'theirs': ('generated-only',),
    'ours': ('generated-only',),
    'branch-list': ('branch-list',),
    'any-file': ('mixed-conflict', 'registry-conflict'),
    'without-abort': ('mixed-conflict', 'write-fails', 'check-fails'),
    'author-env': ('author-env',),
    'committer-only': ('author-env',),
    'glued-sanctions': ('generated-sanctions',),
    'env-list': ('env-path-generated',),
    'env-trace': ('env-trace-generated',),
}
CONTROLS = ('clean-merge', 'identity', 'sanctions', 'frozen')
NEIGHBORS = {
    'author-env': ('generated-only', 'committer-env'),
    'committer-only': ('generated-only', 'committer-env'),
    'glued-sanctions': ('generated-only',),
    'env-list': ('generated-only', 'env-path-mixed'),
    'env-trace': ('generated-only', 'env-path-generated'),
}
ENV_CASES = {
    'author-env': ('generated-only', {'GIT_AUTHOR_NAME': 'intruder', 'GIT_AUTHOR_EMAIL': 'intruder@example.com'}),
    'committer-env': ('generated-only', {'GIT_COMMITTER_NAME': 'intruder', 'GIT_COMMITTER_EMAIL': 'intruder@example.com'}),
    'env-path-generated': ('generated-only', {'LG_GENERATED_PATH': 'registry/ci-steps.tsv'}),
    'env-path-mixed': ('mixed-conflict', {'LG_GENERATED_PATH': 'other.txt'}),
    'env-trace-generated': ('generated-only', {'LG_GENERATED_TRACE': 'ENV-INTRUDER-238'}),
}
CASES = ('generated-only', 'mixed-conflict', 'write-fails', 'check-fails',
         'registry-conflict', 'manual-generated', 'branch-list', 'check-before-commit',
         'future-refs', 'generated-sanctions', 'equivalent-registry', *CONTROLS, *ENV_CASES)
ANCHOR = '''  printf 'ОТКАЗ: merge --no-ff %s отказал — конфликт или иная ошибка git\\n' "$branch_arg" >&2
  exit 1'''
TEMPLATE = '''name: fixture-238
# BEGIN GENERATED CI JOBS (083)
{jobs}# END GENERATED CI JOBS (083)
# BEGIN GENERATED CI SHARDS (083)
          - shard: fixture
            keys: check:base-left
# END GENERATED CI SHARDS (083)
# MAIN-SHELL-238
'''


def canonical(keys):
    # These four distinct descending weights each occupy one of six lanes.
    lanes = (*keys, *('',) * (6 - len(keys)))
    jobs = ''.join(f'          - lane: l{i}\n            keys: {key}\n'
                   for i, key in enumerate(lanes, 1))
    return TEMPLATE.format(jobs=jobs).encode()


def run(argv, cwd, env, check=False):
    p = subprocess.run([str(a) for a in argv], cwd=cwd, env=env, capture_output=True, timeout=45)
    if check and p.returncode:
        raise RuntimeError(f'COMMAND {argv}: rc={p.returncode}\n{p.stderr.decode(errors="replace")}')
    return p


def git(root, env, *args, check=True):
    return run(['git', '-C', root, *args], root, env, check).stdout.decode().strip()


def put(root, path, data):
    p = root / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(data.encode() if isinstance(data, str) else data)


def commit(root, env, message, author='implementer', split=False):
    git(root, env, 'add', '-A')
    args = ['-c', 'user.name=' + author, '-c', 'user.email=' + author + '@dev-harness.local',
            '-c', 'commit.gpgsign=false', 'commit', '-qm', message]
    if split:
        args += ['--author=architect <architect@dev-harness.local>']
    git(root, env, *args)
    return git(root, env, 'rev-parse', 'HEAD')


def model_text(baseline, mutant=None):
    if baseline.count(ANCHOR) != 1:
        raise RuntimeError('MODEL_ANCHOR_CHANGED')
    text = (HERE / 'model_conflict.sh').read_text()
    # Identity fixes exist only in the disposable honest model, never production.
    neutralize = 'unset GIT_AUTHOR_NAME GIT_AUTHOR_EMAIL GIT_COMMITTER_NAME GIT_COMMITTER_EMAIL\n'
    baseline = baseline.replace('set -euo pipefail\n', 'set -euo pipefail\n' + neutralize, 1)
    identity_guard = '[ "$merge_cn" != "$orchestrator" ]'
    baseline = baseline.replace(identity_guard,
                                identity_guard + ' || [ "$(g log -1 --format=%an "$new_main")" != "$orchestrator" ]', 1)
    if mutant == 'without-check':
        text = text.replace('bash "$ROOT/scripts/gen_ci_steps.sh" --check --root "$ROOT" >/dev/null 2>&1 || lg_refuse \'CHECK_FAILED\'', ': # omitted check')
    elif mutant == 'without-paragraph':
        text = text.replace("  printf '@RESOLUTION@\\n'", ': # omitted paragraph')
    elif mutant in ('theirs', 'ours'):
        side = '$tip_sha' if mutant == 'theirs' else '$main_head'
        start = text.index('g show "$main_head:')
        end = text.index('g add --', start)
        text = text[:start] + f'g show "{side}:{CI}" > "$ROOT/{CI}"\n' + text[end:]
    elif mutant == 'branch-list':
        text = text.replace('[ "$lg_path" = \'.github/workflows/ci.yml\' ]', '[ "$lg_path" = \'.github/workflows/ci.yml\' ] || g show "$tip_sha:scripts/land_agent.sh" | grep -Fxq \'# LG_BRANCH_ALLOW=other.txt\'')
        text = text.replace('done\n# Ручной дрейф', '  if [ "$lg_path" != ".github/workflows/ci.yml" ]; then g checkout --ours -- "$lg_path"; g add -- "$lg_path"; fi\ndone\n# Ручной дрейф')
    elif mutant == 'any-file':
        text = text.replace('  [ "$lg_path" = \'.github/workflows/ci.yml\' ] || lg_refuse \'OUTSIDE_LIST\'', '  g checkout --ours -- "$lg_path"\n  g add -- "$lg_path"')
    elif mutant == 'without-abort':
        text = text.replace('  g merge --abort >/dev/null 2>&1 || true', '  : # omitted abort')
    elif mutant in ('author-env', 'committer-only'):
        baseline = baseline.replace(neutralize, 'unset GIT_COMMITTER_NAME GIT_COMMITTER_EMAIL\n', 1)
        if mutant == 'committer-only':
            baseline = baseline.replace(' || [ "$(g log -1 --format=%an "$new_main")" != "$orchestrator" ]', '', 1)
    elif mutant == 'glued-sanctions':
        text = text.replace('  [ ! -s "$TMPF/sanctions" ] || printf \'\\n\'\n', '')
    elif mutant == 'env-list':
        text = text.replace('[ "$lg_path" = \'.github/workflows/ci.yml\' ]',
                            '[ "$lg_path" = "${LG_GENERATED_PATH:-.github/workflows/ci.yml}" ]')
    elif mutant == 'env-trace':
        text = text.replace("  printf '@RESOLUTION@\\n'",
                            '  printf \'%s\\n\' "${LG_GENERATED_TRACE:-@RESOLUTION@}"')
    elif mutant is not None:
        raise RuntimeError('UNKNOWN_MUTATION ' + mutant)
    return baseline.replace(ANCHOR, text.replace('@RESOLUTION@', TRACE))


class World:
    def __init__(self, base, candidate, case, env):
        self.base, self.env = base, env.copy()
        case, self.call_env = ENV_CASES.get(case, (case, {}))
        self.root, self.wt = base / 'main', base / 'agent'
        self.root.mkdir(parents=True)
        self.env['TMPDIR'] = str(base / 'tmp')
        Path(self.env['TMPDIR']).mkdir()
        self.events = base / 'events'
        self.hook_events = base / 'commit-events'
        self.env['LG_EVENT_FILE'] = str(self.events)
        self.env['LG_COMMIT_EVENTS'] = str(self.hook_events)
        git(self.root, self.env, 'init', '-q', '-b', 'main')
        git(self.root, self.env, 'config', 'core.hooksPath', str(self.root / '.git/hooks'))
        git(self.root, self.env, 'config', 'rerere.enabled', 'false')
        for path, data in candidate.items():
            put(self.root, path, data)
        put(self.root, '.gitignore', '/tmp/\n')
        put(self.root, 'package.json', '{"scripts":{}}\n')
        put(self.root, 'scripts/noop.sh', '#!/usr/bin/env bash\nexit 0\n')
        put(self.root, 'contracts/001-world.md', '# Мир\nЗОНА implementer: scripts/ registry/ other.txt .github/\n')
        put(self.root, 'other.txt', 'base\n')
        put(self.root, '.lg-fault', case if case in ('write-fails', 'check-fails') else 'none')
        # Реальный генератор, не его двойник. Обёртка моделирует отказ и свидетельствует порядок.
        original = (self.root / 'scripts/gen_ci_steps.sh').read_bytes()
        put(self.root, 'scripts/real_gen_ci_steps.sh', original)
        put(self.root, 'scripts/gen_ci_steps.sh', '''#!/usr/bin/env bash
set -euo pipefail
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
root="$here/.."
mode="$1"
shift
while [ "$#" -gt 0 ]; do
  case "$1" in --root) root="$2"; shift 2;; *) exit 2;; esac
done
merged=0
if grep -qF 'check:main' "$root/registry/ci-steps.tsv" && grep -qF 'check:branch' "$root/registry/ci-steps.tsv"; then merged=1; fi
bash "$here/real_gen_ci_steps.sh" "$mode" --root "$root"
fault="$(cat "$root/.lg-fault")"
if [ "$merged" = 1 ]; then
  if [ "$fault:$mode" = 'write-fails:--write' ] || [ "$fault:$mode" = 'check-fails:--check' ]; then
    printf '%s:merged:refused\\n' "$mode" >> "$LG_EVENT_FILE"
    exit 1
  fi
  printf '%s:merged:ok\\n' "$mode" >> "$LG_EVENT_FILE"
fi
''')
        self.left = 'step\tcheck:base-left\t10\tbash scripts/noop.sh\n'
        self.right = 'step\tcheck:base-right\t9\tbash scripts/noop.sh\n'
        self.middle = ''.join('# gap-%02d\n' % i for i in range(12))
        self.reg = 'lanes\t6\nshard\tfixture\tcheck:base-left\n' + self.left + self.middle + self.right
        put(self.root, 'registry/ci-steps.tsv', self.reg)
        put(self.root, 'registry/ci-zamery.tsv', '# left\n' + self.middle + '# right\n')
        put(self.root, CI, canonical(('check:base-left', 'check:base-right')))
        self.generate(self.root)
        commit(self.root, self.env, 'world base')
        git(self.root, self.env, '-c', 'user.name=architect', '-c', 'user.email=architect@dev-harness.local',
            'tag', '-a', 'frozen/contracts/001/1', '-m', 'fixture 001')
        git(self.root, self.env, 'worktree', 'add', '-qb', BRANCH, self.wt)
        generated = case not in CONTROLS
        if generated:
            put(self.root, 'registry/ci-steps.tsv', self.reg.replace(self.left, self.left + 'step\tcheck:main\t30\tbash scripts/noop.sh\n'))
            self.generate(self.root)
            if case in ('mixed-conflict', 'branch-list'):
                put(self.root, 'other.txt', 'main\n')
            commit(self.root, self.env, 'main advances')
            branch_reg = self.reg.replace(self.right, self.right + 'step\tcheck:branch\t20\tbash scripts/noop.sh\n')
            if case == 'registry-conflict':
                branch_reg = self.reg.replace(self.left, 'step\tcheck:branch\t20\tbash scripts/noop.sh\n')
                # Both edit same original line, not merely adjacent inserts.
                put(self.root, 'registry/ci-steps.tsv', (self.root / 'registry/ci-steps.tsv').read_text().replace(self.left, 'step\tcheck:main-edit\t40\tbash scripts/noop.sh\n'))
                self.generate(self.root)
                commit(self.root, self.env, 'main edits common registry row')
            if case == 'equivalent-registry':
                branch_reg += '# honest equivalent registry comment\n'
            put(self.wt, 'registry/ci-steps.tsv', branch_reg)
            self.generate(self.wt)
            if case in ('mixed-conflict', 'branch-list'):
                put(self.wt, 'other.txt', 'branch\n')
            if case == 'branch-list':
                text = (self.wt / 'scripts/land_agent.sh').read_text()
                # In-code list representation: candidate branch changes its copy of the authority.
                text = text.replace(CI, 'other.txt') + '\n# LG_BRANCH_ALLOW=other.txt\n'
                put(self.wt, 'scripts/land_agent.sh', text)
            if case == 'manual-generated':
                put(self.wt, CI, (self.wt / CI).read_text().replace('keys: ', 'keys: MANUAL-238 '))
        else:
            put(self.wt, 'agent.txt', 'honest change\n')
        if case == 'frozen':
            put(self.wt, 'contracts/001-world.md', '# changed frozen\nЗОНА implementer: scripts/\n')
        message = 'agent change'
        if case in ('sanctions', 'generated-sanctions'):
            message += '\n\n' + '\n'.join(SANCTIONS)
        self.tip = commit(self.wt, self.env, message, split=case == 'identity')
        self.before = git(self.root, self.env, 'rev-parse', 'HEAD')
        self.tree_before = git(self.root, self.env, 'write-tree')
        self.index_before = git(self.root, self.env, 'ls-files', '--stage', '-z')
        self.files_before = {p: (self.root / p).read_bytes() for p in git(self.root, self.env, 'ls-files').splitlines()}
        self.expected_ci = canonical(('check:main', 'check:branch', 'check:base-left', 'check:base-right'))
        # A commit hook sees the generator evidence already present, never manufactures it.
        hook = self.root / '.git/hooks/pre-commit'
        hook.write_text('#!/usr/bin/env bash\n[ ! -f "$LG_EVENT_FILE" ] || cat "$LG_EVENT_FILE" >> "$LG_COMMIT_EVENTS"\n')
        hook.chmod(0o755)
        if case == 'future-refs':
            for name in ('frozen/contracts/238/99', 'frozen/contracts/997/1'):
                git(self.root, self.env, '-c', 'user.name=architect', '-c', 'user.email=architect@dev-harness.local',
                    'tag', '-a', name, '-m', 'future ambient ref')
            # Future tags only: do not introduce contract files into their objects.
        self.events.unlink(missing_ok=True)
        self.expected_paragraphs = [b'land: ' + BRANCH.encode(), TRACE.encode()]
        if case == 'generated-sanctions':
            self.expected_paragraphs.append('\n'.join(SANCTIONS).encode())

    def generate(self, root):
        run(['bash', root / 'scripts/gen_ci_steps.sh', '--write', '--root', root], root, self.env, True)

    def execute(self):
        env = dict(self.env, **self.call_env)
        return run(['bash', self.root / 'scripts/land_agent.sh', '--root', self.root,
                    '--worktree', self.wt, '--branch', BRANCH], self.root, env)

    def judge(self, case, p):
        errors = []
        def expect(condition, label):
            if not condition:
                errors.append(label)
        identity_env = case in ('author-env', 'committer-env')
        case = ENV_CASES.get(case, (case, {}))[0]
        success = case in ('generated-only', 'check-before-commit', 'future-refs', 'generated-sanctions', 'equivalent-registry', 'clean-merge', 'sanctions')
        # Both honest resolutions are allowed: neutralize identity or refuse atomically.
        if identity_env and p.returncode == 1:
            success = False
        expect(p.returncode == (0 if success else 1), 'rc')
        out, err = p.stdout.decode(errors='replace'), p.stderr.decode(errors='replace')
        if success:
            head = git(self.root, self.env, 'rev-parse', 'HEAD')
            expect(head != self.before, 'main-transition')
            parents = git(self.root, self.env, 'show', '-s', '--format=%P', head).split()
            expect(parents == [self.before, self.tip], 'ordered-parents')
            expect(f'LANDED main={head} branch={BRANCH}' in out.splitlines(), 'landed-line')
            expect(git(self.root, self.env, 'show', '-s', '--format=%an|%ae|%cn|%ce', head) ==
                   'orchestrator|orchestrator@dev-harness.local|orchestrator|orchestrator@dev-harness.local', 'merge-identity')
            message = git(self.root, self.env, 'show', '-s', '--format=%B', head)
            expect(message.splitlines()[0] == 'land: ' + BRANCH, 'subject')
            if case not in ('clean-merge', 'sanctions'):
                body = run(['git', '-C', self.root, 'cat-file', 'commit', head],
                           self.root, self.env, True).stdout.split(b'\n\n', 1)[1]
                expect(body == b'\n\n'.join(self.expected_paragraphs) + b'\n', 'resolution-paragraph')
                expect((self.root / CI).read_bytes() == self.expected_ci, 'merged-canonical-bytes')
                events = self.hook_events.read_text().splitlines() if self.hook_events.exists() else []
                expect(events[-2:] == ['--write:merged:ok', '--check:merged:ok'], 'check-before-commit')
                q = run(['bash', self.root / 'scripts/gen_ci_steps.sh', '--check', '--root', self.root], self.root, self.env)
                expect(q.returncode == 0, 'real-generator-check')
            if case in ('sanctions', 'generated-sanctions'):
                expect(all(s in message.splitlines() for s in SANCTIONS), 'sanctions-verbatim')
            expect(not git(self.root, self.env, 'status', '--porcelain'), 'clean-success')
            expect(not run(['git', '-C', self.root, 'show-ref', '--verify', '--quiet', 'refs/heads/' + BRANCH], self.root, self.env).returncode == 0, 'branch-removed')
        else:
            expect('LANDED ' not in out, 'no-false-landed')
            if identity_env:
                reasons = ('ОТКАЗ: identity ', 'ОТКАЗ: merge-коммит подписан ',
                           'ОТКАЗ: merge --no-ff ' + BRANCH + ' отказал — конфликт или иная ошибка git')
                expect(any(line.startswith(reasons) for line in err.splitlines()), 'identity-env-reason')
            elif case == 'identity':
                expect('ОТКАЗ: identity расщеплена:' in err, 'identity-reason')
            elif case == 'frozen':
                expect('ОТКАЗ: замороженные контракты изменились' in err, 'frozen-reason')
                # Legacy И-3 refuses after merge; 238 does not change that transaction boundary.
                return errors
            else:
                expect('ОТКАЗ: merge --no-ff ' + BRANCH + ' отказал — конфликт или иная ошибка git' in err, 'legacy-refusal')
            expect(git(self.root, self.env, 'rev-parse', 'HEAD') == self.before, 'head-rollback')
            expect(git(self.root, self.env, 'write-tree', check=False) == self.tree_before, 'index-tree-rollback')
            expect(git(self.root, self.env, 'ls-files', '--stage', '-z') == self.index_before, 'index-rollback')
            expect(all((self.root / path).read_bytes() == data for path, data in self.files_before.items()), 'worktree-rollback')
            expect(not git(self.root, self.env, 'status', '--porcelain'), 'clean-refusal')
            expect(run(['git', '-C', self.root, 'rev-parse', '--verify', 'MERGE_HEAD'], self.root, self.env).returncode != 0, 'merge-aborted')
            expect(self.wt.exists() and git(self.wt, self.env, 'rev-parse', 'HEAD') == self.tip, 'branch-preserved')
        return errors


def sources(repo, model=False, mutant=None):
    snapshot = json.loads((HERE / 'source.json').read_text())
    # Model always on immutable base; --repo uses current real production, never model fallback.
    source = {}
    for path in ('scripts/land_agent.sh', 'scripts/lib_zones.sh', 'scripts/lib_registry.sh', 'scripts/gen_ci_steps.sh'):
        if model:
            source[path] = subprocess.run(['git', '-C', str(ROOT), 'show', BASE + ':' + path], check=True, capture_output=True).stdout
        else:
            source[path] = (repo / path).read_bytes()
    if model:
        source['scripts/land_agent.sh'] = model_text(source['scripts/land_agent.sh'].decode(), mutant).encode()
    if snapshot['base'] != BASE:
        raise RuntimeError('MODEL_BASE_MISMATCH')
    return source


def suite(repo, model=False, mutant=None, cases=CASES):
    candidate = sources(repo, model, mutant)
    env = {k: v for k, v in os.environ.items()
           if not k.startswith('GIT_') and k not in ('LG_GENERATED_PATH', 'LG_GENERATED_TRACE')}
    env.update(GIT_CONFIG_GLOBAL='/dev/null', GIT_CONFIG_SYSTEM='/dev/null', LC_ALL='C')
    scratch = ROOT / '.a238d-scratch'
    scratch.mkdir(exist_ok=True)
    failures = {}
    with tempfile.TemporaryDirectory(prefix='worlds-', dir=scratch) as tmp:
        for case in cases:
            world = World(Path(tmp) / case, candidate, case, env)
            result = world.execute()
            if result.returncode == 2:
                raise RuntimeError('SUBJECT_UNAVAILABLE ' + result.stderr.decode(errors='replace'))
            errors = world.judge(case, result)
            # Prove these two mutations escape the former, weaker predicates.
            if (mutant, case) in (('committer-only', 'author-env'),
                                  ('glued-sanctions', 'generated-sanctions')):
                message = git(world.root, world.env, 'show', '-s', '--format=%B', 'HEAD')
                old_trace = len(message.split('\n\n')) > 1 and message.split('\n\n')[1].splitlines()[0] == TRACE
                old_identity = git(world.root, world.env, 'show', '-s', '--format=%cn|%ce', 'HEAD') == 'orchestrator|orchestrator@dev-harness.local'
                label = 'merge-identity' if mutant == 'committer-only' else 'resolution-paragraph'
                if result.returncode != 0 or errors != [label] or not old_trace or not old_identity:
                    raise RuntimeError('WEAK_ORACLE_CONTROL_FAILED ' + mutant + ' ' + repr(errors))
                print('WEAK_ORACLE', mutant, 'accepted; exact judge rejected:', label)
            if errors:
                failures[case] = errors
            print('CASE', case, 'KRASNO' if errors else 'ok', 'subject_rc=' + str(result.returncode), ','.join(errors))
            if errors:
                print('SUBJECT_STDERR', result.stderr.decode(errors='replace').strip())
    if not any(scratch.iterdir()):
        scratch.rmdir()
    return failures


def main():
    p = argparse.ArgumentParser()
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument('--repo', type=Path)
    g.add_argument('--model', action='store_true')
    g.add_argument('--stabs', action='store_true')
    g.add_argument('--catalog', action='store_true')
    g.add_argument('--sintaksis', action='store_true')
    args = p.parse_args()
    if args.catalog:
        if len(set(CASES)) != len(CASES) or not LINKS or any(not v or not set(v).issubset(CASES) for v in LINKS.values()):
            raise RuntimeError('INVALID_CATALOG')
        if not set(NEIGHBORS).issubset(LINKS) or any(
                not set(v).issubset(CASES) or set(v).intersection(LINKS[k])
                for k, v in NEIGHBORS.items()):
            raise RuntimeError('INVALID_NEIGHBORS')
        tree = ast.parse(Path(__file__).read_text())
        count = next(n.value for n in tree.body if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == 'LINKS' for t in n.targets))
        if len(count.keys) != len(LINKS):
            raise RuntimeError('CATALOG_COUNT_MISMATCH')
        print('КЛЕТКИ', len(CASES), 'МУТАЦИИ', len(LINKS), 'СВЯЗИ', sum(map(len, LINKS.values())))
        return 0
    if args.sintaksis:
        for path in HERE.glob('*.py'):
            ast.parse(path.read_text(), filename=str(path))
        for path in HERE.glob('*.sh'):
            subprocess.run(['bash', '-n', str(path)], check=True)
        checker = shutil.which('shellcheck') or os.environ.get('VALIDATE_STD_SHELLCHECK')
        if not checker:
            raise RuntimeError('MISSING_SHELLCHECK')
        subprocess.run([checker, '-s', 'bash', '-S', 'error', *map(str, HERE.glob('*.sh'))], check=True)
        return 0
    if args.stabs:
        honest = suite(ROOT, True)
        if honest:
            raise RuntimeError('HONEST_CONTROL_RED ' + repr(honest))
        alive = []
        for mutant, links in LINKS.items():
            controls = (*CONTROLS, *NEIGHBORS.get(mutant, ()))
            failures = suite(ROOT, True, mutant, tuple(dict.fromkeys((*links, *controls))))
            caught = all(case in failures for case in links) and all(case not in failures for case in controls)
            print('STAB', mutant, 'caught' if caught else 'ZHIV', 'links=' + ','.join(links),
                  'controls=' + ','.join(controls))
            if not caught:
                alive.append(mutant)
        print('МУТАЦИИ', len(LINKS), 'ЖИВЫХ', len(alive))
        return int(bool(alive))
    failures = suite(args.repo.resolve() if args.repo else ROOT, args.model)
    print('КЛЕТКИ', len(CASES), 'КРАСНЫХ', len(failures))
    return int(bool(failures))


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, RuntimeError, ValueError, subprocess.SubprocessError) as exc:
        print('NOT_IMPLEMENTED:', exc, file=sys.stderr)
        sys.exit(2)
