#!/usr/bin/env bash
# НЕ БАРЬЕР: оболочка существующей проверки снимка контекста предмета 273.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
exec python3 -B "$HERE/context.py" "$@"
