#!/usr/bin/env python3
"""241: public check_zones CLI; independent Git worlds and in-memory oracle."""
import argparse
import io
import os
from pathlib import Path
import subprocess
import sys
import tarfile
import tempfile

sys.dont_write_bytecode = True
import model

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BASE = '56ba5572b6c842c3639d3873e9daf884d474ca21'
CASES = (
    'empty-window', 'fresh-inside', 'fresh-zone', 'fresh-parent-zone',
    'history-zone', 'history-zone-other-values', 'mixed-zone',
    'history-mint-invalid', 'fresh-mint-invalid', 'registry-missing',
    'history-no-declaration', 'unknown-origin', 'stale-tracking-ref',
    'history-incr', 'history-future-tags', 'fresh-future-tags',
)
HISTORY = {'history-zone', 'history-zone-other-values', 'mixed-zone',
           'history-mint-invalid', 'history-incr', 'history-future-tags'}
WARNING_PREFIX = model.PREFIX.encode()
WARNING_REMAINDER = model.REMAINDER.encode()


def env():
    result = {k: v for k, v in os.environ.items()
              if not k.startswith(('GIT_', 'HARNESS_PROJECT_'))}
    result.update(GIT_CONFIG_GLOBAL='/dev/null', GIT_CONFIG_SYSTEM='/dev/null')
    return result


def run(args, cwd=None):
    return subprocess.run([str(x) for x in args], cwd=cwd, env=env(),
                          capture_output=True, timeout=90)


def git(root, *args, who='architect'):
    p = run(['git', '-C', root, '-c', 'user.name=' + who,
             '-c', 'user.email=' + who + '@dev-harness.local',
             '-c', 'core.hooksPath=/dev/null', '-c', 'commit.gpgsign=false', *args])
    if p.returncode:
        raise RuntimeError('GIT ' + repr(args) + ' ' + repr(p.stderr))
    return p.stdout.decode().strip()


def put(root, path, text):
    dest = root / path
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(text)


def commit(root, message, who='architect'):
    git(root, 'add', '-A')
    git(root, 'commit', '-q', '--allow-empty', '-m', message, who=who)
    return git(root, 'rev-parse', 'HEAD')


def state(root):
    files = tuple((str(p.relative_to(root)), p.read_bytes())
                  for p in sorted(root.rglob('*'))
                  if p.is_file() and '.git' not in p.relative_to(root).parts)
    return (files, git(root, 'rev-parse', 'HEAD'), git(root, 'show-ref'),
            (root / '.git/index').read_bytes())


def install(base):
    dest = base / 'installation'
    dest.mkdir()
    archive = run(['git', '-C', ROOT, 'archive', BASE, 'scripts', 'config', 'ops/server/validators.tsv'])
    if archive.returncode:
        raise RuntimeError('PINNED_SNAPSHOT_MISSING ' + BASE + ' ' + repr(archive.stderr))
    with tarfile.open(fileobj=io.BytesIO(archive.stdout)) as source:
        source.extractall(dest, filter='data')
    return dest


