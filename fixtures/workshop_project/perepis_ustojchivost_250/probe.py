#!/usr/bin/env python3
"""250: real context CLI, controlled Git refs, in-memory expectations."""
import argparse
import ast
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import types
import build

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CELLS = ('clean', 'new-unrelated', 'new-overlap-missing', 'new-overlap-declared',
         'declaration-comment', 'declaration-other-path', 'old-deleted', 'old-rewritten',
         'own-later', 'future-pair', 'honest-write', 'frozen-block-changed',
         'author-with-space', 'author-with-space-declared',
         'author-unicode', 'author-unicode-declared',
         'multi-path-unicode', 'multi-path-unicode-declared')
GRAMMAR_NEGATIVE = {'author-with-space', 'author-unicode', 'multi-path-unicode'}
NEGATIVE = {'new-overlap-missing', 'declaration-comment', 'declaration-other-path',
            'old-deleted', 'old-rewritten', 'frozen-block-changed'} | GRAMMAR_NEGATIVE


def run(argv, cwd):
    env = dict(os.environ, GIT_CONFIG_GLOBAL='/dev/null', GIT_CONFIG_SYSTEM='/dev/null',
               GIT_CEILING_DIRECTORIES=str(ROOT / 'tmp'), PYTHONDONTWRITEBYTECODE='1')
    for key in ('GIT_DIR', 'GIT_WORK_TREE', 'GIT_INDEX_FILE', 'GIT_OBJECT_DIRECTORY',
                'GIT_ALTERNATE_OBJECT_DIRECTORIES'):
        env.pop(key, None)
    return subprocess.run([str(x) for x in argv], cwd=cwd, env=env,
                          capture_output=True, timeout=90)


def git(root, *args):
    result = run(['git', '-C', root, '-c', 'user.name=architect', '-c',
                  'user.email=architect@dev-harness.local', '-c', 'commit.gpgsign=false',
                  '-c', 'core.hooksPath=/dev/null', *args], root)
    if result.returncode:
        raise RuntimeError('GIT_WORLD ' + result.stderr.decode())
    return result.stdout.decode().strip()


def put(root, path, text):
    dest = root / path
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(text)


def freeze(root, number, version, zone, declaration='', author='implementer'):
    path = 'contracts/' + number + ('-zakryt-spawn.md' if number == '235' else '-world.md')
    body = '# Controlled contract ' + number + '\nЗОНА ' + author + ': ' + zone + '\n' + declaration + '\n'
    if number == '235':
        body += '<!-- BEGIN FROZEN CENSUS -->\nhistorical canonical block\n<!-- END FROZEN CENSUS -->\n'
    put(root, path, body)
    git(root, 'add', '--', path)
    git(root, 'commit', '-qm', 'world ' + number + '/' + version)
    git(root, 'tag', 'frozen/contracts/' + number + '/' + version)


def fingerprint(root):
    files = tuple((str(p.relative_to(root)), hashlib.sha256(p.read_bytes()).hexdigest())
                  for p in sorted(root.rglob('*')) if p.is_file() and '.git' not in p.relative_to(root).parts)
    index = root / '.git/index'
    return files, git(root, 'show-ref'), index.read_bytes()


