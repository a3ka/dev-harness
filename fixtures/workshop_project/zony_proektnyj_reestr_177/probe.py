#!/usr/bin/env python3
"""177: memory-owned expectations, real Bash APIs and real check_zones CLI."""
import ast
import base64
import hashlib
import io
import json
import os
from pathlib import Path
import shutil
import shlex
import subprocess
import sys
import tarfile
import tempfile

sys.dont_write_bytecode = True
import build

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SCRATCH = ROOT / 'tmp/zony177'
SOURCE = json.loads((HERE / 'source.json').read_text())
ENV = {k: v for k, v in os.environ.items() if not k.startswith('GIT_') and k not in ('BASH_ENV', 'ENV', 'GITHUB_EVENT_NAME')}
ENV.update(GIT_CONFIG_GLOBAL='/dev/null', GIT_CONFIG_SYSTEM='/dev/null',
           GIT_AUTHOR_NAME='architect', GIT_AUTHOR_EMAIL='fixture@example.invalid',
           GIT_COMMITTER_NAME='architect', GIT_COMMITTER_EMAIL='fixture@example.invalid',
           GIT_AUTHOR_DATE=SOURCE['worlds']['date'], GIT_COMMITTER_DATE=SOURCE['worlds']['date'])


def run(args, cwd=None, data=None, env=None):
    p = subprocess.run([str(a) for a in args], cwd=cwd, env=ENV if env is None else env, input=data,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=SOURCE['runner']['timeout_seconds'])
    if p.returncode < 0 or p.returncode in (126, 127) or b'syntax error' in p.stderr or b'Traceback (' in p.stderr:
        raise RuntimeError('SUBJECT_TOOL_FAILURE: ' + repr((args, p.returncode, p.stderr)))
    return p.returncode, p.stdout, p.stderr


def git(root, *args, data=None):
    rc, out, err = run(['git', '-C', root, *args], data=data)
    if rc:
        raise RuntimeError('GIT_FAILURE: ' + repr((args, rc, err)))
    return out.decode().strip()


def put(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data.encode() if isinstance(data, str) else data)


def materialize(dest, repo, model=False, mutation=None):
    # All reference dependencies are a reachable, already existing commit, not
    # future frozen tags. Candidate mode reads candidate files without patching.
    if model:
        archive = subprocess.check_output(['git', '-C', str(ROOT), 'archive', build.BASE, 'scripts', 'registry/harness-project.json'])
        with tarfile.open(fileobj=io.BytesIO(archive)) as tf:
            tf.extractall(dest, filter='data')
        for path, text in build.reference().items():
            put(dest / path, text)
    else:
        shutil.copytree(repo / 'scripts', dest / 'scripts')
        shutil.copytree(repo / 'registry', dest / 'registry')
    if mutation:
        name, file, old, new, _, _ = mutation
        path = dest / file
        text = path.read_text()
        if text.count(old) != 1:
            raise RuntimeError('STAB_ANCHOR: ' + name)
        put(path, text.replace(old, new, 1))
    put(dest / 'registry/owner-overrides.tsv', b'')
    return dest


def profile(repo_id):
    return json.dumps({'schemaVersion': 1, 'repoId': repo_id, 'language': 'bash',
                       'projectLayer': {'version': '1', 'profilePath': '.harness/project-layer.json'},
                       'workflowPaths': {'contracts': '.harness/contracts', 'verdicts': '.harness/verdicts',
                                         'registry': '.harness/registry', 'fixtures': '.harness/fixtures', 'state': '.harness'}}) + '\n'


