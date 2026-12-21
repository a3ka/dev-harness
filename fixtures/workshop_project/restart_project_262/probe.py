#!/usr/bin/env python3
"""262: real restart CLI in two independent Git repositories; no live marker/ref."""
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
import time
import handoff_v2

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BASE = 'f4a59a861e8f0d40666475d27531f053fc967cae'
SUCCESS = 'ПЕРЕЗАПУСК: маркер поставлен\n'
IDENTITY = 'identity двери не определена: ни env GIT_AUTHOR_NAME/GIT_COMMITTER_NAME, ни --as\n'
REASONS = {
    'ahead': (1, 'ОТКАЗ: HEAD расходится с origin/main\n'),
    'behind': (1, 'ОТКАЗ: HEAD расходится с origin/main\n'),
    'dirty': (1, 'ОТКАЗ: porcelain непуст\n'),
    'author': (1, 'ОТКАЗ: HANDOFF.md изменён не этой сессией\n'),
    'old': (1, 'ОТКАЗ: HANDOFF.md изменён до стартового следа сессии\n'),
    'no-origin': (2, 'NOT_IMPLEMENTED: нет origin/main\n'),
    'no-handoff': (2, 'NOT_IMPLEMENTED: нет HANDOFF.md\n'),
    'no-identity': (1, IDENTITY),
    'live': (1, 'ОТКАЗ: живые субагенты: Live262\n'),
}
# Executable catalog. Names are not a frozen contract obligation.
CELLS = [
    'project-green', 'project-install-ahead', 'project-install-dirty',
    'project-install-no-handoff', 'project-install-author',
    'project-install-garbage-clean',
    'project-ahead', 'project-behind', 'project-dirty', 'project-author',
    'project-old', 'project-no-origin', 'project-no-handoff',
    'project-detector', 'project-garbage-dirty', 'project-garbage-clean',
    'project-wip', 'project-live', 'project-no-identity',
    'project-author-env', 'project-committer-env', 'project-config-env',
    'project-alias', 'project-trailing-slash', 'project-foreign-cwd',
    'project-path-characters', 'project-invalid-missing', 'project-invalid-file',
    'project-invalid-nongit', 'project-invalid-relative', 'project-invalid-subdir',
    'project-invalid-bare', 'project-invalid-unborn', 'project-scripts-poison',
    'project-future-tags', 'station-unset', 'station-empty', 'station-explicit',
    'station-ahead', 'station-behind', 'station-dirty', 'station-author',
    'station-old', 'station-no-origin', 'station-no-handoff', 'station-live',
    'station-no-identity', 'station-detector', 'station-garbage-dirty',
    'station-garbage-clean',
]
CELLS += handoff_v2.CELLS
# mutation -> (distinguishing input, honest equivalent neighbor)
LINKS = {
    'ignore-root': ('project-install-ahead', 'station-unset'),
    'all-root': ('project-scripts-poison', 'station-unset'),
    'git-only': ('project-install-no-handoff', 'project-green'),
    'detector-install': ('project-detector', 'station-unset'),
    'gc-install': ('project-garbage-clean', 'station-unset'),
    'gc-foreign-effect': ('project-install-garbage-clean', 'station-unset'),
    'worktrees-install': ('project-garbage-dirty', 'station-unset'),
    'skip-head': ('project-ahead', 'project-green'),
    'cwd-root': ('project-foreign-cwd', 'project-green'),
    'invalid-fallback': ('project-invalid-missing', 'project-green'),
    'file-identity': ('project-author-env', 'project-green'),
    'station-break': ('station-ahead', 'project-green'),
    'project-library': ('project-live', 'project-green'),
    'skip-porcelain': ('project-dirty', 'project-green'),
    'author-install': ('project-author', 'project-green'),
    'date-install': ('project-old', 'project-green'),
}
LINKS.update(handoff_v2.LINKS)


def clean_env():
    env = {k: v for k, v in os.environ.items()
           if not k.startswith(('GIT_', 'ORCH_', 'HARNESS_', 'BASH_FUNC_'))
           and k not in ('BASH_ENV', 'ENV', 'CDPATH')}
    env.update(PATH='/usr/bin:/bin', LC_ALL='C.UTF-8', PYTHONDONTWRITEBYTECODE='1',
               GIT_CONFIG_NOSYSTEM='1', GIT_CONFIG_GLOBAL='/dev/null')
    return env


