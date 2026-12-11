#!/usr/bin/env python3
"""251: real consumer CLI, real Git/parser, controlled process-channel faults."""
import argparse
import ast
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from build import BASE, LINKS, PREFIX, install

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CELLS = ('clean', 'warning-valid', 'warning-invalid', 'tool-error', 'mixed-invalid',
         'embedded-prefix', 'near-prefix', 'warning-rc2-empty', 'warning-rc2-stdout',
         'blank-lines', 'other-blob-blocks', 'cache-valid', 'cache-mixed-rc0', 'cache-invalid',
         'cache-error', 'future-tags', 'real-reference')
ENV = {k: v for k, v in os.environ.items() if not k.startswith(('GIT_', 'HARNESS_', 'ODIN_'))}
ENV.update(GIT_CONFIG_GLOBAL='/dev/null', GIT_CONFIG_SYSTEM='/dev/null',
           GIT_CONFIG_NOSYSTEM='1', PYTHONDONTWRITEBYTECODE='1')


def run(args, cwd=None, env=None):
    p = subprocess.run([str(x) for x in args], cwd=cwd, env={**ENV, **(env or {})},
                       capture_output=True, text=True, timeout=120)
    if 'Traceback (most recent call last):' in p.stderr:
        raise RuntimeError('SUBJECT_CRASH ' + p.stderr)
    return p


def git(repo, *args, author='critic'):
    p = run(['git', '-C', repo, '-c', 'user.name=' + author,
             '-c', 'user.email=' + author + '@test.local', '-c', 'core.hooksPath=/dev/null',
             '-c', 'commit.gpgsign=false', *args])
    if p.returncode:
        raise RuntimeError('GIT_WORLD ' + p.stderr)
    return p.stdout.strip()


def put(root, path, text):
    target = root / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text)
    return target


def world(base, installation, name):
    repo, state = base / 'repo', base / 'state'
    repo.mkdir(); state.mkdir()
    git(repo, 'init', '-q', '--template=', '-b', 'main')
    git(repo, 'remote', 'add', 'origin', 'https://example.invalid/world251.git')
    profile = json.loads((installation / 'harness.project.json').read_text())
    profile.pop('contextPack', None)
    profile['repoId'] = 'world251'
    profile['git']['canonicalRemote'] = 'https://example.invalid/world251.git'
    profile['judges'] = {}
    put(repo, 'harness.project.json', json.dumps(profile))
    put(repo, 'registry/harness-project.json', (installation / 'registry/harness-project.json').read_text())
    put(repo, '.github/workflows/ci.yml', 'name: fixture\n')
    git(repo, 'add', '.'); git(repo, 'commit', '-qm', 'world251')
    invalid = name in ('warning-invalid', 'mixed-invalid', 'embedded-prefix', 'near-prefix',
                       'cache-invalid', 'cache-error', 'other-blob-blocks')
    records, addresses = [], {}
    subjects = ('361', '362', '363') if name == 'other-blob-blocks' else ('361', '362')
    for number in subjects:
        obj = git(repo, 'rev-parse', 'HEAD')
        path = f'verdicts/critic/contracts-{number}-v1.md'
        text = f'FAIL\nOBJECT={obj}\nСУД: предмет={number}; роль=critic; вызов=1; сессия=Judge{number};\n## Карта классов\n'
        text += ''.join(f'К-{n:02}: {"блок" if n == 6 and (number != "362" or invalid) else "н/п"} — вход {number}\n'
                        for n in range(1, 18) if not (invalid and number == '362' and n == 17))
        if name == 'real-reference' and number == '362':
            source = text[:text.index('## Карта классов')] + '## Карта классов\n' + ''.join(
                f'К-{n:02}: {"блок" if n == 6 else "чисто"} — контроль\n' for n in range(1, 18))
            put(repo, 'verdicts/critic/contracts-362-v1-vyzov1.md', source.replace('FAIL\n', 'accept\n', 1))
            text = text[:text.index('## Карта классов')] + '## Карта классов\n' + ''.join(
                f'К-{n:02}: без изменений с вызова 1.\n' for n in range(1, 18))
            # Different phase-call from the source, same critic phase.
            text = text.replace('вызов=1;', 'вызов=2;')
            path = 'verdicts/critic/contracts-362-v1-vyzov2.md'
        put(repo, path, text)
        git(repo, 'add', '.'); git(repo, 'commit', '-qm', 'Judge' + number)
        addresses[number] = (git(repo, 'rev-parse', 'HEAD'), path)
        records.append(dict(t='START', repoId='world251', subjectId=number,
                            klass='sudja', rol='critic', object=obj, holder='Judge' + number))
    put(state, 'uchet.jsonl', ''.join(json.dumps(x) + '\n' for x in records))
    return repo, state, addresses


