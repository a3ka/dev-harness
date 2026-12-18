#!/usr/bin/env bash
# Real CLI worlds; GitHub/checker adapters only, judge tools are genuine.
set -euo pipefail
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
exec python3 -B "$here/probe.py" "$@"
