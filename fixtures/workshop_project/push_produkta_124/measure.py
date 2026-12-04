#!/usr/bin/env python3
"""Sequential author evidence: expected red production is not a green product."""
import ast
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--boundary', choices=('before', 'after', 'priority-before', 'priority-after', 'priority-doors',
                                             'dependency-before', 'dependency-after', 'dependency-doors', 'dependency-census'))
    args = parser.parse_args()
    p = lambda *a: ['/usr/bin/python3', '-B', str(HERE / 'probe.py'), *a]
    commands = [
        ('legacy-raw-after-additions', ['bash', str(HERE / 'red_124.sh')], 0),
        ('legacy-v3-inputs', ['/usr/bin/python3', '-B', str(HERE / 'legacy.py'), '--repo', str(ROOT)], 0),
        ('v3-current-production', p('--repo', str(ROOT)), 1),
        ('v3-model', p('--model'), 0),
        ('v3-stabs', p('--stabs'), 0),
        ('v3-catalog', p('--catalog'), 0),
        ('v3-syntax', p('--sintaksis'), 0),
    ]
    if args.boundary == 'dependency-census':
        import probe
        before = {}
        for filename, variable in (('probe.py', 'CASES'), ('build.py', 'MUTATIONS')):
            snapshot = subprocess.run(['git', 'show', '85fb4e66ca51cc32d8fc3bf4162f6db61b16859d:' +
                                       str(HERE.relative_to(ROOT) / filename)],
                                      cwd=ROOT, capture_output=True, text=True, check=True)
            node = next(n.value for n in ast.parse(snapshot.stdout).body
                        if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == variable
                                                            for t in n.targets))
            before[variable] = len(ast.literal_eval(node))
        records = {r['name']: r for r in json.loads((HERE / 'V3-dependency-after.json').read_text())}
        catalog = records['v3-catalog']['stdout'].splitlines()
        cells = [s.split()[1] for s in catalog if s.startswith('CELL ')]
        links = [s.split()[1] for s in catalog if s.startswith('LINK ')]
        assert len(cells) == len(set(cells)) == len(probe.CASES)
        assert len(links) == len(set(links)) == len(probe.build.MUTATIONS)
        assert set(cells) == set(probe.CASES) and set(links) == set(probe.build.MUTATIONS)
        red = lambda text: {s.split()[1] for s in text.splitlines() if s.startswith('CELL ') and ' KRASNAYA' in s}
        old = next(r for r in json.loads((HERE / 'V3-priority-after.json').read_text())
                   if r['name'] == 'v3-current-production')
        previous_red, current_red = red(old['stdout']), red(records['v3-current-production']['stdout'])
        assert previous_red and previous_red <= current_red
        result = {'before': before, 'after': {'CASES': len(cells), 'MUTATIONS': len(links)},
                  'previous_red_retained': len(previous_red), 'current_red': len(current_red),
                  'added_red': sorted(current_red - previous_red)}
        args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
        print(json.dumps(result, ensure_ascii=False))
        return 0
    if args.boundary == 'dependency-before':
        commands = [('before-' + cell, p('--model', '--cell', cell), 1)
                    for cell in ('schema-missing-g2', 'jsonschema-missing-g2',
                                 'schema-missing-after', 'schema-unreadable-after',
                                 'schema-invalid-json-after', 'jsonschema-import-error-after')]
    elif args.boundary in ('dependency-after', 'dependency-doors'):
        commands = commands[2:] + [
            ('legacy-v3-inputs', ['/usr/bin/python3', '-B', str(HERE / 'legacy.py'), '--repo', str(ROOT)], 0),
            ('legacy-model', ['bash', str(HERE / 'red_124.sh'), '--model'], 0),
            *[(name, ['bash', 'scripts/' + script, *flags], 0) for name, script, flags in (
                ('grammar', 'check_provodka.sh', ['--grammar', '.', 'contracts/124-push-produkta.md']),
                ('precision', 'check_precision_gate.sh', ['.', 'contracts/124-push-produkta.md']),
                ('consumers', 'check_consumers.sh', ['.', 'contracts/124-push-produkta.md']),
                ('sdacha', 'check_sdacha.sh', ['.', 'contracts/124-push-produkta.md', '--run']),
                ('pre-critic', 'pre_critic.sh', ['--repo', '.', 'contracts/124-push-produkta.md']),
            )],
        ]
        commands = commands[:7] + [('dependency-environment', p('--environment-checks'), 0)] if args.boundary == 'dependency-after' else commands[7:]
    elif args.boundary == 'before':
        cells = ('revision-stale', 'separate-frozen', 'registry-diverged',
                 'registry-unreadable', 'registry-missing', 'future-local-tags')
        commands = [(f'before-{mode}-{cell}',
                     p(mode, *([str(ROOT)] if mode == '--repo' else []), '--cell', cell), 1)
                    for mode in ('--baseline-model', '--repo') for cell in cells]
    elif args.boundary == 'after':
        commands = commands[2:]
    elif args.boundary == 'priority-before':
        commands = [('before-' + cell, p('--model', '--cell', cell), 1)
                    for cell in ('priority-g1-no-identity', 'priority-g2-no-identity',
                                 'priority-g6-no-identity')]
        commands.append(('before-honest-neighbor', p('--model', '--cell', 'priority-identity-after-g6'), 0))
    elif args.boundary in ('priority-after', 'priority-doors'):
        commands = commands[2:] + [
            ('legacy-v3-inputs', ['/usr/bin/python3', '-B', str(HERE / 'legacy.py'), '--repo', str(ROOT)], 0),
            ('legacy-model', ['bash', str(HERE / 'red_124.sh'), '--model'], 0),
            *[(name, ['bash', 'scripts/' + script, *flags], 0) for name, script, flags in (
                ('grammar', 'check_provodka.sh', ['--grammar', '.', 'contracts/124-push-produkta.md']),
                ('precision', 'check_precision_gate.sh', ['.', 'contracts/124-push-produkta.md']),
                ('consumers', 'check_consumers.sh', ['.', 'contracts/124-push-produkta.md']),
                ('spec-ready', 'check_spec_ready.sh', ['.', 'contracts/124-push-produkta.md']),
                ('sdacha', 'check_sdacha.sh', ['.', 'contracts/124-push-produkta.md', '--run']),
                ('pre-critic', 'pre_critic.sh', ['--repo', '.', 'contracts/124-push-produkta.md']),
            )],
        ]
        commands = commands[:7] if args.boundary == 'priority-after' else commands[7:]
    records = []
    wrong = 0
    for name, argv, expected in commands:
        start = time.monotonic()
        result = subprocess.run(argv, cwd=ROOT, env=os.environ.copy(), capture_output=True,
                                text=True, timeout=1200)
        seconds = round(time.monotonic() - start, 2)
        record = {'name': name, 'command': argv, 'rc': result.returncode, 'expected': expected,
                  'seconds': seconds, 'stdout': result.stdout, 'stderr': result.stderr}
        records.append(record)
        args.output.write_text(json.dumps(records, ensure_ascii=False, indent=2) + '\n')
        wrong += result.returncode != expected
        print(name, 'RC=' + str(result.returncode), 'EXPECTED=' + str(expected), 'SEK=' + str(seconds), flush=True)
        print('\n'.join(result.stdout.splitlines()[-4:]), flush=True)
        if result.stderr:
            print(result.stderr, flush=True)
    return int(bool(wrong))


if __name__ == '__main__':
    sys.exit(main())
