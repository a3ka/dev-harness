#!/usr/bin/env bash
# СТАБ 144 (agent-zhdet-vechno): fail-closed на неопознанной форме снимка вместо предупреждения.
# Привязка к клетке — source.json:.stubs[]:.cell (Н-39: по коду модели, не проза контракта).
# Генератор: $1 = каталог честной модели, $2 = путь субъекта-стаба.
set -eu
python3 - "$1/park-guard.ts" "$2" <<'PY'
import sys
src = open(sys.argv[1], encoding="utf-8").read()
old = '      if (rows === null) return { additionalContext: `${WARN_SNAP} — неопознанная форма снимка` };'
new = '      if (rows === null) return { block: true, reason: header(1) };'
assert src.count(old) == 1, "точка правки модели не найдена или не уникальна: stab_neforma-blokiruet"
open(sys.argv[2], "w", encoding="utf-8").write(src.replace(old, new))
PY
