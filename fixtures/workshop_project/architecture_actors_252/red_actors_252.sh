#!/usr/bin/env bash
# Real merge-door CLI; network/npm are fixture adapters, judge tools are real.
set -euo pipefail
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
exec python3 -B "$here/probe.py" "$@"