def run(argv, cwd, env, check=False):
    p = subprocess.run([str(x) for x in argv], cwd=cwd, env=env,
                       capture_output=True, text=True, timeout=45)
    if check and p.returncode:
        raise RuntimeError(f'TOOL_FAILED {argv[0]} rc={p.returncode}: {p.stderr}')
    return p


def original():
    p = run(['git', 'show', BASE + ':scripts/orch_restart.sh'], ROOT, clean_env(), True)
    return p.stdout


# Reference overlay is test-only. It alters routing, never relaxes a gate.
SELECTOR = '''
REPO_ROOT="$ROOT"
if [ -n "${ORCH_REPO_ROOT:-}" ]; then
  case "$ORCH_REPO_ROOT" in
    /*) ;;
    *) printf 'NOT_IMPLEMENTED: ORCH_REPO_ROOT: требуется абсолютный корень репозитория\\n' >&2; exit 2 ;;
  esac
  REPO_ROOT="$(cd -- "$ORCH_REPO_ROOT" 2>/dev/null && pwd -P)" \\
    || { printf 'NOT_IMPLEMENTED: ORCH_REPO_ROOT: нет каталога\\n' >&2; exit 2; }
  _top="$(git -C "$REPO_ROOT" rev-parse --show-toplevel 2>/dev/null)" \\
    || { printf 'NOT_IMPLEMENTED: ORCH_REPO_ROOT: нет рабочего репозитория\\n' >&2; exit 2; }
  [ "$_top" = "$REPO_ROOT" ] \\
    || { printf 'NOT_IMPLEMENTED: ORCH_REPO_ROOT: требуется корень рабочего репозитория\\n' >&2; exit 2; }
fi
'''


def replace(text, old, new):
    if text.count(old) != 1:
        raise RuntimeError('MODEL_ANCHOR ' + repr(old))
    return text.replace(old, new)


def model(source, mutation=None):
    text = replace(source, 'g() { git -C "$ROOT" "$@"; }',
                   SELECTOR + '\ng() { git -C "$REPO_ROOT" "$@"; }')
    # Install paths keep ROOT; data paths and delegated roots use REPO_ROOT.
    for old, new in [
        ('[ -f "$ROOT/HANDOFF.md" ]', '[ -f "$REPO_ROOT/HANDOFF.md" ]'),
        ('--check "$ROOT" 2>&1', '--check "$REPO_ROOT" 2>&1'),
        ('--root "$ROOT" >/dev/null', '--root "$REPO_ROOT" >/dev/null'),
        ('[ "$wt_path" = "$ROOT" ]', '[ "$wt_path" = "$REPO_ROOT" ]'),
    ]:
        text = replace(text, old, new)
    assert text.count('"$ROOT" >&2; exit 2; }') == 2
    text = text.replace('"$ROOT" >&2; exit 2; }', '"$REPO_ROOT" >&2; exit 2; }')
    if mutation in handoff_v2.LINKS:
        return handoff_v2.overlay(text, replace, mutation)
    if not mutation:
        return handoff_v2.overlay(text, replace)
    edits = {
        'ignore-root': (SELECTOR, '\nREPO_ROOT="$ROOT"\n'),
        'all-root': ('g() { git -C "$REPO_ROOT" "$@"; }',
                     'ROOT="$REPO_ROOT"\ng() { git -C "$REPO_ROOT" "$@"; }'),
        'git-only': ('[ -f "$REPO_ROOT/HANDOFF.md" ]', '[ -f "$ROOT/HANDOFF.md" ]'),
        'detector-install': ('--check "$REPO_ROOT" 2>&1', '--check "$ROOT" 2>&1'),
        'gc-install': ('--root "$REPO_ROOT" >/dev/null', '--root "$ROOT" >/dev/null'),
        'gc-foreign-effect': ('--root "$REPO_ROOT" >/dev/null', '--root "$ROOT" >/dev/null'),
        'worktrees-install': ('g worktree list --porcelain', 'git -C "$ROOT" worktree list --porcelain'),
        'skip-head': ('[ "$h" = "$o" ]', 'true'),
        'cwd-root': ('case "$ORCH_REPO_ROOT" in', 'ORCH_REPO_ROOT="$PWD"\n  case "$ORCH_REPO_ROOT" in'),
        'invalid-fallback': ("|| { printf 'NOT_IMPLEMENTED: ORCH_REPO_ROOT: нет каталога\\n' >&2; exit 2; }",
                             '|| REPO_ROOT="$ROOT"'),
        'file-identity': ('IDENTITY="${GIT_AUTHOR_NAME}"', 'IDENTITY="$(g config --local user.name)"'),
        'station-break': ('[ "$h" = "$o" ]', '[ -z "${ORCH_REPO_ROOT:-}" ] || [ "$h" = "$o" ]'),
        'project-library': ('. "$ROOT/scripts/lib_session.sh"', '. "$REPO_ROOT/scripts/lib_session.sh"'),
        'skip-porcelain': ('[ -z "$(g status --porcelain)" ]', 'true'),
        'author-install': ('g log -1 --format=%an -- HANDOFF.md', 'git -C "$ROOT" log -1 --format=%an -- HANDOFF.md'),
        'date-install': ('g log -1 --format=%ct -- HANDOFF.md', 'git -C "$ROOT" log -1 --format=%ct -- HANDOFF.md'),
    }
    old, new = edits[mutation]
    if mutation == 'project-library':
        assert text.count(old) == 2
        return text.replace(old, new)
    return handoff_v2.overlay(replace(text, old, new), replace)


