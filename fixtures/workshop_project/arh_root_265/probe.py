#!/usr/bin/env python3
"""265: real pre_judge/model doors in isolated installation and judge Git worlds."""
import argparse
import ast
import hashlib
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tarfile
import tempfile

import cases
import reference

HERE = Path(__file__).resolve().parent
ROOT = reference.ROOT


def environment():
    env = {k: v for k, v in os.environ.items()
           if not k.startswith(('GIT_', 'HARNESS_', 'SESSION_', 'NEXT_ID_'))}
    env.update(GIT_CONFIG_GLOBAL='/dev/null', GIT_CONFIG_SYSTEM='/dev/null', PYTHONDONTWRITEBYTECODE='1')
    return env


def run(argv, cwd, env=None):
    return subprocess.run(list(map(str, argv)), cwd=cwd, env=environment() if env is None else env,
                          capture_output=True, timeout=90)


def git(root, *args):
    p = run(['git', '-C', root, '-c', 'core.hooksPath=/dev/null', '-c', 'commit.gpgsign=false',
             '-c', 'user.name=architect', '-c', 'user.email=architect@dev-harness.local', *args], root)
    if p.returncode:
        raise RuntimeError('GIT_WORLD ' + repr(args) + ' ' + p.stderr.decode())
    return p.stdout.decode().strip()


def put(root, path, body):
    p = root / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(body.encode() if isinstance(body, str) else body)
    return p


def init(root):
    root.mkdir()
    git(root, 'init', '-q', '-b', 'main')
    put(root, 'model.txt', 'synthetic architecture\n')
    git(root, 'add', '.')
    git(root, 'commit', '-qm', 'initial model')
    git(root, 'switch', '-qc', 'wip/265/critic')


def state(root):
    files = tuple((str(p.relative_to(root)), p.read_bytes()) for p in sorted(root.rglob('*'))
                  if p.is_file() and '.git' not in p.relative_to(root).parts)
    return (git(root, 'rev-parse', 'HEAD'), git(root, 'for-each-ref', '--format=%(refname) %(objectname)'),
            (root / '.git/index').read_bytes(), (root / '.git/config').read_bytes(), files)


def trace(root, session, model, obj, empty=False):
    events = [] if empty else [
        {'type': 'message', 'message': {'role': 'user', 'content': [{'type': 'text', 'text': 'OBJECT=' + obj}]}},
        {'agent': 'critic'},
        {'type': 'model_change', 'model': model, 'resolvedModelIsFallback': False},
    ]
    put(root, 'sessions/' + session + '.jsonl',
        ''.join(json.dumps(e, separators=(',', ':')) + '\n' for e in events))


def static(candidate, name):
    tree = ast.parse(candidate)
    calls = [node for node in ast.walk(tree) if isinstance(node, ast.Call) and
             isinstance(node.func, ast.Name) and node.func.id == 'call' and node.args and
             isinstance(node.args[0], ast.List) and any(isinstance(v, ast.Constant) and
             v.value == 'check_sud_model.sh' for v in ast.walk(node.args[0]))]
    if len(calls) != 1:
        raise RuntimeError('CHECK_SUD_CALL_NOT_UNIQUE')
    if name == 'static-no-judge-root':
        ok = not any(isinstance(v, ast.Constant) and v.value == '--root' for v in ast.walk(calls[0]))
    else:
        # AST equality proves no other executable branch changed; comments are not behavior.
        text = candidate.decode().replace(reference.GATE_TAIL + reference.ROOT_PAIR, reference.GATE_TAIL)
        ok = ast.dump(ast.parse(text)) == ast.dump(ast.parse(reference.repair(reference.blob(reference.SUBJECT))))
    print(('GREEN ' if ok else 'RED ') + name, flush=True)
    return ok, False


