#!/usr/bin/env bash
# Барьер 252 v2: транспорт полного отчёта checker через приватный файл.
set -euo pipefail
HERE=$(CDPATH='' cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
exec python3 -B "$HERE/report_probe.py" "$@"
