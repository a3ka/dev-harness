#!/usr/bin/env bash
# НЕ БАРЬЕР: красный канон предмета 262, не production-дверь.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
exec python3 -B "$HERE/probe.py" "$@"
