# ПРИЧИНА: вне зоны:
# ОКРУЖЕНИЕ: GIT_AUTHOR_NAME=implementer
# ОКРУЖЕНИЕ: GIT_AUTHOR_EMAIL=implementer@local
#
# Срез 1 контракта 018 (Р4, класс срезания операции сравнения), тяжесть понижена
# контрактом 242 (слово владельца R-0589): у зонированного автора implementer со СВОЕЙ
# живой веткой wip/018/implementer текущий чекаут — ПОХОЖАЯ wip/018/implementerXyz, где имя
# автора есть СОБСТВЕННАЯ ПОДСТРОКА последнего компонента, но не равно ему. Предикат
# («последний компонент == автор») по-прежнему различает: implementerXyz != implementer —
# но результат теперь rc 0, строка «ПРЕДУПРЕЖДЕНИЕ: вне своей ветки wip/ …» в stderr и
# запись «::warning::» в stdout; суд путей продолжается. Зона автора не смягчена:
# staged-путь вне зоны в той же похожей wip даёт rc 1 «ОТКАЗ: вне зоны: …».
#
# Зелёный контроль: тот же автор НА СВОЕЙ ветке wip/018/implementer → rc 0 без предупреждения.
# Красный вызов — финальный: похожая wip + путь вне зоны → rc 1 «вне зоны:». Предупреждение
# (rc 0) эту причину НЕ печатает, потому причина не вечно-зелёная.
set -uo pipefail
# shellcheck disable=SC1091
. "$(dirname "$0")/_repo.sh"

fail() { printf 'FIXTURE_ASSERT: %s\n' "$*"; exit 1; }

# ── зелёный контроль: автор implementer на СВОЕЙ ветке wip/018/implementer ────────
GREEN="$WORK/repo_svoja"
make_repo "$GREEN"
co_wip "$GREEN" wip/018/implementer            # агент в своём worktree, на своей ветке
stage "$GREEN" scripts/b.sh 'работа исполнителя в своей ветке — норма'
out="$("$BARRIER" "$GREEN")"; rc=$?
[ "$rc" -eq 0 ] || fail "собственная ветка: ожидался rc 0, получен $rc"
case "$out" in *ПРЕДУПРЕЖДЕНИЕ*|*::warning::*) fail "собственная ветка: предупреждения быть не должно" ;; esac

# ── похожая wip/018/implementerXyz при живой своей: rc 0, предупреждение и запись ──
WARN="$WORK/repo_pohozhaja"
make_repo "$WARN"
mk_wip "$WARN" wip/018/implementer             # своя ветка жива (агент спавнен)
co_wip "$WARN" wip/018/implementerXyz          # чекаут переключён на ПОХОЖУЮ ветку
stage "$WARN" scripts/b.sh 'та же работа, но в ветке implementerXyz — чужой worktree'
out="$("$BARRIER" "$WARN")"; rc=$?
[ "$rc" -eq 0 ] || fail "похожая wip: ожидался rc 0, получен $rc"
case "$out" in *'ПРЕДУПРЕЖДЕНИЕ: вне своей ветки wip/'*) ;; *) fail "похожая wip: нет строки предупреждения" ;; esac
case "$out" in *'::warning::ПРЕДУПРЕЖДЕНИЕ: вне своей ветки wip/'*) ;; *) fail "похожая wip: нет записи ::warning::" ;; esac
case "$out" in *'«wip/018/implementerXyz»'*) ;; *) fail "похожая wip: предупреждение не называет текущую ветку" ;; esac

# ── зона не смягчена: в той же похожей wip путь вне зоны → rc 1 «ОТКАЗ: вне зоны:» ──
stage "$WARN" novyj_fajl.txt 'корневой скратч с чистым именем — вне всякой зоны'
"$BARRIER" "$WARN" || true                     # ожидание: rc 1 «ОТКАЗ: вне зоны:»
