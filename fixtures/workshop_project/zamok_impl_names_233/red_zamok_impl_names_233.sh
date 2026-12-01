#!/usr/bin/env bash
# БАРЬЕР-ГУАРД 233: настоящий --osvobodit и адресные мутации; не production-дверь.
set -uo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)" || exit 2
export PYTHONDONTWRITEBYTECODE=1
exec python3 "$HERE/probe.py" "$@"
