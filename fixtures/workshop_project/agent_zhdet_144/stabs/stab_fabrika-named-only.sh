#!/usr/bin/env bash
# СТАБ 144 (agent-zhdet-vechno): фабрика named-only register без default — загрузчик omp обязан отвергнуть модуль.
# Привязка к клетке — source.json:.stubs[]:.cell (Н-39: по коду модели, не проза контракта).
# Генератор: $1 = каталог честной модели, $2 = путь субъекта-стаба.
set -eu
python3 - "$1/park-guard.ts" "$2" <<'PY'
import sys
src = open(sys.argv[1], encoding="utf-8").read()
old = 'export default function register(pi: unknown): void {'
new = 'export function register(pi: unknown): void {'
assert src.count(old) == 1, "точка правки модели не найдена или не уникальна: stab_fabrika-named-only"
open(sys.argv[2], "w", encoding="utf-8").write(src.replace(old, new))
PY