class World:
    def __init__(self, base, subject, name):
        self.base = base
        self.env = clean_env()
        for d in ('home', 'tmp', 'sessions', 'state'):
            (base / d).mkdir()
        self.env.update(HOME=str(base / 'home'), TMPDIR=str(base / 'tmp'),
                        HARNESS_AGENT_STATE_HOME=str(base / 'state'))
        self.install = base / 'installation'
        self.project = base / ('проект [x] * ? $; repo' if name == 'profile-path-characters' else
                               'проект [x] $; repo' if name == 'project-path-characters' else 'project')
        self.trace = base / 'trace'
        self.marker = base / 'marker'
        self.trace.write_text('2000-01-01T00:00:00+00:00\n')
        self.calls = base / 'calls.jsonl'
        for repo in (self.install, self.project):
            repo.mkdir()
            self.git(repo, 'init', '-q', '-b', 'main')
            (repo / 'HANDOFF.md').write_text('## ГДЕ МЫ\ncheckpoint 262\n')
            (repo / '.gitignore').write_text('ignored262\n')
        scripts = self.install / 'scripts'
        scripts.mkdir()
        (scripts / 'orch_restart.sh').write_text(subject)
        for file in ('lib_session.sh', 'check_no_leak.sh', 'gc_agent_branches.sh', 'lib_agent_state.sh'):
            shutil.copyfile(ROOT / 'scripts' / file, scripts / file)
        handoff_v2.install(self, scripts, ROOT)
        # Delegation witnesses wrap the real tools; expected argv remains in memory.
        for file in ('check_no_leak.sh', 'gc_agent_branches.sh'):
            real = scripts / ('real_' + file)
            (scripts / file).rename(real)
            wrapper = ('#!/usr/bin/env python3\nimport json,os,sys\n'
                       f'with open({str(self.calls)!r}, "a") as f: f.write(json.dumps([sys.argv[0].removesuffix(".py"),sys.argv[1:]])+"\\n")\n'
                       f'os.execv("/bin/bash", ["bash", {str(real)!r}]+sys.argv[1:])\n')
            # bash invokes this path: use an exec adapter, not Python interpreted as bash.
            adapter = scripts / (file + '.py')
            adapter.write_text(wrapper)
            (scripts / file).write_text('#!/usr/bin/env bash\nexec python3 -B "${BASH_SOURCE[0]}.py" "$@"\n')
        # Project-owned executable names are a trap: installation is the only code authority.
        ps = self.project / 'scripts'
        ps.mkdir()
        for file in ('check_no_leak.sh', 'gc_agent_branches.sh'):
            (ps / file).write_text('#!/usr/bin/env bash\nprintf "PROJECT_CODE_EXECUTED\\n" >&2\nexit 91\n')
        (ps / 'lib_session.sh').write_text('current_session_dir() { return 0; }\nlive_subagents_in() { return 0; }\n')
        for repo in (self.install, self.project):
            self.commit(repo)
            self.git(repo, 'update-ref', 'refs/remotes/origin/main', 'HEAD')
        self.env.update(ORCH_RESTART_MARKER=str(self.marker), ORCH_SESSION_START=str(self.trace),
                        ORCH_SESS_DIR=str(base / 'sessions'), ORCH_REPO_ROOT=str(self.project))
        self.args = ['--as', 'architect']
        self.target = self.project
        self.cwd = self.project
        self.name = name
        self.change(name)
        # Capture both detector baselines after every legitimate fixture mutation.
        for repo in (self.install, self.project):
            run(['bash', scripts / 'real_check_no_leak.sh', '--snapshot', repo],
                self.base, self.env, True)
        if name.endswith('detector'):
            (self.target / 'ignored262').write_text('after snapshot\n')
        self.before_trace = self.trace.read_bytes()
        self.before_install = self.fingerprint(self.install)
        self.before_project = self.fingerprint(self.project)
        handoff_v2.before(self)
        self.env.update(getattr(self, 'external_env', {}))

    def git(self, repo, *args, author='architect', when='2020-01-01T00:00:00+00:00'):
        env = self.env | {'GIT_AUTHOR_DATE': when, 'GIT_COMMITTER_DATE': when}
        return run(['git', '-C', repo, '-c', 'user.name=' + author,
                    '-c', 'user.email=' + author + '@example.invalid', *args], self.base, env, True).stdout

    def commit(self, repo, author='architect', when='2020-01-01T00:00:00+00:00'):
        self.git(repo, 'add', '-A')
        self.git(repo, 'commit', '-qm', 'checkpoint', author=author, when=when)

    def defect(self, repo, defect):
        if defect == 'ahead':
            (repo / 'new262').write_text('ahead\n')
            self.commit(repo)
        elif defect == 'behind':
            (repo / 'new262').write_text('remote\n')
            self.commit(repo)
            self.git(repo, 'update-ref', 'refs/remotes/origin/main', 'HEAD')
            self.git(repo, 'reset', '--hard', 'HEAD~1')
        elif defect == 'dirty':
            (repo / 'dirty262').write_text('untracked\n')
        elif defect == 'author':
            (repo / 'HANDOFF.md').write_text('foreign checkpoint\n')
            self.commit(repo, 'foreign262')
            self.git(repo, 'update-ref', 'refs/remotes/origin/main', 'HEAD')
        elif defect == 'old':
            (repo / 'HANDOFF.md').write_text('old checkpoint\n')
            self.commit(repo, when='1990-01-01T00:00:00+00:00')
            self.git(repo, 'update-ref', 'refs/remotes/origin/main', 'HEAD')
        elif defect == 'no-origin':
            self.git(repo, 'update-ref', '-d', 'refs/remotes/origin/main')
        elif defect == 'no-handoff':
            (repo / 'HANDOFF.md').unlink()
            self.commit(repo)
            self.git(repo, 'update-ref', 'refs/remotes/origin/main', 'HEAD')
        elif defect.startswith('garbage-') or defect == 'wip':
            wt = self.base / ('wt-project' if repo == self.project else 'wt-install')
            branch = 'wip/262/worker' if defect == 'wip' else 'garbage262'
            self.git(repo, 'worktree', 'add', '-q', '-b', branch, wt)
            if defect == 'garbage-dirty':
                (wt / 'dirty262').write_text('keep me\n')
            if defect == 'wip':
                (wt / 'worker262').write_text('ongoing\n')
                self.commit(wt)
        elif defect == 'live':
            (self.base / 'sessions' / 'Live262.jsonl').write_text('{}\n')
        elif defect == 'no-identity':
            self.args = []

    def change(self, name):
        if handoff_v2.setup(self, name):
            return
        if name.startswith('station-'):
            self.target = self.install
            self.env.pop('ORCH_REPO_ROOT')
            defect = name.removeprefix('station-')
            if defect == 'empty': self.env['ORCH_REPO_ROOT'] = ''
            elif defect == 'explicit': self.env['ORCH_REPO_ROOT'] = str(self.install)
            else: self.defect(self.install, defect)
        elif name.startswith('project-install-'):
            self.defect(self.install, name.removeprefix('project-install-'))
        elif name.startswith('project-invalid-'):
            kind = name.removeprefix('project-invalid-')
            path = self.base / 'invalid'
            if kind == 'file': path.write_text('file\n')
            elif kind == 'nongit': path.mkdir()
            elif kind == 'subdir':
                path = self.project / 'scripts'
            elif kind == 'bare':
                self.git(self.base, 'init', '-q', '--bare', str(path))
            elif kind == 'unborn':
                path.mkdir(); self.git(path, 'init', '-q', '-b', 'main')
            self.env['ORCH_REPO_ROOT'] = 'project' if kind == 'relative' else str(path)
        elif name in ('project-author-env', 'project-committer-env', 'project-config-env'):
            self.args = ['--as', 'wrong262']
            key = 'GIT_COMMITTER_NAME' if name == 'project-committer-env' else 'GIT_AUTHOR_NAME'
            self.env[key] = 'architect'
            if name == 'project-config-env':
                self.env.update(GIT_CONFIG_COUNT='2', GIT_CONFIG_KEY_0='user.name',
                                GIT_CONFIG_VALUE_0='architect', GIT_CONFIG_KEY_1='user.email',
                                GIT_CONFIG_VALUE_1='architect@example.invalid')
        elif name == 'project-alias':
            path = self.base / 'alias project'; path.symlink_to(self.project, target_is_directory=True)
            self.env['ORCH_REPO_ROOT'] = str(path)
        elif name == 'project-trailing-slash': self.env['ORCH_REPO_ROOT'] += '/'
        elif name == 'project-foreign-cwd': self.cwd = self.install
        elif name == 'project-future-tags':
            for repo in (self.install, self.project):
                self.git(repo, 'tag', 'frozen/contracts/262/999')
                self.git(repo, 'tag', 'frozen/contracts/991/999')
        else:
            self.defect(self.project, name.removeprefix('project-'))

    def fingerprint(self, repo):
        # Git metadata such as stat cache/reflogs is not a product effect.
        return (self.git(repo, 'show-ref'), self.git(repo, 'status', '--porcelain'),
                {str(p.relative_to(repo)): hashlib.sha256(p.read_bytes()).hexdigest()
                 for p in repo.rglob('*') if p.is_file() and '.git' not in p.relative_to(repo).parts})

    def expected(self):
        name = self.name
        profile_result = handoff_v2.expected(self)
        if profile_result is not None:
            return profile_result
        if name.startswith('project-invalid-'):
            # The unborn repo reaches the existing no-commit sanitation gate.
            return 2, '', 'NOT_IMPLEMENTED:' if name.endswith('unborn') else 'NOT_IMPLEMENTED: ORCH_REPO_ROOT:'
        defect = name.removeprefix('station-').removeprefix('project-')
        rc, err = REASONS.get(defect, (0, ''))
        if defect == 'garbage-dirty':
            rc, err = 1, 'ОТКАЗ: мусорный worktree: ' + str(self.base / ('wt-project' if self.target == self.project else 'wt-install')) + '\n'
        if defect == 'detector': rc, err = 1, 'ОТКАЗ: детектор красен:'
        return rc, SUCCESS if rc == 0 else '', err

    def execute(self):
        expected = self.expected()  # In memory BEFORE subject execution.
        p = run(['bash', self.install / 'scripts/orch_restart.sh', *self.args], self.cwd, self.env)
        rc, out, err = expected
        errors = []
        prefix = self.name.startswith('project-invalid-') or self.name.endswith('detector')
        if p.returncode != rc or p.stdout != out or not (p.stderr.startswith(err) if prefix else p.stderr == err):
            errors.append('RESULT')
        if self.marker.exists() != (rc == 0): errors.append('MARKER')
        if rc and self.trace.read_bytes() != self.before_trace: errors.append('TRACE_ON_DENIAL')
        if not rc and self.marker.exists():
            if self.marker.read_bytes() != b'': errors.append('MARKER_BYTES')
            stamp = self.trace.read_text().strip()
            parsed = run(['date', '-d', stamp, '+%s'], self.base, self.env)
            if parsed.returncode or abs(int(parsed.stdout) - time.time()) > 60: errors.append('TRACE_TIME')
        calls = [json.loads(l) for l in self.calls.read_text().splitlines()] if self.calls.exists() else []
        if any(Path(c[0]).parent != self.install / 'scripts' for c in calls): errors.append('CODE_AUTHORITY')
        if rc == 0 or self.name.endswith(('detector', 'garbage-dirty')):
            required = [[str(self.install / 'scripts/check_no_leak.sh'), ['--check', str(self.target)]]]
            if not self.name.endswith('detector'):
                required.append([str(self.install / 'scripts/gc_agent_branches.sh'), ['--root', str(self.target)]])
            if calls != required: errors.append('DELEGATION_ROOT')
        if self.name.startswith('project-'):
            if self.fingerprint(self.install) != self.before_install: errors.append('INSTALL_CHANGED')
        if self.fingerprint(self.project) != self.before_project: errors.append('PROJECT_CHANGED')
        if self.name.endswith('garbage-clean'):
            wt = self.base / ('wt-project' if self.target == self.project else 'wt-install')
            if self.name == 'project-install-garbage-clean':
                if not (self.base / 'wt-install').exists(): errors.append('FOREIGN_GC_EFFECT')
            elif wt.exists(): errors.append('GC_EFFECT')
        if self.name == 'project-wip' and not (self.base / 'wt-project' / 'worker262').exists(): errors.append('WIP_LOST')
        if hasattr(self, 'state_wt') and not self.state_wt.is_dir():
            errors.append('STATE_WORKTREE_LOST')
        if 'PROJECT_CODE_EXECUTED' in p.stdout + p.stderr: errors.append('PROJECT_EXECUTION')
        if p.returncode not in (0, 1, 2) or 'command not found' in p.stderr or 'Traceback' in p.stderr:
            raise RuntimeError('SUBJECT_TOOL_FAILURE ' + p.stderr)
        handoff_v2.after(self, errors)
        return {'cell': self.name, 'ok': not errors, 'errors': errors, 'rc': p.returncode,
                'stdout': p.stdout, 'stderr': p.stderr, 'calls': calls}


