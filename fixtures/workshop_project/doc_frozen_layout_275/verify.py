#!/usr/bin/env python3
"""275: real check_document CLI and exported loadFrozenSpec in independent Git worlds."""
import argparse
import ast
from copy import deepcopy
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

import catalog
import reference

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
ENV = {key: value for key, value in os.environ.items()
       if not key.startswith('GIT_') and key not in ('NODE_OPTIONS', 'NODE_PATH')}
ENV.update(GIT_CONFIG_GLOBAL='/dev/null', GIT_CONFIG_SYSTEM='/dev/null',
           NODE_NO_WARNINGS='1', PYTHONDONTWRITEBYTECODE='1')


def run(argv, cwd):
    return subprocess.run([str(x) for x in argv], cwd=cwd, env=ENV,
                          capture_output=True, text=True, timeout=30)


def git(root, *args):
    result = run(['git', '-c', 'user.name=architect', '-c', 'user.email=architect@fixture.local',
                  '-c', 'commit.gpgsign=false', '-c', 'tag.gpgsign=false',
                  '-c', 'core.hooksPath=/dev/null', '-C', root, *args], root)
    if result.returncode:
        raise RuntimeError('NOT_IMPLEMENTED: fixture git ' + result.stderr)
    return result.stdout.strip()


def put(root, path, value):
    target = root / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(value, encoding='utf-8')


def dump(value):
    return json.dumps(value, ensure_ascii=False, indent=2) + '\n'


def spec(section='Target'):
    # The profile and minimal package follow the existing _doc027.py:toy schema.
    return {'type': 'documentation', 'version': 1, 'profile': 'product',
            'outputs': {'markdown': 'docs/report.md', 'evidence': 'docs/report.json'},
            'required': {'sections': [section], 'scenarios': ['Read'], 'components': [],
                         'links': [], 'decisions': [], 'failures': ['Unavailable']},
            'assertions': [], 'sources': [], 'questions': []}


def contract(value):
    return '# Fixture Ёж\n\n## Док-приёмка\n\n```json\n' + dump(value) + '```\n'


def init(root):
    root.mkdir()
    git(root, 'init', '-q', '-b', 'main')


def commit(root):
    git(root, 'add', '-A')
    git(root, 'commit', '-qm', '275 independent fixture')
    return git(root, 'rev-parse', 'HEAD')


def tag(root, number, version):
    git(root, 'tag', '-a', f'frozen/contracts/{number}/{version}', '-m', '275 fixture')


def snapshot(root):
    return {str(path.relative_to(root)): (path.stat().st_mode,
            hashlib.sha256(path.read_bytes()).hexdigest())
            for path in root.rglob('*') if path.is_file()}


def build(base, row):
    name, path, kind, expected_rc = row
    root = base / name
    init(root)
    number = Path(path).name.split('-', 1)[0] if kind != 'invalid' else '185'
    current_spec = spec()
    initial_spec = spec('Old') if kind == 'latest' else current_spec
    put(root, path, contract(initial_spec))
    other = ('contracts/' + Path(path).name if path.startswith('.harness/')
             else '.harness/contracts/' + Path(path).name)
    if kind == 'dual':
        put(root, other, contract(spec('Decoy')))
    if kind == 'missing-path':
        put(root, other, contract(spec('Decoy')))
        (root / path).unlink()
    pkg = {'version': 1, 'profile': 'product', 'document_date': '2026-12-25',
           'sections': [] if kind == 'bad-package' else [{'id': 'Target'}],
           'scenarios': [{'id': 'Read', 'actor': 'Reader', 'input': 'document',
                          'outcomes': [{'id': 'Ready', 'kind': 'success', 'result': 'read'},
                                       {'id': 'Unavailable', 'kind': 'failure', 'result': 'refuse'}]}],
           'components': [], 'links': [], 'decisions': [],
           'failures': [{'id': 'Unavailable', 'result': 'refuse'}],
           'questions': [], 'assertions': [], 'evidence': []}
    put(root, 'docs/report.json', dump(pkg))
    put(root, 'docs/report.md', '# Report\n\n<!-- doc:section Target -->\nText.\n')
    selected_commit = commit(root)
    if kind != 'no-tag':
        tag(root, number + '0' if kind == 'wrong-number-tag' else number, 2 if kind == 'latest' else 1)
    if kind == 'latest':
        put(root, path, contract(current_spec))
        selected_commit = commit(root)
        tag(root, number, 10)
        # Unrelated and nonnumeric versions must not change numeric selection.
        tag(root, number + '0', 99)
        git(root, 'tag', '-a', f'frozen/contracts/{number}/draft', '-m', 'not a version')
    if kind == 'working-copy':
        put(root, path, contract(spec('WorkingTreePoison')))
    if kind == 'missing-path':
        put(root, path, contract(current_spec))  # present only in worktree, never frozen
    cwd = root
    foreign = None
    if kind == 'foreign-cwd':
        foreign = base / (name + '-foreign')
        init(foreign)
        put(foreign, path, contract(spec('ForeignPoison')))
        commit(foreign)
        tag(foreign, number, 1)
        cwd = foreign
    library = None if expected_rc == 2 else {
        'spec': deepcopy(current_spec), 'version': 10 if kind == 'latest' else 1,
        'commit': selected_commit}
    stderr = (f'NOT_IMPLEMENTED: нет frozen-спеки для {path}\n' if expected_rc == 2 else
              'ОТКАЗ DOC: package: package.sections не покрывает required: Target\n'
              if expected_rc == 1 else '')
    return {'root': root, 'path': path, 'cwd': cwd, 'foreign': foreign,
            'expected': (expected_rc, '', stderr, library)}


