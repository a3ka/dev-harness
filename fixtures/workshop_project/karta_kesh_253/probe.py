#!/usr/bin/env python3
"""Real parser/CLI with external exec evidence; immutable expected full channels."""
import argparse
import ast
from concurrent.futures import ThreadPoolExecutor
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shutil
import sqlite3
import subprocess
import sys
import tempfile
sys.dont_write_bytecode = True
from build import BASE, FILES, HERE, ROOT, LINKS, source, git, put, verdict, world

CELLS = ('cold-direct', 'warm-object', 'warm-head', 'path-alias', 'second-blob',
         'tool-grammar', 'tool-reader', 'tool-data', 'tool-schema', 'tool-validator',
         'cache-empty', 'cache-truncated', 'cache-database', 'legacy239',
         'reference-removed', 'reference-added', 'reference-correction',
         'reference-ambiguity', 'reference-phase', 'ledger-live', 'arbitration-live',
         'negative-warm', 'parallel', 'corpus', 'future-tags', 'spawn-warm', 'reference-warm',
         'cache-mixed-rc0', 'cache-error', 'cache-empty-output', 'cache-mixed-rc1',
         'reference-history-only')
ENV = {key: value for key, value in os.environ.items() if not key.startswith('GIT_')}
ENV.update(GIT_CONFIG_GLOBAL='/dev/null', GIT_CONFIG_SYSTEM='/dev/null',
           GIT_CONFIG_NOSYSTEM='1', PYTHONDONTWRITEBYTECODE='1')
DIRECT = ''.join(f'К-{n:02}\t{"блок" if n == 6 else "н/п"}\n' for n in range(1, 18))
OTHER = ''.join(f'К-{n:02}\tн/п\n' for n in range(1, 18))


class Red(Exception):
    def __init__(self, reason, detail=''):
        self.reason = reason
        super().__init__(reason + ' ' + detail)


def require(condition, reason, detail=''):
    if not condition:
        raise Red(reason, detail)


def execute(command, **kwargs):
    return subprocess.run([str(x) for x in command], env=ENV, capture_output=True,
                          text=True, timeout=180, **kwargs)


def module(installation):
    sys.path.insert(0, str(installation / 'scripts'))
    spec = importlib.util.spec_from_file_location('subject253', installation / 'scripts/lib_klass_nahodki.py')
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


def driver(args):
    installation, repo, state = map(Path, args[:3])
    path, blob, obj, mode = args[3:]
    lib = module(installation)
    cache = lib.KartaCache(installation, repo, state, obj) if obj != '-' else None
    if mode == 'seed239':
        cache.zapisat(cache.kljuch(path, blob), OTHER)
        return 0
    if mode in ('cache-mixed-rc0', 'cache-error', 'cache-empty-output', 'cache-mixed-rc1'):
        # Process-channel seam from 251: execute the real parser, then change
        # only its channels/status. The external strace still sees every exec.
        parser = lib.karta
        def fault(*args):
            result = parser(*args)
            result.stderr += 'ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED test\nother diagnostic\n'
            if mode == 'cache-error':
                result.returncode = 2
            elif mode == 'cache-mixed-rc1':
                result.returncode = 1
            elif mode == 'cache-empty-output':
                result.stdout = ''
            return result
        lib.karta = fault
    result = lib.karta_cached(installation, repo, path, blob, cache)
    print(json.dumps([result.returncode, result.stdout, result.stderr], ensure_ascii=False))
    return 0


def snapshot(repo, state):
    return (git(repo, 'rev-parse', 'HEAD'), (repo / '.git/index').read_bytes(),
            {str(p.relative_to(repo)): p.read_bytes() for p in repo.rglob('*')
             if p.is_file() and '.git' not in p.relative_to(repo).parts},
            (state / 'uchet.jsonl').read_bytes())


