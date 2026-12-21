#!/usr/bin/env python3
"""Публичные done CLI; независимые ожидания rc/эффекта находятся в памяти до субъекта."""
import argparse
import ast
import hashlib
import json
import os
from pathlib import Path
import sys
import atexit
from contextlib import ExitStack
import trusted
import f1f2
import previous_steps
import effective_context
import cli_environment

# Локальные модули загружаются до добавления пути семьи 258 в world.
from cases import CELLS, CASES, BEFORE_CELLS, NEIGHBORS
from stabs import LINKS, regex_object_mutant
import world
from adapter import reference, select_shard, run_workers, waited_run

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BASE = '884dc49f00527c15e74b4eddf28ef9f6485a4ffa'
INSTALLATION_STACK = ExitStack()
INSTALLATIONS = {}
atexit.register(INSTALLATION_STACK.close)


def call(command, **kw):
    return waited_run(list(map(str, command)), **kw)


def snapshot(root):
    result = {}
    for path in root.rglob('*'):
        rel = path.relative_to(root).as_posix()
        if rel.startswith('.git/objects/') or rel.startswith('.git/refs/tags/'):
            continue
        if path.is_symlink():
            result[rel] = ('link', os.readlink(path))
        elif path.is_file():
            result[rel] = ('file', hashlib.sha256(path.read_bytes()).hexdigest())
    return result


def full_guard(repo):
    # Статика доказывает ровно неизменность полного пути, не смысл исторического done.
    expected = call(['git', '-C', ROOT, 'show', BASE + ':scripts/done_contract.sh'])
    if expected.returncode:
        raise RuntimeError('NOT_IMPLEMENTED: historical BASE')
    actual = ((repo or ROOT) / 'scripts/done_contract.sh').read_bytes()
    ok = expected.stdout == actual
    return ok, '' if ok else 'FULL_PATH_CHANGED', {'rc': int(not ok), 'stdout': '', 'stderr': ''}


def evaluate(cell, repo=None, mutation=''):
    if mutation == 'regex-object-count':
        with regex_object_mutant(ROOT) as installation:
            return evaluate(cell, repo=installation)
    if cell == 'full-path-unchanged':
        return full_guard(repo)
    case = cell.split('/')[1]
    if case in cli_environment.CASES:
        target = repo
        if target is None:
            key = ('cli259', bool(mutation))
            if key not in INSTALLATIONS:
                INSTALLATIONS[key] = INSTALLATION_STACK.enter_context(
                    cli_environment.installation(ROOT, mutation=mutation))
            target = INSTALLATIONS[key]
        return cli_environment.evaluate(cell, target, snapshot, mutation)
    if case in effective_context.CASES or mutation.startswith('context259-'):
        operation, variant = effective_context.shape(mutation, case)
        key = ('context259', repo or ROOT, repo is None, operation, variant)
        if key not in INSTALLATIONS:
            INSTALLATIONS[key] = INSTALLATION_STACK.enter_context(
                effective_context.installation(repo or ROOT, reference=repo is None,
                                               operation=operation, variant=variant))
        with world.world(case) as w:
            effective_context.arm(w, INSTALLATIONS[key], case)
            return evaluate_world(cell, w, INSTALLATIONS[key], '')
    if cell.split('/')[1] in f1f2.CASES:
        # Production retains its real manifest. Only the explicit model/stab
        # route adds the reference corrections in a separate installation.
        key = ('adv259', repo or ROOT, repo is None, mutation)
        if key not in INSTALLATIONS:
            INSTALLATIONS[key] = INSTALLATION_STACK.enter_context(
                f1f2.installation(repo or ROOT, reference=repo is None, mutation=mutation))
        with world.world(cell.split('/')[1]) as w:
            return evaluate_world(cell, w, INSTALLATIONS[key], '')
    if repo is not None and cell.split('/')[1].startswith('lane-'):
        variant = 'unreadable' if cell.endswith('/lane-unreadable-trust') else 'normal'
        key = (repo, variant)
        if key not in INSTALLATIONS:
            INSTALLATIONS[key] = INSTALLATION_STACK.enter_context(trusted.installation(repo, variant))
        repo = INSTALLATIONS[key]
    with world.world(cell.split('/')[1]) as w:
        return evaluate_world(cell, w, repo, mutation)


