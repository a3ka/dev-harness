# НЕ БАРЬЕР: библиотека, а не гейт. Вердикт кодом возврата выносит тот, кто её подключил; сама
# она только читает замороженные контракты и выдаёт структурированное представление их зон.
#
# Заведено потому, что второй читатель ЗОНА-строк расходился бы молча: check_zones собирал зоны
# из refs/tags/frozen/contracts/ для суда коммитов, а check_staged (контракт 016) читал то же
# для суда staged-множества. Один формат — один читатель: иначе правка контракта меняла бы
# предмет одного барьера и молча не меняла другой, и приёмка зон была бы зелёной у одного и
# красной у другого по одному и тому же дереву. Прецедент — `lib_roles.sh`/`lib_registry.sh`,
# которые сделали то же самое для `verdict:` и тегов заморозок.
#
# КОНТРАКТ ФУНКЦИИ ОДИН — `zones_load <корень>`. Возвращает 0 при успехе (включая случай, когда
# замороженных контрактов нет — пустой результат не ошибка), 1 при отказе реестра, 2 при
# NOT_IMPLEMENTED. Результат — каталог, который функция СОЗДАЁТ и ПЕЧАТАЕТ В STDIO (путь
# единственным stdout-аргументом). Формат файлов внутри — TSV или NUL.
#
# Файлы:
#   zones_scoped    — все валидные ЗОНА-строки из блобов высших заморозок:
#                     автор<TAB>путь<TAB>контракт;
#   zones_violations — нарушения грамматики ЗОНА. NUL-разделённые поля в порядке:
#                     контракт, файл, причина, автор, путь, сырая_строка.
#                     NUL выбран потому, что в ЗОНА-строках он не встречается, а TAB —
#                     может (имя автора с табуляцией — отдельный класс нарушения, и
#                     табулированный сырая строка рвала бы TSV). Поставщик НЕ печатает
#                     текст — текст и формулировка остаются у потребителя (замороженная
#                     ветвь check_zones);
#   ranges          — диапазоны применения: контракт<TAB>frozen/contracts/<NNN>/1[..done/contracts/<NNN>/1];
#   contracts_list  — все NNN контрактов, для которых читан блоб.
#
# Поставщик ИМЯ АВТОРА НЕ ПРОВЕРЯЕТ — эту проверку делает потребитель, потому что у
# check_zones «необъявленные авторы не проверяются» (историческая норма), а у check_staged
# «author пуст → не судится», и обходятся они по-разному. Поставщик отдаёт копию —
# список ЗОНА-строк, — а правило «как с этим жить» выбирает вызвавший.
#
#   bash scripts/check_zones.sh            проверить это дерево (через lib_zones)
#   bash scripts/check_staged.sh <корень>  проверить другое (через lib_zones)
set -uo pipefail

unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE GIT_OBJECT_DIRECTORY \
      GIT_ALTERNATE_OBJECT_DIRECTORIES GIT_TEMPLATE_DIR GIT_CEILING_DIRECTORIES
export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null

# ЛЕНИВО подключаем next_id.sh как источник project_paths_resolve (контракт 996
# круг 4 — см. комментарий выше и в scripts/next_id.sh). В production-дереве
# next_id.sh всегда рядом (подключается раньше или позже — неважно: функция
# одна и та же). В toy-мире check_hooks/sh next_id.sh отсутствует; source
# неудачен, set -e НЕ установлен — текущий файл продолжает загрузку, и
# zones_load ниже делает declare -F project_paths_resolve, видит «нет
# функции», не открывает ветку вызова. `_self_dir` нужен только потому, что
# BASH_SOURCE[0] в этом блоке — сам lib_zones.sh и мог быть sourced через
# симлинк; собственный каталог надёжнее.
_self_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" 2>/dev/null && pwd)" || true
if [ -n "${_self_dir:-}" ] && [ -x "$_self_dir/next_id.sh" ]; then
  NEXT_ID_LIB=1
  # shellcheck disable=SC1091
  . "$_self_dir/next_id.sh" || true
fi
unset _self_dir

# Канонизация пути БЕЗ mkdir — спуск до существующего предка + pwd -P.
lib_zones_canon() {
  local p="$1" tail="" cur _c
  [ -n "$p" ] || return 1
  case "$p" in /*) ;; *) p="$PWD/$p" ;; esac
  cur="$p"
  while [ ! -d "$cur" ] && [ -n "$cur" ]; do
    tail="/${cur##*/}${tail}"
    cur="${cur%/*}"
  done
  [ -n "$cur" ] || return 1
  _c="$(cd "$cur" 2>/dev/null && pwd -P 2>/dev/null)" || return 1
  printf '%s%s' "$_c" "$tail"
}

# Вынесение скратча НАРУЖУ корня (канон 014: scratch живёт вне стерегомого
# дерева в любом режиме — иначе чужой корень без .gitignore загрязняется
# при первом же zones_load, и пре-условие «главное дерево чисто» режет раньше
# ожидаемого отказа). Каталог скратча и маркер-файл лежат рядом под
# ${TMPDIR:-/tmp}/lib_zones.<hash8 корня>.XXXXXX (скратч) и тот же префикс
# + .active (маркер); LIB_ZONES_BASE позволяет потребителю указать иную базу.
#
# hash8 от КАНОНИЧЕСКОГО корня — лексические алиасы одного пути дают один
# и тот же каталог скратча (прецедент verify_antiplacebo HASH8).
__lib_zones_paths() {  # <корень>  →  stdout: canon\ntemplate\nmarker
  local canon h base
  canon="$(lib_zones_canon "$1")" || return 1
  h="$(printf '%s' "$canon" | sha256sum | cut -c1-8)"
  base="${LIB_ZONES_BASE:-${TMPDIR:-/tmp}}"
  printf '%s\n%s/lib_zones.%s.XXXXXX\n%s/lib_zones.%s.active\n' \
    "$canon" "$base" "$h" "$base" "$h"
}

# Уборка устаревших маркера и оболочек (от прошлых прогонов и крашей) при
# каждом zones_load — чтобы /tmp не копил мусор. Принимает три пути одной
# строкой: канон., шаблон mktemp, маркер.
__lib_zones_self_gc() {
  local marker="$1" scratch_tmpl="$2" base p d bn
  # 1) Маркер: подчистить указанный им скратч и сам файл.
  if [ -f "$marker" ]; then
    p="$(cat "$marker" 2>/dev/null || true)"
    [ -n "$p" ] && [ "$p" != "$marker" ] && [ -d "$p" ] && rm -rf -- "$p"
    rm -f -- "$marker"
  fi
  # 2) Сироты: каталоги с тем же префиксом (без финального .XXXXXX).
  base="${scratch_tmpl%.XXXXXX}"
  for d in "$base".*; do
    [ -e "$d" ] || continue
    bn="${d##*/}"
    case "$bn" in
      *.active) continue ;;   # marker — снят шагом 1
    esac
    [ -d "$d" ] && rm -rf -- "$d"
  done
}

