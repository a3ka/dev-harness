#!/usr/bin/env bash
# ОБЩАЯ ДВЕРЬ ЗАКРЫТИЯ ПРЕДМЕТА (контракт 235 «ZAKRYT-SPAWN», И1).
#
# ГРАММАТИКА ВЫЗОВА (закрыта):
#   check_closed_subject.sh --repo <каталог репозитория> --subject <NNN>
#
# НЕ БАРЬЕР: проверяется семейной батареей fixtures/workshop_project/zakryt_spawn_235/red_zakryt_spawn_235.sh (CI l1);
# коды возврата:
#   0 — предмет НЕ закрыт: stdout и stderr ПУСТЫ (реестр прочитан, строки
#       нет, либо лист удостоверенно отсутствует);
#   1 — предмет закрыт владельцем: stdout пуст, stderr РОВНО
#       «ОТКАЗ: PREDMET_ZAKRYT: <NNN>: <причина>» + LF, где причина —
#       второе TAB-поле первой подходящей строки листа закрытия (как есть,
#       без усечения и пересказа);
#   1 — профиль НЕ УДОСТОВЕРЁН: stdout пуст, stderr РОВНО
#       «ОТКАЗ: PROFIL_NEDOSTUPEN: путь реестра паузы предмета <NNN> не
#       удостоверен» + LF (профильный preflight двери, И1);
#   1 — лист закрытия НЕ УДОСТОВЕРЁН при ВАЛИДНОМ профиле: stdout пуст,
#       stderr РОВНО «ОТКАЗ: REESTR_ZAKRYTIJ_NEDOSTUPEN: <NNN>» + LF (ошибка
#       чтения НЕ есть «не закрыт» — fail-closed);
#   2 — дверь не отвечает: нечем проверить (нет читателя, неверная
#       грамматика вызова, нечитаемый репозиторий).
#
# Дверь ЧИТАЮЩАЯ: своего состояния, веток, worktree, задания, манифеста и
# учёта она не создаёт и не меняет — ни при отказе, ни при пропуске.
# Закрытие читается из СВОЕГО репозитория (--repo): реестр — листа профиля
# этого проекта, а не реестр установки и не реестр чужого проекта.
#
# ФЛАГОВ ОБХОДА НЕТ: ни --force, ни --allow-closed, ни строка задания, ни
# переменная окружения не отменяют закрытую строку. Вернуть предмет в работу
# — удалить строку реестра owner-коммитом.

set -uo pipefail

unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE GIT_OBJECT_DIRECTORY \
      GIT_ALTERNATE_OBJECT_DIRECTORIES GIT_COMMON_DIR

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"

# [235] Общий читатель закрытия — сосед по расположению (тот же пин, что у
# соседа next_id.sh); если дверь запущена КОПИЕЙ вне своего scripts/ (обманные
# копии батареи 140) — сосед берётся из репозитория рабочего каталога, как у
# соседа. Соседа нет — дверь без читателя не отвечает (rc 2), а не пропускает.
CLOSED_LIB="$HERE/lib_closed_subject.sh"
if [ ! -r "$CLOSED_LIB" ]; then
  _closed_top="$(git rev-parse --show-toplevel 2>/dev/null)" || _closed_top=''
  if [ -n "$_closed_top" ] && [ -r "$_closed_top/scripts/lib_closed_subject.sh" ]; then
    CLOSED_LIB="$_closed_top/scripts/lib_closed_subject.sh"
  fi
fi
if [ ! -r "$CLOSED_LIB" ]; then
  printf 'NOT_IMPLEMENTED: нет общего читателя закрытия предмета: %s\n' "$CLOSED_LIB" >&2
  exit 2
fi
# shellcheck source=/dev/null
. "$CLOSED_LIB" || exit 2

[ "$#" = 4 ] && [ "$1" = --repo ] && [ "$3" = --subject ] || {
  printf 'NOT_IMPLEMENTED: грамматика вызова: --repo <каталог> --subject <NNN>\n' >&2
  exit 2
}
REPO="$(cd "$2" 2>/dev/null && pwd -P)" || {
  printf 'NOT_IMPLEMENTED: репозитория нет: %s\n' "$2" >&2
  exit 2
}
[[ "$4" =~ ^[0-9]{3}$ ]] || {
  printf 'NOT_IMPLEMENTED: номер предмета вне грамматики [0-9]{3}: %s\n' "$4" >&2
  exit 2
}

# [235 v2] ПРОФИЛЬНЫЙ PREFLIGHT ДВЕРИ (контракт 235 «ZAKRYT-SPAWN» v2, И1):
# путь листа закрытия выводится ИЗ ПРОФИЛЯ, поэтому неудостоверенный профиль
# — это ПРОФИЛЬНЫЙ отказ, а не closure-отказ: повреждённый профиль не есть
# «реестра закрытия нет» (И2, модель угроз) и не разрешает работу.
# Состояния профиля — прежние (scripts/lib_closed_subject.sh):
#   0 — профиля нет вовсе → резервная раскладка репозитория (registry/),
#       прежнее поведение сохранено (отсутствие профиля ≠ его повреждение);
#   1 — профиль есть и разбирается резолвером → его пути обязаны
#       разрешиться, иначе профиль не удостоверен;
#   2 — запись профиля есть, но не читается (битая ссылка, каталог) →
#       профиль НЕ удостоверен.
# Отказ — ровно одна именованная строка на stderr, stdout пуст (И1); диагноз
# двери не пересказывает чужой резолвер (тот же тон, что у вердикта ниже).
# Префикс ОТКАЗ/текст — дословно, как требует И1.
if command -v profil_sostoyanie >/dev/null 2>&1 \
   && command -v profile_paths >/dev/null 2>&1; then
  _profile_state=0
  profil_sostoyanie "$REPO" || _profile_state=$?
  if [ "$_profile_state" = 2 ] \
     || { [ "$_profile_state" = 1 ] && ! profile_paths "$REPO" >/dev/null 2>&1; }; then
    printf 'ОТКАЗ: PROFIL_NEDOSTUPEN: путь реестра паузы предмета %s не удостоверен\n' "$4" >&2
    exit 1
  fi
fi

# Внутренние диагностики читателя (резолвер профиля, пути листа) в stderr
# двери НЕ идут: по И1 stderr двери — ровно одна именованная строка (при rc 0
# — вовсе пусто). Причина неудостоверенности названа вердиктом двери, а не
# пересказом чужого резолвера.
rc=0; { predmet_zakryt "$4" || rc=$?; } 2>/dev/null
case "$rc" in
  0) printf 'ОТКАЗ: PREDMET_ZAKRYT: %s: %s\n' "$4" "$CLOSED_REASON" >&2; exit 1 ;;
  1) exit 0 ;;
  *) printf 'ОТКАЗ: REESTR_ZAKRYTIJ_NEDOSTUPEN: %s\n' "$4" >&2; exit 1 ;;
esac
