#!/usr/bin/env python3
"""239: настоящий --sudit, Git и парсер; strace наблюдает вычисление снаружи."""
import argparse
import ast
import json
import os
from pathlib import Path
import shutil
import sqlite3
import subprocess
import sys
import tempfile
sys.dont_write_bytecode = True
from build import BASE, MUTATIONS, source

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CASES = ('first-write', 'warm-read', 'tree-change', 'history-change', 'object-change', 'map-change',
         'grammar-change', 'ledger-live', 'invalid-map', 'future-refs', 'foreign-future-refs',
         'cache-empty', 'cache-truncated', 'cache-deleted', 'cache-unreadable', 'uncached-policy')
ENV = {k: v for k, v in os.environ.items() if not k.startswith('GIT_')}
ENV.update(GIT_CONFIG_GLOBAL='/dev/null', GIT_CONFIG_SYSTEM='/dev/null',
           GIT_CONFIG_NOSYSTEM='1', PYTHONDONTWRITEBYTECODE='1')


class Infrastructure(Exception):
    pass


class Red(Exception):
    def __init__(self, reason, detail=''):
        self.reason = reason
        super().__init__(reason + ' ' + detail)


def run(argv, cwd=None, env=None):
    result = subprocess.run([str(x) for x in argv], cwd=cwd, env={**ENV, **(env or {})},
                            capture_output=True, text=True, timeout=60)
    if result.stderr.startswith(('Traceback (most recent call last):', 'strace:')):
        raise Infrastructure(result.stderr)
    return result


def git(repo, *args, author='critic'):
    result = run(['git', '-C', repo, '-c', 'user.name=' + author,
                  '-c', 'user.email=' + author + '@test.local', '-c', 'commit.gpgsign=false', *args])
    if result.returncode:
        raise Infrastructure('GIT ' + result.stderr)
    return result.stdout.strip()


def put(repo, path, text):
    target = repo / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text)


def world(base, installation, invalid=False):
    repo, state, journals = (base / x for x in ('repo', 'state', 'journals'))
    repo.mkdir(); state.mkdir(); journals.mkdir()
    git(repo, 'init', '-q', '-b', 'main')
    git(repo, 'remote', 'add', 'origin', 'https://example.invalid/world239.git')
    profile = json.loads((installation / 'harness.project.json').read_text())
    profile.pop('contextPack', None)
    profile['repoId'] = 'world239'
    profile['git']['canonicalRemote'] = 'https://example.invalid/world239.git'
    profile['judges'] = {}
    put(repo, 'harness.project.json', json.dumps(profile))
    put(repo, 'registry/harness-project.json', (installation / 'registry/harness-project.json').read_text())
    put(repo, '.github/workflows/ci.yml', 'name: fixture\n')
    git(repo, 'add', '.')
    git(repo, 'commit', '-qm', 'world239')
    records = []
    for number, subject in enumerate(('361', '362')):
        obj = git(repo, 'rev-parse', 'HEAD')
        holder = 'Judge' + subject
        text = f'FAIL\nOBJECT={obj}\nСУД: предмет={subject}; роль=critic; вызов=1; сессия={holder};\n## Карта классов\n'
        text += ''.join(f'К-{n:02}: {"блок" if n == 6 else "н/п"} — вход {subject}\n' for n in range(1, 18))
        if invalid and number == 1:
            text = text.replace('К-17: н/п — вход 362\n', '')
        put(repo, f'verdicts/critic/contracts-{subject}-v1.md', text)
        git(repo, 'add', '.')
        git(repo, 'commit', '-qm', holder)
        records.append(dict(t='START', repoId='world239', subjectId=subject,
                            klass='sudja', rol='critic', object=obj, holder=holder))
    (state / 'uchet.jsonl').write_text(''.join(json.dumps(row) + '\n' for row in records))
    return repo, state, journals, records


def tree_bytes(repo):
    return {str(p.relative_to(repo)): (p.stat().st_mode, p.read_bytes())
            for p in repo.rglob('*') if '.git' not in p.relative_to(repo).parts and p.is_file()}


