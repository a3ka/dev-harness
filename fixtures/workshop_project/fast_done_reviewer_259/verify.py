#!/usr/bin/env python3
"""Последовательные двери с ENV-бюджетом листа; точные множества и сырые исходы."""
import argparse
import ast
from collections import Counter
import json
import os
from pathlib import Path
import subprocess
import sys
import time

from cases import CELLS, BEFORE_CELLS
from stabs import LINKS
from adapter import select_shard, worker_shards, temporary_directory, waited_run
import f1f2
import previous_steps
import effective_context

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
RUNNER = 'fixtures/workshop_project/fast_done_reviewer_259/red_fast_done_reviewer_259.sh'
RUNNER258 = 'fixtures/workshop_project/fast_track_258/red_fast_track_258.sh'
SELF = 'fixtures/workshop_project/fast_done_reviewer_259/verify.py'
CONTRACT = 'contracts/259-fast-done-reviewer-verdikt.md'
# Единственный манифест дверей; каталоги и связи по-прежнему принадлежат семьям.
SHARDS = {'model': 3, 'repo': 2, 'suite-258': 4}
LABELS = {'model': 'Model', 'repo': 'Repo', 'suite-258': 'Suite-258'}


def cell_sets(output):
    good, bad = set(), set()
    for line in output.splitlines():
        fields = line.split()
        if len(fields) >= 3 and fields[0] == 'CELL':
            (good if fields[2] == 'GREEN' else bad).add(fields[1])
    return good, bad


def literal(file, name):
    node = next(n.value for n in ast.parse((HERE / file).read_text()).body
                if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == name for t in n.targets))
    return ast.literal_eval(node)


def shard_commands(before):
    rows = []
    for mode, count in SHARDS.items():
        runner = RUNNER258 if mode.endswith('-258') else RUNNER
        cli = ['--repo', '.'] if mode == 'repo' else ['--model', '--with-stabs']
        for index in range(1, count + 1):
            rows.append((mode + '-' + str(index), ['bash', runner, *cli, '--shard', f'{index}/{count}', '--jobs', '2'],
                         1 if mode == 'repo' and before else 0))
    return rows


def shard_lines():
    return [f'- {LABELS[mode]}-{index} · {SELF}' + (' --before-implementation' if mode == 'repo' else '')
            + f' --door {mode}-{index} · 0 · 0'
            for mode, count in SHARDS.items() for index in range(1, count + 1)]


def check_partitions(text=None):
    # Полные каталоги снимаются ДО проверяемого разбиения, из канона семей.
    p = subprocess.run(['bash', RUNNER258, '--catalog'], cwd=ROOT, capture_output=True, text=True, check=True)
    prior, _ = json.JSONDecoder().raw_decode(p.stdout)
    catalogs = {'model': CELLS, 'repo': CELLS, 'suite-258': prior['cells']}
    for mode, full in catalogs.items():
        parts = [select_shard(full, child) for index in range(1, SHARDS[mode] + 1)
                 for child in worker_shards(f'{index}/{SHARDS[mode]}')]
        if not full or Counter(name for part in parts for name in part) != Counter({name: 1 for name in full}):
            raise ValueError('PARTITION_INCOMPLETE: ' + mode)
        if mode != 'repo':
            links = LINKS if mode == 'model' else prior['stabs']
            names = [name for part in parts for name, (red, _) in links.items() if red in part]
            if not links or Counter(names) != Counter({name: 1 for name in links}):
                raise ValueError('PARTITION_INCOMPLETE: stabs ' + mode)
    # Канонические строки, не второй парсер формата листа (им владеет check_sdacha).
    text = (HERE / 'SDACHA.md').read_text() if text is None else text
    section = text.split('## Двери\n', 1)[1].split('\n## ', 1)[0]
    actual = [line for line in section.splitlines()
              if any(line.startswith('- ' + label + '-') for label in LABELS.values())]
    if Counter(actual) != Counter(shard_lines()):
        raise ValueError('PARTITION_INCOMPLETE: SDACHA')
    print('PARTITIONS', ' '.join(f'{mode}={len(catalogs[mode])}/{count}' for mode, count in SHARDS.items()),
          'STABS_259', len(LINKS), 'STABS_258', len(prior['stabs']))
    return 0