# Уборка скратча zones_load из EXIT-ловушки потребителя: читает маркер по
# НОВОМУ пути (вне корня) и снимает скратч. Подробно: zones_load пишет маркер
# сразу после mktemp; маркер на диске переживает границу `$(zones_load ...)`
# (подshell выхода НЕ запускает EXIT-ловушку — проверено эмпирически, $BASHPID
# родителя и подshell'а различаются), и родительская ловушка читает маркер,
# удаляя каталог скратча уже после того, как потребитель прочитал файлы из него.
#
# Потребитель ОБЯЗАН задать `LIB_ZONES_ROOT=$root` (канонический) ДО первого
# вызова zones_load — иначе очистка no-op, и ответственность за скратч ложится
# на потребителя. check_zones.sh выставляет LIB_ZONES_ROOT сразу после
# вычисления ROOT и зовёт __lib_zones_cleanup из своего EXIT-ловушки совместно
# с `rm -rf "$TMP"` — так снимаются ОБА скратча скрипта (свой + lib_zones),
# без шанса на подмену `trap ... EXIT` в обход.
__lib_zones_cleanup() {
  if [ -n "${LIB_ZONES_ROOT:-}" ]; then
    local marker
    if ! marker="$(__lib_zones_paths "$LIB_ZONES_ROOT" 2>/dev/null | sed -n '3p')"; then
      return 0
    fi
    [ -n "$marker" ] || return 0
    [ -f "$marker" ] || return 0
    local p
    p="$(cat "$marker" 2>/dev/null || true)"
    [ -n "$p" ] && [ "$p" != "$marker" ] && rm -rf -- "$p"
    rm -f -- "$marker"
  fi
}

# zones_declare_rows <контракт> <файл> <каталог-результата> — ЕДИНСТВЕННЫЙ парсер
# ЗОНА-строк (грамматика — заголовок файла). Читает строки тела контракта из stdin
# (уже отфильтрованные `^ЗОНА `) и ДОБАВЛЯЕТ валидные строки в
# <каталог>/zones_scoped (автор<TAB>путь<TAB>контракт), нарушения — в
# <каталог>/zones_violations (6 полей через NUL: контракт, файл, причина, автор,
# путь, сырая_строка — формат заголовка zones_load).
#
# Вынесено из zones_load кодовой правкой «цикл v+1» (слово владельца 2026-10-22
# ~21:20 UTC): переопределение «предстоящее v+1» в check_zones перечитывает
# ЗОНА-строки из РАБОЧЕГО файла ветки ТЕМ ЖЕ парсером — второй читатель формата
# расходился бы молча (та же причина, по которой библиотека заведена, контракт 016).
zones_declare_rows() {  # <nnn> <file> <outdir>; ЗОНА-строки — stdin
  local nnn="$1" file="$2" out="$3"
  local line rest author paths p
  while IFS= read -r line; do
    [ -n "$line" ] || continue
    rest="${line#ЗОНА }"
    author="${rest%%:*}"
    paths="${rest#*:}"
    if [ "$author" = "$rest" ] || [ -z "${author//[[:space:]]/}" ]; then
      printf '%s\0%s\0%s\0%s\0%s\0%s\n' \
        "$nnn" "$file" "bad_author" "$author" "" "$line" >> "$out/zones_violations"
      continue
    fi
    # ТАБУЛЯЦИЯ В ИМЕНИ АВТОРА ЗАПРЕЩЕНА (адверсарий: TSV-сериализация рвёт имя надвое).
    if [[ "$author" == *$'\t'* ]]; then
      printf '%s\0%s\0%s\0%s\0%s\0%s\n' \
        "$nnn" "$file" "tab_in_author" "$author" "" "$line" >> "$out/zones_violations"
      continue
    fi
    if [ -z "${paths//[[:space:]]/}" ]; then
      printf '%s\0%s\0%s\0%s\0%s\0%s\n' \
        "$nnn" "$file" "no_paths" "$author" "" "$line" >> "$out/zones_violations"
      continue
    fi
    # РАСЩЕПЛЕНИЕ БЕЗ ПОДСТАНОВКИ ИМЁН ФАЙЛОВ (Н-39: `for p in $paths` без set -f раскрывает
    # `scripts/*` в реальные файлы каталога, и зона становится тотальной).
    set -f
    # shellcheck disable=SC2086
    for p in $paths; do
      case "$p" in
        *'"'*)
          printf '%s\0%s\0%s\0%s\0%s\0%s\n' \
            "$nnn" "$file" "quote_in_path" "$author" "$p" "$line" >> "$out/zones_violations"
          continue ;;
      esac
      case "$p" in
        *\*) printf '%s\0%s\0%s\0%s\0%s\0%s\n' \
               "$nnn" "$file" "bad_prefix" "$author" "$p" "$line" >> "$out/zones_violations"; continue ;;
        *)  ;;
      esac
      printf '%s\t%s\t%s\n' "$author" "$p" "$nnn" >> "$out/zones_scoped"
    done
    set +f
  done
}

# zones_load <корень-репо>
# stdout: каталог с файлами zones_scoped, zones_violations, ranges, contracts_list.
# rc 0 при успехе (включая «нет контрактов»); 1 при отказе реестра; 2 при NOT_IMPLEMENTED.
#
# Пути — ИЗ БЛОБА ВЫСШЕЙ ЗАМОРОЗКИ, не из рабочего дерева (иначе правка контракта расширяла бы
# зону без заморозки). Диапазон применения — от ПЕРВОЙ заморозки контракта до done-тега, если
# он есть, иначе до HEAD (Н-14).
# project_paths_resolve <REPO> — ЕДИНЫЙ резолвер путей профиля (контракт 996
# пакет Б-5/Б-9, исправление toy-миров). ДОМ определения перенесён в
# scripts/next_id.sh (круг 4 реализации 996, BR-см. frozen/contracts/996/1):
# структурная клетка `structure-one-paths-resolve` следит, чтобы в scripts/*.sh
# было РОВНО одно объявление `project_paths_resolve()`, и тело держится в
# next_id.sh. lib_zones.sh подключает next_id.sh ЛЕНИВО (см. ниже), чтобы
# параллельный вход (читатель зон — check_zones, check_staged, land_agent,
# check_no_leak, zones_load этого файла) получил функцию для подключаемого
# скрипта в обоих порядках: сначала lib_zones.sh (check_staged) и сначала
# next_id.sh (check_zones).
#
# Toy-мир check_hooks/sh копирует lib_zones.sh БЕЗ next_id.sh — функция
# остаётся неопределённой, и zones_load ниже делает `declare -F project_paths_resolve
# > /dev/null` ПЕРЕД вызовом: false → вызов не открывается, CONTRACTS_PATH
# остаётся дефолтным «contracts/». Именно это поведение прежней редакции
# закрывало check_hooks (свой сценарий без профиля), и его сохранение —
# единственная причина, по которой функция не подтягивается жадно.