def call(installation, repo, state, path=None, blob=None, obj='b' * 40, mode='map'):
    before = snapshot(repo, state)
    trace = Path(tempfile.mkdtemp(prefix='trace-', dir=state.parent)) / 'exec'
    if mode == 'cli':
        argv = ['python3', '-B', installation / 'scripts/lib_klass_nahodki.py',
                '--repo', repo, '--sostojanie', state, '--role', 'critic', '--object', obj]
    elif mode == 'sudit':
        event = state.parent / 'judge-event.json'
        event.write_text(json.dumps({'tasks': [{'agent': 'critic', 'name': 'Judge363',
                                               'task': 'SUBJECT=363\nOBJECT=' + obj}]}))
        journals = state.parent / 'journals'; journals.mkdir(exist_ok=True)
        argv = ['bash', installation / 'scripts/zamok_predmeta.sh', '--sudit', '--repo', repo,
                '--sostojanie', state, '--zhurnaly', journals, event]
    else:
        argv = ['python3', '-B', HERE / 'probe.py', '--driver', installation, repo, state,
                path, blob, obj, mode]
    result = execute(['strace', '-ff', '-qq', '-s', '65535', '-e', 'trace=execve', '-o', trace, *argv])
    if (result.stderr.startswith(('Traceback', 'strace:'))
            or (mode not in ('cli', 'sudit') and result.returncode)
            or (mode in ('cli', 'sudit') and result.returncode == 2)):
        raise RuntimeError('SUBJECT_TOOL_FAILURE ' + result.stderr)
    calls = sum('execve(' in row and '"karta171"' in row and '= 0' in row
                for file in trace.parent.iterdir() for row in file.read_text().splitlines())
    require(snapshot(repo, state) == before, 'SUBJECT_MUTATED_REPO_OR_LEDGER')
    if mode in ('cli', 'sudit'):
        return [result.returncode, result.stdout, result.stderr], calls
    if mode == 'seed239':
        return None, calls
    return json.loads(result.stdout), calls


def commit(repo, message, author='critic'):
    git(repo, 'add', '.'); git(repo, 'commit', '-qm', message, author=author)
    return git(repo, 'rev-parse', 'HEAD')


def expect(result, expected, reason='MAP_CHANGED'):
    require(result == expected, reason, repr(result))


