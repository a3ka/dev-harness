#!/usr/bin/env bash
# 239: приёмка настоящего --sudit в собственных Git-мирах, не живом state.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
if [ "$#" -eq 0 ]; then
  exec python3 -B "$HERE/probe.py" --repo "$HERE/../../.."
fi
exec python3 -B "$HERE/probe.py" "$@"