def evaluate_world(cell, w, repo, mutation):
    door, case = cell.split('/')
    root, env = w['root'], w['env']
    expected, reason = CELLS[cell]
    if door == 'shell' and case in ('ordinary', 'risky'):
        reason = ''  # Полная дверь отказывает отсутствующему frozen; classify не выдаётся за fast.
    before = snapshot(root)
    refs = world.prior.git(root, 'show-ref')
    head = w['head']
    tag = world.TAG
    # Замкнутый алфавит, а не поиск известных секретов в произвольном stdout.
    prefixes = ('', 'done: ', 'NOT_IMPLEMENTED: done: ')
    reasons = ['FAST_TRACK_REVIEW'] + ['FAST_TRACK_REVIEW ' + r for r in reference.REASONS]
    reasons += ['NOT_DETERMINED: ' + p for p in ('git', 'verdict', 'verdicts', 'reviews', 'refs.head', 'diff', 'runner')]
    reasons += ['FAST_TRACK_PR', 'FAST_TRACK_CI', 'FAST_TRACK_TEST_DIFF', 'FAST_TRACK_TEST_CI', 'FAST_TRACK_NOT_FAST']
    reasons += ['FAST_TRACK_SCOPE PROTECTED_PATH: "secure/auth.js"']
    reasons += ['NOT_DETERMINED: ' + json.dumps(world.VERDICT)]
    allowed = {p + r + '\n' for p in prefixes for r in reasons} | {'v1\n'}
    if mutation:
        env['FAST258_MUTATION'] = mutation
    env['FAST259_DOOR'] = door
    if repo is None:
        command = ['python3', '-B', HERE / 'model.py', 'done', '--repo', root, '--card', world.CARD, '--reason', 'fixture closure']
    elif door == 'lib':
        command = ['python3', '-B', repo / 'scripts/lib_fast_track.py', 'done', '--repo', root,
                   '--card', world.CARD, '--reason', 'fixture closure']
    else:
        command = ['bash', repo / 'scripts/done_contract.sh', world.CARD, 'fixture closure', root]
    p = call(command, cwd=root, env=env)
    output = (p.stdout + p.stderr).decode(errors='replace')
    failures = []
    if p.returncode != expected:
        failures.append('RC')
    if reason and not any(line in (reason, 'done: ' + reason, 'NOT_IMPLEMENTED: done: ' + reason)
                          or line.startswith(tuple(x + reason + ' ' for x in prefixes))
                          or (reason == 'NOT_DETERMINED' and 'NOT_DETERMINED: ' in line)
                          for line in output.splitlines()):
        failures.append('REASON')
    if case not in ('ordinary', 'risky') and output not in allowed:
        failures.append('OUTPUT')
    if any(token in output for token in ('Traceback', 'SyntaxError', 'command not found')):
        failures.append('TOOL_FAILURE')
    order = None
    if 'order' in w:
        order = effective_context.order_observed(*w['order'])
        if not order:
            failures.append('INSTALLATION_ORDER')
    if snapshot(root) != before:
        failures.append('SIDE_EFFECT')
    tag_result = call(['git', '-C', root, 'rev-parse', '--verify', 'refs/tags/' + tag])
    if expected == 0:
        if (tag_result.returncode or world.prior.git(root, 'cat-file', '-t', 'refs/tags/' + tag) != 'tag'
                or world.prior.git(root, 'rev-parse', tag + '^{commit}') != head):
            failures.append('TAG_EFFECT')
        after_refs = world.prior.git(root, 'show-ref')
        if set(after_refs.splitlines()) != set(refs.splitlines()) | {tag_result.stdout.decode().strip() + ' refs/tags/' + tag}:
            failures.append('REFS_CHANGED')
    elif tag_result.returncode == 0:
        failures.append('TAG_BEFORE_DENIAL')
    elif world.prior.git(root, 'show-ref') != refs:
        failures.append('REFS_CHANGED')
    return not failures, ','.join(failures), {'rc': p.returncode, 'stdout': p.stdout.decode(errors='replace'), 'stderr': p.stderr.decode(errors='replace'),
                                            'presentation': w.get('presentation'), 'installation_order': order}


def syntax():
    for directory in (HERE, HERE.parent / 'fast_track_258'):
        for path in directory.glob('*.py'):
            ast.parse(path.read_text(), filename=str(path))
    for path in sorted(HERE.glob('*.sh')):
        p = call(['bash', ROOT / 'scripts/validate_std.sh', 'bash', path])
        sys.stdout.buffer.write(p.stdout)
        sys.stderr.buffer.write(p.stderr)
        if p.returncode:
            return p.returncode
    return 0


def run_stabs(selected, controls):
    def honest(cell):
        if cell not in controls:
            controls[cell] = evaluate(cell)[0]
        return controls[cell]
    live = 0
    for name in selected:
        red, neighbor = LINKS[name]
        control = honest(red)
        honest_neighbor = honest(neighbor)
        caught, why, result = evaluate(red, mutation=name)
        mutated_neighbor = evaluate(neighbor, mutation=name)[0]
        named = (not caught and 'TOOL_FAILURE' not in why and result is not None
                 and (result['rc'] != CELLS[red][0] or 'SIDE_EFFECT' in why
                      or (name.startswith('context259-') and 'INSTALLATION_ORDER' in why
                          and result.get('installation_order') is False)))
        ok = control and honest_neighbor and mutated_neighbor and named
        print('STAB', name, 'NAMED_RED', named, 'HONEST_NEIGHBOR', honest_neighbor and mutated_neighbor,
              'CONTROL', control, 'REASON', why, flush=True)
        live += not ok
    print('ZHIVYH', live)
    return int(bool(live))


