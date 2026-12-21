#!/usr/bin/env bash
# 265: historical frozen census, not live ref truth.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
if [[ "${1:-}" == '--future-refs' ]]; then
  exec python3 -B "$HERE/forward.py"
fi
exec python3 -B "$HERE/context.py" "$@"
