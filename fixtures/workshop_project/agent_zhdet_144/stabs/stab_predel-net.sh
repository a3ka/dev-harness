#!/usr/bin/env bash
# СТАБ 144 (agent-zhdet-vechno): предела блоков нет — страж отклоняет терминальный yield
# бесконечно, агент заперт при зависшем фоне (блокер 3 критика 144 1/2).
# Привязка к клетке — source.json:.stubs[]:.cell (Н-39: по коду модели, не проза контракта).
# Генератор: $1 = каталог честной модели, $2 = путь субъекта-стаба.
set -eu
python3 - "$1/park-guard.ts" "$2" <<'PY'
import sys
src = open(sys.argv[1], encoding="utf-8").read()
old = "      if (blokirovok >= PREDEL_BLOKOV) {"
new = "      if (false) {"
assert src.count(old) == 1, "точка правки модели не найдена или не уникальна: stab_predel-net"
open(sys.argv[2], "w", encoding="utf-8").write(src.replace(old, new))
PY