def sources(repo, model=False, mutation=''):
    files = {}
    for path in catalog.FILES:
        if model:
            result = run(['git', '-C', repo, 'show', catalog.BASE + ':' + path], repo)
            if result.returncode:
                raise RuntimeError('NOT_IMPLEMENTED: immutable BASE ' + path + ' ' + result.stderr)
            files[path] = result.stdout
        else:
            files[path] = (repo / path).read_text()
    return reference.prepare(files, mutation) if model else files


def install(base, files):
    target = base / 'installation'
    init(target)
    for path, text in files.items():
        put(target, path, text)
    commit(target)
    return target


def evaluate(target, world):
    root, path = world['root'], world['path']
    expected_rc, expected_out, expected_err, expected_library = deepcopy(world['expected'])
    roots = [root, target] + ([world['foreign']] if world['foreign'] else [])
    before = [snapshot(item) for item in roots]
    result = run(['bash', target / 'scripts/check_document.sh', '--root', root,
                  '--contract', path, '--check'], world['cwd'])
    loaded = run(['node', HERE / 'load_probe.mjs', target / 'scripts/doc_contract.ts', root, path],
                 world['cwd'])
    reasons = []
    if (result.returncode, result.stdout, result.stderr) != (expected_rc, expected_out, expected_err):
        reasons.append('cli')
    try:
        value = json.loads(loaded.stdout)
    except ValueError:
        value = 'INVALID_LIBRARY_JSON'
    if loaded.returncode != 0 or loaded.stderr != '' or value != expected_library:
        reasons.append('library')
    if before != [snapshot(item) for item in roots]:
        reasons.append('read-only')
    return reasons, {'cli_rc': result.returncode, 'stdout': result.stdout,
                     'stderr': result.stderr, 'library_rc': loaded.returncode,
                     'library_stdout': loaded.stdout, 'library_stderr': loaded.stderr}


def scratch():
    parent = ROOT / 'tmp' / 'doc275'
    parent.mkdir(parents=True, exist_ok=True)
    return tempfile.TemporaryDirectory(prefix='world-', dir=parent)


def selected(case):
    rows = [row for row in catalog.CASES if not case or row[0] == case]
    if not rows:
        raise RuntimeError('NOT_IMPLEMENTED: empty case selection ' + str(case))
    return rows


def suite(repo, model=False, case=None, stage=False):
    failed = set()
    with scratch() as directory:
        base = Path(directory)
        target = install(base, sources(repo, model))
        for row in selected(case):
            problems, raw = evaluate(target, build(base, row))
            print('RED' if problems else 'GREEN', row[0], ','.join(problems), dump(raw).strip())
            if problems:
                failed.add(row[0])
    print('CELLS', len(selected(case)), 'FAILURES', len(failed))
    if stage:
        if case:
            raise RuntimeError('NOT_IMPLEMENTED: stage requires full catalog')
        exact = failed == catalog.BEFORE_RED
        print('BEFORE_EXACT', exact, 'AFTER_GREEN', not failed)
        return int(bool(failed) and not exact)
    return int(bool(failed))


