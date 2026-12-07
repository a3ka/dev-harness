#!/usr/bin/env python3
"""WT-071-234: actual GC census, never deletion; own Git worlds only."""
import argparse
import hashlib
import os
from pathlib import Path
import shlex
import shutil
import stat
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[2]
# Historical GC, not HEAD or future frozen refs. Only SWEEP is replaced in model.
GC_BLOB = '158b3d1adfe673e1cca32409c0bbc0ec9831a09d'
MUTANTS = {'omit-state': 'new-census', 'print-live': 'live-not-census'}


def run(argv, env=None, check=True):
    p = subprocess.run([str(x) for x in argv], env=env, text=True,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if check and p.returncode:
        raise RuntimeError(f'{argv}: rc={p.returncode}\n{p.stdout}{p.stderr}')
    return p


def git(repo, *args):
    return run(['git', '-C', repo, '-c', 'user.name=architect',
                '-c', 'user.email=architect@dev-harness.local',
                '-c', 'core.hooksPath=/dev/null', '-c', 'commit.gpgsign=false', *args]).stdout.strip()


def selected(env):
    value = run(['bash', '-uc', 'source "$1"; agent_state_base', '_',
                 ROOT / 'scripts/lib_agent_state.sh'], env=env).stdout
    if not value or not Path(value).is_absolute():
        raise RuntimeError('invalid fixture state base')
    return Path(value).resolve()


def hash8(repo):
    return hashlib.sha256(os.fsencode(repo.resolve())).hexdigest()[:8]


def census(repo, defect):
    old = Path(os.environ['TMPDIR']) / 'dev-harness-worktrees' / hash8(repo)
    new = selected(os.environ) / 'dev-harness-worktrees' / hash8(repo)
    bases = [old] if defect == 'omit-state' else list(dict.fromkeys((old, new)))
    for base in bases:
        if not base.is_dir():
            continue
        for entry in base.iterdir():
            kind = entry.lstat().st_mode
            if stat.S_ISFIFO(kind):
                print(f'gc: остаток — fifo: {entry}', file=sys.stderr)
            elif stat.S_ISLNK(kind):
                label = 'символическая ссылка' if entry.exists() else 'битая символическая ссылка'
                print(f'gc: остаток — {label}: {entry} → {os.readlink(entry)}', file=sys.stderr)
            elif stat.S_ISREG(kind):
                print(f'gc: остаток — обычный файл: {entry}', file=sys.stderr)
            elif stat.S_ISDIR(kind) and ((entry / '.git').is_dir()
                                        or (defect == 'print-live' and (entry / '.git').is_file())):
                print(f'gc: остаток — worktree-каталог: {entry}', file=sys.stderr)
    return 0


def tool(base, mode, defect):
    tools = base / 'tools'
    tools.mkdir()
    shutil.copy2(ROOT / 'scripts/lib_agent_state.sh', tools / 'lib_agent_state.sh')
    target = tools / 'gc_agent_branches.sh'
    if mode == 'model':
        body = git(ROOT, 'cat-file', 'blob', GC_BLOB)
        begin = body.index('# SWEEP остатков worktrees')
        end = body.index('# ─── МУСОРНЫЕ WORKTREE', begin)
        command = (f'python3 {shlex.quote(str(Path(__file__).resolve()))} '
                   f'--census "$ROOT" --defect {shlex.quote(defect)} || exit $?\n\n')
        target.write_text(body[:begin] + command + body[end:] + '\n')
    else:
        shutil.copy2(ROOT / 'scripts/gc_agent_branches.sh', target)
    return ['bash', target]


def exercise(base, env, command, sentinel=False):
    repo = base / 'repo'
    git(base, 'init', '-q', '-b', 'main', repo)
    git(repo, 'commit', '-q', '--allow-empty', '-m', 'base')
    old = Path(env['TMPDIR']) / 'dev-harness-worktrees' / hash8(repo)
    new = selected(env) / 'dev-harness-worktrees' / hash8(repo)
    lines = {'old': set(), 'new': set()}
    survivors = []
    for label, root in (('old', old), ('new', new)):
        root.mkdir(parents=True)
        fifo, link = root / 'forgotten-fifo', root / 'forgotten-link'
        os.mkfifo(fifo)
        link.symlink_to('absent-target')
        lines[label] = {f'gc: остаток — fifo: {fifo}',
                        f'gc: остаток — битая символическая ссылка: {link} → absent-target'}
        full, empty = root / 'nonempty', root / 'empty'
        full.mkdir()
        (full / 'keep').write_bytes(b'preserve census-only\x00\xff')
        empty.mkdir()
        # Save expected types, link targets and bytes before invoking the subject.
        survivors.extend(((fifo, stat.S_IFIFO, None), (link, stat.S_IFLNK, 'absent-target'),
                          (full / 'keep', stat.S_IFREG, b'preserve census-only\x00\xff'),
                          (empty, stat.S_IFDIR, None)))
    live = new / 'wip-071-live'
    git(repo, 'worktree', 'add', '-q', '-b', 'wip/071/live', live)
    git(live, 'commit', '-q', '--allow-empty', '-m', 'unmerged live work')
    live_oid = git(live, 'rev-parse', 'HEAD')
    argv = [*command, '--root', repo, '--expect-kept', f'refs/heads/wip/071/live={live_oid}']
    p = run(argv, env=env, check=False)
    output = set((p.stdout + p.stderr).splitlines())
    registered = f'worktree {live}' in git(repo, 'worktree', 'list', '--porcelain').splitlines()
    retained = registered and live.is_dir() and git(live, 'rev-parse', 'HEAD') == live_oid
    for path, kind, value in survivors:
        if not os.path.lexists(path):
            retained = False
            continue
        retained = retained and path.lstat().st_mode & 0o170000 == kind
        if kind == stat.S_IFLNK:
            retained = retained and os.readlink(path) == value
        elif kind == stat.S_IFREG:
            retained = retained and path.read_bytes() == value
    results = {
        'old-census': lines['old'] <= output,
        'new-census': lines['new'] <= output,
        'live-not-census': not any(line.startswith('gc: остаток — ') and str(live) in line
                                   for line in output),
        'directories-not-census': not any(line.startswith('gc: остаток — ') and
                                         any(str(root / name) in line for root in (old, new)
                                             for name in ('nonempty', 'empty')) for line in output),
        'census-preserves-all': retained,
        'gc-success': p.returncode == 0,
    }
    if sentinel and all(results.values()):
        # verify_antiplacebo additionally requires an actual rc=1 rerunnable
        # invocation. This existing --expect-kept refusal is a runner sentinel,
        # NOT evidence of the census change; that evidence is above and in stabs.
        # The runner judges BARRIER calls, not fixture rc: do not provide its
        # negative sentinel after a failed census assertion (false green).
        missing = 'refs/heads/wip/079/absent'
        red = run([*command, '--root', repo, '--expect-kept', missing], env=env, check=False)
        results['runner-refusal'] = (red.returncode == 1 and
                                   'заявленная зависшая ветка не наблюдается' in red.stderr)
    return results, p.stdout + p.stderr


def environment(base, variant):
    env = dict(os.environ)
    for key in ('GIT_DIR', 'GIT_WORK_TREE', 'GIT_INDEX_FILE', 'GIT_OBJECT_DIRECTORY',
                'GIT_ALTERNATE_OBJECT_DIRECTORIES', 'GIT_AUTHOR_NAME', 'GIT_AUTHOR_EMAIL',
                'GIT_COMMITTER_NAME', 'GIT_COMMITTER_EMAIL', 'HARNESS_AGENT_STATE_HOME', 'XDG_STATE_HOME'):
        env.pop(key, None)
    env.update(HOME=str(base / 'home'), TMPDIR=str(base / 'tmp'),
               GIT_CONFIG_GLOBAL='/dev/null', GIT_CONFIG_SYSTEM='/dev/null')
    Path(env['HOME']).mkdir()
    Path(env['TMPDIR']).mkdir()
    if variant == 'override':
        env.update(HARNESS_AGENT_STATE_HOME=str(base / 'dev-harness-agent-state'),
                   XDG_STATE_HOME=str(base / 'ignored-xdg'))
    elif variant == 'xdg':
        env['XDG_STATE_HOME'] = str(base / 'xdg')
    return env


def main():
    global ROOT
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', type=Path, default=ROOT)
    ap.add_argument('--model', action='store_true')
    ap.add_argument('--stabs', action='store_true')
    ap.add_argument('--fixture', action='store_true')
    ap.add_argument('--barrier')
    ap.add_argument('--work', type=Path)
    ap.add_argument('--census', type=Path)
    ap.add_argument('--defect', default='')
    args = ap.parse_args()
    ROOT = args.repo.resolve()
    if args.census:
        return census(args.census, args.defect)
    if args.fixture:
        base = args.work / 'state-census-071'
        base.mkdir()
        results, detail = exercise(base, dict(os.environ), [args.barrier], sentinel=True)
        for name, good in results.items():
            print(f'{"ok" if good else "RED"}: gc-{name}')
        if not all(results.values()):
            print(detail)
        return int(not all(results.values()))
    failures = 0
    with tempfile.TemporaryDirectory(prefix='census071-', dir=os.environ.get('TMPDIR')) as tmp:
        root = Path(tmp)
        if args.stabs:
            for mutant, cell in MUTANTS.items():
                base = root / mutant
                base.mkdir()
                env = environment(base, 'override')
                results, detail = exercise(base, env, tool(base, 'model', mutant))
                # Green neighbour is a distinct, still-observable obligation on
                # the same world: old census for omit-state; new fifo for print-live.
                neighbour = results['old-census' if mutant == 'omit-state' else 'new-census']
                caught = not results[cell] and neighbour and results['gc-success']
                failures += not caught
                print(f'STAB gc-{mutant} {"caught" if caught else "ZHIV"} input={cell} neighbour={neighbour}')
                if not caught:
                    print(detail)
            print(f'STABS={len(MUTANTS)} CAUGHT={len(MUTANTS)-failures} RED={failures}')
        else:
            cells = 0
            for variant in ('override', 'xdg', 'home'):
                base = root / variant
                base.mkdir()
                env = environment(base, variant)
                results, detail = exercise(base, env, tool(base, 'model' if args.model else 'repo', ''))
                for name, good in results.items():
                    cells += 1
                    failures += not good
                    print(f'{"ok" if good else "RED"}: gc-{variant}-{name}')
                if not all(results.values()):
                    print(detail)
            print(f'CELLS={cells} GREEN={cells-failures} RED={failures}')
    return int(bool(failures))


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (RuntimeError, OSError) as exc:
        print('NOT_IMPLEMENTED: ' + str(exc), file=sys.stderr)
        sys.exit(2)
