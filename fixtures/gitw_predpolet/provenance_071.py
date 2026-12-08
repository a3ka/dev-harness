#!/usr/bin/env python3
"""071 v3: actual Git push overlap, isolated provenance and scoped mutations.

The model changes only the worktree decision in the pinned preflight. Every
other preflight operation remains real. Bindings live in MUTANTS, not prose.
"""
import argparse
import json
import hashlib
import os
from pathlib import Path
import re
import shutil
import secrets
import subprocess
import sys
import tempfile

BASE = '9189f2a0d04434f0b490ca1bc2bf7eff2f547e0c'
HERE = Path(__file__).resolve()
ROOT = HERE.parents[2]
PREFIX = 'gitw ПРЕДПОЛЁТ-ОТКАЗ: '
try:
    from jsonschema import Draft202012Validator
except ImportError:
    print('NOT_IMPLEMENTED: jsonschema', file=sys.stderr)
    sys.exit(2)
SCHEMA = json.loads(HERE.with_suffix('.schema.json').read_text())


def valid(kind, value):
    return Draft202012Validator({'$ref': '#/$defs/' + kind, '$defs': SCHEMA['$defs']}).is_valid(value)
ROLES = ('critic', 'adversary', 'reviewer', 'arbiter')
KEYS = ('check:nabludenia', 'check:ci-parity', 'check:ceilings', 'check:ids')
# Each mutant is applied to exactly this distinguishing input and its green
# neighbour; the violation must survive while the neighbour still succeeds.
MUTANTS = {
    'directory-name': 'unrecorded-runtime',
    'runtime-marker': 'forged-marker',
    'all-detached': 'arbitrary-detached',
    'without-object': 'wrong-object',
    'without-common-dir': 'foreign-common-dir',
    'branch-template': 'branch-unrecorded',
    'branch-ascii-only': 'branch-plus-live',
    'without-git-branch-check': 'branch-invalid-git',
    'without-registration': 'registration-replaced',
    'nonce-unchecked': 'registration-nonce-mismatch',
    'runtime-root-nonce': 'registration-root-marker',
    'skip-rest-tags': 'runtime-tag-red',
    'skip-rest-done': 'runtime-done-red',
    'skip-rest-land': 'runtime-land-red',
    'skip-rest-code': 'runtime-code-red',
    'skip-rest-npm': 'runtime-npm-red',
    'state-substring': 'state-substring-outside',
    'state-any-branch': 'state-detached',
    'state-no-canonical': 'state-symlink-outside',
    'state-without-common-dir': 'state-foreign-common-dir',
}