zones_load() {
  local root="$1" self_dir out paths canon scratch_tmpl marker contracts nnn vmax vmax_tag body file
  self_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
  # shellcheck disable=SC1091
  . "$self_dir/lib_registry.sh"

  root="$(lib_zones_canon "$root")" || {
    printf 'NOT_IMPLEMENTED: канонизация корня отказала\n' >&2; return 2; }
  command -v git >/dev/null 2>&1 || { printf 'NOT_IMPLEMENTED: нет git\n' >&2; return 2; }
  git -C "$root" rev-parse --git-dir >/dev/null 2>&1 \
    || { printf 'NOT_IMPLEMENTED: %s не репозиторий\n' "$root" >&2; return 2; }

  # 996 (Б-5/Б-9): путь контрактов внутри замороженного тега — из
  # ЭФФЕКТИВНОГО профиля через функцию project_paths_resolve (определена ниже
  # в этой же библиотеке; дословный дубль есть в scripts/next_id.sh, откуда
  # импортируется freeze/done/check_zones/check_staged). Дубликат резолв-блока
  # лишний (контракт 996 §Интерфейсы «helper вызывает resolver один раз»).
  # Раньше здесь стоял `bash "$self_dir/project_workflow.sh"` — отдельный процесс,
  # который в toy-мире check_hooks.sh (toy_scratch несёт lib_zones.sh, но не
  # project_workflow.sh) падал rc 127 «No such file» и валил положительный контроль
  # antiplacebo. Функция доступна через source, отдельный процесс не нужен.
  local CONTRACTS_PATH="contracts/"
  if [ -f "$root/harness.project.json" ] && declare -F project_paths_resolve > /dev/null; then
    if _pp_out="$(project_paths_resolve "$root" 2>/dev/null)"; then
      _cpath="$(printf '%s' "$_pp_out" | jq -r '.contracts // empty' 2>/dev/null || true)"
      if [ -n "$_cpath" ]; then
        # Relative form (для `git ls-tree --name-only` через префикс-фильтр):
        case "$_cpath" in
          "$root"/*) _cpath="${_cpath#"$root"/}" ;;
          *)         _cpath="${_cpath#/}" ;;
        esac
        CONTRACTS_PATH="${_cpath%/}/"
      fi
    fi
    # Битый профиль / наружу-R → CONTRACTS_PATH остаётся дефолтным «contracts/»
    # как fallback для зон-либа (не делает записей, только читает frozen-теги).
    unset _pp_out _cpath
  fi

  local state
  state="$(registry_state "$root" 'frozen/')"
  case "$state" in
    full|unknown-remote) ;;
    *)
      printf 'NOT_IMPLEMENTED: реестр заморозок недоступен: %s\n' "$state" >&2
      return 2 ;;
  esac

  # Скратч и маркер живут ВНЕ корня (канон 014, см. __lib_zones_paths).
  # hash8 от канонического корня → лексические алиасы делят один скратч.
  paths="$(__lib_zones_paths "$root")" || {
    printf 'NOT_IMPLEMENTED: пути скратча не вычислить\n' >&2; return 2; }
  canon="$(printf '%s\n' "$paths" | sed -n '1p')"
  scratch_tmpl="$(printf '%s\n' "$paths" | sed -n '2p')"
  marker="$(printf '%s\n' "$paths" | sed -n '3p')"
  # Self-GC: подчищаем устаревшие маркер/оболочки от прошлых прогонов и крашей —
  # иначе /tmp копит мусор от однократного краша до перезагрузки.
  __lib_zones_self_gc "$marker" "$scratch_tmpl"
  out="$(mktemp -d "$scratch_tmpl")" || {
    printf 'NOT_IMPLEMENTED: mktemp не создал скратч по %s\n' "$scratch_tmpl" >&2; return 2; }
  # Регистрация скратча для очистки на EXIT родительской оболочки: маркер на диске
  # переживает `$(zones_load ...)` (подshell выхода НЕ запускает EXIT-ловушку —
  # проверено эмпирически, $BASHPID родителя и подshell'а различаются) и читается
  # __lib_zones_cleanup из ловушки потребителя (см. описание функции выше).
  printf '%s\n' "$out" > "$marker"
  : > "$out/zones_scoped"
  : > "$out/zones_violations"
  : > "$out/ranges"
  : > "$out/contracts_list"

  contracts=0
  while IFS= read -r nnn; do
    [ -n "$nnn" ] || continue
    contracts=$((contracts + 1))
    printf '%s\n' "$nnn" >> "$out/contracts_list"

    vmax=0
    while IFS= read -r t; do
      if [[ "$t" =~ ^refs/tags/frozen/contracts/${nnn}/([0-9]+)$ ]]; then
        local k=$((10#${BASH_REMATCH[1]}))
        [ "$k" -gt "$vmax" ] && vmax="$k"
      fi
    done < <(git -C "$root" for-each-ref --format='%(refname)' 'refs/tags/frozen/contracts/' 2>/dev/null | sort)
    [ "$vmax" -gt 0 ] || continue

    vmax_tag="refs/tags/frozen/contracts/$nnn/$vmax"
    file="$(git -C "$root" ls-tree -r --name-only "${vmax_tag}^{commit}" -- ":(literal)${CONTRACTS_PATH%/}" 2>/dev/null \
            | awk -v n="$nnn" -v cp="$CONTRACTS_PATH" 'index($0, cp n "-") == 1 { print; exit }')"
    [ -n "$file" ] || continue
    body="$(git -C "$root" cat-file -p "${vmax_tag}^{commit}:$file" 2>/dev/null || true)"

    zones_declare_rows "$nnn" "$file" "$out" \
      < <(printf '%s\n' "$body" | grep '^ЗОНА ' || true)

    # Конец диапазона — тег done/contracts/<NNN>/1 (Н-14).
    local done_ref="done/contracts/$nnn/1"
    if git -C "$root" rev-parse --verify --quiet "refs/tags/$done_ref" >/dev/null; then
      if git -C "$root" merge-base --is-ancestor "refs/tags/$done_ref" HEAD; then
        printf '%s\t%s..%s\n' "$nnn" "frozen/contracts/$nnn/1" "$done_ref" >> "$out/ranges"
      else
        printf '%s\tfrozen/contracts/%s/1\n' "$nnn" "$nnn" >> "$out/ranges"
      fi
    else
      printf '%s\tfrozen/contracts/%s/1\n' "$nnn" "$nnn" >> "$out/ranges"
    fi
  done < <(git -C "$root" for-each-ref --format='%(refname)' 'refs/tags/frozen/contracts/' 2>/dev/null \
           | awk -F/ '/^refs\/tags\/frozen\/contracts\// { print $5 }' | sort -u)

  printf '%s\n' "$out"
  return 0
}

# Проверка пути staged-файла против зон автора.
# Принимает каталог результата zones_load и имя автора; возвращает 0 если путь в зоне, иначе 1.
zones_match_path() {
  local out="$1" author="$2" path="$3" a pp inside
  inside=1
  while IFS=$'\t' read -r a pp _; do
    [ "$a" = "$author" ] || continue
    case "$pp" in
      */) case "$path" in "$pp"*) inside=0; printf '%s\n' "$pp"; break ;; esac ;;
      *)  [ "$path" = "$pp" ] && { inside=0; printf '%s\n' "$pp"; break; } ;;
    esac
  done < <(awk -F'\t' -v a="$author" '$1 == a { print $1 "\t" $2 }' "$out/zones_scoped" | sort -u)
  [ "$inside" -eq 0 ]
}

