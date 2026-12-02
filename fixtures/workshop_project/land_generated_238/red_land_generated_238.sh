#!/usr/bin/env bash
# НЕ БАРЬЕР: семейная проба настоящей двери land_agent (238).
set -euo pipefail
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
exec python3 -B "$here/probe.py" "$@"
