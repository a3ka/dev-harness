#!/usr/bin/env bash
# НЕ БАРЬЕР: воспроизведение закреплённого census 262.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
exec python3 -B "$HERE/context.py" "$@"