# Список ВСЕХ ЗОН указанного автора в каталоге результата zones_load.
zones_for_author() {
  local out="$1" author="$2"
  awk -F'\t' -v a="$author" '$1 == a { print $2 }' "$out/zones_scoped" | sort -u
}

# ══ ОКНО ПРИНЯТОЙ ИСТОРИИ (контракт 236, инварианты Б1–Б6) ══════════════════
#
# Здесь живут ДВА шва, которые читают поставки (контракт 236, Б5):
#
#   delivery_window <корень> <NNN> <V> <H> <MAIN>
#       окно судимых коммитов предмета: rc 0, stdout — полные SHA, каждый
#       NUL-терминирован; законное пустое окно — пустой stdout. Ошибка
#       основания (remote/объект/перечисление) — rc 2 с именованной причиной
#       DELIVERY_BASIS_INVALID, НЕ пустое окно.
#
#   delivery_import <корень> <коммит> <путь> <MAIN>
#       пара «коммит-путь» привезена полномочной owner-поставкой: rc 0 — да;
#       rc 1 — основания нет; rc 2 — основание неизвестно. stdout пуст.
#
# ОБА шва — библиотечные: они принимают УЖЕ удостоверенный MAIN (живой
# origin/main) и ничего не удостоверяют сами; за получение MAIN отвечает
# вызывающий CLI (delivery_main_sha — единственный способ добыть MAIN:
# `git ls-remote origin refs/heads/main`; локальный tracking-ref, кеш и время
# коммита полномочиями НЕ являются).
#
# Поставка (Б2/Б3) — двухродительский merge в first-parent истории MAIN,
# чей p2 содержит F поставляемого N/v, frozen-блоб контракта побайтно равен
# блобам на p2 и на самой поставке, дерево поставки равно полному
# бесконфликтному `git merge-tree p1 p2`, и она либо обычный ленд
# (`land: wip/N/роль`, author=committer=orchestrator), либо owner-импорт
# (author=owner, committer=owner|GitHub, и в теле поставки строка разрешения
# frozen-пути contracts/N-*.md, прочитанная НАСТОЯЩИМ razreshil).
#
# Окно (Б4): начальное множество Reach(H) ∖ Reach(F); собственная принятая
# поставка N/v вычитается целиком (Reach(M)), полномочная чужая поставка —
# привезённой историей (Reach(p2) ∖ Reach(p1)) и сама собой. Поставка другой
# версии N/v не закрывает N/v; непокрытая своя работа не исчезает.
#
# Грамматику разрешения читает НАСТОЯЩИЙ канал (scripts/check_charter.sh,
# razreshil) — двойника парсера здесь нет: delivery_sanctioned зовёт
# razreshil в отдельном процессе (CHARTER_LIB=1) с тем же окружением, что и
# остальные потребители библиотеки.

DELIVERY_SUPPLIES=()            # поставки: "merge|p1|p2|NNN|V|owner"
DELIVERY_SUPPLIES_KEY=""        # ключ кэша поставок (корень|MAIN|all)
DELIVERY_OWNER_SUPPLIES=()      # owner-поставки (тот же формат)
DELIVERY_OWNER_KEY=""           # ключ кэша owner-поставок
declare -A DELIVERY_TAG_PATH=() # тег → единственный контрактный путь ("-" — нет)
declare -A DELIVERY_OWNER_PATHS=() # "merge|путь" → 1 (путь, разрешённый поставкой)
declare -A DELIVERY_OWNER_DONE=()  # поставка → 1 (набор её путей уже посчитан)
declare -A DELIVERY_OWNER_SET=()  # поставка → 1 (набор привезённых коммитов посчитан)
declare -A DELIVERY_OWNER_COMMITS=() # "merge|коммит" → 1 (привезённый коммит)
declare -A DELIVERY_COMMIT_OK=()   # "корень|коммит" → 1 (разрешим) | 0 (не разрешим)
declare -A DELIVERY_MAIN_BY_ROOT=()  # корень → MAIN (основание ЭТОГО корня)
declare -A DELIVERY_MAIN_RC_BY_ROOT=() # корень → rc добывания (2 — отказ)
DELIVERY_MAIN_ROOT=""             # корень, которому принадлежит DELIVERY_MAIN

delivery_error() { printf 'DELIVERY_BASIS_INVALID: %s\n' "$*" >&2; }

