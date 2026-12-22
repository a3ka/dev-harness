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
    if [ -z "$common" ]; then
      INCR_MODE="full"
      printf 'incr: %s полный прогон (база %s не предок HEAD %s — кеш сторонней линии)\\n' \\
        "$INCR_NAME" "${base:0:8}" "${head:0:8}" >&2
      return 0
    fi
    INCR_FOREIGN=1
    base="$common"
  fi
'''
# Conservative certificate: no judged M/D commit in since..B. The production
# implementation should reuse its existing index rather than this model's per-pair log.
CERTIFICATE = '''if [ "${INCR_FOREIGN:-0}" = "1" ]; then
  while IFS= read -r -d '' cert_f && IFS= read -r -d '' cert_since; do
    if g merge-base --is-ancestor "$cert_since" "$INCR_BASE"; then
      cert_rc=0
      cert_commits="$(g log --format=%H -s --no-renames --diff-filter=MD --diff-merges=first-parent "${cert_since}..${INCR_BASE}" -- ":(literal)$cert_f")" || cert_rc=$?
      if [ "$cert_rc" -ne 0 ] || [ -n "$cert_commits" ]; then
        INCR_MODE="full"
        printf 'incr: %s полный прогон (судимые коммиты до merge-base)\\n' "$INCR_NAME" >&2
        break
      fi
    fi
  done < "$TMP/pairs"
fi
'''


def honest():
    files = {p: blob(p) for p in SUBJECTS}
    lib = files[SUBJECTS[0]]
    start = lib.index('  if ! git -C "$INCR_GIT_ROOT" merge-base --is-ancestor "$base" "$head"')
    end = lib.index('\n  # (а) валидный кеш', start)
    files[SUBJECTS[0]] = lib[:start] + FOREIGN + lib[end:]
    files[SUBJECTS[1]] = replace(files[SUBJECTS[1]], 'docs=0; changes=0; excused=0\n', CERTIFICATE + 'docs=0; changes=0; excused=0\n')
    runner = files[SUBJECTS[2]]
    runner = replace(runner, 'declare -A LANE_WEIGHT=()\n', 'declare -A LANE_WEIGHT=()\ndeclare -A LANE_KIND=()\n')
    runner = replace(runner, '      LANE_WEIGHT["$key"]="$weight"\n', '      LANE_WEIGHT["$key"]="$weight"\n      LANE_KIND["$key"]="$kind"\n')
    runner = replace(runner, '  case "$k" in\n', '''  limit="${CI_LEGKIJ_TIMEOUT_SECONDS:-120}"
  prefix=()
  if [ "${LANE_KIND[$k]}" = "legkij" ]; then
    if [[ ! "$limit" =~ ^[1-9][0-9]*$ ]]; then
      printf 'lane: LEGKIJ_TIMEOUT_CONFIG %s\\n' "$k" >&2
      exit 1
    fi
    prefix=(timeout --kill-after=2s "${limit}s")
  fi
  case "$k" in
''')
    runner = replace(runner, 'env -u GITHUB_EVENT_NAME bash -c "$cmd"', 'env -u GITHUB_EVENT_NAME "${prefix[@]}" bash -c "$cmd"')
    runner = replace(runner, '      bash -c "$cmd"', '      "${prefix[@]}" bash -c "$cmd"')
    runner = replace(runner, '  t1="$(date +%s)"\n', '''  if [ "$rc" -eq 124 ] && [ "${LANE_KIND[$k]}" = "legkij" ]; then
    printf 'lane: LEGKIJ_TIMEOUT %s (%ss)\\n' "$k" "$limit" >&2
  fi
  t1="$(date +%s)"
''')
    files[SUBJECTS[2]] = runner
    return files


# Executable N-39 map. Each entry has one addressed failure and an honest neighbor.
LINKS = {
    's7-unchecked-before-base': ('d7-boundary', 'foreign-clean', 'VERDICT'),
    's7-no-common-trusted': ('unrelated-violation', 'd8-valid', 'VERDICT'),
    'inverse-is-ancestor': ('ancestor-advanced', 'foreign-clean', 'WINDOW'),
    'global-cache-cut': ('d9-per-document', 'd8-valid', 'VERDICT'),
    'always-full': ('foreign-clean', 'd7-boundary', 'WINDOW'),
    'no-timeout': ('timeout', 'lane-success', 'TIMEOUT'),
    'silent-timeout': ('timeout', 'lane-success', 'TIMEOUT'),
    'swallow-124': ('timeout', 'lane-success', 'TIMEOUT'),
    'finish-late-head': ('cache-start-head', 'foreign-clean', 'CACHE'),
}


def mutant(name):
    files = honest()
    lib, charter, runner = SUBJECTS
    if name == 's7-unchecked-before-base':
        files[charter] = replace(files[charter], CERTIFICATE, '')
    elif name == 's7-no-common-trusted':
        files[lib] = replace(files[lib], '      return 0\n    fi\n    INCR_FOREIGN=1', '      INCR_MODE="incr"\n      INCR_BASE="$head"\n      INCR_N=0\n      return 0\n    fi\n    INCR_FOREIGN=1')
    elif name == 'inverse-is-ancestor':
        files[charter] = replace(files[charter], '&& g merge-base --is-ancestor "$since" "$INCR_BASE" 2>/dev/null; then', '&& g merge-base --is-ancestor "$INCR_BASE" "$since" 2>/dev/null; then')
    elif name == 'global-cache-cut':
        files[charter] = replace(files[charter], '&& g merge-base --is-ancestor "$since" "$INCR_BASE" 2>/dev/null; then', '&& true; then')
    elif name == 'always-full':
        files[lib] = blob(lib)
    elif name == 'no-timeout':
        files[runner] = blob(runner)
    elif name == 'silent-timeout':
        files[runner] = replace(files[runner], "    printf 'lane: LEGKIJ_TIMEOUT %s (%ss)\\n' \"$k\" \"$limit\" >&2", '    :')
    elif name == 'swallow-124':
        files[runner] = replace(files[runner], '  t1="$(date +%s)"', '  [ "$rc" -ne 124 ] || rc=0\n  t1="$(date +%s)"')
    elif name == 'finish-late-head':
        files[lib] = replace(files[lib], '  local head="$INCR_HEAD"', '  local head\n  head="$(git -C "$INCR_GIT_ROOT" rev-parse HEAD)"')
    else:
        raise RuntimeError('UNKNOWN_MUTATION ' + name)
    return files
