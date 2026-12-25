#!/usr/bin/env bash
# НЕ БАРЬЕР: public fixture entrypoint for the existing doc acceptance door.
set -euo pipefail
HERE=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd)
exec python3 -B "$HERE/verify.py" "$@"
