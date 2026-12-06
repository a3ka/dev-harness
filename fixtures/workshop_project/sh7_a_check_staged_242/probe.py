#!/usr/bin/env python3
"""242: real staged CLI, independent Git worlds, oracle captured before subject."""
import argparse
import io
import os
from pathlib import Path
import shlex
import shutil
import subprocess
import sys
import tarfile
import tempfile

sys.dont_write_bytecode = True
import model

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BASE = '93a6a3d47584daa0562fba04724525761d4e14e2'
SUBJECT = 'scripts/check_staged.sh'
SHAPES = {
    'own': ('implementer', 'wip/018/implementer'),
    'other-number': ('implementer', 'wip/731/implementer'),
    'foreign': ('implementer', 'wip/018/architect'),
    'similar': ('implementer', 'wip/018/implementerXyz'),
    'implementer-suffix': ('implementer', 'wip/018/implementer-b'),
    'architect-suffix': ('architect', 'wip/731/architect-h'),
    'nested': ('orchestrator', 'wip/731/group/orchestrator'),
    'nested-foreign': ('orchestrator', 'wip/731/group/implementer'),
    'escaped-branch': ('implementer', 'wip/731/other%author'),
}
WARN = {'foreign', 'similar', 'implementer-suffix', 'architect-suffix',
        'nested-foreign', 'escaped-branch'}
CASES = tuple(SHAPES) + tuple(name + '-outside' for name in SHAPES) + (
    'main', 'detached', 'non-wip', 'branch-error', 'branch-error-output',
    'no-spawn-main', 'suffix-only', 'empty-identity', 'control-own',
    'control-foreign', 'mint-main', 'mint-wip', 'mint-missing-tag',
    'future-foreign', 'future-own',
)


def environment():
    result = {k: v for k, v in os.environ.items()
              if not k.startswith(('GIT_', 'HARNESS_PROJECT_'))}
    result.update(GIT_CONFIG_GLOBAL='/dev/null', GIT_CONFIG_SYSTEM='/dev/null',
                  LC_ALL='C.UTF-8')
    return result


def run(args, cwd=None, env=None):
    return subprocess.run([str(x) for x in args], cwd=cwd,
                          env=environment() if env is None else env,
                          capture_output=True, timeout=90)


def git(root, *args):
    p = run(['git', '-C', root, '-c', 'user.name=architect',
             '-c', 'user.email=architect@dev-harness.local',
             '-c', 'commit.gpgsign=false', '-c', 'core.hooksPath=/dev/null', *args])
    if p.returncode:
        raise RuntimeError('GIT ' + repr(args) + ' ' + repr(p.stderr))
    return p.stdout.decode().strip()


def put(root, path, text):
    dest = root / path
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(text)


def commit(root):
    git(root, 'add', '-A')
    git(root, 'commit', '-q', '--allow-empty', '-m', 'independent frozen world')


def state(root):
    files = tuple((str(p.relative_to(root)), p.read_bytes())
                  for p in sorted(root.rglob('*'))
                  if p.is_file() and '.git' not in p.relative_to(root).parts)
    return (files, git(root, 'rev-parse', 'HEAD'), git(root, 'show-ref'),
            (root / '.git/index').read_bytes(), (root / '.git/HEAD').read_bytes(),
            (root / '.git/config').read_bytes())


def install(base):
    dest = base / 'installation'
    dest.mkdir()
    archive = run(['git', '-C', ROOT, 'archive', BASE, 'scripts', 'config', 'ops/server/validators.tsv'])
    if archive.returncode:
        raise RuntimeError('PINNED_SNAPSHOT_MISSING ' + repr(archive.stderr))
    with tarfile.open(fileobj=io.BytesIO(archive.stdout)) as source:
        source.extractall(dest, filter='data')
    # Its later refs must never become the oracle for a judged world's own refs.
    git(dest, 'init', '-q', '-b', 'main')
    git(dest, 'commit', '-q', '--allow-empty', '-m', 'installation refs only')
    return dest


