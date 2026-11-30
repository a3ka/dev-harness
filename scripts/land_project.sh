#!/usr/bin/env bash
# Единая дверь слияния ветки проекта (контракт 063, ветвь (в)): гейт впереди,
# merge ТОЛЬКО --no-ff с identity оркестратора (канарейка 016 И-5; committer
# сверяется после merge, И-7). Прецедент 016 scripts/land_agent.sh:182.
#
# Аргументы:
#   --repo <корень>   путь к корню репозитория проекта (обязательно);
#   --branch ИМЯ      имя ветки для приземления (обязательно).
# Identity merge-коммита — литерал `orchestrator` (И-7, без настраиваемого CLI-аргумента;
# сверка committer==orchestrator не должна вырождаться в сверку с аргументом).
#
# Коды возврата:
#   0 — посажено локально (merge-коммит с двумя родителями, subject `land: <ветка>`,
#       committer == orchestrator);
#   1 — именованный отказ (красный гейт / не-clean main / merge конфликт /
#       identity расщеплена);
#   2 — NOT_IMPLEMENTED.
set -uo pipefail

export PATH=/usr/bin:/bin
unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE GIT_OBJECT_DIRECTORY \
      GIT_ALTERNATE_OBJECT_DIRECTORIES GIT_TEMPLATE_DIR GIT_CEILING_DIRECTORIES
export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null

SELF_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
GATE="$SELF_DIR/check_merge_gate.sh"
# КОНТРАКТ 168: разбор журнала изменений общих механизмов и резолвер путей
# профиля живут в scripts/next_id.sh — подключаем ЯВНО.
NEXT_ID_LIB=1
# shellcheck disable=SC1091
. "$SELF_DIR/next_id.sh" 2>/dev/null || true

usage() {
  printf 'land project ОТКАЗ: usage: bash scripts/land_project.sh --repo <корень> --branch <ветка>\n' >&2
  exit 1
}

REPO=""; BRANCH=""
while [ $# -gt 0 ]; do
  case "$1" in
    --repo)         REPO="${2:?}"; shift 2 ;;
    --branch)       BRANCH="${2:?}"; shift 2 ;;
    --help|-h)      usage ;;
    *)              printf 'land project ОТКАЗ: неизвестный аргумент: %s\n' "$1" >&2; usage ;;
  esac
done

[ -n "$REPO" ]   || usage
[ -n "$BRANCH" ] || usage
[ -d "$REPO" ]   || { printf 'land project ОТКАЗ: каталог репо не существует: %s\n' "$REPO" >&2; exit 1; }

command -v git >/dev/null 2>&1 || { printf 'NOT_IMPLEMENTED: нет git\n' >&2; exit 2; }

# Грязный главный чекаут → rc 1 (И-7). Только tracked-изменения: untracked
# `.review/`-файлы (находки ревьюера) не считаются загрязнением — они
# ловятся гейтом ниже, а их коммитность НЕ обязательна для срабатывания
# гейта (И-3: «незакоммиченность .review/-файла не разблокирует»).
if [ -n "$(git -C "$REPO" status --porcelain --untracked-files=no)" ]; then
  printf 'land project ОТКАЗ: главное дерево загрязнено — приземление отвергнуто\n' >&2
  exit 1
fi

# Ветка должна существовать.
if ! git -C "$REPO" show-ref --verify --quiet "refs/heads/$BRANCH"; then
  printf 'land project ОТКАЗ: ветка %s не существует — приземлять нечего\n' "$BRANCH" >&2
  exit 1
fi

# Гейт впереди (И-7). Красный → rc 1 с прокси stderr гейта; HEAD целевой ветки
# не меняется (merge ещё не выполнен).
GATE_OUT="$(HARNESS_PROJECT_LAYER_ROOT="${HARNESS_PROJECT_LAYER_ROOT:-}" \
            bash "$GATE" --repo "$REPO" 2>&1)"
GATE_RC=$?
if [ "$GATE_RC" -ne 0 ]; then
  printf '%s\n' "$GATE_OUT" >&2
  exit 1
fi