def cell(source, name):
    # All writable worlds are children of the pinned checkout (write-guard N-85).
    scratch = ROOT / 'tmp'; scratch.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='262-', dir=scratch) as d:
        return World(Path(d), source, name).execute()


def suite(source, names):
    results = [cell(source, name) for name in names]
    for r in results:
        print(('GREEN' if r['ok'] else 'RED') + ' ' + r['cell'] + ' ' + json.dumps(r, ensure_ascii=False))
    print('CELLS', len(results), 'FAILURES', sum(not r['ok'] for r in results))
    return int(any(not r['ok'] for r in results))


def stabs():
    source = original()
    if suite(model(source), CELLS): return 2
    failures = 0
    for name, (target, neighbor) in LINKS.items():
        mutant = model(source, name)
        control = cell(model(source), target)
        attack = cell(mutant, target)
        honest = cell(mutant, neighbor)
        named_red = handoff_v2.named_red(name, attack)
        caught = control['ok'] and named_red and honest['ok']
        print('STAB', name, 'NAMED_RED', named_red, 'CONTROL', control['ok'],
              'HONEST_NEIGHBOR', honest['ok'], json.dumps(attack, ensure_ascii=False))
        failures += not caught
    print('STABS', len(LINKS), 'ZHIVYH', failures)
    return int(bool(failures))


