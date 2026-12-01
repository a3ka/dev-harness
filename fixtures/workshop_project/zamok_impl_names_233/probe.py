#!/usr/bin/env python3
"""233: real --osvobodit, commits and refs; literal oracle held outside each world."""
import argparse
import ast
from dataclasses import dataclass
from datetime import datetime
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BASE = '369ab0e1e84f14a6b510d7aadbde468b66900756'
BASE_SHA256 = '106f0c1b38ac4ee0633a9f5180ede842fdece2f957df17104b8188b3189231c5'
OLD_PATTERN = 'verdicts/"$dir"/contracts-"$1"-v[0-9]*.md'
NEW_PATTERN = OLD_PATTERN + '|verdicts/"$dir"/contracts-"$1"-impl-v[0-9]*.md'
PATH_LINE = '      case "$path" in ' + NEW_PATTERN + ') ;; *) continue ;; esac\n'
ENV = {**os.environ, 'GIT_CONFIG_GLOBAL': '/dev/null', 'GIT_CONFIG_SYSTEM': '/dev/null',
       'PYTHONDONTWRITEBYTECODE': '1'}
for key in tuple(ENV):
    if key.startswith('GIT_') and key not in ('GIT_CONFIG_GLOBAL', 'GIT_CONFIG_SYSTEM'):
        del ENV[key]
sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location('world140', ROOT / 'fixtures/workshop_project/odin_agent_140/probe.py')
world = importlib.util.module_from_spec(spec)
spec.loader.exec_module(world)


class Unavailable(RuntimeError):
    """Broken fixture, tool or timeout is not a caught semantic mutant."""


def run(argv, cwd=ROOT, expected=None):
    p = subprocess.run([str(a) for a in argv], cwd=cwd, env=ENV,
                       capture_output=True, timeout=45)
    if expected is not None and p.returncode != expected:
        raise Unavailable(f'{argv!r}: rc={p.returncode}: {p.stderr!r}')
    return p


def replace_once(source, old, new):
    if source.count(old) != 1:
        raise Unavailable('ANCHOR_COUNT: ' + repr(old))
    return source.replace(old, new, 1)


def reference():
    data = run(['git', 'show', BASE + ':scripts/zamok_predmeta.sh'], expected=0).stdout
    if hashlib.sha256(data).hexdigest() != BASE_SHA256:
        raise Unavailable('BASE_HASH')
    return replace_once(data.decode(), OLD_PATTERN, NEW_PATTERN)


@dataclass(frozen=True)
class Case:
    name: str
    role: str = 'reviewer'
    phase: str = 'impl-'
    status: str = 'FAIL'
    version: str = '1'
    defect: str = ''
    nnn: str = '233'
    holder: str = 'Judge.233'
    expected: str = 'verdikt_zakommiten'


def cases():
    result = [Case(f'{role}-{phase or "legacy-"}{status}-{version}', role, phase, status, version)
              for role in ('critic', 'critic-sol', 'adversary', 'reviewer')
              for phase in ('', 'impl-') for status in ('accept', 'FAIL')
              for version in ('1', '12')]
    # Each negative changes exactly one authenticity condition of a valid verdict.
    defects = ('absent', 'untracked', 'staged', 'author', 'role', 'session',
               'object', 'object-prefix', 'object-suffix', 'name', 'number',
               'no-version', 'wrong-extension', 'directory', 'first', 'first-prefix',
               'first-blank', 'no-sud', 'session-neighbor', 'dirty-correction')
    for phase in ('', 'impl-'):
        result.extend(Case(f'{phase or "legacy-"}negative-{defect}', phase=phase,
                           defect=defect, expected='obryv_bez_verdikta') for defect in defects)
    result += [Case('remote-only-impl', defect='remote-only'),
               Case('remote-only-legacy', phase='', defect='remote-only'),
               Case('alternate-subject-148', nnn='148', holder='Adversary148.fixture', role='adversary'),
               Case('alternate-subject-149', nnn='149', holder='Reviewer149.fixture'),
               Case('alternate-subject-225', nnn='225', holder='Reviewer225.fixture'),
               Case('normal-exit-impl', defect='normal-exit'),
               Case('remote-unavailable', defect='remote-unavailable', expected='unavailable'),
               Case('living-holder', defect='living', expected='living')]
    return tuple(result)


