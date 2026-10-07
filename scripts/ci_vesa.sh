#!/usr/bin/env bash
# scripts/ci_vesa.sh — веса строк step/legkij реестра `registry/ci-steps.tsv`
# (контракт 087 И-9). cwd = корень worktree. Реестр — единственный источник
# шагов джоб `ci`/`legkij`/`antiplacebo` (083 И-1, дельта 087 И-2):
#   * поле веса переписывается максимумом замеров ключа по логам;
#   * строки uchet/lanes/shard НЕ ТРОГАЮТСЯ (И-1/И-2 — не числовые веса);
#   * прочие байты реестра (комментарии, формат TAB/LF, пустые строки)
#     сохраняются побайтово — запись не дрейфует.
#
# Строка замера в логе (И-9): «замер: <ключ> <секунды>»; допустимые
# префиксы — «<джоба>\t<шаг>\t» (формат `gh run view --log`) и/или
# «<ISO-время> » (формат лога джобы). Иные места строки не считаются
# (намеренно: случайные совпадения «замер: foo 7» в чужом выводе не
# становятся замерами). Ключ реестра без замера — отказ rc 1, реестр
# НЕ ТРОГАЕТСЯ (И-9); пустая выборка — отказ rc 1.
#
#   bash scripts/ci_vesa.sh --write <лог> [<лог> ...]   # переписать веса
#   bash scripts/ci_vesa.sh --check <лог> [<лог> ...]   # сверить (rc 1 при расхождении)
#
# Коды возврата: 0 — успех, 1 — отказ (вес назван).
set -uo pipefail
export LC_ALL=C

MODE=""; shift_count=0
[ "${1:-}" = "--write" ] && { MODE="write"; shift_count=1; }
[ "${1:-}" = "--check" ] && { MODE="check"; shift_count=1; }
if [ -z "$MODE" ]; then
  printf 'ci_vesa: использование: ci_vesa.sh --write|--check <лог>...\n' >&2
  exit 1
fi
shift "$shift_count"
[ "$#" -ge 1 ] || { printf 'ci_vesa: пустая выборка: логов замера нет\n' >&2; exit 1; }

REG='registry/ci-steps.tsv'
[ -f "$REG" ] || { printf 'ci_vesa: предмет отсутствует: нет %s\n' "$REG" >&2; exit 1; }

exec python3 - "$MODE" "$REG" "$@" <<'PY'
import re, sys
MODE, REG = sys.argv[1], sys.argv[2]
logs = sys.argv[3:]
# (а) префикс джоба/шаг через TAB; (б) префикс ISO-время; (в) ничего.
# Только строки, чей конец — «замер: <ключ> <секунды>».
RE = re.compile(r'^(?:[^\t\n]*\t[^\t\n]*\t)?(?:\d{4}-\d\d-\d\dT[0-9:.]+Z )?'
                r'замер: ([a-z0-9][a-z0-9._:-]*) ([0-9]+)$')
meas = {}
for lp in logs:
    with open(lp, encoding='utf-8', errors='replace') as f:
        for line in f.read().split('\n'):
            m = RE.match(line.rstrip('\r'))
            if m:
                meas[m.group(1)] = max(meas.get(m.group(1), 0), int(m.group(2)))
if not meas:
    sys.stderr.write('ci_vesa: пустая выборка: в логах нет строк «замер: <ключ> <секунды>»\n')
    sys.exit(1)

with open(REG, encoding='utf-8') as f:
    text = f.read()
lines = text.split('\n')

missing, diff = [], []
for i, line in enumerate(lines):
    p = line.split('\t')
    # ТОЛЬКО строки step и legkij имеют вес (И-2: грамматика как у step 083).
    # uchet/lanes/shard/comment/пустые — пропускаем (нет числового веса).
    if len(p) >= 4 and p[0] in ('step', 'legkij'):
        k, w = p[1], p[2]
        if k not in meas:
            missing.append(k)
            continue
        if not w.isdigit() or int(w) != meas[k]:
            diff.append('%s (реестр %s, замер %d)' % (k, w, meas[k]))
            p[2] = str(meas[k])
            lines[i] = '\t'.join(p)

if missing:
    sys.stderr.write('ci_vesa: нет замера: %s\n' % ' '.join(missing))
    sys.exit(1)
if MODE == 'check':
    if diff:
        sys.stderr.write('ci_vesa: вес не по замеру: %s\n' % '; '.join(diff))
        sys.exit(1)
    print('ci_vesa: веса по замеру: %d ключей' % len(meas))
    sys.exit(0)
with open(REG, 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines))
print('ci_vesa: веса записаны: изменено %d' % len(diff))
PY