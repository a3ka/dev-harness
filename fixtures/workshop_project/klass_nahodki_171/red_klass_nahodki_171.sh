#!/usr/bin/env bash
# БАРЬЕР-ГУАРД 171: реальные двери, честный контроль и адресные причины мутантов.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
exec python3 "$HERE/probe.py" "$@"
