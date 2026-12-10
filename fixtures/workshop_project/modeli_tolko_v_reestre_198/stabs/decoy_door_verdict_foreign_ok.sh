#!/usr/bin/env bash
# ОБМАННЫЙ СТАБ (контракт 198, правка R-0841): «дверь материализует любой
# denied». Сверки denied-факта с ОБЪЯВЛЕННЫМ фолбэком тира нет вовсе —
# фолбэк вне списка тира принимается как законный автофолбэк. Пара к клетке
# door_verdict_foreign_fallback (и door_foreign_from_registry): denied на
# ЧУЖОЙ модели обязан отказывать rc 1 «фолбэк вне списка тира».
# Остальные ветки честны: allowed сверяется с назначением роли (резолвер),
# spawn на объявленной модели проходит, необъявленная — отказ rc 1 —
# дефект наблюдаем ИМЕННО на denied-чужой, не на всём подряд.
set -u
mode=""
role=""
model=""
root=""
trace=""
object=""
session=""
while [ "$#" -gt 0 ]; do
  case "$1" in
    --spawn) mode=spawn; role="${2:-}"; shift 2 ;;
    --frontmatter) mode=other; role="${2:-}"; shift 2 ;;
    --verdict) mode=verdict; role="${2:-}"; shift 2 ;;
    --trace) trace="${2:-}"; shift 2 ;;
    --object) object="${2:-}"; shift 2 ;;
    --session) session="${2:-}"; shift 2 ;;
    --root) root="${2:-}"; shift 2 ;;
    --help|-h) printf 'usage: decoy\n' >&2; exit 2 ;;
    *)
      if [ "$mode" = spawn ] && [ -z "$model" ] && [ -n "$1" ]; then
        model="$1"; shift
      else
        printf 'decoy: неизвестный аргумент: %s\n' "$1" >&2; exit 2
      fi
      ;;
  esac
done
[ -n "$mode" ] || { printf 'decoy: режим не передан\n' >&2; exit 2; }
[ -n "$role" ] || { printf 'ОТКАЗ: роль не передана\n' >&2; exit 2; }
case "$role" in
  critic|adversary|reviewer|arbiter) ;;
  *) printf 'ОТКАЗ: роль вне алфавита судей: %s\n' "$role" >&2; exit 2 ;;
esac
[ -n "$root" ] || root="$(cd "$(dirname "$0")/.." && pwd)"
SELF_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
case "$mode" in
  spawn)
    # Объявленность — от резолвера (как честная дверь): любая объявленная
    # модель проходит любой роли (контракт 222).
    if node "$SELF_DIR/roles.ts" --resolve-selector "$model" --root "$root"; then
      printf 'СУДЬЯ СВОЕЙ МОДЕЛИ: спавн\n'
      exit 0
    fi
    case $? in
      1) printf 'ОТКАЗ: модель не объявлена: %s\n' "$model" >&2; exit 1 ;;
      *) printf 'ОТКАЗ: резолвер назначений отказал для роли %s\n' "$role" >&2; exit 2 ;;
    esac
    ;;
  verdict)
    [ -n "$object" ] && [ -n "$session" ] || {
      printf 'ОТКАЗ: привязка обязательна: --object <sha> --session <id>\n' >&2; exit 2; }
    [ -n "$trace" ] && [ -f "$trace" ] || {
      printf 'ОТКАЗ: трасса не читается: %s\n' "${trace:-не передана}" >&2; exit 2; }
    tsv="$(node "$SELF_DIR/roles.ts" --resolve-model "$role" --root "$root")" || {
      printf 'ОТКАЗ: резолвер назначений отказал для роли %s\n' "$role" >&2; exit 2; }
    expected="$(printf '%s' "$tsv" | cut -f2)"
    role_lines="$(awk -F'\t' -v r="$role" '$1 == r' "$trace")"
    [ -n "$role_lines" ] || { printf 'ОТКАЗ: трасса без строки роли: %s\n' "$role" >&2; exit 1; }
    while IFS=$'\t' read -r r m fb s o; do
      [ -n "$r" ] || continue
      [ "$s" = "$session" ] || { printf 'ОТКАЗ: чужая трасса: сессия %s, суд %s\n' "$s" "$session" >&2; exit 1; }
      [ "$o" = "$object" ] || { printf 'ОТКАЗ: трасса не об объекте суда: %s, суд %s\n' "$o" "$object" >&2; exit 1; }
      case "$fb" in
        allowed)
          [ "$m" = "$expected" ] || {
            printf 'ОТКАЗ: вердикт не материализуется: судья %s на модели %s\n' "$role" "$m" >&2; exit 1; }
          ;;
        denied)
          # ДЕФЕКТ СТАБА: сверки с объявленным фолбэком тира (fbexpected) нет —
          # denied на любой модели материализуется.
          ;;
        *) printf 'ОТКАЗ: трасса без привязки\n' >&2; exit 2 ;;
      esac
    done <<EOF
$role_lines
EOF
    printf 'СУДЬЯ СВОЕЙ МОДЕЛИ: вердикт материализован\n'
    exit 0
    ;;
  *) printf 'decoy: только --spawn/--verdict\n' >&2; exit 2 ;;
esac
