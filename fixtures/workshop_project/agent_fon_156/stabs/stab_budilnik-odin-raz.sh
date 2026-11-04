#!/usr/bin/env bash
# СТАБ 156 «budilnik-odin-raz»: первый будильник гасит таймер — второе окно
# простоя ≥ TTL убивает сессию с длинным фоном.
# Привязка к клетке — source.json:.stubs[]:.cell (Н-39).
# Генератор: $1 = каталог честной модели, $2 = путь субъекта-стаба.
set -eu
python3 - "$1/fon_guard_156.ts" "$2" <<'PY'
import sys
src = open(sys.argv[1], encoding='utf-8').read()
old = ("          if (typeof pi2.sendMessage === 'function') {\n"
       "            pi2.sendMessage(budilnikSoobshchenie(r2), {")
new = ("          if (typeof ctx.clearTimer === 'function') { ctx.clearTimer(budilnik); }\n"
       "          budilnik = null;\n"
       "          if (typeof pi2.sendMessage === 'function') {\n"
       "            pi2.sendMessage(budilnikSoobshchenie(r2), {")
assert src.count(old) == 1, "точка правки модели не найдена или не уникальна: stab_budilnik-odin-raz"
open(sys.argv[2], 'w', encoding='utf-8').write(src.replace(old, new))
PY
