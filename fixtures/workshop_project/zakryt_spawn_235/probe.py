#!/usr/bin/env python3
"""235: actual core doors, immutable per-cell oracle, autonomous Git worlds."""
import argparse
import ast
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shutil
import shlex
import subprocess
import sys
import tempfile
import time
from dataclasses import dataclass
import build

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
ROLES = ('architect', 'implementer', 'critic', 'adversary', 'reviewer', 'arbiter')
REASON = 'ЗАКРЫТ-НЕНУЖЕН: за ненадобностью — разработка всех экранов давно перенесена в сессию моба (Complior-mob, линия «Экраны моба»); станция экраны моба не ведёт и к ним не возвращается; v+1 по R-0232 отменён; слово владельца 2026-11-29 R-0247 (прежде: ЗАКРЫТ-ЗАМЕНЁН, R-0113)'


def run(argv, cwd, env=None):
    return subprocess.run([str(x) for x in argv], cwd=cwd, env=env,
                          capture_output=True, text=True, timeout=45)


def required(r):
    if r.returncode:
        raise RuntimeError(f'NOT_IMPLEMENTED: setup rc={r.returncode}: {r.stderr}')
    return r.stdout


def git(repo, *args):
    return run(['git', '-C', repo, '-c', 'user.name=architect', '-c',
                'user.email=architect@dev-harness.local', '-c', 'commit.gpgsign=false', *args], repo)


def fingerprint(root):
    entries = []
    if not root.exists():
        return ()
    for p in sorted(root.rglob('*')):
        if p.is_symlink():
            val = ('link', os.readlink(p))
        elif p.is_file():
            val = ('file', p.stat().st_mode, hashlib.sha256(p.read_bytes()).hexdigest()
                   if os.access(p, os.R_OK) else 'unreadable')
        else:
            val = ('dir',)
        entries.append((str(p.relative_to(root)), val))
    return tuple(entries)


@dataclass(frozen=True)
class Cell:
    name: str
    door: str = 'check'
    world: str = 'station'
    state: str = 'closed'
    role: str = 'architect'
    n: str = '118'
    batch: int = -1
    override: bool = False
    process: bool = False
    layout: str = 'normal'
    row: bool = True
    subjects: tuple = ()
    existing: bool = False


def cells():
    out = []
    for world in ('station', 'project', 'custom'):
        for state in ('closed', 'open', 'absent', 'empty', 'no-lf', 'dangling',
                      'directory', 'escape', 'unreadable', 'parent-link', 'prefix', 'other-field', 'inside-link'):
            out.append(Cell(f'check-{world}-{state}', world=world, state=state))
    out += [Cell('check-alternate-values', n='872'),
            Cell('check-profile-broken', world='project', state='profile-broken')]
    for world in ('station', 'project'):
        for state in ('closed', 'open', 'absent'):
            out.append(Cell(f'check-{world}-fallback-{state}', world=world,
                            state=state, layout='fallback'))
        for state in ('open', 'empty'):
            out.append(Cell(f'check-{world}-standard-priority-{state}', world=world,
                            state=state, layout='standard-priority'))
    for world in ('station', 'project'):
        for role in ROLES:
            for state in ('closed', 'open'):
                out.append(Cell(f'hook-{world}-{role}-{state}', 'hook', world, state, role))
                out.append(Cell(f'sudit-{world}-{role}-{state}', 'sudit', world, state, role))
        for pos in range(3):
            out.append(Cell(f'hook-{world}-batch-{pos}', 'hook', world, batch=pos))
        out += [Cell(f'hook-{world}-override', 'hook', world, override=True),
                Cell(f'hook-{world}-unreadable', 'hook', world, 'unreadable'),
                Cell(f'make-{world}-closed', 'make', world),
                Cell(f'spawn-{world}-closed', 'spawn', world),
                Cell(f'prepare-{world}-closed', 'prepare', world, role='critic'),
                Cell(f'pin-{world}-closed', 'pin', world),
                Cell(f'pin-{world}-stale', 'pin', world, 'stale'),
                Cell(f'pin-{world}-open', 'pin', world, 'open')]
    out += [Cell('project-pack-spawn-open', 'flow', 'project', 'open')]
    out += [Cell(f'hook-project-process-{state}', 'hook', 'project', state,
                 'reviewer', process=True) for state in ('closed', 'open')]
    out += [Cell(f'spawn-auto-{world}-closed', 'spawn-auto', world, n='001')
            for world in ('station', 'project')]
    out += [Cell('spawn-auto-station-open', 'spawn-auto', state='open', n='001')]
    # Adv235: every door must distinguish unknown registry from known absence.
    doors = [('make', 'architect', -1), ('spawn', 'architect', -1),
             ('spawn-auto', 'architect', -1), ('prepare', 'critic', -1)]
    doors += [('sudit', role, -1) for role in ROLES]
    doors += [('hook', 'architect', 1), ('sudit', 'architect', 1)]
    for door, role, batch in doors:
        label = f'{door}-{role}' + ('-batch' if batch >= 0 else '')
        for state in ('dangling', 'directory', 'unreadable', 'profile-broken',
                      'escape', 'parent-link', 'lib-empty', 'lib-unreadable'):
            for row in (True, False):
                out.append(Cell(f'unknown-{label}-{state}-{"row" if row else "no-row"}',
                                door, 'project', state, role,
                                n='001' if door == 'spawn-auto' else '118',
                                batch=batch, row=row))
        for state in ('absent', 'open'):
            out.append(Cell(f'known-{label}-{state}', door, 'project', state, role,
                            n='001' if door == 'spawn-auto' else '118', batch=batch))
    for door in ('hook', 'sudit'):
        for process in (False, True):
            for label, subjects in (
                    ('closed-closed', ('118', '872')),
                    ('closed-open', ('118', '903')),
                    ('open-closed', ('903', '118')),
                    ('same', ('118', '118'))):
                out.append(Cell(f'duplicate-{door}-{"process" if process else "arbiter"}-{label}',
                                door, 'project', role='reviewer' if process else 'arbiter',
                                process=process, subjects=subjects))
    for world in ('station', 'project'):
        for state in ('tabless', 'crlf'):
            out.append(Cell(f'check-{world}-{state}', world=world, state=state))
        out.append(Cell(f'pin-{world}-existing-then-closed', 'pin', world, existing=True))
    out.append(Cell('hook-process-missing-door', 'hook', 'project', 'door-missing',
                    'reviewer', process=True))
    out += [Cell('race-' + action, 'race',
                 state='open' if action == 'open-control' else 'closed')
            for action in ('delete', 'directory', 'rewrite', 'closed-control', 'open-control')]
    out += [Cell('race-link-' + action, 'race', layout='link',
                 state='open' if action == 'open-control' else 'closed')
            for action in ('delete', 'closed-control', 'open-control')]
    out += [Cell('race-link-admitted-' + action, 'race', layout='link')
            for action in ('delete', 'closed-control')]
    return tuple(out)


