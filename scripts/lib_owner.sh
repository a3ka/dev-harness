#!/usr/bin/env bash
# НЕ БАРЬЕР: библиотека, а не гейт. Вердикт кодом возврата выносит тот, кто её подключил;
# сама она определяет функции и ничего не запускает (ни чтения чужого ROOT, ни CLI) —
# единственное исключение — канонизация СВОЕГО собственного пути при подключении
# (ссылки раскрыты): дом установки обязан следовать за физическим файлом библиотеки,
# а не за именем, по которому её подключили.
# scripts/lib_owner.sh — РЕЕСТР РЕШЕНИЙ ВЛАДЕЛЬЦА: единый читатель (контракт 228, Ш-3).
#
# ЗАЧЕМ. Исторические исключения четырёх дверей (check_charter, check_zones,
# check_protected, check_contract_frozen) больше не живут SHA-литералами в коде:
# они лежат ДАННЫМИ в registry/owner-overrides.tsv, а читает их эта библиотека.
# Следующее разовое решение этого класса требует строки данных, а не новой ветви
# case в коде двери. Раньше список жил в коде четырёх дверей сразу — решение
# владельца приходилось переносить вручную в четыре места; теперь переносится
# один раз, в одну строку реестра.
#
# ФОРМАТ (контракт 228, И1). Имя файла — UTF-8, данные — ASCII, без заголовка и
# комментариев. Запись — ровно ШЕСТЬ НЕПУСТЫХ TAB-полей и один завершающий LF:
#
#   <ключ> TAB <sha> TAB <область> TAB <актор> TAB <основание> TAB <срок>
#
# Ключи закрыты (И2): check_charter/grandfather, check_charter/permit,
# check_protected/delete, check_zones/mint, check_zones/process,
# check_zones/skip-version, check_contract_frozen/skip-version. SHA записи —
# ровно 40 строчных hex; «-» допустим только для ключей .../skip-version. Область —
# буквальный относительный путь из [A-Za-z0-9._/-] без пустых/dot/dotdot-компонентов;
# хвост «/*» — префикс каталога, «*» — весь коммит. Актор — «*» либо непустое
# [A-Za-z0-9._-]. Основание — «R-» и четыре цифры. Срок — never либо каноничная
# григорианская дата YYYY-MM-DD (включительно; истёкший срок не применяется).
#
# ПУСТОЙ или ОТСУТСТВУЮЩИЙ файл — исключений нет. ЛЮБАЯ другая ошибка чтения,
# битая строка, неизвестная форма — ОТКАЗ (rc 2) с именем
#
#   OWNER_OVERRIDES_INVALID: registry/owner-overrides.tsv:<строка|argument>: <причина>
#
# и НЕ «исключений нет»: тихий допуск битого источника — ровно тот класс, который
# контракт 228 закрывает (И1, И3). Положительный матч не скрывает позднюю ошибку:
# весь файл проверяется ДО решения, включая хвост после совпавшей записи.
#
# СРАВНЕНИЕ — ЛИТЕРАЛЬНОЕ (И4): ключ, SHA, актор и точный путь сравниваются
# побайтно, регистрозависимо, целиком. Ни префикс SHA, ни подстрока, ни
# нормализация регистра, ни glob из данных. Область-префикс — буквальный префикс
# с границей «/», не шаблон: «fixtures/data/*» не покрывает «fixtures/database/».
#
# КОДЫ ВОЗВРАТА. owner_override_has <ключ> <sha> [путь] [автор]: 0 — разрешение
# есть, 1 — разрешения нет, 2 — невалидный источник или аргумент. Первые два
# аргумента дают точное членство; потребитель решения ОБЯЗАН передавать
# scope-контекст (путь) и требуемого автора — без автора решение по конкретному
# актору не применяется. SHA АРГУМЕНТА — идентификатор объекта git: 40 hex
# (sha1) либо 64 hex (sha256); запись реестра — ровно 40 hex (И2), поэтому
# 64-hex запрос не совпадает НИ С ОДНОЙ записью и даёт «разрешения нет» (rc 1) —
# ровно то, что давал прежний список исключений (И7). owner_override_validate:
# 0 — источник годен (в том числе пуст или отсутствует), 2 — невалиден
# (диагностика на stderr).
#
# БИБЛИОТЕЧНЫЙ ИМПОРТ (И3) определяет функции и НИЧЕГО не запускает: ни чтения
# чужого ROOT, ни запуска CLI. Суд читает источник сам, когда позвал функцию.
#
# СОСТОЯНИЕ ПРОЦЕССА: разобранный реестр живёт в памяти процесса (строки в
# массивах ниже) — внутри двери обращений тысячи, а перечитывать файл на каждом
# было бы прежней дороговизной в новой оболочке. Кэш привязан к ROOT: сменился
# корень — перечитываем.

