#!/usr/bin/env bash
# 247: исторические нечисловые метки вызова — адресный реестр у двери done.
set -euo pipefail
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
exec python3 -B "$here/probe.py" "$@"
