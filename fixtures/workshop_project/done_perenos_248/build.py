#!/usr/bin/env python3
"""248: production-base + one transfer branch; mutation links live ONLY here."""
# Методика build/probe заимствована из ветки wip/247/architect, в main не идёт.
# Собственная копия 248; никаких импортов или Git-объектов той ветки не требуется.
import hashlib
import json
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BASE = '36a332a5e023bdf70f4a74a91fe99f2dc699d341'
DATA = 'config/done_object_transfer.json'
SCHEMA = 'config/done_object_transfer.schema.json'
OLD = '  [ "$_aobject" = "$object_sha" ] || die "done: accept адверсария $afresh на объект $_aobject, ревьюера — на $object_sha: требуется тот же объект"\n'
NEW = '''  if [ "$_aobject" != "$object_sha" ]; then
    _ot_ok=''
    _ot_blob="$(git -C "$ROOT" rev-parse --verify "HEAD:$afresh" 2>/dev/null)" || _ot_blob=''
    _ot_ref="$(git -C "$_forms_root" rev-parse --verify 'origin/main^{commit}' 2>/dev/null)" || _ot_ref=''
    if [ -n "$_ot_blob" ] && [ -n "$_ot_ref" ]; then
      _new_done_tmp || die "done: transfer temporary file unavailable"
      _ot_file="$_DONE_TMP_LAST"
      _new_done_tmp || die "done: transfer temporary file unavailable"
      _ot_schema="$_DONE_TMP_LAST"
      if git -C "$_forms_root" show "$_ot_ref:config/done_object_transfer.json" > "$_ot_file" 2>/dev/null &&
         git -C "$_forms_root" show "$_ot_ref:config/done_object_transfer.schema.json" > "$_ot_schema" 2>/dev/null &&
         VALIDATE_STD_PINS="$_forms_root/ops/server/validators.tsv" bash "$SELF_DIR/validate_std.sh" json "$_ot_schema" "$_ot_file" >/dev/null 2>&1; then
        _ot_ok="$(python3 -B - "$_ot_file" "$_ot_blob" "$_aobject" "$object_sha" 2>/dev/null <<'PY_OBJECT_TRANSFER_248'
import json
import sys


def unique(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError('duplicate JSON key')
    return result


with open(sys.argv[1], encoding='utf-8') as stream:
    data = json.load(stream, object_pairs_hook=unique)
rows = data['transfers']
seen = set()
for row in rows:
    key = (row['blob'], row['from'])
    if key in seen:
        raise ValueError('ambiguous transfer')
    seen.add(key)
blob, origin, target = sys.argv[2:]
for row in rows:
    if row['blob'] == blob and row['from'] == origin and row['to'] == target:
        print(row['owner_ref'])
        break
PY_OBJECT_TRANSFER_248
)" || _ot_ok=''
      fi
    fi
    [ -n "$_ot_ok" ] || die "done: accept адверсария $afresh на объект $_aobject, ревьюера — на $object_sha: требуется тот же объект"
    printf 'done: accept адверсария %s перенесён %s → %s решением владельца %s\\n' "$afresh" "$_aobject" "$object_sha" "$_ot_ok" >&2
  fi
'''
VALIDATION = 'VALIDATE_STD_PINS="$_forms_root/ops/server/validators.tsv" bash "$SELF_DIR/validate_std.sh" json "$_ot_schema" "$_ot_file" >/dev/null 2>&1'
MUTATIONS = {
    'absent': (NEW, OLD, ('hit',)),
    'prefix-blob': ("row['blob'] == blob", "row['blob'][:8] == blob[:8]", ('prefix-blob',)),
    'substring-blob': ("row['blob'] == blob", "row['blob'][1:9] == blob[1:9]", ('substring-blob',)),
    'from-ignored': ("row['from'] == origin", 'True', ('wrong-from',)),
    'to-ignored': ("row['to'] == target", 'True', ('wrong-to',)),
    'prefix-from': ("row['from'] == origin", "row['from'][:8] == origin[:8]", ('prefix-from',)),
    'prefix-to': ("row['to'] == target", "row['to'][:8] == target[:8]", ('prefix-to',)),
    'case-insensitive': ("row['blob'] == blob", "row['blob'].lower() == blob.lower()", ('uppercase-blob',)),
    'schema-skipped': (VALIDATION, 'true', ('bad-owner', 'owner-newline', 'extra-role')),
    'worktree': ('git -C "$_forms_root" show "$_ot_ref:config/done_object_transfer.json"', 'cat "$_forms_root/config/done_object_transfer.json"', ('installation-worktree',)),
    'subject-head': ('git -C "$_forms_root" show "$_ot_ref:config/done_object_transfer.json"', 'git -C "$ROOT" show "HEAD:config/done_object_transfer.json"', ('subject-head',)),
    'installation-head': ('git -C "$_forms_root" show "$_ot_ref:config/done_object_transfer.json"', 'git -C "$_forms_root" show "HEAD:config/done_object_transfer.json"', ('installation-head',)),
    'duplicate-allowed': ('    if key in seen:', '    if False:', ('duplicate-target', 'duplicate-identical')),
    'last-key-wins': ("data = json.load(stream, object_pairs_hook=unique)\nrows = data['transfers']", "data = json.load(stream)\nrows = data['transfers']", ('duplicate-json-key',)),
    'reverse': ("row['from'] == origin and row['to'] == target", "row['from'] == target and row['to'] == origin", ('reverse-record',)),
    'reviewer-blob': ('"HEAD:$afresh" 2>/dev/null)" || _ot_blob=', '"HEAD:$freshest" 2>/dev/null)" || _ot_blob=', ('reviewer-record',)),
    'no-evidence': ("printf 'done: accept адверсария %s перенесён %s → %s решением владельца %s\\n'", "printf ''", ('hit',)),
}


