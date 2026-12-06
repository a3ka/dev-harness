#!/usr/bin/env bash
# 243 public CLI battery: 0 all cells agree; 1 addressed RED; 2 unavailable.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
exec python3 -B "$HERE/probe.py" "$@"