def world(base, case):
    root = base / 'world'
    root.mkdir()
    git(root, 'init', '-q', '-b', 'main')
    shape = case.removesuffix('-outside')
    if shape.startswith('future-'):
        shape = shape.removeprefix('future-')
    author, branch = SHAPES.get(shape, ('implementer', 'wip/018/implementer'))
    if case.startswith('mint-'):
        author, branch = 'orchestrator', 'main' if case != 'mint-wip' else 'wip/018/other'
    number = '731' if author == 'architect' else '001'
    allowed = 'src/разрешено.txt' if author == 'architect' else 'src/allowed.txt'
    put(root, f'contracts/{number}-world.md', '# Контракт мира\n\n' +
        '\n'.join(f'ЗОНА {who}: src/\n' for who in ('implementer', 'architect', 'orchestrator')))
    put(root, f'verdicts/critic/contracts-{number}-v1.md', 'accept\n')
    put(root, allowed, 'base\n')
    put(root, 'registry/contracts.tsv', '')
    commit(root)
    git(root, 'tag', '-a', f'frozen/contracts/{number}/1', '-m', 'frozen')
    if case != 'no-spawn-main' and case != 'suffix-only':
        git(root, 'branch', 'wip/018/' + author)
    if case in ('main', 'no-spawn-main'):
        branch = 'main'
    elif case == 'non-wip':
        branch = 'feature/work'
    elif case == 'suffix-only':
        branch = 'wip/018/implementer-b'
    if case == 'detached':
        git(root, 'checkout', '-q', '--detach')
    elif branch != 'main':
        if branch != 'wip/018/' + author or case == 'suffix-only':
            git(root, 'branch', branch)
        git(root, 'checkout', '-q', branch)
    path = 'outside/forbidden.txt' if case.endswith('-outside') else allowed
    if case.startswith('control-'):
        path = 'src/control\nname.txt'
        if case == 'control-foreign':
            branch = 'wip/018/architect'
            git(root, 'checkout', '-q', '-b', branch)
    if case.startswith('mint-'):
        origin = base / 'origin.git'
        origin.mkdir()
        git(origin, 'init', '-q', '--bare', '-b', 'main')
        git(root, 'remote', 'add', 'origin', str(origin))
        git(root, 'push', '-q', 'origin', 'main', '--tags')
        sha = '0' * 40
        if case != 'mint-missing-tag':
            git(root, 'tag', '-a', 'id/CONTRACT/020', '-m', 'issued')
            git(root, 'push', '-q', 'origin', 'refs/tags/id/CONTRACT/020')
            sha = git(root, 'rev-parse', 'id/CONTRACT/020')
        path = 'registry/contracts.tsv'
        put(root, path, '020 → ' + sha + '\n')
    else:
        put(root, path, 'staged change\n')
    git(root, 'add', '--', path)
    return root, author, branch, shape in WARN or case == 'control-foreign'


def subject_env(base, case, author, output=False):
    env = environment()
    if case != 'empty-identity':
        env.update(GIT_AUTHOR_NAME=author, GIT_AUTHOR_EMAIL=author + '@dev-harness.local')
    if case.startswith('branch-error'):
        wrapper = base / ('bin-output' if output else 'bin-empty')
        wrapper.mkdir(exist_ok=True)
        real = shutil.which('git')
        if not real:
            raise RuntimeError('GIT_MISSING')
        # Only the named read fails; every other operation uses the real Git binary.
        put(wrapper, 'git', '#!/usr/bin/env bash\n' +
            'for arg in "$@"; do\n  if [ "$arg" = symbolic-ref ]; then\n' +
            ('    printf "%s\\n" wip/018/implementer\n' if output else '') +
            '    exit 128\n  fi\ndone\nexec ' + shlex.quote(real) + ' "$@"\n')
        (wrapper / 'git').chmod(0o755)
        env['PATH'] = str(wrapper) + os.pathsep + env['PATH']
    return env


def triple(p):
    return p.returncode, p.stdout, p.stderr


def warning_record(warning):
    return b'::warning::' + warning.replace(b'%', b'%25').replace(b'\r', b'%0D').replace(b'\n', b'%0A') + b'\n'


