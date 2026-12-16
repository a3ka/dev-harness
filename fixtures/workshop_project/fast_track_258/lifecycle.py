"""I9: real make/spawn/lock seams in a private, locally minted Git world."""
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import tempfile
import fences
import model

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CARD = '.harness/contracts/761-launch.md'
NUMBER = '761'
CELLS = {
    'make-fast': (0, ''), 'make-card-15': (0, ''), 'make-card-30': (0, ''),
    'make-crlf': (0, ''), 'make-brief': (1, 'брифинг только оркестратору'),
    'make-no-class': (1, 'контракт не заморожен'),
    'make-ordinary': (1, 'контракт не заморожен'), 'make-risky': (1, 'контракт не заморожен'),
    'make-prose': (1, 'контракт не заморожен'), 'make-fenced': (1, 'контракт не заморожен'),
    'make-quoted': (1, 'контракт не заморожен'), 'make-protected': (1, 'контракт не заморожен'),
    'make-scope-unknown': (1, 'контракт не заморожен'),
    'make-semantic-risk': (1, 'контракт не заморожен'),
    'make-short': (1, 'контракт не заморожен'), 'make-long': (1, 'контракт не заморожен'),
    'make-foreign-branch': (1, 'контракт не заморожен'), 'make-dirty-card': (1, 'контракт не заморожен'),
    'make-duplicate-class': (1, 'контракт не заморожен'),
    'make-fence-mixed': (1, 'контракт не заморожен'),
    'make-fence-short-close': (1, 'контракт не заморожен'),
    'make-fence-text-close': (1, 'контракт не заморожен'),
    'make-fence-tilde-mixed': (1, 'контракт не заморожен'),
    'make-fence-mixed-crlf': (1, 'контракт не заморожен'),
    'make-fence-unclosed-mixed': (1, 'контракт не заморожен'),
    'make-fence-closed': (0, ''), 'make-fence-longer-close': (0, ''),
    'make-fence-indented-close': (0, ''),
    'make-fence-single-unclosed': (1, 'контракт не заморожен'),
    'make-fence-same-inside': (1, 'контракт не заморожен'),
    'make-fence-heading-boundary': (1, 'контракт не заморожен'),
    'make-fence-bt-info': (1, 'контракт не заморожен'),
    'make-fence-u2028': (1, 'контракт не заморожен'),
    'make-fence-fs': (1, 'контракт не заморожен'),
    'make-fence-lazy-quote': (1, 'контракт не заморожен'),
    'make-fence-lazy-quote-crlf': (1, 'контракт не заморожен'),
    'make-fence-tilde-bt-info-inside': (1, 'контракт не заморожен'),
    'make-fence-tilde-bt-info-closed': (0, ''),
    'make-fence-quote-blank': (0, ''), 'make-fence-quote-blank-crlf': (0, ''),
    'make-fence-single': (0, ''), 'make-fence-u2028-lf': (0, ''),
    'make-fence-close-four': (1, 'контракт не заморожен'),
    'make-fence-close-three': (0, ''),
    'make-protected-env-literal': (1, 'контракт не заморожен'), 'make-fast-env-literal': (0, ''),
    'spawn-protected-env-literal': (1, 'контракт не заморожен'), 'spawn-fast-env-literal': (0, ''),
    'make-protected-env-glob': (1, 'контракт не заморожен'), 'make-fast-env-glob': (0, ''),
    'spawn-protected-env-glob': (1, 'контракт не заморожен'), 'spawn-fast-env-glob': (0, ''),
    'make-protected-env-noglob': (1, 'контракт не заморожен'), 'make-fast-env-noglob': (0, ''),
    'spawn-protected-env-noglob': (1, 'контракт не заморожен'), 'spawn-fast-env-noglob': (0, ''),
    'make-protected-env-icase': (1, 'контракт не заморожен'), 'make-fast-env-icase': (0, ''),
    'spawn-protected-env-icase': (1, 'контракт не заморожен'), 'spawn-fast-env-icase': (0, ''),
    'spawn-fast': (0, ''), 'spawn-no-manifest': (1, 'нет манифеста make_task'),
    'spawn-stale-sha': (1, 'контракт не заморожен'),
    'spawn-foreign-branch': (1, 'контракт не заморожен'),
    'spawn-ordinary': (1, 'контракт не заморожен'), 'spawn-risky': (1, 'контракт не заморожен'),
    'lock-fast': (0, ''), 'lock-limit': (0, 'LIMIT_GRUPPY'), 'lock-below-limit': (0, ''),
    'lock-reviewer': (0, ''), 'lock-ordinary': (1, 'контракт не заморожен'),
    'lock-risky': (1, 'контракт не заморожен'), 'lock-unknown': (1, 'контракт не заморожен'),
    'lock-not-isolated': (1, 'NE_IZOLIROVAN'), 'lock-duplicate': (1, 'RABOCHIJ_ZHIV'),
    'lock-release': (0, ''), 'lock-wrong-holder': (1, 'DERZHATEL_RASHODITSJA'),
    'lock-live-release': (1, 'ZAMOK_ZHIV'), 'flow-fast': (0, '')
}


