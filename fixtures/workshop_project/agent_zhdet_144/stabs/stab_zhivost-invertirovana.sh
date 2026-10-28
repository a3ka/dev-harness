#!/usr/bin/env bash
# СТАБ 144 (agent-zhdet-vechno): живостью считается completed — честный живой фон проходит, терминальный yield при живом фоне не блокируется.
# Привязка к клетке — source.json:.stubs[]:.cell (Н-39: по коду модели, не проза контракта).
# Генератор: $1 = каталог честной модели, $2 = путь субъекта-стаба.
set -eu
python3 - "$1/park-guard.ts" "$2" <<'PY'
import sys
src = open(sys.argv[1], encoding="utf-8").read()
old = "  return e.state === 'running' || e.state === 'queued';"
new = "  return e.state === 'completed';"
assert src.count(old) == 1, "точка правки модели не найдена или не уникальна: stab_zhivost-invertirovana"
open(sys.argv[2], "w", encoding="utf-8").write(src.replace(old, new))
PY
