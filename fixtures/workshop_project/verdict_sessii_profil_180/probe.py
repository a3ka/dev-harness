#!/usr/bin/env python3
"""180: real Git, profile resolver, lock CLI and append-only ledger evidence."""
import argparse
import ast
from dataclasses import dataclass
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
import reference

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
ENV = {k: v for k, v in os.environ.items()
       if not k.startswith('GIT_') and k not in ('BASH_ENV', 'ENV', 'HARNESS_PROJECT_LAYER_ROOT')}
ENV.update(GIT_CONFIG_GLOBAL='/dev/null', GIT_CONFIG_SYSTEM='/dev/null',
           GIT_AUTHOR_NAME='fixture', GIT_AUTHOR_EMAIL='fixture@example.invalid',
           GIT_COMMITTER_NAME='fixture', GIT_COMMITTER_EMAIL='fixture@example.invalid',
           GIT_AUTHOR_DATE='2026-12-01T10:00:00Z', GIT_COMMITTER_DATE='2026-12-01T10:00:00Z',
           PYTHONDONTWRITEBYTECODE='1')
WORLD = None


class Infrastructure(RuntimeError):
    pass


def run(argv, cwd=ROOT, env=None, expected=None):
    p = subprocess.run([str(a) for a in argv], cwd=cwd, env=env or ENV,
                       capture_output=True, timeout=60)
    if p.returncode < 0 or p.returncode in (126, 127):
        raise Infrastructure(f'TOOL_FAILED {argv!r}: {p.returncode} {p.stderr!r}')
    if expected is not None and p.returncode != expected:
        raise Infrastructure(f'SETUP {argv!r}: rc={p.returncode} {p.stderr!r}')
    return p


def commit(repo, role='fixture'):
    run(['git', '-C', repo, 'add', '-A'], expected=0)
    env = dict(ENV, GIT_AUTHOR_NAME=role, GIT_COMMITTER_NAME=role)
    run(['git', '-C', repo, '-c', 'commit.gpgsign=false', 'commit', '-qm', 'fixture180'], env=env, expected=0)
    return run(['git', '-C', repo, 'rev-parse', 'HEAD'], expected=0).stdout.decode().strip()


@dataclass(frozen=True)
class Cell:
    name: str
    profile: str = 'project'
    defect: str = ''
    role: str = 'critic'
    form: str = 'v1'
    status: str = 'accept'
    expected: str = 'verdikt_zakommiten'
    rounds: bool = False
    nnn: str = '180'


def cells():
    result = []
    for scope in ('project', 'station'):
        result += [Cell(scope+'-accept', scope),
                   Cell(scope+'-impl-fail', scope, form='impl-v12', status='FAIL'),
                   Cell(scope+'-vyzov', scope, form='impl-v2-vyzov3'),
                   Cell(scope+'-critic-sol', scope, role='critic-sol'),
                   Cell(scope+'-reviewer', scope, role='reviewer'),
                   Cell(scope+'-adversary', scope, role='adversary'),
                   Cell(scope+'-environment', scope, status='БЛОК-СРЕДЫ', expected='blok_sredy'),
                   Cell(scope+'-round-spent', scope, rounds=True),
                   Cell(scope+'-round-abort', scope, defect='absent', expected='obryv_bez_verdikta', rounds=True)]
        for defect in ('absent', 'wrong-author', 'wrong-object', 'wrong-session', 'wrong-role',
                       'wrong-number', 'untracked', 'staged', 'environment-no-rc', 'environment-no-command'):
            result.append(Cell(scope+'-'+defect, scope, defect=defect,
                               status='БЛОК-СРЕДЫ' if defect.startswith('environment-') else 'accept',
                               expected='obryv_bez_verdikta'))
    for defect in ('root-decoy', 'suffix-decoy', 'prefix-decoy', 'case-decoy', 'nested-decoy'):
        result.append(Cell('project-'+defect, defect=defect, expected='obryv_bez_verdikta'))
    for defect in ('broken', 'directory', 'dangling', 'layer-missing', 'unreadable'):
        result.append(Cell('profile-'+defect, defect='profile-'+defect, expected='unavailable'))
    result += [Cell('project-custom-path', profile='custom'), Cell('project-defaults-path', profile='defaults'),
               Cell('project-alternate-subject', nnn='153', role='reviewer'),
               Cell('project-environment-round', status='БЛОК-СРЕДЫ', expected='blok_sredy', rounds=True),
               Cell('project-remote-only', defect='remote-only')]
    return tuple(result)


