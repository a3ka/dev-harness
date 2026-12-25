#!/usr/bin/env python3
"""274: literal observable oracle, real done CLI and Git, no candidate-disk expectations."""
import argparse
import ast
from contextlib import ExitStack
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

import catalog
import worlds
from adapter import waited_run

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
DOORS = ('shell', 'lib')


def snapshot(root):
    result = {}
    for path in root.rglob('*'):
        rel = path.relative_to(root).as_posix()
        if rel.startswith(('.git/objects/', '.git/refs/tags/')):
            continue
        if path.is_symlink():
            result[rel] = ('link', os.readlink(path))
        elif path.is_file():
            result[rel] = ('file', hashlib.sha256(path.read_bytes()).hexdigest())
    return result


def invoke(target, w, door):
    root, g = w['root'], worlds.g
    before, refs = snapshot(root), set(g(root, 'show-ref').splitlines())
    if door == 'shell':
        cmd = ['bash', target / 'scripts/done_contract.sh', worlds.world.CARD, 'fixture closure', root]
    else:
        cmd = ['python3', '-B', target / 'scripts/lib_fast_track.py', 'done', '--repo', root,
               '--card', worlds.world.CARD, '--reason', 'fixture closure']
    p = waited_run(list(map(str, cmd)), cwd=root, env=w['env'])
    after = set(g(root, 'show-ref').splitlines())
    tag = 'refs/tags/' + worlds.world.TAG
    found = waited_run(['git', '-C', str(root), 'rev-parse', '--verify', '--quiet', tag])
    effect = {'files_unchanged': snapshot(root) == before, 'tag_exists': found.returncode == 0}
    if effect['tag_exists']:
        oid = found.stdout.decode().strip()
        effect['tag_correct'] = (g(root, 'cat-file', '-t', tag) == 'tag'
                                 and g(root, 'rev-parse', tag + '^{commit}') == w['head'])
        effect['refs_correct'] = after == refs | {oid + ' ' + tag}
        g(root, 'update-ref', '-d', tag)
    else:
        effect['tag_correct'] = False
        effect['refs_correct'] = after == refs
    return {'rc': p.returncode, 'stdout': p.stdout.decode(errors='replace'),
            'stderr': p.stderr.decode(errors='replace'), 'effect': effect}


def evaluate(target, door, case, parity=None):
    # All expected facts are captured BEFORE invoking either subject.
    rc, reason, notice = catalog.CASES[case]
    with worlds.candidate(case) as w:
        worlds.table(target, w, case)
        transfer = ('done: OBJECT reviewer %s перенесён %s → %s решением владельца %s\n'
                    % (w['verdict'], w['obj'], w['head'], w['decision'])) if notice else ''
        if door == 'shell':
            stdout = transfer + 'v1\n' if rc == 0 else ''
            stderr = '' if rc == 0 else 'done: ' + transfer + reason + '\n'
        else:
            stdout = 'v1\n' if rc == 0 else ''
            stderr = transfer + (reason + '\n' if reason else '')
        expected = {'rc': rc, 'stdout': stdout, 'stderr': stderr,
                    'effect': {'files_unchanged': True, 'tag_exists': rc == 0,
                               'tag_correct': rc == 0, 'refs_correct': True}}
        result = invoke(target, w, door)
        failures = [key for key in expected if result[key] != expected[key]]
        extra = {}
        if parity is not None and case.startswith('r1397-'):
            worlds.table(parity, w, case)
            control = invoke(parity, w, door)
            extra = {'hotfix_byte_equivalent': result == control,
                     'mapping': w['mapping'], 'real_conflict': w.get('conflict', False)}
            if result != control or not extra['real_conflict']:
                failures.append('HOTFIX_PARITY')
        return {'cell': door + '/' + case, 'expected': expected, 'observed': result,
                'failures': failures, **extra}


def catalog_check():
    # A separate AST measure checks literals, not a second invocation of len(CASES).
    tree = ast.parse((HERE / 'catalog.py').read_text())
    literals = {node.targets[0].id: node.value for node in tree.body
                if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name)}
    cases = ast.literal_eval(literals['CASES'])
    links = ast.literal_eval(literals['LINKS'])
    if cases != catalog.CASES or links != catalog.LINKS or not cases or not links:
        raise RuntimeError('NOT_IMPLEMENTED: EMPTY_OR_DRIFTED_CATALOG')
    for bads, neighbor in links.values():
        if not bads or any(bad not in cases or bad == neighbor for bad in bads) or neighbor not in cases:
            raise RuntimeError('NOT_IMPLEMENTED: STAB_LINK')
    print(json.dumps({'cells': len(cases) * len(DOORS), 'stabs': len(links),
                      'before_red': sorted(catalog.BEFORE_RED), 'links': links}, ensure_ascii=False))
    return 0


