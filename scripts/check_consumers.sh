#!/usr/bin/env bash
# Гейт верификации потребителей (контракт 038, §Freeze-верификация потребителей):
# для каждого ЗАРЕГИСТРИРОВАННОГО писателя, тронутого в окне
# frozen/contracts/<NNN>/<v>..HEAD (последняя живая заморозка), контракт обязан
# нести замер-строку census-совместимой формы и ЗЕЛЁНУЮ пробу исполнения каждого
# его ПОТРЕБИТЕЛЯ из scripts/consumers.d/. ЗОНА-альтернатива УДАЛЕНА v3 (Б1):
# перечисление ≠ исполнение, гейт исполняет пробу, не парсит прозу.
#
# Грамматика маппинга — файл-на-пару (Б3): один файл = одна строка =
# одна пара `<writer><TAB><consumer>`; имя файла = базовые имена сторон
# с подчёркиваниями вместо точек. Три писателя-минимума (п1) — настоящие пути:
# scripts/freeze_contract.sh (под тестом в freeze), scripts/lib_registry.sh,
# scripts/done_contract.sh.
#
# ПОРЯДОК ДИАГНОСТИКИ (v3):
#   п4 fail-closed (реестр) → п1 структура маппинга + состав →
#   п2 окно → п3 покрытие пробой → п1-b замер census.
#   п3 показывается РАНЬШЕ п1-b: проба — содержание верификации
#   (правило 8: оракул — сам потребитель), замер — дисциплина census (Б3).
#
# Контракт API:
#   вход: $1 = <корень-дерева>, $2 = <отн-путь-контракта>;
#   rc 0 — все тронутые писатели покрыты пробами (или окно пустое);
#   rc 1 — отказ с ИМЕНОВАННОЙ причиной первой красной;
#   rc 2 — нечем проверить: нет git / контракта / NNN в имени.
#
#   bash scripts/check_consumers.sh <корень> <отн-путь-контракта>
#
# Коды возврата: 0 — зелёный, 1 — отказ, 2 — нечем проверить.
set -uo pipefail

unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE GIT_OBJECT_DIRECTORY \
      GIT_ALTERNATE_OBJECT_DIRECTORIES GIT_TEMPLATE_DIR GIT_CEILING_DIRECTORIES
export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null

# ДОВЕРЕННЫЙ PATH — ДО ПЕРВОЙ ВНЕШНЕЙ КОМАНДЫ. Прецедент scripts/check_protected.sh:
# тот же вектор, что для comm (подмен fakebin → тихий «зелёный»), закрывает и тут.
# Утилиты, чей подмен даёт vacuous rc0 при `|| true` (git, sort, tail, sed, awk и
# пр.) — все резолвятся через $PATH; фиксируем PATH и ниже требуем наличие нужных
# по именам. Отсутствие утилиты в доверенном PATH — именной rc=2, не молчаливый зелёный.
export PATH=/usr/bin:/bin

SELF_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck disable=SC1091
. "$SELF_DIR/lib_registry.sh"
# ЕДИНЫЙ читатель ЗОНА-строк и диапазонов применения (контракт 016) —
# контракт 195 (И-5) читает зоны ПОДКЛЮЧЕНИЕМ, не копией: второй парсер зон
# в гейте запрещён (смена грамматики зон — контрактом на lib_zones/check_zones).
# shellcheck disable=SC1091
. "$SELF_DIR/lib_zones.sh"

die()  { printf '%s\n' "$*" >&2; exit 1; }
skip() { printf 'NOT_IMPLEMENTED: %s\n' "$*" >&2; exit 2; }

ROOT="${1:?использование: $0 <корень> <отн-путь-контракта>}"
CONTRACT_PATH="${2:?использование: $0 <корень> <отн-путь-контракта>}"

# LIB_ZONES_ROOT — корень для уборки скратча зон (lib_zones.sh, канон 014):
# скратч и маркер живут ВНЕ корня, и без этого переменного уборка no-op —
# ответственность за скратч ложится на потребителя. Задаётся ДО первого
# вызова zones_load (см. __lib_zones_cleanup в lib_zones.sh).
LIB_ZONES_ROOT="$ROOT"

command -v git >/dev/null 2>&1 || skip "нет git"
git -C "$ROOT" rev-parse --git-dir >/dev/null 2>&1 || skip "$ROOT не репозиторий git"
git -C "$ROOT" rev-parse --verify HEAD >/dev/null 2>&1 || skip "в $ROOT нет ни одного коммита"

