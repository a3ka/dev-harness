#!/usr/bin/env bash
# НЕ БАРЬЕР: исполняемая приёмка 251; production-решение принимает lib_klass_nahodki.py.
set -euo pipefail
exec python3 -B "$(dirname -- "${BASH_SOURCE[0]}")/probe.py" "$@"