def syntax():
    paths = sorted(HERE.glob('*.py'))
    if not paths:
        raise RuntimeError('NOT_IMPLEMENTED: empty syntax census')
    for path in paths:
        compile(path.read_text(), str(path), 'exec')
    result = waited_run(['bash', str(ROOT / 'scripts/validate_std.sh'), 'bash',
                         str(HERE / 'red_fast_object_transfer_274.sh')])
    sys.stdout.buffer.write(result.stdout)
    sys.stderr.buffer.write(result.stderr)
    print('PYTHON_COMPILED', len(paths))
    return result.returncode


def stabs():
    live = []
    controls = {}
    with worlds.installation(ROOT, model=True) as honest:
        for bads, neighbor in catalog.LINKS.values():
            for door in DOORS:
                for case in (*bads, neighbor):
                    cell = door + '/' + case
                    if cell not in controls:
                        controls[cell] = not evaluate(honest, door, case)['failures']
    for mutation, (bads, neighbor) in catalog.LINKS.items():
        named, neighbors = [], []
        with worlds.installation(ROOT, model=True, mutation=mutation) as target:
            for door in DOORS:
                for case in bads:
                    result = evaluate(target, door, case)
                    named.append(bool(result['failures']))
                    print('NAMED_RED', mutation, result['cell'], bool(result['failures']))
                result = evaluate(target, door, neighbor)
                neighbors.append(not result['failures'])
        control = all(controls[door + '/' + case] for door in DOORS for case in (*bads, neighbor))
        caught = control and all(named) and all(neighbors)
        print('STAB', mutation, 'CONTROL', control, 'NAMED_RED', all(named),
              'HONEST_NEIGHBOR', all(neighbors))
        if not caught:
            live.append(mutation)
    print('ZHIVYH', len(live), json.dumps(live))
    return int(bool(live))


def forward():
    checks = []
    with worlds.installation(ROOT, model=True) as target:
        for door in DOORS:
            with worlds.candidate('matched') as w:
                worlds.table(target, w, 'matched')
                before = invoke(target, w, door)
                root, g = w['root'], worlds.g
                future = g(root, '-c', 'user.name=Fixture', '-c', 'user.email=fixture@local',
                           'commit-tree', g(root, 'rev-parse', w['head'] + '^{tree}'),
                           '-p', w['head'], '-m', 'future version outside snapshot')
                for tag in ('frozen/contracts/777/99', 'frozen/contracts/999/99'):
                    g(root, 'tag', tag, future)
                after = invoke(target, w, door)
                notice = ('done: OBJECT reviewer %s перенесён %s → %s решением владельца R-1397\n'
                          % (w['verdict'], w['obj'], w['head']))
                expected = {'rc': 0, 'stdout': notice + 'v1\n' if door == 'shell' else 'v1\n',
                            'stderr': '' if door == 'shell' else notice,
                            'effect': {'files_unchanged': True, 'tag_exists': True,
                                       'tag_correct': True, 'refs_correct': True}}
                good = before == expected and after == expected
                checks.append(good)
                print('FORWARD', door, good, 'H', w['head'], 'FUTURE', future)
    return int(not checks or not all(checks))


def main():
    parser = argparse.ArgumentParser()
    modes = parser.add_mutually_exclusive_group(required=True)
    for mode in ('model', 'stabs', 'catalog', 'sintaksis', 'forward'):
        modes.add_argument('--' + mode, action='store_true')
    modes.add_argument('--repo', type=Path)
    parser.add_argument('--case', choices=list(catalog.CASES))
    parser.add_argument('--before-implementation', action='store_true')
    parser.add_argument('--stage-check', action='store_true')
    args = parser.parse_args()
    if args.catalog:
        return catalog_check()
    if args.sintaksis:
        return syntax()
    if args.stabs:
        return stabs()
    if args.forward:
        return forward()
    selected = [args.case] if args.case else list(catalog.CASES)
    failures = []
    with ExitStack() as stack:
        target = stack.enter_context(worlds.installation(args.repo.resolve() if args.repo else ROOT,
                                                        model=args.model))
        parity = stack.enter_context(worlds.installation(ROOT, model=True))
        for door in DOORS:
            for case in selected:
                result = evaluate(target, door, case, parity)
                bad = bool(result['failures'])
                print('RED' if bad else 'GREEN', json.dumps(result, ensure_ascii=False))
                if bad:
                    failures.append(result['cell'])
    print('CELLS', len(selected) * len(DOORS), 'FAILURES', len(failures))
    if args.before_implementation:
        expected = catalog.BEFORE_RED & {door + '/' + case for door in DOORS for case in selected}
        return int(not failures or set(failures) != expected)
    if args.stage_check:
        return int(bool(failures) and set(failures) != catalog.BEFORE_RED)
    return int(bool(failures))


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        sys.exit(2)
