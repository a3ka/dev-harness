#!/usr/bin/env python3
"""Addressed acceptance for Rev259a Б-1/Б-2; raw evidence, no production edits."""
import argparse
import ast
from collections import Counter
from contextlib import redirect_stdout, redirect_stderr
import json
import os
from pathlib import Path
import sys
import time

import cli_environment as cli
import probe
import f1f2
from adapter import temporary_directory, waited_run

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
EVIDENCE = HERE / 'evidence-v2-reviewer-regression.txt'
RESULTS = HERE / 'reviewer-regression-results.json'
ENV_CASES = ('ctx-env-workflow', 'ctx-env-job', 'ctx-env-state', 'ctx-env-unrelated',
             'f1-env-workflow', 'f1-env-job', 'ctx-env-empty')


def record(label, result):
    with EVIDENCE.open('a') as stream:
        stream.write('\nCOMMAND ' + label + '\n' + result.stdout + result.stderr
                     + '\nRAW_RC ' + str(result.returncode) + '\n')
    print(label, 'RAW_RC', result.returncode, flush=True)


def same_environment_guard(source, weak):
    """Remove only the proven subset duplicate from the pinned reviewer OBJECT.

    Compare the parsed loop bodies, not function spelling. A changed historical
    shape is NOT_IMPLEMENTED rather than an accidental broad predicate waiver.
    """
    tree = ast.parse(source)
    functions = [node for node in tree.body if isinstance(node, ast.FunctionDef)]
    guard = next(node for node in functions if node.name == 'qualified_environment')
    duplicate = functions[functions.index(guard) + 1]
    primary_loop = next(node for node in guard.body if isinstance(node, ast.For))
    subset_loop = next(node for node in duplicate.body if isinstance(node, ast.For))
    if (ast.unparse(primary_loop.iter) != '(workflow, job, step)'
            or ast.unparse(subset_loop.iter) != '(workflow, job)'
            or ast.dump(ast.Module(body=primary_loop.body, type_ignores=[]))
            != ast.dump(ast.Module(body=subset_loop.body, type_ignores=[]))):
        raise RuntimeError('NOT_IMPLEMENTED: env duplicate shape')
    caller = next(node for node in functions if node.name == 'qualified_effective_context')
    calls = [node for node in caller.body if isinstance(node, ast.If)
             and isinstance(node.test, ast.UnaryOp) and isinstance(node.test.op, ast.Not)
             and isinstance(node.test.operand, ast.Call)
             and isinstance(node.test.operand.func, ast.Name)
             and node.test.operand.func.id == duplicate.name]
    if len(calls) != 1:
        raise RuntimeError('NOT_IMPLEMENTED: env duplicate call')
    lines = source.splitlines(keepends=True)
    edits = [(duplicate.lineno - 1, duplicate.end_lineno, []),
             (calls[0].lineno - 1, calls[0].end_lineno, [])]
    if weak:
        edits.append((primary_loop.lineno - 1, primary_loop.lineno,
                      ['    for source in (step,):\n']))
    for first, last, replacement in sorted(edits, reverse=True):
        lines[first:last] = replacement
    return ''.join(lines)


def env_checks():
    results = []
    for weak in (False, True):
        def patch(target):
            path = target / 'scripts/lib_fast_track.py'
            p = waited_run(['git', '-C', str(ROOT), 'show', cli.OBJECT + ':scripts/lib_fast_track.py'])
            if p.returncode:
                raise RuntimeError('NOT_IMPLEMENTED: env historical snapshot')
            path.write_text(same_environment_guard(p.stdout.decode(), weak))
        with f1f2.installation(ROOT, patch=patch) as installation:
            for door in ('shell', 'lib'):
                for case in ENV_CASES:
                    cell = door + '/' + case
                    ok, reason, result = probe.evaluate(cell, repo=installation)
                    expected_ok = not weak or case == 'ctx-env-empty'
                    row = dict(cell=cell, weak=weak, green=ok, reason=reason, subject=result)
                    results.append(row)
                    print('ENV', json.dumps(row, ensure_ascii=False), flush=True)
                    if ok != expected_ok or (weak and case != 'ctx-env-empty' and 'RC' not in reason):
                        raise RuntimeError('ENV_MUTATION: ' + cell)
    return results


