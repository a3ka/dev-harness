#!/usr/bin/env bash
# 257: explicit candidate only; never default to a live station profile.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
exec python3 -B "$HERE/probe.py" "$@"
