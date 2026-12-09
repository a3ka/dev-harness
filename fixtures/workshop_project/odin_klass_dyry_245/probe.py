#!/usr/bin/env python3
"""245: real CLIs, Git/grammar and real hook, independent in-memory expectations."""
import argparse
import importlib.util
import io
import json
import os
from pathlib import Path
import shutil
import sqlite3
import subprocess
import sys
import tarfile
import tempfile
import time
sys.dont_write_bytecode = True
import model
import consumer_source

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BASE = 'bb27b5ba29257e64f81af4cecdd2a4bc037c8148'
SOURCE = HERE / 'source.json'
ENV = {k:v for k,v in os.environ.items() if not k.startswith(('GIT_', 'HARNESS_', 'ODIN_', 'OMP_'))}
ENV.update(GIT_CONFIG_GLOBAL='/dev/null', GIT_CONFIG_SYSTEM='/dev/null',
           PYTHONDONTWRITEBYTECODE='1')


class Red(Exception):
    pass


def run(args, cwd=None, env=None, timeout=60):
    return subprocess.run([str(x) for x in args], cwd=cwd, env={**ENV, **(env or {})},
                          capture_output=True, text=True, timeout=timeout)


def require(value, reason):
    if not value:
        raise Red(reason)


def git(repo, *args):
    p = run(['git', '-C', repo, '-c', 'user.name=architect',
             '-c', 'user.email=architect@dev-harness.local',
             '-c', 'core.hooksPath=/dev/null', '-c', 'commit.gpgsign=false', *args])
    if p.returncode:
        raise RuntimeError('GIT ' + repr(args) + p.stderr)
    return p.stdout.strip()


def put(root, path, text):
    dest = root / path
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(text)
    return dest


def install(base):
    dest = base / 'installation'
    dest.mkdir()
    p = subprocess.run(['git', '-C', str(ROOT), 'archive', BASE, 'scripts', 'config',
                        'registry', '.omp/extensions', '.omp/agents/architect.md',
                        '.omp/config.yml', 'harness.project.json', 'ops/server'], capture_output=True)
    if p.returncode:
        raise RuntimeError('PINNED_SNAPSHOT_MISSING ' + p.stderr.decode())
    with tarfile.open(fileobj=io.BytesIO(p.stdout)) as archive:
        archive.extractall(dest, filter='data')
    return dest


def overlay(installation, files):
    for path, text in files.items():
        put(installation, path, text)


def trace(installation, base, name):
    zone = base / 'journals'
    zone.mkdir()
    obj = 'a' * 40
    valid = 'Judge245-A'
    bad = 'Judge245Б'
    header = '{"agent":"critic"}\n'
    event = '{"type":"model_change","model":"test/model-A","resolvedModelIsFallback":false}\n'
    message = json.dumps(dict(type='message', message=dict(role='user', content=[dict(text='OBJECT='+obj)])))+'\n'
    put(zone, valid+'.jsonl', header+event+message)
    if name != 'trace-valid': put(zone, bad+'.jsonl', header+event+message)
    if name == 'trace-only-bad': (zone / (valid+'.jsonl')).unlink()
    before = {p.name:p.read_bytes() for p in zone.iterdir()}
    args = ['bash', installation / 'scripts/models_actual.sh', '--tsv', '--bind']
    if name == 'trace-explicit-bad': args += ['--session', bad]
    p = run(args, env={'HARNESS_SESSION_HOME':str(zone)})
    expected = f'critic\ttest/model-A\tallowed\t{valid}\t{obj}\n'
    if name in ('trace-explicit-bad', 'trace-only-bad'):
        require(p.returncode == 2 and not p.stdout, 'TRACE_EMPTY_OR_EXPLICIT rc='+str(p.returncode))
        if name == 'trace-explicit-bad': require(p.stderr.startswith('NOT_IMPLEMENTED: session-id вне алфавита '), 'EXPLICIT_DIAG')
        else: require('SESSION_ID_SKIPPED' in p.stderr and 'NOT_IMPLEMENTED:' in p.stderr, 'EMPTY_DIAG')
    else:
        require(p.returncode == 0 and p.stdout == expected, 'TRACE_ZONE '+repr((p.returncode,p.stdout,p.stderr)))
        require((p.stderr == '') if name == 'trace-valid' else
                p.stderr == 'ПРЕДУПРЕЖДЕНИЕ: SESSION_ID_SKIPPED '+bad+'\n', 'TRACE_WARNING '+repr(p.stderr))
    require(before == {p.name:p.read_bytes() for p in zone.iterdir()}, 'TRACE_CHANGED')


