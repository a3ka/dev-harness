#!/usr/bin/env python3
"""Draft-only serial measurement; production and foreign fixtures stay untouched."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import time


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--repo', type=Path, required=True)
    p.add_argument('--output', type=Path, required=True)
    p.add_argument('--tmpdir', type=Path, required=True)
    p.add_argument('--only', action='append', help='Run only an exact measurement key')
    a = p.parse_args()
    repo, output, tmp = a.repo.resolve(), a.output.resolve(), a.tmpdir.resolve()
    output.mkdir(parents=True, exist_ok=True)
    tmp.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ, TMPDIR=str(tmp), PYTHONDONTWRITEBYTECODE='1')
    env.setdefault('VALIDATE_STD_SHELLCHECK', '/tmp/dev-harness-verify/sc/shellcheck-v0.11.0/shellcheck')
    env.setdefault('VALIDATE_STD_PYTHON', '/usr/bin/python3')
    registry = {}
    for line in (repo / 'registry/ci-steps.tsv').read_text().splitlines():
        fields = line.split('\t', 3)
        if len(fields) == 4 and fields[0] == 'step':
            registry[fields[1]] = fields[3]
    w = 'bash fixtures/workshop_project/zakryt_spawn_235/red_zakryt_spawn_235.sh'
    jobs = [('235-' + mode, w + ' --' + mode + (' .' if mode == 'repo' else ''))
            for mode in ('repo', 'model', 'stabs', 'catalog', 'sintaksis')]
    for key in ('context-pack-095', 'arch-door-profile-key-226', 'odin-agent-140',
                'd52-bootstrap-sudej-211', 'project-paths-103'):
        full = 'check:' + key + '-family-selftest'
        command = registry[full]
        if key == 'odin-agent-140':
            command = command.split(' && ', 1)[0]
        jobs.append((full, command))
    if a.only:
        jobs = [(key, command) for key, command in jobs if key in a.only]
        if {key for key, _ in jobs} != set(a.only):
            p.error('Unknown measurement key')
    results = []
    for index, (key, command) in enumerate(jobs):
        print('BEGIN', key, flush=True)
        start = time.monotonic()
        r = subprocess.run(['bash', '-c', command], cwd=repo, env=env,
                           text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        prefix = f'{index:02d}-' + key.replace(':', '-')
        (output / (prefix + '.stdout')).write_text(r.stdout)
        (output / (prefix + '.stderr')).write_text(r.stderr)
        result = dict(key=key, command=command, rc=r.returncode,
                      seconds=round(time.monotonic() - start, 3),
                      stdout=prefix + '.stdout', stderr=prefix + '.stderr')
        results.append(result)
        (output / 'results.json').write_text(json.dumps(results, ensure_ascii=False, indent=2) + '\n')
        print('END', key, 'rc=' + str(r.returncode), 'seconds=' + str(result['seconds']), flush=True)
    patch = subprocess.run(['git', 'diff', '--', 'scripts', '.omp/extensions/spawn-guard.ts'],
                           cwd=repo, check=True, stdout=subprocess.PIPE)
    (output.parent / 'prototype_B.patch').write_bytes(patch.stdout)


if __name__ == '__main__':
    main()