# delivery_main_sha <корень> → stdout: полный SHA живого origin/main.
# rc 2 — remote недоступен (ошибка remote: origin не настроен, сеть, URL) —
#         основание не удостоверено, дверь обязана отказать ИМЕНОВАННО.
# rc 3 — origin ответил, но refs/heads/main не опубликован: принятых поставок
#         нет (пустой origin — авторитет молчит, а не ошибся).
# DELIVERY_MAIN (заданный вызывающим, который уже снял ЖИВОЙ снимок origin) —
# единственный путь без повторного сетевого захода.
# Short-circuit действует только для СВОЕГО корня: DELIVERY_MAIN, принадлежащий
# другому корню, не полномочие для этого (контракт 236, Б1/Б5). Пока основание
# задано вызывающим (DELIVERY_MAIN_ROOT пуст), оно полномочие для запрошенного
# корня; как только библиотека привязала своё значение к корню
# (DELIVERY_MAIN_ROOT), чужая привязка более не срабатывает.
delivery_main_sha() {
  local root="$1" out
  if [ -n "${DELIVERY_MAIN:-}" ] && [ "${DELIVERY_MAIN_ROOT:-$root}" = "$root" ]; then
    printf '%s\n' "$DELIVERY_MAIN"
    return 0
  fi
  out="$(git -C "$root" ls-remote origin refs/heads/main 2>/dev/null)" || return 2
  out="${out%%[[:space:]]*}"
  [ -n "$out" ] || return 3
  [[ "$out" =~ ^[0-9a-f]{40}$ ]] || return 2
  printf '%s\n' "$out"
}

# delivery_identity_exempt_sha <sha> → 0, если коммит входит в ИСТОРИЧЕСКИЕ
# исключения И-9. Список ОДИН на оба барьера (ленд и pre-push): второй список
# исключений был бы вторым читателем семантики И-9.
#
# ГРАНДФАЗЕР И-9 (слово владельца 2026-10-16, рекомендация консультанта Astra, Н-293):
# восемь исторических коммитов контракта 105 (предки frozen/contracts/105/1) созданы
# оркестратором под identity architect/critic (author≠committer).
# ГРАНДФАЗЕР И-9 (слово владельца 2026-12-01, R-0397): три коммита контракта 217
# Complior-back (48a9deb6, 67c10db0, 9c87b339) созданы оркестратором под identity
# architect; frozen 217/1–3 стоят на их потомках.
# Исключение ТОЛЬКО из сравнения author/committer; членство committer в реестре
# ролей, И-3, зоны и устав проверяются как обычно. Другие SHA — нет.
delivery_identity_exempt_sha() {
  case "$1" in
    8bf82cbe495b7c0a9248205018e35098649c1601|84552398e40688b506a92dab35c5c6016165356d|\
    33476a1ef8d831e460497662c7688f452d1221b8|4d5fdfa275bb1f81b41f8f7c6402494b6fcb9197|\
    eb5668c6acea9d0f9232cb8ccd0d7e181f521315|b681c5e3a82802f95259f1d6273a90173d083cd0|\
    3d0226154a3ab4be215ba08f123c99f4671a81df|f3bf76d664fb4c09d815fe4cfe4eb1a7547a7448|\
    48a9deb60706d00ca790891a3daf5dfe5806bc2b|67c10db05370354a122b40eb8c1549aac745306e|\
    9c87b339aec85ae599bd7cb9b640b7c2bed6c5c5)
      return 0 ;;
  esac
  return 1
}

# delivery_tag_contract_path <корень> <тег> <NNN> → stdout: единственный
# contracts/<NNN>-*.md тега; rc 2 — такого пути нет или их несколько
# (основание не удостоверено). Результат кэшируется на тег.
delivery_tag_contract_path() {
  local root="$1" tag="$2" nnn="$3" paths path count
  if [ -n "${DELIVERY_TAG_PATH[$tag]+x}" ]; then
    if [ "${DELIVERY_TAG_PATH[$tag]}" = "-" ]; then return 2; fi
    printf '%s\n' "${DELIVERY_TAG_PATH[$tag]}"
    return 0
  fi
  paths="$(git -C "$root" ls-tree -r --name-only "$tag" -- contracts/ 2>/dev/null \
           | awk -v n="$nnn" '$0 ~ ("^contracts/" n "-[^/]+\\.md$")')" || paths=""
  count="$(printf '%s\n' "$paths" | grep -c . || true)"
  if [ "$count" != "1" ]; then
    DELIVERY_TAG_PATH[$tag]="-"
    return 2
  fi
  path="$paths"
  DELIVERY_TAG_PATH[$tag]="$path"
  printf '%s\n' "$path"
}

# delivery_sanctioned <корень> <коммит> <путь> → 0, если строка разрешения
# выдана ИМЕННО этим коммитом (грамматика razreshil — настоящая, не двойник).
# Отдельный процесс: razreshil живёт в check_charter.sh и требует окружения
# g/bad, которого в библиотеке нет.
delivery_sanctioned() {
  local root="$1" c="$2" p="$3"
  DELIVERY_IMPORT_INNER=1 bash -c '
    CHARTER_LIB=1
    # shellcheck disable=SC1091
    . "$1/scripts/check_charter.sh" || exit 2
    ROOT="$1"
    g() { git -C "$ROOT" "$@"; }
    bad() { :; }
    razreshil "$2" "$3"
  ' _ "$root" "$c" "$p"
}

# delivery_owner_paths <корень> <коммит> → список КАНДИДАТНЫХ путей, названных
# строками разрешения в теле коммита. Это ФИЛЬТР кандидатов, а не суд: решение
# «разрешено ли» принимает razreshil (delivery_sanctioned). Фильтр нужен, чтобы
# не спрашивать razreshil про каждый путь дерева.
delivery_owner_paths() {
  local root="$1" c="$2" line path
  while IFS= read -r line; do
    case "$line" in
      'РАЗРЕШИЛ-ВЛАДЕЛЕЦ:'*) ;;
      *) continue ;;
    esac
    line="${line#'РАЗРЕШИЛ-ВЛАДЕЛЕЦ:'}"
    line="${line#"${line%%[![:space:]]*}"}"
    if [ "${line:0:1}" = '"' ]; then
      path="${line:1}"; path="${path%%\"*}"
    else
      path="${line%%[[:space:]]*}"
    fi
    [ -n "$path" ] || continue
    printf '%s\n' "$path"
  done < <(git -C "$root" show -s --format=%B "$c" 2>/dev/null)
}

# delivery_owner_nnn <корень> <коммит> → список NNN, чьи frozen-пути названы
# строками разрешения в теле коммита (КАНДИДАТЫ; само разрешение решает
# razreshil). Смысл: owner-поставка может освободить только frozen-путь
# contracts/N-*.md, поэтому искать поставку имеет смысл по названным путям.
delivery_owner_nnn() {
  local root="$1" c="$2" path nnn
  while IFS= read -r path; do
    [ -n "$path" ] || continue
    case "$path" in
      contracts/[0-9][0-9][0-9]-*.md)
        nnn="${path#contracts/}"; nnn="${nnn%%-*}"
        printf '%s\n' "$nnn" ;;
    esac
  done < <(delivery_owner_paths "$root" "$c") | sort -u
}

