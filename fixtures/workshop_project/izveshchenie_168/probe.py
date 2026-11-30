#!/usr/bin/env python3
"""Public-door red probe; reference transitions and bound mutants are separate evidence."""
import csv
from datetime import date, timedelta
import importlib.util
from pathlib import Path
import subprocess
import sys
import tempfile

from regressions import regression_cases, real_regressions
from index_cases import index_cases, live_index_cases
from calendar_cases import calendar_cases, live_calendar_cases, SEED_TODAY

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SEED = HERE / 'seed.tsv'
SPEC = importlib.util.spec_from_file_location('project_world_161', HERE.parent / 'proektnaja_raskladka_161/probe.py')
world_module = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(world_module)
World = world_module.World


def records():
    with SEED.open(encoding='utf-8', newline='') as source:
        return tuple(csv.DictReader(source, delimiter='\t'))


def emit(record):
    return 'NOTICE\t' + '\t'.join(record[key] for key in (
        'record_id', 'date', 'contract', 'affected_scripts', 'change', 'correct_invocation'))


def model(stage, ledger, used, acknowledged=None, changed=(), mutant=None, contract='161',
          registered=False, branch='wip/161/architect', local_used=None, index_state='valid',
          today=SEED_TODAY, ledger_state='valid'):
    """Reference only: expectations are literal inputs captured before invocation."""
    if index_state not in ('valid', 'header-only') and mutant != 'accept_' + index_state:
        return 2, 'NOT_IMPLEMENTED'
    if index_state == 'header-only' and mutant == 'reject_explicit_zero':
        return 2, 'NOT_IMPLEMENTED'
    if registered:
        if mutant == 'registered_silence' and local_used is None:
            return 0, ''
        if mutant == 'require_registered_usage' and local_used is None:
            return 1, 'NOTICE_USAGE_INVALID'
        if mutant == 'validate_registered_usage' and local_used == 'malformed':
            return 1, 'NOTICE_USAGE_INVALID'
        if mutant == 'local_usage_source':
            used = local_used
        if mutant == 'skip_registered_land' and stage == 'land_project':
            return 0, ''
    if stage == 'brief':
        if used is None:
            return (1, 'NOTICE_USAGE_INVALID') if mutant == 'require_toy_usage' else (0, '')
        if used == 'malformed':
            return (0, '') if mutant == 'accept_bad_usage' else (1, 'NOTICE_USAGE_INVALID')
        if ledger_state != 'valid':
            return (0, '') if mutant == 'accept_bad_ledger' else (1, 'NOTICE_LEDGER_INVALID')
        if registered and mutant == 'reject_registered':
            return 1, 'MECHANISM_USAGE_DRIFT'
        if mutant == 'require_ack' and acknowledged is None:
            return 1, 'NOTICE_ACK_INVALID'
        if mutant == 'validate_ack' and acknowledged is not None and not acknowledged.isdecimal():
            return 1, 'NOTICE_ACK_INVALID'
        if mutant == 'empty_brief':
            return 0, ''
        if mutant == 'all_projects':
            used = {script for row in ledger for script in row['affected_scripts'].split(',')}
        upper = date.fromisoformat(today)
        lower = upper - timedelta(days=29)
        pending = []
        for row in ledger:
            day = date.fromisoformat(row['date'])
            low_ok = day > lower if mutant == 'exclude_lower' else day >= lower
            high_ok = day < upper if mutant == 'exclude_today' else day <= upper
            if mutant == 'include_too_old':
                low_ok = True
            if mutant == 'include_future':
                high_ok = True
            if low_ok and high_ok and used.intersection(row['affected_scripts'].split(',')):
                pending.append(row)
        if mutant == 'legacy_cursor' and acknowledged is not None:
            pending = [row for row in pending if int(row['record_id']) > int(acknowledged)]
        if mutant == 'sort_dates':
            pending.sort(key=lambda row: row['date'])
        if mutant == 'last_only':
            pending = pending[-1:]
        if mutant == 'truncated':
            return 0, '\n'.join('NOTICE\t' + row['record_id'] for row in pending)
        return 0, '\n'.join(map(emit, pending))
    if mutant == 'allow_missing':
        return 0, ''
    if mutant == 'done_only' and stage == 'land':
        return 0, ''
    if mutant == 'land_only' and stage == 'done':
        return 0, ''
    changed_used = used.intersection(changed)
    if mutant == 'eager_contract' and not changed_used and not branch.split('/')[1].isdigit():
        return 2, 'NOT_IMPLEMENTED'
    if mutant == 'skip_used':
        return 0, ''
    covered = {script for row in ledger if row['contract'] == contract
               for script in row['affected_scripts'].split(',')}
    if changed_used - covered:
        return 1, 'MECHANISM_NOTICE_MISSING:' + sorted(changed_used - covered)[0]
    return 0, ''


