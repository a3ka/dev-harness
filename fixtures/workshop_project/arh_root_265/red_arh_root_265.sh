#!/usr/bin/env bash
# 265: public architecture-verdict acceptance; return code is the result.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
exec python3 -B "$HERE/probe.py" "$@"
