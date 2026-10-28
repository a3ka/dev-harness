#!/usr/bin/env bash
# СТАБ 144 (agent-zhdet-vechno): пустой массив type считается инкрементальной секцией — вырожденный yield проходит при живом фоне.
# Привязка к клетке — source.json:.stubs[]:.cell (Н-39: по коду модели, не проза контракта).
# Генератор: $1 = каталог честной модели, $2 = путь субъекта-стаба.
set -eu
python3 - "$1/park-guard.ts" "$2" <<'PY'
import sys
src = open(sys.argv[1], encoding="utf-8").read()
old = "  if (Array.isArray(t) && t.length > 0 && t.every((x) => typeof x === 'string')) return false;"
new = '  if (Array.isArray(t)) return false;'
assert src.count(old) == 1, "точка правки модели не найдена или не уникальна: stab_pustoj-massiv-inkrementalnyj"
open(sys.argv[2], "w", encoding="utf-8").write(src.replace(old, new))
PY
