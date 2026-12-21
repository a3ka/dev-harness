#!/usr/bin/env bash
# НЕ БАРЬЕР: красный канон reviewer-tail 264; production — scripts/lib_fast_track.py.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
exec python3 -B "$HERE/probe.py" "$@"