# This adapter always executes the actual Bash/parser first. It changes only the
# requested process channels/exit status, never invents or parses map output.
ADAPTER = '''#!{python}
import json, os, subprocess, sys
p = subprocess.run(['/usr/bin/bash', *sys.argv[1:]], capture_output=True)
if 'karta171' in sys.argv:
    with open(os.environ['PROBE251_LOG'], 'a') as f: f.write('exec\\n')
if 'karta171' in sys.argv and '362' in sys.argv[-1]:
    fault = json.loads(os.environ['PROBE251_FAULT'])
    p.stderr += fault['stderr'].encode()
    if fault['rc'] is not None: p.returncode = fault['rc']
    if fault['empty']: p.stdout = b''
sys.stdout.buffer.write(p.stdout)
sys.stderr.buffer.write(p.stderr)
sys.exit(p.returncode)
'''


def upstream249(installation, base):
    # Already-frozen upstream construction, not a second map decoder.
    source = installation / 'fixtures/workshop_project/karta_utf8_249/build.py'
    spec = importlib.util.spec_from_file_location('upstream249', source)
    module = importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
    dependency = base / 'upstream249'
    module.install(ROOT, dependency, model=True)
    for path in ('scripts/lib_karta_sdachi.sh', 'scripts/karta_registry.py'):
        shutil.copyfile(dependency / path, installation / path)