def setup(base, c):
    repo = base / 'repo'
    required(run(['git', 'init', '-q', '-b', 'main', repo], base))
    reg = 'registry' if c.world == 'station' else '.harness/registry'
    if c.world == 'custom':
        reg = 'workflow/reg'
    if c.layout == 'fallback':
        reg = '.harness/registry'
    elif c.layout == 'standard-priority':
        reg = 'registry'
    if c.world != 'station' and c.layout == 'normal':
        (repo / '.harness').mkdir(exist_ok=True)
        (repo / '.harness/project-layer.json').write_text(json.dumps({
            'schemaVersion': 1, 'version': 'v1', 'projectId': 'world235',
            'workspaceId': 'world235-workspace', 'defaults': {}}))
        (repo / '.github/workflows').mkdir(parents=True)
        (repo / '.github/workflows/ci.yml').write_text('name: fixture\non: [push]\njobs: {}\n')
        profile = {'schemaVersion': 1, 'repoId': 'world235', 'language': 'typescript',
                   'projectLayer': {'version': 'v1', 'profilePath': '.harness/project-layer.json'},
                   'ci': {'workflow': '.github/workflows/ci.yml'},
                   'commands': {'test': 'true', 'build': 'true', 'typecheck': 'true', 'lint': 'true'},
                   'workflowPaths': {'contracts': '.harness/contracts', 'verdicts': '.harness/verdicts',
                                     'registry': reg, 'fixtures': '.harness/fixtures', 'state': '.harness'}}
        (repo / 'harness.project.json').write_text(json.dumps(profile))
    sheet = repo / reg / 'closed-without-done.tsv'
    sheet.parent.mkdir(parents=True)
    # The negative expectation is a literal chosen BEFORE invoking any subject.
    closed = c.state in ('closed', 'no-lf', 'inside-link', 'stale', 'tabless', 'crlf')
    bad = c.state in ('dangling', 'directory', 'escape', 'unreadable', 'parent-link',
                      'profile-broken', 'lib-empty', 'lib-unreadable')
    expected = ('ОТКАЗ: REESTR_ZAKRYTIJ_NEDOSTUPEN: ' + c.n if bad else
                f'ОТКАЗ: PREDMET_ZAKRYT: {c.n}: {REASON}' if closed else None)
    if c.state == 'profile-broken':
        expected = profile_refusal(c)
    if c.name == 'make-station-closed':
        expected = 'ОТКАЗ: профиль репо не найден: harness.project.json'
    content = f'{c.n}\t{REASON}\n'
    if not c.row: content = f'903\t{REASON}\n'
    if c.state == 'tabless':
        content = c.n + '\n'
        expected = f'ОТКАЗ: PREDMET_ZAKRYT: {c.n}: {c.n}'
    elif c.state == 'crlf':
        content = f'{c.n}\t{REASON}\r\n'
        # Legacy malformed-input behavior, not a new TSV grammar obligation.
        expected = f'ОТКАЗ: PREDMET_ZAKRYT: {c.n}: {REASON}'
    if c.subjects:
        content += f'872\t{REASON}\n'
        expected = 'ОТКАЗ: BITYJ_VHOD:'
    if c.state == 'door-missing':
        expected = 'ОТКАЗ: страж закрытия сломан (fail-closed)'
    if c.state == 'no-lf': content = content.rstrip('\n')
    elif c.state == 'open': content = f'903\t{REASON}\n'
    elif c.state == 'empty': content = ''
    elif c.state == 'prefix': content = f'{c.n}0\t{REASON}\n'
    elif c.state == 'other-field': content = f'903\t{c.n}\n'
    if c.state != 'absent':
        sheet.write_text(content)
    if c.layout == 'standard-priority':
        reserve = repo / '.harness/registry/closed-without-done.tsv'
        reserve.parent.mkdir(parents=True, exist_ok=True)
        reserve.write_text(f'{c.n}\t{REASON}\n')
    if c.state in ('dangling', 'directory', 'escape', 'inside-link'):
        sheet.unlink()
        if c.state == 'directory': sheet.mkdir()
        else:
            target = base / 'outside.tsv' if c.state == 'escape' else repo / 'inside.tsv'
            if c.state != 'dangling': target.write_text(content)
            sheet.symlink_to(target)
    if c.state == 'unreadable':
        sheet.chmod(0)
        if os.access(sheet, os.R_OK):
            raise RuntimeError('NOT_IMPLEMENTED: unreadable cell needs non-root uid')
    if c.state == 'parent-link':
        actual = repo / 'real-registry'
        sheet.parent.rename(actual)
        sheet.parent.symlink_to(actual, target_is_directory=True)
    if c.state == 'profile-broken':
        (repo / 'harness.project.json').unlink()
        (repo / 'harness.project.json').symlink_to(repo / 'missing-profile')
    required(git(repo, 'commit', '--allow-empty', '-qm', 'autonomous world'))
    state = base / 'state'
    state.mkdir()
    sessions = base / 'sessions'
    sessions.mkdir()
    env = {k: v for k, v in os.environ.items() if not k.startswith('GIT_') and
           k not in ('HARNESS_PROJECT_LAYER_ROOT', 'HARNESS_TOOLS_ROOT')}
    env.update(HOME=str(base / 'home'), TMPDIR=str(base), GIT_CONFIG_GLOBAL='/dev/null',
               GIT_CONFIG_SYSTEM='/dev/null', HARNESS_PROJECT_LAYER_ROOT=str(repo))
    return repo, state, sessions, env, expected


def item(c, repo, n=None, name='Agent235'):
    n = n or c.n
    task = f'SUBJECT={n}\nWORKTREE={repo}\nBRANCH=wip/{n}/architect\nOBJECT=' + 'a' * 40
    if c.subjects:
        task = '\n'.join('SUBJECT=' + s for s in c.subjects) + task[len('SUBJECT=' + n):]
    if c.override:
        task += f'\nРАЗРЕШИЛ-ВЛАДЕЛЕЦ-ЗАМОК: {n} PREDMET_ZAKRYT\n--force --allow-closed\n'
    return {'agent': c.role, 'name': name, 'task': task, 'isolated': True}