# delivery_supplies <корень> <MAIN> <all|owner> → 0; список поставок —
# в DELIVERY_SUPPLIES (all) или DELIVERY_OWNER_SUPPLIES (owner).
# Режим owner — только owner-поставки: обычный ленд не может освободить пару
# «коммит-путь», поэтому импорт считается без него (скоро admitting: обычных
# лендов в живой истории станции сотни).
# rc 2 — MAIN не разрешим (основание не удостоверено).
delivery_supplies() {
  local root="$1" main="$2" mode="${3:-all}"
  local key
  key="$root|$main|$mode"
  if [ "$mode" = "owner" ]; then
    if [ "${DELIVERY_OWNER_KEY:-}" = "$key" ]; then return 0; fi
  else
    if [ "${DELIVERY_SUPPLIES_KEY:-}" = "$key" ]; then return 0; fi
  fi
  if ! git -C "$root" rev-parse --verify --quiet "${main}^{commit}" >/dev/null 2>&1; then
    delivery_error "MAIN не разрешим: $main"
    return 2
  fi
  local -a found=()
  local m parents author committer subject nnn tag v path blobs b1 b2 b3 auto tree
  local owner_candidate nnn_list p1 p2 cand tags_by_nnn
  local -a parents_a
  # СПИСОК ЗАМОРОЗОК — ОДИН вызов на всю поставку, не один на merge (в живой
  # истории станции first-parent merge'ей сотни): группируем версии по номеру.
  declare -A tags_by_nnn=()
  local tagline nnn_t v_t
  while IFS= read -r tagline; do
    case "$tagline" in
      frozen/contracts/[0-9][0-9][0-9]/[0-9]*) ;;
      *) continue ;;
    esac
    nnn_t="${tagline#frozen/contracts/}"; nnn_t="${nnn_t%%/*}"
    v_t="${tagline##*/}"
    tags_by_nnn["$nnn_t"]="${tags_by_nnn[$nnn_t]:-}$v_t "
  done < <(git -C "$root" for-each-ref --format='%(refname:short)' \
             'refs/tags/frozen/contracts/' 2>/dev/null)
  while IFS=$'\x1f' read -r m parents author committer subject; do
    [ -n "$m" ] || continue
    IFS=' ' read -r -a parents_a <<< "$parents"
    [ "${#parents_a[@]}" -eq 2 ] || continue
    p1="${parents_a[0]}"; p2="${parents_a[1]}"
    owner_candidate=0
    nnn_list=""
    if [ "$author" = "orchestrator" ] && [ "$committer" = "orchestrator" ]; then
      [ "$mode" = "owner" ] && continue
      if [[ "$subject" =~ ^land:\ wip/([0-9]{3})/[^[:space:]/]+$ ]]; then
        nnn_list="${BASH_REMATCH[1]}"
      fi
    fi
    if [ "$author" = "owner" ] && { [ "$committer" = "owner" ] || [ "$committer" = "GitHub" ]; }; then
      owner_candidate=1
      nnn_list="$(delivery_owner_nnn "$root" "$m")"
    fi
    [ -n "$nnn_list" ] || continue
    # shellcheck disable=SC2086
    for nnn in $nnn_list; do
      # shellcheck disable=SC2086
      for v in ${tags_by_nnn[$nnn]:-}; do
        tag="frozen/contracts/$nnn/$v"
        git -C "$root" merge-base --is-ancestor "$tag" "$p2" 2>/dev/null || continue
        path="$(delivery_tag_contract_path "$root" "$tag" "$nnn")" || {
          delivery_error "заморозка $tag: нет единственного контракта contracts/$nnn-*.md"
          return 2
        }
        blobs="$(git -C "$root" rev-parse "$tag:$path" "$p2:$path" "$m:$path" 2>/dev/null)" \
          || { delivery_error "поставка $m: контрактный путь $path не разрешим"; return 2; }
        b1="$(printf '%s\n' "$blobs" | sed -n 1p)"
        b2="$(printf '%s\n' "$blobs" | sed -n 2p)"
        b3="$(printf '%s\n' "$blobs" | sed -n 3p)"
        [ "$b1" = "$b2" ] && [ "$b2" = "$b3" ] || continue
        auto="$(git -C "$root" merge-tree --write-tree "$p1" "$p2" 2>/dev/null)" || continue
        tree="$(git -C "$root" rev-parse --verify --quiet "$m^{tree}" 2>/dev/null)" || continue
        [ "${auto%%$'\n'*}" = "$tree" ] || continue
        if [ "$owner_candidate" = "1" ]; then
          # ПРИЗНАННЫЕ пути поставки решает НАСТОЯЩИЙ razreshil; строки тела дают
          # только кандидатов. Набор считается один раз на поставку.
          if [ -z "${DELIVERY_OWNER_DONE[$m]:-}" ]; then
            DELIVERY_OWNER_DONE["$m"]=1
            while IFS= read -r cand; do
              [ -n "$cand" ] || continue
              if delivery_sanctioned "$root" "$m" "$cand"; then
                DELIVERY_OWNER_PATHS["$m|$cand"]=1
              fi
            done < <(delivery_owner_paths "$root" "$m")
          fi
          if [ -n "${DELIVERY_OWNER_PATHS[$m|$path]:-}" ]; then
            found+=("$m|$p1|$p2|$nnn|$v|1")
          fi
          continue
        fi
        found+=("$m|$p1|$p2|$nnn|$v|0")
      done
    done
  done < <(git -C "$root" log --first-parent --merges \
             --format='%H%x1f%P%x1f%an%x1f%cn%x1f%s' "$main" 2>/dev/null)
  if [ "$mode" = "owner" ]; then
    DELIVERY_OWNER_SUPPLIES=("${found[@]}")
    DELIVERY_OWNER_KEY="$key"
    DELIVERY_OWNER_SET=()
    DELIVERY_OWNER_COMMITS=()
  else
    DELIVERY_SUPPLIES=("${found[@]}")
    DELIVERY_SUPPLIES_KEY="$key"
  fi
  return 0
}

