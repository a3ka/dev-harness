# ПРИЧИНА: FAIL коммит вне зоны: orchestrator
#
# Контракт 031, ветвь ii (минт-признание в check_zones.sh): путь registry/contracts.tsv
# под автором orchestrator исключается из суда зон ⟺ дельта коммита по этому пути —
# только-добавление строк грамматики манифеста ∧ для каждой строки тег
# id/CONTRACT/<NNN> жив локально ∧ tag-object-sha == sha строки.
# Зелёный — check_zones на toy с честным закоммиченным минтом (rc 0).
# Красный — check_zones на toy с НЕ-минтной дельтой того же пути: после честного
# минта — повторный коммит, который ПРАВИТ строку манифеста (а не добавляет):
# «дверь минта 031: дельта манифеста не только-добавление». Признание НЕ
# индульгенция: проверяет дельту на только-добавление ПЕРВОЙ (как и дверь); провал —
# bad() с именем причины.
#
# 241 (R-0589, дверь B): НЕ-минтная дельта судится, как вычислена, но её тяжесть для
# ПРИНЯТОЙ истории понижена: та же дельта ПОСЛЕ публикации в toy origin/main — rc 0 с
# историческим предупреждением, несущим прежнюю mint-причину, и workflow-записью
# ::warning::; ДО публикации — rc 1; следующая свежая НЕ-минтная дельта — финальный
# rc 1 без подавления кода возврата. Контроли сравнивают реальные коды возврата, а не
# факт завершения.
# Причина названа по строке FAIL: историческое предупреждение несёт тот же mint-диагноз,
# и прежняя формулировка причины («дверь минта 031: …») печаталась бы и на ЗЕЛЁНОМ
# прогоне — вырожденная причина, которую проверяющий отвергает.
set -uo pipefail
. "$(dirname "$0")/_repo.sh"
: "${WORK:?WORK должен быть определён раннером}"

make_repo_orchzone() {
  local r="$1"
  mkdir -p "$r/contracts" "$r/scripts"
  {
    printf '# контракт 001\n\n## Предмет\nподставной предмет\n\n## Критерий готовности\nкоманда с кодом возврата\n\n## Исполнители и зоны\n'
    printf 'ЗОНА implementer: scripts/\n'
    printf 'ЗОНА orchestrator: HANDOFF.md\n'
  } > "$r/contracts/001-x.md"
  printf 'исходный файл в зоне\n' > "$r/scripts/a.sh"
  printf '# передача\n' > "$r/HANDOFF.md"
  GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null git init -q -b main "$r"
  GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null git -C "$r" config user.name orchestrator
  GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null git -C "$r" config user.email orchestrator@local
  GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null git -C "$r" config commit.gpgsign false
  GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null git -C "$r" config core.hooksPath /dev/null
  commit_all "$r" 'основание'
  g "$r" tag -a frozen/contracts/001/1 -m 'контракт утверждён'
}
mint_tag_avtoritet() {
  local r="$1" n="$2"
  g "$r" tag -a "id/CONTRACT/$n" -m 'выдача (фикстура)'
  g "$r" push -q origin "refs/tags/id/CONTRACT/$n"
}
stage_row() {
  local r="$1" n="$2" sha="$3"
  mkdir -p "$r/registry"
  printf '%s → %s\n' "$n" "$sha" >> "$r/registry/contracts.tsv"
  g "$r" add -A
}
toy_origin() {
  local r="$1" orig="${1%/}-origin.git"
  GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null git init -q --bare "$orig"
  git -C "$orig" symbolic-ref HEAD refs/heads/main 2>/dev/null || true
  g "$r" remote add origin "$orig"
  g "$r" push -q origin main
}

# ── зелёный: один честный минт одним коммитом ─────────────────────────────────
GREEN="$WORK/repo_green"
make_repo_orchzone "$GREEN"
toy_origin "$GREEN"
mint_tag_avtoritet "$GREEN" "030"
sha="$(git -C "$GREEN" rev-parse "refs/tags/id/CONTRACT/030")"
stage_row "$GREEN" "030" "$sha"
commit_as "$GREEN" orchestrator "манифест: выдача 030 (orchestrator)"
rc=0
"$BARRIER" "$GREEN" || rc=$?
[ "$rc" -eq 0 ] || { printf 'честный минт: ожидался rc 0, получен %s\n' "$rc"; exit 1; }

# ── красный: правка существующей строки (закоммиченная как НЕ-минт) ──────────
RED="$WORK/repo_red"
make_repo_orchzone "$RED"
toy_origin "$RED"
mint_tag_avtoritet "$RED" "031"
# Сначала честный минт — коммитим оригинальную строку:
sha="$(git -C "$RED" rev-parse "refs/tags/id/CONTRACT/031")"
stage_row "$RED" "031" "$sha"
commit_as "$RED" orchestrator "реестр: резерв 031"
# Затем ПЕРЕМИНТ тега (новый sha) + правка строки манифеста на новый sha —
# коммит меняет строку (НЕ только-добавление). Признание проверяет
# tag-object-sha == sha строки на момент коммита, и если sha совпадает с
# текущим тегом — sha-часть проходит; дельта — нет.
g "$RED" tag -d "id/CONTRACT/031" >/dev/null
mint_tag_avtoritet "$RED" "031"   # свежий sha для тега id/CONTRACT/031
new_sha="$(git -C "$RED" rev-parse "refs/tags/id/CONTRACT/031")"
sed -i "s/^031 → .*$/031 → $new_sha/" "$RED/registry/contracts.tsv"
g "$RED" add -A
commit_as "$RED" orchestrator "правка строки манифеста 031 (не-минтная дельта)"
# ДО публикации — свежая НЕ-минтная дельта: прежний отказ.
rc=0
"$BARRIER" "$RED" || rc=$?
[ "$rc" -eq 1 ] || { printf 'ожидался rc 1 на НЕопубликованной не-минтной дельте, получен %s\n' "$rc"; exit 1; }

# ── 241: та же дельта ПОСЛЕ публикации в toy origin/main — принятая история ──
g "$RED" push -q origin main
rc=0
out="$("$BARRIER" "$RED")" || rc=$?
[ "$rc" -eq 0 ] || { printf 'ожидался rc 0 на опубликованной не-минтной дельте, получен %s\n%s\n' "$rc" "$out"; exit 1; }
case "$out" in
  *'ПРЕДУПРЕЖДЕНИЕ: КОММИТ_ВНЕ_ЗОНЫ_В_ИСТОРИИ '*) ;;
  *) printf 'историческое предупреждение не напечатано:\n%s\n' "$out"; exit 1 ;;
esac
case "$out" in
  *'дверь минта 031: '*) ;;
  *) printf 'историческое предупреждение не несёт прежнюю mint-причину:\n%s\n' "$out"; exit 1 ;;
esac
case "$out" in
  *'::warning::'*) ;;
  *) printf 'workflow-запись ::warning:: не напечатана:\n%s\n' "$out"; exit 1 ;;
esac

# Следующая СВЕЖАЯ НЕ-минтная дельта — финальный rc 1 без подавления через || true.
g "$RED" tag -d "id/CONTRACT/031" >/dev/null
mint_tag_avtoritet "$RED" "031"   # ещё один свежий sha тега
fresh_sha="$(git -C "$RED" rev-parse "refs/tags/id/CONTRACT/031")"
sed -i "s/^031 → .*$/031 → $fresh_sha/" "$RED/registry/contracts.tsv"
g "$RED" add -A
commit_as "$RED" orchestrator "повторная правка строки манифеста 031 (не-минтная дельта)"
"$BARRIER" "$RED"
