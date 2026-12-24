#!/usr/bin/env python3
"""Sequential raw-rc recorder; no retries, hidden failures or network accesses."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
V = str(HERE / 'verify.py')
CONTRACT = 'contracts/259-fast-done-reviewer-verdikt.md'
COMMANDS = [
    ('model', [sys.executable, '-B', V, '--model']),
    ('model-synthetic', [sys.executable, '-B', V, '--model', '--synthetic']),
    ('historical', [sys.executable, '-B', V, '--historical']),
    ('stabs', [sys.executable, '-B', V, '--stabs']),
    ('production', [sys.executable, '-B', V, '--repo', str(ROOT)]),
    ('production-before-exact', [sys.executable, '-B', V, '--repo', str(ROOT), '--before-implementation']),
    ('control', [sys.executable, '-B', V, '--model', '--synthetic', '--case', 'real-workflow-projection']),
    ('catalog', [sys.executable, '-B', V, '--catalog']),
    ('syntax', [sys.executable, '-B', V, '--sintaksis']),
    ('context', [sys.executable, '-B', str(HERE / 'context.py')]),
    ('previous-context', ['bash', 'fixtures/workshop_project/fast_done_reviewer_259/check_context.sh']),
    ('previous-context-forward', ['bash', 'fixtures/workshop_project/fast_done_reviewer_259/check_context.sh', '--forward']),
    ('previous-production', ['bash', 'fixtures/workshop_project/fast_done_reviewer_259/red_fast_done_reviewer_259.sh', '--repo', '.']),
    ('258-model', ['bash', 'fixtures/workshop_project/fast_track_258/red_fast_track_258.sh', '--model']),
    ('258-stabs', ['bash', 'fixtures/workshop_project/fast_track_258/red_fast_track_258.sh', '--stabs']),
    ('258-catalog', ['bash', 'fixtures/workshop_project/fast_track_258/red_fast_track_258.sh', '--catalog']),
    ('264-production', ['bash', 'fixtures/workshop_project/fast_done_sync_264/red_fast_done_sync_264.sh', '--repo', '.']),
    ('spec', ['bash', 'scripts/check_spec_ready.sh', '.', CONTRACT]),
    ('grammar', ['bash', 'scripts/check_provodka.sh', '--grammar', '.', CONTRACT]),
    ('threat', ['bash', 'scripts/check_threat_model.sh', '.', CONTRACT]),
    ('precision', ['bash', 'scripts/check_precision_gate.sh', '.', CONTRACT]),
    ('ceilings', ['bash', 'scripts/check_ceilings.sh', '.']),
    ('sdacha', ['bash', 'scripts/check_sdacha.sh', '.', CONTRACT, '--run']),
]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--only', action='append', choices=[name for name, _ in COMMANDS])
    selected = parser.parse_args().only
    target = HERE / 'evidence'
    target.mkdir(exist_ok=True)
    results_path = target / 'results.json'
    results = json.loads(results_path.read_text()) if selected and results_path.exists() else {}
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1',
               TMPDIR=str(ROOT / 'tmp/j'),
               VALIDATE_STD_SHELLCHECK='/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck',
               SDACHA_BUDZHET_SEK='2400', SDACHA_TIMEOUT_SEK='900')
    Path(env['TMPDIR']).mkdir(parents=True, exist_ok=True)
    for name, args in COMMANDS:
        if selected and name not in selected:
            continue
        start = time.monotonic()
        p = subprocess.run(['nice', '-n', '10', *args], cwd=ROOT, env=env, capture_output=True)
        (target / (name + '.stdout')).write_bytes(p.stdout)
        (target / (name + '.stderr')).write_bytes(p.stderr)
        results[name] = {'command': args, 'rc': p.returncode, 'seconds': round(time.monotonic() - start, 3)}
        (target / 'results.json').write_text(json.dumps(results, ensure_ascii=False, indent=2) + '\n')
        print(name, 'RC', p.returncode, 'SECONDS', results[name]['seconds'], flush=True)
    # This is a measurement recorder, not a release success gate.
    return 0


if __name__ == '__main__':
    sys.exit(main())
