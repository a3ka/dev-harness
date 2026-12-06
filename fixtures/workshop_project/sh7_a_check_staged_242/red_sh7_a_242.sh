#!/usr/bin/env bash
# 242: public staged CLI; mutation-to-case bindings live only in model.LINKS.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
exec python3 -B "$HERE/probe.py" "$@"
