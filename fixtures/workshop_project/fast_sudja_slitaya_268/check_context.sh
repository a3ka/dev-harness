#!/usr/bin/env bash
# НЕ БАРЬЕР: pinned census235, historical context of contract 268.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
exec python3 -B "$HERE/context.py" "$@"