def call(installation, repo, state, journals, base, obj, role='critic', helper=False, cache_failure=False):
    event = base / 'event.json'
    event.write_text(json.dumps({'tasks': [{'agent': role, 'name': 'Judge363',
                                           'task': 'SUBJECT=363\nOBJECT=' + obj}]}))
    if helper:
        command = ['python3', installation / 'scripts/lib_klass_nahodki.py', '--repo', repo,
                   '--sostojanie', state, '--role', role]
        if helper == 'cache':
            command += ['--object', obj]
    else:
        command = ['bash', installation / 'scripts/zamok_predmeta.sh', '--sudit', '--repo', repo,
                   '--sostojanie', state, '--zhurnaly', journals, event]
    trace_dir = Path(tempfile.mkdtemp(prefix='trace-', dir=base))
    trace = trace_dir / 'exec'
    before = tree_bytes(repo)
    head = git(repo, 'rev-parse', 'HEAD')
    ledger = (state / 'uchet.jsonl').read_bytes()
    result = run(['strace', '-ff', '-qq', '-s', '65535', '-e', 'trace=execve', '-o', trace, *command],
                 env={'HARNESS_PROJECT_LAYER_ROOT': str(repo)})
    if result.returncode == 2 and 'unrecognized arguments: --object' in result.stderr:
        raise Red('OBJECT_INTERFACE_ABSENT')
    named_failure = (cache_failure and result.returncode == 2 and result.stdout == ''
                     and result.stderr.startswith('NOT_IMPLEMENTED: ODIN_KLASS_UNAVAILABLE ')
                     and result.stderr.endswith('\n'))
    if result.returncode == 2 and not named_failure:
        raise Infrastructure('SUBJECT_UNAVAILABLE ' + result.stderr)
    # Стандартный внешний exec-свидетель: штатная существующая точка karta171.
    calls = sum('execve(' in line and '"karta171"' in line and '= 0' in line
                for file in trace_dir.iterdir() for line in file.read_text().splitlines())
    if tree_bytes(repo) != before:
        raise Red('CACHE_IN_REPO', 'байты/имена/режимы карты изменились')
    if git(repo, 'rev-parse', 'HEAD') != head or (state / 'uchet.jsonl').read_bytes() != ledger:
        raise Red('STATE_CHANGED', 'HEAD/ledger изменены отказом карты')
    return result, calls


def policy(result, blocked=True, invalid=False):
    if invalid:
        if (result.returncode, result.stdout, result.stderr) != (0, '', invalid):
            raise Red('POLICY_CHANGED', repr((result.returncode, result.stdout, result.stderr)))
    elif (result.returncode, result.stdout, result.stderr) != (1 if blocked else 0, '', 'ОТКАЗ: ODIN_KLASS К-06\n' if blocked else ''):
        raise Red('POLICY_CHANGED', repr((result.returncode, result.stdout, result.stderr)))


