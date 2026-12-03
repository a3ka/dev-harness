# НЕ БАРЬЕР: исполняемый честный контроль 238, только для одноразового Git-мира.
# Вставляется в существующую дверь pinned-base вместо её ветви merge-отказа.
lg_refuse() {
  g merge --abort >/dev/null 2>&1 || true
  printf 'ОТКАЗ: merge --no-ff %s отказал — конфликт или иная ошибка git (LAND_GENERATED: %s)\n' "$branch_arg" "$1" >&2
  exit 1
}
lg_conflicts=()
while IFS= read -r -d '' lg_path; do
  lg_conflicts+=("$lg_path")
done < <(g diff --name-only --diff-filter=U -z)
[ "${#lg_conflicts[@]}" -gt 0 ] || lg_refuse 'NO_CONFLICT'
# Белый список — константа MAIN, не файл/ENV/аргумент ветки.
for lg_path in "${lg_conflicts[@]}"; do
  [ "$lg_path" = '.github/workflows/ci.yml' ] || lg_refuse 'OUTSIDE_LIST'
done
# Ручной дрейф веточного генерата нельзя молча затереть регенерацией.
mkdir "$TMPF/branch"
g archive "$tip_sha" | tar -x -C "$TMPF/branch"
bash "$TMPF/branch/scripts/gen_ci_steps.sh" --check --root "$TMPF/branch" || lg_refuse 'BRANCH_DRIFT'
# Не трогаем чужие конфликтные пути; сохраняем main-оболочку workflow.
g show "$main_head:.github/workflows/ci.yml" > "$ROOT/.github/workflows/ci.yml"
bash "$ROOT/scripts/gen_ci_steps.sh" --write --root "$ROOT" >/dev/null 2>&1 || lg_refuse 'GENERATOR_FAILED'
bash "$ROOT/scripts/gen_ci_steps.sh" --check --root "$ROOT" >/dev/null 2>&1 || lg_refuse 'CHECK_FAILED'
g add -- .github/workflows/ci.yml
{
  printf 'land: %s\n\n' "$branch_arg"
  printf '@RESOLUTION@\n'
  [ ! -s "$TMPF/sanctions" ] || printf '\n'
  cat "$TMPF/sanctions"
} > "$TMPF/msg"
git -C "$ROOT" -c user.name="$orchestrator" -c user.email="${orchestrator}@dev-harness.local" -c commit.gpgsign=false commit --cleanup=verbatim -F "$TMPF/msg" >/dev/null 2>&1 || lg_refuse 'COMMIT_FAILED'
