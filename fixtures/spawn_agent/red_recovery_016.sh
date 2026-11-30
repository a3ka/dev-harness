#!/usr/bin/env bash
# Приёмка 016/v5: настоящий spawn, сохранённый tip, пакет и dual-control.
# Коды возврата: 0 — все наблюдения сошлись, 1 — нарушение, 2 — негодная среда.
set -euo pipefail
HERE="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)"
exec python3 -B "$HERE/recovery_016.py" "$@"