def cell(template, name, base, canonical):
    installation = base / 'installation'
    shutil.copytree(template, installation)
    repo, state, paths, records = world(base, installation)
    path = paths[0]
    blob = git(repo, 'rev-parse', 'HEAD:' + path)
    expected = [0, DIRECT, '']
    object_id = 'b' * 40
    if name in ('cache-mixed-rc0', 'cache-error', 'cache-empty-output', 'cache-mixed-rc1'):
        warning = 'ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED test\nother diagnostic\n'
        expected = [2 if name == 'cache-error' else 1 if name == 'cache-mixed-rc1' else 0,
                    '' if name == 'cache-empty-output' else DIRECT, warning]
        first, a = call(installation, repo, state, path, blob, mode=name)
        second, b = call(installation, repo, state, path, blob, mode=name)
        expect(first, expected, 'PROCESS_CHANNELS_CHANGED')
        expect(second, expected, 'PROCESS_CHANNELS_CHANGED')
        require(a > 0, 'COLD_NOT_CHECKED')
        if name == 'cache-mixed-rc0':
            require(b == 0, 'CACHE_NOT_REUSED', str(b))
        else:
            require(b > 0, 'ERROR_CACHED', name)
        return {'cold': a, 'second': b, 'parser_calls': a + b}
    if name.startswith('reference-'):
        link = 'verdicts/critic/contracts-361-v1-call2.md'
        put(repo, link, verdict(call=2, linked=True)); commit(repo, 'linked map')
        path = link
        blob = git(repo, 'rev-parse', 'HEAD:' + path)
        if name == 'reference-added':
            # Keep source object and ref, but remove source from HEAD ancestry.
            # Orphan with just the link: source remains on another live ref.
            git(repo, 'branch', 'source-present', 'HEAD')
            git(repo, 'checkout', '--orphan', 'without-source')
            (repo / paths[0]).unlink(); commit(repo, 'link without source')
            expected = [1, 'отсутствует вызов 1 (К-01)', '']
    if name == 'negative-warm':
        put(repo, path, verdict().replace('К-17: н/п — вход\n', ''))
        commit(repo, 'historical invalid')
        blob = git(repo, 'rev-parse', 'HEAD:' + path)
        expected = [1, 'карта 16 строк: нет: К-17', '']
    if name == 'corpus':
        corpus = json.loads((HERE / 'source.json').read_text())['corpus']
        prepared = []
        for record in corpus:
            raw = subprocess.check_output(['git', '-C', str(ROOT), 'cat-file', '-p', record['blob']])
            require(hashlib.sha256(raw).hexdigest() == record['sha256'], 'CORPUS_CHANGED')
            p = subprocess.run(['git', '-C', str(repo), 'hash-object', '-w', '--stdin'], input=raw,
                               capture_output=True, check=True)
            if p.stdout.decode().strip() != record['blob']:
                raise RuntimeError('CORPUS_OBJECT_MISMATCH')
            truth, _ = call(canonical, repo, state, record['path'], record['blob'], obj='-')
            prepared.append((record, truth))
        # All full expectations are in this process before candidate starts.
        for record, truth in prepared:
            cold, a = call(installation, repo, state, record['path'], record['blob'])
            warm, b = call(installation, repo, state, record['path'], record['blob'], obj='c' * 40)
            expect(cold, truth, 'CORPUS_COLD'); expect(warm, truth, 'CORPUS_WARM')
            require(a > 0 and b == 0, 'CORPUS_CACHE_NOT_REUSED', str((a, b)))
        return {'real_blobs': len(prepared)}
    if name == 'legacy239':
        call(installation, repo, state, path, blob, mode='seed239')
        result, calls = call(installation, repo, state, path, blob)
        expect(result, expected, 'LEGACY239_ACCEPTED')
        require(calls > 0, 'LEGACY239_ACCEPTED')
        return {'cold': calls}
    if name == 'parallel':
        with ThreadPoolExecutor(max_workers=4) as pool:
            answers = list(pool.map(lambda n: call(installation, repo, state, paths[n % 2],
                              git(repo, 'rev-parse', 'HEAD:' + paths[n % 2]), obj=str(n) * 40), range(4)))
        for result, _ in answers:
            expect(result, expected, 'PARALLEL_MAP_CHANGED')
        database = state / 'karta-cache/maps.sqlite3'
        with sqlite3.connect(database) as connection:
            require(connection.execute('PRAGMA integrity_check').fetchall() == [('ok',)], 'SQLITE_CORRUPT')
        for other in paths:
            result, count = call(installation, repo, state, other, git(repo, 'rev-parse', 'HEAD:' + other))
            expect(result, expected); require(count == 0, 'PARALLEL_WRITE_LOST')
        return {'writers': len(answers)}
    live = name in ('ledger-live', 'arbitration-live', 'spawn-warm')
    call_mode = 'sudit' if name == 'spawn-warm' else 'cli' if live else 'map'
    first, a = call(installation, repo, state, path, blob, mode=call_mode)
    if live:
        expected = [1, '', 'ОТКАЗ: ODIN_KLASS К-06\n']
    expect(first, expected)
    require(a > 0, 'COLD_NOT_CHECKED')
    if name == 'cold-direct':
        return {'cold': a}
    cold_required = False
    if name in ('warm-object', 'spawn-warm', 'reference-warm'):
        object_id = 'c' * 40
        if name == 'reference-warm':
            put(repo, 'unrelated.txt', 'irrelevant HEAD\n'); commit(repo, 'unrelated', 'implementer')
    elif name == 'warm-head':
        put(repo, 'unrelated.txt', 'new HEAD, same map\n'); commit(repo, 'unrelated', 'implementer')
        object_id = git(repo, 'rev-parse', 'HEAD')
    elif name == 'path-alias':
        path = 'verdicts/critic/contracts-361-v3-alias.md'
        put(repo, path, verdict()); commit(repo, 'same blob new phase direct')
    elif name == 'second-blob':
        put(repo, path, verdict(status='н/п')); commit(repo, 'new blob same path')
        blob = git(repo, 'rev-parse', 'HEAD:' + path)
        expected = [0, OTHER, '']; cold_required = True
    elif name.startswith('tool-'):
        mapping = {'grammar': 'scripts/lib_karta_sdachi.sh', 'reader': 'scripts/karta_registry.py',
                   'data': 'registry/karta-exceptions.json', 'schema': 'registry/karta-exceptions.schema.json',
                   'validator': 'scripts/validate_std.sh'}
        target = installation / mapping[name[5:]]
        if target.suffix == '.json':
            target.write_text(json.dumps(json.loads(target.read_text()), ensure_ascii=False, indent=4) + '\n')
        else:
            target.write_text(target.read_text() + '\n# equivalent new composition\n')
        cold_required = True
    elif name.startswith('cache-'):
        database = state / 'karta-cache/maps.sqlite3'
        if not database.is_file():
            raise Red('CACHE_ABSENT')
        if name == 'cache-database':
            database.write_bytes(b'broken sqlite database\n')
        else:
            with sqlite3.connect(database) as connection:
                tables = {row[0] for row in connection.execute("SELECT name FROM sqlite_master WHERE type='table'")}
                if 'maps253' in tables:
                    payload = '' if name == 'cache-empty' else json.dumps(dict(rc=0, stdout=OTHER[:12], stderr=''))
                    connection.execute('UPDATE maps253 SET payload=?', (payload,))
                elif 'maps' in tables:
                    connection.execute('UPDATE maps SET stdout=?', ('' if name == 'cache-empty' else OTHER[:12],))
                else:
                    raise RuntimeError('CACHE_SCHEMA_UNSUPPORTED')
        cold_required = True
    elif name == 'reference-removed':
        git(repo, 'branch', 'source-preserved', 'HEAD')
        git(repo, 'checkout', '--orphan', 'source-unreachable')
        (repo / paths[0]).unlink(); commit(repo, 'source no longer ancestor')
        expected = [1, 'отсутствует вызов 1 (К-01)', '']; cold_required = True
    elif name == 'reference-added':
        git(repo, 'merge', '--allow-unrelated-histories', '-qm', 'source reachable', 'source-present')
        expected = [0, DIRECT, '']; cold_required = True
    elif name == 'reference-correction':
        put(repo, paths[0], verdict(status='н/п')); commit(repo, 'legitimate later correction')
        expected = [0, OTHER, '']; cold_required = True
    elif name == 'reference-ambiguity':
        put(repo, 'verdicts/critic/contracts-361-v1-other.md', verdict(status='н/п'))
        commit(repo, 'different author same call', 'implementer')
        expected = [1, 'неоднозначный вызов 1', '']; cold_required = True
    elif name == 'reference-history-only':
        before_tree = git(repo, 'rev-parse', 'HEAD^{tree}')
        other = 'verdicts/critic/contracts-361-v1-other.md'
        put(repo, other, verdict(status='н/п'))
        commit(repo, 'historical ambiguous source', 'implementer')
        (repo / other).unlink()
        commit(repo, 'remove historical source', 'implementer')
        if git(repo, 'rev-parse', 'HEAD^{tree}') != before_tree:
            raise RuntimeError('HISTORY_WORLD_TREE_CHANGED')
        # The source remains in reachable history although no tree bytes differ.
        expected = [1, 'неоднозначный вызов 1', '']; cold_required = True
    elif name == 'reference-phase':
        path = 'verdicts/critic/contracts-361-v2-call2.md'
        expected = [1, 'отсутствует вызов 1 (К-01)', '']; cold_required = True
    elif name == 'ledger-live':
        (state / 'uchet.jsonl').write_text(json.dumps(records[0]) + '\n')
        expected = [0, '', '']
    elif name == 'arbitration-live':
        commits = [git(repo, 'log', '-1', '--format=%H', '--', item) for item in paths]
        record = dict(scope=hashlib.sha256(str(state.resolve()).encode()).hexdigest(),
                      repoId='world253', **{'class': 'К-06'}, verdicts=commits)
        put(repo, 'verdicts/arbitration/receipt.md', 'ОДИН-КЛАСС: ' + json.dumps(record) + '\n')
        commit(repo, 'committed arbitration', 'arbiter'); expected = [0, '', '']
    elif name == 'future-tags':
        detached = git(repo, 'commit-tree', git(repo, 'rev-parse', 'HEAD^{tree}'), '-m', 'future')
        git(repo, 'update-ref', 'refs/tags/frozen/contracts/253/99', detached)
        git(repo, 'update-ref', 'refs/tags/frozen/contracts/777/99', detached)
    second, b = call(installation, repo, state, path, blob, obj=object_id, mode=call_mode)
    reason = ('REFERENCE_STALE' if name.startswith('reference-') else
              'LIVE_DECISION_CACHED' if live else 'CORRUPT_CACHE_ACCEPTED' if name.startswith('cache-')
              else 'BLOB_ALIAS' if name == 'second-blob' else 'MAP_CHANGED')
    expect(second, expected, reason)
    if cold_required:
        require(b > 0, 'COMPOSITION_NOT_INVALIDATED' if name.startswith('tool-') else reason)
    elif not live or name == 'spawn-warm':
        require(b == 0, 'CACHE_NOT_REUSED', str(b))
    return {'cold': a, 'second': b}


