#!/usr/bin/env bash
# 177: real CLI/API worlds; no future tags or live origin dependency.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
exec python3 "$HERE/probe.py" "$@"
