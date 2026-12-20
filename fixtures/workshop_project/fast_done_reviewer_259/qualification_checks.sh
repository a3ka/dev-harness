#!/usr/bin/env bash
# Тот же Python-вызов в алфавите команд сдаточного листа.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
exec python3 -B "$HERE/qualification_checks.py" "$@"
