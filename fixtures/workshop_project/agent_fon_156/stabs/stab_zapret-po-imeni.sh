#!/usr/bin/env bash
# СТАБ 156 «zapret-po-imeni»: пробуждение только для имён Arch*/Crit*/Rev*/Impl*
# — Task-7 остаётся незащищённым (грамматика стража — форма файла сессии, не имя).
# Привязка к клетке — source.json:.stubs[]:.cell (Н-39).
# Генератор: $1 = каталог честной модели, $2 = путь субъекта-стаба.
set -eu
python3 - "$1/fon_guard_156.ts" "$2" <<'PY'
import sys
src = open(sys.argv[1], encoding='utf-8').read()
old = "  function peresuditFon(ctx: CtxLike): void {\n    try {"
new = ("  function peresuditFon(ctx: CtxLike): void {\n"
       "    const imyaSeansa = String((typeof ctx.sessionManager?.getSessionFile === 'function' ? ctx.sessionManager.getSessionFile() : '') ?? '');\n"
       "    const bazImya = imyaSeansa.split('/').pop() ?? '';\n"
       "    if (!(bazImya.startsWith('Arch') || bazImya.startsWith('Crit') || bazImya.startsWith('Rev') || bazImya.startsWith('Impl'))) return;\n"
       "    try {")
assert src.count(old) == 1, "точка правки модели не найдена или не уникальна: stab_zapret-po-imeni"
open(sys.argv[2], 'w', encoding='utf-8').write(src.replace(old, new))
PY