def bind(installation, base, name):
    zone = base / 'journals'
    zone.mkdir()
    obj = 'a' * 40
    valid = 'Judge245-A'
    data = ('{"agent":"critic"}\n'
            '{"type":"model_change","model":"test/model-A","resolvedModelIsFallback":false}\n'
            + json.dumps(dict(type='message', message=dict(
                role='user', content=[dict(text='OBJECT='+obj)])))+'\n')
    args = ['bash', installation/'scripts/models_actual.sh', '--tsv', '--bind']
    env = {'HARNESS_SESSION_HOME':str(zone)}
    if name == 'bind-newline-basename':
        bad = 'bad\nForged'
        put(zone, bad+'.jsonl', '{}\n')
        forged = put(base, 'Forged.jsonl', data)
        expected_explicit = (2, '', 'NOT_IMPLEMENTED: сессия не найдена: Forged\n')
        expected_mass = (2, '', 'ПРЕДУПРЕЖДЕНИЕ: SESSION_ID_SKIPPED '+bad+'\n'
                         'NOT_IMPLEMENTED: model_change событий в зоне нет\n')
        before = {p.name:p.read_bytes() for p in zone.iterdir()}
        outside = forged.read_bytes()
        observed = []
        for extra in (['--session', 'Forged'], []):
            p = run(args+extra, cwd=base, env=env)
            result = (p.returncode, p.stdout, p.stderr)
            observed.append(result)
            print('OBSERVED', name, json.dumps(dict(
                command=[str(arg) for arg in args+extra], rc=p.returncode,
                stdout=p.stdout, stderr=p.stderr), ensure_ascii=False), flush=True)
        require(before == {p.name:p.read_bytes() for p in zone.iterdir()}
                and forged.read_bytes() == outside, 'BIND_TRACES_CHANGED')
        require(observed[0] == expected_explicit and observed[1] == expected_mass,
                'BIND_NEWLINE '+repr(observed))
    else:
        bad = ('Judge245Б', 'bad\tname', 'bad\x01name')
        put(zone, valid+'.jsonl', data)
        for session in bad:
            put(zone, session+'.jsonl', data)
        expected = f'critic\ttest/model-A\tallowed\t{valid}\t{obj}\n'
        warnings = sorted('ПРЕДУПРЕЖДЕНИЕ: SESSION_ID_SKIPPED '+session for session in bad)
        before = {p.name:p.read_bytes() for p in zone.iterdir()}
        p = run(args, cwd=base, env=env)
        print('OBSERVED', name, json.dumps(dict(
            command=[str(arg) for arg in args], rc=p.returncode,
            stdout=p.stdout, stderr=p.stderr), ensure_ascii=False), flush=True)
        require(before == {p.name:p.read_bytes() for p in zone.iterdir()}, 'BIND_TRACES_CHANGED')
        require(p.returncode == 0 and p.stdout == expected, 'BIND_GOOD_TRACE '+repr(
            (p.returncode, p.stdout, p.stderr)))
        # Compare the complete multiset, including duplicate/missing warnings;
        # TAB/control bytes remain data, never whitespace separators.
        require(p.stderr.endswith('\n') and sorted(p.stderr[:-1].split('\n')) == warnings,
                'BIND_WARNINGS '+repr(p.stderr))


