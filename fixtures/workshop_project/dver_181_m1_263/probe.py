#!/usr/bin/env python3
"""263: real public doors, private Git DAGs, full output and immutable oracle."""
import argparse
import ast
import importlib.util
import io
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile
import tempfile

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE))
import reference


def legacy_ci(tools, scratch):
    """Run every existing 181 CI case against this exact candidate library."""
    directory = HERE.parent / 'remont_dverej_181'
    sys.path.insert(0, str(directory))
    spec = importlib.util.spec_from_file_location('legacy181', directory / 'probe.py')
    old = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(old)
    # Existing builders and public doors; installation dependencies stay pinned.
    old.ROOT = tools
    old.done.ROOT = tools
    candidate = {name: (tools / 'scripts' / name).read_bytes() for name in old.NAMES}
    count = len(old.CASES)
    if not count:
        raise RuntimeError('EMPTY_LEGACY_CATALOG')
    errors = old.suite(candidate, old.CASES, scratch)
    print(('RED' if errors else 'GREEN'), 'legacy-ci-181',
          'KLETKI', count, 'KRASNYH', errors, flush=True)
    return errors == 0, False

BASE = '781fd8febc772e3565e47684d73870bf66bf0560'
LIB = 'scripts/lib_karta_sdachi.sh'
# Each shape runs at both existing CLI consumers; no union-case credit.
SHAPES = ('same', 'rename', 'single', 'judge', 'object', 'missing', 'duplicate',
          'fork', 'same-commit', 'empty', 'cr', 'unknown', 'copy', 'email',
          'equal-fail', 'equal-cr', 'phase', 'merged-copy', 'three')
CELLS = tuple(shape + '-' + door for shape in SHAPES for door in ('karta', 'sdacha'))
CELLS += ('later-fail-empty-sdacha', 'later-fail-closed-sdacha',
          'prior-fail-empty-sdacha', 'prior-fail-closed-sdacha', 'legacy-ci-181')
MULTI_SHAPES = ('multi-call-equal-only', 'multi-call-equal-then-changed',
                'multi-call-changed-and-equal', 'multi-call-changed-only')
HISTORY_NAMES = {
    'ascii': 'plain', 'lf': 'bad\nname', 'tab': 'bad\tname',
    'space': 'bad name', 'cyrillic': 'имя', 'quote': 'bad"name',
    'leading-dash': '-contracts-777-v1-name.md',
}
REGRESSION_SHAPES = MULTI_SHAPES + tuple(
    'history-' + mode + '-' + spelling
    for mode in ('honest', 'hostile') for spelling in HISTORY_NAMES)
REGRESSION_SHAPES += tuple('history-hostile-ref-' + spelling for spelling in ('ascii', 'lf'))
CELLS += tuple(shape + '-' + door for shape in REGRESSION_SHAPES for door in ('karta', 'sdacha'))


def environment():
    env = {k: v for k, v in os.environ.items()
           if not k.startswith(('GIT_', 'HARNESS_PROJECT_', 'SDACHA_'))}
    env.update(GIT_CONFIG_GLOBAL='/dev/null', GIT_CONFIG_SYSTEM='/dev/null')
    return env


def run(argv, cwd=None):
    return subprocess.run([str(x) for x in argv], cwd=cwd, env=environment(),
                          capture_output=True, timeout=90)


def git(root, *args):
    p = run(['git', '-C', root, '-c', 'core.hooksPath=/dev/null',
             '-c', 'user.name=architect', '-c', 'user.email=architect@dev-harness.local',
             '-c', 'commit.gpgsign=false', *args])
    if p.returncode:
        raise RuntimeError('GIT ' + repr(args) + repr(p.stderr))
    return p.stdout.decode().strip()


def put(root, path, text):
    target = root / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(text.encode())


def commit(root, message, author='critic-a <judge@local>'):
    git(root, 'add', '-A')
    git(root, 'commit', '-q', '--allow-empty', '--author', author, '-m', message)
    return git(root, 'rev-parse', 'HEAD')