def base_cases(ledger):
    used = {'scripts/make_task.sh', 'scripts/spawn_agent.sh'}
    first, second, third = ledger
    for label, stage, rows, scripts, changed, expected, mutant in (
        ('BRIEF recent', 'brief', ledger, used, (), (0, emit(first) + '\n' + emit(second)), 'empty_brief'),
        ('BRIEF isolated', 'brief', ledger, {'scripts/gitw'}, (), (0, ''), 'all_projects'),
        ('BRIEF third project', 'brief', ledger, {'scripts/zamok_predmeta.sh'}, (), (0, emit(third)), 'truncated'),
        ('BRIEF all rows', 'brief', ledger, used, (), (0, emit(first) + '\n' + emit(second)), 'last_only'),
        ('LAND covered', 'land', ledger, used, ('scripts/make_task.sh',), (0, ''), None),
        ('LAND missing', 'land', (second, third), used, ('scripts/spawn_agent.sh',),
         (1, 'MECHANISM_NOTICE_MISSING:scripts/spawn_agent.sh'), 'done_only'),
        ('DONE missing', 'done', (second, third), used, ('scripts/spawn_agent.sh',),
         (1, 'MECHANISM_NOTICE_MISSING:scripts/spawn_agent.sh'), 'land_only'),
        ('LAND unrelated', 'land', ledger, used, ('scripts/gitw',), (0, ''), None),
        ('LAND ungated', 'land', (second, third), used, ('scripts/spawn_agent.sh',),
         (1, 'MECHANISM_NOTICE_MISSING:scripts/spawn_agent.sh'), 'allow_missing'),
    ):
        yield label, dict(stage=stage, ledger=rows, used=scripts, changed=changed), expected, mutant


def cases(ledger):
    yield from base_cases(ledger)
    for factory in (regression_cases, index_cases):
        for label, inputs, expected, mutant in factory(ledger, emit):
            yield label, dict(ledger=ledger, **inputs), expected, mutant
    yield from calendar_cases(ledger, emit)


def check(label, actual, wanted, failures):
    if actual != wanted:
        failures.append(f'{label} KRASNO: got={actual!r} expected={wanted!r}')
    else:
        print(f'{label} ok')


def invoke(*command, env):
    return subprocess.run(tuple(map(str, command)), text=True, capture_output=True,
                          env=env, check=False)


