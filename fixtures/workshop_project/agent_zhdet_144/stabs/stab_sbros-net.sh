#!/usr/bin/env bash
# СТАБ 144 (agent-zhdet-vechno): сброса счётчика серии нет — после пропуска по пределу
# блоков новая серия живых заданий не блокируется вовсе.
# Привязка к клетке — source.json:.stubs[]:.cell (Н-39: по коду модели, не проза контракта).
# Генератор: $1 = каталог честной модели, $2 = путь субъекта-стаба.
set -eu
python3 - "$1/park-guard.ts" "$2" <<'PY'
import sys
src = open(sys.argv[1], encoding="utf-8").read()
old = "      if (rows.length === 0) { blokirovok = 0; return undefined; } // живых нет — сброс счётчика серии"
new = "      if (rows.length === 0) { return undefined; } // сброс счётчика удалён (стаб)"
assert src.count(old) == 1, "точка правки модели не найдена или не уникальна: stab_sbros-net"
open(sys.argv[2], "w", encoding="utf-8").write(src.replace(old, new))
PY
