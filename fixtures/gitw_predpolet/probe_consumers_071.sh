#!/usr/bin/env bash
# 116: execute real consumers; scoped batteries keep scratch inside this copy.
# Mirrors probe_consumers_229.sh at 33b6c872d without changing consumers.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(cd "$HERE/../.." && pwd)"
case "${1:-}" in
  check_spec_ready)
    exec bash "$ROOT/scripts/check_spec_ready.sh" "$ROOT" contracts/071-predpolet-gitw-push-main.md
    ;;
  check_check_contract_ready|drill_contract_change|spawn_agent) scope="$1" ;;
  *) printf 'NOT_IMPLEMENTED: consumer scope required\n' >&2; exit 2 ;;
esac
mkdir -p "$ROOT/.a071s-scratch"
WORK="$(mktemp -d "$ROOT/.a071s-scratch/consumer071.XXXXXX")"
trap 'rm -rf "$WORK"' EXIT
mkdir -p "$WORK/repo/fixtures" "$WORK/tmp"
cp -a "$ROOT/scripts" "$WORK/repo/scripts"
cp -a "$ROOT/fixtures/$scope" "$WORK/repo/fixtures/$scope"
export TMPDIR="$WORK/tmp" VERIFY_ANTIPLACEBO_SCRATCH="$WORK/scratch"
bash "$WORK/repo/scripts/verify_antiplacebo.sh" "$WORK/repo" --scope "$scope"
