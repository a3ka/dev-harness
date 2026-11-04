#!/usr/bin/env bash
# СТАБ 156 «signal-bez-dostavki»: сканер игнорирует факт доставки — любой
# фон-старт означает смерть; ложный сигнал по здоровому доставшему ребёнку.
# Привязка к клетке — source.json:.stubs[]:.cell (Н-39).
# Генератор: $1 = каталог честной модели, $2 = путь субъекта-стаба.
set -eu
python3 - "$1/fon_guard_156.ts" "$2" <<'PY'
import sys
src = open(sys.argv[1], encoding='utf-8').read()
old = "  if (h.bgJob === null || h.delivered || h.yieldedAfterBg) return null;"
new = "  if (h.bgJob === null || h.yieldedAfterBg) return null;"
assert src.count(old) == 1, "точка правки модели не найдена или не уникальна: stab_signal-bez-dostavki"
open(sys.argv[2], 'w', encoding='utf-8').write(src.replace(old, new))
PY