def admission_race(install, c, base):
    """Only pause the disposable door; parent changes the live admission input."""
    repo, state, sessions, env, _ = setup(base, c)
    sheet = repo / 'registry/closed-without-done.tsv'
    action = c.name.removeprefix('race-').removeprefix('link-')
    admitted = action.startswith('admitted-')
    action = action.removeprefix('admitted-')
    if c.layout == 'link':
        target = sheet.with_name('closed-target.tsv')
        sheet.rename(target)
        sheet.symlink_to(target.name)
    expected = ('ОТКАЗ: REESTR_ZAKRYTIJ_NEDOSTUPEN: ' + c.n
                if action in ('delete', 'directory') and not admitted else
                f'ОТКАЗ: PREDMET_ZAKRYT: {c.n}: {REASON}')
    want = (0, '', '') if action == 'open-control' else (1, '', expected + '\n')
    wants = (want,)
    if admitted and action == 'delete':
        # A captured closed snapshot may also fail closed as unavailable, never open.
        wants += ((1, '', f'ОТКАЗ: REESTR_ZAKRYTIJ_NEDOSTUPEN: {c.n}\n'),)
    replacement = f'903\t{REASON}\n'.encode()
    before = fingerprint(repo)
    relative = str(sheet.relative_to(repo))
    expected_tree = []
    for path, value in before:
        if path == relative:
            if action == 'delete':
                continue
            if action == 'directory':
                value = ('dir',)
            elif action == 'rewrite':
                value = ('file', value[1], hashlib.sha256(replacement).hexdigest())
        expected_tree.append((path, value))
    # Oracle and permitted parent delta are fixed before starting the door.
    expected_tree = tuple(expected_tree)
    untouched = (fingerprint(state), fingerprint(sessions))
    local = base / 'race-core'
    shutil.copytree(install, local)
    library = local / 'scripts/lib_closed_subject.sh'
    observed, resume = base / 'observed', base / 'resume'
    # After the complete carrier check: do not skip it or change its result.
    # Both the honest snapshot branch and the filesystem-query mutant pause here.
    anchor = build.CARRIER_CHECK if admitted else '    rc=0; list_sheet "$1" || rc=$?\n'
    pause = (f'    : > {shlex.quote(str(observed))}\n'
             f'    while [ ! -e {shlex.quote(str(resume))} ]; do sleep 0.01; done\n')
    library.write_text(build.replace(library.read_text(), anchor, anchor + pause))
    required(run(['bash', '-n', library], repo))
    args = ['bash', local / 'scripts/check_closed_subject.sh', '--repo', repo, '--subject', c.n]
    with subprocess.Popen([str(x) for x in args], cwd=repo, env=env,
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True) as child:
        try:
            deadline = time.monotonic() + 15
            while not observed.exists():
                if child.poll() is not None or time.monotonic() >= deadline:
                    raise RuntimeError('NOT_IMPLEMENTED: admission synchronization not reached: ' + c.name)
                time.sleep(0.01)
            if action in ('delete', 'directory'):
                sheet.unlink()
                if action == 'directory':
                    sheet.mkdir()
            elif action == 'rewrite':
                sheet.write_bytes(replacement)
            resume.touch()
            stdout, stderr = child.communicate(timeout=15)
        except BaseException:
            child.kill()
            child.communicate()
            raise
    print(f'ADMISSION {c.name} rc={child.returncode} stdout={stdout!r} stderr={stderr!r}')
    if child.returncode not in (0, 1):
        raise RuntimeError(f'NOT_IMPLEMENTED: admission door rc={child.returncode}: {stderr}')
    errors = []
    if (child.returncode, stdout, stderr) not in wants:
        errors.append(f'want one of={wants!r}; got={(child.returncode, stdout, stderr)!r}')
    if fingerprint(repo) != expected_tree or (fingerprint(state), fingerprint(sessions)) != untouched:
        errors.append('SIDE_EFFECT_BEFORE_DENIAL')
    return errors