def cell(source, name):
    (ROOT / 'tmp').mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='perepis250-', dir=ROOT / 'tmp') as tmp:
        root = Path(tmp)
        git(root, 'init', '-q', '--template=')
        put(root, build.SUBJECT, source)
        freeze(root, '018', '1', 'scripts/check_closed_subject.sh')
        freeze(root, '235', '1', 'scripts/check_closed_subject.sh')
        command = ['python3', '-B', root / build.SUBJECT]
        expected_stdout = b'FROZEN_SOURCES=2 INTERSECTIONS=2\n'
        initial = run(command + ['--write'], root)
        if initial.returncode or initial.stderr or initial.stdout != expected_stdout:
            raise RuntimeError('SETUP_WRITE ' + initial.stderr.decode())
        expected_rc = 1 if name in NEGATIVE else 0
        zone = 'scripts/check_closed_subject.sh'
        correct = 'ПЕРЕСЕЧЕНИЕ implementer: ' + zone + ' — 235 только новый предмет; остальное неизменно'
        if name == 'new-unrelated':
            freeze(root, '812', '1', 'scripts/unrelated_812.sh')
        elif name in ('new-overlap-missing', 'new-overlap-declared', 'declaration-comment',
                      'declaration-other-path', 'future-pair', 'honest-write'):
            declaration = correct
            if name == 'new-overlap-missing':
                declaration = ''
            elif name == 'declaration-comment':
                declaration = '# ' + correct
            elif name == 'declaration-other-path':
                declaration = correct.replace(zone, zone + '.other')
            freeze(root, '812', '1', zone, declaration)
        elif name.startswith(('author-', 'multi-path-')):
            author = 'Alex Smith' if name.startswith('author-with-space') else 'Алексей Smith.👩'
            if name.startswith('multi-path-'):
                zone += '/раздел.λ'
            declaration = ('ПЕРЕСЕЧЕНИЕ ' + author + ': ' + zone
                           + ' — 235 только новый предмет; остальное неизменно')
            paths = 'scripts/сосед.sh ' + zone if name.startswith('multi-path-') else zone
            freeze(root, '812', '1', paths,
                   declaration if name.endswith('-declared') else '', author)
        if name in ('own-later', 'future-pair'):
            git(root, 'commit', '--allow-empty', '-qm', 'later own version')
            git(root, 'tag', 'frozen/contracts/235/9')
        elif name == 'old-deleted':
            git(root, 'tag', '-d', 'frozen/contracts/018/1')
        elif name == 'old-rewritten':
            git(root, 'commit', '--allow-empty', '-qm', 'different commit same count and zones')
            git(root, 'tag', '-f', 'frozen/contracts/018/1')
        elif name == 'frozen-block-changed':
            path = root / 'contracts/235-zakryt-spawn.md'
            path.write_text(path.read_text().replace('historical canonical block', 'changed block'))
        if name == 'honest-write':
            expected_stdout = b'FROZEN_SOURCES=3 INTERSECTIONS=3\n'
            result = run(command + ['--write'], root)
            if result.returncode or result.stderr or result.stdout != expected_stdout:
                raise RuntimeError('HONEST_WRITE ' + result.stderr.decode())
        before = fingerprint(root)
        result = run(command, root)
        after = fingerprint(root)
        stderr = result.stderr.decode('utf-8', 'strict')
        if result.returncode not in (0, 1):
            raise RuntimeError('SUBJECT_TOOL_FAILURE ' + stderr)
        if result.returncode == 1:
            final = stderr.splitlines()[-1] if stderr else ''
            reasons = ('frozen context drift', 'intersection drift', 'frozen contract intersection drift',
                       'SNAPSHOT_TAG_CHANGED ', 'NEW_INTERSECTION_MISSING ', 'TAG_COUNT_CHANGED')
            if not any(final.startswith('AssertionError: ' + reason) for reason in reasons):
                raise RuntimeError('SUBJECT_TOOL_FAILURE ' + stderr)
        channels = (result.stdout == (b'' if expected_rc else expected_stdout)
                    and (bool(stderr) if expected_rc else stderr == ''))
        if name in GRAMMAR_NEGATIVE:
            channels = channels and stderr.splitlines()[-1:] == [
                'AssertionError: NEW_INTERSECTION_MISSING frozen/contracts/812/1 ' + zone]
        ok = result.returncode == expected_rc and channels and before == after
        return ok, {'cell': name, 'expected': expected_rc, 'rc': result.returncode,
                    'stdout': result.stdout.decode(), 'stderr': stderr, 'unchanged': before == after}


