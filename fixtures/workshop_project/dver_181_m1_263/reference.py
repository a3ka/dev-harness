"""263: narrow overlay on the actual pinned Bash library, never production."""


def one(text, old, new):
    if text.count(old) != 1:
        raise RuntimeError('ANCHOR_NOT_UNIQUE ' + repr(old))
    return text.replace(old, new, 1)


FIRST = '''            if [ "$pervaia_a" != "$pervaia_b" ]; then
                printf 'неоднозначный вызов %s' "$nom"; return 1
            fi
'''
# Existing equal-header M1 remains byte-exact. Only mixed decisions require
# file continuity, checked with real Git rename detection, not a second history walk.
TRANSITION = r'''            if [ "$pervaia_a" != "$pervaia_b" ]; then
                razl_pervykh=1
                case "$pervaia_a|$pervaia_b" in
                    'FAIL|accept'|'accept|FAIL') : ;;
                    *) printf 'неоднозначный вызов %s' "$nom"; return 1 ;;
                esac
            fi
            if [ "$razl_pervykh" = 1 ]; then
                local early late from to entry source target linked=0
                if [ "$vybrannyy" = "$b" ]; then
                    early="$ka" late="$kb" from="${blob_put[$a]}" to="${blob_put[$b]}"
                else
                    early="$kb" late="$ka" from="${blob_put[$b]}" to="${blob_put[$a]}"
                fi
                if [ "$from" = "$to" ]; then
                    linked=1
                else
                    # NUL-delimited raw paths: spaces/metacharacters remain data.
                    # No pathspec: restricting paths before rename detection can
                    # turn a rename into an unrelated add/delete pair.
                    while IFS= read -r -d '' entry; do
                        IFS= read -r -d '' source || break
                        case "$entry" in
                            R[0-9]*)
                                IFS= read -r -d '' target || break
                                if [ "$source" = "$from" ] && [ "$target" = "$to" ]; then linked=1; fi ;;
                            C[0-9]*) IFS= read -r -d '' target || break ;;
                        esac
                    done < <(git -C "$root" -c diff.renameLimit=0 diff --name-status -z \
                        --find-renames=50% "$early" "$late" --)
                fi
                [ "$linked" = 1 ] || { printf 'неоднозначный вызов %s' "$nom"; return 1; }
            fi
'''


def repair(data):
    text = data.decode()
    text = one(text, '    local -A blob_avtor=()\n',
               '    local -A blob_avtor=()\n    local -A blob_put=()\n')
    text = one(text, '                        blob_avtor[$dst]="${avtor[$kommit]}"\n',
               '                        blob_avtor[$dst]="${avtor[$kommit]}"\n                        blob_put[$dst]="$field"\n')
    text = one(text, FIRST, '')
    anchor = '''        else
            printf 'неоднозначный вызов %s' "$nom"; return 1
        fi
        # Публичный индекс'''
    text = one(text, anchor, TRANSITION + anchor)
    # Match the production decision lifetime: a flag belongs to ONE call.
    text = one(text, '    for nom in "${nom_poryadok[@]}"; do\n',
               '    local razl_pervykh=0\n    for nom in "${nom_poryadok[@]}"; do\n        razl_pervykh=0\n')
    # Keep the second plumbing walk, but use only object IDs from its output.
    # Raw NUL-delimited paths/provenance already came from the first walk.
    text = one(text, 'rev-list --objects --full-history HEAD -- "${puti[@]}"',
               'rev-list --objects --no-object-names --full-history HEAD -- "${puti[@]}"')
    text = one(text, '''        blob="${stroka%% *}"
        f="${stroka#* }"
        [ "$blob" != "$f" ] || continue      # объект без пути — не файл каталога
''', '''        blob="$stroka"
        f="${blob_put[$blob]:-}"
''')
    return text.encode()


# Н-39: executable bindings only. Each mutant must produce its exact wrong
# public result and leave a genuine neighboring input green.
LINKS = {
    'old-refusal': ('same-sdacha', 'single-sdacha', 'ambiguous'),
    'any-author': ('judge-karta', 'same-karta', 'green'),
    'any-object': ('object-karta', 'same-karta', 'green'),
    'missing-object': ('missing-karta', 'same-karta', 'green'),
    'duplicate-object': ('duplicate-karta', 'same-karta', 'green'),
    'any-ancestry': ('fork-karta', 'same-karta', 'green'),
    'nonstrict': ('same-commit-karta', 'same-karta', 'green'),
    'any-first': ('empty-karta', 'same-karta', 'green'),
    'normalize-cr': ('cr-karta', 'same-karta', 'green'),
    'any-file': ('copy-karta', 'rename-karta', 'green'),
    'no-rename': ('rename-karta', 'same-karta', 'ambiguous'),
    'keep-old': ('same-sdacha', 'single-sdacha', 'block2'),
    'ignore-last-fail': ('later-fail-empty-sdacha', 'same-sdacha', 'green'),
    'erase-earlier-call': ('prior-fail-empty-sdacha', 'same-sdacha', 'green'),
}