def world(base, case):
    root = base / case
    root.mkdir()
    git(root, 'init', '-q', '-b', 'main')
    number = '731' if case == 'history-zone-other-values' else '001'
    author = 'agent-y' if number == '731' else 'agent-x'
    allowed = 'src/allowed.txt' if number == '731' else 'scripts/a.sh'
    forbidden = 'notes/другой%путь.txt' if number == '731' else 'plans/outside.md'
    declaration = f'ЗОНА {author}: {allowed}\nЗОНА orchestrator: scripts/a.sh\n'
    if case == 'history-no-declaration':
        declaration = ''
    put(root, f'contracts/{number}-world.md', '# Контракт мира\n\n' + declaration)
    put(root, f'verdicts/critic/contracts-{number}-v1.md', 'accept\n')
    put(root, allowed, 'base\n')
    put(root, '.gitignore', 'tmp/\n')
    frozen = commit(root, 'frozen world')
    git(root, 'tag', '-a', f'frozen/contracts/{number}/1', '-m', 'frozen world')
    origin = base / (case + '-origin.git')
    origin.mkdir()
    git(origin, 'init', '-q', '--bare', '-b', 'main')
    git(root, 'remote', 'add', 'origin', str(origin))
    git(root, 'push', '-q', 'origin', 'HEAD:refs/heads/main')
    history_sha = None
    if case not in ('empty-window', 'history-no-declaration', 'registry-missing'):
        if 'mint-invalid' in case:
            put(root, 'registry/contracts.tsv', 'not-a-manifest-row\n')
            history_sha = commit(root, 'invalid mint delta', 'orchestrator')
        elif case == 'fresh-inside':
            put(root, allowed, 'allowed change\n')
            commit(root, 'inside', author)
        else:
            put(root, forbidden, 'outside\n')
            history_sha = commit(root, 'outside zone', author)
        if case in HISTORY:
            git(root, 'push', '-q', 'origin', 'HEAD:refs/heads/main')
        if case in ('fresh-parent-zone', 'mixed-zone'):
            put(root, allowed, 'fresh allowed\n')
            commit(root, 'subsequent fresh commit', author)
        if case == 'mixed-zone':
            put(root, 'plans/fresh-outside.md', 'fresh violation\n')
            commit(root, 'fresh outside', author)
    if case == 'unknown-origin':
        git(root, 'remote', 'set-url', 'origin', str(base / 'missing-origin.git'))
    if case == 'stale-tracking-ref':
        # A local tracking-ref is not publication authority.
        git(root, 'update-ref', 'refs/remotes/origin/main', 'HEAD')
    if case == 'registry-missing':
        (root / '.git/shallow').write_text(frozen + '\n')
    args = []
    if case == 'history-incr':
        cache = base / 'zones.sha'
        cache.write_text(frozen + '\n')
        args = ['--incr', cache]
    return root, history_sha, args


def annotation(warning):
    return b'::warning::' + warning.replace(b'%', b'%25').replace(b'\r', b'%0D').replace(b'\n', b'%0A') + b'\n'


def expected(case, old, historical):
    if old.returncode not in (0, 1) or b'NOT_IMPLEMENTED' in old.stderr:
        raise RuntimeError('BASELINE_RUNTIME ' + case + ' ' + repr(old.stderr))
    stdout, stderr = old.stdout, old.stderr
    changed = 0
    lines = []
    for line in stderr.splitlines(keepends=True):
        if (case in HISTORY and line.startswith(b'  FAIL ' + 'коммит вне зоны: '.encode())
                and line[len(b'  FAIL ' + 'коммит вне зоны: '.encode()):].split(b' ', 2)[1:2] == [historical[:8].encode()]):
            warning = WARNING_PREFIX + line[len(b'  FAIL '):].rstrip(b'\n') + WARNING_REMAINDER
            lines.append(warning + b'\n')
            stdout += annotation(warning)
            changed += 1
        else:
            lines.append(line)
    if case in HISTORY and changed == 0:
        raise RuntimeError('EMPTY_HISTORY_ORACLE ' + case + ' ' + repr(old.stderr))
    stderr = b''.join(lines)
    rc = int(any(line.startswith((b'  FAIL ', 'ОТКАЗ:'.encode())) for line in stderr.splitlines()))
    # Unchanged negative controls include failures outside bad(), such as shallow registry.
    if not changed:
        rc = old.returncode
    if case in ('fresh-zone', 'fresh-parent-zone', 'fresh-mint-invalid', 'unknown-origin', 'stale-tracking-ref'):
        if rc != 1 or 'коммит вне зоны: '.encode() not in stderr:
            raise RuntimeError('INVALID_FRESH_CONTROL ' + case)
    if case == 'registry-missing' and (rc != 1 or 'реестр заморозок'.encode() not in stderr):
        raise RuntimeError('INVALID_REGISTRY_CONTROL')
    if case == 'history-no-declaration' and rc != 1:
        raise RuntimeError('INVALID_DECLARATION_CONTROL')
    return rc, stdout, stderr


