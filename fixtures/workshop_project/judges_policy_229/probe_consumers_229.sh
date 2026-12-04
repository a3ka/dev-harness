#!/usr/bin/env bash
# Прогон существующей consumer-батареи без внешнего scratch (v+1 229).
# Субъект и фикстуры копируются побайтово; сам verify_antiplacebo не меняется.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(cd "$HERE/../../.." && pwd)"
case "${1:-}" in
  drill_contract_change|spawn_agent) scope="$1" ;;
  *) printf 'NOT_IMPLEMENTED: consumer scope required\n' >&2; exit 2 ;;
esac
mkdir -p "$HERE/tmp"
WORK="$(mktemp -d "$HERE/tmp/consumer229.XXXXXX")"
trap 'rm -rf "$WORK"' EXIT
mkdir -p "$WORK/repo/fixtures" "$WORK/tmp"
cp -a "$ROOT/scripts" "$WORK/repo/scripts"
cp -a "$ROOT/fixtures/$scope" "$WORK/repo/fixtures/$scope"
export TMPDIR="$WORK/tmp" VERIFY_ANTIPLACEBO_SCRATCH="$WORK/scratch"
bash "$WORK/repo/scripts/verify_antiplacebo.sh" "$WORK/repo" --scope "$scope"