# ── состояние процесса ────────────────────────────────────────────────────────
__OWNER_PARSED=0
__OWNER_ROOT=""
__OWNER_STATE=0
__OWNER_ERR=""
__OWNER_KEYS=()
__OWNER_SHAS=()
__OWNER_SCOPES=()
__OWNER_ACTORS=()
__OWNER_UNTILS=()
declare -A __OWNER_SEEN=()
# ── состояние ПРОЕКТНОГО источника (контракт 177) ─────────────────────────────
# __OWNER_STATION_ROOT — дом установки, чей реестр подключён ВТОРЫМ источником
# (пусто — подключения нет, прежний локальный режим); __OWNER_PROJECT_ID —
# repoId текущего проекта (JSON-идентификатор, буквальное сравнение);
# __OWNER_SOURCES[i] — корень источника i-й строки (локальный или станционный);
# __OWNER_REPO_MATCH[sha] — память привязки: 0 — repoId неизменяемого профиля
# санкционированного SHA совпал с repoId проекта, 1 — не совпал (или профиля нет).
__OWNER_STATION_ROOT=""
__OWNER_PROJECT_ID=""
__OWNER_SOURCES=()
declare -A __OWNER_REPO_MATCH=()
# Индекс строк по паре (ключ, SHA): решение ищется за O(1), а не перебором всех
# строк на каждый запрос (в дверях запросов десятки тысяч на прогон — перебор
# делал дверь кратно медленнее прежней, в коде стоявшей «case»-списком).
declare -A __OWNER_INDEX=()

# Диагностика невалидного источника — ИМЯ, а не текст: адрес ошибки (файл,
# строка) должен называть место, иначе отказ нельзя ни найти, ни переиграть.
__owner_diag() {  # <строка|argument> <причина>
  __OWNER_STATE=2
  __OWNER_ERR="OWNER_OVERRIDES_INVALID: registry/owner-overrides.tsv:$1: $2"
  printf '%s\n' "$__OWNER_ERR" >&2
}

# Диагностика ОТВЕРГНУТОГО АРГУМЕНТА — тот же вид строки, но источник при этом
# НЕ тронут: отвергнутый аргумент не делает реестр негодным, и разобранный файл
# (кэш по ROOT) остаётся годным для следующего запроса. Поэтому здесь НЕТ
# __OWNER_STATE=2: иначе один отвергнутый запрос обнулил бы годность источника
# для всех следующих (ложный отказ по всему разбору).
__owner_arg_diag() {  # <причина>
  __OWNER_ERR="OWNER_OVERRIDES_INVALID: registry/owner-overrides.tsv:argument: $1"
  printf '%s\n' "$__OWNER_ERR" >&2
}

# Строка реестра в индексе по паре (ключ, SHA): один SHA может нести несколько
# путей, поэтому по паре может быть несколько строк — номера идут списком.
__owner_index_add() {  # <ключ> <sha> <номер строки>
  local ix="$1"$'\t'"$2"
  if [ -n "${__OWNER_INDEX[$ix]+set}" ]; then
    __OWNER_INDEX[$ix]="${__OWNER_INDEX[$ix]} $3"
  else
    __OWNER_INDEX[$ix]="$3"
  fi
}

# ── проектный источник решений владельца (контракт 177) ───────────────────────
# СТАНЦИЯ — это установка, в которой лежит ИСПОЛНЯЕМАЯ библиотека: её собственный
# реестр registry/owner-overrides.tsv. Дом установки определяется САМОЙ библиотекой
# (путём к scripts/lib_owner.sh), а не cwd, не переменными окружения, не origin и не
# workflowPaths проекта: клон проекта в другом месте сохраняет то же решение, а
# чужой проект не наследует чужое разрешение.
# Подключение источника — ТОЛЬКО по явному вызову двери (owner_override_project_init):
# импорт библиотеки остаётся инертным, а проектный fallback получают только
# check_zones/process и check_zones/mint (инвариант 3).
#
# ПУТЬ К САМОЙ БИБЛИОТЕКЕ фиксируется ОДИН РАЗ — в момент подключения, и сразу
# ФИЗИЧЕСКИ (ссылки раскрыты). Имя, по которому библиотеку подключили, может быть
# относительным: вычислять его позже, из уже сменившегося cwd, — значило бы
# разрешить относительное имя в чужом каталоге. Имя может быть и ссылкой: дом
# установки — каталог ФИЗИЧЕСКОГО файла библиотеки, а не каталог ссылки. Ни cwd,
# ни окружение вызывающего в этот путь не входят.
__OWNER_LIBRARY_SOURCE="$(readlink -f -- "${BASH_SOURCE[0]}" 2>/dev/null || true)"