def main():
    parser = argparse.ArgumentParser()
    modes = parser.add_mutually_exclusive_group(required=True)
    for mode in ('model', 'stabs', 'catalog', 'sintaksis', 'installation'):
        modes.add_argument('--' + mode, action='store_true')
    modes.add_argument('--repo', type=Path)
    parser.add_argument('--case', choices=CELLS)
    parser.add_argument('--shard', help='Детерминированная часть i/n каталога')
    parser.add_argument('--with-stabs', action='store_true', help='Модель и адресные мутации с общими честными контролями')
    parser.add_argument('--jobs', type=int, choices=(1, 2), default=1)
    args = parser.parse_args()
    if args.shard and (args.case or not (args.model or args.repo)):
        parser.error('--shard требует --model или --repo без --case')
    if args.with_stabs and (not args.model or args.case):
        parser.error('--with-stabs требует --model без --case')
    if args.jobs == 2:
        if not args.shard:
            parser.error('--jobs 2 требует --shard')
        return run_workers(Path(__file__).resolve(), sys.argv[1:])
    if args.catalog:
        if not (set(previous_steps.CASES) == set(previous_steps.BODIES) == set(previous_steps.CHANNELS)):
            raise RuntimeError('ADV259W_CATALOG: case/body/branch mismatch')
        import effective_context_reference
        if ({row[2] for row in effective_context.RECORDS.values()}
                - effective_context_reference.OPERATIONS - effective_context.INSTALLATION_OPS):
            raise RuntimeError('CONTEXT259_CATALOG: operation without a reference branch')
        print(json.dumps({'cells': CELLS, 'stabs': LINKS, 'before_red': sorted(BEFORE_CELLS),
                          'honest_neighbors': NEIGHBORS,
                          'adv259_reference_object': f1f2.REFERENCE_OBJECT,
                          'adv259w_previous_branches': previous_steps.CHANNELS,
                          'effective_context_operations': {name: row[2] for name, row in effective_context.RECORDS.items()},
                          'cli259_production_red': sorted(cli_environment.PRODUCTION_RED),
                          'cli259_commands': cli_environment.COMMANDS,
                          'context259_production_red': sorted(f'{door}/{name}' for door in ('shell', 'lib')
                                                              for name in effective_context.PRODUCTION_RED),
                          'adv259_production_red': sorted(f'{door}/{name}' for door in ('shell', 'lib')
                                                         for name in f1f2.PRODUCTION_RED)}, ensure_ascii=False, indent=2))
        print('CELLS', len(CELLS), 'STABS', len(LINKS))
        return int(not CELLS or not LINKS)
    if args.sintaksis:
        return syntax()
    if args.installation:
        p = call(['git', '-C', ROOT, 'cat-file', '-e', BASE + '^{commit}'])
        print('HISTORICAL_BASE', BASE, 'RC', p.returncode)
        return 2 if p.returncode else 0
    if args.stabs:
        return run_stabs([name for name, (cell, _) in LINKS.items()
                          if not args.case or cell == args.case], {})
    failures = 0
    controls = {}
    selected = [args.case] if args.case else select_shard(CELLS, args.shard)
    for cell in selected:
        ok, why, result = evaluate(cell, args.repo.resolve() if args.repo else None)
        if cell in NEIGHBORS:
            neighbor = NEIGHBORS[cell]
            if neighbor not in controls:
                controls[neighbor] = evaluate(neighbor, args.repo.resolve() if args.repo else None)[0]
            print('HONEST_NEIGHBOR', cell, neighbor, controls[neighbor], flush=True)
            if not controls[neighbor]:
                ok, why = False, why + ',HONEST_NEIGHBOR'
        controls[cell] = ok
        if result.get('presentation'):
            print('PRESENTATION', cell, json.dumps(result['presentation'], sort_keys=True), flush=True)
        print('CELL', cell, 'GREEN' if ok else 'RED', why, 'SUBJECT_RC', result['rc'], flush=True)
        if not ok:
            print(result['stdout'] + result['stderr'])
        failures += not ok
    print('CELLS', len(selected), 'FAILURES', failures)
    stabs_failed = run_stabs([name for name, (red, _) in LINKS.items() if red in selected], controls) if args.with_stabs else 0
    return int(bool(failures or stabs_failed))


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (RuntimeError, OSError, ValueError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        sys.exit(2)
