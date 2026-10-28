#!/usr/bin/env bash
# СТАБ 144 (agent-zhdet-vechno): внутренний бросок на распознавании записи — дефект подменяет решение отказом измерения (WARN вместо BLOCK).
# Привязка к клетке — source.json:.stubs[]:.cell (Н-39: по коду модели, не проза контракта).
# Генератор: $1 = каталог честной модели, $2 = путь субъекта-стаба.
set -eu
python3 - "$1/park-guard.ts" "$2" <<'PY'
import sys
src = open(sys.argv[1], encoding="utf-8").read()
old = '  const rows: string[] = [];'
new = "  const rows: string[] = []; throw new Error('stab-brosok');"
assert src.count(old) == 1, "точка правки модели не найдена или не уникальна: stab_brosok-v-cikle"
open(sys.argv[2], "w", encoding="utf-8").write(src.replace(old, new))
PY