def partition_regression():
    global worker_shards
    text = (HERE / 'SDACHA.md').read_text()
    for mode in SHARDS:
        line = next(row for row in shard_lines() if row.startswith('- ' + LABELS[mode] + '-1 ·'))
        for mutation, changed in [('drop', text.replace(line + '\n', '', 1)),
                                  ('duplicate', text.replace(line, line + '\n' + line, 1))]:
            try:
                check_partitions(changed)
            except ValueError as error:
                print('PARTITION_CONTROL', mode, mutation, 'RC=1', error)
            else:
                return 1
    # Перестановка канонических строк эквивалентна и должна остаться зелёной.
    lines = shard_lines()
    swapped = text.replace(lines[0], '__FIRST_SHARD__', 1).replace(lines[1], lines[0], 1).replace('__FIRST_SHARD__', lines[1], 1)
    check_partitions(swapped)
    print('PARTITION_HONEST_REORDER RC=0')
    original = worker_shards
    try:
        for mutation, change in [('drop-worker', lambda parts: parts[:-1]),
                                  ('duplicate-worker', lambda parts: parts + parts[:1])]:
            worker_shards = lambda coordinate: change(original(coordinate))
            try:
                check_partitions(text)
            except ValueError as error:
                print('PARTITION_CONTROL', mutation, 'RC=1', error)
            else:
                return 1
        worker_shards = lambda coordinate: tuple(reversed(original(coordinate)))
        check_partitions(text)
        print('PARTITION_HONEST_WORKER_REORDER RC=0')
    finally:
        worker_shards = original
    return 0


def wait_for_load():
    for attempt in range(20):
        load = os.getloadavg()[0]
        print('LOAD', attempt + 1, load, flush=True)
        if load < 24:
            return
        time.sleep(120)
    raise RuntimeError('LOAD_LIMIT: twenty measurements at load1 >= 24')


def run_door(name, command, expected):
    wait_for_load()
    with temporary_directory('verify259-') as scratch:
        home = scratch / 'home'
        home.mkdir()
        env = {k: v for k, v in os.environ.items() if not k.startswith(('GIT_', 'GH_', 'GITHUB_'))}
        env.update(HOME=str(home), TMPDIR=str(scratch), PYTHONDONTWRITEBYTECODE='1', LANG='C.UTF-8',
                   VALIDATE_STD_SHELLCHECK='/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck')
        wanted_cells, wanted_stabs = None, None
        if '--shard' in command:
            catalog = {'cells': CELLS, 'stabs': LINKS}
            if name.startswith('suite-258-'):
                p = waited_run(['bash', RUNNER258, '--catalog'], cwd=ROOT, env=env, text=True)
                p.check_returncode()
                catalog, _ = json.JSONDecoder().raw_decode(p.stdout)
            wanted_cells = set(select_shard(catalog['cells'], command[command.index('--shard') + 1]))
            if '--with-stabs' in command:
                wanted_stabs = {n for n, (red, _) in catalog['stabs'].items() if red in wanted_cells}
        if name == 'regression-258':
            catalog_result = waited_run(['bash', RUNNER258, '--catalog'], cwd=ROOT, env=env, text=True)
            catalog_result.check_returncode()
            catalog, _ = json.JSONDecoder().raw_decode(catalog_result.stdout)
            wanted_cells = set(catalog['cells'])
        started, load_before = time.monotonic(), os.getloadavg()
        try:
            p = waited_run(command, cwd=ROOT, env=env, text=True, timeout=3600)
            row = dict(name=name, command=command, expected=expected, rc=p.returncode, stdout=p.stdout, stderr=p.stderr)
        except subprocess.TimeoutExpired as error:
            row = dict(name=name, command=command, expected=expected, rc=124,
                       stdout=(error.stdout or b'').decode(errors='replace'), stderr=(error.stderr or b'').decode(errors='replace'))
        row.update(secs=round(time.monotonic() - started, 3), load_before=load_before, load_after=os.getloadavg())
        return row, wanted_cells, wanted_stabs


