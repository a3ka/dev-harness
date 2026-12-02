#!/usr/bin/env python3
"""Minimal reference deltas; production is never changed by this battery."""
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BASE = '51c1c391861e40c05653ea29f2043ef62fdffe0b'


def base(path):
    return subprocess.check_output(['git', '-C', str(ROOT), 'show', BASE + ':' + path]).decode()


def replace(text, old, new):
    if text.count(old) != 1:
        raise RuntimeError('REFERENCE_ANCHOR: ' + old[:100])
    return text.replace(old, new, 1)


INIT = '''# 177: opt-in only for check_zones; importing the library remains inert.
__OWNER_LIBRARY_SOURCE="$(readlink -f -- "${BASH_SOURCE[0]}")"
__OWNER_STATION_ROOT=""
__OWNER_PROJECT_ID=""
__OWNER_SOURCES=()
declare -A __OWNER_REPO_MATCH=()
owner_override_project_init() {
  local install
  install="$(cd "$(dirname "$__OWNER_LIBRARY_SOURCE")/.." && pwd -P)" || return 2
  __OWNER_STATION_ROOT=""
  __OWNER_PROJECT_ID=""
  if [ "$ROOT" != "$install" ] && [ -f "$ROOT/harness.project.json" ]; then
    __OWNER_PROJECT_ID="$(jq -ec '.repoId | select(type == "string" and length > 0)' "$ROOT/harness.project.json")" || {
      __owner_arg_diag "repoId проекта недоступен"; return 2;
    }
    __OWNER_STATION_ROOT="$install"
  fi
  __OWNER_PARSED=0
  __OWNER_REPO_MATCH=()
}
__owner_project_match() {
  local sha="$1" historical
  if [ -z "${__OWNER_REPO_MATCH[$sha]+set}" ]; then
    historical="$(git -C "$ROOT" show "$sha:harness.project.json" 2>/dev/null | jq -ec '.repoId | select(type == "string" and length > 0)' 2>/dev/null)" || historical=""
    if [ -n "$historical" ] && [ "$historical" = "$__OWNER_PROJECT_ID" ]; then
      __OWNER_REPO_MATCH[$sha]=0
    else
      __OWNER_REPO_MATCH[$sha]=1
    fi
  fi
  return "${__OWNER_REPO_MATCH[$sha]}"
}
'''


def reference():
    lib = base('scripts/lib_owner.sh')
    lib = replace(lib, '# ── состояние процесса', INIT + '\n# ── состояние процесса')
    lib = replace(lib, 'local root="${ROOT:-}" file line lineno=0 f1 f2 f3 f4 f5 f6 rest tabs ident',
                  'local root="${ROOT:-}" file line lineno=0 f1 f2 f3 f4 f5 f6 rest tabs ident source\n  local cache_key="$root|$__OWNER_STATION_ROOT"')
    lib = replace(lib, '[ "$__OWNER_ROOT" = "$root" ]', '[ "$__OWNER_ROOT" = "$cache_key" ]')
    lib = replace(lib, '__OWNER_ROOT="$root"', '__OWNER_ROOT="$cache_key"')
    lib = replace(lib, '  __OWNER_KEYS=()', '  __OWNER_SOURCES=()\n  __OWNER_KEYS=()')
    lib = replace(lib, '  file="$root/registry/owner-overrides.tsv"',
                  '''  local sources=("$root")
  [ -z "$__OWNER_STATION_ROOT" ] || sources+=("$__OWNER_STATION_ROOT")
  for source in "${sources[@]}"; do
  lineno=0
  __OWNER_SEEN=()
  file="$source/registry/owner-overrides.tsv"''')
    lib = replace(lib, 'if [ ! -e "$file" ] && [ ! -L "$file" ]; then\n    return 0',
                  'if [ ! -e "$file" ] && [ ! -L "$file" ]; then\n    continue')
    lib = replace(lib, '    __OWNER_KEYS+=("$f1")', '    __OWNER_SOURCES+=("$source")\n    __OWNER_KEYS+=("$f1")')
    lib = replace(lib, '  return 0\n}\n\n# ── публичный API', '  done\n  return 0\n}\n\n# ── публичный API')
    lib = replace(lib, '    return 0\n  done\n  return 1\n}', '''    if [ -n "$__OWNER_STATION_ROOT" ] && [ "${__OWNER_SOURCES[$i]}" = "$__OWNER_STATION_ROOT" ]; then
      case "$key" in
        check_zones/process|check_zones/mint) ;;
        *) continue ;;
      esac
      __owner_project_match "$sha" || continue
    fi
    return 0
  done
  return 1
}''')
    zones = base('scripts/check_zones.sh')
    zones = replace(zones, 'owner_override_validate || exit 1',
                    'owner_override_project_init || exit 1\nowner_override_validate || exit 1')
    return {'scripts/lib_owner.sh': lib, 'scripts/check_zones.sh': zones}


