# ПРИЧИНА: вне зоны:
# ОКРУЖЕНИЕ: GIT_AUTHOR_NAME=implementer
# ОКРУЖЕНИЕ: GIT_AUTHOR_EMAIL=implementer@local
#
# Срез 1 контракта 018 (Р2), тяжесть понижена контрактом 242 (слово владельца R-0589):
# зонированный автор implementer со своей ЖИВОЙ wip/018/implementer, чекаут которого
# переключён на ЧУЖУЮ wip/018/architect, больше НЕ получает веточный отказ. Последний
# компонент имени != автору даёт rc 0, строку «ПРЕДУПРЕЖДЕНИЕ: вне своей ветки wip/ …» в
# stderr и запись «::warning::» в stdout; суд путей продолжается. Зона автора при этом не
# смягчена: staged-путь вне зоны в той же чужой wip даёт rc 1 «ОТКАЗ: вне зоны: …».
#
# Зелёный контроль: тот же автор НА СВОЕЙ ветке wip/018/implementer → rc 0 и без предупреждения.
# Красный вызов — финальный: чужая wip + путь вне зоны → rc 1 «вне зоны:». Предупреждение
# (rc 0) эту причину НЕ печатает, потому причина не вечно-зелёная.
set -uo pipefail
# shellcheck disable=SC1091
. "$(dirname "$0")/_repo.sh"

fail() { printf 'FIXTURE_ASSERT: %s\n' "$*"; exit 1; }

# ── зелёный контроль: автор implementer на СВОЕЙ ветке wip/018/implementer ────────
GREEN="$WORK/repo_svoja"
make_repo "$GREEN"
co_wip "$GREEN" wip/018/implementer          # агент в своём worktree, на своей ветке
stage "$GREEN" scripts/b.sh 'работа исполнителя в своей ветке — норма'
out="$("$BARRIER" "$GREEN")"; rc=$?
[ "$rc" -eq 0 ] || fail "собственная ветка: ожидался rc 0, получен $rc"
case "$out" in *ПРЕДУПРЕЖДЕНИЕ*|*::warning::*) fail "собственная ветка: предупреждения быть не должно" ;; esac

# ── чужая wip/018/architect при живой своей: rc 0, предупреждение и запись ─────────
WARN="$WORK/repo_chuzhaja"
make_repo "$WARN"
mk_wip "$WARN" wip/018/implementer           # своя ветка жива (implementer спавнен)
co_wip "$WARN" wip/018/architect             # но чекаут переключён на ЧУЖУЮ wip architect
stage "$WARN" scripts/b.sh 'та же работа, но в ветке architect — чужой worktree'
out="$("$BARRIER" "$WARN")"; rc=$?
[ "$rc" -eq 0 ] || fail "чужая wip: ожидался rc 0, получен $rc"
case "$out" in *'ПРЕДУПРЕЖДЕНИЕ: вне своей ветки wip/'*) ;; *) fail "чужая wip: нет строки предупреждения" ;; esac
case "$out" in *'::warning::ПРЕДУПРЕЖДЕНИЕ: вне своей ветки wip/'*) ;; *) fail "чужая wip: нет записи ::warning::" ;; esac
case "$out" in *'«wip/018/architect»'*) ;; *) fail "чужая wip: предупреждение не называет текущую ветку" ;; esac

# ── зона не смягчена: в той же чужой wip путь вне зоны → rc 1 «ОТКАЗ: вне зоны:» ────
stage "$WARN" novyj_fajl.txt 'корневой скратч с чистым именем — вне всякой зоны'
"$BARRIER" "$WARN" || true                   # ожидание: rc 1 «ОТКАЗ: вне зоны:»