def save(rows):
    (HERE / 'evidence.json').write_text(json.dumps(rows, ensure_ascii=False, indent=2) + '\n')
    (HERE / 'evidence.txt').write_text(''.join('\n$ ' + ' '.join(r['command']) + '\n' + r['stdout'] + r['stderr']
                                             + '\nRC=' + str(r['rc']) + ' EXPECTED=' + str(r['expected'])
                                             + (' secs=' + str(r['secs']) + ' load_before=' + str(r['load_before'])
                                                + ' load_after=' + str(r['load_after']) if 'secs' in r else '')
                                             + '\n' for r in rows))


def check_adv259(after=False, previous=False, context=False):
    """Five sequential acceptance doors; append raw evidence, never replace it."""
    if context:
        additions, red_names = effective_context.CASES, effective_context.PRODUCTION_RED
        baseline, name = (441, 134), 'evidence-v2-effective-context.txt'
    elif previous:
        additions, red_names = {**previous_steps.CASES, **effective_context.CASES}, f1f2.PRODUCTION_RED
        baseline, name = (381, 74), 'evidence-v2-previous-steps.txt'
    else:
        additions, red_names = f1f2.CASES, f1f2.PRODUCTION_RED
        baseline, name = (351, 44), 'evidence-v2-f1f2.txt'
    new_cells = {f'{door}/{case}' for door in ('shell', 'lib') for case in additions}
    expected_red = set() if after else {f'{door}/{case}' for door in ('shell', 'lib') for case in red_names}
    old_cells = set(CELLS) - new_cells
    expected_stabs = set(LINKS)
    new_stabs = {stab for stab, (cell, _) in f1f2.LINKS.items() if cell in new_cells}
    if (len(old_cells), len(expected_stabs - new_stabs)) != baseline:
        raise ValueError('ADV259_BASELINE_CATALOG')
    evidence = HERE / name
    commands = [(mode, ['bash', RUNNER, '--' + mode], 0)
                for mode in ('model', 'stabs', 'catalog', 'sintaksis')]
    commands.append(('repo', ['bash', RUNNER, '--repo', '.'], 0 if after else 1))
    failures, rows = [], []
    for mode, command, expected in commands:
        row, _, _ = run_door('adv259-' + mode, command, expected)
        rows.append(row)
        if row['rc'] != expected:
            failures.append(mode + ':rc')
        output = row['stdout']
        if mode in ('model', 'repo'):
            good, red = cell_sets(output)
            wanted_red = expected_red if mode == 'repo' else set()
            counts = Counter(line.split()[1] for line in output.splitlines() if line.startswith('CELL '))
            if (good != set(CELLS) - wanted_red or red != wanted_red
                    or counts != Counter({cell: 1 for cell in CELLS})):
                failures.append(mode + ':cells')
        elif mode == 'stabs':
            caught = Counter(line.split()[1] for line in output.splitlines()
                             if line.startswith('STAB ')
                             and 'NAMED_RED True HONEST_NEIGHBOR True CONTROL True' in line)
            if caught != Counter({name: 1 for name in expected_stabs}) or 'ZHIVYH 0' not in output.splitlines():
                failures.append('stabs:named')
        elif mode == 'catalog':
            catalog, _ = json.JSONDecoder().raw_decode(output)
            if set(catalog['cells']) != set(CELLS) or set(catalog['stabs']) != expected_stabs:
                failures.append('catalog:sets')
        # Raw evidence, including the actual CLI rc and red lines, not a
        # verdict derived by rereading anything from the candidate's disk.
        with evidence.open('a') as stream:
            stream.write('$ ' + ' '.join(row['command']) + '\n' + row['stdout'] + row['stderr']
                         + '\nRC=' + str(row['rc']) + ' EXPECTED=' + str(row['expected']) + '\n')
        print('CHECK', mode, 'RAW_RC', row['rc'], 'EXPECTED', expected, flush=True)
    print('ADV259_COUNTS', 'CELLS', len(CELLS), 'STABS', len(LINKS),
          'OLD_CELLS', len(old_cells), 'NEW_CELLS', len(new_cells))
    print('ADV259_PRODUCTION_RED', json.dumps(sorted(expected_red)))
    print('ADV259_FAILURES', failures)
    return int(bool(failures))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--b4', action='store_true')
    parser.add_argument('--context', action='store_true', help='Arbitration F1 effective-context sequential acceptance')
    parser.add_argument('--adv259', action='store_true', help='Sequential F1/F2 acceptance with raw evidence')
    parser.add_argument('--previous-steps', action='store_true', help='Adv259w F1 sequential acceptance')
    parser.add_argument('--attack-prior', action='store_true', help='Reproduce the Adv259w public-CLI bypass')
    group = parser.add_mutually_exclusive_group()
    group.add_argument('--before-implementation', action='store_true')
    group.add_argument('--after-implementation', action='store_true')
    parser.add_argument('--prepare', action='store_true')
    parser.add_argument('--counts', action='store_true')
    parser.add_argument('--partitions', action='store_true')
    parser.add_argument('--partition-regression', action='store_true')
    parser.add_argument('--door', nargs='+')
    args = parser.parse_args()
    before = args.before_implementation or (args.b4 and not args.after_implementation)
    if args.attack_prior:
        return previous_steps.reproduce(ROOT)
    if args.adv259 or args.previous_steps or args.context:
        return check_adv259(args.after_implementation, args.previous_steps, args.context)
    if args.partitions:
        return check_partitions()
    if args.partition_regression:
        return partition_regression()
    if args.counts:
        check_partitions()
        record_node = next(node.value for node in ast.parse((HERE / 'effective_context.py').read_text()).body
                           if isinstance(node, ast.Assign)
                           and any(isinstance(target, ast.Name) and target.id == 'RECORDS' for target in node.targets))
        context_count = len(record_node.keys)
        count = (sum(len(literal(file, 'CASES')) for file in
                     ('cases.py', 'v2.py', 'carrier_v2.py', 'review_paths.py', 'f1f2.py', 'previous_steps.py'))
                 + context_count) * 2 + 1
        stabs = sum(len(literal(file, 'LINKS')) for file in
                    ('stabs.py', 'v2.py', 'carrier_v2.py', 'review_paths.py')) + 2 * (
                        sum(len(literal(file, 'CASES')) for file in ('f1f2.py', 'previous_steps.py')) + context_count)
        rows = json.loads((HERE / 'evidence.json').read_text())
        latest = {r['name'].removeprefix('fix6:'): r for r in rows}
        measured = [latest[f'model-{i}'] for i in range(1, SHARDS['model'] + 1)]
        output = '\n'.join(r['stdout'] for r in measured)
        green, red = cell_sets(output)
        cells = Counter(line.split()[1] for line in output.splitlines() if line.startswith('CELL '))
        caught = Counter(line.split()[1] for line in output.splitlines()
                         if line.startswith('STAB ') and 'NAMED_RED True HONEST_NEIGHBOR True CONTROL True' in line)
        print('AST_CELLS', count, 'RUN_GREEN', len(green), 'AST_STABS', stabs, 'RUN_CAUGHT', len(caught))
        return int(count != len(CELLS) or cells != Counter({c: 1 for c in CELLS}) or bool(red)
                   or stabs != len(LINKS) or caught != Counter({s: 1 for s in LINKS})
                   or any(r['rc'] != 0 for r in measured))
    commands = [(mode, ['bash', RUNNER, '--' + mode], 0) for mode in ('catalog', 'sintaksis', 'installation', 'model', 'stabs')]
    commands += [('repo-before' if before else 'repo-after', ['bash', RUNNER, '--repo', '.'], 1 if before else 0),
                 ('context', ['python3', '-B', str(HERE / 'context.py')], 0),
                 ('hygiene', ['bash', str(HERE / 'hygiene.sh')], 0),
                 ('spec', ['bash', 'scripts/check_spec_ready.sh', '.', CONTRACT], 0),
                 ('grammar', ['bash', 'scripts/check_provodka.sh', '--grammar', '.', CONTRACT], 0),
                 ('provodka', ['bash', 'scripts/check_provodka.sh', '.', CONTRACT], 0),
                 ('sdacha', ['bash', 'scripts/check_sdacha.sh', '.', CONTRACT, '--run'], 0),
                 ('threat', ['bash', 'scripts/check_threat_model.sh', '.', CONTRACT], 0),
                 ('model-258', ['bash', RUNNER258, '--model'], 0),
                 ('stabs-258', ['bash', RUNNER258, '--stabs'], 0),
                 ('compat-258', ['bash', RUNNER258, '--compat', '--repo', '.'], 0),
                 ('regression-258', ['bash', RUNNER258, '--repo', '.'], 1),
                 ('partitions', ['python3', '-B', SELF, '--partitions'], 0),
                 ('partition-regression', ['python3', '-B', SELF, '--partition-regression'], 0)]
    commands += [('census-regression', ['python3', '-B', str(HERE / 'census_regression.py')], 0),
                 ('precision', ['bash', 'scripts/check_precision_gate.sh', str(ROOT), CONTRACT], 0),
                 ('ceilings', ['bash', 'scripts/check_ceilings.sh', '.'], 0),
                 ('predposylki', ['bash', 'scripts/check_predposylki.sh', '.', CONTRACT], 0),
                 ('trek', ['bash', 'scripts/check_trek_ekrana.sh', '.', CONTRACT], 0),
                 ('pre-critic', ['bash', 'scripts/pre_critic.sh', CONTRACT], 0)]
    commands += shard_commands(before)
    if args.b4:
        check_partitions()
        commands = [r for r in commands if r[0] in ('model', 'stabs', 'repo-before', 'repo-after')]
    if args.prepare:
        commands = [('prepare', ['python3', '-B', str(HERE / 'context.py'), '--capture'], 0)]
    if args.door:
        known = {r[0] for r in commands}
        if set(args.door) - known:
            parser.error('unknown door')
        commands = [r for r in commands if r[0] in args.door]
    failed = []
    for name, command, expected in commands:
        row, wanted_cells, wanted_stabs = run_door(name, command, expected)
        if name.startswith('repo-'):
            green, red = cell_sets(row['stdout'])
            selected = set(CELLS)
            if '--shard' in command:
                selected = set(select_shard(CELLS, command[command.index('--shard') + 1]))
            wanted_red = BEFORE_CELLS & selected if expected == 1 else set()
            row['observed_red'], row['expected_red'] = sorted(red), sorted(wanted_red)
            if red != wanted_red or green != selected - wanted_red:
                failed.append('exact-production-cell-set')
        if name == 'regression-258':
            green, red = cell_sets(row['stdout'])
            wanted_red = {'norms', 'route-five-steps', 'reviewer-real-test'}
            row['observed_red'], row['expected_red'] = sorted(red), sorted(wanted_red)
            if red != wanted_red or green != wanted_cells - wanted_red:
                failed.append('exact-258-production-cell-set')
        if wanted_cells is not None:
            cells = Counter(line.split()[1] for line in row['stdout'].splitlines() if line.startswith('CELL '))
            if cells != Counter({cell: 1 for cell in wanted_cells}):
                failed.append('exact-shard-cell-set')
            if not name.startswith('repo-') and name != 'regression-258' and cell_sets(row['stdout']) != (wanted_cells, set()):
                failed.append('exact-model-cell-set')
            if wanted_stabs is not None:
                caught = Counter(line.split()[1] for line in row['stdout'].splitlines()
                                 if line.startswith('STAB ') and 'NAMED_RED True HONEST_NEIGHBOR True CONTROL True' in line)
                if caught != Counter({stab: 1 for stab in wanted_stabs}):
                    failed.append('exact-shard-stab-set')
        if row['rc'] != expected:
            failed.append(name)
        # Вложенные двери могут дописать evidence: перечитывается лишь журнал, не оракул.
        rows = json.loads((HERE / 'evidence.json').read_text()) if (HERE / 'evidence.json').exists() else []
        rows.append(row)
        save(rows)
        print('$', ' '.join(command), '\n' + row['stdout'] + row['stderr'], 'RC=' + str(row['rc']) + ' EXPECTED=' + str(expected),
              'secs=' + str(row['secs']), 'load_average=' + str(row['load_before']) + ' -> ' + str(row['load_after']), flush=True)
        if failed:
            break
    print('AUTHOR_FAILURES', failed)
    return int(bool(failed))


if __name__ == '__main__':
    sys.exit(main())