def world(root):
    root.mkdir()
    git(root, 'init', '-q')
    git(root, 'config', 'user.name', 'architect')
    git(root, 'config', 'user.email', 'fixture@example.invalid')
    put(root / 'harness.project.json', profile('Complior-agent'))
    put(root / '.harness/project-layer.json', '{"schemaVersion":1,"version":"1","projectId":"agent","workspaceId":"agent"}\n')
    for d in ('contracts', 'verdicts', 'registry', 'fixtures'):
        (root / '.harness' / d).mkdir(parents=True, exist_ok=True)
    put(root / '.harness/contracts/001-fixture.md', '# Fixture\nЗОНА architect: allowed.txt\n')
    put(root / '.harness/verdicts/critic/contracts-001-v1.md', 'accept\n')
    put(root / '.harness/registry/contracts.tsv', '')
    put(root / 'allowed.txt', 'allowed\n')
    commit(root, 'initial')
    git(root, 'tag', '-a', 'ustav/1', '-m', 'fixture charter')
    git(root, 'tag', '-a', 'frozen/contracts/001/1', '-m', 'fixture zones')
    paths = ['.harness/fixtures/ag100/a.md', '.harness/fixtures/private-ports/a.md',
             '.harness/fixtures/agent-local/cases.json', 'test/dialogue-shell.test.js',
             'test/fake-backend.test.js', 'test/fake-provider.test.js', 'test/run-controller.test.js']
    shas = []
    for i, path in enumerate(paths):
        put(root / path, f'world {i}\n')
        shas.append(commit(root, f'historical {i}'))
    return shas, paths


def commit(root, message):
    git(root, 'add', '-A')
    git(root, '-c', 'user.name=architect', '-c', 'user.email=fixture@example.invalid', 'commit', '-qm', message)
    return git(root, 'rev-parse', 'HEAD')


def row(sha, path, actor='*', key='check_zones/process', until='never'):
    return f'{key}\t{sha}\t{path}\t{actor}\tR-0330\t{until}\n'.encode()


def lookup(subject, root, sha, path, actor='architect', key='check_zones/process'):
    code = 'source "$1"; ROOT="$2"; if declare -F owner_override_project_init >/dev/null; then owner_override_project_init || exit 2; fi; owner_override_has "$3" "$4" "$5" "$6"'
    return run(['bash', '-c', code, 'lookup177', subject / 'scripts/lib_owner.sh', root, key, sha, path, actor])


def cache_lookup(subject, root, work, sha, path, cell):
    # Trace the real Git process; jq's transparent exec wrapper only counts
    # starts and preserves argv, streams and exit status of the real binary.
    trace = work / 'git-trace.jsonl'
    jq_log = work / 'jq-starts'
    statuses = work / 'statuses'
    bindir = work / 'bin'
    wrapper = bindir / 'jq'
    real_jq = shutil.which('jq', path=ENV.get('PATH'))
    if not real_jq:
        raise RuntimeError('CACHE_TOOL_MISSING: jq')
    put(wrapper, '#!/bin/bash\nif [ "${CACHE177_QUERY:-}" = 1 ]; then\n'
        + '  printf "jq\\n" >> ' + shlex.quote(str(jq_log))
        + '\nfi\nexec ' + shlex.quote(real_jq) + ' "$@"\n')
    wrapper.chmod(0o755)
    env = dict(ENV, PATH=str(bindir) + os.pathsep + ENV.get('PATH', ''))
    second_root = root
    switch = ''
    if cell == 'api-cache-denied':
        put(root / 'harness.project.json', profile('Other-project'))
    elif cell == 'api-cache-profile':
        replacement = work / 'foreign-profile.json'
        put(replacement, profile('Other-project'))
        switch = 'cp "$8" "$ROOT/harness.project.json"; init177 || exit 2;'
    elif cell in ('api-cache-root', 'api-cache-root-repo'):
        second_root = work / 'other-project'
        if cell == 'api-cache-root-repo':
            # Same immutable history, different current repoId after ROOT/init.
            shutil.copytree(root, second_root)
            put(second_root / 'harness.project.json', profile('Other-project'))
        else:
            shutil.copytree(root, second_root, ignore=shutil.ignore_patterns('.git'))
            git(second_root, 'init', '-q')
            commit(second_root, 'independent project root')
            # Same current repoId, but the sanctioned SHA is unavailable here.
        switch = 'ROOT="$8"; init177 || exit 2;'
    expected_rcs = [1, 1] if cell == 'api-cache-denied' else [0, 0]
    repeated_query = 2
    if switch:
        expected_rcs = [0, 1, 1]
        repeated_query = 3
    # Initialize once per context, not per lookup: calls stay in one Bash
    # process, so both successful and unsuccessful memory-cache hits matter.
    code = '''
source "$1"; ROOT="$2"
init177() {
  if declare -F owner_override_project_init >/dev/null; then
    owner_override_project_init
  fi
}
init177 || exit 2
query_number=0
: > "$6"; : > "$7"
query177() {
  GIT_TRACE2_EVENT="$7" CACHE177_QUERY=1 owner_override_has check_zones/process "$3" "$4" architect
  printf '%s\\n' "$?" >> "$5"
  query_number=$((query_number + 1))
  cp "$7" "$7.$query_number"
  cp "$6" "$6.$query_number"
}
query177 "$@"
''' + switch + '''
query177 "$@"
''' + ('query177 "$@"\n' if switch else '')
    arg = replacement if cell == 'api-cache-profile' else second_root
    got = run(['bash', '-c', code, 'cache177', subject / 'scripts/lib_owner.sh',
               root, sha, path, statuses, jq_log, trace, arg], env=env)
    ok, detail = result(got, 0, None)
    if not ok:
        return ok, detail
    actual_rcs = [int(x) for x in statuses.read_text().splitlines()]
    if actual_rcs != expected_rcs:
        return False, f'RESULT_RC: expected={expected_rcs} actual={actual_rcs}'
    def counts(query):
        events = [json.loads(x) for x in Path(f'{trace}.{query}').read_text().splitlines()]
        starts = [x['argv'] for x in events if x.get('event') == 'start']
        shows = [argv for argv in starts if 'show' in argv and sha + ':harness.project.json' in argv]
        return (len(starts), len(shows), len(Path(f'{jq_log}.{query}').read_text().splitlines()))

    snapshots = [(0, 0, 0)] + [counts(n) for n in range(1, len(expected_rcs) + 1)]
    # A miss must really read the historical profile, but its Git/jq pipeline
    # is not prescribed. Only a repeated query must start no new processes.
    for query in range(1, repeated_query):
        if snapshots[query][1] - snapshots[query - 1][1] < 1:
            return False, f'RESULT_CACHE: missing_git_show query={query} counts={snapshots[query]}'
    before, after = snapshots[repeated_query - 1:repeated_query + 1]
    delta = tuple(end - start for start, end in zip(before, after))
    detail = f'before={before} after={after} repeat_delta={delta} (git,git_show,jq)'
    if delta != (0, 0, 0):
        return False, 'RESULT_CACHE: ' + detail
    return True, f'rcs={actual_rcs} ' + detail


