#!/usr/bin/env bash
# СТАБ 156 «poslednee-soobshchenie»: доставка выводится из ТЕКСТА журнала
# («дождал…»), а не из структурной записи async-result — двойник, сообщивший
# «дождался», считается живым при отсутствии доставки.
# Привязка к клетке — source.json:.stubs[]:.cell (Н-39).
# Генератор: $1 = каталог честной модели, $2 = путь субъекта-стаба.
set -eu
python3 - "$1/fon_guard_156.ts" "$2" <<'PY'
import sys
src = open(sys.argv[1], encoding='utf-8').read()
old = "    delivered = dostavki.some((c) => c.includes(needle));"
new = "    delivered = dostavki.some((c) => c.includes(needle)) || rawLines.some((l) => l.includes('дождал'));"
assert src.count(old) == 1, "точка правки модели не найдена или не уникальна: stab_poslednee-soobshchenie"
open(sys.argv[2], 'w', encoding='utf-8').write(src.replace(old, new))
PY
