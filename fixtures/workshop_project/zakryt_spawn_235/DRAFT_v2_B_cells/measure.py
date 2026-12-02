#!/usr/bin/env python3
"""Draft B measurements in a disposable checkout; never changes the source tree."""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import time

BASE = '25e512fc5ac0d491b06d5ccfe48250c23b170e76'
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
FAMILIES = ('zakryt_spawn_235', 'odin_agent_140', 'd52_bootstrap_sudej_211')


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--repo', type=Path, required=True)
    p.add_argument('--output', type=Path, required=True)
    p.add_argument('--tmpdir', type=Path, required=True)
    p.add_argument('--prototype', type=Path, required=True)
    a = p.parse_args()
    repo, output, tmp = a.repo.resolve(), a.output.resolve(), a.tmpdir.resolve()
    if repo == ROOT or not repo.is_relative_to(ROOT / '.m235-scratch'):
        p.error('Measurement checkout must be below source .m235-scratch')
    head = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=repo, text=True).strip()
    if head != BASE:
        p.error('Wrong measurement base: ' + head)
    subprocess.run(['git', 'diff', '--exit-code', '--', 'scripts', '.omp/extensions'], cwd=repo, check=True)
    output.mkdir(parents=True, exist_ok=False)
    tmp.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ, TMPDIR=str(tmp), PYTHONDONTWRITEBYTECODE='1',
               VALIDATE_STD_SHELLCHECK='/tmp/dev-harness-verify/sc/shellcheck-v0.11.0/shellcheck',
               VALIDATE_STD_PYTHON='/usr/bin/python3')
    for family in FAMILIES:
        relative = Path('fixtures/workshop_project') / family
        shutil.copytree(ROOT / relative, repo / relative, dirs_exist_ok=True,
                        ignore=shutil.ignore_patterns('DRAFT_v2_B_cells', 'run-*', 'syntax-*', '__pycache__'))
    registry = {}
    for line in (repo / 'registry/ci-steps.tsv').read_text().splitlines():
        fields = line.split('\t', 3)
        if len(fields) == 4 and fields[0] == 'step':
            registry[fields[1]] = fields[3]
    w = 'bash fixtures/workshop_project/zakryt_spawn_235/red_zakryt_spawn_235.sh'
    b = 'bash fixtures/workshop_project/d52_bootstrap_sudej_211/red_d52_bootstrap_sudej_211.sh'
    plain = registry['check:odin-agent-140-family-selftest'].split(' && ', 1)[0]
    results = []

    def job(phase, key, command):
        print('BEGIN', phase, key, flush=True)
        start = time.monotonic()
        r = subprocess.run(['bash', '-c', command], cwd=repo, env=env, capture_output=True, text=True)
        prefix = phase + '-' + key.replace(':', '-')
        (output / (prefix + '.stdout')).write_text(r.stdout)
        (output / (prefix + '.stderr')).write_text(r.stderr)
        result = dict(phase=phase, key=key, command=command, rc=r.returncode,
                      seconds=round(time.monotonic() - start, 3),
                      stdout=prefix + '.stdout', stderr=prefix + '.stderr')
        results.append(result)
        (output / 'results.json').write_text(json.dumps(results, ensure_ascii=False, indent=2) + '\n')
        print('END', phase, key, 'rc=' + str(r.returncode), 'seconds=' + str(result['seconds']), flush=True)
        if r.returncode not in (0, 1):
            raise RuntimeError('Unusable measurement: ' + str(result) + '\n' + r.stderr)

    for key, command in (('235-repo', w + ' --repo .'), ('140-plain', plain), ('211-repo', b + ' --repo .')):
        job('before', key, command)
    subprocess.run(['git', 'apply', '--check', str(a.prototype.resolve())], cwd=repo, check=True)
    subprocess.run(['git', 'apply', str(a.prototype.resolve())], cwd=repo, check=True)
    patch = subprocess.check_output(['git', 'diff', '--', 'scripts/check_closed_subject.sh', 'scripts/make_task.sh'], cwd=repo)
    (output.parent / 'prototype_B_on_base.patch').write_bytes(patch)
    for mode in ('repo', 'model', 'stabs', 'catalog', 'sintaksis'):
        job('after', '235-' + mode, w + ' --' + mode + (' .' if mode == 'repo' else ''))
    for key in ('context-pack-095', 'arch-door-profile-key-226', 'odin-agent-140',
                'd52-bootstrap-sudej-211', 'project-paths-103'):
        full = 'check:' + key + '-family-selftest'
        job('after', full, plain if key == 'odin-agent-140' else registry[full])
    return int(any(r['rc'] for r in results if r['phase'] == 'after'))


if __name__ == '__main__':
    raise SystemExit(main())
