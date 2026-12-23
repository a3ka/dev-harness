#!/usr/bin/env python3
"""Pinned installation; overlays affect disposable subjects only, never the oracle."""
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[3]
BASE = 'a81157d24c8d29dd0d97f906972304926a6543f0'
SUBJECTS = ('scripts/lib_incr.sh', 'scripts/check_charter.sh', 'scripts/run_ci_lane.sh')


def blob(path):
    return subprocess.check_output(['git', '-C', str(ROOT), 'show', BASE + ':' + path]).decode()


def replace(text, old, new):
    if text.count(old) != 1:
        raise RuntimeError('MODEL_ANCHOR_NOT_UNIQUE ' + repr(old))
    return text.replace(old, new)


FOREIGN = '''  INCR_FOREIGN=0
  if ! git -C "$INCR_GIT_ROOT" merge-base --is-ancestor "$base" "$head" 2>/dev/null; then
    local common
    common="$(git -C "$INCR_GIT_ROOT" merge-base "$base" "$head" 2>/dev/null)" || common=""
    if [ -z "$common" ] || [ "$INCR_NAME" != check_charter ]; then
      INCR_MODE="full"
      printf 'incr: %s полный прогон (база %s не предок HEAD %s — кеш сторонней линии)\\n' \\
        "$INCR_NAME" "${base:0:8}" "${head:0:8}" >&2
      return 0
    fi
    INCR_FOREIGN=1
    base="$common"
  fi
'''
# Reference enumerates S..HEAD, then compares each commit to its first parent.
# Like the shared production index, this includes events after B: ancestry must
# exclude them. Enumeration/diff-tree remain independent of production's parser.
PATHSPEC_CERTIFICATE = '''declare -A __incr_full_doc=()
if [ "${INCR_FOREIGN:-0}" = "1" ]; then
  while IFS= read -r -d '' cert_f && IFS= read -r -d '' cert_since; do
    if g merge-base --is-ancestor "$cert_since" "$INCR_BASE"; then
      cert_rc=0
      cert_commits="$(g log --format=%H -s --no-renames --diff-filter=MD --diff-merges=first-parent "${cert_since}..${INCR_BASE}" -- ":(literal)$cert_f")" || cert_rc=$?
      if [ "$cert_rc" -ne 0 ] || [ -n "$cert_commits" ]; then
        __incr_full_doc["$cert_f"]=1
      fi
    fi
  done < "$TMP/pairs"
fi
'''
CERTIFICATE = replace(PATHSPEC_CERTIFICATE,
    '      cert_commits="$(g log --format=%H -s --no-renames --diff-filter=MD --diff-merges=first-parent "${cert_since}..${INCR_BASE}" -- ":(literal)$cert_f")" || cert_rc=$?',
    '''      cert_commits=""
      cert_graph="$(g rev-list HEAD "^${cert_since}")" || cert_rc=$?
      while IFS= read -r cert_c; do
        [ -n "$cert_c" ] || continue
        cert_paths="$(g diff-tree --no-commit-id --name-only -r --no-renames --diff-filter=MD "$cert_c^1" "$cert_c" -- ":(literal)$cert_f")" || cert_rc=$?
        [ -n "$cert_paths" ] || continue
        cert_brc=0
        g merge-base --is-ancestor "$cert_c" "$INCR_BASE" 2>/dev/null || cert_brc=$?
        [ "$cert_brc" -ne 1 ] || continue
        cert_src=0
        g merge-base --is-ancestor "$cert_c" "$cert_since" 2>/dev/null || cert_src=$?
        if [ "$cert_brc" -gt 1 ] || [ "$cert_src" -ne 0 ]; then
          cert_commits="$cert_c"
          break
        fi
      done <<< "$cert_graph"''')
# Move the existing fast index before the certificate, never enumerate it twice.
INDEX = '''  __ch_lr=0
  g log -z --format=%x00%H --name-only \\
      --no-renames --diff-filter=MD --diff-merges=first-parent HEAD \\
      > "$TMP/log-data" 2>/dev/null || __ch_lr=$?
'''
CERTIFICATE = replace(CERTIFICATE, '      cert_rc=0',
                      '      cert_rc="$__ch_lr"')
