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
SNAPSHOT = 'e85b8e4ad87f7e3fba0978fd9d47555604a60522'
FAMILY = 'fixtures/workshop_project/done_metki_247/'
CASES = ('hit-review', 'miss-other-blob-review', 'no-record-review', 'prefix-blob-review')
# Н-39: unconditional refusal is observable only on the registered hit;
# prefix lookup is observable on a different full blob, not on the hit.
STAB_BIND = {
    'no-registry-lookup': ('hit-review',),
    'prefix-match': ('prefix-blob-review',),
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
    with tempfile.TemporaryDirectory(prefix='exception247-', dir=os.environ.get('TMPDIR')) as temp:
        module.HERE = Path(temp)
        (module.HERE / 'model').mkdir()
        (module.HERE / 'model/karta-exceptions.schema.json').write_bytes(saved('model/karta-exceptions.schema.json'))
        honest = saved('model/done_contract.sh')
        red = module.suite(honest if model or stabs else carrier, CASES, 'EXCEPTION247', tools_repo)
        if red or not stabs:
            return red
        alive = 0
        for name, cases in STAB_BIND.items():
            mutant = saved('stabs/' + name + '/done_contract.sh')
            for case in cases:
                alive += module.suite(mutant, [case], 'STAB_BIND ' + name, tools_repo) == 0
        print('EXCEPTION247_ZHIVYH', alive)
        return alive