def cell(template, base, name):
    installation = base / 'installation'
    shutil.copytree(template, installation)
    if name == 'real-reference':
        upstream249(installation, base)
    repo, state, addresses = world(base, installation, name)
    warning = PREFIX + json.dumps({'commit': addresses['361'][0], 'path': addresses['361'][1],
                                   'reason': 'historical dependency skipped'}, ensure_ascii=False) + '\n'
    invalid_warning = PREFIX + json.dumps({'commit': addresses['362'][0], 'path': addresses['362'][1],
        'reason': 'карта 16 строк: нет: К-17'}, ensure_ascii=False, separators=(',', ':')) + '\n'
    emitted = '' if name in ('clean', 'real-reference') else warning
    if name in ('tool-error', 'cache-error'): emitted = 'TOOL251_ERROR\n'
    if name in ('mixed-invalid', 'cache-mixed-rc0'): emitted += 'TOOL251_ERROR\n'
    if name == 'embedded-prefix': emitted = 'context: ' + warning
    if name == 'near-prefix': emitted = warning.replace('SKIPPED ', 'SKIPPED: ', 1)
    if name == 'blank-lines': emitted = '\n  \n' + warning + '\n\t\n'
    fault = dict(stderr=emitted, rc=2 if name.startswith('warning-rc2') or name == 'tool-error' else None,
                 empty=name == 'warning-rc2-empty')
    bin_dir = base / 'bin'
    wrapper = put(bin_dir, 'bash', ADAPTER.format(python=sys.executable)); wrapper.chmod(0o755)
    log = put(base, 'exec.log', '')
    env = dict(PATH=str(bin_dir) + os.pathsep + ENV['PATH'], HARNESS_PROJECT_LAYER_ROOT=str(repo),
               PROBE251_LOG=str(log), PROBE251_FAULT=json.dumps(fault))
    cached = name.startswith('cache-') or name == 'future-tags'
    obj = git(repo, 'rev-parse', 'HEAD')
    command = ['python3', '-B', installation / 'scripts/lib_klass_nahodki.py', '--repo', repo,
               '--sostojanie', state, '--role', 'critic'] + (['--object', obj] if cached else [])
    expected_rc = 1 if name in ('other-blob-blocks', 'real-reference') else 0
    expected_warning = '' if name == 'clean' else warning
    if name in ('warning-invalid', 'cache-invalid', 'other-blob-blocks'):
        expected_warning += invalid_warning
    if name in ('tool-error', 'mixed-invalid', 'embedded-prefix', 'near-prefix',
                'warning-rc2-empty', 'warning-rc2-stdout', 'cache-error'):
        expected_rc = 2
    before = ((state / 'uchet.jsonl').read_bytes(), git(repo, 'rev-parse', 'HEAD'),
              git(repo, 'ls-files', '--stage'), {str(p.relative_to(repo)): p.read_bytes()
                for p in repo.rglob('*') if p.is_file() and '.git' not in p.relative_to(repo).parts})
    results = []
    if name == 'real-reference':
        bad = repo / 'verdicts/critic/broken.md'
        raw = b'accept\n' + b'x' * 8192 + b'\xd1'
        bad.write_bytes(raw); git(repo, 'add', '.'); git(repo, 'commit', '-qm', 'historical bytes', author='architect')
        bad_commit = git(repo, 'rev-parse', 'HEAD')
        bad_blob = git(repo, 'rev-parse', 'HEAD:verdicts/critic/broken.md')
        try:
            raw.decode('utf-8')
        except UnicodeDecodeError as error:
            expected_warning = PREFIX + json.dumps(
                {'commit': bad_commit, 'path': 'verdicts/critic/broken.md', 'blob': bad_blob,
                 'reason': 'blob не UTF-8: ' + str(error)},
                ensure_ascii=False, separators=(',', ':')) + '\n'
        bad.unlink(); git(repo, 'add', '.'); git(repo, 'commit', '-qm', 'remove broken', author='architect')
        # HEAD/index oracle is frozen after world construction, before subject.
        before = (before[0], git(repo, 'rev-parse', 'HEAD'), git(repo, 'ls-files', '--stage'), before[3])
    calls = 2 if cached else 1
    errors = []
    for attempt in range(calls):
        if attempt and name == 'future-tags':
            origin = base / 'origin.git'; git(base, 'init', '--bare', '-q', origin)
            git(repo, 'remote', 'set-url', 'origin', str(origin))
            git(repo, 'tag', 'frozen/contracts/251/9'); git(repo, 'tag', 'frozen/contracts/777/1')
            git(repo, 'push', 'origin', 'HEAD:refs/heads/main', '--tags')
        log.write_text('')
        p = run(command, env=env)
        count = len(log.read_text().splitlines())
        detail = dict(attempt=attempt, rc=p.returncode, stdout=p.stdout, stderr=p.stderr, parser_exec=count)
        results.append(detail)
        if p.returncode != expected_rc or p.stdout:
            errors.append('RESULT_RC')
        if expected_rc == 2:
            if 'NOT_IMPLEMENTED: ODIN_KLASS_UNAVAILABLE KARTA_UNAVAILABLE ' not in p.stderr:
                errors.append('TOOL_REFUSAL')
            if name in ('mixed-invalid', 'tool-error', 'cache-error') and 'TOOL251_ERROR' not in p.stderr:
                errors.append('TOOL_REASON')
            if name in ('mixed-invalid', 'warning-rc2-empty', 'warning-rc2-stdout'):
                if (p.stderr.splitlines().count(warning.rstrip('\n')) != 1
                        or not p.stderr.startswith(warning + 'NOT_IMPLEMENTED: ODIN_KLASS_UNAVAILABLE ')):
                    errors.append('WARNING_FORWARD')
            if name in ('embedded-prefix', 'near-prefix') and not p.stderr.startswith('NOT_IMPLEMENTED: '):
                errors.append('FALSE_WARNING')
        elif name == 'real-reference':
            if p.stderr != expected_warning + 'ОТКАЗ: ODIN_KLASS К-06\n':
                errors.append('REAL_REFERENCE')
        else:
            expected = expected_warning + ('ОТКАЗ: ODIN_KLASS К-06\n' if expected_rc == 1 else '')
            if p.stderr != expected: errors.append('CHANNEL_BYTES')
        if cached and attempt and name != 'cache-error' and count:
            errors.append('WARM_PARSER_EXEC')
        if cached and name == 'cache-error' and count == 0:
            errors.append('ERROR_CACHED')
    after = ((state / 'uchet.jsonl').read_bytes(), git(repo, 'rev-parse', 'HEAD'), git(repo, 'ls-files', '--stage'),
             {str(p.relative_to(repo)): p.read_bytes() for p in repo.rglob('*')
              if p.is_file() and '.git' not in p.relative_to(repo).parts})
    if after != before: errors.append('WORLD_CHANGED')
    return not errors, dict(cell=name, errors=errors, observed=results)