CERTIFICATE = replace(CERTIFICATE, '      cert_commits=""',
                      '      cert_commits=""\n      if [ "$cert_rc" -ne 0 ]; then __incr_full_doc["$cert_f"]=1; continue; fi')
EFF_TEST = '&& g merge-base --is-ancestor "$since" "$INCR_BASE" 2>/dev/null; then'
EARLY = 'if [ "${INCR_MODE:-full}" = "incr" ] && [ "$INCR_BASE" = "$INCR_HEAD" ]; then'
NORMALIZE = '    limit="${limit#"${limit%%[!0]*}"}"\n'
CONFIG = '''    if [[ ! "$limit" =~ ^0*[1-9][0-9]*$ ]]; then
      printf 'lane: LEGKIJ_TIMEOUT_CONFIG %s\\n' "$k" >&2
      exit 1
    fi
''' + NORMALIZE + '''    if [ "${#limit}" -gt 9 ]; then
      printf 'lane: LEGKIJ_TIMEOUT_CONFIG %s\\n' "$k" >&2
      exit 1
    fi
'''


def locale_only_timer(text, array='timer'):
    """Reference repair of the old runner; usable on a disposable production copy."""
    text = replace(text, 'for k in "$@"; do', '''if [ "${LC_ALL+set}" = set ]; then
  key_locale=(env "LC_ALL=$LC_ALL")
else
  key_locale=(env -u LC_ALL)
fi
for k in "$@"; do''')
    text = replace(text, array + '=(timeout --verbose',
                   array + '=(env LC_ALL=C timeout --verbose')
    for lead in ('env -u GITHUB_EVENT_NAME ', ''):
        old = '      ' + lead + 'LC_ALL=C "${' + array + '[@]}" '
        new = '      ' + lead + '"${' + array + '[@]}" "${key_locale[@]}" '
        text = replace(text, old, new)
    return text


def honest():
    files = {p: blob(p) for p in SUBJECTS}
    lib, charter, runner = SUBJECTS
    start = files[lib].index('  if ! git -C "$INCR_GIT_ROOT" merge-base --is-ancestor "$base" "$head"')
    end = files[lib].index('\n  # (а) валидный кеш', start)
    files[lib] = files[lib][:start] + FOREIGN + files[lib][end:]
    files[charter] = replace(files[charter], EARLY,
        EARLY.replace('; then', ' && [ "${INCR_FOREIGN:-0}" != 1 ]; then'))
    files[charter] = replace(files[charter], INDEX, '')
    files[charter] = replace(files[charter], 'docs=0; changes=0; excused=0\n',
                            INDEX + 'docs=0; changes=0; excused=0\n')
    files[charter] = replace(files[charter], 'docs=0; changes=0; excused=0\n', CERTIFICATE + 'docs=0; changes=0; excused=0\n')
    files[charter] = replace(files[charter], EFF_TEST,
        '&& [ -z "${__incr_full_doc[$f]+set}" ] \\\n       ' + EFF_TEST)
    text = files[runner]
    text = replace(text, 'declare -A LANE_WEIGHT=()\n', 'declare -A LANE_WEIGHT=()\ndeclare -A LANE_KIND=()\n')
    text = replace(text, '      LANE_WEIGHT["$key"]="$weight"\n', '      LANE_WEIGHT["$key"]="$weight"\n      LANE_KIND["$key"]="$kind"\n')
    text = replace(text, '  case "$k" in\n', '''  limit="${CI_LEGKIJ_TIMEOUT_SECONDS-120}"
  prefix=()
  timer_log=""
  if [ "${LANE_KIND[$k]}" = "legkij" ]; then
''' + CONFIG + '''    timer_log="$(mktemp)" || exit 1
    prefix=(timeout --verbose --kill-after=2s "${limit}s")
  fi
  # Only the outer timer writes this channel. Command stderr bypasses it.
  exec 3>&2
  if [ -n "$timer_log" ]; then exec 2>"$timer_log"; fi
  case "$k" in
''')
    command = '''bash -c 'exec 2>&3 3>&-; eval "$1"' bash "$cmd"'''
    text = replace(text, 'env -u GITHUB_EVENT_NAME bash -c "$cmd"', 'env -u GITHUB_EVENT_NAME LC_ALL=C "${prefix[@]}" ' + command)
    text = replace(text, '      bash -c "$cmd"', '      LC_ALL=C "${prefix[@]}" ' + command)
    text = replace(text, '  t1="$(date +%s)"\n', '''  exec 2>&3 3>&-
  timed_out=0
  if [ -n "$timer_log" ]; then
    cat "$timer_log" >&2
    if [ "$rc" -eq 137 ] && grep -q '^timeout: sending signal KILL to command ' "$timer_log"; then rc=124; fi
    if grep -q '^timeout: sending signal ' "$timer_log"; then timed_out=1; fi
    rm -f "$timer_log"
  fi
  if [ "$rc" -eq 124 ] && [ "$timed_out" -eq 1 ]; then
    printf 'lane: LEGKIJ_TIMEOUT %s (%ss)\\n' "$k" "$limit" >&2
  fi
  t1="$(date +%s)"
''')
    files[runner] = locale_only_timer(text, 'prefix')
    return files