# ВКЛЮЧЕНИЕ ПРОЕКТНОГО ИСТОЧНИКА (инвариант 1): вызов без аргументов, после задания
# ROOT. Прежний локальный режим сохраняется, когда судимый корень и есть дом
# установки, либо профиля проекта нет.
owner_override_project_init() {  # 0 — источник подключён либо локальный режим; 2 — профиль проекта недоступен
  local install root_real
  __OWNER_STATION_ROOT=""
  __OWNER_PROJECT_ID=""
  __OWNER_PARSED=0
  __OWNER_REPO_MATCH=()
  [ -n "${ROOT:-}" ] || return 0
  # Дом установки — каталог ФИЗИЧЕСКОГО файла библиотеки; путь к ней зафиксирован
  # при подключении, поэтому init не зависит от того, откуда его вызвали.
  [ -n "$__OWNER_LIBRARY_SOURCE" ] || return 0
  install="$(cd "$(dirname "$__OWNER_LIBRARY_SOURCE")/.." 2>/dev/null && pwd -P)" || install=""
  [ -n "$install" ] || return 0
  root_real="$(cd "$ROOT" 2>/dev/null && pwd -P)" || root_real="$ROOT"
  # Судимый корень и есть дом установки: реестр один и тот же, второй источник не
  # нужен (иначе один и тот же файл прочитывался бы дважды).
  [ "$root_real" != "$install" ] || return 0
  # Профиля проекта нет — прежний локальный режим (инвариант 1).
  [ -f "$ROOT/harness.project.json" ] || return 0
  # repoId проекта — строка JSON-идентификатора: код jq БЕЗ -r, поэтому
  # «Complior-agent» и «Complior-agent\n» — РАЗНЫЕ значения (сравнение буквальное).
  __OWNER_PROJECT_ID="$(jq -ec '.repoId | select(type == "string" and length > 0)' "$ROOT/harness.project.json" 2>/dev/null)" || __OWNER_PROJECT_ID=""
  if [ -z "$__OWNER_PROJECT_ID" ]; then
    __owner_arg_diag "repoId проекта недоступен"
    return 2
  fi
  __OWNER_STATION_ROOT="$install"
  return 0
}

# ПРИВЯЗКА СТАНЦИОННОЙ ЗАПИСИ К ПРОЕКТУ (инвариант 3): запись применяется, только
# если repoId текущего проекта буквально равен repoId НЕИЗМЕНЯЕМОГО профиля
# санкционированного SHA (git show <полный SHA>:harness.project.json). Профиля нет,
# он не читается или repoId в нём не строка — запись НЕ применяется. Проверка
# кешируется в памяти по SHA: повторный запрос не читает файл и не зовёт Git/jq
# заново (инвариант 5).
__owner_project_match() {  # <sha> → 0 — repoId совпал; 1 — не совпал
  local sha="$1" historical
  if [ -z "${__OWNER_REPO_MATCH[$sha]+set}" ]; then
    historical="$(git -C "$ROOT" show "$sha:harness.project.json" 2>/dev/null | jq -ec '.repoId | select(type == "string" and length > 0)' 2>/dev/null)" || historical=""
    if [ -n "$historical" ] && [ "$historical" = "$__OWNER_PROJECT_ID" ]; then
      __OWNER_REPO_MATCH[$sha]=0
    else
      __OWNER_REPO_MATCH[$sha]=1
    fi
  fi
  return "${__OWNER_REPO_MATCH[$sha]}"
}

# ── грамматика полей (И2) ─────────────────────────────────────────────────────
# Ключ — закрытый список: новый ключ без нового контракта не появляется.
__owner_key_ok() {  # <ключ>
  case "$1" in
    check_charter/grandfather|check_charter/permit|check_protected/delete|\
    check_zones/mint|check_zones/process|check_zones/skip-version|\
    check_contract_frozen/skip-version) return 0 ;;
    *) return 1 ;;
  esac
}