# Adv263a: bindings mirror the two faulty production branches, not output stubs.
# ASCII/direct-map and equal-only worlds are controls, not falsely "red" targets.
for _order in ('equal-then-changed', 'changed-and-equal'):
    for _door in ('karta', 'sdacha'):
        LINKS['carry-pair-flag-' + _order + '-' + _door] = (
            'multi-call-' + _order + '-' + _door,
            'multi-call-equal-only-' + _door, 'ambiguous')
for _mode in ('honest', 'hostile-ref'):
    for _door in ('karta', 'sdacha'):
        LINKS['lf-object-lines-' + _mode + '-' + _door] = (
            'history-' + _mode + '-lf-' + _door,
            'history-' + _mode + '-ascii-' + _door, 'missing')
LINKS['lf-object-lines-hostile-sdacha'] = (
    'history-hostile-lf-sdacha', 'history-hostile-ascii-sdacha', 'green')


def mutant(name, original):
    if name == 'old-refusal':
        return original
    text = repair(original).decode()
    if name == 'any-author':
        text = one(text, '|| [ "${blob_avtor[$a]}" != "${blob_avtor[$b]}" ]', '|| false')
    elif name == 'any-object':
        text = one(text, '[ "$object_a" != "$object_b" ]', 'false')
    elif name == 'missing-object':
        text = one(text, '[ -z "$object_a" ] || [ -z "$object_b" ]', 'false')
    elif name == 'duplicate-object':
        text = one(text, '[ "$schyot" -eq 1 ] || return 1', '[ "$schyot" -ge 1 ] || return 1')
    elif name == 'any-ancestry':
        text = one(text, 'if git -C "$root" merge-base --is-ancestor "$ka" "$kb"; then', 'if true; then')
    elif name == 'nonstrict':
        text = one(text, 'if [ "$ka" = "$kb" ]; then', 'if false; then')
    elif name == 'any-first':
        text = one(text, "                    *) printf 'неоднозначный вызов %s' \"$nom\"; return 1 ;;",
                   '                    *) : ;;')
    elif name == 'normalize-cr':
        text = one(text, '            if [ "$pervaia_a" != "$pervaia_b" ]; then',
                   '            pervaia_a="${pervaia_a%$\'\\r\'}"\n            pervaia_b="${pervaia_b%$\'\\r\'}"\n            if [ "$pervaia_a" != "$pervaia_b" ]; then')
    elif name == 'any-file':
        text = one(text, '[ "$linked" = 1 ] ||', 'true ||')
    elif name == 'no-rename':
        text = one(text, 'if [ "$source" = "$from" ] && [ "$target" = "$to" ]; then linked=1; fi', ':')
    elif name == 'keep-old':
        text = one(text, '        K193_TEKST[$nom]="${blob_teksta[$vybrannyy]}"',
                   '        if [ "${#bloby[@]}" = 2 ]; then\n            if [ "$vybrannyy" = "$a" ]; then vybrannyy="$b"; else vybrannyy="$a"; fi\n        fi\n        K193_TEKST[$nom]="${blob_teksta[$vybrannyy]}"')
    elif name == 'ignore-last-fail':
        text = one(text, '    [ -n "$K193_POSLED_FAIL" ] || return 0', '    return 0')
    elif name == 'erase-earlier-call':
        text = one(text, '    [ -n "$K193_POSLED_FAIL" ] || return 0',
                   '    if [ -n "${K193_TEKST[2]:-}" ] && [ "${K193_TEKST[2]%%$\'\\n\'*}" = accept ]; then return 0; fi\n    [ -n "$K193_POSLED_FAIL" ] || return 0')
    elif name.startswith('carry-pair-flag-'):
        text = one(text, '        razl_pervykh=0\n', '')
    elif name.startswith('lf-object-lines-'):
        # Restore the exact a3108cf7d representation/filter branch: rev-list
        # prints LF paths as physical lines; the .md filter silently loses them.
        text = one(text, 'rev-list --objects --no-object-names --full-history',
                   'rev-list --objects --full-history')
        text = one(text, '''        blob="$stroka"
        f="${blob_put[$blob]:-}"
''', '''        blob="${stroka%% *}"
        f="${stroka#* }"
        [ "$blob" != "$f" ] || continue
''')
    else:
        raise ValueError(name)
    return text.encode()