def profile(m, snapshot, c):
    for rel in ('.harness/contracts', '.harness/verdicts', '.harness/registry', '.harness/fixtures',
                'workflow/verdicts.v2', '.github/workflows'):
        (m.repo / rel).mkdir(parents=True, exist_ok=True)
    (m.repo / '.github/workflows/ci.yml').write_text('name: fixture\n')
    layer = json.loads((snapshot / 'registry/harness-project.json').read_bytes())
    paths = dict(contracts='.harness/contracts', verdicts='.harness/verdicts',
                 registry='.harness/registry', fixtures='.harness/fixtures')
    if c.profile == 'custom':
        paths['verdicts'] = 'workflow/verdicts.v2'
    layer['defaults']['workflowPaths'] = paths
    (m.repo / 'registry/harness-project.json').write_text(json.dumps(layer))
    # Policy is enabled in both scopes to keep the environment verdict a genuine
    # 229 input. A station profile with root paths is distinct from NO profile.
    data = dict(schemaVersion=1, repoId='fixture180', language='bash',
                projectLayer=dict(version='1', profilePath='registry/harness-project.json'),
                judges=dict(policy='station'))
    if c.profile != 'defaults':
        data['workflowPaths'] = paths
    if c.profile == 'station':
        # No profile: legacy accept/FAIL regression. Environment cases require
        # the explicit station profile; its path remains root verdicts/.
        if c.status != 'БЛОК-СРЕДЫ':
            return 'verdicts'
        data['workflowPaths'] = dict(contracts='contracts', verdicts='verdicts',
                                     registry='registry', fixtures='fixtures')
    (m.repo / 'harness.project.json').write_text(json.dumps(data))
    return data.get('workflowPaths', paths)['verdicts']


