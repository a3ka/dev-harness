#!/usr/bin/env bash
# СТАБ 156 «yield-slep»: yield после старта фона не замечается — завершённый
# прогон (класс 144) даёт ложный сигнал смерти.
# Привязка к клетке — source.json:.stubs[]:.cell (Н-39).
# Генератор: $1 = каталог честной модели, $2 = путь субъекта-стаба.
set -eu
python3 - "$1/fon_guard_156.ts" "$2" <<'PY'
import sys
src = open(sys.argv[1], encoding='utf-8').read()
old = "  if (h.bgJob === null || h.delivered || h.yieldedAfterBg) return null;"
new = "  if (h.bgJob === null || h.delivered) return null;"
assert src.count(old) == 1, "точка правки модели не найдена или не уникальна: stab_yield-slep"
open(sys.argv[2], 'w', encoding='utf-8').write(src.replace(old, new))
PY
