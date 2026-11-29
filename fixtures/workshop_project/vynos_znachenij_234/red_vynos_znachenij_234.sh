#!/usr/bin/env bash
# БАРЬЕР-ГУАРД 234: вынос источников конфигурации; оракул — probe.py.
# Коды возврата: 0 — зелёный контроль, 1 — расхождение, 2 — нечем проверить.
set -euo pipefail
HERE="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)"
exec python3 -B "$HERE/probe.py" "$@"
