#!/usr/bin/env python3
"""Reuse 247's pinned cells, not a second registry oracle or registered-blob fixture."""
import hashlib
import json
import os
import subprocess
import tempfile
import types
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SNAPSHOT = 'c924d2aeb1dd88b985cafada3f1398344f4bdbf1'
FAMILY = 'fixtures/workshop_project/done_metki_247/'
PINNED_CASES = (
    'hit-review', 'miss-other-blob-review', 'no-record-review', 'prefix-blob-review',
    'call-mismatch-review', 'plain-marker-review', 'no-origin-review',
    'worktree-registry-review', 'subject-registry-review',
    'duplicate-key-registry', 'numeric-review',
    'numeric-schema-review', 'numeric-extra-field-review',
    'numeric-no-carrier-review', 'numeric-map-review',
)
# Extend the pinned world's inputs, not its effect/diagnosis oracle.
BOUNDARY_CASES = {
    'numbered-marker-review': ('impl-a3', False, False, '3', 1),
    'numbered-phase-marker-review': ('impl-a3', True, False, '4', 1),
    'explicit-marker-review': ('impl-v2-vyzov3', True, False, '3', 0),
    'legacy-phase-mismatch-review': ('impl-3', True, False, '4', 1),
    'numbered-numeric-review': ('impl-a3', False, True, '3', 0),
    'numbered-phase-numeric-review': ('impl-a3', True, True, '4', 0),
}
CASES = PINNED_CASES + tuple(BOUNDARY_CASES)
# Н-39: the original 247 model is a behavioral mutant on numbered markers,
# but remains honest on hit-review and the numeric/explicit neighbors.
STAB_BIND = {
    'no-registry-lookup': ('hit-review',),
    'prefix-match': ('prefix-blob-review',),
    'numbered-allowed': ('numbered-marker-review', 'numbered-phase-marker-review'),
    'skip-numeric-schema': ('numeric-extra-field-review', 'numeric-no-carrier-review',
                            'numeric-map-review'),
}


def blob(path):
    result = subprocess.run(['git', '-C', str(ROOT), 'show', SNAPSHOT + ':' + FAMILY + path],
                            capture_output=True, check=True)
    return result.stdout


def catalog():
    print('EXCEPTION247_SNAPSHOT', SNAPSHOT, 'KLETKI', len(CASES),
          'STABY', len(STAB_BIND), 'SVJAZI', sum(map(len, STAB_BIND.values())))
    for case in CASES:
        print('EXCEPTION247_CASE', case)
    for stab, cases in STAB_BIND.items():
        for case in cases:
            print('STAB_BIND', stab, '->', case)


def honest_model(carrier):
    """Repair only the snapshot's exception gate; numeric rules stay intact."""
    old = b'if [ "$plain" -eq 1 ] || [ -z "$declared" ]; then'
    new = (b'if { [ "$explicit" -ne 1 ] && [ "$legacy" -ne 1 ]; } '
           b'|| [ -z "$declared" ]; then')
    if carrier.count(old) != 1:
        raise RuntimeError('NOT_IMPLEMENTED: EXCEPTION247_MODEL_ANCHOR')
    return carrier.replace(old, new)


def boundary_world(module, original, work, case):
    if case not in BOUNDARY_CASES:
        return original(work, case)
    name, phase, numeric, call, expected = BOUNDARY_CASES[case]
    facts = original(work, 'call-mismatch-review')
    root = facts['root']
    old_path = f'verdicts/review/contracts-{module.NN}-impl-3.md'
    path = f'verdicts/review/contracts-{module.NN}-{name}.md'
    text = (root / old_path).read_text()
    if phase:
        text = text.replace('фаза=реализация;', 'фаза=реализация v2;')
    if numeric:
        text = text.replace(module.MARKER, 'вызов=' + call + '/9')
    if old_path != path:
        (root / old_path).unlink()
    module.put(root, path, text)
    facts['head'] = module.commit(root, 'exception boundary ' + case)
    blobsha = module.g(root, 'rev-parse', 'HEAD:' + path)
    facts['registry'] = module.registry_with([module.record(blobsha, call)])
    facts['expected'] = expected
    facts['marker'] = '' if expected == 0 else f'done: VERDICT_ROUND_CONFLICT: review: {path}\n'
    return facts


def check(carrier, tools_repo, model=False, stabs=False):
    # The snapshot is immutable and independent of later tags/refs. Missing
    # objects raise to the caller's rc2 NOT_IMPLEMENTED, never a green skip.
    source = json.loads(blob('source.json'))
    def saved(path):
        data = blob(path)
        if hashlib.sha256(data).hexdigest() != source['nositeli'][path]:
            raise RuntimeError('NOT_IMPLEMENTED: EXCEPTION247_CARRIER_CHANGED ' + path)
        return data

    module = types.ModuleType('pinned_exception247')
    # Resolve the original world's imports against this installation; only the
    # canonical schema needs a temporary file. No fixture is copied into 224/231.
    module.__file__ = str(ROOT / FAMILY / 'probe.py')
    code = blob('probe.py')
    exec(compile(code, module.__file__, 'exec'), module.__dict__)
    original_world = module.make_world
    module.make_world = lambda work, case: boundary_world(module, original_world, work, case)
    with tempfile.TemporaryDirectory(prefix='exception247-', dir=os.environ.get('TMPDIR')) as temp:
        module.HERE = Path(temp)
        (module.HERE / 'model').mkdir()
        (module.HERE / 'model/karta-exceptions.schema.json').write_bytes(saved('model/karta-exceptions.schema.json'))
        pinned = saved('model/done_contract.sh')
        honest = honest_model(pinned)
        red = module.suite(honest if model or stabs else carrier, CASES, 'EXCEPTION247', tools_repo)
        if red or not stabs:
            return red
        alive = 0
        for name, cases in STAB_BIND.items():
            mutant = pinned if name == 'numbered-allowed' else saved('stabs/' + name + '/done_contract.sh')
            for case in cases:
                alive += module.suite(mutant, [case], 'STAB_BIND ' + name, tools_repo) == 0
        print('EXCEPTION247_ZHIVYH', alive)
        return alive