# delivery_window <корень> <NNN> <V> <H> <MAIN> → rc 0; stdout — полные SHA
# судимых коммитов, каждый NUL-терминирован (законное пустое окно — пусто).
# rc 2 — основание не удостоверено (именованная причина в stderr).
delivery_window() {
  local root="$1" n="$2" v="$3" h="$4" main="$5"
  local frozen entry merge p1 p2 other version owner sha
  case "$n" in [0-9][0-9][0-9]) ;; *) delivery_error "NNN не по грамматике: $n"; return 2 ;; esac
  [[ "$v" =~ ^[1-9][0-9]*$ ]] || { delivery_error "версия не по грамматике: $v"; return 2; }
  [[ "$h" =~ ^[0-9a-f]{40}$ ]] || { delivery_error "H не полный Git SHA: $h"; return 2; }
  [[ "$main" =~ ^[0-9a-f]{40}$ ]] || { delivery_error "MAIN не полный Git SHA: $main"; return 2; }
  git -C "$root" rev-parse --verify --quiet "${h}^{commit}" >/dev/null 2>&1 \
    || { delivery_error "H не разрешим: $h"; return 2; }
  frozen="frozen/contracts/$n/$v"
  git -C "$root" rev-parse --verify --quiet "${frozen}^{commit}" >/dev/null 2>&1 \
    || { delivery_error "заморозка не разрешима: $frozen"; return 2; }
  delivery_supplies "$root" "$main" || return 2
  local -A reach_h=() sel=()
  while IFS= read -r sha; do
    [ -n "$sha" ] || continue
    reach_h["$sha"]=1
  done < <(git -C "$root" rev-list "$h" 2>/dev/null)
  while IFS= read -r sha; do
    [ -n "$sha" ] || continue
    sel["$sha"]=1
  done < <(git -C "$root" rev-list "$h" --not "$frozen" 2>/dev/null)
  for entry in "${DELIVERY_SUPPLIES[@]}"; do
    IFS='|' read -r merge p1 p2 other version owner <<< "$entry"
    # Поставка вне предков H не закрывает ничего в окне предмета.
    [ -n "${reach_h[$merge]:-}" ] || continue
    if [ "$other" = "$n" ]; then
      # Поставка другой версии N/v не закрывает N/v.
      [ "$version" = "$v" ] || continue
      while IFS= read -r sha; do
        [ -n "$sha" ] || continue
        unset "sel[$sha]"
      done < <(git -C "$root" rev-list "$merge" 2>/dev/null)
    else
      while IFS= read -r sha; do
        [ -n "$sha" ] || continue
        unset "sel[$sha]"
      done < <(git -C "$root" rev-list "$p2" --not "$p1" 2>/dev/null)
      unset "sel[$merge]"
    fi
  done
  if [ "${#sel[@]}" -eq 0 ]; then return 0; fi
  printf '%s\n' "${!sel[@]}" | LC_ALL=C sort | while IFS= read -r sha; do
    printf '%s\0' "$sha"
  done
  return 0
}

# delivery_commit_ok <корень> <коммит> → 0, если коммит разрешим как коммит.
# Результат кэшируется на ПРОЦЕСС: коммит проверяется ОДИН раз, а не по разу на
# каждую пару (коммит, путь) — иначе окно платило бы О(коммитов×путей)
# git-вызовов (класс Н-126: барьер судит историю повторными git-subprocess
# вызовами вместо одного батченного прохода).
#
# КЛЮЧ КЕША — КОРЕНЬ|ПОЛНЫЙ C (контракт 236, Б1/Б5): разрешимость коммита
# принадлежит ТОМУ репозиторию, в котором она проверена. Ключ только по C
# переносил бы ЧУЖОЙ результат в пределах одного процесса: успех в корне A
# освобождал бы тот же C в корне B (где такого объекта нет) — точечная проверка
# в B не была бы вовсе проведена; отказ в корне B, наоборот, отвергал бы
# разрешимый объект корня A. Образец ключа — DELIVERY_SUPPLIES_KEY="$root|$main".
# Граница ключа однозначна: полный C — фиксированная грамматика (40 hex).
delivery_commit_ok() {
  local root="$1" c="$2"
  local key="$root|$c"
  if [ -n "${DELIVERY_COMMIT_OK[$key]+x}" ]; then
    [ "${DELIVERY_COMMIT_OK[$key]}" = "1" ]; return $?
  fi
  if git -C "$root" rev-parse --verify --quiet "${c}^{commit}" >/dev/null 2>&1; then
    DELIVERY_COMMIT_OK["$key"]=1
    return 0
  fi
  DELIVERY_COMMIT_OK["$key"]=0
  return 1
}

# delivery_commits_resolve <корень> <файл SHA> → 0; ОДИН git-вызов на ВЕСЬ
# список: `git cat-file --batch-check` печатает «<sha> commit <размер>» на
# каждый разрешимый вход и «<sha> missing» на неразрешимый. Смысл — тот же
# батчинг, что и у соседей окна (`git log --no-walk --stdin` и
# `git diff-tree --stdin`): разрешимость коммитов окна проверяется ОДИН раз на
# окно, а не по разу на пару (коммит, путь).
# Семантика совпадает с точечной проверкой `rev-parse --verify "${c}^{commit}"`
# (delivery_commit_ok): неразрешимый объект — «missing», не-коммит — не
# «commit», и оба случая дают «основание не удостоверено» (rc 2), а не
# освобождение.
#
# КЛЮЧ ЗАПИСИ — ТОТ ЖЕ, что у читателя и точечного писателя: КОРЕНЬ|ПОЛНЫЙ C
# (контракт 236, Б1/Б5). Разрешимость, добытая батчем в одном корне, НЕ
# обслуживает другой корень: иначе подготовленный список (один cat-file на
# весь список) переносил бы чужое основание — и в корне, где коммита нет,
# пара считалась бы привезённой без единой проверки. При этом батч СОХРАНЯЕТСЯ:
# один cat-file на список, и подготовленные значения читаются точечной
# проверкой того же корня БЕЗ повторного git-вызова на каждую пару (Н-126).
delivery_commits_resolve() {
  local root="$1" file="$2" sha rest key
  [ -f "$file" ] || return 0
  [ -s "$file" ] || return 0
  while read -r sha rest; do
    [ -n "$sha" ] || continue
    [[ "$sha" =~ ^[0-9a-f]{40}$ ]] || continue
    key="$root|$sha"
    if [ "${rest%% *}" = "commit" ]; then
      DELIVERY_COMMIT_OK["$key"]=1
    else
      DELIVERY_COMMIT_OK["$key"]=0
    fi
  done < <(git -C "$root" cat-file --batch-check < "$file" 2>/dev/null)
  return 0
}

