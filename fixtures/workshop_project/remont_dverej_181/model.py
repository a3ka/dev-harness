"""Исполняемый честный контроль: только disposable installation, не production."""
import re


def one(text, old, new):
    if text.count(old) != 1:
        raise RuntimeError('ANCHOR_NOT_UNIQUE ' + repr(old))
    return text.replace(old, new, 1)


# История настоящего Git; имена/OBJECT не являются подсказками ожидаемого rc.
INDEX = r'''
karta_index() {
    local root="$1" put="$2" tema faza rows nom blob telo
    karta_metadannye "$3"
    tema="$K193_TEMA"
    faza="$(karta_faza_puti "$put")"
    K193_POSLED_FAIL=''
    declare -gA K193_TEKST=() K193_BLOB=()
    [ -n "$tema" ] && [ "$K193_ROL" = critic ] || return 0
    rows="$(python3 - "$root" "${put%/*}/" "$faza" "$tema" <<'PY_INDEX_181'
import re
import subprocess
import sys
root, directory, phase, topic = sys.argv[1:]
def git(*args):
    return subprocess.check_output(['git', '-C', root, *args])
def ancestry(a, b):
    rc = subprocess.run(['git', '-C', root, 'merge-base', '--is-ancestor', a, b], capture_output=True).returncode
    if rc not in (0, 1):
        raise RuntimeError('GIT_ANCESTRY')
    return rc == 0
def in_phase(name):
    match = re.match(r'contracts-[0-9]+-v([0-9]+)', name.rsplit('/', 1)[-1])
    version = str(int(match[1])) if match else '1'
    return name.endswith('.md') and version == phase
# 204 И5: names before blob deduplication, exactly two history traversals.
# Raw log records enrich the name traversal with author/introduction evidence.
# A merge introduces a blob only if it differs from EVERY parent at that path.
paths, changes, authors, parent_counts = {}, {}, {}, {}
history = git('log', '--reverse', '--topo-order', '--full-history', '-m',
              '--no-renames', '--root', '--raw', '--no-abbrev', '-z',
              '--format=%x00COMMIT181%x00%H%x00%P%x00%an%x00',
              'HEAD', '--', directory)
for record in history.split(b'\0COMMIT181\0')[1:]:
    commit, parents, author, delta = record.split(b'\0', 3)
    authors[commit] = author
    parent_counts[commit] = max(1, len(parents.split()))
    fields = iter(delta.split(b'\0'))
    for field in fields:
        if not field.lstrip(b'\n').startswith(b':'):
            continue
        meta = field.strip().split()
        path = next(fields).decode()
        if not in_phase(path):
            continue
        paths[path] = None
        blob = meta[3].decode()
        if meta[4] != b'D':
            key = (commit, path, blob)
            changes[key] = changes.get(key, 0) + 1
origins = {}
for (commit, path, blob), count in changes.items():
    if count == parent_counts[commit]:
        origins.setdefault(blob, []).append(commit)
blobs = {}
objects = git('rev-list', '--objects', '--full-history', 'HEAD', '--', *paths) if paths else b''
seen = set()
for record in objects.splitlines():
    parts = record.split(b' ', 1)
    if len(parts) != 2 or not parts[1].endswith(b'.md'):
        continue
    blob = parts[0].decode()
    if blob in seen:
        continue
    seen.add(blob)
    raw = git('cat-file', '-p', blob).decode()
    records = [line for line in raw.splitlines() if line.startswith('СУД: ')]
    fields = [part.strip() for line in records for part in line[5:].split(';')]
    if 'предмет=' + topic not in fields or 'роль=critic' not in fields:
        continue
    call = next((re.match(r'вызов=([0-9]+)(?:[^0-9].*)?$', f) for f in fields if f.startswith('вызов=')), None)
    if not call or int(call[1]) == 0:
        continue
    number = str(int(call[1]))
    blobs.setdefault(number, {})[blob] = raw
for number, group in blobs.items():
    entries = list(group)
    selected = entries[0]
    if len(entries) > 1:
        valid = len(entries) == 2
        if valid:
            a, b = entries
            ca, cb = origins[a][0], origins[b][0]
            # Author name is the station's literal judge identity, never role-family.
            author_a = authors[ca]
            author_b = authors[cb]
            first_a, first_b = group[a].encode().split(b'\n', 1)[0], group[b].encode().split(b'\n', 1)[0]
            objects_a = [s for s in group[a].splitlines() if re.fullmatch(r'OBJECT=[0-9a-f]{40}', s)]
            objects_b = [s for s in group[b].splitlines() if re.fullmatch(r'OBJECT=[0-9a-f]{40}', s)]
            valid = (ca != cb and author_a == author_b and first_a == first_b
                     and len(objects_a) == len(objects_b) == 1 and objects_a == objects_b)
            if valid and ancestry(ca, cb):
                selected = b
            elif valid and ancestry(cb, ca):
                selected = a
            else:
                valid = False
        if not valid:
            print('неоднозначный вызов ' + number, end='')
            sys.exit(1)
    print(number + '\t' + selected)
PY_INDEX_181
)" || { printf '%s' "$rows"; return 1; }
    while IFS=$'\t' read -r nom blob; do
        [ -n "$nom" ] || continue
        telo="$(karta_tekst_bloha "$root" "$blob")" || { printf '%s' "$telo"; return 1; }
        # Public index output consumed by callers outside this library.
        # shellcheck disable=SC2034
        K193_BLOB[$nom]="$blob"
        K193_TEKST[$nom]="$telo"
        if [ "${telo%%$'\n'*}" = FAIL ]; then
            if [ -z "$K193_POSLED_FAIL" ] || [ "$nom" -gt "$K193_POSLED_FAIL" ]; then
                K193_POSLED_FAIL="$nom"
            fi
        fi
    done <<< "$rows"
}
'''