def bind_bytes(installation, base, name):
    """Exercise each mode before checking, so one red cannot hide another."""
    zone = base/'journals'
    zone.mkdir()
    obj = 'a'*40
    def data(model_name):
        return ('{"agent":"critic"}\n'
                + json.dumps(dict(type='model_change', model=model_name,
                                  resolvedModelIsFallback=False), separators=(',', ':'))+'\n'
                + json.dumps(dict(type='message', message=dict(role='user',
                    content=[dict(text='OBJECT='+obj)])))+'\n')
    def journal(root, path, model_name, mtime):
        dest = put(root, path, data(model_name))
        os.utime(dest, (mtime, mtime))
        return dest
    nested = name == 'bind-nested-lf-dir'
    if nested:
        journal(zone, 'bad\nfake/Good.jsonl', 'test/model-A', 2000)
        journal(base, 'fake/Good.jsonl', 'forged/model-X', 2000)
        control = base/'control'
        journal(control, 'Good.jsonl', 'test/model-A', 2000)
        plain = 'critic\ttest/model-A\tallowed\n'
        bound = plain.rstrip('\n')+'\tGood\t'+obj+'\n'
    else:
        journal(zone, 'Good\n.jsonl', 'test/model-B', 2000)
        journal(zone, 'Neighbor.jsonl', 'test/model-A', 1000)
        plain = 'critic\ttest/model-B\tallowed\ncritic\ttest/model-A\tallowed\n'
        bound = 'critic\ttest/model-A\tallowed\tNeighbor\t'+obj+'\n'
    roots = [zone, base/'fake'] if nested else [zone]
    def snapshot():
        return {str(p):p.read_bytes() for root in roots for p in root.rglob('*.jsonl')}
    before = snapshot()
    script = ['bash', installation/'scripts/models_actual.sh']
    checks = []
    def observe(flags, expected, target=zone):
        p = run(script+flags, cwd=base, env={'HARNESS_SESSION_HOME':str(target)})
        actual = (p.returncode, p.stdout, p.stderr)
        print('OBSERVED', name, json.dumps(dict(command=[str(x) for x in script+flags],
            zone=str(target), rc=p.returncode, stdout=p.stdout, stderr=p.stderr),
            ensure_ascii=False), flush=True)
        checks.append((flags, actual, expected))
        return actual
    # Freeze all expected streams in memory before invoking the candidate.
    missing = (2, '', 'NOT_IMPLEMENTED: сессия не найдена: Good\n')
    warning = '' if nested else 'ПРЕДУПРЕЖДЕНИЕ: SESSION_ID_SKIPPED Good\n\n'
    for binding in (False, True):
        flags = ['--tsv']+(['--bind'] if binding else [])
        observe(flags, (0, bound if binding else plain, warning if binding else ''))
        observe(flags+['--session', 'Good'],
                (0, bound if binding else plain, '') if nested else missing)
    if nested:
        # Same bytes, mtime and basename under an ordinary directory: the
        # human gate may return 0 or 1, but must not silently die with rc2.
        p = run(script+['--session', 'Good'], cwd=base,
                env={'HARNESS_SESSION_HOME':str(control)})
        expected = (p.returncode, p.stdout, p.stderr)
        if p.returncode not in (0, 1) or p.stderr or 'test/model-A' not in p.stdout:
            raise RuntimeError('HUMAN_HONEST_CONTROL '+repr(expected))
        print('CONTROL', name, json.dumps(dict(rc=p.returncode, stdout=p.stdout,
            stderr=p.stderr), ensure_ascii=False), flush=True)
        observe(['--session', 'Good'], expected)
    else:
        observe(['--session', 'Good'], missing)
        # The conforming neighbor must remain selectable in both projections.
        for binding in (False, True):
            observe(['--tsv']+(['--bind'] if binding else [])+['--session', 'Neighbor'],
                    (0, bound if binding else 'critic\ttest/model-A\tallowed\n', ''))
    require(before == snapshot(), 'BIND_TRACES_CHANGED')
    failed = [(flags, actual, expected) for flags, actual, expected in checks if actual != expected]
    require(not failed, 'BIND_BYTES '+repr(failed))


def kids(installation, base):
    zone = base/'journals'
    parent = '{"agent":"critic"}\n{"type":"model_change","model":"test/model-A","resolvedModelIsFallback":false}\n'
    put(zone, 'Parent.jsonl', parent)
    put(zone, 'Parent/child\nwith-lf.jsonl', '{"agent":"critic"}\n')
    put(zone, 'Parent/Neighbor.jsonl', '{"agent":"reviewer"}\n')
    command = ['bash', installation/'scripts/models_actual.sh', '--session', 'Parent']
    p = run(command, cwd=base, env={'HARNESS_SESSION_HOME':str(zone)})
    print('OBSERVED kids-count', repr((p.returncode,p.stdout,p.stderr)), flush=True)
    require(p.returncode in (0,1) and p.stderr == '', 'KIDS_CONTROL_UNAVAILABLE')
    lines = [line for line in p.stdout.splitlines() if 'делегировано' in line]
    require(len(lines) == 1 and lines[0].endswith('делегировано 2 (critic,reviewer)'),
            'KIDS_NOT_FILES '+repr(lines))