[ -f "$ROOT/$CONTRACT_PATH" ] || skip "контракт не найден: $ROOT/$CONTRACT_PATH"

# NNN из имени контракта — три цифры, дефис, не-цифра
base="${CONTRACT_PATH##*/}"
n="$(printf '%s' "$base" | sed -nE 's/^([0-9]{3})-.*/\1/p')"
[ -n "$n" ] || skip "имя контракта не по грамматике NNN: $base"

# ── п4: реестр заморозок (lib_registry) — fail-closed на unknown-remote ──
state="$(registry_state "$ROOT" 'frozen/' 2>/dev/null || true)"
case "$state" in
  full) ;;
  shallow)        skip "реестр заморозок shallow — верификация невозможна без полной истории" ;;
  missing-remote) skip "реестр заморозок missing-remote — верификация невозможна без полного реестра" ;;
  unknown-remote) die "потребители 116: реестр заморозок не читается: $state" ;;
  *)              die "потребители 116: реестр заморозок не читается: $state" ;;
esac

# ── п1 (структура маппинга + состав) ─────────────────────────────────────────
MAPDIR="$ROOT/scripts/consumers.d"
# Vacuous (А-199): потребители не зарегистрированы — гейт не имеет
# предмета проверки, отказ был бы ложным. Это НЕ ослабление п1 для
# контрактов с consumers.d: каталог существует → весь п1 (грамматика,
# состав, минимум писателей, замер) исполняется как прежде, и твёрдый
# гейт остаётся в силе для блокера к2-Б1 (зарегистрированный-но-
# непроверяемый потребитель обязан красить). Контракт-регистратор (ЭТОТ
# 038) попадает в эту ветку ДО появления реализации: его frozen-тег ещё
# не несёт consumers.d — здесь же и любой toy/case-репозиторий, для
# которого маппинг не проектируется (случай «нечего верифицировать»).
if [ ! -d "$MAPDIR" ]; then
  exit 0
fi

mapfile -t map_files < <(find "$MAPDIR" -maxdepth 1 -type f -name '*.tsv' | sort)
[ "${#map_files[@]}" -gt 0 ] || die "потребители 116: маппинг не по грамматике: $MAPDIR пуст"

declare -A writer_consumers=()  # writer path → newline-separated consumer paths

for f in "${map_files[@]}"; do
  # Грамматика файла: РОВНО одна строка `<writer><TAB><consumer>` + завершающий \n
  raw="$(cat "$f")"
  [ -n "$raw" ] || die "потребители 116: маппинг не по грамматике: $f"
  lc=$(awk 'END{print NR}' "$f")
  if [ "$lc" != "1" ]; then
    die "потребители 116: маппинг не по грамматике: $f"
  fi
  writer="${raw%%	*}"
  rest="${raw#*	}"
  consumer="$rest"
  [ -n "$writer" ] && [ -n "$consumer" ] || die "потребители 116: маппинг не по грамматике: $f"
  # Имя файла = `<writer-with-.sh>__<consumer-base-dots-as-underscores>.tsv`
  bn="$(basename "$f" .tsv)"
  case "$bn" in
    *__*) ;;
    *) die "потребители 116: имя файла маппинга не соответствует паре: $f" ;;
  esac
  w_base="${bn%%__*}"
  c_base="${bn#*__}"
  [ "${writer##*/}" = "$w_base" ] \
    || die "потребители 116: имя файла маппинга не соответствует паре: $f"
  consumer_notrail="${consumer%/}"; cbn_raw="${consumer_notrail##*/}"
  cbn_norm="${cbn_raw//./_}"
  [ "$cbn_norm" = "$c_base" ] \
    || die "потребители 116: имя файла маппинга не соответствует паре: $f"
  [ -e "$ROOT/$writer" ] || die "потребители 116: путь маппинга не существует: $writer"
  [ -e "$ROOT/$consumer" ] || die "потребители 116: путь маппинга не существует: $consumer"
  writer_consumers[$writer]+="$consumer"$'\n'
done

# Писатели-минимум (контракт §Само-применение, п1).
for w in scripts/freeze_contract.sh scripts/lib_registry.sh scripts/done_contract.sh; do
  if [ -z "${writer_consumers[$w]:-}" ]; then
    die "потребители 116: писатели-минимум не зарегистрированы: $w"
  fi
