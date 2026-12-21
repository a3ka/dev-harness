#!/usr/bin/env python3
"""Run and record only the scoped 262 submission; never manufacture evidence."""
import argparse
import ast
import hashlib
import json
import os
from pathlib import Path
import subprocess
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CARD = 'contracts/262-dver-perezapuska-proektov.md'
B = 'fixtures/workshop_project/restart_project_262/red_restart_project_262.sh'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--forms', action='store_true')
    parser.add_argument('--probes', action='store_true')
    parser.add_argument('--only')
    args = parser.parse_args()
    env = os.environ.copy()
    env.update(PYTHONDONTWRITEBYTECODE='1', TMPDIR=str(ROOT / 'tmp/j'),
               SDACHA_TIMEOUT_SEK='1200',
               VALIDATE_STD_SHELLCHECK='/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck')
    Path(env['TMPDIR']).mkdir(parents=True, exist_ok=True)
    probes = [
        ('station-base', ['python3', '-B', '-c',
                         "import sys; sys.path.insert(0, 'fixtures/workshop_project/restart_project_262'); "
                         "import probe; sys.exit(probe.suite(probe.original(), "
                         "[n for n in probe.CELLS if n.startswith(('station-env-', 'station-explicit-env-'))]))"], 0),
        ('model', ['bash', B, '--model'], 0),
        ('stabs', ['bash', B, '--stabs'], 0),
        ('repo-before', ['bash', B, '--repo', '.'], 1),
        ('catalog', ['bash', B, '--catalog'], 0),
        ('syntax', ['bash', B, '--sintaksis'], 0),
        ('context', ['bash', 'fixtures/workshop_project/restart_project_262/check_context.sh'], 0),
        ('compat-repo', ['bash', B, '--repo', '.', '--compat'], 0),
    ]
    forms = [
        ('spec', ['bash', 'scripts/check_spec_ready.sh', '.', CARD], 0),
        ('precision', ['bash', 'scripts/check_precision_gate.sh', '.', CARD], 0),
        ('grammar', ['bash', 'scripts/check_provodka.sh', '--grammar', '.', CARD], 0),
        ('provodka-before', ['bash', 'scripts/check_provodka.sh', '.', CARD], 1),
        ('threat', ['bash', 'scripts/check_threat_model.sh', '.', CARD], 0),
        ('ceilings', ['bash', 'scripts/check_ceilings.sh', '.'], 0),
        ('sdacha', ['bash', 'scripts/check_sdacha.sh', '.', CARD, '--run'], 0),
        ('pre-critic', ['bash', 'scripts/pre_critic.sh', CARD], 0),
    ]
    commands = forms if args.forms else probes if args.probes else probes + forms
    if args.only:
        commands = [row for row in probes + forms if row[0] == args.only]
        if not commands:
            parser.error('unknown scoped command')
    evidence_path = HERE / 'evidence.json'
    records = json.loads(evidence_path.read_text()) if evidence_path.exists() else []
    object_sha = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip()
    failed = False
    for name, command, expected in commands:
        if name in ('model', 'stabs', 'repo-before', 'compat-repo', 'sdacha', 'pre-critic') and os.getloadavg()[0] >= 24:
            print('NOT_IMPLEMENTED: load1 >= 24; тяжёлая проверка не запущена', flush=True)
            return 2
        command_env = env | {'HARNESS_PROJECT_LAYER_ROOT': '/nonexistent'} if name == 'model' else env
        start = time.monotonic()
        p = subprocess.run(command, cwd=ROOT, env=command_env, capture_output=True, text=True, timeout=1200)
        record = dict(name=name, command=command, expected=expected, rc=p.returncode,
                      seconds=round(time.monotonic() - start, 3), stdout=p.stdout, stderr=p.stderr)
        record.update(version=2, revision='adversary-station-env-fix-3', object=object_sha,
                      subject_sha256=hashlib.sha256((ROOT / 'scripts/orch_restart.sh').read_bytes()).hexdigest(),
                      contract_sha256=hashlib.sha256((ROOT / CARD).read_bytes()).hexdigest(),
                      fixtures_sha256={p.name: hashlib.sha256(p.read_bytes()).hexdigest()
                                       for p in sorted(HERE.iterdir()) if p.suffix in ('.py', '.sh')},
                      model_environment={'HARNESS_PROJECT_LAYER_ROOT': '/nonexistent'} if name == 'model' else {})
        records.append(record)
        evidence_path.write_text(json.dumps(records, ensure_ascii=False, indent=2) + '\n')
        (HERE / 'evidence.txt').write_text('\n'.join(
            '$ ' + ' '.join(r['command']) + '\nrc=' + str(r['rc']) + '\n' + r['stdout'] + r['stderr']
            for r in records))
        print(name, 'RC', p.returncode, 'EXPECTED', expected, 'SECONDS', record['seconds'], flush=True)
        for line in p.stdout.splitlines():
            if line.startswith(('CELLS ', 'STABS ', 'COMPAT ', 'FROZEN_SOURCES ', 'СДАЧА: ')):
                print(line, flush=True)
        if p.returncode != expected:
            print(p.stdout, p.stderr, flush=True)
            failed = True
            break
        if name in ('model', 'repo-before'):
            tree = ast.parse((HERE / 'probe.py').read_text())
            catalog = next(ast.literal_eval(n.value) for n in tree.body
                           if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == 'CELLS' for t in n.targets))
            extension = ast.parse((HERE / 'handoff_v2.py').read_text())
            catalog += next(ast.literal_eval(n.value) for n in extension.body
                            if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == 'CELLS' for t in n.targets))
            actual = [line.split(' ', 2)[1] for line in p.stdout.splitlines()
                      if line.startswith(('GREEN ', 'RED '))]
            assert set(actual) == set(catalog) and len(actual) == len(catalog), 'INDEPENDENT_CELL_COUNT'
        if name == 'stabs':
            tree = ast.parse((HERE / 'probe.py').read_text())
            links = next(ast.literal_eval(n.value) for n in tree.body
                         if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == 'LINKS' for t in n.targets))
            extension = ast.parse((HERE / 'handoff_v2.py').read_text())
            links.update(next(ast.literal_eval(n.value) for n in extension.body
                              if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == 'LINKS' for t in n.targets)))
            actual = [line.split(' ', 2)[1] for line in p.stdout.splitlines() if line.startswith('STAB ')]
            assert set(actual) == set(links) and len(actual) == len(links), 'INDEPENDENT_STAB_COUNT'
    return int(failed)


if __name__ == '__main__':
    raise SystemExit(main())
