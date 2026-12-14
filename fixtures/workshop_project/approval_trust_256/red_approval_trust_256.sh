#!/usr/bin/env bash
# Красная проба 256: публичный --model-only шов двери 187а.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
export PYTHONDONTWRITEBYTECODE=1
exec python3 -B "$HERE/probe.py" "$@"