def cli(subject, root):
    return run(['bash', subject / 'scripts/check_zones.sh', root], cwd=root)


def cells():
    return ['cli-listed', 'cli-unlisted', 'cli-readiness-denied', 'cli-readiness-allowed', 'cli-invalid',
            'api-listed', 'api-absent', 'api-local', 'api-duplicate', 'api-invalid', 'api-local-invalid',
            'api-foreign', 'api-foreign-case', 'api-path-prefix', 'api-path-case', 'api-sha-prefix',
            'api-sha-case', 'api-actor', 'api-mint', 'api-other-door', 'station-unchanged', 'historical-seven',
            'api-local-conflict', 'api-station-conflict', 'api-unbound', 'api-missing', 'station-cli',
            'cli-foreign', 'api-foreign-newline', 'api-repo-prefix', 'api-repo-newline-exact',
            'api-cache-repeat', 'api-cache-denied', 'api-cache-profile', 'api-cache-root',
            'cli-library-link', 'api-library-relative', 'api-cache-root-repo',
            'api-until-future', 'api-scope-star', 'api-scope-directory']


def check_cell(subject, work, cell):
    root = work / 'project'
    shas, paths = world(root)
    station = subject / 'registry/owner-overrides.tsv'
    local = root / 'registry/owner-overrides.tsv'
    data = b''.join(row(s, p) for s, p in zip(shas, paths))
    put(station, data)
    expected = 0
    target_sha, target_path = shas[0], paths[0]
    actor = 'architect'
    key = 'check_zones/process'
    diag = None
    extra_sources = []
    expected_pairs = None
    if cell.startswith('api-cache-'):
        return cache_lookup(subject, root, work, target_sha, target_path, cell)
    if cell == 'cli-library-link':
        # A file link connects the physical library to a distinct installation.
        linked = work / 'linked'
        shutil.copytree(subject, linked)
        library = linked / 'scripts/lib_owner.sh'
        library.unlink()
        library.symlink_to(subject / 'scripts/lib_owner.sh')
        put(station, b'')
        extra_sources = [linked / 'registry/owner-overrides.tsv']
        subject = linked
        expected, diag = 1, 'коммит вне зоны:'
        expected_pairs = list(zip(shas, paths))
    elif cell == 'api-until-future':
        put(station, row(target_sha, target_path, until='2099-12-31'))
    elif cell == 'api-scope-star':
        target_path = 'file'
        put(station, row(target_sha, '*'))
    elif cell == 'api-scope-directory':
        target_path = 'dir/file'
        put(station, row(target_sha, 'dir/*'))
    elif cell == 'cli-unlisted':
        put(station, b''.join(data.splitlines(keepends=True)[1:]))
        expected, diag = 1, 'коммит вне зоны:'
    elif cell.startswith('cli-readiness'):
        target_path = '.harness/fixtures/stend/readiness-149.md'
        put(root / target_path, 'readiness\n')
        target_sha = commit(root, 'readiness 0e98f2f3 analogue')
        if cell.endswith('allowed'):
            put(station, data + row(target_sha, target_path))
        else:
            expected, diag = 1, 'коммит вне зоны:'
    elif cell in ('cli-invalid', 'api-invalid'):
        put(station, data + b'broken\n')
        expected, diag = (1 if cell.startswith('cli') else 2), 'OWNER_OVERRIDES_INVALID:'
    elif cell == 'api-local-invalid':
        put(local, b'broken\n')
        expected, diag = 2, 'OWNER_OVERRIDES_INVALID:'
    elif cell == 'api-absent':
        put(station, b'')
        expected = 1
    elif cell == 'api-local':
        put(station, b'')
        put(local, row(target_sha, target_path))
    elif cell == 'api-duplicate':
        put(local, row(target_sha, target_path))
    elif cell == 'api-local-conflict':
        put(local, row(target_sha, target_path + '.other'))
    elif cell == 'api-station-conflict':
        put(local, row(target_sha, target_path))
        put(station, row(target_sha, target_path + '.other'))
    elif cell == 'api-missing':
        station.unlink()
        expected = 1
    elif cell == 'api-unbound':
        target_sha = 'abcdef0123456789abcdef0123456789abcdef01'
        put(station, row(target_sha, target_path))
        expected = 1
    elif cell == 'cli-foreign':
        # One listed pair; transplant its exact immutable commit history into
        # a different project. Only repoId changes, not SHA/path/author.
        put(station, row(shas[-1], paths[-1]))
        put(local, b''.join(row(s, p) for s, p in zip(shas[:-1], paths[:-1])))
        put(root / 'harness.project.json', profile('Other-project'))
        target_sha, target_path = shas[-1], paths[-1]
        expected, diag = 1, 'коммит вне зоны:'
    elif cell == 'station-cli':
        shutil.copytree(subject / 'scripts', root / 'scripts')
        put(local, data)
        return result(cli(root, root), 0, None)
    elif cell in ('api-foreign', 'api-foreign-case'):
        put(root / 'harness.project.json', profile('Other-project' if cell == 'api-foreign' else 'complior-agent'))
        expected = 1
    elif cell in ('api-foreign-newline', 'api-repo-prefix'):
        put(root / 'harness.project.json', profile('Complior-agent\n' if cell == 'api-foreign-newline' else 'Complior-agent-extra'))
        expected = 1
    elif cell == 'api-repo-newline-exact':
        put(root / 'harness.project.json', profile('Project with newline\n'))
        target_sha = commit(root, 'literal JSON identity')
        target_path = 'harness.project.json'
        put(station, row(target_sha, target_path))
    elif cell == 'api-path-prefix':
        target_path += '.extra'
        expected = 1
    elif cell == 'api-path-case':
        target_path = target_path.upper()
        expected = 1
    elif cell == 'api-sha-prefix':
        target_sha = target_sha[:8]
        expected, diag = 2, 'OWNER_OVERRIDES_INVALID:'
    elif cell == 'api-sha-case':
        target_sha = target_sha.upper()
        expected, diag = 2, 'OWNER_OVERRIDES_INVALID:'
    elif cell == 'api-actor':
        put(station, row(target_sha, target_path, 'architect'))
        actor, expected = 'architect-extra', 1
    elif cell == 'api-mint':
        key = 'check_zones/mint'
        put(station, row(target_sha, target_path, key=key))
    elif cell == 'api-other-door':
        key = 'check_charter/permit'
        put(station, row(target_sha, target_path, key=key))
        expected = 1
    elif cell == 'station-unchanged':
        # Non-project API remains local even when an installation has another
        # registry. No init call opts unrelated doors into station fallback.
        put(local, row(target_sha, target_path))
        code = 'source "$1"; ROOT="$2"; owner_override_has "$3" "$4" "$5" architect'
        got = run(['bash', '-c', code, 'station177', subject / 'scripts/lib_owner.sh', root, key, target_sha, target_path])
        return result(got, 0, None)
    elif cell == 'historical-seven':
        evidence = json.loads((HERE / 'historical.json').read_text())
        # Real historical objects are shipped as immutable fixture evidence.
        # Only the commit/root-tree/profile-blob closure is needed by this API.
        for obj in evidence['objects']:
            raw = base64.b64decode(obj['data'], validate=True)
            actual = git(root, 'hash-object', '-w', '-t', obj['type'], '--stdin', data=raw)
            if actual != obj['sha']:
                raise RuntimeError('HISTORICAL_OBJECT_HASH')
        put(station, ''.join(evidence['rows']))
        errors = []
        for sha, path in evidence['queries']:
            got = lookup(subject, root, sha, path)
            ok, detail = result(got, 0, None)
            print('HISTORICAL', sha, 'ZELENO' if ok else 'KRASNO', detail)
            if not ok:
                errors.append((sha, detail))
        if errors:
            return False, 'RESULT_RC: ' + repr(errors)
        return True, 'HISTORICAL_SEVEN=7'
    def snapshot():
        return (git(root, 'rev-parse', 'HEAD'),
                tuple(p.read_bytes() if p.exists() else None for p in [station, local] + extra_sources))

    before = snapshot()
    if cell == 'api-library-relative':
        # Keep the late relative name resolvable in the new cwd as well:
        # the distinguishing result is the wrong registry, not a missing path.
        (root / 'scripts').mkdir()
        code = '''
source scripts/lib_owner.sh
cd "$1" || exit 2
ROOT="$1"
owner_override_project_init || exit 2
owner_override_has check_zones/process "$2" "$3" architect
'''
        got = run(['bash', '-c', code, 'relative177', root, target_sha, target_path], cwd=subject)
    else:
        got = cli(subject, root) if cell.startswith('cli-') else lookup(subject, root, target_sha, target_path, actor, key)
    after = snapshot()
    if before != after:
        return False, 'SUBJECT_MUTATED_INPUT'
    ok, detail = result(got, expected, diag)
    if ok and cell.startswith('cli-') and diag == 'коммит вне зоны:':
        failures = [x for x in got[2].decode().splitlines() if x.startswith('  FAIL ')]
        expected_lines = [
            f'  FAIL коммит вне зоны: architect {sha[:8]} {path} — зона автора (объединение всех замороженных): allowed.txt '
            for sha, path in (expected_pairs or [(target_sha, target_path)])]
        ok = failures == expected_lines
        if not ok:
            detail = 'RESULT_DIAG: expected exactly target pairs; ' + repr(failures)
    return ok, detail


