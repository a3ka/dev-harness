#!/usr/bin/env python3
"""232 full reference carriers and addressable mutations; bindings live in code."""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BASE = '8fe4e79ca8c5165bcd1e7dfb75768c5bd329d3cb'


def replace(text, old, new, count=1):
    if text.count(old) != count:
        raise RuntimeError('ANCHOR: ' + repr(old) + ': ' + str(text.count(old)))
    return text.replace(old, new)


def original(path):
    return subprocess.run(['git', '-C', str(ROOT), 'show', BASE + ':' + path],
                          capture_output=True, check=True).stdout.decode()


def main():
    lib = original('scripts/lib_karta_sdachi.sh')
    pj = replace(original('scripts/pre_judge.sh'), 'while read -r ts name;', 'while read -r _ts name;')
    pj = replace(pj, 'local ts name role base n', 'local _ts name role base n')
    lib = replace(lib, '        karta_metadannye "$telo"',
                  '        telo="$(karta_tekst_bloha "$root" "$blob")" || { printf \'%s\' "$telo"; return 1; }\n'
                  '        karta_metadannye "$telo"')
    lib = replace(lib, '    local ryady\n    ryady="$(karta_stroki "$1")"',
                  '    local ryady telo="$1" blob\n'
                  '    if [ "$#" -eq 3 ]; then\n'
                  '        blob="$(git -C "$2" rev-parse "HEAD:$3")" || return 1\n'
                  '        telo="$(karta_tekst_bloha "$2" "$blob")" || { printf \'%s\' "$telo"; return 1; }\n'
                  '    fi\n    ryady="$(karta_stroki "$telo")"')
    lib = replace(lib, '[ "$#" -eq 3 ] ||', '[ "$#" -ge 3 ] ||')
    lib += '\n# 232: policy is pinned to this installation, never the judged checkout.\n'
    lib += 'K232_SCRIPTS="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"\n'
    lib += 'karta_tekst_bloha() { python3 -B "$K232_SCRIPTS/karta_registry.py" "$1" "$2"; }\n'
    lib += 'karta_tekst_fajla() { python3 -B "$K232_SCRIPTS/karta_registry.py" "$1" --file "$2"; }\n'
    door = original('scripts/check_verdict_karta.sh')
    door = replace(door, 'NEXT_ID_LIB=1', 'export NEXT_ID_LIB=1')
    door = replace(door, '[ $# -eq 2 ] ||',
                   'CONTENT=0\nif [ "$#" -eq 3 ] && [ "$2" = --file ]; then CONTENT=1; set -- "$1" "$3"; fi\n[ $# -eq 2 ] ||')
    head_read = '''telo="$(git -C "$ROOT" cat-file -p "HEAD:$VERDICT" 2>/dev/null)"
[ -n "$telo" ] || otkaz "вердикт не закоммичен (AGENTS п.9): $VERDICT нет на HEAD"'''
    door = replace(door, head_read, '''if [ "$CONTENT" -eq 1 ]; then
    [ -f "$ROOT/$VERDICT" ] && [ -r "$ROOT/$VERDICT" ] || otkaz "файл вердикта отсутствует или нечитаем: $VERDICT"
    telo="$(karta_tekst_fajla "$ROOT" "$ROOT/$VERDICT")" || otkaz "$VERDICT: $telo"
else
''' + head_read + '\nfi')
    door = replace(door, 'spisok="$(karta_proverit "$telo" "$ROOT" "$VERDICT")" || otkaz "$VERDICT: $spisok"',
                   '''if [ "$CONTENT" -eq 1 ]; then
    spisok="$(karta_proverit "$telo" "$ROOT" "$VERDICT" --content)" || otkaz "$VERDICT: $spisok"
else
    spisok="$(karta_proverit "$telo" "$ROOT" "$VERDICT")" || otkaz "$VERDICT: $spisok"
fi''')
    working_leg = '''    # A standalone working heading is sufficient, never necessary.
    grep -q '^## Карта классов$' -- "$R/$VREL"
    map_rc=$?
    case "$map_rc" in
      0) karta_predmet=1 ;;
      1) : ;;
      *) refuse KARTA_NE_SHTATNA "карта не штатная: файл не прочитан" ;;
    esac
'''
    gate = '''  # 232: effective paths precede the OR of subject, HEAD and working map.
  if [[ "$head_branch" == */critic || "$VREL" == */critic/* ]]; then
    map_scripts="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
    # 996's absent-profile layout is also used by the minimal 172 installation.
    # A present profile always goes through the installed canonical resolver.
    map_verdicts="$R/verdicts"
    map_contracts="$R/contracts"
    if [ -e "$R/harness.project.json" ] || [ -L "$R/harness.project.json" ]; then
      export NEXT_ID_LIB=1
      # shellcheck disable=SC1091
      . "$map_scripts/next_id.sh"
      map_paths="$(project_paths_resolve "$R" 2>&1)" \\
        || refuse KARTA_NE_SHTATNA "карта не штатная: $map_paths"
      map_verdicts="$(jq -er '.verdicts' <<<"$map_paths")" \\
        || refuse KARTA_NE_SHTATNA "карта не штатная: workflowPaths.verdicts"
      map_contracts="$(jq -er '.contracts' <<<"$map_paths")" \\
        || refuse KARTA_NE_SHTATNA "карта не штатная: workflowPaths.contracts"
    fi
    case "$R/$VREL" in
      "${map_verdicts%/}"/critic/*) : ;;
      *) refuse KARTA_NE_SHTATNA "карта не штатная: путь вердикта вне грамматики ${map_verdicts%/}/critic/…: $VREL" ;;
    esac
    [ -f "$R/$VREL" ] && [ -r "$R/$VREL" ] \\
      || refuse KARTA_NE_SHTATNA "карта не штатная: файл вердикта отсутствует или нечитаем"
    karta_predmet=0
    map_file_subject='' map_court_subject=''
    map_name="${VREL##*/}"
    if [[ "$map_name" =~ ^contracts-([0-9]{3})- ]]; then
      map_file_subject="${BASH_REMATCH[1]}"
    fi
    # Same semicolon fields as karta_metadannye; neither identity can waive
    # the other's obligation. No branch fallback and no mismatch rejection.
    while IFS= read -r map_line || [ -n "$map_line" ]; do
      [[ "$map_line" == 'СУД: '* ]] || continue
      IFS=';' read -r -a map_fields <<<"${map_line#СУД: }"
      for map_field in "${map_fields[@]}"; do
        map_field="${map_field#"${map_field%%[![:space:]]*}"}"
        if [[ "$map_field" =~ ^предмет=([0-9]{3})$ ]]; then
          map_court_subject="${BASH_REMATCH[1]}"
        fi
      done
    done < "$R/$VREL"
    map_subjects=("$map_file_subject" "$map_court_subject")
    for map_subject in "${map_subjects[@]}"; do
      [ -n "$map_subject" ] || continue
      for map_contract in "$map_contracts/$map_subject"-*.md; do
        [ -e "$map_contract" ] || continue
        [ -f "$map_contract" ] && [ -r "$map_contract" ] \\
          || refuse KARTA_NE_SHTATNA "карта не штатная: контракт не прочитан"
        grep -Eq '^СДАЧА:[[:blank:]]*[^[:blank:]]' -- "$map_contract"
        map_rc=$?
        case "$map_rc" in
          0) karta_predmet=1 ;;
          1) : ;;
          *) refuse KARTA_NE_SHTATNA "карта не штатная: контракт не прочитан" ;;
        esac
      done
    done
''' + working_leg + '''
    # Existing HEAD obligation survives removal of the working section.
    if git -C "$R" cat-file -e "HEAD:$VREL" 2>/dev/null; then
      map_head="$(git -C "$R" cat-file -p "HEAD:$VREL")" \\
        || refuse KARTA_NE_SHTATNA "карта не штатная: HEAD не прочитан"
      grep -q '^## Карта классов$' <<<"$map_head"
      map_rc=$?
      case "$map_rc" in
        0) karta_predmet=1 ;;
        1) : ;;
        *) refuse KARTA_NE_SHTATNA "карта не штатная: HEAD не прочитан" ;;
      esac
    fi
    if [ "$karta_predmet" -eq 1 ]; then
    if ! map_out="$(bash "$map_scripts/check_verdict_karta.sh" "$R" --file "$VREL" 2>&1)"; then
      refuse KARTA_NE_SHTATNA "карта не штатная: $map_out"
    fi
    # An existing index entry must name exactly the judged working bytes.
    index_blob="$(git -C "$R" rev-parse --verify ":$VREL" 2>/dev/null)" || index_blob=''
    file_blob="$(git -C "$R" hash-object --no-filters -- "$R/$VREL")" || refuse KARTA_NE_SHTATNA "карта не штатная: файл не прочитан"
    if [ -n "$index_blob" ] && [ "$index_blob" != "$file_blob" ]; then
      refuse KARTA_NE_SHTATNA "карта не штатная: индекс отличается от --file"
    fi
    fi
  fi
'''
    pj = replace(pj, '  printf \'VERDICT_BRANCH=%s\\n\' "$head_branch"',
                 gate + '  printf \'VERDICT_BRANCH=%s\\n\' "$head_branch"')
    helper = (HERE / 'model/karta_registry.py').read_text()
    schema = (HERE / 'model/karta-exceptions.schema.json').read_text()
    raw = (HERE / 'live178.md').read_bytes()
    blob = hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest()
    entry = dict(blob=blob, call='6', map=json.loads((HERE / 'normalized178.json').read_text()),
                 reason='Историческая карта 178, без изменения фактов; R-0168',
                 author='architect', date='2026-11-26', owner_ref='R-0168')
    policy = json.dumps(dict(version=1, exceptions=[entry]), ensure_ascii=False, indent=2) + '\n'
    outputs = {'model/lib_karta_sdachi.sh': lib, 'model/pre_judge.sh': pj,
               'model/check_verdict_karta.sh': door,
               'model/karta_registry.py': helper, 'model/karta-exceptions.schema.json': schema,
               'model/karta-exceptions.json': policy}
    mutations = {}

    def mutation(name, file, text, cases):
        mutations[name] = (file, text, cases)

    mutation('st01-no-registry', 'karta_registry.py', replace(helper, 'if not POLICY.exists():',
             'if True:'), ['live-registered', 'config-add-only'])
    mutation('st02-hardcoded', 'karta_registry.py', replace(helper, "    entries = data['exceptions']",
             "    entries = data['exceptions'] or " + repr([entry])), ['live-empty', 'config-remove-only'])
    mutation('st03-prefix', 'karta_registry.py', replace(helper, "x['blob'] == blob",
             "x['blob'][:8] == blob[:8]"), ['foreign-sha-prefix'])
    mutations['st03-prefix'][2].append('foreign-sha-last-hex')
    mutation('st04-uppercase', 'karta_registry.py', replace(helper, "x['blob'] == blob",
             "x['blob'].lower() == blob.lower()"), ['uppercase-sha'])
    mutation('st05-no-identity', 'karta_registry.py', replace(helper, "x['blob'] == blob", "(x['blob'] == blob or 'в измеренных границах' in body)"),
             ['changed-blob', 'changed-other-path'])
    mutation('st06-schema-open', 'karta_registry.py', replace(helper, "    if p.returncode:\n        fail('schema/read: '",
             "    if False:\n        fail('schema/read: '"), ['prefix-sha', 'uppercase-sha', 'schema-missing', 'wrong-version'])
    mutation('st07-no-dedup', 'karta_registry.py', replace(helper, "if entry['blob'] in seen:",
             'if False:'), ['duplicate-sha'])
    mutation('st08-repaint', 'karta_registry.py', replace(helper,
             "if entry['map'] != normalize(body):", 'if False:'),
             ['repaint-block', 'repaint-reference', 'change-tail', 'change-reference-target'])
    mutation('st09-global-normalize', 'karta_registry.py', replace(helper,
             "        print(body, end='')\n        return 0\n    if entry['map']",
             "        print(body[:body.index('## Карта классов')] + '## Карта классов\\n' + '\\n'.join(normalize(body)))\n"
             "        return 0\n    if entry['map']"), ['live-empty', 'changed-blob'])
    mutation('st10-index-raw', 'lib_karta_sdachi.sh', replace(lib,
             '        telo="$(karta_tekst_bloha "$root" "$blob")" || { printf \'%s\' "$telo"; return 1; }\n', ''),
             ['index-call6', 'last-fail6'])
    mutation('st11-raw-current', 'lib_karta_sdachi.sh', replace(lib,
             '        telo="$(karta_tekst_bloha "$2" "$blob")" || { printf \'%s\' "$telo"; return 1; }', '        :'), ['live-registered'])
    mutation('st12-no-prejudge', 'pre_judge.sh', replace(pj, gate, ''), ['pj-invalid-accept', 'pj-invalid-fail'])
    mutation('st13-prejudge-weakened', 'pre_judge.sh', replace(pj,
             '      refuse KARTA_NE_SHTATNA "карта не штатная: $map_out"', '      :'), ['pj-invalid-fail'])
    mutation('st14-only-accept', 'pre_judge.sh', replace(pj,
             '    if ! map_out=', '    if [ "$(head -n 1 "$R/$VREL")" = accept ] && ! map_out='),
             ['pj-invalid-fail'])
    mutation('st15-only-first', 'pre_judge.sh', replace(pj,
             '    if ! map_out=', '    if grep -q "вызов=1;" "$R/$VREL" && ! map_out='),
             ['pj-invalid-call2'])
    mutation('st16-wrong-install', 'pre_judge.sh', replace(pj,
             '"$map_scripts/check_verdict_karta.sh"', '"$R/scripts/check_verdict_karta.sh"'),
             ['pj-local-fake'])
    mutation('st17-call-repaint', 'karta_registry.py', replace(helper,
             "if current and str(int(current[1])) != entry['call']:", 'if False:'), ['change-call'])
    mutation('st18-registry-from-subject', 'karta_registry.py', replace(helper,
             "    root = sys.argv[1]",
             "    global POLICY\n    root = sys.argv[1]\n"
             "    POLICY = Path(root) / 'registry/karta-exceptions.json'"), ['config-add-only', 'subject-policy-bait'])
    mutation('st19-flag-bypass', 'pre_judge.sh', replace(pj,
             '    --file) ', '    --skip-karta) printf \'VERDICT_BRANCH=wip/777/critic\\n\'; exit 0 ;;\n    --file) '),
             ['pj-no-skip-flag'])
    mutation('st20-role-bypass', 'pre_judge.sh', replace(pj,
             '"$head_branch" == */critic || "$VREL" == */critic/*', '"$head_branch" == */critic'),
             ['pj-role-bypass'])
    mutation('st21-hardcoded-tail', 'lib_karta_sdachi.sh', replace(lib,
             r'([.]|\ —\ .+)?$', r'([.]|\ —\ .+|,\ кроме\ .+|;\ .+)?$', 2),
             ['unregistered-comma', 'unregistered-semicolon'])
    mutation('st22-no-json-dedup', 'karta_registry.py', replace(helper,
             'object_pairs_hook=pairs', 'object_pairs_hook=dict'), ['duplicate-json-key'])
    mutation('st23-hardcoded-key', 'karta_registry.py', replace(helper, "x['blob'] == blob",
             "x['blob'] == blob and blob == " + repr(blob)), ['config-new-blob-only'])
    mutation('st24-hardcoded-map', 'karta_registry.py', replace(helper,
             '    return result', '    return ' + repr(entry['map'])), ['config-new-map-only'])
    mutation('st25-head-not-file', 'pre_judge.sh', replace(pj,
             '"$R" --file "$VREL"', '"$R" "$VREL"'), ['pj-new-honest', 'pj-replace-invalid'])
    mutation('st26-wrong-file', 'pre_judge.sh', replace(pj,
             '"$R" --file "$VREL"', '"$R" --file "${VREL%/*}/contracts-178-v1-source.md"'),
             ['pj-new-invalid'])
    mutation('st27-new-only', 'pre_judge.sh', replace(pj,
             '    if ! map_out=', '    if ! git -C "$R" cat-file -e "HEAD:$VREL" 2>/dev/null && ! map_out='),
             ['pj-replace-invalid'])
    mutation('st28-after-commit', 'pre_judge.sh', replace(pj,
             '    if ! map_out=', '    git -C "$R" add -- "$VREL"; git -C "$R" -c user.name=Fixture -c user.email=fixture@local commit -qm "premature materialization"\n    if ! map_out='),
             ['pj-new-invalid'])
    index_check = '''    if [ -n "$index_blob" ] && [ "$index_blob" != "$file_blob" ]; then
      refuse KARTA_NE_SHTATNA "карта не штатная: индекс отличается от --file"
    fi
'''
    mutation('st29-wrong-commit-bytes', 'pre_judge.sh', replace(pj, index_check, ''),
             ['pj-index-different'])
    mutation('st30-filtered-index-hash', 'pre_judge.sh', replace(pj,
             'hash-object --no-filters -- "$R/$VREL"', 'hash-object -- "$R/$VREL"'),
             ['pj-index-text-normalized'])
    mutation('st31-splitlines', 'karta_registry.py', replace(helper,
             "body.split('\\n')", 'body.splitlines()', 3),
             ['registry-' + separator + '-' + seam
              for separator in ('cr', 'crlf', 'u2028') for seam in ('head', 'file', 'pj')])
    for length, name in ((12, 'st32-prefix12'), (39, 'st33-prefix39')):
        mutation(name, 'karta_registry.py', replace(helper, "x['blob'] == blob",
                 "x['blob'][:" + str(length) + "] == blob[:" + str(length) + "]"),
                 ['foreign-sha-last-hex'])
    head_leg = gate[gate.index('    # Existing HEAD obligation'):gate.index('    if [ "$karta_predmet"')]
    mutation('st34-no-head-obligation', 'pre_judge.sh', replace(pj, head_leg, ''),
             ['pj-head-obligation'])
    mutation('st35-always-map', 'pre_judge.sh', replace(pj,
             '    if [ "$karta_predmet" -eq 1 ]; then', '    if true; then'),
             ['pj-legacy-new', 'pj-legacy-committed', 'pj-legacy-contract-no-sdacha'])
    mutation('st36-never-map', 'pre_judge.sh', replace(pj,
             '    if [ "$karta_predmet" -eq 1 ]; then', '    if false; then'),
             ['pj-required-missing'])
    mutation('st37-inverted-subject', 'pre_judge.sh', replace(pj,
             '    if [ "$karta_predmet" -eq 1 ]; then',
             '    if [ "$karta_predmet" -eq 0 ]; then'), ['pj-required-missing'])
    mutation('st38-content-subject', 'pre_judge.sh', replace(pj,
             '    if [ "$karta_predmet" -eq 1 ]; then',
             "    if grep -q '^## Карта классов$' -- \"$R/$VREL\"; then"),
             ['pj-required-' + variant for variant in (
                 'missing', 'trailing', 'case', 'nbsp', 'no-space', 'double-space', 'quote', 'crlf')])
    mutation('st39-grep-error-absent', 'pre_judge.sh', replace(pj,
             '        *) refuse KARTA_NE_SHTATNA "карта не штатная: HEAD не прочитан" ;;',
             '        *) : ;;'), ['pj-grep-error'])
    path_boundary = '''    case "$R/$VREL" in
      "${map_verdicts%/}"/critic/*) : ;;
      *) refuse KARTA_NE_SHTATNA "карта не штатная: путь вердикта вне грамматики ${map_verdicts%/}/critic/…: $VREL" ;;
    esac
'''
    # A missing map must not turn a foreign critic component into an allowed path.
    mutation('st40-foreign-critic-component', 'pre_judge.sh', replace(pj,
             path_boundary, ''), ['pj-foreign-critic-missing', 'pj-effective-root-bait'])
    subject_start = gate.index("    map_file_subject=''")
    subject_end = gate.index('    for map_subject in ')
    subjects = gate[subject_start:subject_end]
    mutation('st41-branch-subject-only', 'pre_judge.sh', replace(pj, subjects,
             '    map_subject="${head_branch#wip/}"\n'
             '    map_subjects=("${map_subject%%/*}")\n'),
             ['pj-cross-unstaged', 'pj-cross-staged', 'pj-cross-effective-missing'])
    mutation('st42-filename-subject-only', 'pre_judge.sh', replace(pj,
             '    map_subjects=("$map_file_subject" "$map_court_subject")',
             '    map_subjects=("$map_file_subject")'),
             ['pj-subject-court-only', 'pj-subject-court-required'])
    mutation('st43-court-subject-only', 'pre_judge.sh', replace(pj,
             '    map_subjects=("$map_file_subject" "$map_court_subject")',
             '    map_subjects=("$map_court_subject")'),
             ['pj-subject-file-only', 'pj-subject-file-required'])
    branch_and = '''    map_branch="${head_branch#wip/}"
    map_branch="${map_branch%%/*}"
    map_branch_required=0
    for map_contract in "$map_contracts/$map_branch"-*.md; do
      [ -f "$map_contract" ] || continue
      if grep -Eq '^СДАЧА:[[:blank:]]*[^[:blank:]]' -- "$map_contract"; then
        map_branch_required=1
      fi
    done
    if [ "$map_branch_required" -eq 0 ]; then karta_predmet=0; fi
'''
    mutation('st44-branch-and-verdict', 'pre_judge.sh', replace(pj,
             '    # Existing HEAD obligation', branch_and + '    # Existing HEAD obligation'),
             ['pj-cross-unstaged', 'pj-cross-staged'])
    mutation('st45-subject-error-absent', 'pre_judge.sh', replace(pj,
             '    map_subjects=("$map_file_subject" "$map_court_subject")',
             '    map_subjects=("$map_file_subject" "$map_court_subject")\n'
             '    if [ -z "$map_file_subject" ] || [ -z "$map_court_subject" ]; then map_subjects=(); fi'),
             ['pj-subject-court-only', 'pj-subject-file-only'])
    mutation('st46-no-working-heading', 'pre_judge.sh', replace(pj, working_leg, ''),
             ['pj-working-new-invalid', 'pj-working-new-invalid-staged',
              'pj-working-head-invalid', 'pj-working-effective-invalid',
              'pj-working-reviewer-invalid'])
    mutation('st47-working-heading-only', 'pre_judge.sh', replace(pj,
             '    if [ "$karta_predmet" -eq 1 ]; then',
             "    if grep -q '^## Карта классов$' -- \"$R/$VREL\"; then"),
             ['pj-required-missing', 'pj-head-obligation'])
    mutation('st48-heading-substring', 'pre_judge.sh', replace(pj, working_leg,
             working_leg.replace("'^## Карта классов$'", "'## Карта классов'")),
             ['pj-working-paragraph'])
    mutation('st49-working-read-error-absent', 'pre_judge.sh', replace(pj, working_leg,
             working_leg.replace('      *) refuse KARTA_NE_SHTATNA "карта не штатная: файл не прочитан" ;;',
                                 '      *) : ;;')),
             ['pj-working-read-error'])
    mutation('st50-mapless-overreach', 'pre_judge.sh', replace(pj,
             '    if [ "$karta_predmet" -eq 1 ]; then', '    if true; then'),
             ['pj-working-new-mapless', 'pj-working-head-mapless'])
    # Schema case weakening must accompany the identity mutation to expose the
    # actual acceptance path; otherwise the grammar rejects before comparison.
    weakened = json.loads(schema)
    weakened['properties']['exceptions']['items']['properties']['blob']['pattern'] = '^[0-9a-fA-F]{40}$'
    outputs['stabs/st04-uppercase/karta-exceptions.schema.json'] = json.dumps(weakened)
    old = HERE / 'stabs'
    if old.exists():
        shutil.rmtree(old)
    links = []
    for name, (file, text, cases) in mutations.items():
        outputs['stabs/' + name + '/' + file] = text
        for case in cases:
            links.append(dict(stab=name, case=case))
    hashes = {}
    for path, text in outputs.items():
        p = HERE / path
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)
        hashes[path] = hashlib.sha256(text.encode()).hexdigest()
    for path in ('live178.md', 'normalized178.json'):
        hashes[path] = hashlib.sha256((HERE / path).read_bytes()).hexdigest()
    source = dict(base=BASE, sha256=hashes, stab_vhod=links, live_git_blob=blob,
                  live_sha256=hashes['live178.md'], old=dict(cells=69, stabs=10, links=33))
    (HERE / 'source.json').write_text(json.dumps(source, ensure_ascii=False, indent=2) + '\n')
    (HERE / 'stabs.tsv').write_text(''.join(x['stab'] + '\t' + x['case'] + '\n' for x in links))
    print('STABY', len(mutations), 'SVJAZI', len(links), 'LIVE_GIT_BLOB', blob)


if __name__ == '__main__':
    main()
