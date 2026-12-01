#!/usr/bin/env bash
# Battery 178; the real CLI and pinned honest controls live in probe.py.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
exec python3 -B "$HERE/probe.py" "$@"