# SHA ЗАПИСИ РЕЕСТРА — ровно 40 строчных hex (И2). Короткий, прописной и
# дополненный НЕ нормализуются: префикс SHA не равен SHA.
__owner_record_sha_ok() {  # <sha> <ключ>
  local sha="$1" key="$2"
  if [ "$sha" = "-" ]; then
    case "$key" in
    */skip-version) return 0 ;;
    *) return 1 ;;
    esac
  fi
  [ "${#sha}" -eq 40 ] || return 1
  case "$sha" in
  *[!0-9a-f]*) return 1 ;;
  esac
  return 0
}

# SHA АРГУМЕНТА ЗАПРОСА — идентификатор объекта git: 40 hex (sha1) либо 64 hex
# (репозиторий с --object-format=sha256). Ни то, ни другое не нормализуется и не
# усекается. Записи реестра — ровно 40 hex (И2), поэтому 64-hex запрос НЕ МОЖЕТ
# совпасть ни с одной записью: ответ «разрешения нет» (rc 1) — ровно тот, что
# давал прежний список исключений (в sha256-репозитории он не совпадал с
# 64-hex идентификатором НИКОГДА). Иначе прежнее решение изменилось бы на
# отказ (И7: на валидном источнике прежние решения сохраняются; контракт 113,
# клетка Д/d12_sha256[законно] ждёт того же вердикта в sha256-репозитории).
__owner_query_sha_ok() {  # <sha> <ключ>
  local sha="$1" key="$2"
  if [ "$sha" = "-" ]; then
    case "$key" in
    */skip-version) return 0 ;;
    *) return 1 ;;
    esac
  fi
  case "${#sha}" in
  40|64) ;;
  *) return 1 ;;
  esac
  case "$sha" in
  *[!0-9a-f]*) return 1 ;;
  esac
  return 0
}

# Область — буквальный относительный путь. «*» — весь коммит; хвост «/*» —
# префикс каталога (граница «/» проверяется при СРАВНЕНИИ, не здесь).
__owner_scope_ok() {  # <область>
  local v="$1" base comp rest
  [ "$v" = "*" ] && return 0
  case "$v" in
    *'*')
      # «*» допустим только хвостом «/*» — иначе это не префикс каталога.
      case "$v" in *'/*') ;; *) return 1 ;; esac
      base="${v%/*}"
      ;;
    *) base="$v" ;;
  esac
  case "$base" in
    *[!A-Za-z0-9._/-]*) return 1 ;;
  esac
  case "$base" in
    /*) return 1 ;;
  esac
  # Компоненты: ни пустых, ни «.», ни «..».
  rest="$base"
  while :; do
    comp="${rest%%/*}"
    case "$comp" in
      ''|.|..) return 1 ;;
    esac
    case "$rest" in
      */*) rest="${rest#*/}" ;;
      *) break ;;
    esac
    [ -n "$rest" ] || return 1
  done
  return 0
}

# Актор — «*» (любой) либо непустое [A-Za-z0-9._-]. Сравнение актора с автором
# — ЛИТЕРАЛЬНОЕ, побайтное, регистрозависимое, целиком (И3, И4).
__owner_actor_ok() {  # <актор>
  local a="$1"
  [ -n "$a" ] || return 1
  [ "$a" = "*" ] && return 0
  case "$a" in
    *[!A-Za-z0-9._-]*) return 1 ;;
  esac
  return 0
}

# Основание — «R-» и четыре цифры (ссылка на решение владельца).
__owner_reason_ok() {  # <основание>
  case "$1" in
    R-[0-9][0-9][0-9][0-9]) return 0 ;;
    *) return 1 ;;
  esac
}

# Срок — never либо каноничная григорианская дата. «2026-02-30» — не дата:
# дата проверяется календарём, а не только формой.
__owner_until_ok() {  # <срок>
  local u="$1" canon
  [ "$u" = "never" ] && return 0
  case "$u" in
    [0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]) ;;
    *) return 1 ;;
  esac
  canon="$(date -d "$u" +%F 2>/dev/null)" || return 1
  [ "$canon" = "$u" ] || return 1
  return 0
}