def real_writers(ledger, failures):
    with tempfile.TemporaryDirectory(prefix='fixture-168-writers-') as temp:
        world = World(Path(temp), 'notification-project')
        env = dict(world.env, HARNESS_PROJECT_LAYER_ROOT=str(world.main))
        world.put('.harness/registry/mechanisms.tsv', 'script\nscripts/make_task.sh\nscripts/spawn_agent.sh\n')
        world.put('.harness/contracts/761-notice.md',
                  '# Контракт 761\n## Существующее\n- project\n## Предмет\n- change\n'
                  'ЗОНА implementer: scripts/spawn_agent.sh\n'
                  'ПРОВОДКА:\n- guard=scripts/spawn_agent.sh\n'
                  'ПРОВОДКА-ЭНФОРСМЕНТ: проверка скрипта без ролевой нормы.\n'
                  '## Незаполненные требования:\nнет\n')
        world.put('.github/workflows/ci.yml',
                  'name: fixture\non: [push]\njobs:\n  check:\n'
                  '    steps:\n      - run: bash scripts/spawn_agent.sh\n')
        world.git('add', '-A')
        world.git('commit', '-qm', 'baseline contract for notice publication')
        world.git('tag', '-a', 'frozen/contracts/761/1', '-m', 'frozen baseline')
        draft_script = world.draft / 'scripts/spawn_agent.sh'
        draft_script.parent.mkdir(parents=True, exist_ok=True)
        draft_script.write_text('#!/bin/sh\nprintf changed\n', encoding='utf-8')
        world.git('add', '-A', where=world.draft)
        world.git('commit', '-qm', 'change shared mechanism without notice', where=world.draft)
        world.put('.harness/verdicts/review/contracts-761-impl.md', 'accept\n')
        world.git('add', '-A')
        world.git('commit', '-qm', 'reviewed candidate')
        before = world.snapshot()
        land = invoke('bash', ROOT / 'scripts/land_project.sh', '--repo', world.main,
                      '--branch', 'wip/759/architect', env=env)
        if land.returncode != 1 or 'MECHANISM_NOTICE_MISSING:scripts/spawn_agent.sh' not in land.stderr:
            failures.append('LAND_WRITER_NOT_GATED: rc=' + str(land.returncode) + ' stderr=' + land.stderr)
        if world.snapshot() != before:
            failures.append('LAND_WRITER_MUTATED_MAIN')
        world.put('scripts/spawn_agent.sh', '#!/bin/sh\nprintf changed\n')
        world.git('add', '-A')
        world.git('commit', '-qm', 'main change shared mechanism without notice')
        before_done = world.snapshot()
        done = invoke('bash', ROOT / 'scripts/done_contract.sh',
                      '.harness/contracts/761-notice.md', 'fixture note', world.main, env=env)
        if done.returncode != 1 or 'MECHANISM_NOTICE_MISSING:scripts/spawn_agent.sh' not in done.stderr:
            failures.append('DONE_WRITER_NOT_GATED: rc=' + str(done.returncode) + ' stderr=' + done.stderr)
        if world.snapshot() != before_done:
            failures.append('DONE_WRITER_MUTATED_MAIN')
        if world.git('tag', '-l', 'done/contracts/761/*').stdout.strip():
            failures.append('DONE_WRITER_CREATED_TAG')
        station = World(Path(temp), 'station-writer')
        station.put('registry/project-mechanisms.tsv',
                    'projectId\tscript\nnotification-project\tscripts/spawn_agent.sh\n')
        station.put('registry/mechanism-changes.tsv', '\t'.join(ledger[0]) + '\n' + ''.join(
            '\t'.join(row.values()) + '\n' for row in ledger))
        station.put('scripts/spawn_agent.sh', '#!/bin/sh\nprintf baseline\n')
        station.put('.harness/contracts/168-notice.md',
                    '# Контракт 168\n## Предмет\n- test\n'
                    'ЗОНА implementer: scripts/spawn_agent.sh\n'
                    'ПРОВОДКА:\n- guard=scripts/spawn_agent.sh\n'
                    'ПРОВОДКА-ЭНФОРСМЕНТ: механический guard.\n'
                    '## Незаполненные требования:\nнет\n')
        station.git('add', '-A')
        station.git('commit', '-qm', 'station baseline')
        station.git('tag', '-a', 'frozen/contracts/168/1', '-m', 'station frozen')
        candidate = Path(temp) / 'station-candidate'
        station.git('worktree', 'add', '-q', '-b', 'wip/168/implementer', candidate)
        (candidate / 'scripts/spawn_agent.sh').write_text('#!/bin/sh\nprintf changed\n', encoding='utf-8')
        station.git('add', '-A', where=candidate)
        result = invoke('git', '-C', candidate, '-c', 'user.name=implementer',
                        '-c', 'user.email=implementer@dev-harness.local', 'commit', '-qm',
                        'modify shared script without record', env=station.env)
        world_module.require(result, 'station candidate')
        command = ('bash', ROOT / 'scripts/land_agent.sh', '--root', station.main,
                   '--branch', 'wip/168/implementer', '--worktree', candidate)
        before = station.snapshot()
        land = invoke(*command, env=station.env)
        missing = 'MECHANISM_NOTICE_MISSING:scripts/spawn_agent.sh'
        if land.returncode != 1 or missing not in land.stderr + land.stdout:
            failures.append('STATION_LAND_WRITER_NOT_GATED: rc=' + str(land.returncode) + ' stderr=' + land.stderr)
        if station.snapshot() != before:
            failures.append('STATION_LAND_WRITER_MUTATED_MAIN')
        if land.returncode == 1 and missing in land.stderr + land.stdout:
            path = station.main / 'registry/mechanism-changes.tsv'
            path.write_text(path.read_text(encoding='utf-8') +
                            '4\t2026-11-08\t168\tscripts/spawn_agent.sh\tЗаписанное изменение'
                            '\tbash scripts/spawn_agent.sh --root <project-main>\n', encoding='utf-8')
            station.git('add', 'registry/mechanism-changes.tsv')
            station.git('commit', '-qm', 'register mechanism change')
            admitted = invoke(*command, env=station.env)
            if admitted.returncode or 'LANDED main=' not in admitted.stdout:
                failures.append('STATION_LAND_RECORDED_REFUSED: rc=' + str(admitted.returncode) + ' stderr=' + admitted.stderr)
        done_world = World(Path(temp), 'station-done')
        done_world.put('registry/project-mechanisms.tsv',
                       'projectId\tscript\nnotification-project\tscripts/make_task.sh\n')
        done_world.put('registry/mechanism-changes.tsv', '\t'.join(ledger[0]) + '\n' + ''.join(
            '\t'.join(row.values()) + '\n' for row in ledger))
        done_world.put('.harness/contracts/768-mechanism.md',
                       '# Контракт 768\n## Предмет\n- change\n'
                       'ПРОВОДКА:\n- guard=scripts/make_task.sh\n'
                       'ПРОВОДКА-ЭНФОРСМЕНТ: механический guard.\n'
                       '## Незаполненные требования:\nнет\n')
        done_world.put('scripts/make_task.sh', '#!/bin/sh\nprintf baseline\n')
        done_world.put('.github/workflows/ci.yml',
                       'name: fixture\non: [push]\njobs:\n  check:\n'
                       '    steps:\n      - run: bash scripts/make_task.sh\n')
        done_world.git('add', '-A')
        done_world.git('commit', '-qm', 'done frozen baseline')
        done_world.git('tag', '-a', 'frozen/contracts/768/1', '-m', 'frozen baseline')
        done_world.put('scripts/make_task.sh', '#!/bin/sh\nprintf changed\n')
        done_world.put('.harness/verdicts/review/contracts-768-impl.md', 'accept\n')
        done_world.git('add', '-A')
        done_world.git('commit', '-qm', 'reviewed change without matching notice')
        before = done_world.snapshot()
        done = invoke('bash', ROOT / 'scripts/done_contract.sh', '.harness/contracts/768-mechanism.md',
                      'fixture note', done_world.main, env=done_world.env)
        if done.returncode != 1 or 'MECHANISM_NOTICE_MISSING:scripts/make_task.sh' not in done.stdout + done.stderr:
            failures.append('STATION_DONE_WRITER_NOT_GATED: rc=' + str(done.returncode) + ' stderr=' + done.stderr)
        if done_world.snapshot() != before:
            failures.append('STATION_DONE_WRITER_MUTATED_MAIN')
        if done_world.git('tag', '-l', 'done/contracts/768/*').stdout.strip():
            failures.append('STATION_DONE_WRITER_CREATED_TAG')