done

# ── п2: окно frozen/contracts/<NNN>/<v> .. HEAD на момент вызова ──────────────
# При первой заморозке — минт-резерв 023 (frozen-тега ещё нет → окно пустое,
# vacuous rc 0). Регистратор (ЭТОТ контракт 038) — здесь vacuous: frozen-тега
# нет, на нём consumers.d ещё нет.
#
# FAIL-CLOSED на инструментах (Б2, контракт 038): прежняя редакция маскировала
# ЛЮБОЙ отказ пайплайна `|| true`, и ветка «нет frozen-тега, окно пустое,
# vacuous rc 0» срабатывала ошибочно при подменённом tail/sort/git (fakebin →
# rc=127) или обрезанном PATH. Без пайпа — раздельные команды с проверкой rc
# каждой (тот же паттерн, что check_protected.sh использует для comm):
# отказ инструмента обязан быть именным rc=2/rc=1, не тихой пустотой.
_tags_tmp="$(mktemp -t last_frozen116.XXXXXX 2>/dev/null || mktemp)" \
  || skip "потребители: last_frozen: нечем создать tmp-файл"
_sorted_tmp="$(mktemp -t last_frozen116s.XXXXXX 2>/dev/null || mktemp)" \
  || { /usr/bin/rm -f "$_tags_tmp"; skip "потребители: last_frozen: нечем создать tmp-файл"; }
trap 'rm -f "$_tags_tmp" "$_sorted_tmp"' EXIT
git -C "$ROOT" tag -l "frozen/contracts/$n/*" > "$_tags_tmp" 2>/dev/null \
  || { rm -f "$_tags_tmp" "$_sorted_tmp"; trap - EXIT; die "потребители: last_frozen: git tag -l отказал (PATH/реестр?)"; }
sort -V "$_tags_tmp" > "$_sorted_tmp" 2>/dev/null \
  || { rm -f "$_tags_tmp" "$_sorted_tmp"; trap - EXIT; die "потребители: last_frozen: sort отказал"; }
# tail — последний шаг окна. С rc != 0 (fakebin/tail возвращает 127 при
# отсутствии утилиты в PATH) — именной отказ, а не тихая пустота «окно
# пустое, vacuous rc 0» ниже. Trap чистит tmp-файлы и на ветке die.
last_frozen="$(tail -n 1 "$_sorted_tmp" 2>/dev/null)" \
  || die "потребители: last_frozen: tail отказал (нет утилиты в доверенном PATH)"
/usr/bin/rm -f "$_tags_tmp" "$_sorted_tmp"
trap - EXIT
body="$(cat "$ROOT/$CONTRACT_PATH")"

if [ -z "$last_frozen" ]; then
  exit 0
fi

# ── п2: судимое множество окна СВОЕЙ ветки/лендов (контракт 062, И-1..И-4) ────
# Грамматика своей-ветки — побайтово из scripts/check_zones.sh:551-554 (021,
# ветвь А): все reachable не-merge коммиты диапазона `frozen/contracts/<n>/<v>..HEAD`
# ∪ … ∪ ИСКЛЮЧЕНИЕ коммитов, принесённых ЧУЖИМИ лендами `land: wip/<OTHER>/…`
# (`rev-list <merge>^1..<merge> --no-merges` по каждому чужому merge — тот же
# родительский примитив, что у check_zones). Свои ленды `land: wip/<n>/…` НЕ
# исключаем; merge БЕЗ `land:` маркера — внутренний, тоже не исключаем.
#
# Покоммитная тронутость (И-2): зарегистрированный писатель тронут ⟺ хотя бы
# один коммит судимого множества менял блоб его пути (diff-tree по коммиту).
# Конечный дифф диапазона тег..HEAD в предикат НЕ входит — линейный
# endpoint-diff больше не применяется ни к одному писателю.
#
# FAIL-CLOSED на инструментах (И-4, Б2 038): отказ добычи судимого множества
# (rev-list диапазона отказал — тег-граница не разрешается в объекты, диапазон
# невалиден) — именованный rc 1 дословной фразой «потребители 116: список
# судимых коммитов окна недоступен», не тихая пустота (vacuous rc 0 по И-3 —
# ДРУГОЙ исход: коммиты окна добыты успешно и писателей не трогали).
_commits_tmp="$(mktemp -t window_commits116.XXXXXX 2>/dev/null || mktemp)" \
  || die "потребители 116: окно: нечем создать tmp-файл"
