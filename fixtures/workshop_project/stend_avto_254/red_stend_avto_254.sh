#!/usr/bin/env bash
# 254: independent Git worlds; no live station defaults.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
exec python3 -B "$HERE/probe.py" "$@"