# ── разбор реестра ────────────────────────────────────────────────────────────
# NUL не является байтом поля (И1) и недопустим в строке: байты NUL заранее
# заменяются на SOH, который в данных реестра не встречается, — иначе `read`
# молча выбросил бы их, и битая строка прошла бы как годная.
__owner_parse() {  # 0 — источник годен (пуст/отсутствует — исключений нет); 2 — отказ
  local root="${ROOT:-}" file line lineno=0 f1 f2 f3 f4 f5 f6 rest tabs ident source
  # Кеш разбора привязан к ОБОИМ корням: сменился судимый корень или дом установки —
  # перечитываем (инвариант 5).
  local cache_key="$root|$__OWNER_STATION_ROOT"
  if [ "$__OWNER_PARSED" -eq 1 ] && [ "$__OWNER_ROOT" = "$cache_key" ]; then
    return "$__OWNER_STATE"
  fi
  __OWNER_PARSED=1
  __OWNER_ROOT="$cache_key"
  __OWNER_STATE=0
  __OWNER_ERR=""
  __OWNER_SOURCES=()
  __OWNER_KEYS=()
  __OWNER_SHAS=()
  __OWNER_SCOPES=()
  __OWNER_ACTORS=()
  __OWNER_UNTILS=()
  __OWNER_SEEN=()
  __OWNER_INDEX=()
  if [ -z "$root" ]; then
    __owner_diag argument "корень судимого репозитория не задан"
    return 2
  fi
  # ИСТОЧНИКИ: реестр судимого проекта и — если подключён — реестр установки.
  # Грамматика у них одна и та же, и оба проверяются ЦЕЛИКОМ ДО ответа: совпадение
  # в одном не скрывает битый хвост другого.
  local sources=("$root")
  [ -z "$__OWNER_STATION_ROOT" ] || sources+=("$__OWNER_STATION_ROOT")
  for source in "${sources[@]}"; do
    lineno=0
    # Дубликат ВНУТРИ одного файла — ошибка (файл неоднозначен); одинаковая запись
    # в РАЗНЫХ файлах — не ошибка (у каждого источника своя грамматика целиком).
    __OWNER_SEEN=()
    file="$source/registry/owner-overrides.tsv"
    # Отсутствующий файл — исключений нет; битый symlink, каталог и нечитаемый
    # файл — ОТКАЗ, а не пустой реестр.
    if [ ! -e "$file" ] && [ ! -L "$file" ]; then
      continue
    fi
    if [ -d "$file" ] || [ ! -r "$file" ]; then
      __owner_diag 0 "источник нечитаем"
      return 2
    fi
    command -v tr >/dev/null 2>&1 || { __owner_diag 0 "нет tr в доверенном PATH"; return 2; }
    local LC_ALL=C
    while IFS= read -r line; do
      lineno=$((lineno + 1))
      case "$line" in
        *$'\001'*)
          __owner_diag "$lineno" "недопустимый байт (NUL) в строке"
          return 2
          ;;
      esac
      # Ровно шесть полей — ровно пять разделителей. Разбор ПО ПОЛЯМ, а не
      # разделителем из IFS: TAB — пробельный разделитель, и пустое поле при
      # таком разборе схлопывается (а пустое поле не годно).
      tabs="${line//[^$'\t']/}"
      if [ "${#tabs}" -ne 5 ]; then
        __owner_diag "$lineno" "нужно ровно шесть TAB-полей"
        return 2
      fi
      f1="${line%%$'\t'*}"; rest="${line#*$'\t'}"
      f2="${rest%%$'\t'*}"; rest="${rest#*$'\t'}"
      f3="${rest%%$'\t'*}"; rest="${rest#*$'\t'}"
      f4="${rest%%$'\t'*}"; rest="${rest#*$'\t'}"
      f5="${rest%%$'\t'*}"; rest="${rest#*$'\t'}"
      f6="$rest"
      __owner_key_ok "$f1"   || { __owner_diag "$lineno" "неизвестный ключ"; return 2; }
      __owner_record_sha_ok "$f2" "$f1" || { __owner_diag "$lineno" "неверный SHA"; return 2; }
      __owner_scope_ok "$f3" || { __owner_diag "$lineno" "неверная область"; return 2; }
      __owner_actor_ok "$f4" || { __owner_diag "$lineno" "неверный актор"; return 2; }
      __owner_reason_ok "$f5" || { __owner_diag "$lineno" "неверное основание"; return 2; }
      __owner_until_ok "$f6"  || { __owner_diag "$lineno" "неверный срок"; return 2; }
      # Дубликат первых четырёх полей — тот же ключ, тот же SHA, та же область и
      # тот же актор: повтор не добавляет полномочия, но делает файл неоднозначным.
      ident="$f1"$'\t'"$f2"$'\t'"$f3"$'\t'"$f4"
      if [ -n "${__OWNER_SEEN[$ident]+set}" ]; then
        __owner_diag "$lineno" "дубликат записи"
        return 2
      fi
      __OWNER_SEEN["$ident"]=1
      __owner_index_add "$f1" "$f2" "${#__OWNER_KEYS[@]}"
      __OWNER_SOURCES+=("$source")
      __OWNER_KEYS+=("$f1")
      __OWNER_SHAS+=("$f2")
      __OWNER_SCOPES+=("$f3")
      __OWNER_ACTORS+=("$f4")
      __OWNER_UNTILS+=("$f6")
      line=""
    done < <(tr '\000' '\001' < "$file")
    # Последняя строка без завершающего LF — битая запись (И1: запись кончается LF).
    if [ -n "$line" ]; then
      __owner_diag "$((lineno + 1))" "нет завершающего LF"
      return 2
    fi
  done
  return 0
}