def cell(tools, scratch, name, wrong=None):
    mode, scenario = name.split('-', 1)
    with tempfile.TemporaryDirectory(prefix='cell265-', dir=scratch) as temporary:
        world = Path(temporary)
        judge, project = world / 'judge', world / 'architecture'
        init(judge)
        init(project)
        obj = git(project, 'rev-parse', 'HEAD')
        registry = reference.blob('config/agent_models.json')
        if mode == 'station':
            put(judge, 'config/agent_models.json', registry)
        else:
            put(judge, 'harness.project.json', json.dumps({'schemaVersion': 1, 'repoId': 'architecture',
                'language': 'bash', 'projectLayer': {'version': '1', 'profilePath': 'registry/project.json'}}))
            put(judge, 'registry/project.json', json.dumps({'schemaVersion': 1, 'version': '1',
                'projectId': 'architecture', 'workspaceId': 'judge'}))
            if (judge / 'config/agent_models.json').exists():
                raise RuntimeError('PROJECT_REGISTRY_PRESENT')
        # Resolve using the genuine installation tool, never reimplement roles->tiers.
        resolved = run(['node', tools / 'scripts/roles.ts', '--resolve-model', 'critic', '--root', tools], judge)
        if resolved.returncode:
            raise RuntimeError('MODEL_RESOLVER ' + resolved.stderr.decode())
        assigned = resolved.stdout.decode().strip().split('\t')[1]
        alternatives = json.loads(registry)['models'].values()
        foreign = next(m for m in alternatives if m != assigned)
        session = 'Critic265.alpha-9' if scenario == 'renamed-accept' else 'Critic265'
        actual_session = 'Other265' if scenario == 'foreign-session' else session
        fact = foreign if scenario == 'other-model' else assigned
        trace(world, actual_session, fact, 'b' * 40 if scenario == 'other-object' else obj,
              empty=scenario == 'native-empty')
        env = environment()
        env.update(HARNESS_SESSION_HOME=str(world / 'sessions'), TMPDIR=str(scratch))
        # Fault injection at the trace-source boundary only. The TSV for the foreign
        # session is produced by genuine models_actual; the checker and resolver are
        # never replaced. Empty transport and native-empty are distinct observations.
        source = tools / 'scripts/models_actual.sh'
        original = source.read_bytes()
        if scenario in ('foreign-session', 'empty-trace'):
            rows = b''
            if scenario == 'foreign-session':
                p = run(['bash', source, '--tsv', '--bind', '--session', actual_session], judge, env)
                if p.returncode:
                    raise RuntimeError('TRACE_SOURCE ' + p.stderr.decode())
                rows = p.stdout
            put(world, 'transport.tsv', rows)
            source.write_text('#!/usr/bin/env bash\ncat -- "$ARH265_TRANSPORT"\n')
            env['ARH265_TRANSPORT'] = str(world / 'transport.tsv')
        verdict = put(judge, 'verdicts/critic/architecture-42-' + obj + '.md', '\n'.join([
            'accept', 'OBJECT=' + obj, 'REPOSITORY=a3ka/CompliorOS-architecture',
            'PR=' + ('43' if scenario == 'wrong-pr' else '42'), 'AUTHOR_SESSION=Author265',
            'СУД: предмет=COMPLIOR-265; роль=critic; сессия=' + session, '', 'Synthetic accept.', '']))
        put(world, 'pr.json', json.dumps({'title': 'arch(L1): COMPLIOR-265', 'headRefOid': obj}))
        gh = put(world, 'bin/gh', '#!/usr/bin/env bash\ncat -- "$ARH265_PR"\n')
        gh.chmod(0o755)
        env.update(PATH=str(world / 'bin') + os.pathsep + env['PATH'], ARH265_PR=str(world / 'pr.json'))
        head = 'a' * 40 if scenario == 'wrong-head' else obj
        argv = ['bash', tools / 'scripts/pre_judge.sh', 'architecture-verdict', '--repo', judge,
                '--project', project, '--repository', 'a3ka/CompliorOS-architecture', '--pr', '42',
                '--head', head, '--file', verdict, '--critic-session', session]
        expected = cases.SCENARIOS[scenario]
        if scenario == 'native-empty':
            expected = (2, '', 'DOOR_INFRA_ERROR: external object tool: bash ' + str(source) +
                        ' --tsv --bind --session ' + session + '\n')
        before = state(judge), state(project)
        try:
            p = run(argv, judge, env)
        finally:
            source.write_bytes(original)
        unchanged = before == (state(judge), state(project))
        actual = p.returncode, p.stdout.decode(), p.stderr.decode()
        ok = actual == expected and unchanged
        named = wrong is not None and actual == wrong and unchanged
        print(('GREEN ' if ok else 'RED ') + name, json.dumps({'rc': actual[0], 'stdout': actual[1],
              'stderr': actual[2], 'unchanged': unchanged}, ensure_ascii=False), flush=True)
        return ok, named


