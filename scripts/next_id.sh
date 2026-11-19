#!/usr/bin/env bash
# Выдача следующего номера артефакта по классу — атомарная, через резервацию тегом.
#
# Заведено потому, что до этого механизма два файла под одним идентификатором — нарушение,
# даже если предмет один: номер с двумя смыслами в истории нечем развести. Прежняя редакция
# только ПЕЧАТАЛА max+1 и оставляла выдачу без следа; параллельные вызовы получали один
# номер, и механизм против столкновения идентификаторов сам их и производил (вердикт
# `verdicts/adversary/mech-2-ids.md`, находка 1). Решение — резервация GIT-ТЕГОМ: `git tag`
# на существующем имени падает атомарно, и второй вызов обязан взять следующий номер, а не
# тот же. Тег — это и есть регистр выдачи, и артефакт без тега — «номер назначен рукой, а не
# механизмом».
#
# Класс → куда он кладётся:
#   PLAN     → plans/                       — планы в корне репозитория;
#   VERDICT  → verdicts/<роль>/             — пути ЧИТАЮТСЯ из roles/*.md (поле `verdict:`),
#                                              а не задаются вторым списком: правило «область
#                                              проверки важнее её порога» из плана 005 §1
#                                              здесь стоит прямо — список, набранный руками,
#                                              отстаёт от предмета молча;
#   ADR      → decisions/                   — каталога ещё нет, но в plan 006 будущая роль
#                                              `steward` ведёт записи решений там же. Решено
#                                              здесь, потому что место должно быть одно на
#                                              все классы: разные пути создали бы ещё один
#                                              список руками;
#   CONTRACT → contracts/                   — контракт майлстоуна: предмет, критерий готовности,
#                                              зоны исполнителей. Отсутствующий каталог ЗАКОНЕН —
#                                              первый контракт заводится этой же выдачей.
#
# Номер — максимум плюс один по ОБЪЕДИНЕНИЮ источников:
#   1. теги `refs/tags/id/<КЛАСС>/*` — РЕГИСТР ВЫДАЧИ, и разрывы не занимаются: номер, чей
#      тег существует, не выдаётся повторно НИКОГДА, пока его собственный тег жив
#      (см. границу ниже);
#   2. имена ссылок refs/heads/* ∪ refs/remotes/* — на случай, когда кто-то назовёт ветку
#      `42-foo` или `2026-09-steward`;
#   3. файлы артефактов на HEAD — обход РЕКУРСИВНЫЙ: `verdicts/adversary/2026/002-x.md` тоже
#      артефакт (находка 3);
#   4. файлы артефактов в достижимой истории — обход рекурсивный по тем же правилам, чтобы
#      удалённый файл с тегом не мог быть выдан повторно.
#
# ПРАВИЛО РАЗЛИЧЕНИЯ НОМЕРА. ЕДИНСТВЕННАЯ реализация живёт в функции
# `parse_artifact_basename` (см. ниже); её же импортируют `check_ids.sh` и
# `drill_next_id_race.sh` через `NEXT_ID_LIB=1 source next_id.sh`. До этого разбор имени
# жил ДВАЖДЫ — здесь и в `check_ids.sh` — и расходился молча (находка 5 второго круга):
# `007-план.md` (русское имя в русском репозитории) и `007-2026-x.md` (дата после дефиса)
# один разбор принимал, другой отбрасывал, и нарушение не было видно ни сверке, ни выдаче.
# Теперь оба пользуются ОДНОЙ функцией: три цифры, дефис, не-цифра (`007-план.md` идёт,
# `007-2026-x.md` идёт в безномерные). Неправильный формат — ровно не три цифры
# (`7-x.md`, `0007-x.md`) — отдельный код возврата; `check_ids` сообщает о нём как
# «номер N в неправильном формате», и три цифры обязательны в ОБЕ стороны.
#
# ФОРМАТ — ровно три цифры с ведущими нулями: `007`, не `7`. Это контракт имён:
# артефакты называются `005-...`, `006-...`, и `plans/7-x.md` сломал бы и сортировку
# (лексикографически `7` старше `10`), и сверку (находка 2: `plans/7-x.md` рядом с
# `plans/007-y.md` становился «тем же» 7). Если максимум перевалил за 999 — отказ с
# названной причиной, а не молчаливое расширение формата.
#
# АТОМАРНОСТЬ. Перед тем как напечатать номер, скрипт СОЗДАЁТ тег `id/<КЛАСС>/<NNN>` —
# `git tag` на существующем имени возвращает ненулевой код. Тогда скрипт пересчитывает
# максимум (тег уже виден в `for-each-ref`) и пробует следующий. Это закрывает гонку двух
# вызовов за один номер В ОДНОМ `.git`: один выигрывает, другой обязан взять следующий.
#
# ────────────────────────────────────────────────────────────────────────────
# ГРАНИЦА «ТЕГ МОЖНО УДАЛИТЬ РУКОЙ» (записана явно, измерена адверсарием — находка 1
# второго круга). Тег `id/<КЛАСС>/<NNN>` — обычный локальный ref, и `git tag -d` стирает
# его без спроса.
#
#   ЧТО ДЕРЖИТ: номер, чей тег удалён, остаётся занятым, пока АРТЕФАКТ ЖИВ.
#   `check_ids.sh` это видит как ветку (в): «номер N назначен рукой, а не механизмом:
#   <путь>». Самая частая форма расхождения — удалили тег, артефакт забыли — ловится
#   сверкой и НЕ МОЖЕТ пройти зелёной.
#
#   ЧТО НЕ ДЕРЖИТ: ручное удаление и артефакта, и тега вместе — освобождает номер.
#   Скрипт снова выдаст тот же N, и `check_ids` промолчит: новые файл и тег согласованы.
#   Это ГРАНИЦА, не дыра: чтобы стереть номер, нужно стереть оба следа. Согласованность
#   файла и тега защищает только от расхождения, не от стирания. Скрытая граница — тот же
#   дефект, что и неполный регистр: адверсарий находит её прогоном и предъявляет как дыру,
#   поэтому она записана здесь явно, а не выводится из кода по контексту.
# ────────────────────────────────────────────────────────────────────────────
#
# ────────────────────────────────────────────────────────────────────────────
# ГРАНИЦА «ГОНОЧНЫЙ КЛОН» (записана явно, измерена адверсарием — находка 2 второго круга).
# Тег локален, и два НЕЗАВИСИМЫХ клона одновременно выдают 007 — каждый создаёт свой тег
# и свой `007-x.md`. Общего реестра между клонами нет.
#
#   ЧТО ДЕРЖИТ: локальная атомарность в одном `.git` — десять одновременных вызовов не
#   дублируют номер. Дрилл `drill_next_id_race.sh` это предъявляет зелёным.
#
#   ЧТО НЕ ДЕРЖИТ: общая резервация между клонами — её нет, и это не дефект скрипта, а
#   ГРАНИЦА механизма. После слияния двух таких веток `check_ids.sh` ОБЯЗАН увидеть дубль
#   номера и назвать ОБА артефакта — это ловит ветку (в): «номер N назначен рукой». Так
#   общая атомарность достигается не выдачей, а сверкой: локальная резервация даёт
#   уникальность внутри клона, а сверка ловит дубль при слиянии.
# ────────────────────────────────────────────────────────────────────────────
#
#
# ГЕРМЕТИЧНОСТЬ ОТ ВНЕШНЕГО РЕПОЗИТОРИЯ. Скрипт снимает `GIT_DIR`, `GIT_WORK_TREE`,
# `GIT_INDEX_FILE`, `GIT_OBJECT_DIRECTORY`, `GIT_ALTERNATE_OBJECT_DIRECTORIES`,
# `GIT_TEMPLATE_DIR` — каждая из них, будучи выставленной в среде, перенаправляет `git`
# в чужой репозиторий. Адверсарий измерил (находка 6 второго круга): `GIT_DIR=<чужой>`
# делал `check_ids` и `drill` зелёными на чужом `.git`, а предмет не проверялся вовсе.
# `git -c user.name=… -c user.email=… -c commit.gpgsign=false -c core.hooksPath=/dev/null`
# ставит идентичность и подпись в самом вызове — иначе пустой локальный конфиг временного
# репозитория валит `git tag` с «empty ident name» (находка адверсария на механизме 4).
#
# ПЕЧАТЬ. Один номер в stdout, всё остальное в stderr. Скрипт не печатает PASS — результат
# есть код возврата, как требует правило «скрипт не имеет права печатать PASS».
#
# --backfill <КЛАСС>. Одна команда, прогоняется при ЗАПУСКЕ МЕХАНИЗМА и больше не нужна:
# создаёт теги резервации для артефактов, чьи номера были выданы ДО заведения этого
# регистра. Сообщение тега — «выдано до заведения регистра», чтобы в `git show <tag>`
# причина была видна сразу, а не выводилась из контекста. Идемпотентно: повторный прогон
# не пересоздаёт уже существующие теги.
#
# КОРЕНЬ ДЛЯ ПРОВЕРКИ. Необязателен: по умолчанию — родитель каталога скрипта, как у
# остальных барьеров в этом репозитории. Дрилл `drill_next_id_race.sh` создаёт временный
# репозиторий и зовёт скрипт с явным корнем, чтобы не зависеть от того, что лежит в
# `plans/` основного дерева.
#
#   bash scripts/next_id.sh <КЛАСС>              выдать номер в основном дереве
#   bash scripts/next_id.sh <КОРЕНЬ> <КЛАСС>     выдать номер в указанном корне
#   bash scripts/next_id.sh --backfill <КЛАСС>   бэкфилл в основном дереве
#
# Коды возврата: 0 — номер выдан (или backfill завершён), 1 — отказ, 2 — нечем проверить.