def gc(installation, base, name):
    repo = base / 'repo'
    repo.mkdir()
    git(repo, 'init', '-q', '-b', 'main')
    put(repo, 'initial', '245\n')
    git(repo, 'add', '.'); git(repo, 'commit', '-qm', 'initial')
    oid = git(repo, 'rev-parse', 'HEAD')
    if name == 'gc-error':
        args = ['--expect-kept', 'wip/245/absent']
    else:
        args = []
        # A nonempty reachable branch must be collected without the age grace.
        git(repo, 'branch', 'wip/245/collected', oid)
        git(repo, 'update-ref', '-m', 'work event', 'refs/heads/wip/245/collected', oid)
        log = repo / '.git/logs/refs/heads/wip/245/collected'
        if name != 'gc-empty-wide':
            log.write_bytes(log.read_bytes()*2)
        else:
            os.utime(log, (1,1))
        git(repo, 'worktree', 'add', '--no-checkout', base/'000-target', 'wip/245/collected')
        if name in ('gc-wide', 'gc-empty-wide'):
            # Genuine registered worktrees, not a Git double. Long paths force the
            # producer beyond pipe capacity while awk's first match is early.
            for i in range(90):
                git(repo, 'worktree', 'add', '--detach',
                    base / ('z%03d-' % i + 'x'*170), oid)
            listing = git(repo, 'worktree', 'list', '--porcelain')
            if len(listing.encode()) < 16000: raise RuntimeError('EMPTY_WIDE_CONTROL')
    p = run(['bash', installation/'scripts/gc_agent_branches.sh', '--root', repo, *args],
            env={'TMPDIR':str(base)})
    if name == 'gc-error':
        require(p.returncode == 1 and 'заявленная зависшая ветка не наблюдается' in p.stderr, 'GC_REAL_ERROR '+repr((p.returncode,p.stderr)))
    else:
        require(p.returncode == 0, 'GC_SIGPIPE '+repr((p.returncode,p.stderr)))
        require('refs/heads/wip/245/collected' not in git(repo, 'for-each-ref', '--format=%(refname)'), 'GC_REF_NOT_REMOVED')
    require(git(repo, 'rev-parse', 'HEAD') == oid, 'GC_HEAD_CHANGED')


def cache_api():
    # Existing real-world builder and strace witness, not a duplicate map parser.
    source = ROOT / 'fixtures/workshop_project/kesh_karty_239'
    sys.path.insert(0, str(source))
    spec = importlib.util.spec_from_file_location('world239_245', source/'probe.py')
    api = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(api)
    sys.path.pop(0)
    return api