# delivery_import <корень> <коммит> <путь> <MAIN> → 0 (пара привезена
# полномочной owner-поставкой) | 1 (основания нет) | 2 (основание неизвестно).
# stdout пуст всегда.
delivery_import() {
  local root="$1" c="$2" p="$3" main="$4"
  local entry merge p1 p2 other version owner
  [[ "$c" =~ ^[0-9a-f]{40}$ ]] || { delivery_error "коммит не полный Git SHA: $c"; return 2; }
  [[ "$main" =~ ^[0-9a-f]{40}$ ]] || { delivery_error "MAIN не полный Git SHA: $main"; return 2; }
  delivery_commit_ok "$root" "$c" \
    || { delivery_error "коммит не разрешим: $c"; return 2; }
  delivery_supplies "$root" "$main" owner || return 2
  for entry in "${DELIVERY_OWNER_SUPPLIES[@]}"; do
    IFS='|' read -r merge p1 p2 other version <<< "$entry"
    [ -n "${DELIVERY_OWNER_PATHS[$merge|$p]:-}" ] || continue
    # Привезённый коммит — из Reach(p2) ∖ Reach(p1); набор считается один раз
    # на поставку (иначе каждый вызов судьи платил бы за rev-list).
    if [ -z "${DELIVERY_OWNER_SET[$merge]:-}" ]; then
      DELIVERY_OWNER_SET["$merge"]=1
      while IFS= read -r sha; do
        [ -n "$sha" ] || continue
        DELIVERY_OWNER_COMMITS["$merge|$sha"]=1
      done < <(git -C "$root" rev-list "$p2" --not "$p1" 2>/dev/null)
    fi
    [ -n "${DELIVERY_OWNER_COMMITS[$merge|$c]:-}" ] || continue
    return 0
  done
  return 1
}

# delivery_import_pair <корень> <коммит> <путь> → 0 (пара привезена полномочной
# owner-поставкой) | 1 (основания нет — поставка не привезена) | 2 (основание
# НЕИЗВЕСТНО: remote/объект недоступен; освобождения НЕ даёт). Основание — ЖИВОЙ
# origin/main (кеш на корень), тот же шов, что у окна и устава.
#
# РАЗЛИЧЕНИЕ 1/2 СОХРАНЯЕТСЯ (грамматика Б5): безусловное превращение отказа в
# 1 стирало различие «основания нет» и «основание неизвестно» — на входе с
# недоступным origin дверь обязана отказать ИМЕНОВАННО.
#
# ОСНОВАНИЕ ДОБЫВАЕТСЯ БЕЗ ПОДСТАНОВКИ: `main="$(delivery_main_cached …)"`
# исполнил бы функцию в ПОДОБОЛОЧКЕ, где запись кеша (DELIVERY_MAIN /
# DELIVERY_MAIN_BY_ROOT) теряется, — и тогда основание добывалось бы заново на
# КАЖДУЮ пару (коммит, путь): О(коммитов×путей) git-вызовов на окно (Н-126).
# Тот же класс подстановки уже назван в scripts/check_charter.sh (кеш тел).
delivery_import_pair() {
  local root="$1" c="$2" p="$3"
  delivery_main_cached "$root" >/dev/null || return $?
  delivery_import "$root" "$c" "$p" "$DELIVERY_MAIN"
}

# delivery_import_prepare <корень> <файл SHA> → 0, если основание доступно и
# коммиты списка разрешены; 1 — основания нет (remote недоступен или main не
# опубликован: полномочных поставок нет).
# ВЫЗЫВАТЬ ОДИН РАЗ на окно, ДО горячего цикла по парам (scripts/check_zones.sh):
# основание добывается один раз на процесс, разрешимость коммитов окна — одним
# батченным git-вызовом. Без этого горячий цикл платил бы по одному
# git-вызову на каждую пару (коммит, путь).
delivery_import_prepare() {
  local root="$1" file="$2"
  delivery_main_cached "$root" >/dev/null || return 1
  delivery_commits_resolve "$root" "$file" || return 1
  return 0
}

# delivery_main_cached <корень> → stdout: MAIN; rc 2 — основание недоступно
# (remote ошибся ИЛИ main не опубликован: для импорта оба случая означают, что
# полномочных поставок нет). Один сетевой заход на КОРЕНЬ: MAIN кэшируется
# (и отказ тоже), иначе каждый вызов судьи поднимал бы ls-remote заново.
#
# КЕШ ЖИВЁТ В ТЕКУЩЕМ ШЕЛЛЕ (DELIVERY_MAIN / DELIVERY_MAIN_BY_ROOT /
# DELIVERY_MAIN_RC_BY_ROOT): вызывать БЕЗ подстановки `$( )` — в подоболочке
# запись кеша теряется, и основание добывается заново на каждый вызов
# (см. delivery_import_pair).
#
# КЛЮЧ КЕША — КОРЕНЬ (контракт 236, Б1/Б5): основание MAIN и его отказ
# принадлежат ТОМУ корню, для которого снят живой origin/main. Кеш без ключа
# корня отдавал бы ЧУЖОЕ основание другому корню в одном процессе: пара
# освобождалась бы по поставке чужого main, а отказ «основание неизвестно»
# (rc 2) терял различение с «основания нет» (rc 1). Образец ключа —
# DELIVERY_SUPPLIES_KEY="$root|$main|$mode".
delivery_main_cached() {
  local root="$1" out rc=0
  if [ -n "${DELIVERY_MAIN_RC_BY_ROOT[$root]+x}" ]; then
    DELIVERY_MAIN="${DELIVERY_MAIN_BY_ROOT[$root]}"
    DELIVERY_MAIN_ROOT="$root"
    return "${DELIVERY_MAIN_RC_BY_ROOT[$root]}"
  fi
  # ЧУЖОЕ состояние очищается ДО delivery_main_sha: его short-circuit
  # (DELIVERY_MAIN задан) вернул бы SHA чужого корня — основание, снятое для
  # другого корня, не полномочие для этого.
  if [ -n "${DELIVERY_MAIN_ROOT:-}" ] && [ "$DELIVERY_MAIN_ROOT" != "$root" ]; then
    DELIVERY_MAIN=""
    DELIVERY_MAIN_ROOT=""
  fi
  out="$(delivery_main_sha "$root")" || rc=$?
  if [ "$rc" -ne 0 ]; then
    DELIVERY_MAIN_BY_ROOT["$root"]=""
    DELIVERY_MAIN_RC_BY_ROOT["$root"]=2
    return 2
  fi
  DELIVERY_MAIN="$out"
  DELIVERY_MAIN_ROOT="$root"
  DELIVERY_MAIN_BY_ROOT["$root"]="$out"
  DELIVERY_MAIN_RC_BY_ROOT["$root"]=0
  printf '%s\n' "$out"
}
