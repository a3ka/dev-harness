#!/usr/bin/env python3
"""Б1/Б2: нынешний оракул против шести файлов reviewer OBJECT и прежней модели."""
import ast
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import probe

OBJECT = '2b13066291e7f77cb7940d0f9e5966d249690555'
FILES = ('lib_fast_track.py', 'check_fast_track_scope.sh', 'done_contract.sh',
         'make_task.sh', 'spawn_agent.sh', 'zamok_predmeta.sh')
B1 = {door + '-fence-' + suffix for door in ('done', 'make')
      for suffix in ('bt-info', 'u2028', 'fs', 'lazy-quote', 'lazy-quote-crlf')}


def snapshot(path):
    p = probe.call(['git', '-C', probe.ROOT, 'show', OBJECT + ':' + path])
    if p.returncode:
        raise RuntimeError('pinned reviewer snapshot: ' + path)
    return p.stdout


def old_model():
    # Не production: ровно card_class модели, которую reviewer нашёл дефектной.
    raw = snapshot('fixtures/workshop_project/fast_track_258/model.py').decode()
    function = next(n for n in ast.parse(raw).body if isinstance(n, ast.FunctionDef) and n.name == 'card_class')
    namespace = {'re': re, 'MUTATION': ''}
    exec(compile(ast.Module(body=[function], type_ignores=[]), '<pinned-model258>', 'exec'), namespace)
    red = set()
    for case in sorted(c for c in probe.CELLS if '-fence-' in c):
        if case.startswith('make-'):
            # Тот же вектор, помещённый до заголовка; оракул не зависит от полей.
            suffix = case.split('-fence-', 1)[1]
            text = ('\r\n' if suffix.endswith('-crlf') else '\n').join(probe.fences.VECTORS[suffix])
        else:
            text = probe.card(case)
        expected = probe.CELLS[case][0] == 0
        before = namespace['card_class'](text)
        after = probe.model.card_class(text)
        print('MODEL_BEFORE', case, 'RED' if before != expected else 'GREEN',
              'OLD_FAST', before, 'EXPECTED_FAST', expected, 'AFTER_FAST', after)
        if after != expected:
            return False
        if before != expected:
            red.add(case)
    print('MODEL_BEFORE_RED', len(red), 'EXPECTED', len(B1))
    return red == B1


def main():
    # Все ожидания, блобы и обязательные контроли фиксируются ДО субъекта.
    controls = set(probe.CELLS) - {c for c in probe.CELLS if '-env-' in c or c.split('-fence-', 1)[-1] in (
        'bt-info', 'u2028', 'fs', 'lazy-quote', 'lazy-quote-crlf', 'tilde-bt-info-inside',
        'tilde-bt-info-closed', 'quote-blank', 'quote-blank-crlf', 'single', 'u2028-lf', 'close-four', 'close-three')}
    required_red = B1 | {door + '-protected-env-literal' for door in ('scope', 'done', 'make', 'spawn')}
    # GLOB/ICASE ломают ls-tree даже на безопасном входе; отказ make/spawn
    # с protected уже rc1, поэтому rollback на нём НЕ различим (Н-39).
    required_red |= {case for env in ('glob', 'icase') for case in (
        'scope-protected-env-' + env, 'scope-safe-env-' + env,
        'done-protected-env-' + env, 'done-green-env-' + env,
        'make-fast-env-' + env, 'spawn-fast-env-' + env)}
    indent_controls = {door + '-fence-close-' + count for door in ('done', 'make') for count in ('three', 'four')}
    blobs = {name: snapshot('scripts/' + name) for name in FILES}
    if not old_model():
        return 1
    target = Path(tempfile.mkdtemp(prefix='review-before258-', dir=os.environ.get('TMPDIR', '/tmp')))
    probe.call(['git', 'clone', '--shared', '--quiet', probe.ROOT, target]).check_returncode()
    shutil.copytree(probe.ROOT / 'scripts', target / 'scripts', dirs_exist_ok=True)
    for name, blob in blobs.items():
        (target / 'scripts' / name).write_bytes(blob)
    command = ['bash', str(probe.HERE / 'red_fast_track_258.sh'), '--repo', str(target)]
    p = subprocess.run(command, cwd=probe.ROOT, capture_output=True, text=True)
    print('$', ' '.join(command))
    print(p.stdout, end='')
    print(p.stderr, end='', file=sys.stderr)
    print('REVIEW_BEFORE_SUBJECT_RC', p.returncode)
    red = {line.split()[1] for line in p.stdout.splitlines() if line.startswith('CELL ') and line.split()[2] == 'RED'}
    green = {line.split()[1] for line in p.stdout.splitlines() if line.startswith('CELL ') and line.split()[2] == 'GREEN'}
    print('REVIEW_BEFORE_RED', len(red), 'GREEN', len(green), 'OLD_CONTROLS', len(controls))
    print('REQUIRED_RED', ' '.join(sorted(required_red)))
    print('OBSERVED_RED', ' '.join(sorted(red)))
    return int(p.returncode != 1 or red != required_red or not controls | indent_controls <= green
               or red | green != set(probe.CELLS) or red & green != set())


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (RuntimeError, OSError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        sys.exit(2)