def verdict_input(c, obj):
    directory = 'critic' if c.role in ('critic', 'critic-sol') else ('review' if c.role == 'reviewer' else 'adversary')
    basename = f'contracts-{c.nnn}-{c.phase}v{c.version}.md'
    if c.defect == 'name':
        basename = f'notes-{c.nnn}-{c.phase}v{c.version}.md'
    elif c.defect == 'number':
        basename = f'contracts-999-{c.phase}v{c.version}.md'
    elif c.defect == 'no-version':
        basename = f'contracts-{c.nnn}-{c.phase}x{c.version}.md'
    elif c.defect == 'wrong-extension':
        basename += '.txt'
    elif c.defect == 'directory':
        directory = 'adversary' if directory != 'adversary' else 'review'
    path = f'verdicts/{directory}/{basename}'
    role = 'architect' if c.defect == 'role' else c.role
    session = c.holder + '-other' if c.defect == 'session' else c.holder
    if c.defect == 'session-neighbor':
        session = c.holder.replace('.', 'X')
    object_line = 'OBJECT=' + ('f' * 40 if c.defect in ('object', 'dirty-correction') else obj)
    if c.defect == 'object-prefix':
        object_line = 'prefix' + object_line
    elif c.defect == 'object-suffix':
        object_line += '-suffix'
    first = {'first': 'UNKNOWN', 'first-prefix': c.status + ' explanation',
             'first-blank': '\n' + c.status}.get(c.defect, c.status)
    sud = f'СУД: repo=dev-harness; предмет={c.nnn}; роль={role}; сессия={session}; модель-факт=fixture\n'
    if c.defect == 'no-sud':
        sud = sud.removeprefix('СУД: ')
    return path, f'{first}\n{object_line}\n{sud}'


def exercise(door, c, scratch):
    with tempfile.TemporaryDirectory(prefix='case233-', dir=scratch) as tmp:
        m = world.Mir(tmp)
        bare = Path(tmp) / 'dev-harness.git'
        run(['git', 'init', '-q', '--bare', bare], expected=0)
        m.git(['remote', 'set-url', 'origin', 'file://' + str(bare)])
        obj = run(['git', 'rev-parse', 'HEAD'], cwd=m.repo, expected=0).stdout.decode().strip()
        m.start(c.nnn, c.holder, klass='sudja', rol=c.role, obj=obj)
        if c.defect == 'normal-exit':
            m.zhurnal_vyhod(c.holder)
        else:
            m.zhurnal(c.holder, sdal=c.defect != 'living')
        path, body = verdict_input(c, obj)
        publisher = m.repo
        if c.defect == 'remote-only':
            publisher = Path(tmp) / 'publisher'
            run(['git', 'clone', '-q', m.repo, publisher], expected=0)
        if c.defect not in ('absent', 'remote-unavailable', 'living'):
            file = publisher / path
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_text(body)
            if c.defect != 'untracked':
                run(['git', 'add', path], cwd=publisher, expected=0)
            if c.defect not in ('untracked', 'staged'):
                author = 'architect' if c.defect == 'author' else c.role
                run(['git', '-c', 'user.name=' + author, '-c', 'user.email=fixture@example.invalid',
                     '-c', 'commit.gpgsign=false', 'commit', '-qm', 'verdict233'], cwd=publisher, expected=0)
                if c.defect == 'dirty-correction':
                    file.write_text(body.replace('OBJECT=' + 'f' * 40, 'OBJECT=' + obj))
            if c.defect == 'remote-only':
                # A genuinely remote object: caller's object database cannot see it yet.
                run(['git', '-C', bare, 'fetch', '-q', publisher, 'HEAD:refs/heads/judge'], expected=0)
                remote_tip = run(['git', 'rev-parse', 'HEAD'], cwd=publisher, expected=0).stdout.decode().strip()
                if run(['git', 'cat-file', '-e', remote_tip], cwd=m.repo).returncode == 0:
                    raise Unavailable('REMOTE_ONLY_FIXTURE_NOT_REMOTE')
        if c.defect == 'remote-unavailable':
            shutil.rmtree(bare)
        before = m.ledger.read_bytes()
        holder_file = m.sost / 'zamki/dev-harness' / c.nnn / 'zanyat/holder.json'
        before_holder = holder_file.read_bytes()
        p = run(['bash', door, '--osvobodit', '--sostojanie', m.sost,
                 '--zhurnaly', m.zhurnaly, '--repo', m.repo, c.nnn, c.holder])
        if p.returncode == 2 and c.expected != 'unavailable':
            raise Unavailable(f'DOOR_ENVIRONMENT {c.name}: {p.stderr!r}')
        if p.returncode not in (0, 1, 2):
            raise Unavailable(f'DOOR_BROKEN {c.name}: rc={p.returncode}: {p.stderr!r}')
        after = m.ledger.read_bytes()
        if c.expected in ('unavailable', 'living'):
            rc = 2 if c.expected == 'unavailable' else 1
            stderr = ('NOT_IMPLEMENTED: judge refs недоступны\n' if rc == 2 else
                      f'ОТКАЗ: ZAMOK_ZHIV: holder {c.holder} пишет в журнал свежее (без yield) — живой замок не освобождается\n').encode()
            if (p.returncode, p.stdout, p.stderr) != (rc, b'', stderr):
                return f'REFUSAL rc={p.returncode} stdout={p.stdout!r} stderr={p.stderr!r}'
            if after != before or not holder_file.is_file() or holder_file.read_bytes() != before_holder:
                return 'REFUSAL_CHANGED_STATE'
        else:
            stdout = f'OSVOBOZHDEN dev-harness/{c.nnn} holder={c.holder} prichina={c.expected}\n'.encode()
            if (p.returncode, p.stdout, p.stderr) != (0, stdout, b''):
                return f'RELEASE_OUTPUT rc={p.returncode} stdout={p.stdout!r} stderr={p.stderr!r}; expected={stdout!r}'
            if not after.startswith(before):
                return 'LEDGER_NOT_APPEND_ONLY'
            appended = after[len(before):].splitlines()
            if len(appended) != 1:
                return 'RELEASE_COUNT'
            row = json.loads(appended[0])
            at = row.pop('at', None)
            if not isinstance(at, str):
                return 'RELEASE_TIMESTAMP'
            datetime.fromisoformat(at.replace('Z', '+00:00'))
            expected = {'t': 'RELEASE', 'repoId': 'dev-harness', 'subjectId': c.nnn,
                        'holder': c.holder, 'prichina': c.expected}
            if row != expected or holder_file.parent.exists():
                return f'RELEASE_STATE {row!r}'
        if (holder_file.parent.parent / 'mutex').exists():
            return 'MUTEX_RETAINED'
        return None


