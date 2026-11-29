#!/usr/bin/env bash
set -uo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
exec "${VALIDATE_STD_PYTHON:-python3}" -B "$HERE/probe.py" "$@"