def cli_checks():
    results = []
    for mode in ('reference', 'production', 'v1'):
        with cli.installation(ROOT, mutation='installation-before-try' if mode == 'production' else '',
                              v1=mode == 'v1') as target:
            for door in ('shell', 'lib'):
                for case in cli.CASES:
                    cell = door + '/' + case
                    ok, reason, result = cli.evaluate(cell, target, probe.snapshot)
                    expected_ok = mode != 'production' or case.startswith('cli-git-')
                    row = dict(mode=mode, cell=cell, green=ok, reason=reason, subject=result)
                    results.append(row)
                    print('CLI', json.dumps(row, ensure_ascii=False), flush=True)
                    if ok != expected_ok:
                        raise RuntimeError('CLI_REGRESSION: ' + mode + ' ' + cell)
    for stab, (red, _) in cli.LINKS.items():
        rc = probe.run_stabs([stab], {})
        if rc:
            raise RuntimeError('CLI_STAB: ' + red)
    return results


def full_checks(after=False):
    rows = {}
    for mode in ('model', 'stabs', 'catalog', 'sintaksis', 'repo', 'context'):
        with temporary_directory('review259-door-') as scratch:
            home = scratch / 'home'
            home.mkdir()
            env = dict(os.environ, HOME=str(home), TMPDIR=str(scratch), PYTHONDONTWRITEBYTECODE='1')
            command = (['bash', str(HERE / 'check_context.sh')] if mode == 'context' else
                       [sys.executable, '-B', str(HERE / 'probe.py')])
            if mode != 'context':
                command += ['--repo', str(ROOT)] if mode == 'repo' else ['--' + mode]
            started = time.monotonic()
            p = waited_run(command, cwd=ROOT, env=env, text=True)
            record(' '.join(command), p)
            rows[mode] = dict(raw_rc=p.returncode, seconds=time.monotonic() - started)
            expected_rc = 1 if mode == 'repo' and not after else 0
            if p.returncode != expected_rc:
                raise RuntimeError('FULL_CHECK: ' + mode)
            if mode in ('model', 'repo'):
                cells = [line.split() for line in p.stdout.splitlines() if line.startswith('CELL ')]
                reds = {row[1] for row in cells if row[2] == 'RED'}
                if (Counter(row[1] for row in cells) != Counter({cell: 1 for cell in probe.CELLS})
                        or reds != (cli.PRODUCTION_RED if mode == 'repo' and not after else set())
                        or 'HONEST_NEIGHBOR False' in p.stdout):
                    raise RuntimeError('FULL_CELL_SET: ' + mode)
                rows[mode]['red_cells'] = sorted(reds)
            if mode == 'stabs':
                caught = [line.split()[1] for line in p.stdout.splitlines()
                          if line.startswith('STAB ') and 'NAMED_RED True HONEST_NEIGHBOR True CONTROL True' in line]
                if Counter(caught) != Counter({name: 1 for name in probe.LINKS}):
                    raise RuntimeError('FULL_STAB_SET')
            RESULTS.write_text(json.dumps(rows, indent=2) + '\n')
    return rows


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--cli', action='store_true')
    parser.add_argument('--env', action='store_true')
    parser.add_argument('--full', action='store_true')
    parser.add_argument('--after-implementation', action='store_true')
    args = parser.parse_args()
    for selected, label, check in ((args.cli, 'cli', cli_checks), (args.env, 'env', env_checks)):
        if selected:
            with EVIDENCE.open('a') as stream, redirect_stdout(stream), redirect_stderr(stream):
                print('COMMAND reviewer_regression.py --' + label, flush=True)
                check()
                print('RAW_RC 0', flush=True)
            print(label, 'RAW_RC', 0, flush=True)
    if args.full:
        full_checks(args.after_implementation)
    return 0


if __name__ == '__main__':
    sys.exit(main())