def mutations():
    author = '    [ "$(git -C "$REPO" log -1 --format=%an "$c")" = "$3" ] || continue\n'
    obj = '      printf \'%s\\n\' "$blob" | grep -Fxq "OBJECT=$4" || continue\n'
    role = '      printf \'%s\\n\' "$fields" | tr \';\' \'\\n\' | sed \'s/^ *//;s/ *$//\' | grep -Fxq "роль=$3" || continue\n'
    session = role.replace('роль=$3', 'сессия=$2')
    first = '      case "$first" in accept|FAIL) ;; *) continue ;; esac\n'
    blob = '      blob="$(git -C "$REPO" show "$c:$path" 2>/dev/null)" || continue\n'
    return (
        ('legacy-only', PATH_LINE, PATH_LINE.replace(NEW_PATTERN, OLD_PATTERN),
         ('reviewer-impl-FAIL-1', 'adversary-impl-accept-12')),
        ('impl-only', PATH_LINE, PATH_LINE.replace(NEW_PATTERN, NEW_PATTERN.split('|')[1]),
         ('critic-legacy-FAIL-1', 'reviewer-legacy-accept-12')),
        ('any-name', PATH_LINE, '      case "$path" in verdicts/"$dir"/*.md) ;; *) continue ;; esac\n',
         ('impl-negative-name', 'impl-negative-number', 'impl-negative-no-version')),
        ('no-author', author, '', ('impl-negative-author', 'legacy-negative-author')),
        ('no-role', role, '', ('impl-negative-role', 'legacy-negative-role')),
        ('no-session', session, '', ('impl-negative-session', 'legacy-negative-session')),
        ('regex-session', session, session.replace('grep -Fxq', 'grep -xq'),
         ('impl-negative-session-neighbor', 'legacy-negative-session-neighbor')),
        ('no-object', obj, '', ('impl-negative-object', 'legacy-negative-object')),
        ('substring-object', obj, obj.replace('grep -Fxq', 'grep -Fq'),
         ('impl-negative-object-prefix', 'impl-negative-object-suffix')),
        ('any-first', first, '', ('impl-negative-first', 'legacy-negative-first')),
        ('prefix-first', first, first.replace('accept|FAIL)', 'accept*|FAIL*)'),
         ('impl-negative-first-prefix', 'legacy-negative-first-prefix')),
        ('worktree-blob', blob, '      blob="$(cat "$REPO/$path" 2>/dev/null)" || continue\n',
         ('impl-negative-dirty-correction', 'legacy-negative-dirty-correction')),
        ('always-verdict', "      prichina='obryv_bez_verdikta'\n", "      prichina='verdikt_zakommiten'\n",
         ('impl-negative-absent', 'legacy-negative-untracked', 'impl-negative-staged')),
        ('always-abort', "      prichina='verdikt_zakommiten'\n", "      prichina='obryv_bez_verdikta'\n",
         ('critic-sol-impl-accept-12', 'reviewer-legacy-FAIL-1')),
        ('no-fetch', '    if ! git -C "$REPO" fetch -q --prune origin \'+refs/heads/*:refs/remotes/origin/*\' >/dev/null 2>&1; then\n',
         '    if false; then\n', ('remote-only-impl', 'remote-only-legacy')),
        ('reviewer-wrong-directory', 'reviewer) dir=review ;; adversary)', 'reviewer) dir=adversary ;; adversary)',
         ('reviewer-impl-accept-1', 'impl-negative-directory')),
    )


