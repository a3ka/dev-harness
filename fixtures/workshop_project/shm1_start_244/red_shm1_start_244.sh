#!/usr/bin/env bash
# 244: bindings and scenarios come from source.json, not contract prose.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
exec python3 -B "$HERE/probe.py" "$@"