def main():
    global ROOT
    args = sys.argv[1:]
    if (not args or args[0] not in ('--repo', '--model', '--stabs')
            or len(args) > (2 if args[0] == '--repo' else 1)):
        print('usage: probe.py --repo [root]|--model|--stabs', file=sys.stderr)
        return 2
    if len(args) == 2:
        ROOT = Path(args[1]).resolve()
    ledger = records()
    failures = []
    if args[0] in ('--model', '--stabs'):
        bindings = 0
        for label, inputs, expected, mutant in cases(ledger):
            check(label, model(**inputs), expected, failures)
            if args[0] == '--stabs' and mutant:
                bindings += 1
                if model(mutant=mutant, **inputs) == expected:
                    failures.append(f'STAB_ZHIV {mutant}: {label}')
                else:
                    print(f'STAB {mutant} caught: {label}')
        if args[0] == '--stabs':
            print(f'SVJAZI {bindings}')
            print('ZHIVYH ' + str(sum('STAB_ZHIV ' in item for item in failures)))
    else:
        real_writers(ledger, failures)
        real_regressions(ROOT, World, world_module.require, ledger, invoke, failures)
        live_index_cases(ROOT, World, world_module.require, ledger, emit, invoke, failures)
        live_calendar_cases(ROOT, World, world_module.require, ledger, emit, invoke, failures)
    for message in failures:
        print(message, file=sys.stderr)
    return int(bool(failures))


if __name__ == '__main__':
    sys.exit(main())