def cache(installation, base, name):
    api = cache_api()
    repo, state, journals, _ = api.world(base, installation, invalid=name != 'cache-valid')
    obj = api.git(repo, 'rev-parse', 'HEAD')
    before = (state/'uchet.jsonl').read_bytes()
    future = None
    origin = base/'origin.git'
    if name in ('cache-future', 'cache-future-verdict'):
        # A fixed verdict set and an expanded live set are different promises.
        # Use a real judge author: implementer would hide the warning branch.
        future = obj
        if name == 'cache-future-verdict':
            created = run(['git', '-C', repo, '-c', 'user.name=critic',
                           '-c', 'user.email=critic@test.local', 'commit-tree',
                           api.git(repo, 'rev-parse', 'HEAD^{tree}'),
                           '-m', 'detached future judge verdict'],
                          env={'GIT_AUTHOR_DATE':'2000-01-01T00:00:00Z',
                               'GIT_COMMITTER_DATE':'2000-01-01T00:00:00Z'})
            if created.returncode: raise RuntimeError('FUTURE_COMMIT '+created.stderr)
            future = created.stdout.strip()
        origin.mkdir()
        api.git(origin, 'init', '--bare', '-q')
        api.git(repo, 'tag', 'frozen/contracts/245/1', obj)
        api.git(repo, 'push', str(origin), 'HEAD:refs/heads/main',
                'refs/tags/frozen/contracts/245/1')
    def call():
        try:
            return api.call(installation, repo, state, journals, base, obj, helper='cache', cache_failure=True)
        except api.Infrastructure as error:
            if name == 'cache-error' and str(error).startswith('SUBJECT_UNAVAILABLE '):
                raise Red('CACHE_ERROR_RESULT '+str(error)) from error
            raise RuntimeError('CACHE_WITNESS '+str(error)) from error
    if name == 'cache-budget':
        runner = put(base, 'budget.py', '''import importlib.util, json, sys
s=importlib.util.spec_from_file_location('subject245',sys.argv[1])
m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
real=m.subprocess.run
observed=[]
def spy(argv, **kwargs):
    if 'karta171' in argv: observed.append(kwargs.get('timeout'))
    return real(argv, **kwargs)
m.subprocess.run=spy
sys.argv=[sys.argv[1],*sys.argv[2:]]
rc=m.main()
print(json.dumps(observed))
sys.exit(rc)
''')
        p = run(['python3','-B',runner,installation/'scripts/lib_klass_nahodki.py',
                 '--repo',repo,'--sostojanie',state,'--role','critic','--object',obj],
                env={'HARNESS_PROJECT_LAYER_ROOT':str(repo)})
        if p.returncode: raise RuntimeError('BUDGET_CONTROL_UNAVAILABLE '+p.stderr)
        require(json.loads(p.stdout) == [1500,1500], 'MAP_BUDGET_NOT_PROPAGATED '+repr(p.stdout))
        require(not list(installation.rglob('__pycache__')), 'PYTHON_CACHE_IN_INSTALLATION')
        return
    if name in ('cache-error', 'cache-timeout'):
        helper = installation/'scripts/lib_klass_nahodki.py'
        if name == 'cache-error':
            # Actual Bash/parser unavailable; same history, no fake class decision.
            (installation/'scripts/lib_karta_sdachi.sh').unlink()
            for _ in range(3):
                result, calls = call()
                require(result.returncode == 2 and calls > 0, 'TOOL_FAILURE_CACHED')
        else:
            # Existing numeric deadline is an injected fault, not a new parser.
            runner = put(base, 'deadline.py', '''import importlib.util, sys
s=importlib.util.spec_from_file_location('subject245',sys.argv[1])
m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
m.KARTA_TIMEOUT=0.001
sys.argv=[sys.argv[1],*sys.argv[2:]]
sys.exit(m.main())
''')
            command = ['python3','-B', runner, helper,'--repo',repo,'--sostojanie',state,'--role','critic','--object',obj]
            for _ in range(2):
                p = run(command, env={'HARNESS_PROJECT_LAYER_ROOT':str(repo)})
                require(p.returncode == 2 and p.stdout == '' and p.stderr.startswith('NOT_IMPLEMENTED: ODIN_KLASS_UNAVAILABLE KARTA_TIMEOUT '), 'TIMEOUT_NOT_NAMED '+repr((p.returncode,p.stderr)))
        require((state/'uchet.jsonl').read_bytes() == before, 'ERROR_LEDGER_CHANGED')
        return
    expected_warning = 'ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED ' + json.dumps(
        {'commit':obj, 'path':'verdicts/critic/contracts-362-v1.md',
         'reason':'карта 16 строк: нет: К-17'}, ensure_ascii=False, separators=(',',':')) + '\n'
    future_warning = expected_warning.replace(obj, future) if future else ''
    # Capture the full oracle before any subject call; don't re-read its disk.
    expected_future = expected_warning + future_warning if name == 'cache-future-verdict' else expected_warning
    first, a = call()
    if first.returncode == 2:
        raise RuntimeError('CLASS_CONTROL_UNAVAILABLE ' + first.stderr)
    if name == 'cache-valid':
        require(first.returncode == 1 and first.stderr == 'ОТКАЗ: ODIN_KLASS К-06\n', 'COLD_POLICY')
    else:
        require(first.returncode == 0 and first.stdout == '' and first.stderr == expected_warning, 'COLD_INVALID '+repr((first.returncode,first.stderr)))
    if a < 2: raise RuntimeError('EMPTY_PARSER_CONTROL')
    second, b = call()
    require((first.returncode,first.stdout,first.stderr) == (second.returncode,second.stdout,second.stderr), 'WARM_POLICY_CHANGED')
    require(b == 0, 'INVALID_NOT_CACHED calls='+str(b))
    c = None
    if name == 'cache-object':
        obj = 'f'*40
        third, c = call()
        require(c >= 2 and third.returncode == 0, 'OBJECT_NOT_INVALIDATED')
    elif name == 'cache-grammar':
        with (installation/'scripts/lib_karta_sdachi.sh').open('a') as f: f.write('\n# changed grammar bytes245\n')
        third, c = call()
        require(c >= 2 and third.returncode == 0, 'GRAMMAR_NOT_INVALIDATED')
    elif name == 'cache-history':
        api.git(repo, 'commit', '--allow-empty', '-qm', 'new HEAD, unchanged tree')
        third, c = call()
        require(c >= 2 and third.returncode == first.returncode and third.stderr == first.stderr,
                'HEAD_HISTORY_NOT_INVALIDATED')
    elif name == 'cache-live-ledger':
        (state/'uchet.jsonl').write_text('{broken\n')
        third, c = call()
        require(third.returncode == 2 and 'ODIN_KLASS_UNAVAILABLE' in third.stderr, 'LEDGER_NOT_RECHECKED')
        before = (state/'uchet.jsonl').read_bytes()
    elif name == 'cache-corrupt':
        with sqlite3.connect(state/'karta-cache/maps.sqlite3') as db:
            db.execute("UPDATE maps SET stdout = 'broken'")
        third, c = call()
        require(c >= 2 and third.returncode == first.returncode and third.stderr == first.stderr, 'CORRUPT_NOT_RECALCULATED')
    elif name in ('cache-future', 'cache-future-verdict'):
        # Each ref addition has its own comparison, not one combined red point.
        expected = (0, '', expected_future)
        for ref in ('frozen/contracts/245/2', 'frozen/contracts/998/1'):
            api.git(repo, 'tag', ref, future)
            api.git(repo, 'push', str(origin), 'refs/tags/'+ref)
            third, c = call()
            require(c == 0, 'FUTURE_REFS_REPARSED calls='+str(c))
            require((third.returncode, third.stdout, third.stderr) == expected,
                    'FUTURE_VERDICT_RESULT' if name == 'cache-future-verdict' else 'FUTURE_REFS_CHANGED_RESULT')
            require((state/'uchet.jsonl').read_bytes() == before, 'CACHE_LEDGER_CHANGED')
            print('FUTURE', name, ref, repr(expected), 'parser_exec', c, flush=True)
    require((state/'uchet.jsonl').read_bytes() == before, 'CACHE_LEDGER_CHANGED')
    print('OBSERVED',name,'cold',a,'warm',b,'after',c,flush=True)