def exercise(install, c, base):
    if c.door == 'race':
        return admission_race(install, c, base)
    if c.door == 'flow':
        return flow(install, base)
    if c.name.startswith(('unknown-make-', 'unknown-spawn-', 'known-make-', 'known-spawn-')):
        return flow(install, base, c)
    if c.state in ('lib-empty', 'lib-unreadable', 'door-missing'):
        local = base / 'faulty-core'
        shutil.copytree(install, local)
        install = local
        fault_install(install, c.state)
    repo, state, sessions, env, expected = setup(base, c)
    args = ['bash', install / 'scripts/check_closed_subject.sh', '--repo', repo, '--subject', c.n]
    event = base / 'input.json'
    tasks = [item(c, repo)]
    if c.batch >= 0:
        tasks = [item(c, repo, c.n if i == c.batch else f'{910+i}', f'Agent235-{i}') for i in range(3)]
    event.write_text(json.dumps({'tasks': tasks}))
    if c.batch >= 0 and expected and 'REESTR_ZAKRYTIJ_NEDOSTUPEN' in expected:
        expected = 'ОТКАЗ: REESTR_ZAKRYTIJ_NEDOSTUPEN: 910'
    elif c.batch >= 0 and c.state == 'profile-broken':
        expected = profile_refusal(c, '910')
    if c.door == 'make':
        args = ['bash', install / 'scripts/make_task.sh', '--repo', repo, '--role', c.role, '--contract', c.n]
    elif c.door == 'spawn':
        args = ['bash', install / 'scripts/spawn_agent.sh', '--root', repo, '--author', c.role, '--nnn', c.n]
    elif c.door == 'spawn-auto':
        args = ['bash', install / 'scripts/spawn_agent.sh', '--root', repo, '--author', c.role]
    elif c.door == 'prepare':
        args = ['bash', install / 'scripts/pre_judge.sh', 'prepare', '--repo', repo,
                '--branch', f'wip/{c.n}/architect', '--sostojanie', state]
        if expected is None:
            branch = f'wip/{c.n}/architect'
            required(git(repo, 'switch', '-qc', branch))
            (repo / 'implementation.txt').write_text('real author change\n')
            required(git(repo, 'add', 'implementation.txt'))
            required(git(repo, 'commit', '-qm', 'author candidate'))
            candidate = required(git(repo, 'rev-parse', 'HEAD')).strip()
            required(git(repo, 'switch', '-q', 'main'))
            required(git(repo, 'update-ref', 'refs/remotes/origin/' + branch, candidate))
            required(git(repo, 'update-ref', 'refs/remotes/origin/main',
                         required(git(repo, 'rev-parse', 'HEAD')).strip()))
    elif c.door == 'sudit' and not c.process:
        args = ['bash', install / 'scripts/zamok_predmeta.sh', '--sudit', '--repo', repo,
                '--sostojanie', state, '--zhurnaly', sessions, event]
    elif c.door == 'hook' or c.process:
        if c.world == 'station':
            sf = base / 'runtime/zones/dev/.omp/profiles/dev/agent/sessions/parent/Live235.jsonl'
        else:
            sf = base / 'runtime/home/.omp/profiles/dev/agent/sessions/parent/Live235.jsonl'
        sf.parent.mkdir(parents=True)
        sf.write_text('{}\n')
        if c.process:
            policy = (ROOT / 'fixtures/workshop_project/odin_agent_140/materialy/owner-decisions-f0-r0191.md').read_bytes()
            if hashlib.sha1(b'blob ' + str(len(policy)).encode() + b'\0' + policy).hexdigest() != '215246a1f0ddbe374797bc845dc8c5ea5aa65ff0':
                raise RuntimeError('NOT_IMPLEMENTED: policy fixture drift')
            dest = repo / 'docs/context/OWNER-DECISIONS-F0.md'
            dest.parent.mkdir(parents=True)
            dest.write_bytes(policy)
            required(git(repo, 'add', 'docs/context/OWNER-DECISIONS-F0.md'))
            required(git(repo, 'commit', '-qm', 'published special process policy'))
            required(git(repo, 'remote', 'add', 'origin', 'https://github.com/a3ka/Complior-mob.git'))
            obj = required(git(repo, 'rev-parse', 'HEAD')).strip()
            required(git(repo, 'update-ref', 'refs/remotes/origin/f0/L1', obj))
            sf.write_text(json.dumps({'type': 'session', 'version': 3, 'id': 'runtime235', 'cwd': str(repo)}) + '\n')
            tasks = [{'agent': 'reviewer', 'name': 'Agent235', 'model': 'openai-codex/gpt-6.1-sol',
                      'task': f'SUBJECT={c.n}\nPROCESS=PROCESS-EKRANY\nLINE=L1\nOBJECT={obj}\nSESSION=Live235\nWORKTREE={repo}\nBRANCH=f0/L1'}]
            if c.subjects:
                tasks[0]['task'] = '\n'.join('SUBJECT=' + s for s in c.subjects) + tasks[0]['task'][11:]
        # Fixed parent cwd alias avoids matching an enclosing checkout's /zones/.
        # Unlike /proc/self/cwd this alias cannot change in a child's cd/subshell.
        env['CELL235_SESSION'] = f'/proc/{os.getpid()}/cwd/' + os.path.relpath(sf, Path.cwd())
        address = env['CELL235_SESSION']
        prefix = (address.split('/zones/', 1)[0] if '/zones/' in address else
                  address.split('/home/.omp/profiles/', 1)[0] + '/state')
        journal = address.rsplit('/agent/sessions/', 1)[0] + '/agent/sessions'
        for dest in (prefix, prefix + '/zamok', journal, str(sf), str(event)):
            if not Path(dest).resolve().is_relative_to(base.resolve()):
                raise RuntimeError('NOT_IMPLEMENTED: UNSAFE_SESSION_ROOT: ' + dest)
        env['CELL235_INPUT'] = json.dumps({'tasks': tasks} if c.batch >= 0 else tasks[0])
        if c.door == 'hook':
            args = ['node', HERE / 'driver.mjs', install / '.omp/extensions/spawn-guard.ts']
        else:
            event.write_text(json.dumps({'tasks': tasks}))
            args = ['bash', install / 'scripts/zamok_predmeta.sh', '--sudit', '--repo', repo,
                    '--sostojanie', state, '--zhurnaly', sessions, event]
    elif c.door == 'pin':
        text = (install / 'scripts/connect_project.sh').read_text()
        start = text.index('mkdir -p "$PSTATE/bin"')
        end = text.index('# Стартовое сообщение', start)
        generated = text[start:end]
        pstate = base / 'pins/project235'
        env.update(HERE=str(install), PSTATE=str(pstate), KOREN=str(repo), PID='project235',
                   S136_PSTATE_BASE=str(base / 'pins'))
        if c.state == 'stale':
            old = build.blob(ROOT, 'scripts/connect_project.sh')
            old = old[old.index('mkdir -p "$PSTATE/bin"'):old.index('# Стартовое сообщение')]
            required(run(['bash', '-c', old], repo, env))
        required(run(['bash', '-c', generated], repo, env))
        args = ['bash', pstate / 'bin/subagent-pin.sh', c.n, c.role]
        if c.existing:
            sheet = repo / ('registry' if c.world == 'station' else '.harness/registry') / 'closed-without-done.tsv'
            sheet.write_text('')
            required(run(args, repo, env))
            sheet.write_text(f'{c.n}\t{REASON}\n')
    if c.role == 'reviewer' and c.state in ('open', 'absent') and not c.process:
        lockstate = state if c.door == 'sudit' else (
            base / ('runtime/zamok' if c.world == 'station' else 'runtime/state/zamok'))
        logs = sessions if c.door == 'sudit' else sf.parent
        lockstate.mkdir(parents=True, exist_ok=True)
        (lockstate / 'uchet.jsonl').write_text(json.dumps({
            't': 'START', 'repoId': 'repo', 'subjectId': c.n, 'klass': 'sudja',
            'rol': 'adversary', 'holder': 'PriorAdversary'}) + '\n')
        (logs / 'PriorAdversary.jsonl').write_text(
            '{"type":"custom","customType":"session_exit","data":{"kind":"normal"}}\n')
    before = (fingerprint(repo), fingerprint(state), fingerprint(base / 'pins'), fingerprint(base / 'runtime'))
    instrument_fault = c.state == 'lib-unreadable'
    r = run(args, repo, env)
    if (r.returncode == 2 and not instrument_fault) or r.returncode < 0:
        raise RuntimeError(f'NOT_IMPLEMENTED: {c.name}: rc={r.returncode} {r.stderr}')
    after = (fingerprint(repo), fingerprint(state), fingerprint(base / 'pins'), fingerprint(base / 'runtime'))
    errors = []
    if c.door == 'hook':
        if r.returncode:
            raise RuntimeError(f'NOT_IMPLEMENTED: node driver: {r.stderr}')
        answer = json.loads(r.stdout)
        if c.subjects:
            if answer.get('block') is not True or not answer.get('reason', '').startswith(expected):
                errors.append(f'duplicate admitted={answer!r}')
        elif instrument_fault:
            if answer.get('block') is not True or not answer.get('reason', '').startswith('ОТКАЗ:'):
                errors.append(f'broken reader admitted={answer!r}')
        elif expected is not None:
            if answer != {'block': True, 'reason': expected}: errors.append(f'verdict={answer!r}')
        elif 'PREDMET_ZAKRYT' in answer.get('reason', '') or 'REESTR_ZAKRYTIJ' in answer.get('reason', ''):
            errors.append(f'false closure={answer!r}')
        elif c.state == 'open':
            if answer != {'pass': True}: errors.append(f'open spawn={answer!r}')
    elif expected is not None:
        if c.subjects:
            if r.returncode != 1 or r.stdout or not r.stderr.startswith(expected):
                errors.append(f'duplicate rc={r.returncode} out={r.stdout!r} err={r.stderr!r}')
        elif instrument_fault:
            if r.returncode not in (1, 2) or r.stdout or not r.stderr.startswith(('ОТКАЗ:', 'NOT_IMPLEMENTED:')):
                errors.append(f'broken reader rc={r.returncode} out={r.stdout!r} err={r.stderr!r}')
        else:
            errors.extend(refusal(c, r, expected))
    elif c.door in ('check', 'pin', 'spawn-auto'):
        if r.returncode != 0 or (c.door == 'check' and (r.stdout or r.stderr)):
            errors.append(f'open rc={r.returncode} out={r.stdout!r} err={r.stderr!r}')
        if c.door == 'pin':
            expected_pin = base / f'pins/project235/wt/wip-{c.n}-{c.role}'
            if r.stdout != f'WORKTREE={expected_pin}\nBRANCH=wip/{c.n}/{c.role}\n' or not expected_pin.is_dir():
                errors.append('pin not materialized')
        elif c.door == 'spawn-auto':
            output = r.stdout.splitlines()
            if (len(output) != 2 or not output[0].startswith('WORKTREE=') or
                    output[1] != f'BRANCH=wip/{c.n}/{c.role}' or not Path(output[0][9:]).is_dir()):
                errors.append('auto spawn did not materialize worktree')
    elif c.door == 'prepare':
        # Snapshot creation is forbidden in this assignment. Keep the genuine
        # downstream no-leak refusal observable instead of mocking its detector.
        if r.returncode != 1 or '\nОТКАЗ: CHECK_NO_LEAK_KRASEN\n' not in r.stderr:
            errors.append(f'open prepare rc={r.returncode} out={r.stdout!r} err={r.stderr!r}')
    elif c.door == 'sudit':
        if r.returncode != 0:
            errors.append(f'open sudit rc={r.returncode} stderr={r.stderr!r}')
        elif c.batch >= 0:
            if len(r.stdout.splitlines()) != 3 or not all(
                    line.startswith(f'PUSCHEM Agent235-{i} repo/') for i, line in enumerate(r.stdout.splitlines())):
                errors.append('open batch did not admit all items')
        elif c.role == 'arbiter' and r.stdout != 'PROPUST: gated items нет\n':
            errors.append('arbiter lock-class changed')
        elif c.role != 'arbiter' and r.stdout != f'PUSCHEM Agent235 repo/{c.n} ({"rabochij" if c.role in ("architect", "implementer") else "sudja"}/{c.role})\n':
            errors.append('open sudit did not admit actual item')
    if expected is not None and after != before:
        errors.append('SIDE_EFFECT_BEFORE_DENIAL')
    return errors