_excl_tmp="$(mktemp -t window_exclude116.XXXXXX 2>/dev/null || mktemp)" \
  || { /usr/bin/rm -f "$_commits_tmp"; die "потребители 116: окно: нечем создать tmp-файл"; }
trap 'rm -f "$_commits_tmp" "$_excl_tmp"; __lib_zones_cleanup' EXIT
# ОКНО ПРИНЯТОЙ ИСТОРИИ (контракт 236, Б4/Б6): судимое множество — окно
# поставок предмета, а НЕ «всё после заморозки минус чужие ленды по строке
# маркера». Полномочная ЧУЖАЯ поставка не создаёт новый долг неизменному
# предмету; неполномочная — создаёт (своя непокрытая работа, edit→revert и
# новый эффект merge остаются под судом). Старые исключения «только по строке
# land, без проверки полномочия» поверх окна НЕ накладываются повторно.
#
# ОСНОВАНИЕ — ЖИВОЙ origin/main (доставка_main_sha): локальный tracking-ref,
# кеш и время коммита полномочиями не являются. Отказ remote/объекта —
# ИМЕНОВАННЫЙ отказ, а не пустое окно.
delivery_main=""
delivery_main_rc=0
delivery_main="$(delivery_main_sha "$ROOT")" || delivery_main_rc=$?
if [ "$delivery_main_rc" -eq 0 ]; then
  window_main="$delivery_main"
else
  # ЖИВОЙ origin/main не получен (remote ошибся ИЛИ refs/heads/main не
  # опубликован). Основание «принятых поставок нет»: окно остаётся ПОЛНЫМ
  # (Reach(H) ∖ Reach(F)) — НЕ пустым — и НЕ подменяется старыми исключениями
  # по строке land. Деградация именуется на stderr, но суд продолжается:
  # судить больше, а не меньше — безопасное направление (ошибочное исключение
  # скрыло бы несанкционированную правку; «основания нет» означает лишь, что
  # ни одна поставка не может освободить чужую историю).
  window_main="$(git -C "$ROOT" rev-parse --verify --quiet "${last_frozen}^{commit}" 2>/dev/null)" \
    || { rm -f "$_commits_tmp" "$_excl_tmp"; trap - EXIT
         die "потребители 116: список судимых коммитов окна недоступен"; }
  printf 'потребители 116: ОКНО ПРИНЯТОЙ ИСТОРИИ не удостоверено (живой origin/main недоступен): судится вся история после заморозки без вычета поставок\n' >&2
fi
if ! delivery_window "$ROOT" "$n" "${last_frozen##*/}" "$(git -C "$ROOT" rev-parse HEAD)" "$window_main" \
     | tr '\0' '\n' | sort -u > "$_commits_tmp"; then
  rm -f "$_commits_tmp" "$_excl_tmp"; trap - EXIT
  die "потребители 116: список судимых коммитов окна недоступен"
fi
: > "$_excl_tmp"
# Прямые коммиты канала владельца (author = committer = owner) — не предмет контракта:
# они идут быстрым путём владельца со своим живым доказательством и отдельным кругом
# ревьюера, а ПОТРЕБИТЕЛЬ-строки в тексте чужого замороженного контракта для них
# невыполнимы (Н-300, решение владельца 2026-10-16, вариант «б»). Исключаются как
# чужие ленды. Остаточный риск: identity owner при одном uid подделываема — тот же
# известный предел, что у check_staged/pre-push (docs/owner/2026-10-16-agent-pod-polzovatelem-mashiny.md).
if ! _owner_commits="$(git -C "$ROOT" log --no-merges --format='%H%x09%an%x09%cn' "$last_frozen..HEAD" 2>/dev/null)"; then
  rm -f "$_commits_tmp" "$_excl_tmp"; trap - EXIT
  die "потребители 116: список судимых коммитов окна недоступен"
fi
printf '%s\n' "$_owner_commits" | awk -F'\t' '$2 == "owner" && $3 == "owner" { print $1 }' >> "$_excl_tmp"
sort -u "$_excl_tmp" -o "$_excl_tmp"