NORMALIZE = r'''consumer_author_matches() {
  [ "$1" = "$2" ] && return 0
  case "$1" in
    architect|implementer|orchestrator|critic|adversary|reviewer|arbiter|consultant)
      local suffix="${2#"$1"-}"
      [ "$suffix" != "$2" ] || return 1
      [[ "$suffix" =~ ^[A-Za-z0-9][A-Za-z0-9._-]*$ ]] ;;
    *) return 1 ;;
  esac
}
'''


def repair(name, data):
    text = data.decode()
    if name == 'lib_karta_sdachi.sh':
        start = text.index('karta_index() {')
        end = text.index('\nkarta_klass()', start)
        return (text[:start] + INDEX + text[end:]).encode()
    if name == 'done_contract.sh':
        return one(text, '          вызов)\n            token="${token%% *}"',
                   '          вызов)\n            token="${token#SANKCIJA }"\n            token="${token%% *}"').encode()
    if name == 'check_consumers.sh':
        text = one(text, 'zone_covers() {', NORMALIZE + '\nzone_covers() {')
        text = one(text, '[ "$za" = "$a" ] && [ "$zn" = "$m" ] || continue',
                   'consumer_author_matches "$za" "$a" && [ "$zn" = "$m" ] || continue')
        return one(text, '[ "$za" = "$a" ] || continue',
                   'consumer_author_matches "$za" "$a" || continue').encode()
    raise ValueError(name)


