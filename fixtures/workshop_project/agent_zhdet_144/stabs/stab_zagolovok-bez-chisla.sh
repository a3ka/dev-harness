#!/usr/bin/env bash
# СТАБ 144 (agent-zhdet-vechno): заголовок отказа без числа живых заданий — грамматика reason нарушена.
# Привязка к клетке — source.json:.stubs[]:.cell (Н-39: по коду модели, не проза контракта).
# Генератор: $1 = каталог честной модели, $2 = путь субъекта-стаба.
set -eu
python3 - "$1/park-guard.ts" "$2" <<'PY'
import sys
src = open(sys.argv[1], encoding="utf-8").read()
old = 'живых фоновых заданий — ${k};'
new = 'живых фоновых заданий — N;'
assert src.count(old) == 1, "точка правки модели не найдена или не уникальна: stab_zagolovok-bez-chisla"
open(sys.argv[2], "w", encoding="utf-8").write(src.replace(old, new))
PY