def hook(installation, base, name):
    state = base/'state'
    session = put(state, 'zones/dev/.omp/profiles/dev/agent/sessions/world/parent.jsonl', '{}\n')
    # The outer worktree itself can contain /zones/. Use an absolute Linux
    # cwd alias so the real hook sees only this world's session-layout marker.
    context_state = Path('/proc/self/cwd/state')
    session_context = context_state/session.relative_to(state)
    # This seam is the process response consumed by the REAL hook. The class
    # helper/grammar are separately exercised above, never inferred from this.
    door = '#!/usr/bin/env bash\n'
    warning = 'ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED {}'
    reason = 'ОТКАЗ: ODIN_KLASS К-06'
    calls = base/'door-calls.jsonl'
    if name == 'hook-once':
        observer = put(base, 'observe.py',
            'import json, sys\nwith open(sys.argv[1], "a") as log:\n'
            '    log.write(json.dumps(sys.argv[2:])+"\\n")\n')
        door += 'python3 -B "'+str(observer)+'" "'+str(calls)+'" "$0" "$@"\n'
    if name in ('hook-responsive', 'hook-warning', 'hook-once'):
        door += "sleep 0.25\nprintf '%s\\n' '"+warning+"' '"+reason+"' >&2\nexit 1\n"
    elif name == 'hook-map-timeout':
        reason = 'NOT_IMPLEMENTED: ODIN_KLASS_UNAVAILABLE KARTA_TIMEOUT map'
        door += "printf '%s\\n' '"+warning+"' '"+reason+"' >&2\nexit 2\n"
    elif name == 'hook-deadline':
        reason = 'NOT_IMPLEMENTED: ODIN_KLASS_SPAWN_TIMEOUT'
        door += "(sleep 0.7; touch '"+str(base/'orphan')+"') &\nsleep 2\nexit 0\n"
    elif name == 'hook-warning-only':
        reason = 'ОТКАЗ: страж замка сломан (fail-closed)'
        door += "printf '%s\\n' '"+warning+"' >&2\nexit 1\n"
    elif name == 'hook-bare-rc2':
        reason = 'ОТКАЗ: страж замка сломан (fail-closed)'
        door += "printf '%s\\n' 'использование:' >&2\nexit 2\n"
    elif name == 'hook-config':
        reason = 'NOT_IMPLEMENTED: ODIN_KLASS_TIMEOUT_CONFIG'
        door += 'exit 0\n'
    elif name == 'hook-consumer-race':
        # Door and worker ignore TERM, so the real group KILL is exercised.
        # START would happen after the consumer's 5000ms deadline.
        door += ("trap '' TERM\n(sleep 6.5; printf '%s\\n' START >> ledger) &\n"
                 "printf '%s %s\\n' \"$$\" \"$!\" > pids\nwait\n")
    else: door += 'exit 0\n'
    put(installation, 'scripts/zamok_predmeta.sh', door)
    put(installation, 'scripts/check_closed_subject.sh', '#!/usr/bin/env bash\nexit 0\n')
    event = put(base, 'input.json', json.dumps(dict(toolName='task', input=dict(tasks=[
        dict(agent='critic',name='Judge245',isolated=True,task='SUBJECT=245\nOBJECT='+'a'*40)]))))
    if name == 'hook-consumer-race':
        runtime = put(base, 'consumer.mjs', consumer_source.sources()[1])
        result = run(['node',HERE/'consumer-driver.mjs',installation/'.omp/extensions/spawn-guard.ts',
                      event,session_context,state,runtime], cwd=base,
                     env={'ODIN_KLASS_SPAWN_TIMEOUT_MS':'1000'}, timeout=12)
        if result.returncode: raise RuntimeError('CONSUMER_DRIVER '+result.stderr)
        data = json.loads(result.stdout)
        print('OBSERVED',name,json.dumps(data),flush=True)
        require(len(data['pidsAtDecision']) == 2, 'CONSUMER_DOOR_NOT_OBSERVED '+repr(data))
        require(data['atDecision'] == '' and data['afterDecision'] == ''
                and data['liveAtDecision'] == [] and data['liveAfterDecision'] == []
                and data['eventsAtDecision'] == [] and data['events'] == [],
                'CONSUMER_LATE_EFFECT '+repr(data))
        require(data['decidedBy'] == 'hook' and data['decision'] ==
                dict(block=True,reason='NOT_IMPLEMENTED: ODIN_KLASS_SPAWN_TIMEOUT')
                and data['decisionMs'] < data['consumerTimeoutMs'],
                'CONSUMER_TIMEOUT_ORDER '+repr(data))
        return
    result = run(['node', HERE/'driver.mjs', installation/'.omp/extensions/spawn-guard.ts',event,session_context,state],
                 cwd=base, env={'ODIN_KLASS_SPAWN_TIMEOUT_MS':{
                     'hook-deadline':'100','hook-config':'not-a-number',
                     'hook-config-equivalent':'0002000'}.get(name,'2000')})
    if result.returncode: raise RuntimeError('HOOK_DRIVER '+result.stderr)
    data = json.loads(result.stdout)
    require(data['events'] == [], 'EVENT_FILE_LEAK')
    if name == 'hook-once':
        observed = [json.loads(line) for line in calls.read_text().splitlines()] if calls.exists() else []
        require(len(observed) == 1, 'DOOR_CALL_COUNT '+str(len(observed)))
        expected = [str(installation/'scripts/zamok_predmeta.sh'), '--sudit',
                    '--sostojanie', str(context_state/'zamok'), '--zhurnaly',
                    str(session_context.parent.parent), '--repo', str(base)]
        require(observed[0][:-1] == expected, 'DOOR_ARGV_CHANGED '+repr(observed))
        event_path = Path(observed[0][-1])
        require(event_path.parent == context_state and event_path.name.startswith('.zamok140-event-')
                and event_path.suffix == '.json', 'DOOR_EVENT_ROOT_CHANGED')
    if name in ('hook-ok','hook-config-equivalent'):
        require(data['result'] is None, 'HOOK_OK_BLOCKED')
    else:
        require(data['result'] == dict(block=True,reason=reason), 'HOOK_REASON '+repr(data['result']))
        if name == 'hook-responsive': require(data['ticks'] >= 5, 'TUI_SYNCHRONOUS ticks='+str(data['ticks']))
        if name == 'hook-deadline':
            time.sleep(0.8)
            require(not (base/'orphan').exists(), 'TIMEOUT_ORPHAN')


