#!/usr/bin/env python3
"""Small form/catalog doors; the behavior stays in workflow_probe."""
import ast
import os
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent


def catalog(cases, stabs, stderr_cases, signal_cases, stderr_stabs, signal_stabs):
    labels = [case[0] for case in cases]
    all_labels = labels + [case[0] for case in stderr_cases] + [case[0] for case in signal_cases]
    dangling = sorted(name for name, (case, _) in stabs.items() if case not in labels)
    cells = len(cases) + len(stderr_cases) + len(signal_cases) + 1
    count = len(stabs) + len(stderr_stabs) + len(signal_stabs)
    print(f'CELLS={cells} STABS={count} DANGLING={dangling}')
    return int(bool(dangling) or len(all_labels) != len(set(all_labels)))


def syntax():
    files = sorted(HERE.glob('*.py'))
    for path in files:
        ast.parse(path.read_text(), filename=str(path))
    shell = HERE / 'red_architecture_process_187.sh'
    subprocess.run(['bash', '-n', str(shell)], check=True)
    checker = os.environ.get('VALIDATE_STD_SHELLCHECK')
    if not checker:
        print('NOT_IMPLEMENTED: VALIDATE_STD_SHELLCHECK required')
        return 2
    result = subprocess.run([checker, str(shell)])
    print(f'SYNTAX_PY={len(files)} SHELLCHECK_RC={result.returncode}')
    return result.returncode
