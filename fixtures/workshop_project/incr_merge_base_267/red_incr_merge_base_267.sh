#!/usr/bin/env bash
# 267: isolated real Git subjects; return code is the result.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
exec python3 -B "$HERE/probe.py" "$@"