def state(root):
    files = tuple((str(p.relative_to(root)), p.read_bytes())
                  for p in sorted(root.rglob('*'))
                  if p.is_file() and '.git' not in p.relative_to(root).parts)
    return files, git(root, 'rev-parse', 'HEAD'), git(root, 'show-ref'), (root / '.git/index').read_bytes()


def verdict(obj, first='FAIL', block=2, call=1, note='judgment'):
    return '\n'.join([first, 'OBJECT=' + obj,
        'СУД: предмет=777; роль=critic; вызов=' + str(call) + '/5',
        '', '## Карта классов'] + [
        'К-%02d: %s — вход: %s' % (k, 'блок' if k == block else 'чисто', note)
        for k in range(1, 18)]) + '\n'


def sheet(path, closed):
    return '\n'.join(['ПРЕДЫДУЩИЙ ВЕРДИКТ: ' + path, '', '## Двери',
        '- run · bash scripts/ok.sh · 0 · 0', '', '## Карта классов'] + [
        '- К-%02d · чисто · вход: собственный Git-мир 263 · - · -' % k for k in range(1, 18)] +
        ['', '## Дельта'] + ['- К-%02d · клетка · bash scripts/ok.sh · 0 · 0' % k for k in closed]) + '\n'


def expected(kind, door, current, closed=0):
    if kind == 'green':
        text = ('КАРТА: 17/17 зелёный\n' if door == 'karta' else
                'СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=%d)\n' % closed)
        return 0, text.encode(), b''
    if kind == 'ambiguous':
        prefix = current + ': ' if door == 'karta' else 'предыдущий вердикт: '
        return 1, b'', ('ОТКАЗ: ' + prefix + 'неоднозначный вызов 1\n').encode()
    if kind == 'missing':
        prefix = current + ': ' if door == 'karta' else 'предыдущий вердикт: '
        return 1, b'', ('ОТКАЗ: ' + prefix + 'отсутствует вызов 1 (К-01)\n').encode()
    if kind == 'last-ambiguous':
        return 1, b'', 'ОТКАЗ: последний FAIL: неоднозначный вызов 1\n'.encode()
    if kind.startswith('block'):
        return 1, b'', ('ОТКАЗ: блок К-%02d предыдущего вердикта не закрыт в «## Дельта»\n' % int(kind[5:])).encode()
    raise ValueError(kind)