def result(got, expected, diag):
    rc, out, err = got
    if rc != expected:
        return False, f'RESULT_RC: expected={expected} actual={rc} stdout={out!r} stderr={err!r}'
    if out or expected == 0 and any(line.startswith('  FAIL ') for line in err.decode().splitlines()):
        return False, f'RESULT_STREAM: stdout={out!r} stderr={err!r}'
    if diag and not any(x.startswith(diag) or x.startswith('  FAIL ') and diag in x for x in err.decode().splitlines()):
        return False, f'RESULT_DIAG: {diag!r} stderr={err!r}'
    if not diag and (out or err) and expected != 0:
        return False, f'RESULT_STREAM: stdout={out!r} stderr={err!r}'
    return True, f'rc={rc}'


def suite(repo, model, only=None, mutation=None):
    outcomes = {}
    for cell in only or cells():
        with tempfile.TemporaryDirectory(prefix='cell-', dir=SCRATCH) as tmp:
            work = Path(tmp)
            subject = materialize(work / 'installation', repo, model, mutation)
            ok, detail = check_cell(subject, work, cell)
            outcomes[cell] = (ok, detail)
            print(('ZELENO' if ok else 'KRASNO'), cell, detail)
    return outcomes


def main():
    SCRATCH.mkdir(parents=True, exist_ok=True)
    evidence_raw = (HERE / 'historical.json').read_bytes()
    evidence = json.loads(evidence_raw)
    census = SOURCE['census']
    if (hashlib.sha256(evidence_raw).hexdigest() != SOURCE['historical_sha256']
            or census['cells'] != len(cells()) or census['mutations'] != len(build.MUTATIONS)
            or census['bindings'] != len(build.MUTATIONS)
            or census['historical_shas'] != len(evidence['queries'])
            or census['historical_rows'] != len(evidence['rows'])
            or census['historical_objects'] != len(evidence['objects'])):
        raise RuntimeError('SOURCE_CENSUS_OR_EVIDENCE_MISMATCH')
    mode = sys.argv[1:]
    if mode == ['--catalog']:
        names = cells()
        if len(set(names)) != len(names) or not names or not build.MUTATIONS:
            raise RuntimeError('CATALOG_EMPTY_OR_DUPLICATE')
        for m in build.MUTATIONS:
            if m[4] not in names:
                raise RuntimeError('STAB_CELL_ABSENT')
            print('STAB', m[0], 'CELL', m[4], 'ASSERTION', m[5])
        print(f'KLETKI={len(names)} STABS={len(build.MUTATIONS)} BINDINGS={len(build.MUTATIONS)}')
        return 0
    if mode == ['--sintaksis']:
        for p in HERE.glob('*.py'):
            ast.parse(p.read_text(), filename=str(p))
        wrapper = HERE / 'red_zony_proektnyj_reestr_177.sh'
        for args in (['bash', '-n', wrapper], ['bash', ROOT / 'scripts/validate_std.sh', 'bash', wrapper]):
            rc, out, err = run(args)
            if rc:
                print(out.decode(), err.decode())
                return rc
        with tempfile.TemporaryDirectory(dir=SCRATCH) as tmp:
            for path, text in build.reference().items():
                p = Path(tmp) / Path(path).name
                put(p, text)
                if run(['bash', '-n', p])[0]:
                    raise RuntimeError('REFERENCE_SYNTAX')
        print('SYNTAX rc=0')
        return 0
    if mode == ['--model'] or mode == ['--stabs'] or len(mode) == 2 and mode[0] == '--repo':
        model = mode[0] != '--repo'
        repo = ROOT if model else Path(mode[1]).resolve()
        results = suite(repo, model)
        red = sum(not ok for ok, _ in results.values())
        print(f'KLETKI={len(results)} KRASNYE={red}')
        if red:
            return 1
        for control in build.HONEST_CONTROLS if model else ():
            honest = suite(repo, True, mutation=control)
            honest_red = sum(not ok for ok, _ in honest.values())
            print(f'{control[0]} KLETKI={len(honest)} KRASNYE={honest_red}')
            if honest_red:
                return 1
        if mode == ['--stabs']:
            alive = 0
            for mutation in build.MUTATIONS:
                r = suite(repo, True, [mutation[4]], mutation)[mutation[4]]
                caught = not r[0] and r[1].startswith(mutation[5] + ':')
                alive += not caught
                print('POJMAN' if caught else 'ZHIV', mutation[0], mutation[4])
            print(f'STABS={len(build.MUTATIONS)} ZHIVYH={alive}')
            return int(alive != 0)
        return 0
    raise RuntimeError('USAGE: --model|--stabs|--catalog|--sintaksis|--repo R')


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (RuntimeError, OSError, ValueError, subprocess.SubprocessError, tarfile.TarError) as exc:
        print('NOT_IMPLEMENTED:', exc, file=sys.stderr)
        sys.exit(2)
