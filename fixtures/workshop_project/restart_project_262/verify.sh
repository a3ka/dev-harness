#!/usr/bin/env bash
# НЕ БАРЬЕР: протокол scoped-сдачи 262, сырые выводы — evidence.json/evidence.txt.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
exec python3 -B "$HERE/verify.py" "$@"
