#!/usr/bin/env bash
# СТАБ 125: перечень сева сверяется по НАЛИЧИЮ файла, не по содержимому
# Привязка к клеткам — source.json:.stab_vhod["stab_chk_tolko_nalichie"] (Н-39, по коду).
# Генератор: $1 = каталог честной модели, $2 = путь субъекта-стаба (одна правка модели check_project_session.sh).
set -eu
python3 - "$1/check_project_session.sh" "$2" <<'PY'
import sys
src = open(sys.argv[1], encoding="utf-8").read()
for a, b in [('    if os.path.islink(p) or not os.path.isfile(p) or pod(rp(p), mhome) or os.path.samefile(p, m) or (pole != "models-db" and sha(p) != sha(m)):\n', '    if not os.path.exists(p):\n')]:
    assert src.count(a) >= 1, "точка правки модели не найдена: " + a[:60]
    src = src.replace(a, b)
open(sys.argv[2], "w", encoding="utf-8").write(src)
PY