def exercise(base, tools, original, candidate, cases):
    results = {}
    subject = tools / SUBJECT
    for case in cases:
        cell = base / case
        cell.mkdir()
        root, author, branch, warns = world(cell, case)
        empty_fault = subject_env(cell, case, author)
        actual_env = subject_env(cell, case, author, case == 'branch-error-output')
        subject.write_text(original)
        old = run(['bash', subject, root], cwd=root, env=empty_fault)
        if old.returncode not in (0, 1) or b'NOT_IMPLEMENTED' in old.stderr:
            raise RuntimeError('BASE_RUNTIME ' + case + ' ' + repr(old.stderr))
        want = triple(old)
        if warns:
            if old.returncode != 1 or not old.stderr.startswith('ОТКАЗ: вне своей ветки wip/'.encode()):
                raise RuntimeError('BASE_BRANCH_REFUSAL_MISSING ' + case)
            # Canonical continuation is the unchanged CLI on the same staged input,
            # at an own branch. Capture it before any candidate code runs.
            git(root, 'checkout', '-q', 'wip/018/' + author)
            tail = run(['bash', subject, root], cwd=root, env=empty_fault)
            git(root, 'checkout', '-q', branch)
            if tail.returncode not in (0, 1) or b'NOT_IMPLEMENTED' in tail.stderr:
                raise RuntimeError('BASE_TAIL_RUNTIME ' + case)
            warning = model.PREFIX.encode() + old.stderr.removeprefix('ОТКАЗ: '.encode()).removesuffix(b'\n')
            want = (tail.returncode, warning_record(warning) + tail.stdout,
                    warning + b'\n' + tail.stderr)
        before = state(root)
        if case.startswith('future-'):
            for tag in ('frozen/contracts/242/2', 'frozen/contracts/777/1'):
                git(tools, 'tag', '-f', '-a', tag, '-m', 'later installation only')
        subject.write_text(candidate)
        got = run(['bash', subject, root], cwd=root, env=actual_env)
        same = before == state(root)
        ok = triple(got) == want and same
        results[case] = ok
        print(('OK ' if ok else 'RED ') + case + ' rc=' + str(got.returncode) +
              ' expected=' + str(want[0]) + ' EFFECT=' + str(same), flush=True)
        if not ok:
            print('EXPECTED', repr(want), 'ACTUAL', repr(triple(got)), flush=True)
        if got.returncode not in (0, 1) or b'NOT_IMPLEMENTED' in got.stderr:
            raise RuntimeError('SUBJECT_RUNTIME ' + case + ' ' + repr(got.stderr))
    return results


def syntax():
    for path in HERE.glob('*.py'):
        compile(path.read_bytes(), str(path), 'exec')
    baseline = run(['git', '-C', ROOT, 'show', BASE + ':' + SUBJECT])
    if baseline.returncode:
        raise RuntimeError('PINNED_SNAPSHOT_MISSING')
    honest = model.honest(baseline.stdout.decode())
    for text in [honest, *(model.mutate(honest, name) for name in model.LINKS)]:
        checked = subprocess.run(['bash', '-n'], input=text.encode(), capture_output=True)
        if checked.returncode:
            raise RuntimeError('BASH_SYNTAX ' + repr(checked.stderr))
    p = run(['bash', ROOT / 'scripts/validate_std.sh', 'bash', HERE / 'red_sh7_a_242.sh'])
    sys.stdout.buffer.write(p.stdout)
    sys.stderr.buffer.write(p.stderr)
    return p.returncode


def main():
    parser = argparse.ArgumentParser()
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument('--repo', type=Path)
    for mode in ('model', 'stabs', 'catalog', 'sintaksis'):
        modes.add_argument('--' + mode, action='store_true')
    args = parser.parse_args()
    if not CASES or len(CASES) != len(set(CASES)):
        raise RuntimeError('EMPTY_OR_DUPLICATE_CATALOG')
    for red, green in model.LINKS.values():
        if red not in CASES or green not in CASES or red == green:
            raise RuntimeError('INVALID_LINK')
    if args.catalog:
        print('KLETKI', len(CASES), 'STABY', len(model.LINKS))
        print('\n'.join(CASES))
        return 0
    if args.sintaksis:
        return syntax()
    scratch = ROOT / 'tmp/j'
    scratch.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='sh7-a-242-', dir=scratch) as name:
        base = Path(name)
        tools = install(base)
        original = (tools / SUBJECT).read_text()
        honest = model.honest(original)
        if args.stabs:
            control = base / 'control'
            control.mkdir()
            if not all(exercise(control, tools, original, honest, CASES).values()):
                raise RuntimeError('HONEST_CONTROL_RED')
            alive = 0
            for name, (red, green) in model.LINKS.items():
                branch = base / name
                branch.mkdir()
                results = exercise(branch, tools, original, model.mutate(honest, name), (red, green))
                killed = not results[red] and results[green]
                alive += not killed
                print('STAB', name, 'NAMED_RED', not results[red],
                      'HONEST_NEIGHBOR', results[green], flush=True)
            print('STABY', len(model.LINKS), 'ZHIVYH', alive)
            return int(alive != 0)
        text = (args.repo.resolve() / SUBJECT).read_text() if args.repo else honest
        results = exercise(base, tools, original, text, CASES)
        red = sum(not ok for ok in results.values())
        print('KLETKI', len(results), 'KRASNYH', red)
        return int(red != 0)


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError, tarfile.TarError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        sys.exit(2)
