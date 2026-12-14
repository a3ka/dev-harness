#!/usr/bin/env python3
"""Последовательные реальные двери автора с сохранением сырых rc/stdout/stderr."""
import argparse
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import ast

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CONTRACT = 'contracts/256-door-187a-approval-trust.md'
RUNNER = 'fixtures/workshop_project/approval_trust_256/red_approval_trust_256.sh'


def overlap235():
    # То же правило chk235.py без его адреса чужого main; читается наш кандидат.
    source = ROOT / 'fixtures/workshop_project/zakryt_spawn_235/context.py'
    spec = importlib.util.spec_from_file_location('context235', source)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    text = (ROOT / CONTRACT).read_text()
    missing = []
    for role, path, _ in module.zone_rows(text):
        if role in module.JUDGES:
            continue
        if any(module.overlaps(path, other) for owner, paths in module.ZONES.items()
               if owner not in module.JUDGES for other in paths):
            if not any(line.startswith(f'ПЕРЕСЕЧЕНИЕ {role}: {path} — 235 ') for line in text.splitlines()):
                missing.append((role, path))
    print('CHK235', 'MISSING' if missing else 'OK', missing)
    return int(bool(missing))


def counts():
    # Независимая мера: AST объявления, не повтор --catalog.
    data = {}
    for file, name in (('probe.py', 'CELLS'), ('build.py', 'LINKS')):
        tree = ast.parse((HERE / file).read_text())
        node = next(n.value for n in tree.body if isinstance(n, ast.Assign)
                    and any(isinstance(t, ast.Name) and t.id == name for t in n.targets))
        data[name] = ast.literal_eval(node)
    evidence = json.loads((HERE / 'evidence.json').read_text())
    model = next(row for row in evidence if row['name'] == 'model')
    stabs = next(row for row in evidence if row['name'] == 'stabs')
    green = {line.split()[1] for line in model['stdout'].splitlines()
             if line.startswith('CELL ') and ' GREEN ' in line}
    caught = {line.split()[1] for line in stabs['stdout'].splitlines()
              if line.startswith('STAB ') and 'NAMED_RED True HONEST_NEIGHBOR True' in line}
    print('AST_CELLS', len(data['CELLS']), 'RUN_GREEN', len(green),
          'AST_STABS', len(data['LINKS']), 'RUN_CAUGHT', len(caught))
    return int(green != set(data['CELLS']) or caught != set(data['LINKS']))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--check-235', action='store_true')
    parser.add_argument('--counts', action='store_true')
    parser.add_argument('--pinned', type=Path)
    parser.add_argument('--independent', action='store_true',
                        help='Regenerate only production-independent evidence before its repair')
    args = parser.parse_args()
    if args.check_235:
        return overlap235()
    if args.counts:
        return counts()
    with tempfile.TemporaryDirectory(prefix='author-256-') as scratch:
        home = Path(scratch) / 'home'
        home.mkdir()
        env = {'PATH': os.environ['PATH'], 'HOME': str(home),
               'TMPDIR': os.environ.get('TMPDIR') or '/tmp/dev-harness-verify/arch256/t',
               'LANG': 'C.UTF-8', 'PYTHONDONTWRITEBYTECODE': '1',
               'VALIDATE_STD_SHELLCHECK': os.environ['VALIDATE_STD_SHELLCHECK'],
               'SDACHA_TIMEOUT_SEK': '1800', 'SDACHA_BUDZHET_SEK': '2700'}
        commands = [('context', ['python3', '-B', str(HERE / 'context.py')], 0),
                    *[(mode, ['bash', RUNNER, '--' + mode], 0)
                      for mode in ('catalog', 'sintaksis', 'model', 'stabs')],
                    ('production-after-implementation', ['bash', RUNNER, '--repo', '.'], 0),
                    ('spec', ['bash', 'scripts/check_spec_ready.sh', '.', CONTRACT], 0),
                    ('grammar', ['bash', 'scripts/check_provodka.sh', '--grammar', '.', CONTRACT], 0),
                    ('threat', ['bash', 'scripts/check_threat_model.sh', '.', CONTRACT], 0),
                    ('precision', ['bash', 'scripts/check_precision_gate.sh', '.', CONTRACT], 0),
                    ('provodka-done', ['bash', 'scripts/check_provodka.sh', '.', CONTRACT], 0),
                    ('ceilings', ['bash', 'scripts/check_ceilings.sh', '.'], 0),
                    ('chk235-local', ['python3', '-B', str(HERE / 'verify.py'), '--check-235'], 0)]
        if args.pinned:
            commands.append(('real-pin', ['bash', RUNNER, '--pinned', str(args.pinned.resolve())], 0))
        commands.append(('sdacha', ['bash', 'scripts/check_sdacha.sh', '.', CONTRACT, '--run'], 0))
        if args.independent:
            commands = [row for row in commands
                        if row[0] in {'context', 'catalog', 'sintaksis', 'model', 'stabs'}]
        evidence, failed = [], []
        for name, command, expected in commands:
            try:
                p = subprocess.run(command, cwd=ROOT, env=env, capture_output=True,
                                   text=True, timeout=3300)
                row = {'name': name, 'command': command, 'expected': expected,
                       'rc': p.returncode, 'stdout': p.stdout, 'stderr': p.stderr}
            except subprocess.TimeoutExpired as error:
                row = {'name': name, 'command': command, 'expected': expected, 'rc': 124,
                       'stdout': str(error.stdout), 'stderr': str(error.stderr)}
            evidence.append(row)
            (HERE / 'evidence.json').write_text(json.dumps(evidence, ensure_ascii=False, indent=2) + '\n')
            (HERE / 'evidence.txt').write_text(''.join(
                '\n$ ' + ' '.join(r['command']) + '\n' + r['stdout'] + r['stderr']
                + f'\nRC={r["rc"]} EXPECTED={r["expected"]}\n' for r in evidence))
            print(name, 'RC', row['rc'], 'EXPECTED', expected, flush=True)
            if row['rc'] != expected:
                failed.append(name)
            if name == 'production-after-implementation':
                lines = row['stdout'].splitlines()
                reds = {line.split()[1] for line in lines
                        if line.startswith('CELL ') and ' RED ' in line}
                greens = {line.split()[1] for line in lines
                          if line.startswith('CELL ') and ' GREEN ' in line}
                # Every catalog cell must turn green, not just the command's rc.
                import probe
                summary = f'CELLS {len(probe.CELLS)} FAILURES 0'
                if reds or greens != set(probe.CELLS) or summary not in lines:
                    failed.append('exact-after-green-set')
        print('AUTHOR_FAILURES', failed)
        return int(bool(failed))


if __name__ == '__main__':
    sys.exit(main())