def regression_cell(base, tools, name, wrong):
    """Adv263a worlds: real introducing commits, unchanged public consumers."""
    shape, door = name.rsplit('-', 1)
    root = base / 'subject'
    root.mkdir()
    git(root, 'init', '-q', '-b', 'main')
    put(root, 'contracts/777-work.md', 'СДАЧА: sdacha.md\n')
    put(root, 'scripts/ok.sh', '#!/usr/bin/env bash\nexit 0\n')
    obj = commit(root, 'world', 'architect <architect@dev-harness.local>')
    prefix = 'verdicts/critic/contracts-777-v1-'
    current = prefix + 'current.md'
    kind = 'green'
    if shape in MULTI_SHAPES:
        if shape != 'multi-call-changed-only':
            put(root, prefix + 'equal-old.md', verdict(obj, first='accept', block=0, note='first'))
            commit(root, 'equal-old')
            put(root, prefix + 'equal-new.md', verdict(obj, first='accept', block=0, note='second'))
            commit(root, 'equal-new')
        if shape != 'multi-call-equal-only':
            put(root, prefix + 'changed.md', verdict(obj, block=0, call=2))
            commit(root, 'changed-old')
            put(root, prefix + 'changed.md', verdict(obj, first='accept', block=0, call=2))
            commit(root, 'changed-new')
        # Both mixed cases reproduce attack263c's DAG; the second references
        # the changed pair as well, so it cannot pass by ignoring that call.
        ref = 2 if shape in ('multi-call-changed-only', 'multi-call-changed-and-equal') else 1
        call = 3
    else:
        mode, spelling = next(
            (mode, spelling) for mode in ('honest', 'hostile', 'hostile-ref')
            for spelling in HISTORY_NAMES if shape == 'history-' + mode + '-' + spelling)
        path = (prefix + HISTORY_NAMES[spelling] + '.md' if spelling != 'leading-dash'
                else 'verdicts/critic/' + HISTORY_NAMES[spelling])
        put(root, path, verdict(obj))
        commit(root, 'FAIL', 'critic-a <a@local>')
        put(root, path, verdict(obj, first='accept', block=0))
        commit(root, 'accept', ('critic-a' if mode == 'honest' else 'critic-b') + ' <b@local>')
        ref = 1 if mode in ('honest', 'hostile-ref') else None
        call = 2
        if mode == 'hostile-ref':
            kind = 'ambiguous'
        elif mode == 'hostile' and door == 'sdacha':
            kind = 'last-ambiguous'
    cur = verdict(obj, first='accept', block=0, call=call, note='current')
    if ref is not None:
        cur = cur.replace('К-01: чисто — вход: current', 'К-01: без изменений с вызова ' + str(ref))
    put(root, current, cur)
    put(root, 'sdacha.md', sheet(current, ()))
    commit(root, 'current', 'architect <architect@dev-harness.local>')
    return observe(root, tools, name, door, current, kind, (), wrong)


