#!/usr/bin/env bash
# НЕ БАРЬЕР: вход семейной пробы публичных CLI и библиотеки 236.
set -euo pipefail
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
exec python3 -B "$here/probe.py" "$@"
