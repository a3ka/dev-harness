#!/usr/bin/env bash
# Offline only: no Docker socket, PG connection or live stand configuration.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
exec python3 -B "$HERE/probe.py" "$@"
