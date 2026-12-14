#!/usr/bin/env python3
"""255: pinned production + one addressed extension; mutations and links in one source."""
import hashlib
import json
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BASE = '230fe1d33ca97be500be5edb95d88c6297a0cbe6'


def blob(path):
    text = subprocess.run(['git', '-C', str(ROOT), 'show', BASE + ':' + path],
                          capture_output=True, check=True).stdout.decode()
    if path == 'scripts/done_contract.sh':
        # Normative references follow R-0934; executable baseline stays pinned.
        text = text.replace('224/3 И4', '224/4 И4').replace('231/2 И4', '231/3 И4')
    return text


def one(text, old, new):
    if text.count(old) != 1:
        raise RuntimeError('ANCHOR ' + repr(old[:80]) + ': ' + str(text.count(old)))
    return text.replace(old, new)


# Extra TSV columns have closed alphabets from the canonical JSON Schema.
OLD_ROWS = "[.blob, .call] | @tsv"
NEW_ROWS = '[.blob, .call, (.kind // "legacy"), (.carrier // "-"), (.role // "-")] | @tsv'
OLD_LOOKUP = "'$1 == b {print $2; exit}'"
NEW_LOOKUP = "'$1 == b && $3 == \"legacy\" {print $2; exit}'"
INSERT = '''            # 255: only a canonical conflicting number, named call form and
            # an exact published opt-in entry. Keep the denominator untouched.
            if [[ "$token" =~ ^([1-9][0-9]*)(/([1-9][0-9]*))?$ ]] \\
               && { [ "$explicit" -eq 1 ] || [ "$legacy" -eq 1 ]; } \\
               && [ "${BASH_REMATCH[1]}" != "$declared" ]; then
              _numeric_call="${BASH_REMATCH[1]}"
              _numeric_den="${BASH_REMATCH[3]}"
              [ "${#_numeric_call}" -le 9 ] && [ "${#_numeric_den}" -le 9 ] \\
                || die "done: VERDICT_ROUND_CONFLICT: $role: $f"
              _load_registry
              _numeric_blob="$(git -C "$ROOT" rev-parse --verify --quiet "HEAD:$f" 2>/dev/null || true)"
              _numeric_override="$(printf '%s\\n' "$_registry_rows" | awk -F'\\t' \\
                -v b="$_numeric_blob" -v p="$f" -v r="$role" -v c="$declared" \\
                '$1 == b && $2 == c && $3 == "numeric-conflict" && $4 == p && $5 == r {print $2; exit}')"
              [ -n "$_numeric_override" ] || die "done: VERDICT_ROUND_CONFLICT: $role: $f"
              token="$_numeric_override${_numeric_den:+/$_numeric_den}"
            fi
'''
ANCHOR = '            if ! [[ "$token" =~ ^([1-9][0-9]*)(/([1-9][0-9]*))?$ ]]; then\n'
MATCH = '$1 == b && $2 == c && $3 == "numeric-conflict" && $4 == p && $5 == r'
VALIDATE = '  VALIDATE_STD_PINS="$__root/ops/server/validators.tsv" bash "$SELF_DIR/validate_std.sh" json "$__schema" "$__file" >/dev/null 2>&1 || return 0'
MUTATIONS = {
    'ignore-blob': (MATCH, MATCH.replace('$1 == b && ', ''), ['wrong-blob']),
    'path-instead-blob': (MATCH, MATCH.replace('$1 == b', '$4 == p'), ['changed-byte']),
    'any-call': (MATCH, MATCH.replace('$2 == c && ', ''), ['wrong-call']),
    'substitute-name-call': ('token="$_numeric_override${_numeric_den:+/$_numeric_den}"',
                             'token="$declared${_numeric_den:+/$_numeric_den}"', ['wrong-call']),
    'ignore-carrier': (MATCH, MATCH.replace(' && $4 == p', ''), ['wrong-path']),
    'ignore-role': (MATCH, MATCH.replace(' && $5 == r', ''), ['wrong-role']),
    'all-numeric': ('[ -n "$_numeric_override" ] || die "done: VERDICT_ROUND_CONFLICT: $role: $f"',
                    '_numeric_override="$declared"', ['no-record']),
    'legacy-entry-numeric': (MATCH, MATCH.replace('$3 == "numeric-conflict"', '($3 == "numeric-conflict" || $3 == "legacy")').replace(' && $4 == p && $5 == r', ''), ['legacy-entry']),
    'skip-schema': (VALIDATE, '  : # defective: no schema', ['missing-owner', 'unknown-kind-field']),
    'worktree-registry': ('git -C "$__root" show "$__commit:registry/karta-exceptions.json" > "$__file" 2>/dev/null || return 0',
                          'cat "$__root/registry/karta-exceptions.json" > "$__file" 2>/dev/null || return 0', ['worktree-record']),
    'subject-registry': ('git -C "$__root" show "$__commit:registry/karta-exceptions.json" > "$__file" 2>/dev/null || return 0',
                         'git -C "$ROOT" show "HEAD:registry/karta-exceptions.json" > "$__file" 2>/dev/null || return 0', ['subject-record']),
    'no-extension': (INSERT, '', ['hit-review', 'hit-adversary', 'explicit-review']),
    'duplicate-blob': ('  [ "$__dups" -eq 0 ] || _registry_rows=\'\'', '  : # defective: duplicates', ['duplicate-blob']),
    'duplicate-json-key': ('  python3 -B - "$__file" <<\'PY_247_REGISTRY_KEYS\' >/dev/null 2>&1 || return 0',
                           '  : <<\'PY_247_REGISTRY_KEYS\'', ['duplicate-key']),
}


