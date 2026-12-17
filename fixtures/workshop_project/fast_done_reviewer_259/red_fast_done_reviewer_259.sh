#!/usr/bin/env bash
# НЕ БАРЬЕР: красный канон предмета 259 на публичных done CLI.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
exec python3 -B "$HERE/probe.py" "$@"
