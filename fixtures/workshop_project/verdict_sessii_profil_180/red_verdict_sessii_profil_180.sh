#!/usr/bin/env bash
# 180: public CLI/ledger battery; result is the process return code.
set -uo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
exec python3 -B "$HERE/probe.py" "$@"