def schema():
    data = json.loads(blob('registry/karta-exceptions.schema.json'))
    entry = data['properties']['exceptions']['items']
    entry['properties'].update({
        'kind': {'const': 'numeric-conflict'},
        'carrier': {'type': 'string', 'minLength': 1,
                    'pattern': '^[A-Za-z0-9_./-]+$',
                    'not': {'pattern': '(^/|(^|/)\\.\\.?(/|$)|[^A-Za-z0-9_./-])'}},
        'role': {'enum': ['review', 'adversary']},
    })
    entry['allOf'] = [
        {'if': {'required': ['kind']},
         'then': {'required': ['carrier', 'role'], 'not': {'required': ['map']}},
         'else': {'not': {'anyOf': [{'required': ['carrier']}, {'required': ['role']}]}}}
    ]
    return json.dumps(data, ensure_ascii=False, indent=2) + '\n'


def reference():
    text = blob('scripts/done_contract.sh')
    text = one(text, OLD_ROWS, NEW_ROWS)
    text = one(text, OLD_LOOKUP, NEW_LOOKUP)
    text = one(text, ANCHOR, INSERT + ANCHOR)
    return one(text, '#!/usr/bin/env bash\n',
               '#!/usr/bin/env bash\n# shellcheck disable=SC2030,SC2031,SC2034,SC2295,SC1010\n')


def main():
    from probe import CASES
    model = reference()
    carriers = {'model/done_contract.sh': model.encode(),
                'model/karta-exceptions.schema.json': schema().encode()}
    links = []
    for name, (old, new, cells) in MUTATIONS.items():
        path = 'stabs/' + name + '/done_contract.sh'
        mutated = one(model, old, new)
        if name == 'any-call':
            # Ignoring the recorded call is observable only if the downstream
            # legacy comparison is also fed the name, not the rejected value.
            mutated = one(mutated, 'token="$_numeric_override${_numeric_den:+/$_numeric_den}"',
                          'token="$declared${_numeric_den:+/$_numeric_den}"')
        elif name == 'substitute-name-call':
            mutated = one(mutated, MATCH, MATCH.replace('$2 == c && ', ''))
        carriers[path] = mutated.encode()
        for cell in cells:
            if cell not in CASES:
                raise RuntimeError('UNKNOWN_CASE ' + cell)
            links.append({'stab': path, 'case': cell})
    for path, data in carriers.items():
        dest = HERE / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(data)
    (HERE / 'source.json').write_text(json.dumps({
        'base': BASE, 'kletki': len(CASES),
        'nositeli': {p: hashlib.sha256(d).hexdigest() for p, d in carriers.items()},
        'stab_vhod': links}, indent=2) + '\n')
    (HERE / 'stabs.tsv').write_text(''.join(x['stab'] + '\t' + x['case'] + '\n' for x in links))
    print('NOSITELI', len(carriers), 'STABY', len(MUTATIONS), 'SVJAZI', len(links))


if __name__ == '__main__':
    main()
