"""Reference overlay on pinned real doors; never writes the supplied repository."""
from pathlib import Path
import subprocess

BASE = '6c154ff6e2e3d26417a1911195afd04daa4070f9'
FILES = ('scripts/zamok_predmeta.sh', 'scripts/make_task.sh',
         'scripts/spawn_agent.sh', 'scripts/pre_judge.sh', 'scripts/connect_project.sh',
         '.omp/extensions/spawn-guard.ts')
CARRIER_CHECK = ('    if [ "$LISTA_PRESENT" = 1 ] && { [ ! -f "$put" ] || '
                 '[ ! -r "$put" ] || [ "$(readlink -f -- "$put")" != "$f" ]; }; '
                 'then return 2; fi\n')


def blob(repo, path):
    return subprocess.check_output(['git', '-C', str(repo), 'show', BASE + ':' + path], text=True)


def replace(text, old, new):
    if text.count(old) != 1:
        raise RuntimeError('NOT_IMPLEMENTED: reference anchor multiplicity: ' + old[:90])
    return text.replace(old, new)


def section(text, start, end):
    if text.count(start) != 1 or text.count(end) != 1:
        raise RuntimeError('NOT_IMPLEMENTED: extraction anchor')
    return text.split(start, 1)[1].split(end, 1)[0]