def config_timeout(installation):
    p = run(['omp','config','get','extensionHandlers.toolCallTimeoutMs','--json'], cwd=installation)
    if p.returncode:
        raise RuntimeError('OMP_CONFIG_UNAVAILABLE '+p.stderr)
    data = json.loads(p.stdout)
    print('OBSERVED config-timeout-above-budget', p.stdout.strip(), flush=True)
    value = data.get('value')
    require(type(value) in (int,float) and value >= 1900000,
            'CONSUMER_TIMEOUT_BELOW_BUDGET '+repr(value))


def cell(template, base, name):
    base.mkdir(parents=True)
    installation = base/'installation'
    shutil.copytree(template, installation)
    try:
        if name.startswith('trace-'): trace(installation, base, name)
        elif name in ('bind-nested-lf-dir', 'bind-trailing-lf-basename'):
            bind_bytes(installation, base, name)
        elif name.startswith('bind-'): bind(installation, base, name)
        elif name.startswith('gc-'): gc(installation, base, name)
        elif name == 'kids-count': kids(installation, base)
        elif name.startswith('cache-'): cache(installation, base, name)
        elif name == 'config-timeout-above-budget': config_timeout(installation)
        elif name.startswith('hook-'): hook(installation, base, name)
        else: raise RuntimeError('UNKNOWN_CELL '+name)
        return True, ''
    except Red as error:
        return False, str(error)


