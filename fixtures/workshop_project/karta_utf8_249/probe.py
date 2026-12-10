#!/usr/bin/env python3
"""249: real Git worlds and installed CLI; all expectations precede the subject."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

from build import BASE, LINKS, install

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CELLS = ('clean-direct', 'clean-reference', 'history-8191', 'history-8192',
         'history-file', 'current-head', 'current-file', 'current-map',
         'historical-still-head', 'missing-reference', 'changed-reference',
         'registry-invalid', 'phase-isolation', 'future-tags',
         'moved-to-other-subdir', 'moved-to-sibling-subdir', 'history-subdir-absent')
PREFIX = 'ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED '
MOVED = ('moved-to-other-subdir', 'moved-to-sibling-subdir')
SUBDIR = MOVED + ('history-subdir-absent',)


def run(argv, cwd=None):
    return subprocess.run([str(x) for x in argv], cwd=cwd, capture_output=True, timeout=120)


def git(repo, *args):
    p = run(['git', '-C', repo, *args])
    if p.returncode:
        raise RuntimeError('GIT_WORLD ' + p.stderr.decode(errors='replace'))
    return p.stdout.decode().strip()


def commit(repo):
    git(repo, 'add', '.')
    git(repo, '-c', 'user.name=critic', '-c', 'user.email=critic@fixture.local',
        'commit', '-qm', 'fixture')
    return git(repo, 'rev-parse', 'HEAD')


def verdict(call, link=None):
    return ('accept\nOBJECT=' + 'a' * 40 + '\nСУД: repo=fixture; предмет=249; роль=critic; '
            + f'вызов={call}; сессия=Fixture{call}\n\n## Карта классов\n\n'
            + ''.join(f'К-{i:02}: ' + (f'без изменений с вызова {link}.' if link else
                                      'блок — контроль' if i == 2 else 'чисто — контроль')
                      + '\n' for i in range(1, 18)))


def broken(call=7, size=8192):
    head = verdict(call).encode()
    return head + b'x' * (size - len(head) - 1) + b'\xd1'


def execute(installation, scratch, name):
    repo = scratch / name
    repo.mkdir()
    git(repo, 'init', '-q')
    directory = repo / 'verdicts/critic'
    directory.mkdir(parents=True)
    if name in SUBDIR:
        directory /= 'sub'
        directory.mkdir()
    source = directory / 'contracts-249-v1-vyzov1.md'
    source.write_text(verdict(7 if name == 'missing-reference' else 1))
    commit(repo)
    warning = None
    if name.startswith('history-') or name in ('missing-reference', 'historical-still-head', 'future-tags') + MOVED:
        hist = directory / 'contracts-249-v1-broken.md'
        size = 8191 if name == 'history-8191' else 8192
        raw = broken(1 if name == 'missing-reference' else 7, size)
        if name == 'missing-reference':
            source.unlink()
            commit(repo)
        hist.write_bytes(raw)
        sha = commit(repo)
        blob = git(repo, 'rev-parse', 'HEAD:' + hist.relative_to(repo).as_posix())
        warning = {'commit': sha, 'path': hist.relative_to(repo).as_posix(), 'blob': blob}
        if name in MOVED:
            target = repo / 'verdicts/critic'
            if name == 'moved-to-sibling-subdir':
                target /= 'sibling'
                target.mkdir()
            hist.rename(target / 'moved.md')
            commit(repo)
        elif name != 'historical-still-head':
            hist.unlink()
            commit(repo)
    if name == 'registry-invalid':
        blob = git(repo, 'rev-parse', 'HEAD:verdicts/critic/' + source.name)
        policy = installation / 'registry/karta-exceptions.json'
        data = json.loads(policy.read_text())
        data['exceptions'].append({'blob': blob, 'call': '1',
            'map': [f'К-{i:02}: блок — подмена' for i in range(1, 18)],
            'reason': 'fixture', 'author': 'architect', 'date': '2026-12-10', 'owner_ref': 'R-9999'})
        policy.write_text(json.dumps(data, ensure_ascii=False))
    if name == 'phase-isolation':
        source.rename(directory / 'contracts-249-v2-vyzov1.md')
        # Remove the v1 source from reachable history, not merely from HEAD.
        repo2 = scratch / (name + '-isolated')
        repo2.mkdir()
        git(repo2, 'init', '-q')
        target = repo2 / 'verdicts/critic'
        target.mkdir(parents=True)
        (target / 'contracts-249-v2-vyzov1.md').write_text(verdict(1))
        commit(repo2)
        repo, directory = repo2, target
    current = directory / 'contracts-249-v1-vyzov2.md'
    text = verdict(2, None if name in ('clean-direct', 'current-map') else
                   99 if name == 'changed-reference' else 1).encode()
    if name in ('current-head', 'current-file'):
        # Byte-identical to history-8192: only placement/currentness changes.
        text = broken()
    if name == 'current-map':
        text = text.replace('контроль'.encode(), b'\xff', 1)
    if name == 'current-file':
        current.write_text(verdict(2))
        commit(repo)
        current.write_bytes(text)  # genuine uncommitted candidate, unlike HEAD
    else:
        current.write_bytes(text)
        commit(repo)
    before = (git(repo, 'rev-parse', 'HEAD'), git(repo, 'write-tree'), current.read_bytes())
    rel = current.relative_to(repo).as_posix()
    content = name in ('history-file', 'current-file')
    argv = ['bash', installation / 'scripts/check_verdict_karta.sh', repo]
    if content:
        argv.append('--file')
    argv.append(rel)
    expected_rc = 1 if name in ('current-head', 'current-file', 'current-map', 'historical-still-head',
                                'missing-reference', 'changed-reference', 'registry-invalid', 'phase-isolation') + MOVED else 0
    expected_stdout = b'' if expected_rc else 'КАРТА: 17/17 зелёный\n'.encode()
    expected_map = ''.join(f'К-{i:02}\t' + ('блок' if i == 2 else 'чисто') + '\n'
                           for i in range(1, 18)).encode()
    result = run(argv)
    errors = []
    if result.returncode != expected_rc or result.stdout != expected_stdout:
        errors.append('RESULT')
    stderr = result.stderr.decode('utf-8', 'replace')
    if any(token in stderr for token in ('Traceback', 'unbound variable', 'NOT_IMPLEMENTED:', 'VALIDATOR_PINS:')):
        raise RuntimeError('SUBJECT_TOOL_FAILURE ' + stderr)
    warnings = []
    for line in stderr.splitlines():
        if line.startswith(PREFIX):
            record = json.loads(line[len(PREFIX):])
            warnings.append(record)
    should_warn = warning is not None and name not in ('historical-still-head',) + MOVED
    if should_warn:
        if len(warnings) != 1 or any(warnings[0].get(k) != v for k, v in warning.items()) \
                or not warnings[0].get('reason', '').startswith('blob не UTF-8: '):
            errors.append('WARNING_ACCOUNTING')
    elif warnings:
        errors.append('UNEXPECTED_SKIP')
    details = '\n'.join(line for line in stderr.splitlines() if not line.startswith(PREFIX))
    if expected_rc:
        reason = ('отсутствует вызов 1' if name in ('missing-reference', 'phase-isolation') else
                  'отсутствует вызов 99' if name == 'changed-reference' else
                  'normalization differs' if name == 'registry-invalid' else 'KARTA_REGISTRY_INVALID')
        if not details.startswith('ОТКАЗ: ') or reason not in details:
            errors.append('REFUSAL_REASON')
    elif details:
        errors.append('STDERR')
    if not expected_rc:
        api = run(['bash', '-uc',
                   'source "$1"; t="$(karta_tekst_bloha "$2" "$3")" || exit $?; '
                   'karta_proverit "$t" "$2" "$4" --content',
                   'karta249', installation / 'scripts/lib_karta_sdachi.sh', repo,
                   git(repo, 'rev-parse', 'HEAD:' + rel), rel])
        if api.returncode != 0 or api.stdout != expected_map or api.stderr != result.stderr:
            errors.append('FULL_RESOLVED_MAP')
    if before != (git(repo, 'rev-parse', 'HEAD'), git(repo, 'write-tree'), current.read_bytes()):
        errors.append('SIDE_EFFECT')
    if name == 'future-tags':
        # Product refs are controlled; installation is pinned independently to BASE.
        git(repo, 'tag', 'frozen/contracts/249/99')
        git(repo, 'tag', 'frozen/contracts/998/99')
        again = run(argv)
        if (result.returncode, result.stdout, result.stderr) != (again.returncode, again.stdout, again.stderr):
            errors.append('FUTURE_REFS')
    if errors:
        print('RED', name, ','.join(errors), 'rc=', result.returncode,
              'stdout=', repr(result.stdout), 'stderr=', repr(result.stderr))
    else:
        print('OK', name, 'rc=', result.returncode, 'reason=', reason if expected_rc else 'accepted')
    return not errors


def suite(repo, model, selected=None, stab=None):
    with tempfile.TemporaryDirectory(prefix='karta249-', dir=ROOT / 'tmp') as tmp:
        scratch = Path(tmp)
        failures = []
        for name in selected or CELLS:
            installation = scratch / ('installation-' + name)
            install(repo, installation, model, stab)
            if not execute(installation, scratch, name):
                failures.append(name)
        return failures


def main():
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group(required=True)
    for arg in ('model', 'stabs', 'catalog', 'sintaksis'):
        group.add_argument('--' + arg, action='store_true')
    group.add_argument('--repo', type=Path)
    parser.add_argument('--case', choices=CELLS)
    args = parser.parse_args()
    (ROOT / 'tmp').mkdir(exist_ok=True)
    if args.catalog:
        print('CELLS', len(CELLS), 'STABS', len(LINKS))
        for key, pair in LINKS.items():
            print('LINK', key, *pair)
        return 0
    if args.sintaksis:
        for path in HERE.glob('*.py'):
            compile(path.read_text(), str(path), 'exec')
        shell = HERE / 'red_karta_utf8_249.sh'
        subprocess.run(['bash', '-n', str(shell)], check=True)
        subprocess.run([os.environ['VALIDATE_STD_SHELLCHECK'], str(shell)], check=True)
        print('SYNTAX 0')
        return 0
    if args.stabs:
        if suite(ROOT, True):
            raise RuntimeError('HONEST_CONTROL_RED')
        live = 0
        for stab, (red, neighbor) in LINKS.items():
            failures = suite(ROOT, True, (red, neighbor), stab)
            caught = red in failures and neighbor not in failures
            print('STAB', stab, 'NAMED_RED', red in failures, 'HONEST_NEIGHBOR', neighbor not in failures)
            live += not caught
        print('STABS', len(LINKS), 'ЖИВЫХ', live)
        return int(bool(live))
    failures = suite((args.repo or ROOT).resolve(), args.model, (args.case,) if args.case else None)
    print('CELLS', 1 if args.case else len(CELLS), 'FAILURES', len(failures), 'RED_CELLS', ','.join(failures))
    return int(bool(failures))


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, RuntimeError, ValueError, subprocess.SubprocessError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        sys.exit(2)
