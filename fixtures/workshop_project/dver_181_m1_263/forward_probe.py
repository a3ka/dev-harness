#!/usr/bin/env python3
"""Check only this candidate's incremental 235 obligation using the real validator.

The full live census is run separately and its existing failures are preserved;
this command does not claim that unrelated newly frozen contracts are green.
"""
import importlib.util
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[3]
FAMILY = ROOT / 'fixtures/workshop_project/zakryt_spawn_235'
spec = importlib.util.spec_from_file_location('real235', FAMILY / 'context.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
snapshot = json.loads((FAMILY / 'snapshot.json').read_text())
records = json.loads((FAMILY / 'context.json').read_text())
rows = (FAMILY / 'intersections.txt').read_text().splitlines()
new = ['frozen/contracts/263/999', 'frozen/contracts/991/999']
actual = module.frozen_tags()
assert snapshot and new and all(tag in actual and tag not in snapshot for tag in new), 'EMPTY_OR_FAKE_FORWARD_SET'
# Do not recreate the format/overlap predicate: call the unchanged real 235
# verifier, with genuine ref identities of the historical snapshot + candidate.
module.verify(snapshot, sorted(set(snapshot) | set(new)), records, rows)
print('SCOPED_FORWARD235 263_GREEN FOREIGN_GREEN; full live census reported separately')
