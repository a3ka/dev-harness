#!/usr/bin/env python3
"""B-1: disabling the PR carrier court is red before and after the I3/I5 repair."""
import importlib.util
import json
from pathlib import Path
import sys
import tempfile

sys.dont_write_bytecode = True
import probe


def phase(module, name, scratch):
    baseline = module.sources(module.TREE, pinned=True)
    selected = module.model_sources(baseline)
    cases = {cell.name: cell for cell in module.cells()}
    mutations = module.mutations()
    count = 0
    for guard, mutation in (('charter', 'z36-pr-ignores-history-added-registry'),
                            ('frozen', 'z37-frozen-ignores-history-added-registry')):
        change = mutations[mutation]
        altered = dict(selected)
        filename = change['file']
        altered[filename] = module.replace(altered[filename], change['old'].encode(),
                                          change['new'].encode())
        syntax = module.command(['bash', '-n'], module.TREE, data=altered[filename])
        if syntax[0]:
            raise probe.Prerequisite('B1_MUTANT_SYNTAX: ' + mutation)
        for route in ('e1', 'e3'):
            cell = cases[f'{guard}-history-registry-{route}-denied-event']
            if cell.rc != 1 or cell.diagnosis != 'без разрешения владельца: registry/owner-overrides.tsv':
                raise probe.Prerequisite('B1_OBLIGATION_CHANGED: ' + cell.name)
            if not module.observe(cell, selected, baseline, scratch, raw=True):
                raise probe.Prerequisite('B1_HONEST_RED: ' + name + ':' + cell.name)
            if module.observe(cell, altered, baseline, scratch, mutant=True, raw=True):
                raise probe.Prerequisite('B1_MUTANT_GREEN: ' + name + ':' + cell.name)
            count += 1
    if count != 4:
        raise probe.Prerequisite('B1_EMPTY_OR_PARTIAL_SAMPLE')
    print(f'B1 phase={name} honest_rc=0 mutant_rc=1 KLETKI={count} KRASNYE={count}', flush=True)


def main():
    scratch = probe.TREE / 'tmp/scratch-arch218'
    scratch.mkdir(parents=True, exist_ok=True)
    before = probe.SOURCE['b1_before']
    # The old cells and old reference are loaded together from the exact object.
    # They are not reconstructed from the repaired expectations.
    with tempfile.TemporaryDirectory(prefix='b1-before-', dir=scratch) as temporary:
        clone = Path(temporary) / 'clone'
        probe.git(probe.TREE, 'clone', '-q', '--no-hardlinks', '--no-checkout',
                  str(probe.TREE), str(clone))
        probe.git(clone, 'checkout', '-q', '--detach', before)
        family = clone / probe.HERE.relative_to(probe.TREE)
        spec = importlib.util.spec_from_file_location('before_probe218', family / 'probe.py')
        previous = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = previous
        spec.loader.exec_module(previous)
        old_scratch = clone / 'tmp/scratch-arch218'
        old_scratch.mkdir(parents=True)
        print('B1 BEFORE_OBJECT=' + before, flush=True)
        phase(previous, 'before', old_scratch)
    phase(probe, 'after', scratch)
    print('B1_CONTROL ' + json.dumps({'before_mutant_rc': 1, 'after_mutant_rc': 1,
                                    'before_object': before}, sort_keys=True), flush=True)
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, ValueError, KeyError, probe.Prerequisite) as exc:
        print('NOT_IMPLEMENTED: ' + str(exc), file=sys.stderr)
        sys.exit(2)
