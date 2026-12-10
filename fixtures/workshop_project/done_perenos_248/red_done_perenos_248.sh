#!/usr/bin/env bash
# 248: complete public done CLI in independent Git worlds.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
exec python3 -B "$HERE/probe.py" "$@"