def run(argv, cwd, env):
    return subprocess.run(list(map(str, argv)), cwd=cwd, env=env, capture_output=True, timeout=90)


def required(p):
    stderr = p.stderr.decode(errors='replace') if isinstance(p.stderr, bytes) else p.stderr
    if p.returncode: raise RuntimeError('lifecycle setup: ' + stderr)
    return (p.stdout.decode() if isinstance(p.stdout, bytes) else p.stdout).strip()


def fingerprint(root):
    return {str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in root.rglob('*') if p.is_file() and not p.is_symlink()}


def setup(case):
    case = case.split('-env-', 1)[0]
    spec = importlib.util.spec_from_file_location('world161', ROOT / 'fixtures/workshop_project/proektnaja_raskladka_161/probe.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    raw_run = module.run
    def clean_run(*args, cwd=None, env=None):
        clean = {k: v for k, v in (os.environ if env is None else env).items() if not k.startswith('GIT_')}
        clean.update(GIT_CONFIG_GLOBAL='/dev/null', GIT_CONFIG_SYSTEM='/dev/null')
        return raw_run(*args, cwd=cwd, env=clean)
    module.run = clean_run
    outer = Path(tempfile.mkdtemp(prefix='launch258-', dir=os.environ.get('TMPDIR', '/tmp')))
    w = module.World(outer, 'Complior-mob')
    w.env = {k: v for k, v in w.env.items() if not k.startswith(('GIT_', 'HARNESS_', 'FAST258_', 'XDG_'))}
    w.env.update(HOME=str(w.home), TMPDIR=str(outer), GIT_CONFIG_GLOBAL='/dev/null',
                 GIT_CONFIG_SYSTEM='/dev/null', HARNESS_AGENT_STATE_HOME=str(outer / 'agent-state'),
                 HARNESS_PROJECT_LAYER_ROOT=str(w.main), PYTHONDONTWRITEBYTECODE='1')
    for row in w.rows: row['roles'] = 'architect,implementer'
    profile = json.loads((w.main / 'harness.project.json').read_text())
    profile.update(protectedPaths=['secure/**'], contextPack={'rows': w.rows})
    w.put('harness.project.json', json.dumps(profile))
    w.put('.harness/registry/trace.tsv', 'architect\topenai-codex/gpt-6-sol\tdenied\nimplementer\topenai-codex/gpt-6-sol\tdenied\n')
    required(w.git('add', '-A')); required(w.git('commit', '-qm', 'launch policy'))
    w.mint()
    base = required(w.git('rev-parse', 'HEAD'))
    required(w.git('update-ref', 'refs/remotes/origin/main', base))
    lines = ['# Fast 761', 'КЛАСС РИСКА: быстрый', 'ЦЕЛЬ: visible integration result',
             'КОД: mobile/src/index.ts', 'ТЕСТ: integration node test/integration.cjs',
             'SCOPE: origin/main..HEAD', '', '## Предмет', 'Visible screen.', 'Real transport.',
             '## Проверка', 'Real result.', 'Independent reviewer.', 'Same HEAD.', 'One PR.',
             'One integration test.', 'No freeze.', 'One closure.']
    suffix = case.split('-', 1)[1]
    if suffix in ('ordinary', 'risky', 'unknown'):
        lines[1] = 'КЛАСС РИСКА: ' + {'ordinary': 'обычный', 'risky': 'рисковый', 'unknown': 'неизвестный'}[suffix]
    if suffix == 'no-class': lines[1] = 'No declaration.'
    if suffix == 'prose': lines[1] = 'Example: ' + lines[1]
    if suffix == 'quoted': lines[1] = '> ' + lines[1]
    if suffix == 'fenced': lines[1:2] = ['```text', lines[1], '```']
    if suffix == 'duplicate-class': lines.insert(2, lines[1])
    if suffix == 'semantic-risk': lines[2] = 'ЦЕЛЬ: права/роли БД и RLS'
    if suffix in ('short', 'card-15'): lines = lines[:14 if suffix == 'short' else 15]
    if suffix in ('long', 'card-30'): lines += ['Additional observable detail.'] * ((31 if suffix == 'long' else 30) - len(lines))
    if case == 'make-foreign-branch':
        required(w.git('branch', 'foreign-fast'))
        required(w.git('switch', '-q', 'foreign-fast'))
    if case == 'flow-fast': required(w.git('switch', '-q', '-c', 'wip/761/architect'))
    fences.apply(lines, case)
    text = ('\r\n' if suffix == 'crlf' or suffix.endswith('-crlf') else '\n').join(lines) + '\n'
    if '-fence-' in case and (0 if model.card_class(text) else 1) != CELLS[case][0]:
        raise RuntimeError('FENCE_ORACLE: ' + case)
    w.put(CARD, text)
    w.put('secure/auth.js' if suffix == 'protected' else 'mobile/src/index.ts', 'candidate\n')
    if suffix == 'scope-unknown':
        profile.pop('protectedPaths'); w.put('harness.project.json', json.dumps(profile))
    required(w.git('add', '-A')); required(w.git('commit', '-qm', 'committed launch card'))
    if case == 'make-foreign-branch': required(w.git('switch', '-q', 'main'))
    head = required(w.git('rev-parse', 'HEAD'))
    if case == 'flow-fast':
        required(w.git('switch', '-q', 'main'))
        w.launch = w.base / 'card-author'
        required(w.git('worktree', 'add', '-q', w.launch, 'wip/761/architect'))
    if suffix == 'dirty-card': w.put(CARD, '\n'.join(lines) + '\nModified after commit.\n')
    state, sessions = outer / 'locks', outer / 'sessions'
    state.mkdir(); sessions.mkdir()
    return w, base, head, state, sessions


def command(w, door, repo, state, sessions, operation='sudit', event=None, holder='Worker258'):
    source = getattr(w, 'launch', w.main) if door == 'make' else w.main
    if repo is None:
        argv = ['python3', '-B', HERE / 'lifecycle_model.py', door, '--repo', source]
        if door == 'lock': argv += ['--state', state, '--sessions', sessions, '--operation', operation,
                                    '--event', event or '', '--holder', holder]
        return argv
    if door == 'make':
        return ['bash', repo / 'scripts/make_task.sh', '--repo', source, '--role', 'implementer', '--kind', 'task', '--contract', NUMBER]
    if door == 'spawn':
        return ['bash', repo / 'scripts/spawn_agent.sh', '--root', w.main, '--author', 'implementer', '--nnn', NUMBER]
    args = ['bash', repo / 'scripts/zamok_predmeta.sh', '--' + ('osvobodit' if operation == 'release' else 'sudit'),
            '--repo', w.main, '--sostojanie', state, '--zhurnaly', sessions]
    return args + ([NUMBER, holder] if operation == 'release' else [event])


def evaluate(case, repo=None, mutation=''):
    w, base, head, state, sessions = setup(case)
    door = case.split('-', 1)[0]
    if door == 'flow':
        return flow(w, repo, state, sessions, head)
    if mutation: w.env['FAST258_MUTATION'] = mutation
    env = dict(w.env)
    # Setup provenance is literal TSV grammar, not a result read back from the subject.
    common = (w.main / '.git').resolve()
    # Public legacy location is accepted by the real i15_gate; do not clone its private key algorithm.
    mf = w.main / '.omp/context/761.tsv'
    sha = required(w.git('rev-parse', head + ':' + CARD)) if case != 'make-foreign-branch' else None
    if door == 'spawn' and case != 'spawn-no-manifest':
        mf.parent.mkdir(parents=True)
        mf.write_text('=== MANIFEST ===\ncard\t' + CARD + '\tmandatory\tfast-track:' + sha + ':' + base + ':' + head + ':main\n')
        if case in ('spawn-stale-sha', 'spawn-foreign-branch'):
            if case == 'spawn-stale-sha':
                w.put(CARD, (w.main / CARD).read_text() + 'Changed after manifest.\n')
            else: w.put(CARD, (w.main / CARD).read_text().replace('быстрый', 'обычный'))
            required(w.git('add', CARD)); required(w.git('commit', '-qm', 'new card revision'))
    event = w.base / 'event.json'
    item = {'agent': 'implementer', 'name': 'Worker258', 'isolated': case != 'lock-not-isolated',
            'task': 'SUBJECT=761\nWORKTREE=' + str(w.main) + '\nBRANCH=wip/761/implementer'}
    if door == 'lock':
        # A real worktree pin, not a directory with only a .git marker.
        pin = w.base / 'worker-pin'
        required(w.git('worktree', 'add', '-q', '-b', 'wip/761/implementer', pin))
        item['task'] = item['task'].replace(str(w.main), str(pin))
        if case == 'lock-reviewer':
            item.update(agent='reviewer', name='Reviewer258', task='SUBJECT=761\nOBJECT=' + head)
        event.write_text(json.dumps({'tasks': [item]}))
    argv = command(w, door, repo, state, sessions, event=event)
    if case == 'make-brief':
        if repo is not None: argv[argv.index('task')] = 'brief'
        else: argv += ['--operation', 'brief']
    if door == 'lock' and case in ('lock-limit', 'lock-below-limit'):
        count = 3 if case == 'lock-limit' else 2
        rows = [dict(t='START', repoId='Complior-mob', subjectId=str(750+i), group='mob',
                     klass='rabochij', holder='Earlier'+str(i), rol='implementer', object='-',
                     worktree=str(w.main), branch='wip/'+str(750+i)+'/implementer', at='2026-12-14T01:00:00Z') for i in range(count)]
        (state / 'uchet.jsonl').write_text(''.join(json.dumps(r)+'\n' for r in rows))
    if case in ('lock-release', 'lock-live-release', 'lock-wrong-holder', 'lock-duplicate', 'lock-reviewer'):
        worker = dict(item, agent='implementer', name='Worker258', isolated=True,
                      task='SUBJECT=761\nWORKTREE=' + str(w.base / 'worker-pin') + '\nBRANCH=wip/761/implementer')
        event.write_text(json.dumps({'tasks': [worker]}))
        warmup = run(command(w, door, repo, state, sessions, event=event), w.main, env)
        if warmup.returncode:
            return False, 'PREREQUISITE_START', dict(rc=warmup.returncode, stdout=warmup.stdout.decode(), stderr=warmup.stderr.decode())
        (sessions / 'Worker258.jsonl').write_text('{"toolName":"yield"}\n' if case not in ('lock-live-release', 'lock-duplicate') else '{"type":"running"}\n')
        if case == 'lock-reviewer':
            required(run(command(w, door, repo, state, sessions, operation='release'), w.main, env))
            event.write_text(json.dumps({'tasks': [item]}))
        elif case != 'lock-duplicate':
            argv = command(w, door, repo, state, sessions, operation='release',
                           holder='Other258' if case == 'lock-wrong-holder' else 'Worker258')
    expected_rc, reason = CELLS[case]
    env.update(fences.subject_env(case))
    before = fingerprint(w.main), fingerprint(state), fingerprint(Path(env['HARNESS_AGENT_STATE_HOME']))
    p = run(argv, w.main, env)
    output = (p.stdout + p.stderr).decode(errors='replace')
    errors = []
    if p.returncode != expected_rc: errors.append('RC')
    if reason and reason not in output: errors.append('REASON')
    if any(x in output for x in ('Traceback (most recent call last)', 'SyntaxError', 'command not found')): errors.append('TOOL_FAILURE')
    if expected_rc:
        if (fingerprint(w.main), fingerprint(state), fingerprint(Path(env['HARNESS_AGENT_STATE_HOME']))) != before: errors.append('DENIAL_EFFECT')
    elif door == 'make' and case != 'make-brief':
        manifests = [*Path(env['HARNESS_AGENT_STATE_HOME']).glob('dev-harness-project-state/*/context/761.tsv'), mf]
        found = [m for m in manifests if m.is_file()]
        expected_row = 'card\t' + CARD + '\tmandatory\tfast-track:' + sha + ':' + base + ':' + head + ':main'
        if len(found) != 1 or expected_row not in found[0].read_text().splitlines(): errors.append('CARD_PROVENANCE')
    elif door == 'spawn':
        pins = dict(x.split('=', 1) for x in p.stdout.decode().splitlines() if '=' in x)
        path = Path(pins.get('WORKTREE', '/nonexistent/258'))
        if pins.get('BRANCH') != 'wip/761/implementer' or not path.is_dir(): errors.append('PIN_EFFECT')
        elif required(w.git('rev-parse', '--git-common-dir', where=path)) != str(common): errors.append('FOREIGN_PIN')
        elif required(w.git('rev-parse', 'HEAD', where=path)) != head: errors.append('PIN_HEAD')
    elif door == 'lock':
        rows = [json.loads(x) for x in (state / 'uchet.jsonl').read_text().splitlines()] if (state / 'uchet.jsonl').exists() else []
        kind = 'RELEASE' if case == 'lock-release' else 'START'
        if not rows or rows[-1].get('t') != kind or rows[-1].get('subjectId') != NUMBER: errors.append('LEDGER_EFFECT')
        if case == 'lock-below-limit' and 'LIMIT_GRUPPY' in output: errors.append('FALSE_LIMIT')
    return not errors, ','.join(errors), dict(rc=p.returncode, stdout=p.stdout.decode(errors='replace'), stderr=p.stderr.decode(errors='replace'))


def flow(w, repo, state, sessions, head):
    """One card must traverse the actual make→spawn→guard→release chain."""
    records = []
    for door in ('make', 'spawn'):
        p = run(command(w, door, repo, state, sessions), w.main, w.env)
        records.append(p)
        if p.returncode:
            return False, 'FLOW_' + door.upper(), dict(rc=p.returncode, stdout=p.stdout.decode(), stderr=p.stderr.decode())
    pin = dict(x.split('=', 1) for x in records[-1].stdout.decode().splitlines() if '=' in x)
    if pin.get('BRANCH') != 'wip/761/implementer' or not Path(pin.get('WORKTREE', '')).is_dir():
        return False, 'PIN_EFFECT', dict(rc=0, stdout=records[-1].stdout.decode(), stderr='')
    if required(w.git('rev-parse', 'HEAD', where=pin['WORKTREE'])) != head:
        return False, 'PIN_HEAD', dict(rc=0, stdout=records[-1].stdout.decode(), stderr='')
    item = dict(agent='implementer', name='Worker258', isolated=True,
                task='SUBJECT=761\nWORKTREE=' + pin['WORKTREE'] + '\nBRANCH=' + pin['BRANCH'])
    event = w.base / 'flow.json'
    event.write_text(json.dumps({'tasks': [item]}))
    for operation in ('sudit', 'release'):
        if operation == 'release': (sessions / 'Worker258.jsonl').write_text('{"toolName":"yield"}\n')
        p = run(command(w, 'lock', repo, state, sessions, operation=operation, event=event), w.main, w.env)
        records.append(p)
        if p.returncode:
            return False, 'FLOW_' + operation.upper(), dict(rc=p.returncode, stdout=p.stdout.decode(), stderr=p.stderr.decode())
    rows = [json.loads(x) for x in (state / 'uchet.jsonl').read_text().splitlines()]
    ok = [r['t'] for r in rows if r.get('subjectId') == NUMBER] == ['START', 'RELEASE']
    return ok, '' if ok else 'LEDGER_EFFECT', dict(rc=0, stdout=''.join(p.stdout.decode() for p in records), stderr=''.join(p.stderr.decode() for p in records))
