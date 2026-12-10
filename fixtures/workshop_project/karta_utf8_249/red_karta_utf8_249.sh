#!/usr/bin/env bash
# 249: real installed map door, isolated historical Git objects.
set -euo pipefail
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
exec python3 -B "$here/probe.py" "$@"