def cell(template, name, base):
    installation = base / 'installation'
    shutil.copytree(template, installation)
    invalid = name == 'invalid-map'
    repo, state, journals, records = world(base, installation, invalid)
    obj = git(repo, 'rev-parse', 'HEAD')
    future = None
    if name in ('future-refs', 'foreign-future-refs'):
        # Объект существует ДО холодного вызова, но не достижим из HEAD.
        future = git(repo, 'commit-tree', git(repo, 'rev-parse', 'HEAD^{tree}'),
                     '-m', 'existing detached unrelated commit')
    if name == 'uncached-policy':
        result, calls = call(installation, repo, state, journals, base, obj, helper=True)
        policy(result)
        if calls < 2:
            raise Infrastructure('EMPTY_PARSER_CONTROL')
        return {'cold': calls}
    # У нештатной карты штатный --sudit идёт дальше и проверяет иные ворота.
    # Общий helper с тем же OBJECT судит кеш, не следующие ворота замка.
    if invalid:
        warning = 'ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED ' + json.dumps(
            {'commit': obj, 'path': 'verdicts/critic/contracts-362-v1.md',
             'reason': 'карта 16 строк: нет: К-17'},
            ensure_ascii=False, separators=(',', ':')) + '\n'
        first, a = call(installation, repo, state, journals, base, obj, helper='cache')
        second, b = call(installation, repo, state, journals, base, obj, helper='cache')
        policy(first, invalid=warning); policy(second, invalid=warning)
        # 245 И3 (замена обещания 239 И4, слово R-0756): удостоверенный
        # historical-invalid кешируется отдельной negative-записью — второй вызов
        # тот же результат и то же предупреждение, но без повторного parser exec.
        if a < 2:
            raise Red('COLD_NOT_CHECKED', str(a))
        if b != 0:
            raise Red('INVALID_NOT_CACHED', f'parser_calls={b}')
        return {'cold': a, 'second': b}
    first, a = call(installation, repo, state, journals, base, obj)
    policy(first)
    if a < 2:
        raise Red('COLD_NOT_CHECKED', str(a))
    if name == 'first-write':
        if not any(p.is_file() for p in state.rglob('*') if p.name != 'uchet.jsonl'):
            raise Red('CACHE_NOT_WRITTEN')
        return {'cold': a, 'cache_files': sum(p.is_file() for p in state.rglob('*')) - 1}
    if name.startswith('cache-') or future is not None:
        warm, w = call(installation, repo, state, journals, base, obj, role='adversary')
        policy(warm)
        if w != 0:
            raise Red('CACHE_NOT_READ', f'parser_calls={w}')
    if name.startswith('cache-'):
        database = state / 'karta-cache/maps.sqlite3'
        if not database.is_file():
            raise Red('CACHE_NOT_WRITTEN')
        if name == 'cache-unreadable':
            # Не chmod: тот же uid/root может прочитать файл с mode=000.
            database.write_bytes(b'not a SQLite database\n')
        else:
            with sqlite3.connect(database) as connection:
                count = connection.execute('SELECT count(*) FROM maps').fetchone()[0]
                if count < 2:
                    raise Infrastructure('EMPTY_CACHE_CORRUPTION_CONTROL')
                if name == 'cache-empty':
                    connection.execute("UPDATE maps SET stdout = ''")
                elif name == 'cache-truncated':
                    connection.execute('UPDATE maps SET stdout = substr(stdout, 1, instr(stdout, char(10)))')
                elif name == 'cache-deleted':
                    connection.execute('DELETE FROM maps')
        try:
            result, b = call(installation, repo, state, journals, base, obj,
                             role='adversary', cache_failure=True)
        except Red as error:
            if error.reason == 'STATE_CHANGED':
                raise Red('CORRUPT_CACHE_ACCEPTED', str(error)) from error
            raise
        if result.returncode == 2:
            return {'cold': a, 'warm': w, 'second': b, 'named_failure': result.stderr}
        policy(result)
        if b < 2:
            raise Red('CORRUPT_CACHE_ACCEPTED', f'parser_calls={b}')
        return {'cold': a, 'warm': w, 'second': b}
    expected_cold = None
    if name == 'tree-change':
        put(repo, 'code.txt', 'изменение дерева, карты прежние\n')
        git(repo, 'add', '.'); git(repo, 'commit', '-qm', 'changed tree', author='implementer')
        expected_cold = 'TREE_NOT_INVALIDATED'
    elif name == 'history-change':
        # Дерево и OBJECT прежние, меняется только достижимая из HEAD история.
        successor = git(repo, 'commit-tree', git(repo, 'rev-parse', 'HEAD^{tree}'),
                        '-p', 'HEAD', '-m', 'same tree new reachable history')
        git(repo, 'update-ref', 'refs/heads/main', successor)
        expected_cold = 'HISTORY_NOT_INVALIDATED'
    elif name == 'object-change':
        obj = git(repo, 'rev-parse', 'HEAD^')
        expected_cold = 'OBJECT_NOT_INVALIDATED'
    elif name == 'map-change':
        # Конформная эквивалентная сериализация установочных данных — прежний результат.
        target = installation / 'registry/karta-exceptions.json'
        target.write_text(json.dumps(json.loads(target.read_text()), ensure_ascii=False, indent=4) + '\n')
        expected_cold = 'MAP_NOT_INVALIDATED'
    elif name == 'grammar-change':
        with (installation / 'scripts/lib_karta_sdachi.sh').open('a') as stream:
            stream.write('\n# Эквивалентная новая редакция грамматики.\n')
        expected_cold = 'MAP_NOT_INVALIDATED'
    elif future is not None:
        ref = ('refs/tags/frozen/contracts/239/99' if name == 'future-refs'
               else 'refs/tags/frozen/contracts/777/1')
        git(repo, 'update-ref', ref, future)
        git(repo, 'update-ref', 'refs/remotes/origin/future', future)
    elif name == 'ledger-live':
        (state / 'uchet.jsonl').write_text(json.dumps(records[0]) + '\n')
        # Не итоговый allow/deny: прежний CLI helper обязан увидеть удаление START.
        result, b = call(installation, repo, state, journals, base, obj, helper='cache')
        policy(result, blocked=False)
        return {'cold': a, 'second': b}
    second, b = call(installation, repo, state, journals, base, obj, role='adversary')
    policy(second)
    if expected_cold and b < 2:
        raise Red(expected_cold, f'parser_calls={b}')
    if expected_cold is None and b != 0:
        raise Red('CACHE_NOT_READ', f'parser_calls={b}')
    return {'cold': a, 'second': b}