def cells(template, names, base, canonical):
    failures = []
    for number, name in enumerate(names):
        target = base / (str(number) + '-' + name); target.mkdir(parents=True)
        try:
            metrics = cell(template, name, target, canonical)
            print('GREEN', name, json.dumps(metrics), flush=True)
        except Red as error:
            failures.append((name, error.reason))
            print('RED', name, error.reason, str(error), flush=True)
    return failures


def main():
    if sys.argv[1:2] == ['--driver']:
        return driver(sys.argv[2:])
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--model', action='store_true'); mode.add_argument('--stabs', action='store_true')
    mode.add_argument('--repo', type=Path); mode.add_argument('--catalog', action='store_true')
    mode.add_argument('--sintaksis', action='store_true')
    parser.add_argument('--case', choices=CELLS)
    args = parser.parse_args()
    if args.catalog:
        print('CELLS', len(CELLS), 'STABS', len(LINKS))
        expected = ''.join('\t'.join((name, *values)) + '\n' for name, values in LINKS.items())
        require((HERE / 'stabs.tsv').read_text() == expected, 'STABS_CATALOG_DRIFT')
        for name, binding in LINKS.items():
            print('STAB_BIND', name, *binding)
        return 0
    if args.sintaksis:
        for path in HERE.glob('*.py'):
            ast.parse(path.read_text(), filename=str(path))
        runner = HERE / 'red_karta_kesh_253.sh'
        for command in (['bash', '-n', runner], [os.environ['VALIDATE_STD_SHELLCHECK'], runner]):
            result = execute(command)
            if result.returncode:
                raise RuntimeError(result.stdout + result.stderr)
        print('SYNTAX 0'); return 0
    with tempfile.TemporaryDirectory(prefix='karta253-') as scratch:
        base = Path(scratch)
        canonical = base / 'canonical'; source(canonical, canonical=True)
        template = base / 'template'; source(template, candidate=args.repo.resolve() if args.repo else None)
        if args.stabs:
            control = cells(template, CELLS, base / 'control', canonical)
            require(not control, 'HONEST_CONTROL_RED', repr(control))
            survivors = []
            for name, (bad, reason, good) in LINKS.items():
                subject = base / ('mutant-' + name); source(subject, mutant=name)
                failed = cells(subject, [bad, good], base / name, canonical)
                caught = failed == [(bad, reason)]
                print('STAB', name, 'NAMED_RED', caught, 'HONEST_NEIGHBOR',
                      not any(cell_name == good for cell_name, _ in failed), flush=True)
                if not caught:
                    survivors.append(name)
            print('STABS', len(LINKS), 'ЖИВЫХ', len(survivors), survivors)
            return int(bool(survivors))
        selected = [args.case] if args.case else CELLS
        failures = cells(template, selected, base / 'cases', canonical)
        print('CELLS', len(selected), 'FAILURES', len(failures), failures)
        return int(bool(failures))


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError, sqlite3.Error) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        sys.exit(2)