def run(argv, cwd=None, env=None, check=True):
    if env is None:
        env = dict(os.environ)
        for key in ('GIT_AUTHOR_NAME', 'GIT_AUTHOR_EMAIL', 'GIT_COMMITTER_NAME', 'GIT_COMMITTER_EMAIL'):
            env.pop(key, None)
    p = subprocess.run([str(x) for x in argv], cwd=cwd, env=env,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if check and p.returncode:
        raise RuntimeError(f'{argv}: rc={p.returncode}\n{p.stdout}{p.stderr}')
    return p


def git(repo, *args):
    return run(['git', '-C', repo, *args]).stdout.strip()


def common(repo):
    return Path(git(repo, 'rev-parse', '--path-format=absolute', '--git-common-dir')).resolve()


def safe_branch(branch):
    # pre_judge's tr consumes bytes, including every byte of UTF-8 names.
    return re.sub(rb'[^A-Za-z0-9._-]', b'_', branch.encode()).decode('ascii')


def registration_file(path):
    admin = Path(git(path, 'rev-parse', '--absolute-git-dir')).resolve()
    expected = common(path) / 'worktrees'
    if admin.parent != expected or admin.is_symlink():
        raise ValueError('not a linked registration')
    return admin / 'runtime-prepare-071.nonce'


def append(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('a') as f:
        f.write(json.dumps(value, separators=(',', ':')) + '\n')


def records(state):
    path = state / 'uchet.jsonl'
    if path.is_symlink():
        return []
    try:
        values = [json.loads(line) for line in path.read_text().splitlines()]
        return values if all(isinstance(value, dict) for value in values) else []
    except (OSError, ValueError):
        return []


def inside(path, root):
    return path == root or root in path.parents


def start_token(pid):
    # /proc stat comm may contain spaces and parentheses: split after final ')'.
    return Path(f'/proc/{pid}/stat').read_text().rsplit(')', 1)[1].split()[19]


def provenance(repo, path, branch, defect=''):
    """Model of the new lane only; old wip lane stays in pinned shell code."""
    path = Path(path).resolve()
    expected_common = common(repo)
    try:
        actual_common = common(path)
        if actual_common != expected_common and defect != 'without-common-dir':
            return False
        if Path(git(path, 'rev-parse', '--show-toplevel')).resolve() != path:
            return False
        head = git(path, 'rev-parse', 'HEAD')
        if defect == 'all-detached' and branch == 'detached':
            return True
        if defect == 'directory-name' and '/runtime/' in str(path):
            return True
        if defect == 'runtime-marker' and (path / '.judge-runtime.json').is_file():
            return True
        if defect == 'branch-template' and re.fullmatch(r'wip_[0-9]{3}_.+', path.name):
            return True
        # runtime: state path is a locator, not evidence. Exact external record
        # and Git identity below must authenticate the candidate.
        if len(path.parents) >= 3 and path.parents[1].name == 'runtime':
            state = path.parents[2]
            if inside(state, Path(repo).resolve()) or inside(state, path):
                return False
            matching = [r for r in records(state)
                        if r.get('t') == 'RUNTIME_PREPARE_071' and r.get('worktree') == str(path)]
            if not matching:
                return False
            fact = matching[-1]
            if not valid('prepare', fact):
                return False
            n = fact.get('subjectId', '')
            b = fact.get('branch', '')
            if defect == 'branch-ascii-only' and not re.fullmatch(r'wip/[0-9]{3}/[A-Za-z0-9._-]+', b):
                return False
            if (defect != 'without-git-branch-check'
                    and run(['git', 'check-ref-format', 'refs/heads/' + b], check=False).returncode):
                return False
            if (b.split('/')[1] != n
                    or path.parent.name != n
                    or path.name != safe_branch(b)
                    or branch != 'detached'):
                return False
            if fact.get('repoCommonDir') != str(expected_common):
                return False
            if defect != 'without-registration':
                nonce_file = (path / '.runtime-prepare-071.nonce' if defect == 'runtime-root-nonce'
                              else registration_file(path))
                if nonce_file.is_symlink():
                    return False
                nonce = nonce_file.read_text()
                if not re.fullmatch(r'[0-9a-f]{64}\n', nonce):
                    return False
                if defect != 'nonce-unchecked' and nonce != fact['registrationNonce'] + '\n':
                    return False
            return defect == 'without-object' or fact.get('object') == head
        # omp owner is outside the guest tree, bound to live process incarnation
        # AND a trusted judge START. Neither pathname nor id alone suffices.
        text = str(path)
        m = re.fullmatch(r'(.+)/zones/[^/]+/\.omp/profiles/[^/]+/wt/[^/]+/m', text)
        if not m:
            return False
        state = Path(m[1]) / 'zamok'
        if inside(state, Path(repo).resolve()) or inside(state, path):
            return False
        owner_path = path.parent / '.omp-isolation-owner.json'
        if owner_path.is_symlink():
            return False
        owner = json.loads(owner_path.read_text())
        if not valid('owner', owner):
            return False
        if str(owner.get('startToken')) != start_token(owner['pid']):
            return False
        b = git(path, 'symbolic-ref', '--short', 'HEAD')
        bm = re.fullmatch(r'wip/([0-9]{3})/(critic|adversary|reviewer|arbiter)', b)
        if not bm:
            return False
        repo_id = git(repo, 'remote', 'get-url', 'origin').rsplit('/', 1)[-1].removesuffix('.git')
        facts = [r for r in records(state) if valid('start', r)
                 and r.get('repoId') == repo_id and r.get('holder') == owner['id']
                 and r.get('subjectId') == bm[1] and r.get('rol') == bm[2]]
        if not facts:
            return False
        f = facts[-1]
        # START repoId is not a common-dir. The real candidate Git backlink is
        # mandatory regardless of trusted source spelling and owner marker.
        return defect == 'without-object' or f.get('object') == head
    except (RuntimeError, OSError, ValueError, KeyError, IndexError, TypeError):
        return False


def agent_base(env):
    """Use the production selector, including its failure with no HOME."""
    p = run(['bash', '-uc', 'source "$1"; agent_state_base', '_',
             ROOT / 'scripts/lib_agent_state.sh'], env=env, check=False)
    if p.returncode or not p.stdout or not Path(p.stdout).is_absolute():
        return None
    return Path(p.stdout).resolve()


def root_hash(repo):
    # spawn_agent hashes canonical ROOT, without a trailing newline.
    return hashlib.sha256(os.fsencode(Path(repo).resolve())).hexdigest()[:8]


def state_worktree(repo, path, branch, defect):
    selected = agent_base(os.environ)
    lexical = Path(path)
    if defect == 'state-substring' and 'dev-harness-agent-state' in path:
        return True
    if selected is None:
        return False
    root = selected / 'dev-harness-worktrees' / root_hash(repo)
    candidate = lexical if defect == 'state-no-canonical' else lexical.resolve()
    if candidate.parent != root:
        return False
    if defect == 'state-any-branch':
        return True
    match = re.fullmatch(r'refs/heads/wip/([0-9]{3})/([^/]+)', branch)
    if not match or candidate.name != f'wip-{match[1]}-{match[2]}':
        return False
    try:
        return (Path(git(candidate, 'rev-parse', '--show-toplevel')).resolve() == candidate.resolve()
                and (defect == 'state-without-common-dir' or common(candidate) == common(repo)))
    except (RuntimeError, OSError):
        return False


def judge_worktrees(repo, defect=''):
    entries = git(repo, 'worktree', 'list', '--porcelain').split('\n\n')
    wtroot = str(Path(os.environ.get('TMPDIR', '/tmp')) / 'dev-harness-worktrees')
    for i, block in enumerate(entries):
        fields = dict(line.split(' ', 1) if ' ' in line else (line, '')
                      for line in block.splitlines())
        if not fields or i == 0:
            continue
        path = fields.get('worktree', '')
        branch = fields.get('branch', 'detached')
        old = re.fullmatch(re.escape(wtroot) + r'/[0-9a-f]{8}/.+', path)
        if old and re.fullmatch(r'refs/heads/wip/[0-9]{3}/.+', branch):
            continue
        if state_worktree(repo, path, branch, defect):
            continue
        if not provenance(repo, path, branch, defect):
            print(PREFIX + f'посторонний worktree: {path} (ветка {branch})', file=sys.stderr)
            return 1
    return 0


class World:
    def __init__(self, base, mode, defect=''):
        self.base, self.mode, self.defect = base, mode, defect
        self.repo, self.origin = base / 'repo', base / 'origin'
        self.tmp = base / 'tmp'
        self.tmp.mkdir(parents=True)
        self.env = {**os.environ, 'TMPDIR': str(self.tmp),
                    'GIT_CONFIG_GLOBAL': '/dev/null', 'GIT_CONFIG_SYSTEM': '/dev/null'}
        for k in ('GIT_DIR', 'GIT_WORK_TREE', 'GIT_INDEX_FILE', 'GIT_OBJECT_DIRECTORY',
                  'GIT_ALTERNATE_OBJECT_DIRECTORIES', 'GIT_AUTHOR_NAME', 'GIT_AUTHOR_EMAIL',
                  'GIT_COMMITTER_NAME', 'GIT_COMMITTER_EMAIL'):
            self.env.pop(k, None)
        self.env.pop('HARNESS_AGENT_STATE_HOME', None)
        self.env.pop('XDG_STATE_HOME', None)
        self.env['HOME'] = str(base / 'home')
        Path(self.env['HOME']).mkdir()
        git(base, 'init', '-q', '--bare', self.origin)
        git(base, 'init', '-q', '-b', 'main', self.repo)
        git(self.repo, 'config', 'user.name', 'architect')
        git(self.repo, 'config', 'user.email', 'architect@dev-harness.local')
        (self.repo / 'package.json').write_text(json.dumps({'scripts': {
            k: 'node -e "process.exit(0)"' for k in KEYS}}))
        # Real classifier: own Git history + explicit own accounting grammar.
        (self.repo / 'registry').mkdir()
        (self.repo / 'registry/ci-steps.tsv').write_text('uchet\tHANDOFF.md\n')
        (self.repo / 'scripts').mkdir()
        shutil.copy2(ROOT / 'scripts/ci_klass.sh', self.repo / 'scripts/ci_klass.sh')
        self.commit('base')
        git(self.repo, 'remote', 'add', 'origin', self.origin)
        git(self.repo, '-c', 'core.hooksPath=/dev/null', 'push', '-q', 'origin', 'main')
        (self.repo / 'HANDOFF.md').write_text('accounting publication\n')
        self.commit('accounting')
        self.object = git(self.repo, 'rev-parse', 'HEAD')
        self.tools = base / 'tools'
        self.tools.mkdir()
        shutil.copy2(ROOT / 'scripts/gitw', self.tools / 'gitw')
        shutil.copy2(ROOT / 'scripts/ci_klass.sh', self.tools / 'ci_klass.sh')
        shutil.copy2(ROOT / 'scripts/lib_agent_state.sh', self.tools / 'lib_agent_state.sh')
        if mode == 'model':
            body = git(ROOT, 'show', BASE + ':scripts/gitw_preflight_071.sh')
            begin = body.index('first=1\nwt_path=""')
            end = body.index('\n# ── чек (2):', begin)
            quoted = __import__('shlex').quote(str(HERE))
            replacement = (f'python3 {quoted} --judge-wts "$PWD" --defect {defect or "honest"} || exit $?\n')
            body = body[:begin] + replacement + body[end:]
            if defect.startswith('skip-rest-'):
                anchor = '\n# ── чек (2):'
                body = body.replace(anchor, '\nexit 0\n' + anchor, 1)
            (self.tools / 'gitw_preflight_071.sh').write_text(body)
            (self.tools / 'gitw_preflight_071.sh').chmod(0o755)
        else:
            shutil.copy2(ROOT / 'scripts/gitw_preflight_071.sh', self.tools / 'gitw_preflight_071.sh')
            # Future implementation may put its new lane in sibling modules.
            for f in (ROOT / 'scripts').glob('*071*'):
                if f.is_file() and f.name != 'gitw_preflight_071.sh':
                    shutil.copy2(f, self.tools / f.name)
        self.env['GIT_EXCHANGE_GUARD_CANONICAL'] = str(self.origin)
        self.children = []
        self.wts = []

    def commit(self, msg):
        git(self.repo, 'add', '-A')
        git(self.repo, '-c', 'core.hooksPath=/dev/null', '-c', 'commit.gpgsign=false', 'commit', '-qm', msg)

    def runtime(self, subject='071', recorded=True, author='architect'):
        branch = f'wip/{subject}/{author}'
        git(self.repo, 'branch', branch, self.object)
        path = self.base / 'state/runtime' / subject / safe_branch(branch)
        if recorded:
            git(self.repo, '-c', 'core.hooksPath=/dev/null', 'push', '-q', 'origin', branch)
            (self.base / 'state').mkdir(exist_ok=True)
            if not getattr(self, 'snapshot_taken', False):
                run(['bash', ROOT / 'scripts/check_no_leak.sh', '--snapshot', self.repo], env=self.env)
                self.snapshot_taken = True
            prepared = run(['bash', ROOT / 'scripts/pre_judge.sh', 'prepare',
                            '--repo', self.repo, '--branch', branch,
                            '--sostojanie', self.base / 'state', '--timeout', '0'], env=self.env)
            if f'OBJECT={self.object}' not in prepared.stdout.splitlines():
                raise RuntimeError('prepare did not return canonical OBJECT')
            if self.mode == 'model':
                nonce = secrets.token_hex(32)
                registration_file(path).write_text(nonce + '\n')
                append(self.base / 'state/uchet.jsonl', {
                    't': 'RUNTIME_PREPARE_071', 'repoCommonDir': str(common(self.repo)),
                    'subjectId': subject, 'branch': branch, 'object': self.object,
                    'worktree': str(path), 'registrationNonce': nonce})
            if self.defect == 'runtime-root-nonce':
                # This mutant uses the wrong trust boundary even on its green neighbour.
                fact = records(self.base / 'state')[-1]
                (path / '.runtime-prepare-071.nonce').write_text(fact['registrationNonce'] + '\n')
            child = subprocess.Popen([sys.executable, '-c', 'import sys; print(\"READY\", flush=True); sys.stdin.read()'],
                                     cwd=path, stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
            self.children.append(child)
            if child.stdout.readline().strip() != 'READY':
                raise RuntimeError('runtime observer did not start')
        else:
            git(self.repo, '-c', 'core.hooksPath=/dev/null', 'worktree', 'add', '-q', '--detach', path, self.object)
        self.wts.append(path)
        return path

    def isolated(self, recorded=True):
        path = self.base / 'session/zones/dev/.omp/profiles/dev/wt/random/m'
        git(self.repo, '-c', 'core.hooksPath=/dev/null', 'worktree', 'add', '-q', '-b', 'wip/072/critic', path, self.object)
        self.wts.append(path)
        owner = {'pid': os.getpid(), 'id': 'Judge-' + self.base.name,
                 'startToken': start_token(os.getpid())}
        (path.parent / '.omp-isolation-owner.json').write_text(json.dumps(owner))
        if recorded:
            append(self.base / 'session/zamok/uchet.jsonl', {
                't': 'START', 'repoId': 'origin', 'subjectId': '072', 'holder': owner['id'],
                'klass': 'sudja', 'rol': 'critic', 'object': self.object, 'isolated': True})
        return path

    def agent(self, case):
        """Real linked registration; only negative cases corrupt its backlink."""
        self.env['HARNESS_AGENT_STATE_HOME'] = str(self.base / 'dev-harness-agent-state')
        self.env['XDG_STATE_HOME'] = str(self.base / 'ignored-xdg')
        if case in ('state-xdg-live', 'state-home-live'):
            self.env.pop('HARNESS_AGENT_STATE_HOME')
            self.env['XDG_STATE_HOME'] = str(self.base / 'xdg')
        if case == 'state-home-live':
            self.env.pop('XDG_STATE_HOME')
        selected = agent_base(self.env)
        if selected is None:
            raise RuntimeError('fixture state selector failed')
        root = selected / 'dev-harness-worktrees' / root_hash(self.repo)
        author = 'architect-' + secrets.token_hex(3)
        branch = f'wip/071/{author}'
        path = root / f'wip-071-{author}'
        if case == 'state-substring-outside':
            path = self.base / 'not-the-dev-harness-agent-state' / path.name
        elif case == 'state-outside':
            path = self.base / 'outside' / path.name
        elif case == 'state-foreign-hash':
            path = root.parent / ('0' * 8 if root.name != '0' * 8 else '1' * 8) / path.name
        actual_branch = {
            'state-main': 'main', 'state-klon-main': 'klon-main',
            'state-no-author': 'wip/071', 'state-other-number': f'wip/072/{author}',
            'state-other-author': f'wip/071/{author}-other',
        }.get(case, branch)
        if case == 'state-main':
            git(self.repo, 'checkout', '-qb', 'source-main')
        if case == 'state-detached':
            args = ['--detach']
        elif case == 'state-main':
            args = [path, 'main']
        else:
            args = ['-b', actual_branch]
        if case == 'state-main':
            git(self.repo, 'worktree', 'add', '-q', *args)
        else:
            git(self.repo, 'worktree', 'add', '-q', *args, path, self.object)
        self.wts.append(path)
        reported = path
        if case in ('state-symlink-outside', 'state-dotdot-outside'):
            outside = self.base / 'escaped' / path.name
            outside.parent.mkdir()
            git(self.repo, 'worktree', 'move', path, outside)
            admin = Path(git(outside, 'rev-parse', '--absolute-git-dir'))
            if case == 'state-symlink-outside':
                path.symlink_to(outside, target_is_directory=True)
            else:
                # Lexical prefix matches the base, canonical target does not.
                reported = Path(str(root) + '/../../../escaped/' + path.name)
            (admin / 'gitdir').write_text(str(reported) + '/.git\n')
            self.wts[-1] = outside
        elif case == 'state-foreign-common-dir':
            foreign = self.base / 'foreign'
            git(self.base, 'clone', '-q', '--shared', self.repo, foreign)
            shutil.rmtree(path)
            git(foreign, 'worktree', 'add', '-q', '-b', branch, path, 'HEAD')
        elif case == 'state-not-worktree':
            (path / '.git').unlink()
            self.wts.remove(path)
        elif case in ('state-missing-home', 'state-relative-base'):
            if case == 'state-missing-home':
                for key in ('HARNESS_AGENT_STATE_HOME', 'XDG_STATE_HOME', 'HOME'):
                    self.env.pop(key, None)
            else:
                self.env['HARNESS_AGENT_STATE_HOME'] = 'relative-state'
        if case == 'state-base-alias-live':
            alias = self.base / 'state-alias'
            alias.symlink_to(selected, target_is_directory=True)
            self.env['HARNESS_AGENT_STATE_HOME'] = str(alias)
        return reported, ('detached' if case == 'state-detached' else 'refs/heads/' + actual_branch)

    def push(self):
        before = git(self.origin, 'rev-parse', 'main')
        heads = [(p, git(p, 'rev-parse', 'HEAD')) for p in self.wts]
        p = run(['bash', self.tools / 'gitw', 'push', 'origin', 'main'], cwd=self.repo,
                env=self.env, check=False)
        after = git(self.origin, 'rev-parse', 'main')
        # In-memory observations collected before subject. Never re-read ledger
        # or manifests to reconstruct the expected state after invocation.
        untouched = all(path.is_dir() and git(path, 'rev-parse', 'HEAD') == oid
                        for path, oid in heads)
        untouched = untouched and all(child.poll() is None for child in self.children)
        return p, before, after, untouched


def _exercise(world, name):
    expected = 0
    reason = ''
    if name.startswith('state-'):
        path, branch = world.agent(name)
        if name not in STATE_GREEN:
            expected = 1
            reason = f'посторонний worktree: {path} (ветка {branch})'
    elif name == 'runtime-live':
        world.runtime()
    elif name in ('branch-plus-live', 'branch-unicode-live', 'branch-punctuation-live',
                  'branch-unrecorded', 'branch-invalid-git', 'branch-outside-prepare'):
        author = {'branch-unicode-live': 'автор+λ',
                  'branch-punctuation-live': "architect@proof=1,semi;quote'"} .get(name, 'architect+proof')
        path = world.runtime(author=author, recorded=name != 'branch-unrecorded')
        if name == 'branch-unrecorded':
            expected, reason = 1, 'посторонний worktree:'
        elif name in ('branch-invalid-git', 'branch-outside-prepare'):
            # '?' and '+' have the same safe spelling: path matching cannot
            # accidentally stand in for Git's ref validator in this case.
            if world.mode == 'model':
                fact = records(world.base / 'state')[-1]
                fact['branch'] = ('wip/071/architect?proof' if name == 'branch-invalid-git'
                                  else 'wip/071/architect+proof/extra')
                append(world.base / 'state/uchet.jsonl', fact)
            expected, reason = 1, 'посторонний worktree:'
            if world.mode != 'model':
                # A nonconformant producer input must fail before success.
                branch = ('wip/071/architect?proof' if name == 'branch-invalid-git'
                          else 'wip/071/architect+proof/extra')
                rejected = run(['bash', ROOT / 'scripts/pre_judge.sh', 'prepare',
                                '--repo', world.repo, '--branch', branch,
                                '--sostojanie', world.base / 'state', '--timeout', '0'],
                               env=world.env, check=False)
                return (rejected.returncode == 1 and
                        any(line.startswith('ОТКАЗ: ') for line in rejected.stderr.splitlines())), rejected.stderr
    elif name in ('registration-replaced', 'registration-nonce-mismatch', 'registration-root-marker'):
        path = world.runtime()
        if name == 'registration-nonce-mismatch':
            registration_file(path).write_text('0' * 64 + '\n')
        else:
            saved = (registration_file(path).read_text()
                     if registration_file(path).exists() else '0' * 64 + '\n')
            for child in world.children:
                child.stdin.close()
                child.wait(timeout=5)
                child.stdout.close()
            world.children.clear()
            git(world.repo, 'worktree', 'remove', '--force', path)
            git(world.repo, 'worktree', 'add', '-q', '--detach', path, world.object)
            if name == 'registration-root-marker':
                (path / '.runtime-prepare-071.nonce').write_text(saved)
        expected, reason = 1, 'посторонний worktree:'
    elif name == 'isolated-live':
        world.isolated()
    elif name == 'independent-live':
        world.runtime('071')
        world.runtime('073')
        world.isolated()
    elif name == 'prepare-leak-red':
        path = world.runtime()
        (world.repo / '.ignored-leak').write_text('must stay visible')
        p = run(['bash', ROOT / 'scripts/pre_judge.sh', 'prepare',
                 '--repo', world.repo, '--branch', 'wip/071/architect',
                 '--sostojanie', world.base / 'state', '--timeout', '0'],
                env=world.env, check=False)
        return (p.returncode == 1 and 'ОТКАЗ: CHECK_NO_LEAK_KRASEN' in p.stderr.splitlines()
                and path.is_dir()), p.stderr
    elif name in ('unrecorded-runtime', 'forged-marker', 'wrong-object', 'foreign-common-dir'):
        path = world.runtime(recorded=name not in ('unrecorded-runtime', 'forged-marker'))
        if name == 'forged-marker':
            (path / '.judge-runtime.json').write_text(json.dumps({'object': world.object}))
        elif name == 'wrong-object':
            git(path, '-c', 'core.hooksPath=/dev/null', 'checkout', '-q', '--detach', 'HEAD^')
        elif name == 'foreign-common-dir':
            # Realistic stale registration: leave caller's entry pointing to a
            # directory replaced by a worktree of a different real Git repo.
            foreign = world.base / 'foreign'
            nonce = (registration_file(path).read_text()
                     if registration_file(path).exists() else None)
            git(world.base, '-c', 'core.hooksPath=/dev/null', 'clone', '-q', '--shared', world.repo, foreign)
            shutil.rmtree(path)
            git(foreign, '-c', 'core.hooksPath=/dev/null', 'worktree', 'add', '-q', '--detach', path, 'HEAD')
            if nonce is not None:
                # Isolate the common-dir predicate from the new nonce check.
                registration_file(path).write_text(nonce)
        expected, reason = 1, 'посторонний worktree:'
    elif name in ('arbitrary-detached', 'orphan-check', 'wip-outside-root'):
        path = (world.tmp / 'dev-harness-worktrees/1234abcd' if name == 'orphan-check'
                else world.base / 'unknown')
        args = ['--detach'] if name != 'wip-outside-root' else ['-b', 'wip/071/stray']
        git(world.repo, '-c', 'core.hooksPath=/dev/null', 'worktree', 'add', '-q', *args, path, world.object)
        world.wts.append(path)
        expected, reason = 1, 'посторонний worktree:'
    elif name == 'isolated-no-start':
        world.isolated(recorded=False)
        expected, reason = 1, 'посторонний worktree:'
    elif name == 'isolated-dead-owner':
        path = world.isolated()
        ownerfile = path.parent / '.omp-isolation-owner.json'
        owner = json.loads(ownerfile.read_text())
        owner['startToken'] = '0'
        ownerfile.write_text(json.dumps(owner))
        expected, reason = 1, 'посторонний worktree:'
    elif name.startswith('runtime-'):
        world.runtime()
        expected = 1
        if name in ('runtime-tag-red', 'runtime-done-red'):
            namespace = 'done' if name == 'runtime-done-red' else 'frozen'
            git(world.repo, 'tag', namespace + '/contracts/071/999')
            reason = 'локальный тег не на origin:'
        elif name == 'runtime-land-red':
            git(world.repo, 'checkout', '-qb', 'wip/074/architect')
            (world.repo / 'delta').write_text('land\n')
            world.commit('code')
            git(world.repo, 'checkout', '-q', 'main')
            git(world.repo, '-c', 'core.hooksPath=/dev/null', 'merge', '--no-ff', '-qm',
                'land: wip/074/architect', 'wip/074/architect')
            world.env['GITW_PREFLIGHT_071_API'] = 'http://127.0.0.1:1/repos/test/repo'
            reason = 'PR-CI не сверяем:'
        elif name == 'runtime-code-red':
            (world.repo / 'code').write_text('new code\n')
            world.commit('code')
            world.env['GITW_PREFLIGHT_071_API'] = 'http://127.0.0.1:1/repos/test/repo'
            reason = 'код в main'
        elif name == 'runtime-npm-red':
            # Red target already in published base: accounting-only send has
            # identical H, so real vorota is green and real npm must reject.
            package = json.loads((world.repo / 'package.json').read_text())
            package['scripts']['check:ids'] = 'node -e "process.exit(1)"'
            (world.repo / 'package.json').write_text(json.dumps(package))
            world.commit('red base')
            git(world.repo, '-c', 'core.hooksPath=/dev/null', 'push', '-q', 'origin', 'main')
            (world.repo / 'HANDOFF.md').write_text('another accounting update\n')
            world.commit('accounting after red base')
            reason = 'чек красный: check:ids'
        else:
            raise RuntimeError(name)
    elif name != 'clean':
        raise RuntimeError(name)
    p, before, after, untouched = world.push()
    if expected == 0:
        good = (p.returncode == 0 and before != after
                and after == git(world.repo, 'rev-parse', 'main') and untouched)
    else:
        good = (p.returncode == 1 and before == after and untouched
                and any(line.startswith(PREFIX + reason) for line in p.stderr.splitlines()))
    return good, f'rc={p.returncode} receiver_advanced={before != after} live={untouched}\n{p.stderr}'


def exercise(world, name):
    try:
        return _exercise(world, name)
    finally:
        for child in world.children:
            child.stdin.close()
            child.wait(timeout=5)
            child.stdout.close()


CASES = ('clean', 'runtime-live', 'isolated-live', 'independent-live',
         'unrecorded-runtime', 'forged-marker', 'arbitrary-detached', 'wrong-object',
         'foreign-common-dir', 'orphan-check', 'wip-outside-root', 'isolated-no-start',
         'isolated-dead-owner', 'runtime-tag-red', 'runtime-done-red', 'runtime-land-red',
         'runtime-code-red', 'runtime-npm-red', 'prepare-leak-red',
         'branch-plus-live', 'branch-unicode-live', 'branch-punctuation-live',
         'branch-unrecorded', 'branch-invalid-git', 'branch-outside-prepare',
         'registration-replaced', 'registration-nonce-mismatch', 'registration-root-marker')

STATE_GREEN = ('state-override-live', 'state-xdg-live', 'state-home-live', 'state-base-alias-live')
STATE_CASES = STATE_GREEN + (
    'state-main', 'state-klon-main', 'state-detached', 'state-no-author',
    'state-other-number', 'state-other-author', 'state-outside', 'state-substring-outside',
    'state-symlink-outside', 'state-dotdot-outside', 'state-foreign-hash',
    'state-not-worktree', 'state-foreign-common-dir', 'state-missing-home', 'state-relative-base')
CASES += STATE_CASES


def main():
    global ROOT
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', nargs='?', const=str(ROOT))
    ap.add_argument('--model', action='store_true')
    ap.add_argument('--stabs', action='store_true')
    ap.add_argument('--judge-wts')
    ap.add_argument('--defect', default='')
    args = ap.parse_args()
    if args.judge_wts:
        return judge_worktrees(args.judge_wts, args.defect)
    if args.repo:
        ROOT = Path(args.repo).resolve()
    for tool in ('git', 'bash', 'python3', 'npm', 'node', 'jq', 'curl'):
        if not shutil.which(tool):
            print('NOT_IMPLEMENTED: ' + tool, file=sys.stderr)
            return 2
    failures = 0
    with tempfile.TemporaryDirectory(prefix='provenance071-', dir=os.environ.get('TMPDIR')) as tmp:
        root = Path(tmp)
        if args.stabs:
            for mutant, case in MUTANTS.items():
                bad = World(root / (mutant + '-bad'), 'model', mutant)
                good, detail = exercise(bad, case)
                neighbour = World(root / (mutant + '-green'), 'model', mutant)
                neighbour_case = 'state-override-live' if mutant.startswith('state-') else 'runtime-live'
                green, _ = exercise(neighbour, neighbour_case)
                caught = not good and green
                failures += not caught
                print(f'STAB {mutant} {"caught" if caught else "ZHIV"} input={case} neighbour={green}')
                if not caught:
                    print(detail)
            print(f'STABS={len(MUTANTS)} CAUGHT={len(MUTANTS)-failures} RED={failures}')
        else:
            for case in CASES:
                world = World(root / case, 'model' if args.model else 'repo')
                good, detail = exercise(world, case)
                failures += not good
                print(f'{"ok" if good else "RED"}: {case}')
                if good and (case == 'runtime-live' or case.startswith(('branch-', 'registration-'))):
                    print(detail.splitlines()[0])
                if not good:
                    print(detail)
            print(f'CELLS={len(CASES)} GREEN={len(CASES)-failures} RED={failures}')
    return 1 if failures else 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (RuntimeError, OSError) as exc:
        print('NOT_IMPLEMENTED: ' + str(exc), file=sys.stderr)
        sys.exit(2)
