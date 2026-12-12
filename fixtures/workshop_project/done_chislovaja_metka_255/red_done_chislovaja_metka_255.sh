#!/usr/bin/env bash
# 255: exact published numeric-conflict record, full done CLI.
set -euo pipefail
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
exec python3 -B "$here/probe.py" "$@"
