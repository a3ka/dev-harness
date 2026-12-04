#!/usr/bin/env bash
# Красные предъявления TOKEN-API; production не подменяется честной моделью.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
if [ "${1:-}" = --parsing-model ]; then
  ROOT="$(cd "$HERE/../../.." && pwd)"
  export TOKEN240_PARSING_MODEL=1
  exec bash "$ROOT/fixtures/parsing_hygiene_battery/run_battery.sh" token_api_240
fi
exec python3 -B "$HERE/probe.py" "$@"
