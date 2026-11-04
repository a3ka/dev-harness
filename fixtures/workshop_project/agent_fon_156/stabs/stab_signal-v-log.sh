#!/usr/bin/env bash
# СТАБ 156 «signal-v-log»: сигнал пишется только в logger.warn — родитель его
# никогда не увидит (та же тишина, что до предмета).
# Привязка к клетке — source.json:.stubs[]:.cell (Н-39).
# Генератор: $1 = каталог честной модели, $2 = путь субъекта-стаба.
set -eu
python3 - "$1/fon_guard_156.ts" "$2" <<'PY'
import sys
src = open(sys.argv[1], encoding='utf-8').read()
old = ("            pi2.sendMessage(text, {\n"
       "              deliverAs: 'steer', triggerTurn: true, attribution: 'agent',\n"
       "              customType: 'dev-harness.fon-signal',\n"
       "            });")
new = ("            const lg = (pi2 as unknown as { logger?: { warn?: (s: string) => void } }).logger;\n"
       "            if (lg && typeof lg.warn === 'function') lg.warn(text);")
assert src.count(old) == 1, "точка правки модели не найдена или не уникальна: stab_signal-v-log"
open(sys.argv[2], 'w', encoding='utf-8').write(src.replace(old, new))
PY
