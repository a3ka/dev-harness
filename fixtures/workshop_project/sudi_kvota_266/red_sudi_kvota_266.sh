#!/usr/bin/env bash
# 266: real omp against synthetic quota transport; exit code is the result.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
exec python3 -B "$HERE/probe.py" "$@"
