#!/usr/bin/env bash
# 263: pinned frozen census, no live origin dependency in CI.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
exec python3 -B "$HERE/context.py" "$@"
