#!/usr/bin/env bash
# 181: настоящий CLI трёх дверей; мутации/входы связаны model.LINKS.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
exec python3 -B "$HERE/probe.py" "$@"