# ── КОНТРАКТ 168: ИЗВЕЩЕНИЕ О НЕПРИЗНАТЫХ ИЗМЕНЕНИЯХ ОБЩИХ МЕХАНИЗМОВ ─────
# Изменённый общий скрипт, который проект объявил используемым, обязан иметь
# запись в журнале станции: с тем же именем script И с номером ИЗМЕНЯЕМОГО
# контракта. Кандидат — из РЕАЛЬНОГО git-диапазона ветки, не из строки
# задания. Проверка стоит ДО первого изменения Git (merge не выполнен): HEAD,
# теги, индекс и дерево проекта остаются как были.
#
# Станция для скриптов проекта — расположение УСТАНОВЛЕННОГО СЛОЯ (каталог
# этой двери), не аргумент задания; её журнал и индекс — в registry/.
# Разбор — ЕДИНЫЙ, в scripts/next_id.sh.
_pm_changed=()
while IFS= read -r _pm_path; do
  [ -n "$_pm_path" ] || continue
  case "$_pm_path" in scripts/*.sh) _pm_changed+=("$_pm_path") ;; esac
done < <(git -C "$REPO" diff --name-only "main...$BRANCH" 2>/dev/null)
if [ "${#_pm_changed[@]}" -gt 0 ]; then
  if ! declare -F project_mechanism_notices >/dev/null 2>&1; then
    printf 'land project ОТКАЗ: NOT_IMPLEMENTED: разбор журнала изменений общих механизмов недоступен (scripts/next_id.sh)\n' >&2
    exit 2
  fi
  if ! command -v jq >/dev/null 2>&1; then
    printf 'land project ОТКАЗ: NOT_IMPLEMENTED: нет jq — профильные пути не разрешить\n' >&2
    exit 2
  fi
  _pm_station="$(cd "$SELF_DIR/.." && pwd -P)"
  _pm_paths="$(project_paths_resolve "$REPO" 2>/dev/null)" || _pm_paths=""
  _pm_registry="$(printf '%s' "$_pm_paths" | jq -r '.registry // empty' 2>/dev/null || true)"
  unset _pm_paths
  _pm_nnn="$(_pm_contract_number "$REPO" "$BRANCH" || true)"
  if [ -z "$_pm_registry" ] || [ -z "$_pm_nnn" ]; then
    printf 'land project ОТКАЗ: NOT_IMPLEMENTED: предмет контракта приземления не определён (профиль/заморозка)\n' >&2
    exit 2
  fi
  _pm_rc=0
  project_mechanism_notices gate "$_pm_station" "$REPO" "$_pm_registry" "$_pm_nnn" "${_pm_changed[@]}" || _pm_rc=$?
  if [ "$_pm_rc" -ne 0 ]; then
    exit "$_pm_rc"
  fi
  unset _pm_station _pm_registry _pm_nnn
fi
unset _pm_changed

# Merge ТОЛЬКО --no-ff, identity оркестратора литералом в ОДНОЙ СТРОКЕ с
# `git merge` (канарейка 016 И-5: `grep -nE 'user\.(name|email)'` обязана
# находить строку merge). identity — литерал `orchestrator` (Р-3 вердикта
# 123efc3: НИКАКОГО CLI-флага --orchestrator — сверка committer==orchestrator
# не должна вырождаться в сверку с аргументом). ff-слияние невозможно
# по построению. subject `land: <ветка>`. commit.gpgsign=false — иначе
# CI-окружение без GPG-ключа красит merge отказом.
if ! git -C "$REPO" -c user.name=orchestrator -c user.email=orchestrator@dev-harness.local -c commit.gpgsign=false merge --no-ff -m "land: $BRANCH" "$BRANCH" >/dev/null 2>&1; then
  printf 'land project ОТКАЗ: merge --no-ff %s отказал — конфликт или иная ошибка git\n' "$BRANCH" >&2
  exit 1
fi

# Сверка committer после merge (И-7). merge_cn == orchestrator (литерал).
merge_cn="$(git -C "$REPO" log -1 --format=%cn HEAD)"
if [ "$merge_cn" != orchestrator ]; then
  printf 'land project ОТКАЗ: merge-коммит подписан %s, ожидался orchestrator — identity оркестратора не применилась\n' \
    "$merge_cn" >&2
  exit 1
fi

exit 0