def suite(repo, is_model=False, selected=None, stab=None):
    failures = []
    with tempfile.TemporaryDirectory(prefix='warning251-', dir=ROOT / 'tmp') as tmp:
        base = Path(tmp); template = base / 'template'
        install(repo, template, is_model, stab)
        for name in selected or CELLS:
            scratch = base / name; scratch.mkdir()
            ok, detail = cell(template, scratch, name)
            print('OBSERVED', json.dumps(detail, ensure_ascii=False), flush=True)
            if not ok:
                failures.append(name); print('RED', name, ','.join(detail['errors']), flush=True)
    print('CELLS', len(selected or CELLS), 'FAILURES', len(failures), flush=True)
    return failures


def main():
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--repo', type=Path); group.add_argument('--model', action='store_true')
    group.add_argument('--stabs', action='store_true'); group.add_argument('--catalog', action='store_true')
    group.add_argument('--sintaksis', action='store_true')
    parser.add_argument('--case', choices=CELLS)
    args = parser.parse_args()
    (ROOT / 'tmp').mkdir(exist_ok=True)
    if args.catalog:
        assert CELLS and len(CELLS) == len(set(CELLS)) and all(set(pair) <= set(CELLS) for pair in LINKS.values())
        print('CELLS', len(CELLS), 'STABS', len(LINKS))
        for name, pair in LINKS.items(): print('STAB_BIND', name, *pair)
        return 0
    if args.sintaksis:
        for path in HERE.glob('*.py'): ast.parse(path.read_text(), filename=str(path))
        shell = HERE / 'red_karta_preduprezhdenija_251.sh'
        for command in (['bash', '-n', shell], [os.environ['VALIDATE_STD_SHELLCHECK'], shell]):
            p = run(command)
            if p.returncode: raise RuntimeError('SYNTAX ' + p.stdout + p.stderr)
        print('SYNTAX 0'); return 0
    if args.stabs:
        if suite(ROOT, True): raise RuntimeError('HONEST_CONTROL_FAILED')
        alive = []
        for name, (bad, good) in LINKS.items():
            failures = suite(ROOT, True, [bad, good], name)
            caught, neighbor = bad in failures, good not in failures
            print('STAB', name, 'NAMED_RED', caught, 'HONEST_NEIGHBOR', neighbor, flush=True)
            if not caught or not neighbor: alive.append(name)
        print('STABS', len(LINKS), 'ЖИВЫХ', len(alive)); return int(bool(alive))
    return int(bool(suite((args.repo or ROOT).resolve(), args.model, [args.case] if args.case else None)))


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, ValueError, AssertionError, RuntimeError, subprocess.SubprocessError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr); sys.exit(2)