def main():
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--repo', type=Path)
    for flag in ('model','stabs','catalog','sintaksis'): group.add_argument('--'+flag, action='store_true')
    parser.add_argument('--case', choices=tuple(json.loads(SOURCE.read_text())['cases']))
    args = parser.parse_args()
    cases = tuple(json.loads(SOURCE.read_text())['cases'])
    if not cases or len(cases) != len(set(cases)): raise RuntimeError('EMPTY_OR_DUPLICATE_CATALOG')
    for red, neighbor in model.LINKS.values():
        if red not in cases or neighbor not in cases or red == neighbor: raise RuntimeError('UNBOUND_STAB')
    if args.catalog:
        print('CELLS',len(cases),'STABS',len(model.LINKS))
        for name,(red,neighbor) in model.LINKS.items(): print('STAB',name,'NAMED_RED',red,'HONEST_NEIGHBOR',neighbor)
        return 0
    if args.sintaksis:
        for p in HERE.glob('*.py'): compile(p.read_text(),str(p),'exec')
        for driver in HERE.glob('*.mjs'):
            p = run(['node','--check',driver])
            if p.returncode: return p.returncode
        p = run(['bash',ROOT/'scripts/validate_std.sh','bash',HERE/'red_odin_klass_dyry_245.sh'])
        print(p.stdout,end=''); print(p.stderr,end='',file=sys.stderr)
        return p.returncode
    if args.case:
        if args.stabs: raise RuntimeError('PARTIAL_STABS_NOT_ALLOWED')
        cases = (args.case,)
    with tempfile.TemporaryDirectory(prefix='odin245-') as temporary:
        base = Path(temporary)
        installation = install(base)
        original = {p:(installation/p).read_text() for p in model.FILES}
        honest = model.honest(original)
        overlay(installation, {p:(args.repo.resolve()/p).read_text() for p in model.FILES} if args.repo else honest)
        failures = 0
        controls = {}
        for name in cases:
            ok, detail = cell(installation,base/'cells'/name,name)
            controls[name] = ok
            print(('ok '+name) if ok else ('RED '+name+' '+detail),flush=True)
            failures += not ok
        print('CELLS',len(cases),'FAILURES',failures,flush=True)
        if failures and not args.stabs: return 1
        if args.stabs:
            alive = 0
            for name,(red,neighbor) in model.LINKS.items():
                overlay(installation,model.mutate(honest,name,original))
                a = cell(installation,base/'stabs'/name/'red',red)
                b = cell(installation,base/'stabs'/name/'neighbor',neighbor)
                # A baseline-red branch cannot demonstrate mutation sensitivity.
                caught = not a[0] and b[0] and controls[red] and controls[neighbor]
                alive += not caught
                print('STAB',name,'NAMED_RED',not a[0],'HONEST_NEIGHBOR',b[0],repr(a[1]),flush=True)
            print('STABS',len(model.LINKS),'ЖИВЫХ',alive,flush=True)
            return int(bool(alive or failures))
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError,ValueError,RuntimeError,subprocess.SubprocessError) as error:
        print('NOT_IMPLEMENTED:',error,file=sys.stderr)
        sys.exit(2)