# ── ГЕРМЕТИЧНОЕ ОКРУЖЕНИЕ GIT (стоит ДО `set -e`, чтобы работать и при импорте) ──
# Снимаем шесть переменных окружения, которые перенаправляют `git` в чужой репозиторий
# сильнее, чем `-C "$HERE"`. Адверсарий измерил (находка 6 второго круга): `GIT_DIR` и
# `GIT_WORK_TREE` достаточно выставить в среде — и `-C` уже не работает, барьер валит
# зелёный на чужом `.git`. Стоит здесь, а не после `set -e`, чтобы снимать переменные
# и в режиме импорта библиотеки (`NEXT_ID_LIB=1 source next_id.sh`) — иначе вызывающий
# скрипт (`check_ids.sh`) подхватывал их через свою среду.
unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE GIT_OBJECT_DIRECTORY \
      GIT_ALTERNATE_OBJECT_DIRECTORIES GIT_TEMPLATE_DIR

# ── РАЗДЕЛЯЕМАЯ БИБЛИОТЕКА ────────────────────────────────────────────────────
# Функция `parse_artifact_basename` — ЕДИНСТВЕННАЯ реализация разбора имени артефакта.
# Раньше разбор жил дважды (здесь и в `check_ids.sh`) и расходился молча (находка 5
# второго круга: `007-план.md` и `007-2026-x.md`). Два скрипта импортируют эту функцию
# через `NEXT_ID_LIB=1 source next_id.sh` и получают ровно ту же логику.
#
# parse_artifact_basename NAME
#   Возвращает 0, если NAME — ровно три цифры + дефис + не-цифра: `007-x.md`,
#   `007-план.md`. Репозиторий по-русски, кириллица — в области.
#   Возвращает 2, если NAME выглядит как нумерованный артефакт, но цифр НЕ три:
#   `7-x.md` (одна цифра), `0007-x.md` (четыре цифры). Тот же номер 7 в другой записи;
#   три цифры обязательны в ОБЕ стороны.
#   Возвращает 1, если NAME не нумерованный: `verdicts/.../mech-1-...md`,
#   `2026-08-17-x.md`, `007-2026-x.md` (за дефисом сразу цифра).
#   ARTIFACT_NUMBER — числовое значение (без ведущих нулей), только при возврате 0 или 2.
parse_artifact_basename() {
  local name="$1"
  if [[ "$name" =~ ^([0-9]{3})-([^0-9]) ]]; then
    ARTIFACT_NUMBER=$((10#${BASH_REMATCH[1]}))
    ARTIFACT_REST="${BASH_REMATCH[2]}"
    return 0
  fi
  if [[ "$name" =~ ^([0-9]+)-([^0-9]) ]]; then
    ARTIFACT_NUMBER=$((10#${BASH_REMATCH[1]}))
    ARTIFACT_REST="${BASH_REMATCH[2]}"
    return 2
  fi
  ARTIFACT_NUMBER=""
  ARTIFACT_REST=""
  return 1
}

# ── РАЗДЕЛЯЕМЫЕ ПОМОЩНИКИ (контракт 019, ветвь 2) ─────────────────────────────
#
# next_id_locations_for_class <КЛАСС> <КОРЕНЬ>
#   Печатает локации класса, РАЗДЕЛЁННЫЕ NUL, в stdout. Один источник истины и для
#   выдачи, и для peek — раньше локации жил в case-блоке основного кода, и перенос
#   в peek породил бы дрейф (находка 5 по `parse_artifact_basename`, тот же класс).
#   VERDICT читается из roles/*.md через lib_roles.sh; без `roles/` peek выдаёт
#   rc 2 — NOT_IMPLEMENTED, как и выдача. Логика — дословно та же, что была в
#   основном коде. Rc: 0 — ок; 2 — нет roles/ для VERDICT; 3 — неверная грамматика;
#   4 — неизвестный класс.
next_id_locations_for_class() {
  local cls="$1" root="$2"
  case "$cls" in
    PLAN)
      printf 'plans/\0'
      ;;
    VERDICT)
      local libdir selfdir
      selfdir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
      libdir="$selfdir/lib_roles.sh"
      # shellcheck disable=SC1091
      . "$libdir" || return 1
      if [ ! -d "$root/roles" ]; then return 2; fi
      local status path value
      while IFS=$'\t' read -r status path value; do
        case "$status" in
          ok)   printf '%s\0' "$value" ;;
          null) ;;
          invalid) return 3 ;;
        esac
      done < <(role_declarations "$root")
      ;;
    ADR)
      printf 'decisions/\0'
      ;;
    CONTRACT)
      printf 'contracts/\0'
      ;;
    *)
      return 4
      ;;
  esac
}

