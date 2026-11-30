#!/usr/bin/env python3
"""Count case literals without importing/executing the reference or its generators."""
import ast
from pathlib import Path

HERE = Path(__file__).resolve().parent


def tree(name):
    return ast.parse((HERE / name).read_text(encoding='utf-8'))


def function(module, name):
    return next(node for node in module.body if isinstance(node, ast.FunctionDef) and node.name == name)


def literal_loop(function):
    return next(node for node in function.body if isinstance(node, ast.For) and isinstance(node.iter, ast.Tuple))


def mutant_names(loop):
    return [ast.literal_eval(row.elts[-1]) for row in loop.iter.elts]


def main():
    probe, regressions, index, calendar = map(tree, ('probe.py', 'regressions.py', 'index_cases.py', 'calendar_cases.py'))
    base_loop = literal_loop(function(probe, 'base_cases'))
    base_names = mutant_names(base_loop)
    base_cells = len(base_names)
    reg = function(regressions, 'regression_cases')
    writers = literal_loop(reg)
    branches = next(node.value for node in regressions.body if isinstance(node, ast.Assign)
                    and any(isinstance(target, ast.Name) and target.id == 'BRANCHES' for target in node.targets))
    nested = next(node for node in writers.body if isinstance(node, ast.For))
    repeated_names = [ast.literal_eval(node.value.elts[-1]) for node in ast.walk(nested) if isinstance(node, ast.Yield)]
    direct_names = [ast.literal_eval(node.value.value.elts[-1]) for node in reg.body
                    if isinstance(node, ast.Expr) and isinstance(node.value, ast.Yield)]
    reg_names = repeated_names * (len(writers.iter.elts) * len(branches.elts)) + direct_names
    idx = function(index, 'index_cases')
    brief = literal_loop(idx)
    brief_names = mutant_names(brief)
    states = next(node.value for node in index.body if isinstance(node, ast.Assign)
                  and any(isinstance(target, ast.Name) and target.id == 'INDEX_STATES' for target in node.targets))
    state_names = ['reject_explicit_zero' if ast.literal_eval(key) == 'header-only'
                   else 'accept_' + ast.literal_eval(key) for key in states.keys]
    writers = [node for node in idx.body if isinstance(node, ast.For)][1]
    direct_names = [ast.literal_eval(node.value.value.elts[-1]) for node in idx.body
                    if isinstance(node, ast.Expr) and isinstance(node.value, ast.Yield)]
    index_names = brief_names + state_names * len(writers.iter.elts) + direct_names
    cal_names = mutant_names(literal_loop(function(calendar, 'calendar_cases')))
    all_names = base_names + reg_names + index_names + cal_names
    bound = [name for name in all_names if name is not None]
    if not all_names or not bound:
        raise RuntimeError('empty census')
    print(f'AST_CENSUS BASE_CELLS={base_cells} B1_CELLS={len(reg_names)} '
          f'INDEX_CELLS={len(index_names)} CALENDAR_CELLS={len(cal_names)} '
          f'MODEL_CELLS={len(all_names)} STAB_BINDINGS={len(bound)} UNIQUE_STABS={len(set(bound))}')
    print('STABS=' + ','.join(sorted(set(bound))))


if __name__ == '__main__':
    main()