def profile_refusal(c, number=None):
    if c.door == 'make':
        return 'ОТКАЗ: профиль репо не найден: harness.project.json'
    return ('ОТКАЗ: PROFIL_NEDOSTUPEN: путь реестра паузы предмета '
            + (number or c.n) + ' не удостоверен')


def refusal(c, r, expected):
    lines = r.stderr.splitlines()
    exact = r.stderr == expected + '\n'
    split = (c.door == 'prepare' and lines == ['ОТКАЗ: ' + expected.split(': ')[1],
             ': '.join(expected.split(': ')[2:])])
    if r.returncode != 1 or r.stdout or not (exact or split):
        return [f'rc={r.returncode} stdout={r.stdout!r} stderr={r.stderr!r}']
    return []


def fault_install(install, state):
    if state == 'door-missing':
        (install / 'scripts/check_closed_subject.sh').unlink()
    elif state == 'lib-empty':
        (install / 'scripts/lib_closed_subject.sh').write_text('')
    elif state == 'lib-unreadable':
        lib = install / 'scripts/lib_closed_subject.sh'
        lib.chmod(0)
        if os.access(lib, os.R_OK):
            raise RuntimeError('NOT_IMPLEMENTED: unreadable library needs non-root uid')


def registry_state(repo, base, c):
    """Set up fault before observing the subject; both row variants use the same fault."""
    sheet = repo / '.harness/registry/closed-without-done.tsv'
    sheet.parent.mkdir(parents=True, exist_ok=True)
    content = f'{c.n if c.row else "903"}\t{REASON}\n'
    if c.state == 'absent':
        return
    sheet.write_text(f'903\t{REASON}\n' if c.state == 'open' else content)
    if c.state in ('dangling', 'directory', 'escape'):
        sheet.unlink()
        if c.state == 'directory':
            sheet.mkdir()
        else:
            target = base / ('missing-sheet' if c.state == 'dangling' else 'outside-sheet')
            if c.state == 'escape': target.write_text(content)
            sheet.symlink_to(target)
    elif c.state == 'unreadable':
        sheet.chmod(0)
        if os.access(sheet, os.R_OK):
            raise RuntimeError('NOT_IMPLEMENTED: unreadable sheet needs non-root uid')
    elif c.state == 'profile-broken':
        (repo / 'harness.project.json').unlink()
        (repo / 'harness.project.json').symlink_to(repo / 'missing-profile')
    elif c.state == 'parent-link':
        actual = repo / 'actual-registry'
        sheet.parent.rename(actual)
        sheet.parent.symlink_to(actual, target_is_directory=True)