# next_id_max_for_class <КОРЕНЬ> <КЛАСС>
#   Печатает максимальный занятый номер класса в stdout; rc 0. Те же четыре источника,
#   что и выдача (теги выдачи, имена ссылок, файлы на HEAD, файлы в истории) — единый
#   источник max+1. Без резервации: peek обязан не создавать тегов (мера не меняет
#   предмет). Без `git` — rc 1, NOT_IMPLEMENTED. Без roles/ для VERDICT — rc 2.
#
#   Распаковка локаций идёт через `$()` + `<<<`, а не `< <(...)`: процесс-подстановка
#   возвращает rc `read`, а не функции, и peek не различил бы «нет roles/» (rc 2) и
#   «неизвестный класс» (rc 4) — обе локации пустые, и оба пути читались бы как
#   «локаций нет, return 2».
next_id_max_for_class() {
  local root="$1" cls="$2"
  command -v git >/dev/null 2>&1 || return 1
  git -C "$root" rev-parse --git-dir >/dev/null 2>&1 || return 1

  local -a locations=()
  local loc fn_rc=0
  # Сохраняем вывод во временный файл: $() съедает NUL, а локации — NUL-разделённые.
  # `|| fn_rc=$?` снимает «set -e» на случай ненулевого rc функции.
  local loc_tmp
  loc_tmp="$(mktemp 2>/dev/null || echo /dev/null)"
  next_id_locations_for_class "$cls" "$root" 2>/dev/null > "$loc_tmp" || fn_rc=$?
  if [ "$fn_rc" -ne 0 ]; then rm -f "$loc_tmp"; return "$fn_rc"; fi
  while IFS= read -r -d '' loc; do
    [ -n "$loc" ] && locations+=("$loc")
  done < "$loc_tmp"
  rm -f "$loc_tmp"
  [ "${#locations[@]}" -gt 0 ] || return 2

  local max=0

  # Источник 1: теги выдачи
  while IFS= read -r tag; do
    [ -n "$tag" ] || continue
    if [[ "$tag" =~ id/[^/]+/([0-9]+)$ ]]; then
      local n=$((10#${BASH_REMATCH[1]}))
      NEXT_ID_USED+=("$n"); [ "$n" -gt "$max" ] && max="$n"
    fi
  done < <(git -C "$root" for-each-ref --format='%(refname:short)' "refs/tags/id/$cls/" 2>/dev/null || true)

  # Источник 2: имена ссылок. Компонентная грамматика: `(^|/)([0-9]+)(/|$)` — число
  # учитывается, только если оно — отдельный КОМПОНЕНТ пути ссылки (цифры до/после —
  # только якорь). Конвенция та же, что уже кодифицирована в spawn_agent.sh:111-119
  # для разбора `wip/<NNN>/<роль>`: компонент после `wip/`, а не первая цепочка цифр.
  # Свободная грамматика `([0-9]+)` ловила цифры года в любом месте имени и завышала
  # max: ветка `exp/backup-2026` давала max=2026 → rc 1 (следующий
  # превысил бы 999), И выдача читает тот же max (next_id.sh:463) — обе функции
  # глушились. Замер 4 арбитража 019 (fa0d354) фиксирует дефект-причину; замер 5 —
  # drop-in зелёный: вся решётка, включая четыре входа правки 4, остаётся зелёной.
  while IFS= read -r ref; do
    [ -n "$ref" ] || continue
    if [[ "$ref" =~ (^|/)([0-9]+)(/|$) ]]; then
      local n=$((10#${BASH_REMATCH[2]}))
      NEXT_ID_USED+=("$n"); [ "$n" -gt "$max" ] && max="$n"
    fi
  done < <(git -C "$root" for-each-ref --format='%(refname:short)' refs/heads refs/remotes 2>/dev/null || true)

  # Источник 3: файлы на HEAD (рекурсивно через `git ls-tree`, НЕ через `find`).
  # Контракт 019: peek судит по тегам/веткам/HEAD/истории, НЕ по индексу: staged draft —
  # сам себе следующий номер. `find` ходил бы по РАБОЧЕМУ дереву и съел бы staged-файл
  # задним числом (002-draft.md виден find'у, и peek возвращал 003 — не совпадал со
  # staged 002). `git ls-tree -r HEAD` читает дерево коммита, без staged.
  local f base path_in_tree
  for loc in "${locations[@]}"; do
    while IFS= read -r path_in_tree; do
      [ -n "$path_in_tree" ] || continue
      f="$path_in_tree"
      base="${f##*/}"
      parse_artifact_basename "$base" || true
      [ -n "${ARTIFACT_NUMBER:-}" ] || continue
      NEXT_ID_USED+=("$ARTIFACT_NUMBER"); [ "$ARTIFACT_NUMBER" -gt "$max" ] && max="$ARTIFACT_NUMBER"
    done < <(git -C "$root" ls-tree -r --name-only "HEAD" -- "$loc" 2>/dev/null              | awk -v loc="$loc" '"'"'$0 ~ "^" loc { print }'"'"')
  done

  # Источник 4: пути в достижимой истории (рекурсивно по локациям)
  local joined="${locations[*]}"
  while IFS= read -r path; do
    [ -n "$path" ] || continue
    base="${path##*/}"
    parse_artifact_basename "$base" || true
    [ -n "${ARTIFACT_NUMBER:-}" ] || continue
    NEXT_ID_USED+=("$ARTIFACT_NUMBER"); [ "$ARTIFACT_NUMBER" -gt "$max" ] && max="$ARTIFACT_NUMBER"
  done < <(git -C "$root" log --all --diff-filter=A --name-only --format= 2>/dev/null \
           | awk -v locs="$joined" '
               BEGIN { for (i=1; i<=split(locs, arr, " "); i++) { locs_arr[i]=arr[i] } }
               {
                 for (i=1; i<=length(locs_arr); i++) {
                   l = locs_arr[i]
                   if (length($0) > length(l) && substr($0, 1, length(l)) == l) {
                     print
                     break
                   }
                 }
               }' || true)

  printf '%d\n' "$max"
}


# project_profile_declared <REPO> — rc 0, если в проекте ОБЪЯВЛЕН профиль (А10, 184):
# внутренний <R>/.harness/harness.project.json ЛИБО корневой <R>/harness.project.json
# (в т.ч. symlink, даже висячий). Корневой профиль считается объявленным нарочно:
# он не отдаёт молча корневую раскладку, а уходит в резолвер, где отказывает P1/P10.
# rc 1 — профиля нет вовсе (toy-мир без профиля; корневая раскладка по умолчанию).
project_profile_declared() {
  local _r="$1"
  [ -e "$_r/.harness/harness.project.json" ] || [ -L "$_r/.harness/harness.project.json" ] \
    || [ -e "$_r/harness.project.json" ] || [ -L "$_r/harness.project.json" ]
}

# project_paths_resolve <REPO> — ЕДИНЫЙ резолвер путей профиля (контракт 996
# пакет Б-5/Б-9, исправление toy-миров). ДОМ определения — этот файл (контракт
# 996, круг 4): все исполнители подключают next_id.sh через `NEXT_ID_LIB=1 source
# next_id.sh` и сразу получают функцию. lib_zones.sh (читатель зон) больше не
# несёт своё определение: при наличии рядом next_id.sh она подключает его ЛЕНИВО
# (см. ниже «ПАРАЛЛЕЛЬНЫЙ ВХОД ЛИБЫ»). Так закрывается класс «toy-мир копирует
# один из двух файлов»: fail_closed_992.py (только next_id.sh) — функция живёт в
# next_id.sh; check_hooks/sh (только lib_zones.sh) — функция не нужна (зоны-загрузчик
# проверяет declare -F и при отсутствии обходится дефолтом CONTRACTS_PATH=contracts/);
# check_charter copy (только next_id.sh) — функция уже определена.
#
#   stdout: JSON ОДНОГО документа с ключами contracts/verdicts/registry/
#           fixtures/handoff/observations/architectObservations/roadmap/
#           forks/sourceCanon (полный набор как у scripts/project_workflow.sh).
#   rc 0 — успех (LEGACY-FALLBACK на корне репо, либо резолв профиля).
#   rc 1 — отказ с именованной причиной на stderr (битый профиль,
#          workflowPaths вне репо, симлинк-побег, отсутствие git/jq/profile_resolver.sh).
#
# Каталог библиотеки (для поиска profile_resolver.sh) вычисляется из
# BASH_SOURCE[0] этой функции — own-раскладка, не переданный аргумент.
# HARNESS_PROJECT_LAYER_ROOT устанавливается равным REPO_ABS, чтобы
# profile_resolver нашёл слой проекта; env override (если выставлен
# вызывающей стороной) сохраняется.
project_paths_resolve() {
  local _lib_dir REPO_ABS MERGED STATE _STATE_ABS _STATE_PREFIX _wpk _wpv _wpcanon _err _pc_reason
  local CONTRACTS VERDICTS REGISTRY FIXTURES SOURCE_CANON
  _lib_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" 2>/dev/null && pwd)" || {
    printf 'project_paths_resolve: каталог библиотеки не определён\n' >&2; return 1; }

  REPO_ABS="$(cd "$1" 2>/dev/null && pwd -P)" || {
    printf 'project_paths_resolve: каталог репо не существует: %s\n' "$1" >&2
    return 1
  }

  # LEGACY-FALLBACK (контракт 996 §Интерфейсы, К6 «корневые раскладки — не запасной
  # источник»; А10/184): профиль проекта — ТОЛЬКО <R>/.harness/harness.project.json.
  # Дефолтная корневая раскладка репо — лишь когда НИ внутреннего, НИ корневого
  # профиля нет. Корневой профиль (один или рядом с внутренним) НЕ уводит в
  # корневую раскладку молча: он идёт в резолвер, который отказывает P1/P10.
  # Это НЕ запасной источник для БИТОГО профиля: резолвер отказывает на
  # мусорном профиле, и эта ветвь НЕ перехватывает отказ.
  # JSON строится БЕЗ jq (printf + ручное экранирование \" и \) — toy-миры
  # check_hooks / check_staged / check_zones / freeze_contract имеют PATH
  # БЕЗ /usr/bin (Н-333 verify_antiplacebo фикстуры), и падать на отсутствии
  # jq в LEGACY-FALLBACK — нарушение шва Б-9 (дверь судит профиль и при
  # «профиля нет»). Пути REPO_ABS НЕ содержат \" и \ в корректной среде.
  if ! project_profile_declared "$REPO_ABS"; then
    _jesc() { printf '%s' "$1" | sed 's/\\\\/\\\\\\\\/g; s/\\"/\\\\"/g'; }
    printf '{"contracts":"%s","verdicts":"%s","registry":"%s","fixtures":"%s","handoff":"%s","observations":"%s","architectObservations":"%s","roadmap":"%s","forks":"%s","sourceCanon":null}\n' \
      "$(_jesc "$REPO_ABS/contracts")" \
      "$(_jesc "$REPO_ABS/verdicts")" \
      "$(_jesc "$REPO_ABS/registry")" \
      "$(_jesc "$REPO_ABS/fixtures")" \
      "$(_jesc "$REPO_ABS/HANDOFF.md")" \
      "$(_jesc "$REPO_ABS/NABLIUDENIA.md")" \
      "$(_jesc "$REPO_ABS/NABLIUDENIA_ARCHITECT.md")" \
      "$(_jesc "$REPO_ABS/ROADMAP.md")" \
      "$(_jesc "$REPO_ABS/forks")"
    return 0
  fi

  command -v git >/dev/null 2>&1 || { printf 'project_paths_resolve: нет git\n' >&2; return 1; }
  command -v jq >/dev/null 2>&1  || { printf 'project_paths_resolve: нет jq\n' >&2;  return 1; }
  [ -x "$_lib_dir/profile_resolver.sh" ] || {
    printf 'project_paths_resolve: нет profile_resolver.sh (%s)\n' "$_lib_dir" >&2; return 1; }

  # env override (если выставлен вызывающей стороной — например, родительским
  # процессом через export) СОХРАНЯЕТСЯ. Иначе — равен REPO_ABS (как и в
  # scripts/project_workflow.sh:64-66).
  export HARNESS_PROJECT_LAYER_ROOT="${HARNESS_PROJECT_LAYER_ROOT:-$REPO_ABS}"

  _err="$(mktemp 2>/dev/null || echo /dev/null)"
  # env override ПЕРЕДАЁТСЯ в profile_resolver.sh явно: тот же
  # HARNESS_PROJECT_LAYER_ROOT, что и в текущем процессе (после export выше).
  # Прежнее `HARNESS_PROJECT_LAYER_ROOT="$REPO_ABS" bash …` затирало внешний
  # override (toy-мир k7 самодостаточности 060: workshop запускает
  # project_paths_resolve с HARNESS_PROJECT_LAYER_ROOT=<слой>, отличным от
  # REPO_ABS; резолвер отказывал «нет файла слоя проекта» — к7 и к8 красные).
  if ! MERGED="$(HARNESS_PROJECT_LAYER_ROOT="$HARNESS_PROJECT_LAYER_ROOT" bash "$_lib_dir/profile_resolver.sh" --repo "$REPO_ABS" 2>"$_err")"; then
    _pc_reason="$(cat "$_err" 2>/dev/null || true)"
    [ "$_err" != "/dev/null" ] && rm -f "$_err"
    printf '%s\n' "${_pc_reason#profile ОТКАЗ: }" >&2
    return 1
  fi
  [ "$_err" != "/dev/null" ] && rm -f "$_err"
  [ -n "$MERGED" ] || { printf 'project_paths_resolve: профиль пуст\n' >&2; return 1; }
  # FALLBACK-NO-WORKFLOW (контракт 996 круг 4 — toy-мир к7 самодостаточности 060):
  # профиль слит УСПЕШНО, но ВСЕ workflowPaths пустые — резолвер НЕ должен
  # отказывать «профиль без workflowPaths.X», если ни один ключ не объявлен.
  # Это НЕ ветка «битый профиль» (там workflowPaths заданы, но значение
  # `..`/absolute/symlink вне R — отказ по гарду ниже); здесь — профиль
  # без объявления ключей, и стереть дефолтные раскладки репо
  # ($REPO_ABS/{contracts,verdicts,registry,fixtures}) значит сломать
  # к7/к8 060: toy с минимальным harness.project.json (только projectLayer,
  # без workflowPaths в repo и defaults). Та же нить, что и LEGACY-FALLBACK
  # выше для harness.project.json — отсутствие объявления ≠ битый профиль.
  _any_wp="$(printf '%s' "$MERGED" | jq -r '[.workflowPaths // {} | to_entries[] | select(.value.value != null) | .key] | join(" ")')"
  if [ -z "$_any_wp" ]; then
    _jesc() { printf '%s' "$1" | sed 's/\\\\/\\\\\\\\/g; s/\\"/\\\\"/g'; }
    _STATE_PREFIX="$REPO_ABS"
    printf '{"contracts":"%s","verdicts":"%s","registry":"%s","fixtures":"%s","handoff":"%s","observations":"%s","architectObservations":"%s","roadmap":"%s","forks":"%s","sourceCanon":%s}\n' \
      "$(_jesc "$REPO_ABS/contracts")" \
      "$(_jesc "$REPO_ABS/verdicts")" \
      "$(_jesc "$REPO_ABS/registry")" \
      "$(_jesc "$REPO_ABS/fixtures")" \
      "$(_jesc "$REPO_ABS/HANDOFF.md")" \
      "$(_jesc "$REPO_ABS/NABLIUDENIA.md")" \
      "$(_jesc "$REPO_ABS/NABLIUDENIA_ARCHITECT.md")" \
      "$(_jesc "$REPO_ABS/ROADMAP.md")" \
      "$(_jesc "$REPO_ABS/forks")" \
      "$(printf '%s' "$MERGED" | jq -c '.sourceCanon.value // null')"
    return 0
  fi

  # ── Гард workflowPaths — лексический `..` ПО СЕГМЕНТУ ДО readlink ──────
  # (контракт 996 круг 3, adversary-2). Подстрока `..` (например, сегмент
  # `v1..2.md`) — не сегмент `..`: такие имена собственные ЗАКОННЫ и
  # `readlink -f` их нормализует правильно. Отказ — если ХОТЯ БЫ ОДИН
  # сегмент пути — буквально `..`: это попытка побега вверх из R. Идёт
  # ПЕРЕД readlink, потому что `..` подстрокой ловила бы собственные имена,
  # и это разрушало бы контроль С3-1 (`docs/v1..2.md`).
  _dotdot_segment() {
    local _v="$1" _ifs _seg
    [ -z "$_v" ] && return 1
    case "$_v" in /*) return 1 ;; esac
    _ifs="$IFS"; IFS='/'
    for _seg in $_v; do
      [ "$_seg" = ".." ] && { IFS="$_ifs"; return 1; }
    done
    IFS="$_ifs"
    return 0
  }
  for _wpk in contracts verdicts registry fixtures; do
    _wpv="$(printf '%s' "$MERGED" | jq -r --arg k "$_wpk" '.workflowPaths[$k].value // empty')"
    [ -n "$_wpv" ] || { printf 'project_paths_resolve: профиль без workflowPaths.%s\n' "$_wpk" >&2; return 1; }
    _dotdot_segment "$_wpv" \
      || { printf 'project_paths_resolve: workflowPaths вне репо: %s\n' "$_wpk" >&2; return 1; }
    _wpcanon="$(readlink -f -- "$REPO_ABS/$_wpv" 2>/dev/null || true)"
    case "$_wpv" in /*) _wpcanon="/вне" ;; esac
    case "$_wpcanon" in
      "$REPO_ABS"/*) ;;
      *) printf 'project_paths_resolve: workflowPaths вне репо: %s\n' "$_wpk" >&2; return 1 ;;
    esac
  done

  STATE="$(printf '%s' "$MERGED" | jq -r '.workflowPaths.state.value // ".harness"')"
  [ -n "$STATE" ] || STATE=".harness"
  case "$STATE" in
    /*) printf 'project_paths_resolve: workflowPaths.state обязан быть относительным\n' >&2; return 1 ;;
  esac
  _dotdot_segment "$STATE" \
    || { printf 'project_paths_resolve: workflowPaths вне репо: state\n' >&2; return 1; }
  _STATE_ABS="$(cd "$REPO_ABS" && readlink -f -- "$STATE" 2>/dev/null || true)"
  case "$_STATE_ABS" in
    "$REPO_ABS") ;;
    "$REPO_ABS"/*) ;;
    *) printf 'project_paths_resolve: workflowPaths вне репо: state\n' >&2; return 1 ;;
  esac

  _STATE_PREFIX="$REPO_ABS"
  [ "$STATE" != "." ] && _STATE_PREFIX="$REPO_ABS/${STATE%/}"

  CONTRACTS="$(printf '%s' "$MERGED" | jq -r '.workflowPaths.contracts.value')"
  VERDICTS="$(printf '%s' "$MERGED" | jq -r '.workflowPaths.verdicts.value')"
  REGISTRY="$(printf '%s' "$MERGED" | jq -r '.workflowPaths.registry.value')"
  FIXTURES="$(printf '%s' "$MERGED" | jq -r '.workflowPaths.fixtures.value')"
  SOURCE_CANON="$(printf '%s' "$MERGED" | jq -c '.sourceCanon.value // null')"

  jq -n \
    --arg contracts    "$REPO_ABS/$CONTRACTS" \
    --arg verdicts     "$REPO_ABS/$VERDICTS" \
    --arg registry     "$REPO_ABS/$REGISTRY" \
    --arg fixtures     "$REPO_ABS/$FIXTURES" \
    --arg handoff      "$_STATE_PREFIX/HANDOFF.md" \
    --arg observations "$_STATE_PREFIX/NABLIUDENIA.md" \
    --arg arch_obs     "$_STATE_PREFIX/NABLIUDENIA_ARCHITECT.md" \
    --arg roadmap      "$_STATE_PREFIX/ROADMAP.md" \
    --arg forks        "$_STATE_PREFIX/forks" \
    --argjson source_canon "$SOURCE_CANON" \
    '{contracts:$contracts,verdicts:$verdicts,registry:$registry,fixtures:$fixtures,
       handoff:$handoff,observations:$observations,architectObservations:$arch_obs,
       roadmap:$roadmap,forks:$forks,sourceCanon:$source_canon}'
}

# ── ИМПОРТ КАК БИБЛИОТЕКА ────────────────────────────────────────────────────
# Когда скрипт импортируется (`NEXT_ID_LIB=1 source next_id.sh`), определяются функции
# `parse_artifact_basename`, `next_id_locations_for_class`, `next_id_max_for_class`
# и `project_paths_resolve` (см. выше) и работа завершается. Иначе — основной код.
# Так одна реализация разбора имени и одна реализация max+1 живут ровно в одном
# месте, и расхождение двух разборов одного формата невозможно по построению.
#
# Возврат стоит ДО `set -euo pipefail`: если бы `set -e` стоял выше, любая функция
# библиотеки, вернувшая код 1 (например, `parse_artifact_basename` для безномерного
# файла), валила бы импортирующий скрипт (`check_ids.sh`) — без объявленной причины.
if [ "${NEXT_ID_LIB:-}" = "1" ]; then
  # Библиотечный вход next_id.sh (контракт 996 Б-5/Б-9): все четыре функции
  # определены ВЫШЕ — здесь только ранний возврат. Прежняя редакция подключала
  # lib_zones.sh безусловным `. "$SELF_DIR/lib_zones.sh"`, и этого было достаточно,
  # пока дом project_paths_resolve жил в lib_zones.sh. После переноса дома в
  # next_id.sh (круг 4) безусловный source не нужен и ломает toy-миры, где
  # lib_zones.sh отсутствует (check_charter копирует только next_id.sh).
  [ -n "${SELF_DIR:-}" ] || SELF_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
  return 0 2>/dev/null || exit 0
fi

set -euo pipefail

HERE_DEFAULT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
HERE="$HERE_DEFAULT"

die()  { printf 'ОТКАЗ: %s\n' "$*" >&2; exit 1; }
skip() { printf 'NOT_IMPLEMENTED: %s\n' "$*" >&2; exit 2; }

command -v git >/dev/null 2>&1 || skip "нет git — историю выдачи прочитать нечем"

# ── разбор аргументов ──────────────────────────────────────────────────────────
# Два режима: <КЛАСС> — выдать номер, --backfill <КЛАСС> — создать теги для существующих
# артефактов. Необязательный первый аргумент — <КОРЕНЬ>: путь к репозиторию, в котором
# живут артефакты. Так дрилл и фикстуры указывают на свой временный `WORK`, а обычный
# запуск из CI/CLI работает без флагов, как требует контракт.
mode="issue"
root_given=0
case "${1:-}" in
  "")
    die "требуется аргумент — класс (PLAN, VERDICT, ADR, CONTRACT); получено: 0"
    ;;
  --backfill)
    mode="backfill"
    [ "$#" -eq 2 ] || die "для --backfill требуется один аргумент — класс; получено: $#"
    class="$2"
    ;;
  /*|./*|../*|~/*)
    # Первый аргумент выглядит как путь. Это <КОРЕНЬ>, остальное — режим/класс.
    HERE="$(cd "$1" && pwd)"
    root_given=1
    shift
    case "${1:-}" in
      "")
        die "после <КОРЕНЬ> требуется класс; получено: 0"
        ;;
      --backfill)
        mode="backfill"
        [ "$#" -eq 2 ] || die "для --backfill после <КОРЕНЬ> требуется один аргумент — класс; получено: $#"
        class="$2"
        ;;
      *)
        [ "$#" -eq 1 ] || die "после <КОРЕНЬ> допустимы <КЛАСС> или --backfill <КЛАСС>; получено аргументов после корня: $#"
        class="$1"
        ;;
    esac
    ;;
  *)
    [ "$#" -eq 1 ] || die "требуется один аргумент — класс (PLAN, VERDICT, ADR, CONTRACT); получено: $#"
    class="$1"
    ;;
esac

# ── И-2 (контракт 060): рука HARNESS_WORKFLOW_ROOT — env > дефолт ─────────────
# Лестница (Граница-2): явный КОРЕНЬ первым аргументом > env > дефолт. Аргумент
# уже обработан выше: при валидном КОРЕНЬ env НЕ читается — лестница короткого
# замыкания (критик 060-к1 С3; контрольные клетки к6г/к6д). env оперативен
# ТОЛЬКО когда КОРЕНЬ не передан: относительное значение → именованный отказ
# N1 rc 1 ДО любого git-вызова (Граница-3: значение вставляется в пути
# git-операций — class path-injection; прецедент PSTATE-base workshop:686-691).
if [ "$root_given" != "1" ] && [ -n "${HARNESS_WORKFLOW_ROOT:-}" ]; then
  case "${HARNESS_WORKFLOW_ROOT}" in
    /*)
      HERE="$(cd "$HARNESS_WORKFLOW_ROOT" && pwd)"
      ;;
    *)
      die "workflow ОТКАЗ: HARNESS_WORKFLOW_ROOT обязан быть абсолютным путём, получен: $HARNESS_WORKFLOW_ROOT"
      ;;
  esac
fi
unset root_given

# ── локации класса (через общий помощник next_id_locations_for_class) ──────────
# VERDICT: пути читаются из ролей. Захардкоженный список отстал бы от новой роли молча —
# это правило уже выстрелило (там три имени заданы списком и четвёртое пропущено), и здесь
# будет то же. Если `roles/` нет — отказ с названной причиной.
locations=()
loc_rc=0
# Сохраняем вывод во временный файл: $() съедает NUL, а локации — NUL-разделённые.
# `|| loc_rc=$?` снимает «set -e» на случай ненулевого rc функции: иначе скрипт
# упал бы ДО case-блока и rc был бы неотличим от внешней ошибки.
loc_tmp="$(mktemp 2>/dev/null || echo /dev/null)"
next_id_locations_for_class "$class" "$HERE" 2>/dev/null > "$loc_tmp" || loc_rc=$?
while IFS= read -r -d '' loc; do
  [ -n "$loc" ] && locations+=("$loc")
done < "$loc_tmp"
rm -f "$loc_tmp"
case "$loc_rc" in
  0) ;;
  2) skip "нет каталога roles/ — для VERDICT локации выводятся из verdict: ролей" ;;
  3) die "роль вне объявленной грамматики — префикс обязан завершаться /, быть относительным, без шаблонов и ..; выход: привести к грамматике" ;;
  *) die "неизвестный класс: '$class' (допустимо: PLAN, VERDICT, ADR, CONTRACT)" ;;
esac

# ── текущий репозиторий и HEAD ────────────────────────────────────────────────
# Если $HERE не репозиторий git (фикстура с минимумом, пустой WORK) — отказ 2, потому что
# без git мы не можем ни читать регистр выдачи, ни создавать в нём теги. Команда выдачи без
# git в PATH — не имеет права сообщать успешную выдачу (находка 7).
git -C "$HERE" rev-parse --git-dir >/dev/null 2>&1 \
  || skip "$HERE не репозиторий git — выдавать номера негде"

# ── режим backfill ────────────────────────────────────────────────────────────
# Для каждого артефакта с валидным форматом (три цифры) в локациях класса — создать тег
# резервации, если его ещё нет. Сообщение тега фиксирует причину: «выдано до заведения
# регистра». Без сообщения причина неотличима от опечатки и в `git show <tag>` не видна.
# Неправильный формат (`7-x.md`, `0007-x.md`) — не подлежит backfill-у: владелец должен
# переписать имя, а сам тег всё равно будет выдан под валидным представлением номера.
if [ "$mode" = "backfill" ]; then
  created=0; skipped=0
  for loc in "${locations[@]}"; do
    d="$HERE/$loc"
    [ -d "$d" ] || continue
    while IFS= read -r f; do
      [ -n "$f" ] || continue
      name="$(basename "$f")"
      parse_artifact_basename "$name" || continue
      n="$ARTIFACT_NUMBER"
      tagname="id/${class}/$(printf '%03d' "$n")"
      if git -C "$HERE" show-ref --tags --quiet -- "refs/tags/$tagname"; then
        skipped=$((skipped + 1))
        continue
      fi
      git -C "$HERE" tag "$tagname" -m "выдано до заведения регистра" \
        || die "не удалось создать тег $tagname"
      created=$((created + 1))
    done < <(find "$d" -type f 2>/dev/null)
  done
  printf '  ok   backfill %s: создано %d, уже было %d\n' "$class" "$created" "$skipped" >&2
  exit 0
fi

# ── вычисление максимума по объединению источников (через общий помощник) ─────
# Те же четыре источника, что и `next_id_max_for_class` — единый источник max+1.
max="$(next_id_max_for_class "$HERE" "$class")"
# ── Номера CONTRACT после 999 ────────────────────────────────────────────────
# Решение владельца 2026-10-19 (docs/owner/2026-10-19-nomera-kontraktov.md): формат
# прежний — ровно три цифры; когда max+1 вышел бы за 999, выдаётся НАИМЕНЬШИЙ
# свободный номер в диапазоне 106–989. Занятость — те же четыре источника, что у max
# (теги выдачи, компоненты имён ссылок, файлы на HEAD, пути в истории). Атомарность
# прежняя: тег создаётся до печати; занятый гонкой тег — переход к следующему номеру.
if [ "$class" = "CONTRACT" ] && [ $((max + 1)) -gt 999 ]; then
  NEXT_ID_USED=()
  used_out="$(mktemp)" || die "mktemp не создал временный файл"
  if ! next_id_max_for_class "$HERE" "$class" > "$used_out"; then
    rm -f "$used_out"; die "не удалось собрать занятые номера класса $class"
  fi
  rm -f "$used_out"
  declare -A busy=()
  for u in "${NEXT_ID_USED[@]}"; do busy[$u]=1; done
  for ((n = 106; n <= 989; n++)); do
    [ -z "${busy[$n]:-}" ] || continue
    tagname="id/${class}/$(printf '%03d' "$n")"
    if git -C "$HERE" tag "$tagname" -m "выдача механизмом, свободный номер $(date -u +%Y-%m-%dT%H:%M:%SZ)"; then
      printf '%03d\n' "$n"
      exit 0
    fi
    git -C "$HERE" show-ref --tags --quiet -- "refs/tags/$tagname" \
      || die "git tag $tagname не удалось по причине, отличной от существования тега"
  done
  die "свободных номеров 106–989 не осталось — выдавать дальше нечего, формат не расширяется"
fi

# ── выдача с атомарной резервацией ────────────────────────────────────────────
# Создаём тег ДО печати. Если тег уже существует (гонка или backfill) — пересчитываем max
# и пробуем следующий номер; цикл ограничен попытками, чтобы сломанный внешний процесс,
# плодящий теги, не заставил нас крутиться бесконечно.
attempts=0
max_attempts=1000
while :; do
  attempts=$((attempts + 1))
  if [ "$attempts" -gt "$max_attempts" ]; then
    die "не удалось выдать номер за $max_attempts попыток — внешний процесс плодит теги?"
  fi

  n=$((max + 1))
  if [ "$n" -gt 999 ]; then
    die "следующий номер $n превышает 999 — выдавать дальше нечего, формат не расширяется"
  fi

  tagname="id/${class}/$(printf '%03d' "$n")"
  if git -C "$HERE" tag "$tagname" -m "выдача механизмом $(date -u +%Y-%m-%dT%H:%M:%SZ)"; then
    printf '%03d\n' "$n"
    exit 0
  fi

  # Тег уже существовал — это гонка или backfill. Пересчитываем max: если тег нашего
  # уровня уже есть, источник 1 даст его, и max поднимется. Если по-прежнему нет — мы
  # нарвались на внешнюю ошибку git, и зацикливаться нельзя.
  if ! git -C "$HERE" show-ref --tags --quiet -- "refs/tags/$tagname"; then
    die "git tag $tagname не удалось по причине, отличной от существования тега"
  fi

  max=0
  while IFS= read -r tag; do
    [ -n "$tag" ] || continue
    if [[ "$tag" =~ id/[^/]+/([0-9]+)$ ]]; then
      m=$((10#${BASH_REMATCH[1]}))
      [ "$m" -gt "$max" ] && max="$m"
    fi
  done < <(git -C "$HERE" for-each-ref --format='%(refname:short)' "refs/tags/id/$class/" 2>/dev/null || true)
done
