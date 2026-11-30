#!/usr/bin/env bash
# Red against the current station; after implementation all three independent proofs are required.
set -euo pipefail
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
mode="${1:-all}"
case "$mode" in
  --repo|--model|--stabs) shift ;;
  all) ;;
  *) printf 'usage: red_izveshchenie_168.sh [--repo [root]|--model|--stabs]\n' >&2; exit 2 ;;
esac
if [ "$mode" = all ]; then
  python3 "$here/probe.py" --repo
  python3 "$here/probe.py" --model
  python3 "$here/probe.py" --stabs
else
  python3 "$here/probe.py" "$mode" "$@"
fi