def sources(repo, profile_first=True):
    out = {p: blob(repo, p) for p in FILES}
    lock = out['scripts/zamok_predmeta.sh']
    # Existing profile/path and tri-state readers, not a second TSV parser.
    shared = 'KATALOG_SLOYA_PROEKTA=\'.harness\'\n'
    shared += 'profile_paths() {' + section(lock, 'profile_paths() {', '# [registry-profile] Каталог контрактов кандидата:')
    shared += 'LISTA_PUT=\'\'\nlist_sheet() {' + section(lock, 'list_sheet() {', 'na_pauze() {')
    shared += 'CLOSED_REASON=\'\'\npredmet_zakryt() {' + section(lock, 'predmet_zakryt() {', '# [D18 done-uchet]')
    shared = replace(shared, '[ "${stroka%%$\'\\t\'*}" = "$1" ] && return 0',
                     '''if [ "${stroka%%$'\\t'*}" = "$1" ]; then
          CLOSED_REASON="${stroka#*$'\\t'}"
          CLOSED_REASON="${CLOSED_REASON%%$'\\t'*}"
          return 0
        fi''')
    # One physical read: move the existing reason-bearing scan into list_sheet.
    # Keep path/fallback checks; a vanished/non-file sheet during admission is
    # unavailable, while replacement contents cannot overwrite the first decision.
    scan_start = '      while IFS= read -r stroka'
    scan_end = '      return 1\n    fi'
    scan = scan_start + section(shared, scan_start, scan_end)
    shared = replace(shared, scan + '      return 1\n',
                     '      return "$rc" # snapshot-235\n')
    old_scan = '''  while IFS= read -r l; do
    case "$l" in '#'*|'') continue ;; esac
    [ "${l%%$'\\t'*}" = "$1" ] && return 0
  done < "$f"
'''
    shared = replace(shared, old_scan,
                     '\n'.join(line[4:] for line in scan.splitlines()) + '\n')
    shared = replace(shared, '  local l d koren\n',
                     '  local l d koren stroka\n  LISTA_PRESENT=0\n  CLOSED_REASON=""\n')
    shared = replace(shared, '  if [ -e "$f" ] || [ -L "$f" ]; then\n',
                     '  if [ -e "$f" ] || [ -L "$f" ]; then\n    LISTA_PRESENT=1\n')
    shared = replace(shared, '    if [ "$rc" = 2 ]; then return 2; fi\n',
                     '    if [ "$rc" = 2 ]; then return 2; fi\n'
                     '    if [ "$LISTA_PRESENT" = 1 ] && { [ ! -f "$f" ] || [ ! -r "$f" ]; }; then return 2; fi\n'
                     + CARRIER_CHECK)
    shared = replace(shared, '    if [ -e "$put" ] || [ -L "$put" ]; then\n',
                     '    if [ "$LISTA_PRESENT" = 1 ]; then\n')
    out['scripts/lib_closed_subject.sh'] = '#!/usr/bin/env bash\n' + shared
    # The model performs the same extraction required of production: one reader.
    for start, end in (
        ('profile_paths() {', '# [registry-profile] Каталог контрактов кандидата:'),
        ('list_sheet() {', 'na_pauze() {'),
        ('predmet_zakryt() {', '# [D18 done-uchet]'),
    ):
        old = start + section(lock, start, end)
        out['scripts/zamok_predmeta.sh'] = replace(out['scripts/zamok_predmeta.sh'], old, '')
    out['scripts/zamok_predmeta.sh'] = replace(
        out['scripts/zamok_predmeta.sh'], '# [registry-profile] Каталог контрактов кандидата:',
        '[ ! -r "$(dirname "${BASH_SOURCE[0]}")/lib_closed_subject.sh" ] || . "$(dirname "${BASH_SOURCE[0]}")/lib_closed_subject.sh"\n'
        '# [registry-profile] Каталог контрактов кандидата:')
    out['scripts/check_closed_subject.sh'] = '''#!/usr/bin/env bash
set -uo pipefail
unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE GIT_OBJECT_DIRECTORY GIT_ALTERNATE_OBJECT_DIRECTORIES GIT_COMMON_DIR
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
# shellcheck source=/dev/null
[ -r "$HERE/lib_closed_subject.sh" ] || { printf 'NOT_IMPLEMENTED: reader unavailable\\n' >&2; exit 2; }
. "$HERE/lib_closed_subject.sh" || exit 2
[ "$#" = 4 ] && [ "$1" = --repo ] && [ "$3" = --subject ] || exit 2
REPO="$(cd "$2" && pwd -P)" || exit 2
[[ "$4" =~ ^[0-9]{3}$ ]] || exit 2
rc=0; { predmet_zakryt "$4" || rc=$?; } 2>/dev/null
case "$rc" in
  0) printf 'ОТКАЗ: PREDMET_ZAKRYT: %s: %s\\n' "$4" "$CLOSED_REASON" >&2; exit 1 ;;
  1) exit 0 ;;
  *) printf 'ОТКАЗ: REESTR_ZAKRYTIJ_NEDOSTUPEN: %s\\n' "$4" >&2; exit 1 ;;
esac
'''
    p = 'scripts/make_task.sh'
    anchor = 'REPO_ABS="$(cd "$REPO" && pwd -P)"\n\n# ── 996'
    out[p] = replace(out[p], anchor, '''REPO_ABS="$(cd "$REPO" && pwd -P)"
if [ -n "$CONTRACT" ]; then
  bash "$(dirname "${BASH_SOURCE[0]}")/check_closed_subject.sh" --repo "$REPO_ABS" --subject "$CONTRACT" || exit $?
fi

# ── 996''')
    p = 'scripts/spawn_agent.sh'
    anchor = '# ── КОНТРАКТ 161a:'
    out[p] = replace(out[p], anchor, '''if [ -n "$nnn" ]; then
  bash "$SELF_DIR/check_closed_subject.sh" --repo "$ROOT" --subject "$nnn" || exit $?
fi
''' + anchor)
    out[p] = replace(out[p], '  nnn=$((max_nnn + 1))\n',
                     '  nnn=$((max_nnn + 1))\n'
                     '  bash "$SELF_DIR/check_closed_subject.sh" --repo "$ROOT" --subject "$(printf \'%03d\' "$nnn")" || exit $?\n')
    p = 'scripts/pre_judge.sh'
    anchor = "if [ \"$MODE\" = 'prepare' ]; then\n"
    out[p] = replace(out[p], anchor, anchor + '''  _closed_n="${BRANCH#wip/}"; _closed_n="${_closed_n%%/*}"
  if [[ "$_closed_n" =~ ^[0-9]{3}$ ]]; then
    bash "$(dirname "${BASH_SOURCE[0]}")/check_closed_subject.sh" --repo "$R" --subject "$_closed_n" || exit $?
  fi
''')
    p = 'scripts/zamok_predmeta.sh'
    anchor = '    # [D28 proch-agent]'
    out[p] = replace(out[p], anchor, '''    if [ "$(printf '%s\\n' "$task" | grep -Ec '^SUBJECT=[0-9]{3}$')" -gt 1 ]; then
      printf 'ОТКАЗ: BITYJ_VHOD: строк SUBJECT= больше одной\\n' >&2; exit 1
    fi
    s="$(predmet_iz "$task")"
    if [[ "$s" = ok:* ]]; then
      bash "$(dirname "${BASH_SOURCE[0]}")/check_closed_subject.sh" --repo "$REPO" --subject "${s#ok:}" || exit $?
    fi
''' + anchor)
    p = 'scripts/connect_project.sh'
    anchor = "    printf 'mkdir -p \"$BASE/wt\"\\n'"
    out[p] = replace(out[p], anchor, '''    printf 'bash "%s/scripts/check_closed_subject.sh" --repo "%s" --subject "$1" || exit $?\\n' "$HERE" "$KOREN"
''' + anchor)
    out[p] = replace(out[p], 'if [ ! -e "$PSTATE/bin/subagent-pin.sh" ]; then', 'if true; then')
    p = '.omp/extensions/spawn-guard.ts'
    anchor = '      // [ZAMOK140] начало блока вызова двери'
    out[p] = replace(out[p], anchor, '''      for (const item of taskItems(call.input)) {
        const subjects = item.task.match(/^SUBJECT=[0-9]{3}$/gm) ?? [];
        if (subjects.length > 1)
          return { block: true, reason: 'ОТКАЗ: BITYJ_VHOD: строк SUBJECT= больше одной' };
        if (subjects.length !== 1) continue;
        const subject = subjects[0].slice(8);
        const closed = spawnSync('bash', [join(HERE, '..', '..', 'scripts', 'check_closed_subject.sh'),
          '--repo', process.cwd(), '--subject', subject], { encoding: 'utf8' });
        if (closed.error || closed.signal || closed.status === null || (closed.status !== 0 && closed.status !== 1))
          return { block: true, reason: 'ОТКАЗ: страж закрытия сломан (fail-closed)' };
        if (closed.status !== 0) return { block: true, reason: firstLine(closed.stderr ?? '') };
      }
''' + anchor)
    if profile_first:
        # B is derived from the same pinned pre-235 doors, not the candidate.
        p = 'scripts/check_closed_subject.sh'
        anchor = 'rc=0; { predmet_zakryt'
        out[p] = replace(out[p], anchor, '''if command -v profil_sostoyanie >/dev/null 2>&1 &&
   command -v profile_paths >/dev/null 2>&1; then
  profile=0; profil_sostoyanie "$REPO" || profile=$?
  if [ "$profile" = 2 ] || {
    [ "$profile" = 1 ] && ! profile_paths "$REPO" >/dev/null 2>&1
  }; then
    printf 'ОТКАЗ: PROFIL_NEDOSTUPEN: путь реестра паузы предмета %s не удостоверен\\n' "$4" >&2
    exit 1 # profile-denial-B
  fi
fi
''' + anchor)
        p = 'scripts/make_task.sh'
        trace_start = 'TRACE_LINE=""; AUTHOR_MODEL=""\n'
        trace_end = '# И-14: настоящий профиль'
        trace = trace_start + section(out[p], trace_start, trace_end)
        out[p] = replace(out[p], trace, '')
        gate = '''if [ -n "$CONTRACT" ]; then
  bash "$(dirname "${BASH_SOURCE[0]}")/check_closed_subject.sh" --repo "$REPO_ABS" --subject "$CONTRACT" || exit $?
fi
'''
        out[p] = replace(out[p], gate, '')
        anchor = '_PP_JSON="$(project_paths_resolve "$REPO_ABS")" \\\n  || die "workflowPaths вне репо"\n'
        out[p] = replace(out[p], anchor, anchor + gate)
        # Consume the strict resolver result (including sourceCanon) before
        # the historical trace fallback reuses and unsets _PP_JSON.
        anchor = 'unset _PP_JSON\nWP_VERDICT_SUFFIX=""\n'
        out[p] = replace(out[p], anchor, 'unset _PP_JSON\n' + trace + 'WP_VERDICT_SUFFIX=""\n')
    return out


def install(repo, target, model):
    import shutil
    target = Path(target)
    shutil.copytree(Path(repo) / 'scripts', target / 'scripts', dirs_exist_ok=True)
    shutil.copytree(Path(repo) / 'config', target / 'config', dirs_exist_ok=True)
    shutil.copy2(Path(repo) / 'harness.project.json', target / 'harness.project.json')
    (target / '.omp/extensions').mkdir(parents=True, exist_ok=True)
    shutil.copy2(Path(repo) / '.omp/extensions/spawn-guard.ts', target / '.omp/extensions/spawn-guard.ts')
    if model:
        for path, text in sources(repo).items():
            (target / path).write_text(text)
    return target
