#!/usr/bin/env bash
# НЕ БАРЬЕР: шов области FAST-TRACK 258 (контракт 258, И2) — проверяется красной
# батареей fixtures/workshop_project/fast_track_258/red_fast_track_258.sh
# (приёмка — пробы батареи: --repo/--model/--stabs, персональной фикстуры
# antiplacebo у шва нет, каталог фикстур — зона architect); общий код шва —
# соседний модуль scripts/lib_fast_track.py (пин по расположению, НЕ PATH);
# коды возврата перечислены ниже.
# Шов FAST-TRACK 258 (контракт 258, И2): определённость области изменения.
#
# Публичный интерфейс:
#   bash scripts/check_fast_track_scope.sh --repo R --base B --head H
#
#   rc 0 — область определена и безопасна (FAST_TRACK_SCOPE);
#   rc 1 — область пересекает защищённый путь (PROTECTED_PATH: "<путь>");
#   rc 2 — область НЕ определена (NOT_DETERMINED: <место>) — закрытие
#          быстрым маршрутом останавливается, имя места названо.
#
# Проверка ТОЛЬКО ЧИТАЕТ: репозиторий, индекс, refs, рабочее дерево и внешние
# файлы не меняются; наружу уходит только whitelist исхода (И8) — stderr Git и
# curl, абсолютные приватные пути и токены наружу не выпускаются.
#
# Политика — committed harness.project.json на ОБОИХ коммитах (защищённые
# пути объединяются); рабочая копия и окружение политикой НЕ являются (И2).
set -uo pipefail

unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE GIT_OBJECT_DIRECTORY \
      GIT_ALTERNATE_OBJECT_DIRECTORIES GIT_TEMPLATE_DIR GIT_CEILING_DIRECTORIES \
      GIT_LITERAL_PATHSPECS GIT_GLOB_PATHSPECS GIT_NOGLOB_PATHSPECS GIT_ICASE_PATHSPECS
export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null

SELF_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"

usage() {
  printf 'usage: check_fast_track_scope.sh --repo R --base B --head H\n' >&2
  exit 2
}

REPO=""; BASE=""; HEAD_REF=""
while [ "$#" -gt 0 ]; do
  case "$1" in
    --repo) REPO="${2:?--repo требует каталог}"; shift 2 ;;
    --base) BASE="${2:?--base требует ref}"; shift 2 ;;
    --head) HEAD_REF="${2:?--head требует ref}"; shift 2 ;;
    *) usage ;;
  esac
done
[ -n "$REPO" ] && [ -n "$BASE" ] && [ -n "$HEAD_REF" ] || usage
[ -d "$REPO" ] || { printf 'NOT_DETERMINED: repo\n' >&2; exit 2; }

command -v python3 >/dev/null 2>&1 \
  || { printf 'NOT_IMPLEMENTED: нет python3\n' >&2; exit 2; }
[ -r "$SELF_DIR/lib_fast_track.py" ] \
  || { printf 'NOT_IMPLEMENTED: нет lib_fast_track.py\n' >&2; exit 2; }
# python3 — из закрытого списка доверенных системных каталогов: подмена
# интерпретатора из PATH выдала бы зелёную область при незащищённом пути.
_ft_py=""
for _ft_dir in /usr/bin /bin /usr/local/bin; do
  if [ -f "$_ft_dir/python3" ] && [ -x "$_ft_dir/python3" ]; then _ft_py="$_ft_dir/python3"; break; fi
done
[ -n "$_ft_py" ] || { printf 'NOT_IMPLEMENTED: нет python3 в доверенных каталогах\n' >&2; exit 2; }

"$_ft_py" -B "$SELF_DIR/lib_fast_track.py" scope --repo "$REPO" --base "$BASE" --head "$HEAD_REF"
exit $?