# ── п2 (195): зонная атрибуция правки писателя (И-5..И-8) ────────────────────
# Правка писателя w коммитом c судится окном контракта N тогда и только тогда,
# когда
#   (а) пара (автор c, w) покрыта ЗОНА-строками ВЫСШЕЙ заморозки N — своё
#       покрытие приоритетно (И-6: M==N не исключается; заказчик правки несёт
#       ПОТРЕБИТЕЛЬ-пробы в своём тексте); иначе
#   (б) пара НЕ покрыта зоной никакого другого замороженного M≠N, чей диапазон
#       применения (frozen/M/1..done/M/1|HEAD) содержит c (И-5) — тогда правка
#       атрибутирована наружу и окном N не судится.
# Этим PR-слияния rebase'ем (автор сохранён, land-маркера нет) атрибутируются
# владельцу своей зоны так же, как ленды: окно 158 больше не судит чужую работу.
#
# ЗОНА-строки и диапазоны — ТОЛЬКО через zones_load (lib_zones.sh, контракт
# 016): второй парсер зон в гейте запрещён (И-5). Сопоставление пути
# литеральное (путь — точный файл либо каталог зоны с завершающим /), как в
# check_zones. Сопоставление ИМЕНИ АВТОРА — литеральное равенство плюс
# расширенное совпадение А1 (зона базовой роли и автор вида z-S; предикат
# общий для своего покрытия и внешней атрибуции, применяется ПОСЛЕ единственного
# zones_load).
#
# Отказ чтения зон атрибуции — ИМЕНОВАННЫЙ rc 1 дословной фразой «потребители
# 116: зоны атрибуции окна не читаются» (И-8), НЕ тихое «зон нет»: пустые зоны
# — законный случай (игрушки без ЗОНА-строк), отказ ≠ пустота. Зоны читаются
# ЛЕНИВО — при первой тронутой паре: ветвь «нет тронутых писателей» остаётся
# vacuous rc 0 (И-7), как и прежде.
ZDIR=""
_zones_read=0

# Соответствие имени автора ЗОНА-строки (181 А1): сначала буквально a==z.
# Дополнительно совпадение допустимо ТОЛЬКО когда имя ЗОНА равно одной из базовых
# ролей (architect, implementer, orchestrator, critic, adversary, reviewer,
# arbiter, consultant), а имя автора имеет форму z-S, где S соответствует
# ^[A-Za-z0-9][A-Za-z0-9._-]*$. Префикс сравнивается ЛИТЕРАЛЬНО: данные не
# становятся regex/glob. ЗОНА «implementer-b» остаётся только точной identity —
# зоной всех implementer она не становится; «implementer-», «implementerX-b» и
# суффикс с «/» расширенного совпадения не получают.
consumer_author_matches() {
  local z="$1" a="$2" suffix
  [ "$z" = "$a" ] && return 0
  case "$z" in
    architect|implementer|orchestrator|critic|adversary|reviewer|arbiter|consultant) ;;
    *) return 1 ;;
  esac
  suffix="${a#"$z"-}"
  [ "$suffix" != "$a" ] || return 1
  [[ "$suffix" =~ ^[A-Za-z0-9][A-Za-z0-9._-]*$ ]]
}

# zone_covers <автор> <путь> <контракт M> — пара покрыта ЗОНА-строками
# контракта M: имя автора — литеральное равенство (или расширенное совпадение
# А1), путь — точный файл либо каталог зоны с завершающим / (семантика
# zones_match_path из lib_zones).
zone_covers() {
  local a="$1" w="$2" m="$3" za zp zn
  [ -n "$ZDIR" ] || return 1
  while IFS=$'\t' read -r za zp zn; do
    [ -n "$za" ] || continue
    consumer_author_matches "$za" "$a" && [ "$zn" = "$m" ] || continue
    case "$zp" in
      */) case "$w" in "$zp"*) return 0 ;; esac ;;
      *)  [ "$w" = "$zp" ] && return 0 ;;
    esac
  done < "$ZDIR/zones_scoped"
  return 1
}