def syntax(door):
    run(['bash', '-n', door], expected=0)


def main():
    ap = argparse.ArgumentParser()
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument('--repo', type=Path)
    for flag in ('model', 'stabs', 'catalog', 'sintaksis'):
        mode.add_argument('--' + flag, action='store_true')
    args = ap.parse_args()
    matrix = cases()
    by_name = {c.name: c for c in matrix}
    muts = mutations()
    if len(by_name) != len(matrix) or not matrix or not muts:
        raise Unavailable('CATALOG_EMPTY_OR_DUPLICATE')
    for name, old, new, links in muts:
        if old == new or not links or any(link not in by_name for link in links):
            raise Unavailable('CATALOG_INVALID ' + name)
    if args.catalog:
        for c in matrix:
            print(f'CELL {c.name} expected={c.expected}')
        for name, _, _, links in muts:
            for link in links:
                print(f'LINK {name} {link}')
        print(f'CATALOG CELLS={len(matrix)} MUTANTS={len(muts)} LINKS={sum(len(m[3]) for m in muts)}')
        return 0
    with tempfile.TemporaryDirectory(prefix='run233-', dir=HERE) as tmp:
        scratch = Path(tmp)
        text = reference()
        control = scratch / 'reference.sh'
        control.write_text(text)
        syntax(control)
        if args.sintaksis:
            for file in HERE.glob('*.py'):
                ast.parse(file.read_text(), filename=str(file))
            p = run(['bash', ROOT / 'scripts/validate_std.sh', 'bash', HERE / 'red_zamok_impl_names_233.sh'])
            sys.stdout.buffer.write(p.stdout)
            sys.stderr.buffer.write(p.stderr)
            return p.returncode
        door = ((args.repo or ROOT).resolve() / 'scripts/zamok_predmeta.sh'
                if not (args.model or args.stabs) else control)
        if not door.is_file():
            print('SUBJECT_ABSENT: ' + str(door), file=sys.stderr)
            return 1
        syntax(door)
        failures = []
        for c in matrix:
            error = exercise(door, c, scratch)
            print(f'CELL {c.name}: ' + (error or 'ok'))
            if error:
                failures.append(c.name)
        print(f'CELLS={len(matrix)} KRASNYE={len(failures)}')
        if failures:
            return 1
        if args.stabs:
            live = []
            for name, old, new, links in muts:
                mutant = scratch / (name + '.sh')
                mutant.write_text(replace_once(text, old, new))
                syntax(mutant)
                for link in links:
                    error = exercise(mutant, by_name[link], scratch)
                    print(f'LINK {name} {link}: ' + ('caught ' + error if error else 'STAB_ZHIV'))
                    if not error:
                        live.append((name, link))
            print(f'MUTANTS={len(muts)} LINKS={sum(len(m[3]) for m in muts)} ZHIVYH={len(live)}')
            return int(bool(live))
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, ValueError, KeyError, AssertionError, Unavailable, subprocess.TimeoutExpired) as exc:
        print('NOT_IMPLEMENTED: ' + str(exc), file=sys.stderr)
        sys.exit(2)