def one(text, old, new):
    if text.count(old) != 1:
        raise RuntimeError('MODEL_ANCHOR ' + repr(old[:80]) + ' count=' + str(text.count(old)))
    return text.replace(old, new)


def reference():
    p = subprocess.run(['git', '-C', str(ROOT), 'show', BASE + ':scripts/done_contract.sh'], capture_output=True, check=True)
    # Reference-only baseline exceptions; production is not changed.
    # New transfer code is validated by the same pinned shellcheck.
    model = one(p.stdout.decode(), OLD, NEW)
    return one(model, '#!/usr/bin/env bash\n',
               '#!/usr/bin/env bash\n# shellcheck disable=SC2034,SC2295,SC1010\n')


def carriers():
    model = reference()
    result = {'model': model.encode()}
    for name, (old, new, _cells) in MUTATIONS.items():
        text = one(model, old, new)
        if name == 'case-insensitive':
            text = one(text, VALIDATION, 'true')
        result[name] = text.encode()
    return result


def manifest():
    return {'base': BASE, 'schema_sha256': hashlib.sha256((HERE / 'schema.json').read_bytes()).hexdigest(),
            'carriers': {name: hashlib.sha256(data).hexdigest() for name, data in carriers().items()},
            'links': [{'stab': name, 'case': cell, 'neighbor': 'same-object'}
                      for name, (_, _, cells) in MUTATIONS.items() for cell in cells]}


def main():
    source = manifest()
    (HERE / 'source.json').write_text(json.dumps(source, ensure_ascii=False, indent=2) + '\n')
    (HERE / 'stabs.tsv').write_text(''.join(f"{x['stab']}\t{x['case']}\t{x['neighbor']}\n" for x in source['links']))
    print('CARRIERS', len(source['carriers']), 'STABS', len(MUTATIONS), 'LINKS', len(source['links']))


if __name__ == '__main__':
    main()