def cells(template, names, base):
    failures = []
    for index, name in enumerate(names):
        target = base / str(index); target.mkdir()
        try:
            observation = cell(template, name, target)
            print('CASE', name, 'ok', json.dumps(observation), flush=True)
        except Red as error:
            failures.append((name, error.reason))
            print('CASE', name, 'KRASNO', error, flush=True)
    print('КЛЕТКИ', len(names), 'КРАСНЫХ', len(failures), flush=True)
    return failures


def main():
    parser = argparse.ArgumentParser()
    modes = parser.add_mutually_exclusive_group(required=True)
    for mode in ('model', 'stabs', 'catalog', 'sintaksis'):
        modes.add_argument('--' + mode, action='store_true')
    modes.add_argument('--repo', type=Path)
    parser.add_argument('--case', choices=CASES)
    args = parser.parse_args()
    try:
        if args.catalog:
            if not CASES or len(CASES) != len(set(CASES)):
                raise Infrastructure('EMPTY_OR_DUPLICATE_CASES')
            for _, _, bindings, neighbor in MUTATIONS.values():
                if not bindings or neighbor not in CASES or any(case not in CASES for case, _ in bindings):
                    raise Infrastructure('INVALID_BINDING')
            print('КЛЕТКИ', len(CASES), 'МУТАЦИИ', len(MUTATIONS), 'СВЯЗИ', sum(len(v[2]) for v in MUTATIONS.values()))
            return 0
        if args.sintaksis:
            for file in HERE.glob('*.py'):
                ast.parse(file.read_text())
            wrapper = HERE / 'red_kesh_karty_239.sh'
            validator = os.environ.get('VALIDATE_STD_SHELLCHECK') or shutil.which('shellcheck')
            if not validator:
                raise Infrastructure('VALIDATOR_MISSING shellcheck')
            for command in (['bash', '-n', wrapper], [validator, wrapper]):
                result = run(command)
                if result.returncode:
                    raise Infrastructure(result.stdout + result.stderr)
            print('СИНТАКСИС rc=0')
            return 0
        if not shutil.which('strace'):
            raise Infrastructure('STRACE_MISSING')
        (ROOT / 'tmp').mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(prefix='cache239-', dir=ROOT / 'tmp') as scratch:
            base = Path(scratch)
            template = base / 'source'
            source(template, args.repo.resolve() if args.repo else None)
            controls = base / 'controls'; controls.mkdir()
            failures = cells(template, [args.case] if args.case else CASES, controls)
            if not args.stabs:
                return int(bool(failures))
            if failures:
                raise Infrastructure('HONEST_CONTROL_RED')
            caught = 0
            for mutant, (_, _, bindings, neighbor) in MUTATIONS.items():
                target = base / ('mutant-' + mutant)
                source(target, mutant=mutant)
                for index, (name, reason) in enumerate(bindings):
                    place = base / (mutant + '-' + str(index)); place.mkdir()
                    try:
                        cell(target, name, place)
                    except Red as error:
                        if error.reason != reason:
                            raise Infrastructure(f'WRONG_CAUSE {mutant}/{name} {error}')
                        print('POIMAN', mutant, name, reason, flush=True)
                        caught += 1
                    else:
                        print('STAB_ZHIV', mutant, name)
                        return 1
                place = base / (mutant + '-neighbor'); place.mkdir()
                try:
                    cell(target, neighbor, place)
                except Red as error:
                    raise Infrastructure('FALSE_RED_NEIGHBOR ' + mutant + ' ' + str(error)) from error
                print('NEIGHBOR', mutant, neighbor, 'ok', flush=True)
            print('МУТАЦИИ', len(MUTATIONS), 'СВЯЗИ', caught, 'ЖИВЫХ', 0)
            return 0
    except (Infrastructure, OSError, ValueError, RuntimeError, subprocess.SubprocessError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