# in_range <контракт M> <коммит> — c ∈ диапазона применения M
# (frozen/M/1..done/M/1 при живом done-теге, иначе до HEAD).
in_range() {
  local m="$1" c="$2" range since until
  range="$(awk -F'\t' -v m="$m" '$1 == m { print $2; exit }' "$ZDIR/ranges")"
  [ -n "$range" ] || return 1
  since="${range%%..*}"
  case "$range" in
    *..*) until="${range#*..}" ;;
    *)    until="" ;;
  esac
  git -C "$ROOT" merge-base --is-ancestor "$since" "$c" 2>/dev/null || return 1
  if [ -n "$until" ]; then
    git -C "$ROOT" merge-base --is-ancestor "$c" "$until" 2>/dev/null || return 1
  fi
  return 0
}

# attributed_out <коммит> <автор> <писатель> — наружная атрибуция И-5: пара
# покрыта зоной замороженного контракта ∧ коммит в его диапазоне. Фильтр M==N
# здесь НЕ пишется: ветвь «своё покрытие» (И-6) уже отсекла M==N для этой же
# пары — ЗОНА-строка N не может покрыть пару, которую только что не покрыла.
attributed_out() {
  local c="$1" a="$2" w="$3" za zp zn
  [ -n "$ZDIR" ] || return 1
  while IFS=$'\t' read -r za zp zn; do
    [ -n "$za" ] || continue
    consumer_author_matches "$za" "$a" || continue
    case "$zp" in
      */) case "$w" in "$zp"*) ;; *) continue ;; esac ;;
      *)  [ "$w" = "$zp" ] || continue ;;
    esac
    if in_range "$zn" "$c"; then return 0; fi
  done < "$ZDIR/zones_scoped"
  return 1
}

# Писатели в правке: зарегистрированные писатели, тронутые коммитами судимого
# множества окна (покоммитная тронутость И-2) МИНУС пары, атрибутированные
# наружу по зонам (195: И-5/И-6). Бежим по коммитам judgeable-set
# (`comm -23 commits exclude` — оба файла лекс-сортированы, хронология не нужна:
# для тронутости достаточно существования коммита), для каждого коммита
# diff-tree путей писателя; первый НЕатрибутированный hit по писателю →
# писатель тронут.
touched_writers=()
for w in "${!writer_consumers[@]}"; do
  hit=0
  while IFS= read -r c; do
    [ -n "$c" ] || continue
    # И-4: отказ git-инструмента добычи окна (rev-list/log/diff-tree) — ИМЕНОВАННЫЙ
    # rc 1 дословной фразой «потребители 116: список судимых коммитов окна
    # недоступен», не тихая пустота. Раньше здесь стояла форма
    # `2>/dev/null | grep -q .` — pipefail превращал rc 128 diff-tree в «не тронут»
    # (vacuous rc 0), отказ маскировался под законно пустое множество. Захват
    # `out=… || die …` сохраняет stderr diff-tree в вывод отказа (по конвенции
    # файла; die — прецедент п2 catch-all «потребители 116: писатель … изменён,
    # потребитель … не верифицирован: …»).
    out="$(git -C "$ROOT" diff-tree -r --no-commit-id --name-only "$c" -- "$w")" || die "потребители 116: список судимых коммитов окна недоступен"
    [ -n "$out" ] || continue
    a="$(git -C "$ROOT" log -1 --format=%an "$c" 2>/dev/null)" || die "потребители 116: список судимых коммитов окна недоступен"
    # Зоны атрибуции — читаются при первой тронутой паре (И-8, лениво).
    if [ "$_zones_read" -eq 0 ]; then
      ZDIR="$(zones_load "$ROOT" 2>/dev/null)" \
        || die "потребители 116: зоны атрибуции окна не читаются"
      [ -n "$ZDIR" ] && [ -f "$ZDIR/zones_scoped" ] && [ -f "$ZDIR/ranges" ] \
        || die "потребители 116: зоны атрибуции окна не читаются"
      _zones_read=1
    fi
    if zone_covers "$a" "$w" "$n"; then hit=1; break; fi  # И-6: своё — судится
    if attributed_out "$c" "$a" "$w"; then continue; fi    # И-5: чужое — вне окна
    hit=1; break
  done < <(comm -23 "$_commits_tmp" "$_excl_tmp")
  if [ "$hit" -eq 1 ]; then
    touched_writers+=("$w")
  fi
done
/usr/bin/rm -f "$_commits_tmp" "$_excl_tmp"
__lib_zones_cleanup
trap - EXIT

# Пустое окно — vacuous rc 0
if [ "${#touched_writers[@]}" -eq 0 ]; then
  exit 0