def exercise(source, selected=None):
    results = [cell(source, name) for name in (selected or CELLS)]
    for ok, row in results:
        print(('GREEN' if ok else 'RED'), row['cell'], json.dumps(row, ensure_ascii=False))
    print('CELLS', len(results), 'FAILURES', sum(not ok for ok, _ in results))
    return int(any(not ok for ok, _ in results))


def baseline():
    result = run(['git', '-C', ROOT, 'show', build.BASE + ':' + build.SUBJECT], ROOT)
    if result.returncode:
        raise RuntimeError('PINNED_BASE_MISSING ' + result.stderr.decode())
    return result.stdout.decode()


def reproduce_author():
    """Replay the critic's conformant input against the named old and new models."""
    previous = '56e33d8206b413c0963a3e7d79436bf941cfe7ad'
    path = str(HERE.relative_to(ROOT) / 'build.py')
    result = run(['git', '-C', ROOT, 'show', previous + ':' + path], ROOT)
    if result.returncode:
        raise RuntimeError('PRIOR_MODEL_MISSING ' + result.stderr.decode())
    old = types.ModuleType('prior_model_250')
    exec(compile(result.stdout.decode(), previous + ':' + path, 'exec'), old.__dict__)
    before_ok, before = cell(old.model(baseline()), 'author-with-space')
    after_ok, after = cell(build.model(baseline()), 'author-with-space')
    print('BEFORE', json.dumps(before, ensure_ascii=False))
    print('AFTER', json.dumps(after, ensure_ascii=False))
    return int(not (not before_ok and before['rc'] == 0 and before['unchanged']
                    and after_ok and after['rc'] == 1))


def main():
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--model', action='store_true')
    mode.add_argument('--repo', type=Path)
    mode.add_argument('--stabs', action='store_true')
    mode.add_argument('--catalog', action='store_true')
    mode.add_argument('--sintaksis', action='store_true')
    mode.add_argument('--repro-author', action='store_true')
    parser.add_argument('--case', choices=CELLS)
    args = parser.parse_args()
    if args.repro_author:
        return reproduce_author()
    if args.catalog:
        print('CELLS', len(CELLS), 'STABS', len(build.LINKS))
        for name in CELLS:
            print('CELL', name)
        for name, pair in build.LINKS.items():
            assert all(x in CELLS for x in pair)
            print('LINK', name, *pair)
        return 0
    if args.sintaksis:
        for path in HERE.glob('*.py'):
            ast.parse(path.read_text(), filename=str(path))
        runner = HERE / 'red_perepis_250.sh'
        for command in (['bash', '-n', runner],
                        [os.environ.get('VALIDATE_STD_SHELLCHECK', 'shellcheck'), runner]):
            result = run(command, ROOT)
            if result.returncode:
                raise RuntimeError('SYNTAX ' + result.stderr.decode() + result.stdout.decode())
        compile(build.model(baseline()), build.SUBJECT, 'exec')
        print('SYNTAX 0')
        return 0
    if args.repo:
        return exercise((args.repo.resolve() / build.SUBJECT).read_text(), [args.case] if args.case else None)
    honest = build.model(baseline())
    if args.model:
        return exercise(honest, [args.case] if args.case else None)
    if exercise(honest):
        raise RuntimeError('HONEST_CONTROL_FAILED')
    alive = 0
    for name, (red, neighbor) in build.LINKS.items():
        mutant = build.model(baseline(), name)
        neighbor_ok, _ = cell(mutant, neighbor)
        red_ok, row = cell(mutant, red)
        caught = neighbor_ok and not red_ok and row['rc'] == 0 and row['unchanged']
        print('STAB', name, 'NAMED_RED', caught, 'HONEST_NEIGHBOR', neighbor_ok)
        alive += not caught
    print('STABS', len(build.LINKS), 'ЖИВЫХ', alive)
    return int(bool(alive))


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        sys.exit(2)
