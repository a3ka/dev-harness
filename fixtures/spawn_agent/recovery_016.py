#!/usr/bin/env python3
"""016/v5: real launch doors; pre-call expectations stay in memory.

234 state-recover does not advance the branch beyond main or inspect recovery
stdout. Reuse its real 161 World, not that narrower oracle or its reference
implementation. This probe changes no production files and invokes no stubs.
"""
import argparse
import importlib.util
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


class Violation(Exception):
    pass


def demand(condition, reason):
    if not condition:
        raise Violation(reason)


def command(argv, cwd, env):
    return subprocess.run([str(x) for x in argv], cwd=cwd, env=env,
                          capture_output=True, text=True, timeout=45)


def exercise(repo, base):
    spec = importlib.util.spec_from_file_location(
        'world161', ROOT / 'fixtures/workshop_project/proektnaja_raskladka_161/probe.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    world = module.World(base, 'RecoveryQ')
    state = base / 'durable'
    state.mkdir()
    env = dict(world.env, HARNESS_PROJECT_LAYER_ROOT=str(world.draft),
               HARNESS_AGENT_STATE_HOME=str(state))
    for key in ('GIT_DIR', 'GIT_WORK_TREE', 'GIT_INDEX_FILE', 'GIT_COMMON_DIR'):
        env.pop(key, None)

    def git(*args, where=None):
        return module.require(world.git(*args, where=where), 'git ' + repr(args)).strip()

    packet = command(['bash', repo / 'scripts/make_task.sh', '--repo', world.draft,
                      '--role', 'architect', '--kind', 'task', '--contract', '761'], repo, env)
    module.require(packet, 'real make_task')
    # Locate the real packet, without prescribing TMPDIR versus durable state (234).
    manifests = list(base.glob('**/context/761.tsv'))
    if len(manifests) != 1:
        raise RuntimeError('PACKET_CARDINALITY ' + str(len(manifests)))
    manifest = manifests[0]
    saved_packet = manifest.read_bytes()
    world.mint()
    branch = 'wip/761/architect'
    ref = 'refs/heads/' + branch
    spawn = ['bash', repo / 'scripts/spawn_agent.sh', '--root', world.main,
             '--nnn', '761', '--author', 'architect']
    recover = spawn + ['--recover-missing']

    def invoke(argv):
        return command(argv, repo, env)

    def checkout(result, label):
        demand(result.returncode == 0,
               f'{label}: rc={result.returncode}, expected=0; {result.stderr.strip()}')
        rows = result.stdout.splitlines()
        demand(len(rows) == 2 and rows[0].startswith('WORKTREE=')
               and rows[1] == 'BRANCH=' + branch, label + ': WORKTREE/BRANCH stdout')
        wt = Path(rows[0][len('WORKTREE='):])
        demand(wt.is_absolute() and wt.is_dir(), label + ': WORKTREE missing')
        demand(not wt.resolve().is_relative_to(world.main.resolve()), label + ': WORKTREE inside main')
        demand(git('symbolic-ref', 'HEAD', where=wt) == ref, label + ': checkout branch')
        demand(git('rev-parse', '--path-format=absolute', '--git-common-dir', where=wt)
               == str((world.main / '.git').resolve()), label + ': foreign checkout')
        return wt

    wt = checkout(invoke(spawn), 'SPAWN_CONTROL')
    # Non-main tip with actual bytes: recovery from main cannot satisfy this oracle.
    contents = 'saved agent work 016\n'
    (wt / 'recovered.txt').write_text(contents)
    git('add', 'recovered.txt', where=wt)
    git('commit', '-qm', 'agent work after spawn', where=wt)
    tip = git('rev-parse', ref)
    main = git('rev-parse', 'main')
    reflog = git('reflog', 'show', '--format=%H %gs', ref)
    demand(tip != main, 'CONTROL_TIP_EQUALS_MAIN')
    registered = git('worktree', 'list', '--porcelain')
    demand('worktree ' + str(wt) in registered.splitlines(), 'CONTROL_NOT_REGISTERED')
    print(f'SPAWN_CONTROL rc=0 BRANCH={branch} tip={tip} main={main}', flush=True)
    shutil.rmtree(wt)  # Physical loss only: retain worktree registration and branch.

    def preserved(label):
        demand(git('rev-parse', ref) == tip, label + ': branch tip changed')
        demand(git('rev-parse', 'main') == main, label + ': main changed')
        demand(git('reflog', 'show', '--format=%H %gs', ref) == reflog,
               label + ': branch recreated/moved')
        demand(manifest.read_bytes() == saved_packet, label + ': packet changed')

    def restored(label):
        result = invoke(recover)
        recovered = checkout(result, label)
        demand(git('rev-parse', 'HEAD', where=recovered) == tip, label + ': HEAD != saved tip')
        demand((recovered / 'recovered.txt').read_text() == contents, label + ': lost agent bytes')
        preserved(label)
        print(f'{label} rc=0 WORKTREE={recovered} BRANCH={branch} HEAD={tip}', flush=True)
        return recovered

    wt = restored('RECOVERY')

    def refusal(argv, reason, label, live):
        before = git('worktree', 'list', '--porcelain')
        for repetition in (1, 2):
            result = invoke(argv)
            demand(result.returncode == 1 and not result.stdout
                   and result.stderr.startswith('ОТКАЗ:') and reason in result.stderr,
                   f'{label}[{repetition}]: expected rc=1 {reason}; '
                   f'rc={result.returncode}; stdout={result.stdout!r}; {result.stderr.strip()}')
            preserved(label)
            demand(git('worktree', 'list', '--porcelain') == before, label + ': registration changed')
            demand(wt.is_dir() == live, label + ': worktree existence changed')
            if live:
                demand((wt / 'recovered.txt').read_text() == contents, label + ': live files changed')
            print(f'{label}[{repetition}] rc=1 {reason}', flush=True)

    # Each refusal has its own input and repeat, not a union credited on first red.
    refusal(spawn, 'уже существует', 'DOUBLE_SPAWN', True)
    refusal(recover, 'RECOVERY_LIVE', 'LIVE_RECOVERY', True)
    shutil.rmtree(wt)
    manifest.unlink()
    registered = git('worktree', 'list', '--porcelain')
    # The packet is intentionally absent; keep the pre-call oracle in memory.
    for repetition in (1, 2):
        result = invoke(recover)
        demand(result.returncode == 1 and not result.stdout
               and result.stderr.startswith('ОТКАЗ:') and 'нет манифеста make_task' in result.stderr,
               f'MISSING_PACKET[{repetition}]: rc={result.returncode}; {result.stderr.strip()}')
        demand(not manifest.exists() and not wt.exists(), 'MISSING_PACKET: side effect')
        demand(git('rev-parse', ref) == tip and git('rev-parse', 'main') == main
               and git('reflog', 'show', '--format=%H %gs', ref) == reflog
               and git('worktree', 'list', '--porcelain') == registered,
               'MISSING_PACKET: refs/registration changed')
        print(f'MISSING_PACKET[{repetition}] rc=1 нет манифеста make_task', flush=True)
    manifest.write_bytes(saved_packet)
    git('push', '-q', 'origin', ':refs/tags/id/CONTRACT/761')
    refusal(recover, 'не выдан авторитетом', 'DUAL_CONTROL', False)
    git('push', '-q', 'origin', 'refs/tags/id/CONTRACT/761')
    restored('RECOVERY_AFTER_REFUSALS')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--repo', type=Path, required=True)
    args = parser.parse_args()
    repo = args.repo.resolve()
    scratch = ROOT / 'tmp'
    scratch.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='recovery016-', dir=scratch) as directory:
        exercise(repo, Path(directory))
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except Violation as error:
        print('RED_RECOVERY_016: ' + str(error), file=sys.stderr)
        sys.exit(1)
    except (OSError, RuntimeError, subprocess.TimeoutExpired, ValueError) as error:
        print('NOT_IMPLEMENTED: ' + str(error), file=sys.stderr)
        sys.exit(2)