fi

# ── п3: покрытие ТОЛЬКО пробой исполнения (v3, Б1) ────────────────────────────
# Для каждой пары (тронутый писатель, его потребитель): контракт несёт строку
# `ПОТРЕБИТЕЛЬ <consumer-path>: <cmd>`, гейт ИСПОЛНЯЕТ её в cwd=$ROOT, таймаут 60 с,
# rc 0 обязателен. ПОКАЗЫВАЕТСЯ ПЕРЕД замер-строкой.
for w in "${touched_writers[@]}"; do
  consumers_list="${writer_consumers[$w]}"
  while IFS= read -r consumer; do
    [ -n "$consumer" ] || continue
    consumer_escaped="${consumer//\//\\/}"
    probe_line="$(printf '%s\n' "$body" | sed -nE "s/^ПОТРЕБИТЕЛЬ[[:space:]]+${consumer_escaped}[[:space:]]*:[[:space:]]*(.+)$/\\1/p" | head -n 1)"
    if [ -z "$probe_line" ]; then
      die "потребители 116: писатель $w изменён, потребитель $consumer не верифицирован: нет ПОТРЕБИТЕЛЬ-пробы"
    fi
    _probe_out_file="$(mktemp -t probe116.XXXXXX 2>/dev/null || mktemp)"
    ( cd "$ROOT" && sh -c "$probe_line" ) > "$_probe_out_file" 2>&1 &
    pid=$!
    i=0
    timed_out=0
    while [ "$i" -lt 60 ] && kill -0 "$pid" 2>/dev/null; do
      sleep 1
      i=$((i + 1))
    done
    if kill -0 "$pid" 2>/dev/null; then
      kill -9 "$pid" 2>/dev/null || true
      timed_out=1
    fi
    wait "$pid" 2>/dev/null
    rc=$?
    /usr/bin/rm -f "$_probe_out_file"
    if [ "$timed_out" -eq 1 ]; then
      die "потребители 116: ПОТРЕБИТЕЛЬ-проба превысила таймаут: $consumer"
    fi
    if [ "$rc" != "0" ]; then
      die "потребители 116: ПОТРЕБИТЕЛЬ-проба красна: $consumer: rc $rc"
    fi
  done <<< "$consumers_list"
done

# ── п1-b (замер): если хоть один писатель тронут, контракт обязан нести замер-строку ──
# census-совместимая форма: «замер: `<cmd>` = N census <glob>». Гейт проверяет
# НАЛИЧИЕ строки (исполнение и пересчёт — грамматика 036-В2 на заморозке
# носителя, здесь — наличие).
# Регистратор маппинга (ЭТОТ контракт 038) — на его frozen-теге consumers.d ещё нет
# (живой случай: 038 материализует consumers.d реализацией). Признак объективный:
# git ls-tree <frozen-тег> scripts/consumers.d/ пуст.
#
# R-0207 (та же грамматика правки, что scripts/lib_plan.sh): читатель ОБЯЗАН
# дочитывать поток ЦЕЛИКОМ. Прежние `grep -q`/`grep -Eq` выходят на первой
# строке — писатель (git ls-tree, printf) получает SIGPIPE (rc 141), и под
# `set -o pipefail` непустое дерево читалось как пустое (census необязателен —
# fail-open), а найденная census-строка в середине большого тела — как
# отсутствующая (ложный отказ). Теперь: `grep . >/dev/null` дочитывает поток
# (писатель не гибнет), а census-строка ищется входом БЕЗ трубы — `<<<`.
if git -C "$ROOT" ls-tree -r --name-only "$last_frozen" -- scripts/consumers.d/ 2>/dev/null | grep . >/dev/null; then
  census_pattern='^замер:[[:space:]]*`cat[[:space:]]+scripts/consumers\.d/\*\.tsv[[:space:]]*[|][[:space:]]*wc[[:space:]]+-l`[[:space:]]*=[[:space:]]*[0-9]+[[:space:]]+census[[:space:]]+scripts/consumers\.d/\*\.tsv[[:space:]]*$'
  if ! grep -Eq "$census_pattern" <<< "$body"; then
    tw_list=""
    for w in "${touched_writers[@]}"; do tw_list="$tw_list $w"; done
    die "потребители 116: замер маппинга отсутствует (контракт правит писателя$tw_list)"
  fi
fi

exit 0