# ── публичный API ─────────────────────────────────────────────────────────────
owner_override_validate() {  # 0 — источник годен; 2 — невалиден (диагностика на stderr)
  __owner_parse || return 2
  return 0
}

owner_override_has() {  # <ключ> <sha> [путь] [автор] → 0 есть / 1 нет / 2 отказ
  local key="${1-}" sha="${2-}"
  local nctx=0 path="-" author="*" i today scope actor
  if [ "$#" -gt 4 ]; then
    __owner_arg_diag "лишний аргумент"
    return 2
  fi
  nctx=$(( $# - 2 ))
  if [ "$nctx" -ge 1 ]; then path="$3"; fi
  if [ "$nctx" -ge 2 ]; then author="$4"; fi
  if [ "$key" = "--validate" ]; then
    __owner_parse || return 2
    return 0
  fi
  __owner_key_ok "$key"   || { __owner_arg_diag "неизвестный ключ"; return 2; }
  __owner_query_sha_ok "$sha" "$key" || { __owner_arg_diag "неверный SHA"; return 2; }
  __owner_parse || return 2
  local ix="$key"$'\t'"$sha"
  local cands="${__OWNER_INDEX[$ix]-}"
  [ -n "$cands" ] || return 1
  for i in $cands; do
    [ "${__OWNER_KEYS[$i]}" = "$key" ] || continue
    [ "${__OWNER_SHAS[$i]}" = "$sha" ] || continue
    # Истёкший срок не применяется; «never» — всегда. Срок ВКЛЮЧИТЕЛЕН: в день
    # срока решение ещё действует (истекает — на следующий день).
    if [ "${__OWNER_UNTILS[$i]}" != "never" ]; then
      local LC_ALL=C
      printf -v today '%(%F)T' -1
      if [ "$today" \> "${__OWNER_UNTILS[$i]}" ]; then
        continue
      fi
    fi
    if [ "$nctx" -gt 0 ]; then
      scope="${__OWNER_SCOPES[$i]}"
      if [ "$scope" != "*" ] && [ "$scope" != "$path" ]; then
        case "$scope" in
          *'/*')
            # Префикс каталога — буквальный префикс с границей «/».
            case "$path" in
              "${scope%/\*}"/*) ;;
              *) continue ;;
            esac
            ;;
          *) continue ;;
        esac
      fi
      actor="${__OWNER_ACTORS[$i]}"
      # Актор сравнивается целиком и побайтно: «*» — любой, иначе — ровно этот.
      if [ "$actor" != "*" ] && [ "$actor" != "$author" ]; then
        continue
      fi
    fi
    # ПРОЕКТНАЯ ПРИВЯЗКА СТАНЦИОННОЙ ЗАПИСИ (контракт 177, инвариант 3): запись из
    # реестра установки разрешает только check_zones/process и check_zones/mint и
    # только при буквальном совпадении repoId текущего проекта с repoId
    # неизменяемого профиля санкционированного SHA. Станционные skip-version,
    # charter и protected в проекты не импортируются; локальные записи прежних
    # ключей/SHA/путей/актора/срока судятся без нормализации и расширения.
    if [ -n "$__OWNER_STATION_ROOT" ] && [ "${__OWNER_SOURCES[$i]}" = "$__OWNER_STATION_ROOT" ]; then
      case "$key" in
        check_zones/process|check_zones/mint) ;;
        *) continue ;;
      esac
      __owner_project_match "$sha" || continue
    fi
    return 0
  done
  return 1
}