def exercise(door, snapshot, c, scratch):
    with tempfile.TemporaryDirectory(prefix='cell-', dir=scratch) as tmp:
        m = WORLD.Mir(tmp)
        bare = Path(tmp) / 'dev-harness.git'
        run(['git', 'init', '-q', '--bare', bare], expected=0)
        run(['git', '-C', m.repo, 'remote', 'set-url', 'origin', 'file://'+str(bare)], expected=0)
        basepath = profile(m, snapshot, c)
        (m.repo / 'code.txt').write_text('candidate\n')
        obj = commit(m.repo)
        branch = 'wip/'+c.nnn+'/architect'
        run(['git', '-C', m.repo, 'branch', branch, obj], expected=0)
        run(['git', '-C', bare, 'fetch', '-q', m.repo, branch+':refs/heads/'+branch], expected=0)
        holder = 'Judge.'+c.name
        m.start(c.nnn, holder, klass='sudja', rol=c.role, obj=obj)
        m.zhurnal(holder, sdal=True)
        directory = {'critic':'critic', 'critic-sol':'critic', 'reviewer':'review', 'adversary':'adversary'}[c.role]
        basepath = {'root-decoy':'verdicts', 'suffix-decoy':'.harness/verdicts-x',
                    'prefix-decoy':'x.harness/verdicts', 'case-decoy':'.harness/Verdicts',
                    'nested-decoy':'.harness/verdicts/extra'}.get(c.defect, basepath)
        number = '999' if c.defect == 'wrong-number' else c.nnn
        path = f'{basepath}/{directory}/contracts-{number}-{c.form}.md'
        object_line = 'f'*40 if c.defect == 'wrong-object' else obj
        session = holder+'-other' if c.defect == 'wrong-session' else holder
        role = 'architect' if c.defect == 'wrong-role' else c.role
        body = f'{c.status}\nOBJECT={object_line}\nСУД: роль={role}; сессия={session}; модель-факт=fixture\n'
        if c.status == 'БЛОК-СРЕДЫ':
            if c.defect != 'environment-no-command':
                body += 'СРЕДА-КОМАНДА: exit 7\n'
            if c.defect != 'environment-no-rc':
                body += 'СРЕДА-RC: 7\n'
        if c.defect != 'absent':
            target = m.repo / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(body)
            if c.defect != 'untracked':
                run(['git', '-C', m.repo, 'add', path], expected=0)
            if c.defect not in ('untracked', 'staged'):
                commit(m.repo, 'architect' if c.defect == 'wrong-author' else c.role)
            if c.defect == 'remote-only':
                remote_tip = run(['git', '-C', m.repo, 'rev-parse', 'HEAD'], expected=0).stdout.strip()
                run(['git', '-C', bare, 'fetch', '-q', m.repo, 'HEAD:refs/heads/judge180'], expected=0)
                # Build a separate receiving repository: no shared object store.
                receiver = Path(tmp) / 'receiver'
                run(['git', 'init', '-q', receiver], expected=0)
                run(['git', '-C', receiver, 'remote', 'add', 'origin', 'file://'+str(bare)], expected=0)
                run(['git', '-C', receiver, 'fetch', '-q', 'origin', branch], expected=0)
                run(['git', '-C', receiver, 'checkout', '-q', 'FETCH_HEAD'], expected=0)
                if run(['git', '-C', receiver, 'cat-file', '-e', remote_tip.decode()]).returncode == 0:
                    raise Infrastructure('REMOTE_ONLY_NOT_REMOTE')
                m.repo = receiver
                profile(m, snapshot, c)
        config = m.repo / 'harness.project.json'
        if c.defect.startswith('profile-'):
            config.unlink()
            if c.defect == 'profile-broken':
                config.write_text('{broken')
            elif c.defect == 'profile-directory':
                config.mkdir()
            elif c.defect == 'profile-dangling':
                config.symlink_to('missing-profile.json')
            elif c.defect == 'profile-layer-missing':
                config.write_text(json.dumps(dict(schemaVersion=1, repoId='fixture180', language='bash',
                    projectLayer=dict(version='1', profilePath='registry/missing.json'))))
            elif c.defect == 'profile-unreadable':
                config.write_text('{}')
                config.chmod(0)
                if os.access(config, os.R_OK):
                    raise Infrastructure('UNREADABLE_REQUIRES_UNPRIVILEGED_UID')
        before = m.ledger.read_bytes()
        holderfile = m.sost / 'zamki/dev-harness' / c.nnn / 'zanyat/holder.json'
        before_holder = holderfile.read_bytes()
        p = run(['bash', door, '--osvobodit', '--sostojanie', m.sost,
                 '--zhurnaly', m.zhurnaly, '--repo', m.repo, c.nnn, holder])
        if c.defect == 'profile-unreadable':
            config.chmod(0o644)
        after = m.ledger.read_bytes()
        if c.expected == 'unavailable':
            if p.returncode != 2 or p.stdout or not any(line.startswith(b'NOT_IMPLEMENTED:') for line in p.stderr.splitlines()):
                return f'PROFILE_REFUSAL rc={p.returncode} out={p.stdout!r} err={p.stderr!r}'
            if after != before or not holderfile.is_file() or holderfile.read_bytes() != before_holder:
                return 'PROFILE_REFUSAL_CHANGED_STATE'
        else:
            if p.returncode == 2:
                raise Infrastructure(f'UNEXPECTED_ENV {c.name} {p.stderr!r}')
            expected_stdout = f'OSVOBOZHDEN dev-harness/{c.nnn} holder={holder} prichina={c.expected}\n'.encode()
            if (p.returncode, p.stdout, p.stderr) != (0, expected_stdout, b''):
                return f'RELEASE rc={p.returncode} out={p.stdout!r} err={p.stderr!r} expected={c.expected}'
            if not after.startswith(before):
                return 'LEDGER_PREFIX_CHANGED'
            added = after[len(before):].splitlines()
            if len(added) != 1:
                return 'RELEASE_COUNT'
            row = json.loads(added[0])
            at = row.pop('at', None)
            if not isinstance(at, str) or not at.endswith('Z'):
                return 'TIMESTAMP'
            if row != dict(t='RELEASE', repoId='dev-harness', subjectId=c.nnn, holder=holder, prichina=c.expected):
                return 'RELEASE_FIELDS '+repr(row)
            if holderfile.parent.exists():
                return 'HOLDER_RETAINED'
        if (holderfile.parent.parent / 'mutex').exists():
            return 'MUTEX_RETAINED'
        if c.rounds:
            event = m.sobytie('retry.json', [WORLD.item(c.role, holder+'.retry',
                ['SUBJECT='+c.nnn, 'WORKTREE='+str(m.repo), 'BRANCH='+branch, 'OBJECT='+obj])])
            expected_rc = 1 if c.expected == 'verdikt_zakommiten' else 0
            before_retry = m.ledger.read_bytes()
            retry = run(['bash', door, '--sudit', '--sostojanie', m.sost,
                         '--zhurnaly', m.zhurnaly, '--repo', m.repo, event])
            if retry.returncode == 2:
                raise Infrastructure('RETRY_ENV '+repr(retry.stderr))
            if retry.returncode != expected_rc:
                return f'ROUND rc={retry.returncode} expected={expected_rc} err={retry.stderr!r}'
            if expected_rc:
                if b'OBJECT_UZHE_SUZHEN' not in retry.stderr or m.ledger.read_bytes() != before_retry:
                    return 'ROUND_SPENT_NOT_PROTECTED'
            else:
                rows = m.ledg()
                if not any(r.get('t') == 'START' and r.get('holder') == holder+'.retry' for r in rows):
                    return 'RETRY_START_MISSING'
                second = run(['bash', door, '--sudit', '--sostojanie', m.sost,
                              '--zhurnaly', m.zhurnaly, '--repo', m.repo, event])
                if second.returncode != 1:
                    return 'OPEN_RETRY_NOT_LIMITED'
        return None


