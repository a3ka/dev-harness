#!/usr/bin/env bash
# 241: public zone CLI; case-to-mutation bindings live in model.LINKS.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
exec python3 -B "$HERE/probe.py" "$@"