# Связи Н-39 исполняет probe.py; каждый мутант сохраняет соседний честный вход.
LINKS = {
    'map-old-refusal': ('map-linear-sdacha', 'map-single'),
    'map-any-author': ('map-other-judge', 'map-linear-karta'),
    'map-any-first': ('map-other-first', 'map-linear-karta'),
    'map-any-object': ('map-other-object', 'map-linear-karta'),
    'map-no-ancestry': ('map-parallel', 'map-linear-karta'),
    'map-nonstrict-ancestor': ('map-same-commit-karta-ba', 'map-linear-karta'),
    'map-old-content': ('map-linear-sdacha', 'map-single'),
    'map-ignore-last-fail': ('map-late-fail-empty-delta', 'map-linear-sdacha'),
    'map-normalize-first-line': ('map-first-crlf-lf-karta', 'map-first-crlf-equal-karta'),
    'done-old-parser': ('done-review-sankcija', 'done-review-numeric'),
    'done-ignore-number': ('done-review-conflict', 'done-review-sankcija'),
    'done-review-only': ('done-adversary-sankcija', 'done-review-sankcija'),
    'consumer-old-match': ('consumer-foreign-suffix', 'consumer-foreign-exact'),
    'consumer-out-only': ('consumer-own-priority', 'consumer-foreign-suffix'),
    'consumer-prefix': ('consumer-empty-suffix', 'consumer-foreign-suffix'),
    'consumer-no-range': ('consumer-after-done', 'consumer-foreign-suffix'),
    'consumer-any-zone': ('consumer-suffixed-zone-prefix', 'consumer-exact-suffixed-zone'),
}


def mutant(name, originals):
    if name.startswith('map-'):
        data = repair('lib_karta_sdachi.sh', originals['lib_karta_sdachi.sh'])
        text = data.decode()
        if name == 'map-old-refusal':
            return 'lib_karta_sdachi.sh', originals['lib_karta_sdachi.sh']
        if name == 'map-any-author':
            text = one(text, 'author_a == author_b and first_a == first_b', 'True and first_a == first_b')
        elif name == 'map-any-first':
            text = one(text, 'author_a == author_b and first_a == first_b', 'author_a == author_b and True')
        elif name == 'map-any-object':
            text = one(text, 'and len(objects_a) == len(objects_b) == 1 and objects_a == objects_b', 'and True')
        elif name == 'map-no-ancestry':
            text = one(text, 'if valid and ancestry(ca, cb):', 'if valid:')
        elif name == 'map-nonstrict-ancestor':
            text = one(text, 'ca != cb and author_a == author_b', 'author_a == author_b')
        elif name == 'map-old-content':
            text = one(text, 'selected = b\n            elif valid and ancestry(cb, ca):\n                selected = a',
                       'selected = a\n            elif valid and ancestry(cb, ca):\n                selected = b')
        elif name == 'map-ignore-last-fail':
            text = one(text, 'if [ "${telo%%$\'\\n\'*}" = FAIL ]; then', 'if false; then')
        elif name == 'map-normalize-first-line':
            text = one(text, "group[a].encode().split(b'\\n', 1)[0], group[b].encode().split(b'\\n', 1)[0]",
                       'group[a].splitlines()[0], group[b].splitlines()[0]')
        return 'lib_karta_sdachi.sh', text.encode()
    if name.startswith('done-'):
        data = repair('done_contract.sh', originals['done_contract.sh'])
        text = data.decode()
        if name == 'done-old-parser':
            return 'done_contract.sh', originals['done_contract.sh']
        if name == 'done-ignore-number':
            text = one(text, '[ "$call" = "$declared" ]', 'true')
        elif name == 'done-review-only':
            text = one(text, 'token="${token#SANKCIJA }"', '[ "$role" != review ] || token="${token#SANKCIJA }"')
        return 'done_contract.sh', text.encode()
    data = repair('check_consumers.sh', originals['check_consumers.sh'])
    text = data.decode()
    if name == 'consumer-old-match':
        return 'check_consumers.sh', originals['check_consumers.sh']
    if name == 'consumer-out-only':
        text = one(text, 'consumer_author_matches "$za" "$a" && [ "$zn" = "$m" ]', '[ "$za" = "$a" ] && [ "$zn" = "$m" ]')
    elif name == 'consumer-prefix':
        text = one(text, '[[ "$suffix" =~ ^[A-Za-z0-9][A-Za-z0-9._-]*$ ]]', 'true')
    elif name == 'consumer-any-zone':
        text = one(text, '    architect|implementer|orchestrator|critic|adversary|reviewer|arbiter|consultant)',
                   '    *)')
        text = one(text, '    *) return 1 ;;\n', '')
    elif name == 'consumer-no-range':
        text = one(text, 'if [ -n "$until" ]; then', 'if false; then')
    return 'check_consumers.sh', text.encode()