def flow(install, base, c=None):
    spec = importlib.util.spec_from_file_location('world161', ROOT / 'fixtures/workshop_project/proektnaja_raskladka_161/probe.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    w = module.World(base, 'project235')
    w.env['HARNESS_PROJECT_LAYER_ROOT'] = str(w.draft)
    if c is not None and c.door == 'spawn-auto':
        required(w.git('branch', 'wip/760/architect'))
    if c is not None and c.door == 'make':
        c = Cell(c.name, c.door, c.world, c.state, c.role, module.NUMBER, row=c.row)
        registry_state(w.draft, base, c)
        if c.state in ('lib-empty', 'lib-unreadable'):
            local = base / 'faulty-core'
            shutil.copytree(install, local)
            install = local
            fault_install(install, c.state)
        before = fingerprint(base)
        result = run(['bash', install / 'scripts/make_task.sh', '--repo', w.draft,
                      '--role', c.role, '--kind', 'task', '--contract', c.n], w.draft, w.env)
        if c.state in ('open', 'absent'):
            return [] if result.returncode == 0 else [f'open make rc={result.returncode} {result.stderr}']
        return flow_refusal(c, result, before, base)
    pack = run(['bash', install / 'scripts/make_task.sh', '--repo', w.draft, '--role', 'architect',
                '--kind', 'task', '--contract', module.NUMBER], w.draft, w.env)
    if pack.returncode == 2:
        raise RuntimeError('NOT_IMPLEMENTED: positive pack: ' + pack.stderr)
    if pack.returncode:
        return [f'positive pack rc={pack.returncode} {pack.stderr}']
    w.mint()
    if c is not None and c.door in ('spawn', 'spawn-auto'):
        c = Cell(c.name, c.door, c.world, c.state, c.role, module.NUMBER, row=c.row)
        registry_state(w.main, base, c)
        w.env['HARNESS_PROJECT_LAYER_ROOT'] = str(w.main)
        if c.state in ('lib-empty', 'lib-unreadable'):
            local = base / 'faulty-core'
            shutil.copytree(install, local)
            install = local
            fault_install(install, c.state)
        before = fingerprint(base)
        command = ['bash', install / 'scripts/spawn_agent.sh', '--root', w.main, '--author', c.role]
        if c.door == 'spawn': command += ['--nnn', c.n]
        result = run(command, w.main, w.env)
        if c.state in ('open', 'absent'):
            if result.returncode != 0:
                return [f'open spawn rc={result.returncode} {result.stderr}']
            return [] if f'BRANCH=wip/{c.n}/{c.role}\n' in result.stdout else ['missing pin']
        return flow_refusal(c, result, before, base)
    w.env['HARNESS_PROJECT_LAYER_ROOT'] = str(w.main)
    spawn = run(['bash', install / 'scripts/spawn_agent.sh', '--root', w.main, '--nnn', module.NUMBER,
                 '--author', 'architect'], w.main, w.env)
    if spawn.returncode:
        return [f'positive spawn rc={spawn.returncode} {spawn.stderr}']
    lines = spawn.stdout.splitlines()
    if len(lines) != 2 or lines[1] != f'BRANCH=wip/{module.NUMBER}/architect' or not Path(lines[0][9:]).is_dir():
        return ['positive spawn missing actual worktree']
    return []


def flow_refusal(c, result, before, base):
    if c.state == 'lib-unreadable':
        errors = ([] if result.returncode in (1, 2) and not result.stdout and
                  result.stderr.startswith(('ОТКАЗ:', 'NOT_IMPLEMENTED:')) else
                  [f'broken reader rc={result.returncode} {result.stdout!r} {result.stderr!r}'])
    else:
        expected = (profile_refusal(c) if c.state == 'profile-broken' else
                    f'ОТКАЗ: REESTR_ZAKRYTIJ_NEDOSTUPEN: {c.n}')
        errors = refusal(c, result, expected)
    if fingerprint(base) != before:
        errors.append('SIDE_EFFECT_BEFORE_DENIAL')
    return errors


# Every named link is an executable mutation at an observable input, never contract prose.
def mutations():
    base = (
        ('architect-only', 'hook-project-critic-closed', '.omp/extensions/spawn-guard.ts',
         'const subjects = item.task.match', "if (item.agent !== 'architect') continue;\n        const subjects = item.task.match"),
        ('station-only', 'check-project-closed', 'scripts/check_closed_subject.sh',
         'rc=0; { predmet_zakryt', '[ ! -e "$REPO/harness.project.json" ] || exit 0\nrc=0; { predmet_zakryt'),
        ('missing-is-error', 'check-project-absent', 'scripts/check_closed_subject.sh',
         '1) exit 0', '1) exit 1'),
        ('unreadable-is-open', 'check-station-unreadable', 'scripts/check_closed_subject.sh',
         '*) printf', '*) exit 0 ;;\n  never) printf'),
        ('no-reason', 'check-station-closed', 'scripts/check_closed_subject.sh',
         '"$CLOSED_REASON"', '""'),
        ('hook-bypass', 'hook-station-architect-closed', '.omp/extensions/spawn-guard.ts',
         'const subjects = item.task.match', 'continue;\n        const subjects = item.task.match'),
        ('hook-first-only', 'hook-project-batch-2', '.omp/extensions/spawn-guard.ts',
         'taskItems(call.input)) {', 'taskItems(call.input).slice(0, 1)) {'),
        ('make-bypass', 'make-project-closed', 'scripts/make_task.sh',
         'if [ -n "$CONTRACT" ]; then', 'if false; then'),
        ('spawn-bypass', 'spawn-station-closed', 'scripts/spawn_agent.sh',
         'if [ -n "$nnn" ]; then\n  bash "$SELF_DIR/check_closed_subject.sh"',
         'if false; then\n  bash "$SELF_DIR/check_closed_subject.sh"'),
        ('auto-bypass', 'spawn-auto-station-closed', 'scripts/spawn_agent.sh',
         '  bash "$SELF_DIR/check_closed_subject.sh" --repo "$ROOT" --subject "$(printf \'%03d\' "$nnn")" || exit $?',
         '  : auto-closure-skipped'),
        ('prepare-bypass', 'prepare-project-closed', 'scripts/pre_judge.sh',
         'if [[ "$_closed_n" =~ ^[0-9]{3}$ ]]; then', 'if false; then'),
        ('arbiter-bypass', 'sudit-station-arbiter-closed', 'scripts/zamok_predmeta.sh',
         'if [[ "$s" = ok:* ]]; then', 'if [[ "$s" = ok:* ]] && [ "$agent" != arbiter ]; then'),
        ('pin-bypass', 'pin-project-closed', 'scripts/connect_project.sh',
         ' --subject "$1" || exit $?', ' --subject "903" || exit $?'),
        ('stale-pin-bypass', 'pin-project-stale', 'scripts/connect_project.sh',
         'if true; then', 'if [ ! -e "$PSTATE/bin/subagent-pin.sh" ]; then'),
        ('write-before-denial', 'hook-project-architect-closed', '.omp/extensions/spawn-guard.ts',
         'const subject = subjects[0].slice(8);',
         "mkdirSync(join(process.cwd(), '.omp/context'), {recursive:true});\n        const subject = subjects[0].slice(8);"),
        ('override-bypass', 'hook-station-override', '.omp/extensions/spawn-guard.ts',
         'const subjects = item.task.match', "if (item.task.includes('--allow-closed')) continue;\n        const subjects = item.task.match"),
        ('special-bypass', 'hook-project-process-closed', '.omp/extensions/spawn-guard.ts',
         'const subjects = item.task.match',
         "if (item.task.includes('PROCESS=PROCESS-EKRANY')) continue;\n        const subjects = item.task.match"),
        ('prefix-match', 'check-station-prefix', 'scripts/lib_closed_subject.sh',
         '[ "${stroka%%$\'\\t\'*}" = "$1" ]', '[[ "${stroka%%$\'\\t\'*}" = "$1"* ]]'),
        ('fallback-removed-station', 'check-station-fallback-closed', 'scripts/lib_closed_subject.sh',
         'zapasnoj="$koren/$KATALOG_SLOYA_PROEKTA/registry/closed-without-done.tsv"',
         'zapasnoj="$osnovnoj"'),
        ('fallback-removed-project', 'check-project-fallback-closed', 'scripts/lib_closed_subject.sh',
         'zapasnoj="$koren/$KATALOG_SLOYA_PROEKTA/registry/closed-without-done.tsv"',
         'zapasnoj="$osnovnoj"'),
    )
    doors = (
        ('make', 'unknown-make-architect-dangling-row', 'scripts/make_task.sh',
         '  bash "$(dirname "${BASH_SOURCE[0]}")/check_closed_subject.sh" --repo "$REPO_ABS" --subject "$CONTRACT" || exit $?'),
        ('spawn', 'unknown-spawn-architect-dangling-row', 'scripts/spawn_agent.sh',
         '  bash "$SELF_DIR/check_closed_subject.sh" --repo "$ROOT" --subject "$nnn" || exit $?'),
        ('auto', 'unknown-spawn-auto-architect-dangling-row', 'scripts/spawn_agent.sh',
         '  bash "$SELF_DIR/check_closed_subject.sh" --repo "$ROOT" --subject "$(printf \'%03d\' "$nnn")" || exit $?'),
        ('prepare', 'unknown-prepare-critic-dangling-row', 'scripts/pre_judge.sh',
         '    bash "$(dirname "${BASH_SOURCE[0]}")/check_closed_subject.sh" --repo "$R" --subject "$_closed_n" || exit $?'),
        ('sudit', 'unknown-sudit-architect-dangling-row', 'scripts/zamok_predmeta.sh',
         '      bash "$(dirname "${BASH_SOURCE[0]}")/check_closed_subject.sh" --repo "$REPO" --subject "${s#ok:}" || exit $?'),
    )
    unknown = tuple(('unknown-is-absent-' + name, cell, path, command,
                     '  _out="$(' + command.strip().removesuffix(' || exit $?') +
                     ' 2>&1)" || { _rc=$?; case "$_out" in '
                     '\'ОТКАЗ: REESTR_ZAKRYTIJ_NEDOSTUPEN:\'*) : ;; '
                     '*) printf \'%s\\n\' "$_out" >&2; exit "$_rc" ;; esac; }')
                    for name, cell, path, command in doors)
    duplicates = tuple(
        (f'duplicate-{door}-{role}', f'duplicate-{door}-{role}-same', path, old, new)
        for door, path, old, new in (
            ('hook', '.omp/extensions/spawn-guard.ts',
             "        if (subjects.length > 1)\n          return { block: true, reason: 'ОТКАЗ: BITYJ_VHOD: строк SUBJECT= больше одной' };\n",
             ''),
            ('sudit', 'scripts/zamok_predmeta.sh',
             '''    if [ "$(printf '%s\\n' "$task" | grep -Ec '^SUBJECT=[0-9]{3}$')" -gt 1 ]; then
      printf 'ОТКАЗ: BITYJ_VHOD: строк SUBJECT= больше одной\\n' >&2; exit 1
    fi
''', ''))
        for role in (('arbiter', 'process') if door == 'hook' else ('arbiter',)))
    priority = tuple(
        ('closure-first-' + c.name, c.name, '@closure-first', '', '')
        for c in cells() if c.state == 'profile-broken' or c.name == 'make-station-closed')
    skipped = tuple(
        ('profile-only-' + cell, cell, 'scripts/check_closed_subject.sh',
         'rc=0; { predmet_zakryt', 'exit 0 # closure-silently-skipped\nrc=0; { predmet_zakryt')
        for cell in ('check-station-closed', 'check-project-dangling',
                     'unknown-make-architect-dangling-row',
                     'unknown-spawn-architect-dangling-row',
                     'unknown-spawn-auto-architect-dangling-row',
                     'unknown-prepare-critic-dangling-row',
                     'unknown-sudit-arbiter-dangling-row',
                     'unknown-hook-architect-batch-dangling-row',
                     'hook-project-process-closed'))
    unsafe = (('broken-profile-is-absent',
               'unknown-sudit-arbiter-profile-broken-row',
               'scripts/check_closed_subject.sh',
               'exit 1 # profile-denial-B', 'exit 0 # unsafe-profile-is-absent'),)
    return base + unknown + duplicates + priority + skipped + unsafe + (
        ('duplicate-sudit-process-bypass', 'duplicate-sudit-process-same', 'scripts/zamok_predmeta.sh',
         '    if [ "$(printf',
         '    if [[ "$task" = *PROCESS=PROCESS-EKRANY* ]]; then exit 0; fi\n    if [ "$(printf'),
        ('pin-after-existing', 'pin-project-existing-then-closed', 'scripts/connect_project.sh',
         "printf 'bash ", "printf '[ -e \"$WT\" ] || bash "),
        ('tabless-as-open', 'check-project-tabless', 'scripts/lib_closed_subject.sh',
         'if [ "${stroka%%$\'\\t\'*}" = "$1" ]; then',
         'if [ "$stroka" = "$1" ]; then return 1; fi\n        if [ "${stroka%%$\'\\t\'*}" = "$1" ]; then'),
        ('crlf-as-open', 'check-project-crlf', 'scripts/lib_closed_subject.sh',
         'if [ "${stroka%%$\'\\t\'*}" = "$1" ]; then',
         'case "$stroka" in *$\'\\r\') return 1 ;; esac\n        if [ "${stroka%%$\'\\t\'*}" = "$1" ]; then'),
        ('empty-lib-is-reader', 'unknown-hook-architect-batch-lib-empty-row', 'scripts/check_closed_subject.sh',
         'rc=0; { predmet_zakryt', 'command -v predmet_zakryt >/dev/null 2>&1 || exit 0\nrc=0; { predmet_zakryt'),
        ('missing-door-is-open', 'hook-process-missing-door', '.omp/extensions/spawn-guard.ts',
         '      for (const item of taskItems(call.input)) {',
         "      if (existsSync(join(HERE, '..', '..', 'scripts', 'check_closed_subject.sh')))\n      for (const item of taskItems(call.input)) {"),
        ('second-read-error-is-open', 'race-directory', 'scripts/lib_closed_subject.sh',
         '    if [ "$LISTA_PRESENT" = 1 ] && { [ ! -f "$f" ] || [ ! -r "$f" ]; }; then return 2; fi',
         '    if [ "$LISTA_PRESENT" = 1 ] && ! cat -- "$f" >/dev/null; then return 1; fi'),
        ('second-read-decision', 'race-rewrite', 'scripts/lib_closed_subject.sh',
         '      return "$rc" # snapshot-235',
         '      rc=0; list_sheet "$1" || rc=$?; return "$rc"'),
        ('carrier-check-removed', 'race-link-delete', 'scripts/lib_closed_subject.sh',
         build.CARRIER_CHECK, ''),
        ('profile-disjunction-as-conjunction', 'check-profile-broken',
         'scripts/check_closed_subject.sh',
         '  if [ "$profile" = 2 ] || {', '  if [ "$profile" = 2 ] && {'),
        ('carrier-filesystem-query-restored', 'race-link-admitted-delete',
         'scripts/lib_closed_subject.sh',
         '    if [ "$LISTA_PRESENT" = 1 ]; then\n',
         '    if [ -e "$put" ] || [ -L "$put" ]; then\n'),
    )


def execute(install, chosen, temp):
    failures = 0
    for c in chosen:
        base = temp / c.name
        base.mkdir()
        errors = exercise(install, c, base)
        print(f'CELL {c.name} ' + ('KRASNO ' + '; '.join(errors) if errors else 'rc=0'))
        failures += bool(errors)
    print(f'CELLS={len(chosen)} KRASNYE={failures}')
    return failures


def main():
    p = argparse.ArgumentParser()
    mode = p.add_mutually_exclusive_group(required=True)
    mode.add_argument('--repo', type=Path)
    mode.add_argument('--model', action='store_true')
    mode.add_argument('--stabs', action='store_true')
    mode.add_argument('--catalog', action='store_true')
    mode.add_argument('--sintaksis', action='store_true')
    p.add_argument('--cell')
    a = p.parse_args()
    all_cells = cells()
    if a.catalog:
        names = {c.name for c in all_cells}
        if not names or len(names) != len(all_cells): raise RuntimeError('catalog invalid')
        for c in all_cells: print('CELL', c.name)
        for name, cell, *_ in mutations():
            if cell not in names: raise RuntimeError('link endpoint absent')
            print('LINK', name, cell)
        print(f'CELLS={len(all_cells)} MUTANTS={len(mutations())} LINKS={len(mutations())}')
        return 0
    if a.sintaksis:
        for f in HERE.glob('*.py'): ast.parse(f.read_text(), filename=str(f))
        required(run(['bash', ROOT / 'scripts/validate_std.sh', 'bash', HERE / 'red_zakryt_spawn_235.sh'], ROOT))
        with tempfile.TemporaryDirectory(prefix='syntax-', dir=HERE) as td:
            install = build.install(ROOT, Path(td) / 'core', True)
            for f in install.glob('scripts/*closed_subject.sh'):
                required(run(['bash', '-n', f], ROOT))
            for f in build.FILES:
                if f.endswith('.sh'): required(run(['bash', '-n', install / f], ROOT))
        return 0
    chosen = tuple(c for c in all_cells if not a.cell or c.name == a.cell)
    if not chosen: raise RuntimeError('NOT_IMPLEMENTED: empty sample')
    repo = (a.repo or ROOT).resolve()
    if a.repo and not (repo / 'scripts/check_closed_subject.sh').is_file():
        # Do not hide existing target doors behind the absent common gate.
        print('SUBJECT_ABSENT: scripts/check_closed_subject.sh')
        chosen = tuple(c for c in chosen if c.door not in ('check',))
    with tempfile.TemporaryDirectory(prefix='run-', dir=HERE) as td:
        temp = Path(td)
        install = build.install(repo, temp / 'core', not a.repo)
        failures = execute(install, chosen, temp)
        if a.stabs:
            if failures: return 1
            alive = 0
            by_name = {c.name: c for c in all_cells}
            links = tuple(m for m in mutations() if not a.cell or m[1] == a.cell)
            if not links:
                raise RuntimeError('NOT_IMPLEMENTED: empty mutation sample')
            for name, cell, path, old, new in links:
                honest = temp / ('honest-' + name)
                honest.mkdir()
                if exercise(install, by_name[cell], honest):
                    raise RuntimeError('NOT_IMPLEMENTED: honest LINK control ' + name)
                mutant = temp / ('mutant-' + name)
                shutil.copytree(install, mutant)
                if path == '@closure-first':
                    for rel, text in build.sources(ROOT, profile_first=False).items():
                        (mutant / rel).write_text(text)
                else:
                    text = (mutant / path).read_text()
                    (mutant / path).write_text(build.replace(text, old, new))
                if path.endswith('.sh'): required(run(['bash', '-n', mutant / path], ROOT))
                casebase = temp / ('link-' + name)
                casebase.mkdir()
                errors = exercise(mutant, by_name[cell], casebase)
                caught = bool(errors)
                alive += not caught
                print(f'LINK {name} {cell} ' + ('rc=1' if caught else 'STAB_ZHIV'))
            print(f'MUTANTS={len(links)} LINKS={len(links)} ZHIVYH={alive}')
            return int(bool(alive))
        return int(bool(failures) or (bool(a.repo) and not (repo / 'scripts/check_closed_subject.sh').is_file()))


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (RuntimeError, OSError, ValueError, subprocess.SubprocessError) as e:
        print('NOT_IMPLEMENTED:', e, file=sys.stderr)
        sys.exit(2)