# N-39: link only to inputs on which the defect is observable, with a green neighbor.
LINKS = {
    's7-unchecked-before-base': ('d7-boundary', 'foreign-clean', 'VERDICT'),
    's7-no-common-trusted': ('unrelated-violation', 'd8-valid', 'VERDICT'),
    'early-before-certificate': ('ahead-violation', 'foreign-clean', 'VERDICT'),
    'inverse-is-ancestor': ('ancestor-advanced', 'unrelated-clean', 'WINDOW'),
    'global-cache-cut': ('d9-per-document', 'd8-valid', 'VERDICT'),
    'always-full': ('foreign-clean', 'unrelated-clean', 'WINDOW'),
    'M3-marker-with-full': ('foreign-clean', 'unrelated-clean', 'WINDOW'),
    'S3-whole-check-certificate': ('foreign-legal-prefix', 'foreign-clean', 'WINDOW'),
    'certificate-pathspec-log': ('foreign-cache-landmerge-in-S-B',
                               ('foreign-clean', 'd7-boundary'), 'VERDICT'),
    'certificate-boundary-B-dropped': ('cert-boundary-event-after-B-narrows',
                                       'foreign-legal-prefix', 'WINDOW'),
    'certificate-second-log': ('cert-single-enumeration',
                               ('foreign-clean', 'foreign-cache-landmerge-in-S-B'), 'CERT_ENUMERATION'),
    'ancestry-rc-failopen': (('cert-ancestry-failclosed-any', 'cert-ancestry-failclosed-S',
                            'cert-ancestry-failclosed-B'),
                           ('cert-single-enumeration', 'foreign-clean'), 'CERT_RANGE'),
    'index-failopen': ('cert-index-unreadable',
                       ('cert-single-enumeration', 'foreign-clean'), 'CERT_RANGE'),
    'lane-any-124-is-timeout': ('lane-own-rc124-not-escalation',
                              ('timeout', 'lane-status-137'),
                              ('LANE_NESTED124', 'LANE_EXIT124')),
    'lane-locale-c-all-keys': (
        ('lane-key-locale-unset-preserved', 'lane-key-locale-set-preserved'),
        ('lane-timer-still-english', 'lane-success'), 'KEY_LOCALE'),
    'no-timeout': ('timeout', 'lane-success', 'TIMEOUT'),
    'silent-timeout': ('timeout', 'lane-success', 'TIMEOUT'),
    'swallow-124': ('timeout', 'lane-success', 'TIMEOUT'),
    'M1-no-config-validation': ('timeout-config-zero', 'timeout-config-canonical', 'CONFIG'),
    'M2-no-kill-after': ('timeout-kill', 'timeout', 'TIMEOUT'),
    'ignore-config-value': ('timeout-config-value', 'lane-success', 'LANE'),
    'normalize-any-137': ('lane-status-137', 'lane-refusal', 'LANE'),
    'normalize-by-command-stderr': (
        ('lane-nested-timeout-137', 'lane-fake-escalation-stderr'),
        ('timeout-kill', 'lane-status-137'), 'LANE'),
    'never-normalize-137': ('timeout-kill', 'lane-status-137', 'TIMEOUT'),
    'canonical-only-timeout': ('timeout-config-leading-zero', 'timeout-config-canonical', 'LANE'),
    'octal-timeout-eight': ('timeout-decimal-eight-active', 'timeout-config-canonical', 'TIMEOUT'),
    'octal-timeout-nine': ('timeout-decimal-nine-active', 'timeout-config-canonical', 'TIMEOUT'),
    'octal-timeout-ten': ('timeout-config-decimal-ten', 'timeout-config-canonical', 'LANE'),
    'early-leading-timeout': ('timeout-decimal-eight-active', 'timeout', 'TIMEOUT'),
    'unbounded-timeout': ('timeout-config-too-large', 'timeout-config-long-padding', 'CONFIG'),
    'raw-length-timeout': ('timeout-config-padded-maximum', 'timeout-config-maximum', 'LANE'),
    'unbounded-timeout-19': ('timeout-config-beyond-signed64', 'timeout-config-padded-maximum', 'CONFIG'),
    'empty-default-timeout': ('timeout-config-empty', 'timeout-config-canonical', 'CONFIG'),
    'finish-late-head': ('cache-start-head', 'foreign-clean', 'CACHE'),
    **{'unsafe-' + c: (c + '-violation', 'foreign-clean', 'VERDICT')
       for c in ('check_zones', 'check_ids', 'check_protected')},
}