def exercise(base, tools, text, cases):
    subject = tools / 'scripts/check_zones.sh'
    baseline = run(['git', '-C', ROOT, 'show', BASE + ':scripts/check_zones.sh'])
    if baseline.returncode:
        raise RuntimeError('PINNED_SUBJECT_MISSING')
    results = {}
    for case in cases:
        cell = base / case
        cell.mkdir()
        root, historical, args = world(cell, case)
        subject.write_bytes(baseline.stdout)
        old = run(['bash', subject, *args, root], cwd=root)
        # --incr may advance cache: restore the input, not its post-subject state.
        if args:
            args[1].write_text(git(root, 'rev-parse', 'frozen/contracts/001/1^{commit}') + '\n')
        want = expected(case, old, historical)
        cache_want = None
        if args:
            cache_want = (git(root, 'rev-parse', 'HEAD') + '\n').encode() if want[0] == 0 else args[1].read_bytes()
        before = state(root)
        if case in ('history-future-tags', 'fresh-future-tags'):
            # Installation refs are deliberately irrelevant to the subject world.
            git(tools, 'init', '-q', '-b', 'main')
            put(tools, '.gitignore', '*\n')
            git(tools, 'add', '-f', '.gitignore')
            git(tools, 'commit', '-q', '--allow-empty', '-m', 'installation refs')
            git(tools, 'tag', '-f', '-a', 'frozen/contracts/001/2', '-m', 'later own version')
            git(tools, 'tag', '-f', '-a', 'frozen/contracts/777/1', '-m', 'foreign freeze')
        subject.write_text(text)
        got = run(['bash', subject, *args, root], cwd=root)
        same = before == state(root)
        if args:
            same = same and args[1].read_bytes() == cache_want
        ok = (got.returncode, got.stdout, got.stderr) == want and same
        results[case] = ok
        print(('OK ' if ok else 'RED ') + case + ' rc=' + str(got.returncode)
              + ' expected=' + str(want[0]) + ' EFFECT=' + str(same), flush=True)
        if not ok:
            print('EXPECTED_STDOUT', repr(want[1]), 'ACTUAL_STDOUT', repr(got.stdout), flush=True)
            print('EXPECTED_STDERR', repr(want[2]), 'ACTUAL_STDERR', repr(got.stderr), flush=True)
        if got.returncode not in (0, 1) or b'NOT_IMPLEMENTED' in got.stderr:
            raise RuntimeError('SUBJECT_RUNTIME ' + case + ' ' + repr(got.stderr))
    return results


def syntax():
    for path in HERE.glob('*.py'):
        compile(path.read_bytes(), str(path), 'exec')
    original = run(['git', '-C', ROOT, 'show', BASE + ':scripts/check_zones.sh'])
    if original.returncode:
        raise RuntimeError('PINNED_SUBJECT_MISSING')
    honest = model.honest(original.stdout.decode())
    for text in [honest, *(model.mutate(honest, name) for name in model.LINKS)]:
        checked = subprocess.run(['bash', '-n'], input=text.encode(), capture_output=True, env=env())
        if checked.returncode:
            sys.stderr.buffer.write(checked.stderr)
            return checked.returncode
    p = run(['bash', ROOT / 'scripts/validate_std.sh', 'bash', HERE / 'red_sh7_b_241.sh'])
    sys.stdout.buffer.write(p.stdout)
    sys.stderr.buffer.write(p.stderr)
    return p.returncode


def main():
    parser = argparse.ArgumentParser()
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument('--repo', type=Path)
    modes.add_argument('--model', action='store_true')
    modes.add_argument('--stabs', action='store_true')
    modes.add_argument('--catalog', action='store_true')
    modes.add_argument('--sintaksis', action='store_true')
    args = parser.parse_args()
    if len(set(CASES)) != len(CASES) or not CASES:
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
    # All scratch writes remain inside this assigned copy; independent .git per world.
    scratch = ROOT / 'tmp'
    scratch.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='sh7-b-241-', dir=scratch) as name:
        base = Path(name)
        tools = install(base)
        original = (tools / 'scripts/check_zones.sh').read_text()
        honest = model.honest(original)
        if args.stabs:
            control = base / 'control'
            control.mkdir()
            results = exercise(control, tools, honest, CASES)
            if not all(results.values()):
                raise RuntimeError('HONEST_CONTROL_RED')
            alive = 0
            for name, (red, green) in model.LINKS.items():
                branch = base / name
                branch.mkdir()
                results = exercise(branch, tools, model.mutate(honest, name), (red, green))
                killed = not results[red] and results[green]
                print('STAB', name, 'NAMED_RED', not results[red], 'HONEST_NEIGHBOR', results[green], flush=True)
                alive += not killed
            print('STABY', len(model.LINKS), 'ZHIVYH', alive)
            return int(alive != 0)
        candidate = (args.repo.resolve() / 'scripts/check_zones.sh').read_text() if args.repo else honest
        results = exercise(base, tools, candidate, CASES)
        red = sum(not ok for ok in results.values())
        print('KLETKI', len(results), 'KRASNYH', red)
        return int(red != 0)


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError, tarfile.TarError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        sys.exit(2)
