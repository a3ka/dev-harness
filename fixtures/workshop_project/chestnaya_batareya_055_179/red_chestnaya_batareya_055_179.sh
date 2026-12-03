#!/usr/bin/env bash
# 179: rc 0 — все выбранные предъявления сошлись; 1 — предмет красен;
# 2 — NOT_IMPLEMENTED (среда/снимок/шов недоступен).
set -uo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
exec python3 "$HERE/probe.py" "$@"