HONEST_CONTROLS = [
    ('HONEST_DOUBLE_JQ', 'scripts/lib_owner.sh',
     'show "$sha:harness.project.json" 2>/dev/null | jq -ec',
     'show "$sha:harness.project.json" 2>/dev/null | jq -c . | jq -ec',
     None, None),
    ('HONEST_CONTEXT_KEY', 'scripts/lib_owner.sh', INIT,
     INIT.replace('  __OWNER_REPO_MATCH=()\n}', '  :\n}')
     .replace('  local sha="$1" historical', '  local sha="$ROOT|$__OWNER_PROJECT_ID|$1" historical')
     .replace('show "$sha:harness.project.json"', 'show "$1:harness.project.json"'),
     None, None),
]

# Each mutation is tied to its distinguishing input and assertion, never to a
# generic nonzero exit. Honest controls run before any mutant is materialized.
MUTATIONS = [
    ('project-only', 'scripts/lib_owner.sh', '    __OWNER_STATION_ROOT="$install"', '    __OWNER_STATION_ROOT=""', 'cli-listed', 'RESULT_RC'),
    ('station-only', 'scripts/lib_owner.sh', 'local sources=("$root")', 'local sources=()', 'api-local', 'RESULT_RC'),
    ('unscoped', 'scripts/lib_owner.sh', '      __owner_project_match "$sha" || continue', '      :', 'api-foreign', 'RESULT_RC'),
    ('casefold', 'scripts/lib_owner.sh', '[ "$historical" = "$__OWNER_PROJECT_ID" ]', '[ "${historical,,}" = "${__OWNER_PROJECT_ID,,}" ]', 'api-foreign-case', 'RESULT_RC'),
    ('skip-validation', 'scripts/lib_owner.sh', '      return 2\n    fi\n    f1=', '      continue\n    fi\n    f1=', 'api-invalid', 'RESULT_RC'),
    ('cross-source-duplicate', 'scripts/lib_owner.sh', '  lineno=0\n  __OWNER_SEEN=()\n  file=', '  lineno=0\n  file=', 'api-duplicate', 'RESULT_RC'),
    ('allow-all', 'scripts/lib_owner.sh', '  [ -n "$cands" ] || return 1', '  [ -n "$cands" ] || return 0', 'api-absent', 'RESULT_RC'),
    ('path-prefix', 'scripts/lib_owner.sh', '[ "$scope" != "$path" ]', '[[ "$path" != "$scope"* ]]', 'api-path-prefix', 'RESULT_RC'),
    ('actor-off', 'scripts/lib_owner.sh', 'if [ "$actor" != "*" ] && [ "$actor" != "$author" ]; then', 'if false; then', 'api-actor', 'RESULT_RC'),
    ('init-off', 'scripts/check_zones.sh', 'owner_override_project_init || exit 1', ':', 'cli-listed', 'RESULT_RC'),
    ('missing-profile-allow', 'scripts/lib_owner.sh', '      __OWNER_REPO_MATCH[$sha]=1', '      __OWNER_REPO_MATCH[$sha]=0', 'api-unbound', 'RESULT_RC'),
    ('raw-repo-id', 'scripts/lib_owner.sh', INIT, INIT.replace('jq -ec', 'jq -er'), 'api-foreign-newline', 'RESULT_RC'),
    ('no-cache', 'scripts/lib_owner.sh', 'if [ -z "${__OWNER_REPO_MATCH[$sha]+set}" ]; then', 'if true; then', 'api-cache-repeat', 'RESULT_CACHE'),
    ('no-negative-cache', 'scripts/lib_owner.sh', 'if [ -z "${__OWNER_REPO_MATCH[$sha]+set}" ]; then', 'if [ "${__OWNER_REPO_MATCH[$sha]-1}" != 0 ]; then', 'api-cache-denied', 'RESULT_CACHE'),
    ('cache-sha-only', 'scripts/lib_owner.sh', '  __OWNER_REPO_MATCH=()\n}', '  :\n}', 'api-cache-profile', 'RESULT_RC'),
    ('cache-profile-only', 'scripts/lib_owner.sh', INIT,
     INIT.replace('  local install\n', '  local install previous_id="$__OWNER_PROJECT_ID"\n').replace('  __OWNER_REPO_MATCH=()\n}', '  if [ "$previous_id" != "$__OWNER_PROJECT_ID" ]; then __OWNER_REPO_MATCH=(); fi\n}'),
     'api-cache-root', 'RESULT_RC'),
    ('extra-git-repeat', 'scripts/lib_owner.sh', '  return "${__OWNER_REPO_MATCH[$sha]}"',
     '  git -C "$ROOT" rev-parse --verify HEAD >/dev/null\n  return "${__OWNER_REPO_MATCH[$sha]}"',
     'api-cache-repeat', 'RESULT_CACHE'),
    ('extra-jq-repeat', 'scripts/lib_owner.sh', '  return "${__OWNER_REPO_MATCH[$sha]}"',
     '  jq -n null >/dev/null\n  return "${__OWNER_REPO_MATCH[$sha]}"',
     'api-cache-repeat', 'RESULT_CACHE'),
    ('library-link-name', 'scripts/lib_owner.sh',
     '__OWNER_LIBRARY_SOURCE="$(readlink -f -- "${BASH_SOURCE[0]}")"',
     '__OWNER_LIBRARY_SOURCE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)/lib_owner.sh"',
     'cli-library-link', 'RESULT_RC'),
    ('library-relative-init', 'scripts/lib_owner.sh',
     '__OWNER_LIBRARY_SOURCE="$(readlink -f -- "${BASH_SOURCE[0]}")"',
     '__OWNER_LIBRARY_SOURCE="${BASH_SOURCE[0]}"',
     'api-library-relative', 'RESULT_RC'),
    ('dated-row-skipped', 'scripts/lib_owner.sh',
     '    if [ "${__OWNER_UNTILS[$i]}" != "never" ]; then',
     '    if [ "${__OWNER_UNTILS[$i]}" != "never" ]; then continue; fi\n    if [ "${__OWNER_UNTILS[$i]}" != "never" ]; then',
     'api-until-future', 'RESULT_RC'),
    ('star-scope-skipped', 'scripts/lib_owner.sh',
     '      if [ "$scope" != "*" ] && [ "$scope" != "$path" ]; then',
     '      if [ "$scope" = "*" ]; then continue; fi\n      if [ "$scope" != "*" ] && [ "$scope" != "$path" ]; then',
     'api-scope-star', 'RESULT_RC'),
    ('directory-scope-skipped', 'scripts/lib_owner.sh',
     '              "${scope%/\\*}"/*) ;;',
     '              "${scope%/\\*}"/*) continue ;;',
     'api-scope-directory', 'RESULT_RC'),
    ('cache-root-sha-only', 'scripts/lib_owner.sh',
     '  __OWNER_REPO_MATCH=()\n}', '  :\n}',
     'api-cache-root-repo', 'RESULT_RC'),
]