def link_cases(value):
    return (value,) if isinstance(value, str) else value



def mutant(name):
    files = honest()
    lib, charter, runner = SUBJECTS
    if name == 's7-unchecked-before-base':
        files[charter] = replace(files[charter], CERTIFICATE, 'declare -A __incr_full_doc=()\n')
    elif name == 's7-no-common-trusted':
        files[lib] = replace(files[lib], '      return 0\n    fi\n    INCR_FOREIGN=1', '      INCR_MODE="incr"\n      INCR_BASE="$head"\n      INCR_N=0\n      return 0\n    fi\n    INCR_FOREIGN=1')
    elif name == 'early-before-certificate':
        files[charter] = replace(files[charter], EARLY.replace('; then', ' && [ "${INCR_FOREIGN:-0}" != 1 ]; then'), EARLY)
    elif name == 'inverse-is-ancestor':
        files[charter] = replace(files[charter], EFF_TEST, EFF_TEST.replace('"$since" "$INCR_BASE"', '"$INCR_BASE" "$since"'))
    elif name == 'certificate-boundary-B-dropped':
        # Model equivalent of production's `[ "$__cert_b" -eq 0 ] && continue`.
        files[charter] = replace(files[charter], '        [ "$cert_brc" -ne 1 ] || continue\n', '')
    elif name == 'certificate-second-log':
        files[charter] = replace(files[charter], CERTIFICATE,
            'if [ "${INCR_FOREIGN:-0}" = 1 ]; then\n' +
            '  g log --name-only --diff-merges=first-parent "$INCR_BASE" >/dev/null\nfi\n' + CERTIFICATE)
    elif name == 'ancestry-rc-failopen':
        for field in ('cert_brc', 'cert_src'):
            anchor = '        ' + ('[ "$cert_brc" -ne 1 ] || continue' if field == 'cert_brc'
                                   else 'if [ "$cert_brc" -gt 1 ] || [ "$cert_src" -ne 0 ]; then')
            files[charter] = replace(files[charter], anchor,
                '        [ "$' + field + '" -le 1 ] || continue\n' + anchor)
    elif name == 'index-failopen':
        files[charter] = replace(files[charter],
                                '      cert_rc="$__ch_lr"', '      cert_rc=0')
        files[charter] = replace(files[charter],
                                '      cert_graph="$(g rev-list HEAD "^${cert_since}")" || cert_rc=$?',
                                '      cert_graph=""\n      if [ "$__ch_lr" -eq 0 ]; then cert_graph="$(g rev-list HEAD "^${cert_since}")" || cert_rc=$?; fi')
    elif name == 'certificate-pathspec-log':
        files[charter] = replace(files[charter], CERTIFICATE, PATHSPEC_CERTIFICATE)
    elif name == 'lane-any-124-is-timeout':
        files[runner] = replace(files[runner], '[ "$rc" -eq 124 ] && [ "$timed_out" -eq 1 ]',
                                '[ "$rc" -eq 124 ] && [ "${LANE_KIND[$k]}" = "legkij" ]')
    elif name == 'lane-locale-c-all-keys':
        for lead in ('env -u GITHUB_EVENT_NAME ', ''):
            old = '      ' + lead + '"${prefix[@]}" "${key_locale[@]}" '
            new = '      ' + lead + 'LC_ALL=C "${prefix[@]}" '
            files[runner] = replace(files[runner], old, new)
    elif name == 'global-cache-cut':
        files[charter] = replace(files[charter], EFF_TEST, '&& true; then')
    elif name == 'always-full':
        files[lib] = blob(lib)
    elif name == 'M3-marker-with-full':
        files[charter] = replace(files[charter], CERTIFICATE, CERTIFICATE + 'if [ "${INCR_FOREIGN:-0}" = 1 ]; then INCR_MODE=full; fi\n')
    elif name == 'S3-whole-check-certificate':
        files[charter] = replace(files[charter], '        __incr_full_doc["$cert_f"]=1\n', '        __incr_full_doc["$cert_f"]=1\n        INCR_MODE=full\n')
    elif name == 'no-timeout':
        files[runner] = blob(runner)
    elif name == 'silent-timeout':
        files[runner] = replace(files[runner], "    printf 'lane: LEGKIJ_TIMEOUT %s (%ss)\\n' \"$k\" \"$limit\" >&2", '    :')
    elif name == 'swallow-124':
        files[runner] = replace(files[runner], '  t1="$(date +%s)"', '  [ "$rc" -ne 124 ] || rc=0\n  t1="$(date +%s)"')
    elif name == 'M1-no-config-validation':
        files[runner] = replace(files[runner], CONFIG, '')
    elif name == 'M2-no-kill-after':
        files[runner] = replace(files[runner], ' --kill-after=2s', '')
    elif name == 'ignore-config-value':
        files[runner] = replace(files[runner], 'limit="${CI_LEGKIJ_TIMEOUT_SECONDS-120}"', 'limit=1')
    elif name == 'normalize-any-137':
        files[runner] = replace(files[runner], '''[ "$rc" -eq 137 ] && grep -q '^timeout: sending signal KILL to command ' "$timer_log"''', '[ "$rc" -eq 137 ]')
    elif name == 'normalize-by-command-stderr':
        for prefix in ('env -u GITHUB_EVENT_NAME ', ''):
            invocation = '      ' + prefix + '''"${prefix[@]}" "${key_locale[@]}" bash -c 'exec 2>&3 3>&-; eval "$1"' bash "$cmd"'''
            files[runner] = replace(files[runner], invocation,
                                    invocation.replace('exec 2>&3 3>&-; ', ''))
    elif name == 'never-normalize-137':
        files[runner] = replace(files[runner], 'then rc=124; fi', 'then :; fi')
    elif name == 'canonical-only-timeout':
        files[runner] = replace(files[runner], '^0*[1-9][0-9]*$', '^[1-9][0-9]*$')
    elif name in ('octal-timeout-eight', 'octal-timeout-nine', 'octal-timeout-ten'):
        files[runner] = replace(files[runner], NORMALIZE, '    limit=$((limit))\n')
    elif name == 'early-leading-timeout':
        files[runner] = replace(files[runner], ' --kill-after=2s "${limit}s")', ' --kill-after=2s "1s")')
    elif name == 'raw-length-timeout':
        files[runner] = replace(files[runner], CONFIG, CONFIG.replace(NORMALIZE, '') + NORMALIZE)
    elif name in ('unbounded-timeout', 'unbounded-timeout-19'):
        files[runner] = replace(files[runner], '[ "${#limit}" -gt 9 ]', 'false')
    elif name == 'empty-default-timeout':
        files[runner] = replace(files[runner], 'limit="${CI_LEGKIJ_TIMEOUT_SECONDS-120}"',
                                'limit="${CI_LEGKIJ_TIMEOUT_SECONDS:-120}"')
    elif name == 'finish-late-head':
        files[lib] = replace(files[lib], '  local head="$INCR_HEAD"', '  local head\n  head="$(git -C "$INCR_GIT_ROOT" rev-parse HEAD)"')
    elif name.startswith('unsafe-check_'):
        check = name[len('unsafe-'):]
        files[lib] = replace(files[lib], '[ "$INCR_NAME" != check_charter ]', '[ "$INCR_NAME" != check_charter ] && [ "$INCR_NAME" != ' + check + ' ]')
    else:
        raise RuntimeError('UNKNOWN_MUTATION ' + name)
    return files