def syntax():
    for path in HERE.glob('*.py'):
        ast.parse(path.read_text(), filename=str(path))
    for path in HERE.glob('*.sh'):
        p = run(['bash', ROOT / 'scripts/validate_std.sh', 'bash', path], ROOT, os.environ.copy())
        sys.stdout.write(p.stdout); sys.stderr.write(p.stderr)
        if p.returncode: return p.returncode
    print('SYNTAX')
    return 0


def compatibility(candidate):
    # Existing immutable batteries, executed against before/after in the SAME world path.
    scratch = ROOT / 'tmp'; scratch.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='262-compat-', dir=scratch) as d:
        work = Path(d)
        archive = subprocess.run(['git', '-C', str(ROOT), 'archive', BASE], capture_output=True, check=True).stdout
        subprocess.run(['tar', '-x', '-C', str(work)], input=archive, check=True)
        commands = [
            ['bash', 'fixtures/perezapusk_sessii/red_dver_perezapuska_072.sh', str(work)],
            ['bash', 'fixtures/dver_bugfiks_080/red_dver_bugfiks_080.sh', str(work)],
            ['bash', 'fixtures/strazh_088/red_dver_088.sh', str(work), 'D0', 'D1', 'D2', 'D3', 'D4', 'D5', 'D6', 'D7', 'D8', 'D9', 'D10', 'D11'],
            ['bash', 'scripts/verify_antiplacebo.sh', '--scope', 'orch_restart'],
        ]
        env = clean_env() | {'TMPDIR': str(work / 'tmp')}
        (work / 'tmp').mkdir(exist_ok=True)
        run(['git', 'init', '-q', '-b', 'main'], work, env, True)
        run(['git', 'add', '-A'], work, env, True)
        run(['git', '-c', 'user.name=architect', '-c', 'user.email=architect@example.invalid',
             'commit', '-qm', 'historical-world-262'], work, env, True)
        run(['git', 'update-ref', 'refs/remotes/origin/main', 'HEAD'], work, env, True)
        # 072 prints its randomized WORLD path in an expected *stub* refusal.
        # Allocate only that constructor's first directory at a fixed, exclusive
        # path. Every subject/tool invocation still uses the real mktemp binary.
        allocator = work / 'tmp/allocator.sh'
        allocator.write_text('''if [ "$0" = "$COMPAT_BATTERY" ]; then
mktemp() {
  if [ "$#" -eq 1 ] && [ "$1" = -d ] && [ "${BASH_SOURCE[1]:-}" = "$COMPAT_BATTERY" ]; then
    command mkdir -- "$COMPAT_FIXTURE_ROOT" || return "$?"
    printf '%s\\n' "$COMPAT_FIXTURE_ROOT"
  else
    command mktemp "$@"
  fi
}
fi
''')
        env.update(BASH_ENV=str(allocator), COMPAT_BATTERY=commands[0][1],
                   COMPAT_FIXTURE_ROOT=str(work / 'tmp/fixed-072-world'))
        failures = 0
        for command in commands:
            outputs = []
            for code in (original().encode(), candidate):
                (work / 'scripts/orch_restart.sh').write_bytes(code)
                p = subprocess.run(command, cwd=work, env=env, capture_output=True, timeout=240)
                outputs.append((p.returncode, p.stdout, p.stderr))
            equal = outputs[0] == outputs[1]
            print('COMPAT', command, 'BEFORE_RC', outputs[0][0], 'AFTER_RC', outputs[1][0], 'BYTE_EQUAL', equal)
            for phase, output in zip(('BEFORE', 'AFTER'), outputs):
                print(phase, json.dumps([output[0], output[1].decode(), output[2].decode()], ensure_ascii=False))
            if outputs[0][0] != 0:
                raise RuntimeError('COMPAT_HONEST_CONTROL ' + command[1])
            failures += not equal
        for name in ('station-explicit-profile', 'station-explicit-invalid-profile',
                     'station-explicit-profile-alias'):
            outputs = []
            world_path = work / 'explicit-station-world'
            for code in (original().encode(), candidate):
                world_path.mkdir()
                world = World(world_path, code.decode(), name)
                result = world.execute()
                outputs.append((result, world.marker.read_bytes() if world.marker.exists() else None))
                shutil.rmtree(world_path)
            equal = outputs[0] == outputs[1]
            print('COMPAT', name, 'BYTE_EQUAL', equal, 'CONTROL', outputs[0][0]['ok'],
                  'CANDIDATE', outputs[1][0]['ok'])
            if not outputs[0][0]['ok']:
                raise RuntimeError('COMPAT_HONEST_CONTROL ' + name)
            failures += not equal or not outputs[1][0]['ok']
        return int(bool(failures))


