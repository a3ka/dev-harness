#!/usr/bin/env bash
# НЕ БАРЬЕР: исполняемый красный канон предмета 258.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
exec python3 -B "$HERE/probe.py" "$@"