def stabs(repo):
    alive = 0
    rows = {row[0]: row for row in catalog.CASES}
    for mutation, (named, neighbor) in catalog.LINKS.items():
        with scratch() as directory:
            base = Path(directory)
            honest = install(base, sources(repo, True))
            worlds = {name: build(base, rows[name]) for name in (*named, neighbor)}
            for name, world in worlds.items():
                problems, raw = evaluate(honest, world)
                if problems:
                    raise RuntimeError('NOT_IMPLEMENTED: honest control ' + name + ' ' + dump(raw))
            files = sources(repo, True, mutation)
            for path, text in files.items():
                put(honest, path, text)
            for path in catalog.FILES:
                if path.endswith('.ts'):
                    result = run(['node', '--check', honest / path], base)
                    if result.returncode:
                        raise RuntimeError('NOT_IMPLEMENTED: invalid mutant syntax ' + result.stderr)
            for name in named:
                problems, raw = evaluate(honest, worlds[name])
                caught = bool(problems)
                print('STAB', mutation, 'CONTROL', name, 'GREEN', 'NAMED_RED', caught,
                      ','.join(problems), dump(raw).strip())
                alive += int(not caught)
            problems, raw = evaluate(honest, worlds[neighbor])
            print('STAB', mutation, 'HONEST_NEIGHBOR', neighbor, not problems)
            if problems:
                raise RuntimeError('NOT_IMPLEMENTED: mutant neighbor ' + mutation + ' ' + dump(raw))
    print('STABS', len(catalog.LINKS), 'ZHIVYH', alive)
    return int(bool(alive))


def census():
    # Independently count literal AST rows, not the same runtime len twice.
    tree = ast.parse((HERE / 'catalog.py').read_text())
    literals = {node.targets[0].id: node.value for node in tree.body
                if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name)}
    rows = catalog.CASES
    if not rows or len(set(row[0] for row in rows)) != len(rows):
        raise RuntimeError('NOT_IMPLEMENTED: empty/duplicate catalog')
    assert len(literals['CASES'].elts) == len(rows)
    assert len(literals['LINKS'].keys) == len(catalog.LINKS)
    for name, path, kind, rc in rows:
        print('CASE', name, path, kind, rc)
    known = {row[0] for row in rows}
    for mutation, (named, neighbor) in catalog.LINKS.items():
        assert named and set(named) <= known and neighbor in known and neighbor not in named
        print('LINK', mutation, 'NAMED', ','.join(named), 'NEIGHBOR', neighbor)
    print('CELLS', len(rows), 'STABS', len(catalog.LINKS), 'BEFORE_RED', len(catalog.BEFORE_RED))
    return 0


def syntax(repo):
    for path in HERE.glob('*.py'):
        ast.parse(path.read_text(), filename=str(path))
    result = run(['node', '--check', HERE / 'load_probe.mjs'], ROOT)
    if result.returncode:
        sys.stderr.write(result.stderr)
        return result.returncode
    result = run(['bash', repo / 'scripts/validate_std.sh', 'bash',
                  HERE / 'red_doc_frozen_layout_275.sh'], repo)
    sys.stdout.write(result.stdout)
    sys.stderr.write(result.stderr)
    return result.returncode


def forward(repo):
    with scratch() as directory:
        base = Path(directory)
        target = install(base, sources(repo, True))
        world = build(base, catalog.CASES[0])
        before, _ = evaluate(target, world)
        put(target, 'later-version', 'new own and foreign freeze\n')
        commit(target)
        tag(target, '275', 99)
        tag(target, '999', 99)
        after, raw = evaluate(target, world)
        print('FORWARD', not before and not after, dump(raw).strip())
        return int(bool(before or after))


def main():
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--repo', type=Path)
    mode.add_argument('--model', action='store_true')
    mode.add_argument('--stabs', action='store_true')
    mode.add_argument('--catalog', action='store_true')
    mode.add_argument('--sintaksis', action='store_true')
    mode.add_argument('--forward', action='store_true')
    parser.add_argument('--case')
    parser.add_argument('--stage-check', action='store_true')
    args = parser.parse_args()
    if args.catalog:
        return census()
    if args.sintaksis:
        return syntax(ROOT)
    if args.stabs:
        return stabs(ROOT)
    if args.forward:
        return forward(ROOT)
    return suite((args.repo or ROOT).resolve(), args.model, args.case, args.stage_check)


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, RuntimeError, AssertionError, subprocess.SubprocessError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        sys.exit(2)