def suite(archive, candidate, names, scratch, wrong=None):
    with tempfile.TemporaryDirectory(prefix='tools265-', dir=scratch) as temporary:
        tools = Path(temporary)
        with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
            tar.extractall(tools, filter='data')
        (tools / reference.SUBJECT).write_bytes(candidate)
        return [static(candidate, n) if n in cases.STATIC else cell(tools, scratch, n, wrong) for n in names]


def main():
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--repo', type=Path)
    for flag in ('model', 'stabs', 'catalog', 'sintaksis'):
        mode.add_argument('--' + flag, action='store_true')
    parser.add_argument('--case', choices=cases.CELLS)
    parser.add_argument('--before-implementation', action='store_true')
    a = parser.parse_args()
    if not cases.CELLS or len(set(cases.CELLS)) != len(cases.CELLS):
        raise RuntimeError('EMPTY_OR_DUPLICATE_CATALOG')
    if a.catalog:
        if any(red not in cases.CELLS or green not in cases.CELLS or red == green
               for red, green, _ in reference.LINKS.values()):
            raise RuntimeError('INVALID_LINK')
        print('CELLS', len(cases.CELLS), 'STABS', len(reference.LINKS))
        print('\n'.join(cases.CELLS))
        return 0
    scratch = ROOT / 'tmp/j'
    scratch.mkdir(parents=True, exist_ok=True)
    os.environ['TMPDIR'] = str(scratch)
    original = reference.blob(reference.SUBJECT)
    honest = reference.repair(original)
    if a.sintaksis:
        for path in HERE.glob('*.py'):
            ast.parse(path.read_bytes(), str(path))
        ast.parse(honest)
        for name in reference.LINKS:
            ast.parse(reference.mutant(name, original))
        for path in HERE.glob('*.sh'):
            p = run(['bash', ROOT / 'scripts/validate_std.sh', 'bash', path], ROOT)
            if p.returncode:
                sys.stdout.buffer.write(p.stdout)
                sys.stderr.buffer.write(p.stderr)
                return p.returncode
        print('SYNTAX')
        return 0
    p = run(['git', '-C', ROOT, 'archive', reference.BASE, 'scripts', 'config', 'registry'], ROOT)
    if p.returncode:
        raise RuntimeError('SNAPSHOT_ABSENT')
    archive = p.stdout
    if a.stabs:
        control = suite(archive, honest, cases.CELLS, scratch)
        if not all(ok for ok, _ in control):
            raise RuntimeError('HONEST_CONTROL_FAILED')
        alive = 0
        for name, (red, green, wrong) in reference.LINKS.items():
            mutant = reference.mutant(name, original)
            result = suite(archive, mutant, (red,), scratch, wrong)[0]
            neighbor = suite(archive, mutant, (green,), scratch)[0][0]
            killed = not result[0] and result[1]
            print('STAB', name, 'CONTROL', True, 'NAMED_RED', killed, 'HONEST_NEIGHBOR', neighbor, flush=True)
            alive += not (killed and neighbor)
        print('STABS', len(reference.LINKS), 'ZHIVYH', alive)
        return int(alive != 0)
    candidate = honest if a.model else (a.repo.resolve() / reference.SUBJECT).read_bytes()
    names = (a.case,) if a.case else cases.CELLS
    results = suite(archive, candidate, names, scratch)
    red = {n for n, (ok, _) in zip(names, results) if not ok}
    print('CELLS', len(names), 'FAILURES', len(red))
    if a.before_implementation:
        ok = red == cases.BEFORE_RED
        print('BEFORE_EXACT', ok, 'UNEXPECTED', sorted(red - cases.BEFORE_RED), 'MISSING', sorted(cases.BEFORE_RED - red))
        return int(not ok)
    return int(bool(red))


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except (OSError, RuntimeError, ValueError, StopIteration, subprocess.SubprocessError, tarfile.TarError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        raise SystemExit(2)