def main():
    parser = argparse.ArgumentParser()
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument('--repo', type=Path)
    modes.add_argument('--model', action='store_true')
    modes.add_argument('--stabs', action='store_true')
    modes.add_argument('--catalog', action='store_true')
    modes.add_argument('--sintaksis', action='store_true')
    parser.add_argument('--compat', action='store_true')
    parser.add_argument('--case', choices=CELLS)
    args = parser.parse_args()
    for tool in ('bash', 'git', 'python3', 'date', 'jq'):
        if shutil.which(tool, path=clean_env()['PATH']) is None:
            raise RuntimeError('нет инструмента ' + tool)
    if args.catalog:
        assert len(CELLS) == len(set(CELLS)) and LINKS
        assert all(t in CELLS and n in CELLS and t != n for t, n in LINKS.values())
        print(json.dumps({'cells': CELLS, 'stabs': LINKS}, ensure_ascii=False, indent=2))
        print('CELLS', len(CELLS), 'STABS', len(LINKS)); return 0
    if args.sintaksis: return syntax()
    if args.stabs: return stabs()
    source = model(original()) if args.model else (args.repo.resolve() / 'scripts/orch_restart.sh').read_text()
    if args.compat: return compatibility(source.encode())
    return suite(source, [args.case] if args.case else CELLS)


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, RuntimeError, subprocess.SubprocessError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        sys.exit(2)