def main():
    global WORLD
    ap = argparse.ArgumentParser()
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument('--repo', type=Path)
    for flag in ('model', 'stabs', 'catalog', 'sintaksis'):
        mode.add_argument('--'+flag, action='store_true')
    ap.add_argument('--case')
    args = ap.parse_args()
    matrix = cells()
    by_name = {c.name:c for c in matrix}
    muts = reference.mutations()
    if len(by_name) != len(matrix) or not matrix:
        raise Infrastructure('EMPTY_OR_DUPLICATE_CATALOG')
    for name, old, new, links, neighbour in muts:
        if not links or neighbour not in by_name or any(link not in by_name for link in links) or old == new:
            raise Infrastructure('INVALID_BINDING '+name)
    if args.catalog:
        for c in matrix:
            print('CELL', c.name, c.expected)
        for name, _, _, links, neighbour in muts:
            for link in links:
                print('LINK', name, link, 'GREEN', neighbour)
        print(f'CATALOG CELLS={len(matrix)} STABS={len(muts)} LINKS={sum(len(m[3]) for m in muts)}')
        return 0
    with tempfile.TemporaryDirectory(prefix='run180-', dir=HERE) as tmp:
        scratch = Path(tmp)
        ENV['TMPDIR'] = str(scratch)
        snapshot = scratch / 'snapshot'
        snapshot.mkdir()
        control = reference.snapshot(ROOT, snapshot, ENV)
        spec = importlib.util.spec_from_file_location('world140', snapshot / 'fixtures/workshop_project/odin_agent_140/probe.py')
        WORLD = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(WORLD)
        WORLD.GIT_ENV = ENV
        if args.sintaksis:
            for f in HERE.glob('*.py'):
                ast.parse(f.read_text(), filename=str(f))
            run(['bash', '-n', control], expected=0)
            p = run(['bash', ROOT / 'scripts/validate_std.sh', 'bash', HERE / 'red_verdict_sessii_profil_180.sh'])
            sys.stdout.buffer.write(p.stdout)
            sys.stderr.buffer.write(p.stderr)
            return p.returncode
        door = control if args.model or args.stabs else args.repo.resolve() / 'scripts/zamok_predmeta.sh'
        if not door.is_file():
            print('SUBJECT_ABSENT', file=sys.stderr)
            return 1
        run(['bash', '-n', door], expected=0)
        selected = [by_name[args.case]] if args.case else matrix
        red = 0
        for c in selected:
            error = exercise(door, snapshot, c, scratch)
            print(('KRASNO' if error else 'ZELENO'), c.name, error or '')
            red += bool(error)
        print(f'CELLS={len(selected)} KRASNYE={red}')
        if red:
            return 1
        if args.stabs:
            text = control.read_text()
            live = 0
            for name, old, new, links, neighbour in muts:
                mutant = control.parent / ('mutant-'+name+'.sh')
                mutant.write_text(reference.mutate(text, name, old, new))
                run(['bash', '-n', mutant], expected=0)
                error = exercise(mutant, snapshot, by_name[neighbour], scratch)
                if error:
                    raise Infrastructure('FALSE_RED '+name+' '+neighbour+' '+error)
                for link in links:
                    error = exercise(mutant, snapshot, by_name[link], scratch)
                    print('LINK', name, link, 'POJMAN' if error else 'STAB_ZHIV', error or '')
                    live += not bool(error)
            print(f'STABS={len(muts)} LINKS={sum(len(m[3]) for m in muts)} ZHIVYH={live}')
            return int(bool(live))
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, ValueError, KeyError, AssertionError, Infrastructure, subprocess.TimeoutExpired) as exc:
        print('NOT_IMPLEMENTED:', exc, file=sys.stderr)
        sys.exit(2)