def cell(base, tools, name, wrong=None):
    door = name.rsplit('-', 1)[1]
    shape = name[:-(len(door) + 1)]
    if shape in REGRESSION_SHAPES:
        return regression_cell(base, tools, name, wrong)
    root = base / 'subject'
    root.mkdir()
    git(root, 'init', '-q', '-b', 'main')
    put(root, 'contracts/777-work.md', 'СДАЧА: sdacha.md\n')
    put(root, 'scripts/ok.sh', '#!/usr/bin/env bash\nexit 0\n')
    obj = commit(root, 'world', 'architect <architect@dev-harness.local>')
    oldpath = 'verdicts/critic/contracts-777-v1-vyzov1.md'
    newpath = oldpath
    old = verdict(obj)
    new = verdict(obj, first='accept', block=0)
    call = 1
    if shape.startswith('prior-fail'):
        put(root, oldpath, verdict(obj, block=4))
        commit(root, 'separate earlier call')
        call = 2
        oldpath = 'verdicts/critic/contracts-777-v1-vyzov2.md'
        newpath = oldpath
        old, new = verdict(obj, call=2), verdict(obj, first='accept', block=0, call=2)
    if shape in ('rename', 'copy'):
        newpath = 'verdicts/critic/contracts-777-v1-renamed.md'
    if shape == 'phase':
        newpath = 'verdicts/critic/contracts-777-v2-vyzov1.md'
    if shape == 'single':
        old = verdict(obj, first='accept', block=0)
    if shape.startswith('later-fail'):
        old, new = verdict(obj, first='accept', block=0), verdict(obj, block=3)
    if shape in ('equal-fail', 'equal-cr', 'same-commit'):
        new = verdict(obj, block=3, note='revised')
    if shape == 'equal-cr':
        old, new = old.replace('FAIL\n', 'FAIL\r\n', 1), new.replace('FAIL\n', 'FAIL\r\n', 1)
    if shape == 'cr':
        old = old.replace('FAIL\n', 'FAIL\r\n', 1)
    if shape == 'empty':
        old = old.replace('FAIL\n', '\n', 1)
    if shape == 'unknown':
        old = old.replace('FAIL\n', 'reject\n', 1)
    if shape == 'object':
        new = new.replace(obj, 'e' * 40)
    if shape == 'missing':
        old, new = (v.replace('OBJECT=' + obj + '\n', '') for v in (old, new))
    if shape == 'duplicate':
        old, new = (v.replace('OBJECT=' + obj + '\n', ('OBJECT=' + obj + '\n') * 2) for v in (old, new))
    if shape == 'same-commit':
        newpath = 'verdicts/critic/contracts-777-v1-other.md'
        put(root, newpath, new)
    put(root, oldpath, old)
    early = commit(root, 'earlier judgment')
    if shape == 'fork':
        git(root, 'switch', '-q', '-c', 'side', obj)
    if shape != 'single' and shape != 'same-commit':
        if shape == 'rename':
            (root / oldpath).unlink()
        put(root, newpath, new)
        author = ('critic-b <judge@local>' if shape == 'judge' else
                  'critic-a <different@local>' if shape == 'email' else 'critic-a <judge@local>')
        late = commit(root, 'later judgment', author)
        if shape == 'fork':
            p = run(['git', '-C', root, 'merge-base', '--is-ancestor', early, late])
            if p.returncode != 1:
                raise RuntimeError('INVALID_FORK_WORLD')
            git(root, 'switch', '-q', 'main')
            git(root, 'merge', '-q', '--no-ff', '-s', 'ours', 'side', '-m', 'join incomparable judgments')
        if shape == 'merged-copy':
            git(root, 'switch', '-q', '-c', 'side', obj)
            put(root, 'unrelated', 'side\n')
            commit(root, 'other side', 'critic-b <other@local>')
            git(root, 'merge', '-q', '--no-ff', 'main', '-m', 'inherit parent blob')
        if shape == 'three':
            put(root, newpath, verdict(obj, first='accept', block=0, note='third distinct blob'))
            commit(root, 'third judgment')
    current = 'verdicts/critic/contracts-777-v1-current.md'
    cur = verdict(obj, first='accept', block=0, call=call + 1, note='current')
    cur = cur.replace('К-01: чисто — вход: current', 'К-01: без изменений с вызова ' + str(call))
    closed = ((3,) if shape in ('equal-fail', 'later-fail-closed') else
              (2,) if shape == 'phase' else
              (4,) if shape == 'prior-fail-closed' else ())
    put(root, current, cur)
    put(root, 'sdacha.md', sheet(current, closed))
    commit(root, 'current presentation', 'architect <architect@dev-harness.local>')
    rejected = shape in ('judge', 'object', 'missing', 'duplicate', 'fork', 'same-commit',
                         'empty', 'cr', 'unknown', 'copy', 'three')
    kind = ('ambiguous' if rejected else 'block3' if shape == 'later-fail-empty' else
            'block4' if shape == 'prior-fail-empty' else 'green')
    return observe(root, tools, name, door, current, kind, closed, wrong)


def observe(root, tools, name, door, current, kind, closed, wrong):
    want = expected(kind, door, current, len(closed))
    wrong_expected = expected(wrong, door, current, len(closed)) if wrong else None
    # Oracle is complete in memory before the subject. File bytes after the
    # subject are only compared against before, never promoted to expectations.
    before = state(root)
    cmd = (['bash', tools / 'scripts/check_verdict_karta.sh', root, current] if door == 'karta' else
           ['bash', tools / 'scripts/check_sdacha.sh', root, 'contracts/777-work.md', '--run'])
    result = run(cmd, cwd=root)
    if result.returncode not in (0, 1):
        raise RuntimeError('SUBJECT_ENV ' + name + repr(result.stderr))
    actual = result.returncode, result.stdout, result.stderr
    unchanged = state(root) == before
    ok = actual == want and unchanged
    named = wrong_expected is not None and actual == wrong_expected and unchanged
    print(('GREEN ' if ok else 'RED ') + name, json.dumps({
        'rc': result.returncode, 'stdout': result.stdout.decode(), 'stderr': result.stderr.decode(),
        'unchanged': unchanged, 'expected': [want[0], want[1].decode(), want[2].decode()]}, ensure_ascii=False), flush=True)
    return ok, named


