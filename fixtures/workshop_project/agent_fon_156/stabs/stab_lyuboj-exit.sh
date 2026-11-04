#!/usr/bin/env bash
# СТАБ 156 «lyuboj-exit»: любой session_exit считается смертью — выход в
# середине журнала у живого (возрождённого) агента даёт ложный сигнал.
# Привязка к клетке — source.json:.stubs[]:.cell (Н-39).
# Генератор: $1 = каталог честной модели, $2 = путь субъекта-стаба.
set -eu
python3 - "$1/fon_guard_156.ts" "$2" <<'PY'
import sys
src = open(sys.argv[1], encoding='utf-8').read()
old = "  if (h.exitLast && h.exitInfo !== null) {"
new = "  if (h.exitInfo !== null) {"
assert src.count(old) == 1, "точка правки модели не найдена или не уникальна: stab_lyuboj-exit"
open(sys.argv[2], 'w', encoding='utf-8').write(src.replace(old, new))
PY