def pinned():
    p = run(['git', '-C', ROOT, 'archive', BASE, 'scripts', 'config', 'registry', 'ops/server/validators.tsv'])
    if p.returncode:
        raise RuntimeError('SNAPSHOT_ABSENT ' + BASE)
    return p.stdout


def suite(archive, lib, names, scratch, wrong=None):
    results = []
    with tempfile.TemporaryDirectory(prefix='world263-', dir=scratch) as temporary:
        work = Path(temporary)
        tools = work / 'tools'
        tools.mkdir()
        with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
            tar.extractall(tools, filter='data')
        (tools / LIB).write_bytes(lib)
        for i, name in enumerate(names):
            if name == 'legacy-ci-181':
                results.append(legacy_ci(tools, scratch))
                continue
            base = work / str(i)
            base.mkdir()
            results.append(cell(base, tools, name, wrong))
    return results


def main():
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--repo', type=Path)
    for flag in ('model', 'stabs', 'catalog', 'sintaksis'):
        mode.add_argument('--' + flag, action='store_true')
    parser.add_argument('--case', choices=CELLS)
    args = parser.parse_args()
    if not CELLS or len(CELLS) != len(set(CELLS)):
        raise RuntimeError('EMPTY_OR_DUPLICATE_CATALOG')
    if args.catalog:
        print('CELLS', len(CELLS), 'STABS', len(reference.LINKS))
        print('\n'.join(CELLS))
        return 0
    scratch = Path(os.environ.get('TMPDIR', str(ROOT / 'tmp/dver263')))
    scratch.mkdir(parents=True, exist_ok=True)
    os.environ['TMPDIR'] = str(scratch)
    archive = pinned()
    with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
        original = tar.extractfile(LIB).read()
    honest = reference.repair(original)
    if args.sintaksis:
        for path in HERE.glob('*.py'):
            ast.parse(path.read_bytes(), str(path))
        with tempfile.TemporaryDirectory(dir=scratch) as temp:
            path = Path(temp) / 'reference.sh'
            path.write_bytes(honest)
            for target in (path, HERE / 'red_dver_181_m1_263.sh', HERE / 'check_context.sh'):
                p = run(['bash', ROOT / 'scripts/validate_std.sh', 'bash', target])
                if p.returncode:
                    sys.stdout.buffer.write(p.stdout)
                    sys.stderr.buffer.write(p.stderr)
                    return p.returncode
            for name in reference.LINKS:
                path.write_bytes(reference.mutant(name, original))
                p = run(['bash', '-n', path])
                if p.returncode:
                    sys.stderr.buffer.write(p.stderr)
                    return p.returncode
        print('SYNTAX')
        return 0
    names = (args.case,) if args.case else CELLS
    if args.stabs:
        control = suite(archive, honest, CELLS, scratch)
        if not all(ok for ok, _ in control):
            return 1
        alive = 0
        for name, (red, green, wrong) in reference.LINKS.items():
            lib = reference.mutant(name, original)
            result = suite(archive, lib, (red,), scratch, wrong)[0]
            neighbor = suite(archive, lib, (green,), scratch)[0][0]
            killed = not result[0] and result[1]
            print('STAB', name, 'CONTROL', True, 'NAMED_RED', killed, 'HONEST_NEIGHBOR', neighbor, flush=True)
            alive += not (killed and neighbor)
        print('STABS', len(reference.LINKS), 'ZHIVYH', alive)
        return int(alive != 0)
    candidate = honest if args.model else (args.repo.resolve() / LIB).read_bytes()
    results = suite(archive, candidate, names, scratch)
    failures = sum(not ok for ok, _ in results)
    print('CELLS', len(names), 'FAILURES', failures)
    return int(failures != 0)


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except (OSError, RuntimeError, ValueError, subprocess.SubprocessError, tarfile.TarError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        raise SystemExit(2)
