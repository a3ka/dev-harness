#!/usr/bin/env bash
# scripts/make_task.sh - СБОРЩИК КОНТЕКСТА (контракт 095, путь Г шаг 4).
# ОДИН субъект на два режима: --kind task (задачный пак по контракту) и
# --kind brief (orch_brief, только оркестратору). Потребляет ПРОФИЛЬ через
# scripts/profile_resolver.sh (Решение 1). ГРАММАТИКА CLI/отказов/секций
# закреплена честной моделью fixtures/context_pack_095/model/dover.sh.
# КОНТРАКТ 103 (Решение 1): три чтения harness-layout (черновик, заморозка,
# бриф) берут каталоги контрактов/реестра из эффективного workflowPaths профиля
# (MERGED profile_resolver) с гардом И-5 против побега пути за корень репо.
# КОНТРАКТ 161a: профиль/контекст/контракты — своего git-проекта (слой станции
# или чужой проект → отказ LAYER_FOREIGN); манифест пака пишется во ВНЕШНЕЕ
# state проекта (вне чекаута и его .git) — его читает spawn_agent до создания
# worktree; пропущенная строка contextPack.rows (в том числе optional) —
# именованный отказ PROFILE_PATH_MISSING, а не молчаливое усечение карты.
# ОТКАЗЫ внешнего state (поимённо, rc 1, до записи и без stdout пака):
#   * TMPDIR_UNAVAILABLE — база внешнего state непригодна (не разрешается или
#     не создаётся); имя отказа — устоявшийся класс, сама база с 234 постоянная
#     (scripts/lib_agent_state.sh), TMPDIR — только скратч;
#   * TMPDIR_INSIDE_MAIN — база state или ИТОГОВЫЙ каталог манифеста (с учётом
#     компонента dev-harness-project-state, каталога ключа и context) лежит
#     внутри checkout'а проекта или его общего .git;
#   * STATE_PATH_UNRESOLVABLE — каталог манифеста неразреним (битая ссылка);
#   * HASH_TOOL_UNUSABLE — инструмент sha256 непригоден.
# КОНТРАКТ 170: бриф компонента архитектуры в паке задания. Флаг
# --arch-component <id[,id...]> — список компонентов архитектуры проекта; для
# каждого ID вызывается ПРОЕКТНАЯ команда `npm --prefix <R>/architecture run
# brief -- --compact [--with-rules] --component <id>` (--with-rules — роли
# architect/critic/arbiter), её stdout ложится в пак отдельной секцией, в
# порядке входных ID. Применимость — каталог <R>/architecture/ и кодовый
# предмет («КЛАСС ЗАДАЧИ: кодовый» в выбранном контракте): без флага такой
# предмет отказывает ARCH_COMPONENT_NET, с флагом вне architecture/ —
# ARCHITECTURE_NET, неконформный список — ARCH_COMPONENT_ID, отказ npm —
# ARCH_BRIEF_OTKAZ. Без architecture/ и без флага прежняя выдача сохранена.
# КОНТРАКТ 187а: в проекте с закреплённой моделью (включённая политика hooks.archBrief И
# architecture.lock.json) ИСТОЧНИК брифа — закреплённый коммит модели (exact
# SHA пина), а локальная architecture/ после 167 источником не является и её
# отсутствие бриф не отменяет; КОДОВЫЙ ГЕЙТ (строка «АРХИТЕКТУРА:», зоны) —
# отдельный признак, класс предмета (архитектурный класс читается грамматикой
# arch187_code_subject, общей для всех дверей).
# КОНТРАКТ 187 v3 (шов 170): (1) ГРАММАТИКА PIN — значение `.commit` в
# architecture.lock.json обязано быть ПОЛНЫМ 40-hex SHA в канонической форме
# git (строчные [0-9a-f]{40}); символьный pin (HEAD, имя ветки) и сокращённый
# (12 hex) НЕ принимаются (разрешимость git не заменяет грамматику), отказ
# ARCH_PIN с диагностикой «закреплённый pin не полный 40-hex SHA: <pin>»,
# пустой stdout, бриф не зовётся; неразрешимый полный SHA — ARCH_PIN «коммит
# <pin> не разрешается в клоне модели». Pin судится ПОСЛЕ строки
# «АРХИТЕКТУРА:» и ДО зон, ДО вопроса о флаге: безфлаговый вызов с
# неконформным pin отказывает ARCH_PIN, не ARCH_COMPONENT_NET.
# (2) ПРИМЕНИМОСТЬ требования --arch-component — кодовый предмет, при локальном
# каталоге architecture/ (старое требование frozen 170/1, любой проект) ЛИБО
# при применимом lock (режим 187а), в том числе БЕЗ локальной копии
# architecture/: без флага — отказ ARCH_COMPONENT_NET (rc 1, пустой stdout,
# пак не выдаётся), а не успешный пак без брифа.
# НЕ БАРЬЕР: субъект контракта 095 — зелёный контроль и стаб-детект собственной именованной батареи fixtures/context_pack_095/ (раннер fixtures/_krasnye_095.sh, стаб-пак battery_stubs.sh, 18 мутаций), не case_*.sh-глобом (прецедент drill_exit_marker.sh/drill_path_guard.sh, заморозка 025 И-7). Выходы: 0 — пак построен (stdout), 1 — именованный отказ «ОТКАЗ: ...», 2 — NOT_IMPLEMENTED.
#
# 095-дельта 1113 (И-20 + И-17/И-18/И-19) — что здесь живого:
# * РОЛЬ: физическая (implementer-glm) и логическая, семейная (implementer) —
#   разные сущности. Алфавит роли закрыт: базовые семь ∪ implementer-glm.
#   Свидетельство модели — строка трассы ФИЗИЧЕСКОЙ роли (семейная строка её
#   не заменяет); контекстная видимость (rows карты, скилы 13.4, ADR-метки,
#   исполнительская стадия до заморозки) — СЕМЕЙНАЯ. До заморозки черновик
#   собирают architect/critic/arbiter; остальные — «контракт не заморожен».
# * ОБЗОР РАБОТЫ (--kind brief): предмет контракта — цепочка носителей
#   (§Предмет → §Обещание и граница → inline «Предмет:» → H1, ≤480 символов,
#   метка «черновик: »); статус предмета — общий lib_plan 084 (plan_status),
#   вне плана — счётной строкой; закрытое/вне-планное считаются явной строкой
#   «WORK: опущено: …», а хвост за капом вклейки — строкой остатка. Кап вклейки
#   — эффективный (профиль `pack.maxBytes`, умолчание 40000); размер меряется
#   тем же сериализатором pack_body.
# * ФРАГМЕНТЫ КАРТЫ: доставляются ВСЕ rows без нормализации повторов (базовая
#   семантика 136/161); бриф несёт все rows без фильтра ролей (136 НАБЛ-П17).
# * ОТКАЗ «источник недоступен: <путь> (PROFILE_PATH_MISSING)» — обязательный
#   источник отказывает всегда (фраза 095 «источник недоступен: <путь>»
#   дословно, имя 161a дописано); optional отказывает во входе 161a (проектный
#   worktree) и пропускается в legacy-flow (main checkout).
set -uo pipefail
TAB="$(printf '\t')"
die() { printf 'ОТКАЗ: %s\n' "$*" >&2; exit 1; }
ni()  { printf 'NOT_IMPLEMENTED: %s\n' "$*" >&2; exit 2; }

# Идентичность проекта выводится из общего .git САМОГО целевого корня, поэтому
# переменные GIT_* из окружения не должны подменять это обнаружение:
# GIT_DIR/GIT_COMMON_DIR уводят git в чужой репозиторий (иначе ключ внешнего
# state считался бы по чужому пути). Прецедент — spawn_agent.sh.
unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE GIT_OBJECT_DIRECTORY \
      GIT_ALTERNATE_OBJECT_DIRECTORIES GIT_TEMPLATE_DIR GIT_CEILING_DIRECTORIES \
      GIT_COMMON_DIR \
      GIT_LITERAL_PATHSPECS GIT_GLOB_PATHSPECS GIT_NOGLOB_PATHSPECS GIT_ICASE_PATHSPECS
command -v git >/dev/null 2>&1 || ni "нет git"
command -v jq >/dev/null 2>&1 || ni "нет jq"
command -v awk >/dev/null 2>&1 || ni "нет awk"

# ── ДОВЕРЕННЫЙ GIT (идентичность внешнего state) ───────────────────────────
# Ключ внешнего state — общий .git проекта, и его значение приходит из
# `git rev-parse --git-common-dir`. Брать этот ответ у git из PATH вызывающей
# стороны нельзя: подмена git, подменяющая ровно этот вызов, склеивает ключ
# двух РАЗНЫХ проектов — второй spawn принимает чужой манифест и создаёт ветку
# и worktree чужого проекта (адверсарий 161 r3: GIT_PATH_COLLISION). Поэтому
# ВСЕ вызовы git в этом скрипте идут исполняемым файлом из закрытого списка
# доверенных системных каталогов — то же правило, что у sha256sum ниже
# (/usr/bin → /bin → /usr/local/bin; значение берётся из доверенного
# инструмента, а не из PATH вызывающей стороны). Доверенного git нет —
# именованный отказ NOT_IMPLEMENTED ДО любой записи.
#
# Аудит прочих утилит в вычислении ключа и базы state: ключ = sha256(общий
# .git), база = каноническая постоянная база (scripts/lib_agent_state.sh). Из
# PATH в этой цепочке шли только git и
# sha256sum; pwd/cd/printf/case — встроенники bash. python3/awk/sed/grep/
# readlink/mktemp в вычислении ключа и базы НЕ участвуют (jq — профиль, его
# PATH-разрешение закреплено клеткой 136 «jq нет»), поэтому правило
# доверенных каталогов к ним не применяется. Канонизация ИТОГОВОГО пути
# манифеста (_state_path_canonical) — тоже только встроенники bash.
GIT_BIN=""
for _git_dir in /usr/bin /bin /usr/local/bin; do
  if [ -f "$_git_dir/git" ] && [ -x "$_git_dir/git" ]; then
    GIT_BIN="$_git_dir/git"
    break
  fi
done
[ -n "$GIT_BIN" ] || ni "нет git в доверенных системных каталогах"

# ── ДОВЕРЕННЫЙ SHA-256 ─────────────────────────────────────────────────────
# Идентичность внешнего state нельзя строить на результате `sha256sum`, найденной
# в PATH вызывающей стороны: подмена с корректным 64-hex склеила бы два разных
# проекта (адверсарий 161 r2). Поэтому вывод инструмента из PATH проверяется
# ТОЛЬКО на rc и форме (сбойный/нестандартный инструмент — отказ), а значение
# ключа берётся из системного инструмента закрытого списка каталогов.
# Сбой инструмента отказывает ДО записи пакета и манифеста.
HASH_CALLER_SHA256SUM=""
HASH_TRUSTED_SHA256SUM=""
HASH_TOOL_ERROR=""
HASH_OUT=""
for _hash_dir in /usr/bin /bin /usr/local/bin; do
  if [ -x "$_hash_dir/sha256sum" ]; then
    HASH_TRUSTED_SHA256SUM="$_hash_dir/sha256sum"
    break
  fi
done
[ -n "$HASH_TRUSTED_SHA256SUM" ] || ni "нет sha256sum в доверенных системных каталогах"
HASH_CALLER_SHA256SUM="$(type -P sha256sum 2>/dev/null || true)"
[ -n "$HASH_CALLER_SHA256SUM" ] && [ -x "$HASH_CALLER_SHA256SUM" ] || ni "нет sha256sum"
_hash_digest_is_stdout() { [[ "$1" =~ ^[0-9a-f]{64}[[:blank:]]+-$ ]]; }
_hash_sha256_text() {  # <строка> → HASH_OUT; сбой → HASH_TOOL_ERROR
  local input="$1" caller_out trusted_out
  HASH_TOOL_ERROR=""; HASH_OUT=""
  if ! caller_out="$(printf '%s' "$input" | "$HASH_CALLER_SHA256SUM" 2>/dev/null)"; then
    HASH_TOOL_ERROR="sha256sum из PATH завершился с ошибкой"; return 1
  fi
  _hash_digest_is_stdout "$caller_out" || {
    HASH_TOOL_ERROR="нестандартный вывод sha256sum из PATH"; return 1; }
  if ! trusted_out="$(printf '%s' "$input" | "$HASH_TRUSTED_SHA256SUM" 2>/dev/null)"; then
    HASH_TOOL_ERROR="доверенный sha256sum завершился с ошибкой"; return 1
  fi
  _hash_digest_is_stdout "$trusted_out" || {
    HASH_TOOL_ERROR="нестандартный вывод доверенного sha256sum"; return 1; }
  HASH_OUT="${trusted_out%% *}"
}
_hash_sha256_file() {  # <файл> → HASH_OUT; сбой → HASH_TOOL_ERROR
  local path="$1" caller_out trusted_out
  HASH_TOOL_ERROR=""; HASH_OUT=""
  if ! caller_out="$("$HASH_CALLER_SHA256SUM" < "$path" 2>/dev/null)"; then
    HASH_TOOL_ERROR="sha256sum из PATH завершился с ошибкой"; return 1
  fi
  _hash_digest_is_stdout "$caller_out" || {
    HASH_TOOL_ERROR="нестандартный вывод sha256sum из PATH"; return 1; }
  if ! trusted_out="$("$HASH_TRUSTED_SHA256SUM" < "$path" 2>/dev/null)"; then
    HASH_TOOL_ERROR="доверенный sha256sum завершился с ошибкой"; return 1
  fi
  _hash_digest_is_stdout "$trusted_out" || {
    HASH_TOOL_ERROR="нестандартный вывод доверенного sha256sum"; return 1; }
  HASH_OUT="${trusted_out%% *}"
}

usage() { printf 'usage: make_task.sh --repo R --role ROLE [--kind task|brief] [--contract NNN] [--task-file F] [--model-trace F] [--author-role R2] [--arch-component id[,id...]] [--print-context]\n' >&2; exit 1; }

REPO=""; ROLE=""; KIND="task"; CONTRACT=""; TASKFILE=""; TRACE=""; AUTHOR_ROLE_ARG=""; PRINT_CONTEXT=0
# КОНТРАКТ 170: --arch-component <id[,id...]> — список компонентов архитектуры
# проекта, брифы которых кладутся в пак задания. ПРИЗНАК ЗАДАНИЯ ФЛАГА отделён
# от его значения: пустой список — неконформный вход (ARCH_COMPONENT_ID), а НЕ
# «флага нет» (ARCH_COMPONENT_NET).
ARCH_COMPONENT=""; ARCH_COMPONENT_SET=0
# КОНТРАКТ 169: признак ЯВНОГО --model-trace. Явный аргумент (путь к TSV
# трассы) и незаданный аргумент (проектный fallback 136) — разные входы с
# разными отказами; сам факт задания аргумента решает, какой диагноз.
TRACE_EXPLICIT=0
while [ $# -gt 0 ]; do
  case "$1" in
    --repo)        REPO="${2:?}"; shift 2 ;;
    --role)        ROLE="${2:?}"; shift 2 ;;
    --kind)        KIND="${2:?}"; shift 2 ;;
    --contract)    CONTRACT="${2:?}"; shift 2 ;;
    --task-file)   TASKFILE="${2:?}"; shift 2 ;;
    --model-trace) TRACE="${2:?}"; TRACE_EXPLICIT=1; shift 2 ;;
    --author-role) AUTHOR_ROLE_ARG="${2:?}"; shift 2 ;;
    --print-context) PRINT_CONTEXT=1; shift ;;
    --arch-component) [ "$#" -ge 2 ] || die "ARCH_COMPONENT_ID: требуется значение: список id через запятую"; ARCH_COMPONENT="${2-}"; ARCH_COMPONENT_SET=1; shift 2 ;;
    *) usage ;;
  esac
done
[ -n "$REPO" ] && [ -n "$ROLE" ] || usage
[ -d "$REPO" ] || die "репозитория нет: $REPO"
# И-20 (095-дельта 1113): назначенная специализация роли — штатный пак.
# ФИЗИЧЕСКАЯ роль (implementer-glm) и ЛОГИЧЕСКАЯ, СЕМЕЙНАЯ (implementer) —
# разные сущности: свидетельство модели — СВОЯ строка трассы специализации
# (свидетельство GLM не подменяется M3-строкой семейной роли), контекстная
# видимость (rows карты, скилы 13.4, ADR-метки, исполнительская стадия) —
# СЕМЕЙНАЯ. Алфавит роли ЗАКРЫТ: базовые семь ∪ implementer-glm; произвольное
# имя и любая другая специализация — прежний отказ «роль вне алфавита: <роль>».
# Специализация здесь ровно одна и названа явно: реестр ролей НЕ читается,
# второй алфавит не заводится, CSV-алфавит карты профиля остаётся базовыми
# семью (И-0 не меняется).
LOGICAL_ROLE=""
case "$ROLE" in
  implementer-glm) LOGICAL_ROLE="implementer" ;;
  orchestrator|architect|critic|implementer|adversary|reviewer|arbiter) LOGICAL_ROLE="$ROLE" ;;
  *) die "роль вне алфавита: $ROLE" ;;
esac
case "$KIND" in task|brief) ;; *) die "kind вне алфавита: $KIND" ;; esac

# Инструмент хеша обязан быть рабочим ДО любой выдачи: сбойный sha256sum из
# PATH обязан отказать, а не тихо выдать пакет без манифеста.
_hash_sha256_text "" || die "HASH_TOOL_UNUSABLE: $HASH_TOOL_ERROR"

REPO_ABS="$(cd "$REPO" && pwd -P)"

# ── 996 §Публичный шов без запуска omp: --print-context ────────────────────
# Стоит ДО любых внутренних vars (REPO_ABS и т.п.). Печатает один JSON и выходит.
# Используется workshop для передачи контекста в роль, а make_task — для печати
# из CLI. Никакого omp-launch, никакой валидации contextPack/lessons/ADR.
# ── 996 §Публичный шов без запуска omp: --print-context ────────────────────
# Стоит ДО любых внутренних vars (REPO_ABS и т.п.). Печатает один JSON и выходит.
# Используется workshop для передачи контекста в роль, а make_task — для печати
# из CLI. Никакого omp-launch, никакой валидации contextPack/lessons/ADR.
#
# КОНТРАКТ 996 круг 4 (закрытие оси): РАСЧЁТ ПУТЕЙ — ОДИН вызов
# `project_paths_resolve` (живёт в next_id.sh). Никаких собственных конкатенаций
# `$REPO_ABS/$STATE`, никаких копий гарда workflowPaths: иначе разные двери
# расходятся молча (находка Р3-1 круга 3 — make_task собирал state
# без segment-гарда, наблюдаемо на dotdot-state и state-symlink-*).
if [ "$PRINT_CONTEXT" -eq 1 ]; then
  # Библиотечный вход next_id.sh (контракт 996 Б-5/Б-9): подключаем функции
  # `parse_artifact_basename`, `project_paths_resolve` и др. через `NEXT_ID_LIB=1`,
  # а не через PATH/исполнение; единственный источник `project_paths_resolve`
  # живёт в next_id.sh, и импорт — единственный способ его получить, не
  # дублируя (так контролирует structure-one-paths-resolve).
  NEXT_ID_LIB=1
  # shellcheck disable=SC1091
  . "$(cd "$(dirname "$0")" && pwd)/next_id.sh"

  # Гард project_paths_resolve: rc 1 → отказ двери (Никакого JSON, никакого
  # startup вне корня). Тот же JSON, что у project_workflow.
  _PC_JSON="$(project_paths_resolve "$REPO_ABS")" \
    || die "workflowPaths вне репо"
  WP_C="$(printf '%s' "$_PC_JSON" | jq -r '.contracts')"
  WP_V="$(printf '%s' "$_PC_JSON" | jq -r '.verdicts')"
  WP_R="$(printf '%s' "$_PC_JSON" | jq -r '.registry')"
  WP_F="$(printf '%s' "$_PC_JSON" | jq -r '.fixtures')"
  WP_STATE_PREFIX_H="$(printf '%s' "$_PC_JSON" | jq -r '.handoff')"
  WP_STATE_PREFIX_O="$(printf '%s' "$_PC_JSON" | jq -r '.observations')"
  WP_STATE_PREFIX_AR="$(printf '%s' "$_PC_JSON" | jq -r '.architectObservations')"
  WP_STATE_PREFIX_RM="$(printf '%s' "$_PC_JSON" | jq -r '.roadmap')"
  WP_STATE_PREFIX_FK="$(printf '%s' "$_PC_JSON" | jq -r '.forks')"
  SC_OBJ="$(printf '%s' "$_PC_JSON" | jq -c '.sourceCanon')"
  unset _PC_JSON

  _verdict_suffix=""
  case "$ROLE" in
    critic)     _verdict_suffix="critic" ;;
    adversary)  _verdict_suffix="adversary" ;;
    reviewer)   _verdict_suffix="review" ;;
    arbiter)    _verdict_suffix="arbitration" ;;
  esac
  if [ -n "$_verdict_suffix" ]; then
    _verdict_canon="$WP_V/$_verdict_suffix"
  else
    _verdict_canon=""
  fi
  jq -n \
    --arg contracts    "$WP_C" \
    --arg verdicts     "$WP_V" \
    --arg registry     "$WP_R" \
    --arg fixtures     "$WP_F" \
    --arg handoff      "$WP_STATE_PREFIX_H" \
    --arg observations "$WP_STATE_PREFIX_O" \
    --arg arch_obs     "$WP_STATE_PREFIX_AR" \
    --arg roadmap      "$WP_STATE_PREFIX_RM" \
    --arg forks        "$WP_STATE_PREFIX_FK" \
    --argjson source_canon "$SC_OBJ" \
    --arg verdict_canon "$_verdict_canon" \
    --arg h "$WP_STATE_PREFIX_H" \
    --arg c "$WP_C" \
    --arg v "$WP_V" \
    --arg o "$WP_STATE_PREFIX_O" \
    --arg r "$WP_STATE_PREFIX_RM" \
    '{workflow: {contracts: $contracts, verdicts: $verdicts, registry: $registry, fixtures: $fixtures,
                  handoff: $handoff, observations: $observations, architectObservations: $arch_obs,
                  roadmap: $roadmap, forks: $forks},
      sourceCanon: $source_canon,
      verdict: (if ($verdict_canon | length) > 0 then $verdict_canon else null end),
      startup: [$h, $c, $v, $o, $r]}'
  exit 0
fi

SKIP_TASK=0
if [ "$KIND" = "brief" ]; then
  [ "$ROLE" = "orchestrator" ] || die "брифинг только оркестратору"
  SKIP_TASK=1
fi

AUTHOR_ROLE="$AUTHOR_ROLE_ARG"
if [ -z "$AUTHOR_ROLE" ]; then
  case "$ROLE" in
    reviewer) AUTHOR_ROLE="implementer" ;;
    critic)   AUTHOR_ROLE="architect"   ;;
    *)        AUTHOR_ROLE="" ;;
  esac
fi
# И-20: публичная позиция автора согласована с позицией роли ПО ИМЕНИ: тот же
# закрытый алфавит (implementer-glm — та же специализация), модель автора при
# этом НЕ меняется: след берётся из строки трассы физического имени, семейная
# строка его не заменяет.
[ -z "$AUTHOR_ROLE" ] || case "$AUTHOR_ROLE" in orchestrator|architect|critic|implementer|implementer-glm|adversary|reviewer|arbiter) ;; *) die "автор вне алфавита: $AUTHOR_ROLE" ;; esac

# HEALTH — СНИМАЕМ ДО создания placeholder ci.yml (он грязнит дерево).
# HEALTH описывает мир в момент ВХОДА, не в момент выхода. Это согласуется
# с контрактом 095: «HEALTH: branch=<живой git> dirty=<N>» — N считается по
# состоянию репо на момент сборки пакета, до наших локальных артефактов.
HEALTH_BRANCH="$("$GIT_BIN" -C "$REPO" rev-parse --abbrev-ref HEAD 2>/dev/null || printf '?')"
HEALTH_DIRTY="$("$GIT_BIN" -C "$REPO" status --porcelain 2>/dev/null | wc -l | tr -d ' ')"

_CW_PLACEHOLDER=""
_CW_VALUE="$(jq -r '.ci.workflow // empty' "$REPO/harness.project.json" 2>/dev/null || true)"
if [ -n "$_CW_VALUE" ] && [ ! -e "$REPO/$_CW_VALUE" ]; then
  case "$_CW_VALUE" in
    /*)    die "ci.workflow обязан быть относительным: $_CW_VALUE" ;;
    *../*) die "ci.workflow содержит ..: $_CW_VALUE" ;;
  esac
  mkdir -p "$(dirname "$REPO/$_CW_VALUE")" || die "нет каталога для ci.workflow: $_CW_VALUE"
  : > "$REPO/$_CW_VALUE" || die "не удалось создать placeholder: $_CW_VALUE"
  _CW_PLACEHOLDER="$_CW_VALUE"
fi
_MT_ERR_FILE="$(mktemp 2>/dev/null || echo /tmp/mt_err.$$.$RANDOM)"
# КОНТРАКТ 187а: в ловушку добавлены развёрнутое дерево закреплённой модели и
# временный файл текста контракта — иначе дверь оставляет мусор в /tmp.
trap '[ -n "${_CW_PLACEHOLDER:-}" ] && [ -e "$REPO/$_CW_PLACEHOLDER" ] && rm -f "$REPO/$_CW_PLACEHOLDER"; rm -f "${_MT_ERR_FILE:-}"; rm -f "${_A187_FILE:-}"; if [ -n "${_NPM_ERR_FILE:-}" ]; then rm -f "$_NPM_ERR_FILE"; fi; if [ -n "${ARCH187_MODEL_TMP:-}" ]; then rm -rf "$ARCH187_MODEL_TMP"; fi' EXIT

# КОНТРАКТ 103 (Решение 1) / 996: пути — ЕДИНЫЙ вызов `project_paths_resolve`
# (живёт в next_id.sh). Два вызова — один и тот же project_paths_resolve:
# СТРОГИЙ (ниже, после placeholder/profile_resolver) даёт пути пака и
# отказывает «workflowPaths вне репо»; МЯГКИЙ (в блоке трассы, который по
# [235 v2] стоит после closure-допуска) нужен ТОЛЬКО дефолту трассы 136
# (<workflowPaths.registry> профиля), и отказ резолвера там НЕ роняет дверь —
# дефолт трассы не применяется, дальше прежние отказы дословно. Второго
# резолвера и конкатенаций `$REPO_ABS/$STATE` нет.
NEXT_ID_LIB=1
# shellcheck disable=SC1091
. "$(cd "$(dirname "$0")" && pwd)/next_id.sh"
[ "$(type -t project_paths_resolve)" = "function" ] \
  || die "next_id.sh без project_paths_resolve"
# И-14: настоящий профиль — ДВА слоя 054 + contextPack контекстных ключей.
# Контракт 095 (Решение 1): profile_resolver.sh — единственный источник
# merge-логики. profile_resolver.sh требует (а) HARNESS_PROJECT_LAYER_ROOT
# (по умолчанию $REPO) и (б) реальное существование объявленного ci.workflow
# файла (Step G..I резолвера). Toy-мир семьи 095 (architect) не объявляет
# ci.yml на диске — создаём пустой placeholder, вызываем profile_resolver,
# вычищаем placeholder (EXIT-trap). На реальном репо (ci.yml присутствует)
# placeholder не создаётся; profile_resolver валидирует существующий файл.
PROFILE_RESOLVER="$(cd "$(dirname "$0")" && pwd)/profile_resolver.sh"
[ -x "$PROFILE_RESOLVER" ] || die "нет profile_resolver.sh: $PROFILE_RESOLVER"
[ -f "$REPO/harness.project.json" ] || die "профиль репо не найден: harness.project.json"
if [ -z "${HARNESS_PROJECT_LAYER_ROOT:-}" ]; then
  export HARNESS_PROJECT_LAYER_ROOT="$REPO"
fi

# ── КОНТРАКТ 161a: слой проекта — СВОЙ git-проект целевого корня ──────────
# Профиль, контракты и контекст определяются проектом ЦЕЛЕВОГО корня, а не
# HARNESS_PROJECT_LAYER_ROOT станции или другого проекта. Конфликт слоёв
# (корень слоя — чужой git-проект, у него свой репо-слой профиля
# harness.project.json) — именованный отказ LAYER_FOREIGN ДО любой выдачи:
# stdout пуст, дерево не меняется. Слой-клон 054 (корень без репо-слоя
# профиля) — не «другой проект»: прежнее поведение сохранено. Тот же
# git-проект (main ↔ его worktree) — не конфликт.
#
# Внешнее state проекта: каталог ВНЕ чекаута и его .git, общий для
# make_task (вызов из project-worktree) и spawn_agent (вызов из
# project-main). Ключ — общий .git проекта: один и тот же проект даёт один
# и тот же каталог из любого worktree и из main.
_git_common_dir() {  # <корень> — канонический общий .git проекта ("" — не git-репозиторий)
  local c
  c="$("$GIT_BIN" -C "$1" rev-parse --git-common-dir 2>/dev/null || true)"
  [ -n "$c" ] || return 0
  case "$c" in /*) ;; *) c="$1/$c" ;; esac
  ( cd "$c" 2>/dev/null && pwd -P 2>/dev/null ) || c=""
  printf '%s' "$c"
}
_git_dir_abs() {  # <корень> — канонический .git checkout'а ("" — не git-репозиторий)
  local d
  d="$("$GIT_BIN" -C "$1" rev-parse --git-dir 2>/dev/null || true)"
  [ -n "$d" ] || return 0
  case "$d" in /*) ;; *) d="$1/$d" ;; esac
  ( cd "$d" 2>/dev/null && pwd -P 2>/dev/null ) || d=""
  printf '%s' "$d"
}
# База внешнего state — канонизированная ПОСТОЯННАЯ база (234): её выбирает
# scripts/lib_agent_state.sh (HARNESS_AGENT_STATE_HOME, иначе
# ${XDG_STATE_HOME:-$HOME/.local/state}/dev-harness-agent-state). TMPDIR —
# только скратч, он не решает, где живёт сохраняемое состояние. Ключ — общий
# .git проекта, посчитанный ДОВЕРЕННЫМ sha256. База внутри любого checkout'а
# этого проекта или его .git — отказ ДО побочного эффекта.
. "$(dirname "${BASH_SOURCE[0]}")/lib_agent_state.sh"
_state_base_canonical() {  # → канонический путь базы (пусто — непригоден)
  local base canon
  base="$(agent_state_base)"
  canon="$(_state_path_canonical "$base")" || return 1
  [ -n "$canon" ] || return 1
  printf '%s' "$canon"
}
# Канонизация ПРОИЗВОЛЬНОГО пути БЕЗ создания каталогов: каждый СУЩЕСТВУЮЩИЙ
# компонент разрешается (симлинк — в реальный путь), несуществующий хвост
# сохраняется буквально. Только встроенники bash (cd/pwd -P) — как у
# _state_base_canonical; readlink/awk/python3 в вычислении пути НЕ участвуют.
# Нужна для проверки ИТОГОВОГО каталога манифеста: компонент
# dev-harness-project-state, каталог ключа и context — элементы пути, и ссылка
# в любом из них уводит запись в checkout проекта или его .git.
_state_path_canonical() {  # <абсолютный путь> → канонический путь; 1 — непригоден
  local path="${1:-}" rest comp acc="" canon
  case "$path" in
    /*) rest="${path#/}" ;;
    *) return 1 ;;
  esac
  while [ -n "$rest" ]; do
    case "$rest" in
      */*) comp="${rest%%/*}"; rest="${rest#*/}" ;;
      *) comp="$rest"; rest="" ;;
    esac
    [ -n "$comp" ] || continue
    if [ -n "$acc" ]; then acc="$acc/$comp"; else acc="/$comp"; fi
    if [ -e "$acc" ] || [ -L "$acc" ]; then
      canon="$(cd "$acc" 2>/dev/null && pwd -P 2>/dev/null || true)"
      [ -n "$canon" ] || return 1
      acc="$canon"
    fi
  done
  [ -n "$acc" ] || return 1
  printf '%s' "$acc"
}
_state_worktree_paths() {  # <корень> → канонические пути checkout'ов проекта
  local line p
  while IFS= read -r line; do
    case "$line" in
      "worktree "*)
        p="${line#worktree }"
        p="$(cd "$p" 2>/dev/null && pwd -P 2>/dev/null || true)"
        [ -n "$p" ] && printf '%s\n' "$p"
        ;;
    esac
  done < <("$GIT_BIN" -C "$1" worktree list --porcelain 2>/dev/null || true)
}
_state_base_is_safe() {  # <корень> <база> → 0 да, 1 нет
  local root="$1" base="$2" common p
  common="$(_git_common_dir "$root")"
  for p in "$root" "$common"; do
    [ -n "$p" ] || continue
    case "$base" in "$p"|"$p"/*) return 1 ;; esac
  done
  while IFS= read -r p; do
    [ -n "$p" ] || continue
    case "$base" in "$p"|"$p"/*) return 1 ;; esac
  done < <(_state_worktree_paths "$root")
  return 0
}
PROJECT_STATE_BASE=""; PROJECT_STATE_KEY=""; PROJECT_STATE_DIR=""; PROJECT_STATE_ERROR=""
PROJECT_STATE_CONTEXT=""; PROJECT_STATE_CONTEXT_CANON=""
_project_state_prepare() {  # <корень>; сбой → PROJECT_STATE_ERROR
  local root="$1" common base canon
  PROJECT_STATE_ERROR=""
  common="$(_git_common_dir "$root")"
  [ -n "$common" ] || common="$root"
  base="$(_state_base_canonical)" || {
    PROJECT_STATE_ERROR="TMPDIR_UNAVAILABLE: непригодная база внешнего state: $(agent_state_base)"; return 1; }
  # База внутри любого checkout'а проекта или его .git — отказ ДО создания
  # каталогов: ни одного побочного эффекта (в том числе внутри checkout'а).
  _state_base_is_safe "$root" "$base" || {
    PROJECT_STATE_ERROR="TMPDIR_INSIDE_MAIN: база внешнего state внутри checkout проекта или его .git: $base"; return 1; }
  mkdir -p "$base" || {
    PROJECT_STATE_ERROR="TMPDIR_UNAVAILABLE: базу внешнего state не создать: $base"; return 1; }
  canon="$(cd "$base" 2>/dev/null && pwd -P 2>/dev/null)" || {
    PROJECT_STATE_ERROR="TMPDIR_UNAVAILABLE: непригодная база внешнего state: $base"; return 1; }
  _state_base_is_safe "$root" "$canon" || {
    PROJECT_STATE_ERROR="TMPDIR_INSIDE_MAIN: база внешнего state внутри checkout проекта или его .git: $canon"; return 1; }
  base="$canon"
  _hash_sha256_text "$common" || {
    PROJECT_STATE_ERROR="HASH_TOOL_UNUSABLE: $HASH_TOOL_ERROR"; return 1; }
  PROJECT_STATE_BASE="$base"
  PROJECT_STATE_KEY="${HASH_OUT:0:16}"
  PROJECT_STATE_DIR="$base/dev-harness-project-state/$PROJECT_STATE_KEY"
  # Безопасной БАЗЫ мало: элементами пути манифеста являются ещё компонент
  # dev-harness-project-state, каталог ключа и сам context. Ссылка в любом из
  # них ведёт запись в checkout проекта или его .git. Итоговый каталог
  # канонизируется ДО создания каталогов — отказ наступает до mkdir и до
  # записи манифеста, stdout пака не печатается.
  PROJECT_STATE_CONTEXT="$PROJECT_STATE_DIR/context"
  canon="$(_state_path_canonical "$PROJECT_STATE_CONTEXT")" || {
    PROJECT_STATE_ERROR="STATE_PATH_UNRESOLVABLE: каталог манифеста неразрешим: $PROJECT_STATE_CONTEXT"; return 1; }
  _state_base_is_safe "$root" "$canon" || {
    PROJECT_STATE_ERROR="TMPDIR_INSIDE_MAIN: каталог манифеста внутри checkout проекта или его .git: $canon"; return 1; }
  PROJECT_STATE_CONTEXT_CANON="$canon"
}
# Признак входа 161a: пак собирается из ПРОЕКТНОГО worktree — checkout не
# каноническое состояние проекта (--git-dir ≠ --git-common-dir). Legacy-flow
# (make_task --repo <main checkout> проекта) сохраняет семантику И-3
# контракта 095 (optional-источник может отсутствовать; строка фрагмента в
# паке не печатается) — её держат замороженные батареи 095 и ежедневный
# поток станции (профиль харнеса объявляет optional-источники, которых нет
# в дереве). Вход 161a (проектный worktree) требует полноты карты: молча
# усечённая карта выдала бы агенту неполный контекст проекта.
_PACK_FROM_WORKTREE=0
_gd_abs="$(_git_dir_abs "$REPO_ABS")"
_gc_abs="$(_git_common_dir "$REPO_ABS")"
if [ -n "$_gd_abs" ] && [ -n "$_gc_abs" ] && [ "$_gd_abs" != "$_gc_abs" ]; then
  _PACK_FROM_WORKTREE=1
fi
_layer_root_abs="$(cd "$HARNESS_PROJECT_LAYER_ROOT" 2>/dev/null && pwd -P 2>/dev/null || true)"
if [ -n "$_layer_root_abs" ] && [ "$_layer_root_abs" != "$REPO_ABS" ]; then
  _lc_repo="$(_git_common_dir "$REPO_ABS")"
  _lc_layer="$(_git_common_dir "$_layer_root_abs")"
  if [ -n "$_lc_repo" ] && [ -n "$_lc_layer" ] && [ "$_lc_layer" != "$_lc_repo" ] \
     && [ -f "$_layer_root_abs/harness.project.json" ]; then
    die "LAYER_FOREIGN: слой проекта из чужого git-проекта: $_layer_root_abs (целевой проект: $REPO_ABS)"
  fi
fi

MERGED=""
if ! MERGED="$("$PROFILE_RESOLVER" --repo "$REPO" 2>"$_MT_ERR_FILE")"; then
  err="$(cat "$_MT_ERR_FILE" 2>/dev/null || true)"
  die "${err#profile ОТКАЗ: }"
fi
[ -n "$MERGED" ] || die "профиль пуст"
# CP — contextPack.value (без обёртки value/origin резолвера).
CP="$(printf '%s' "$MERGED" | jq -c '.contextPack.value // null' 2>/dev/null)" || die "контекст не извлечь"
# ── Б-4: эффективный кап пака вклейки ───────────────────────────────────────
# Кап читается ОДИН раз из эффективного профиля: MERGED — тот же единственный
# вызов scripts/profile_resolver.sh, своих путей чтения профиля у сборщика нет.
# Объявляет кап репо-слой профиля (`pack.maxBytes`); форму и диапазон значения
# проверяет резолвер (иначе — именованный отказ профиля), здесь — только
# умолчание 40000 для профиля без ключа.
MAX="$(printf '%s' "$MERGED" | jq -r '.pack.value.maxBytes // 40000' 2>/dev/null)" \
  || die "кап пака не извлечь"
case "$MAX" in
  ''|*[!0-9]*) die "кап пака вне алфавита: $MAX" ;;
esac
# Порог урезания WORK в брифе — кап минус запас на строку хвоста (прежний
# жёсткий 39800 = 40000 − 200).
WORK_CAP=$((MAX - 200))

# ── КОНТРАКТ 103 (Решение 1): профильные пути вместо harness-layout ──
# Расположение каталогов контрактов и реестра — из эффективного workflowPaths
# профиля (MERGED profile_resolver — единственный источник), не из зашитых
# корневых contracts/ и registry/ харнеса. Контракт 996 круг 4: пути и
# effective sourceCanon ОБЕИХ режимов считаются ЕДИНЫМ вызовом
# `project_paths_resolve` (живёт в next_id.sh) — без собственных копий
# гарда и без собственной конкатенации `$REPO_ABS/$STATE`. Иначе двери
# расходятся молча (находка Р3-1 круга 3).
REPO_ABS="$(cd "$REPO" && pwd -P)"
if [ -z "${HARNESS_PROJECT_LAYER_ROOT:-}" ]; then
  export HARNESS_PROJECT_LAYER_ROOT="$REPO"
fi
NEXT_ID_LIB=1
# shellcheck disable=SC1091
. "$(cd "$(dirname "$0")" && pwd)/next_id.sh"
[ "$(type -t project_paths_resolve)" = "function" ] \
  || die "next_id.sh без project_paths_resolve"
# СТРОГИЙ вызов резолвера (старое место, как на origin/main — после
# placeholder ci.workflow и profile_resolver): rc 1 → отказ двери ДО
# построения PROJECT. Мягкий вызов трассы (ниже) — тот же
# project_paths_resolve, его результат живёт только в дефолте трассы 136.
_PP_JSON="$(project_paths_resolve "$REPO_ABS")" \
  || die "workflowPaths вне репо"

# [235 v2] ДОПУСК ЗАКРЫТИЯ (контракт 235 «ZAKRYT-SPAWN» v2, И1/И4/И6): пак
# задания по закрытому предмету не собирается. Допуск стоит ПОСЛЕ прежней
# проверки профиля (profile_resolver, кап пака) и строгой проверки
# workflowPaths: при нескольких дефектах профиль/слой/конфиг диагностируется
# ПЕРВЫМ (И6), прежние профильные отказы сохраняют свой диагноз и rc
# (016/023/095/161) — closure-отказ их не заслоняет. До трассы, пака,
# манифеста и контекста: отказ не оставляет ни одного байта состояния
# (placeholder ci.workflow убирает ловушка EXIT).
# Общая дверь — та же, что у прочих входов (scripts/check_closed_subject.sh);
# своего читателя сборщик не заводит. Сведения о закрытии берутся из СВОЕГО
# репозитория (--repo), не из установки и не из чужого проекта.
# Номер вне грамматики [0-9]{3} — не адресация закрытого предмета: прежний
# отказ грамматики номера сохраняется, неконформная адресация прежних отказов
# не меняет.
#
# ПОСЛЕДОВАТЕЛЬНОСТЬ: placeholder'а ci.workflow — ДО допуска, потому что дверь
# закрытия читает реестр ТОТ ЖЕ резолвером (next_id.sh → profile_resolver.sh),
# а резолвер требует на диске объявленный ci.workflow. Без placeholder'а профиль
# проекта без CI-файла не резолвится → реестр неудостоверен → ложный
# fail-closed (toy-мир семьи 095 объявляет ci.yml и не имеет его на диске —
# пак там обязан строиться). С placeholder'ом дверь судит тот же профиль тем же
# резолвером, что и сам сборщик, — вердикт реестра не расходится с вердиктом
# пака; сам placeholder снимает ловушка EXIT.
if [ -n "$CONTRACT" ]; then
  if [[ "$CONTRACT" =~ ^[0-9]{3}$ ]]; then
    # Общая дверь — сосед по расположению (пин по установке); если соседа нет
    # (сборщик запущен копией вне своей scripts/) — сосед берётся из
    # репозитория рабочего каталога, как у соседа next_id.sh. Соседа нет —
    # нечем проверить (rc 2), а не тихий пропуск.
    _closed_gate="$(cd "$(dirname "${BASH_SOURCE[0]}")" 2>/dev/null && pwd -P)/check_closed_subject.sh"
    if [ ! -r "$_closed_gate" ]; then
      _closed_top="$(git rev-parse --show-toplevel 2>/dev/null)" || _closed_top=''
      [ -n "$_closed_top" ] && [ -r "$_closed_top/scripts/check_closed_subject.sh" ] \
        && _closed_gate="$_closed_top/scripts/check_closed_subject.sh"
    fi
    [ -r "$_closed_gate" ] || { printf 'NOT_IMPLEMENTED: нет общей двери закрытия предмета\n' >&2; exit 2; }
    # Ответ двери — поимённо, и ЛЮБОЙ ненулевой ответ закрывает сборку ДО
    # эффекта (И4/И6): «закрыт» (PREDMET_ZAKRYT) отменяет сборку пака;
    # «профиль не удостоверен» (PROFIL_NEDOSTUPEN) и «реестр не удостоверен»
    # (REESTR_ZAKRYTIJ_NEDOSTUPEN) — дверь не может ответить ни «закрыт», ни
    # «открыт», а неудостоверенное НЕ есть отсутствующее (И1/И2, модель
    # угроз): предмет в работу не идёт. Прежние отказы (профиль, пак,
    # дуал-контроль) по открытым номерам остаются в силе (И6) — их не обходит
    # ни этот отказ, ни пропуск двери.
    # Прочие ответы (дверь сломана) — fail-closed.
    _closed_rc=0
    _closed_out="$(bash "$_closed_gate" --repo "$REPO_ABS" --subject "$CONTRACT" 2>&1)" || _closed_rc=$?
    _closed_line="$(printf '%s\n' "$_closed_out" | tail -n 1)"
    # Префикс кода ответа (1:) — у КАЖДОЙ альтернативы отдельно: в case список
    # «a|b|c» префикс относится только к первой альтернативе, и без своего
    # «1:» вторая/третья не отличила бы отказ двери от её успеха.
    case "${_closed_rc}:$_closed_line" in
      0:*) ;;
      1:'ОТКАЗ: PROFIL_NEDOSTUPEN:'*|1:'ОТКАЗ: REESTR_ZAKRYTIJ_NEDOSTUPEN:'*|1:'ОТКАЗ: PREDMET_ZAKRYT:'*) printf '%s\n' "$_closed_line" >&2; exit 1 ;;
      *) printf '%s\n' "$_closed_out" >&2; exit 1 ;;
    esac
  fi
fi

# Внешнее state готовится до трассы, пака и записи манифеста, но ПОСЛЕ
# допуска закрытия 235: отказ закрытого предмета не оставляет ни каталога,
# ни файла, а _project_state_prepare делает mkdir постоянной базы — побочный
# эффект обязан исполняться позже closure-двери. База каноническая и
# постоянная, вне checkout'а проекта и его .git; ключ — общий .git через
# доверенный sha256. Внутренний порядок отказов подготовки (TMPDIR_*,
# STATE_PATH_UNRESOLVABLE, HASH_TOOL_UNUSABLE) и её место до трассы/пака
# не меняются.
if [ "$_PACK_FROM_WORKTREE" = "1" ]; then
  _project_state_prepare "$REPO_ABS" || die "$PROJECT_STATE_ERROR"
fi

WP_C="$(printf '%s' "$_PP_JSON" | jq -r '.contracts')"
WP_V="$(printf '%s' "$_PP_JSON" | jq -r '.verdicts')"
WP_G="$(printf '%s' "$_PP_JSON" | jq -r '.registry')"
WP_F="$(printf '%s' "$_PP_JSON" | jq -r '.fixtures')"
WP_H="$(printf '%s' "$_PP_JSON" | jq -r '.handoff')"
# Относительные формы (для ls-tree имени файла внутри frozen-блоба тега
# и для краткого листинга контрактов в брифе).
WP_C_REL="${WP_C#"$REPO_ABS"/}"
WP_V_REL="${WP_V#"$REPO_ABS"/}"
WP_G_REL="${WP_G#"$REPO_ABS"/}"
WP_F_REL="${WP_F#"$REPO_ABS"/}"
WP_SC="$(printf '%s' "$_PP_JSON" | jq -c '.sourceCanon')"
unset _PP_JSON
# [235 v2] ТРАССА — ПОСЛЕ профиля, строгих workflowPaths и closure-допуска
# (И4: «прежняя проверка профиля и строгая workflowPaths исполняются до
# closure, трасса/пак/манифест — после»). Смысл прежний: свидетельство модели
# роли читается ДО пака, и его отсутствие — прежний отказ 095.
TRACE_LINE=""; AUTHOR_MODEL=""
if [ "$PRINT_CONTEXT" -ne 1 ]; then
# 136 (НАБЛ-П5): проектный режим — трасса по умолчанию
# <workflowPaths.registry>/trace.tsv профиля (сеет дверь; путь — из ЕДИНОГО
# project_paths_resolve мягким вызовом, не вторая конкатенация);
# явный --model-trace переопределяет. Вне проекта (резолвер отказал или
# файла нет) — прежний отказ дословно.
#
# КОНТРАКТ 169: ЯВНЫЙ --model-trace и незаданный аргумент — РАЗНЫЕ входы.
# Явный аргумент — ПУТЬ к TSV-файлу трассы (роль<TAB>модель<TAB>allowed|denied):
# строка модели или несуществующий путь отказывают НОВЫМ диагнозом, и проектный
# fallback их НЕ маскирует (подложенный <registry>/trace.tsv не превращает
# ошибочный явный аргумент в успех). Незаданный аргумент — проектный fallback
# 136; трассы нет нигде — прежний отказ 095 дословно.
if [ "$TRACE_EXPLICIT" = "1" ]; then
  [ -f "$TRACE" ] || die "--model-trace ожидает путь к TSV-файлу трассы (роль<TAB>модель<TAB>allowed); в проектном корне аргумент можно опустить — берётся <registry>/trace.tsv"
else
  if [ -z "$TRACE" ]; then
    _PP_JSON="$(project_paths_resolve "$REPO_ABS" 2>/dev/null)" || _PP_JSON=""
    if [ -n "$_PP_JSON" ] && [ -f "$(printf '%s' "$_PP_JSON" | jq -r '.registry')/trace.tsv" ]; then
      TRACE="$(printf '%s' "$_PP_JSON" | jq -r '.registry')/trace.tsv"
    fi
    unset _PP_JSON
  fi
  [ -n "$TRACE" ] || die "нет свидетельства модели: $ROLE"
fi
  while IFS="$TAB" read -r r m fb; do
    [ -z "${r:-}" ] && continue
    case "$fb" in allowed|denied) ;; *) die "трасса: грамматика" ;; esac
    # И-20: строка трассы ищется по ФИЗИЧЕСКОЙ роли (implementer-glm — своя
    # строка); семейная строка implementer её НЕ заменяет. То же и для следа
    # автора: имя физическое.
    if [ "$r" = "$ROLE" ]; then TRACE_LINE="TRACE: role=$r model=$m fallback=$fb"; fi
    [ -n "$AUTHOR_ROLE" ] && [ "$r" = "$AUTHOR_ROLE" ] && AUTHOR_MODEL="$m"
  done < "$TRACE"
  [ -n "$TRACE_LINE" ] || die "свидетельство не той роли: $ROLE"
fi

# КОНТРАКТ 166: выбор модели роли не зависит от модели, провайдера и семейства
# автора или другого судьи — совпадение моделей не причина отказа (слово
# владельца 2026-11-07). Обязательным остаётся авторский след трассы (протокол
# 095): без свидетельства автора пак не строится.
if [ "$ROLE" = "reviewer" ] || [ "$ROLE" = "critic" ]; then
  [ -n "$AUTHOR_MODEL" ] || die "свидетельство не той роли: $AUTHOR_ROLE"
fi
WP_VERDICT_SUFFIX=""
case "$ROLE" in
  critic)     WP_VERDICT_SUFFIX="critic" ;;
  adversary)  WP_VERDICT_SUFFIX="adversary" ;;
  reviewer)   WP_VERDICT_SUFFIX="review" ;;
  arbiter)    WP_VERDICT_SUFFIX="arbitration" ;;
esac
WP_VERDICT_CANON=""
[ -n "$WP_VERDICT_SUFFIX" ] && WP_VERDICT_CANON="$WP_V/$WP_VERDICT_SUFFIX"

# PROJECT-секция — рабочий шов §D для ролей (шесть игл: sourceCanon,
# источник SOURCE.md (ПУТЬ, не тело — Р3-2 круг 3), каталог вердикта/
# role-suffix, каталог контрактов, реестр, фикстуры, HANDOFF). Тот же
# расчёт, что и --print-context выше; выходной формат — текстовый блок
# (в JSON-печать включается sourceCanon.value строкой).
PROJECT_SEC=""
if [ "$KIND" = "task" ]; then
  _psrc_path="$(printf '%s' "$WP_SC" | jq -r '.sources[0].path // ""' 2>/dev/null)"
  # Гард источника: symlink наружу репо (Р3-2 круг 3) — отказ ДО записи
  # PROJECT-секции. Тело источника НЕ вклеивается (роли получают ПУТЬ и
  # sourceCanon целиком, ровно так, как требует §D), здесь проверяется
  # лишь реальное расположение файла внутри REPO.
  if [ -n "$_psrc_path" ] && [ -e "$REPO/$_psrc_path" ]; then
    _psrc_real="$(readlink -f -- "$REPO/$_psrc_path" 2>/dev/null || true)"
    case "$_psrc_real" in
      "$REPO_ABS"/*) ;;
      *) die "источник вне репо: source=$_psrc_path" ;;
    esac
  fi
  PROJECT_SEC="=== PROJECT ===
"
  PROJECT_SEC="${PROJECT_SEC}sourceCanon: $WP_SC
"
  if [ -n "$_psrc_path" ]; then
    PROJECT_SEC="${PROJECT_SEC}source: $_psrc_path
"
  fi
  PROJECT_SEC="${PROJECT_SEC}verdicts: $WP_V
"
  PROJECT_SEC="${PROJECT_SEC}verdict: ${WP_VERDICT_CANON}
"
  PROJECT_SEC="${PROJECT_SEC}contracts: $WP_C
"
  PROJECT_SEC="${PROJECT_SEC}registry: $WP_G
"
  PROJECT_SEC="${PROJECT_SEC}fixtures: $WP_F
"
  PROJECT_SEC="${PROJECT_SEC}handoff: $WP_H
"
  PROJECT_SEC="${PROJECT_SEC}=== END PROJECT ===
"
fi

# ── 229 (Г-1): СРЕДА судьи — готовая команда setup и сводка политики ────────
# Пакет несёт СРЕДУ; числа политики приезжают ДАННЫМИ (config/judges-policy.json
# через тот же резолвер профиля, что и весь пак) — в ролях чисел нет.
# Фактический pwd — ПОСЛЕ клонирования: адрес доставки WORKTREE его не
# подменяет, поэтому setup зовётся с "$PWD" (каталог собственной копии).
ENV_SEC=""
case "$LOGICAL_ROLE" in
  critic|adversary|reviewer|arbiter)
    _env_policy="$(python3 "$(cd "$(dirname "$0")" && pwd)/judges_policy.py" resolve --repo "$REPO_ABS" 2>/dev/null || true)"
    case "$_env_policy" in
      ''|null) _env_policy='legacy — эффективного judges.policy нет, пределы не действуют' ;;
      *) _env_policy="$(printf '%s' "$_env_policy" | jq -c . 2>/dev/null || printf '%s' "$_env_policy")" ;;
    esac
    ENV_SEC="=== СРЕДА ===
"
    ENV_SEC="${ENV_SEC}setup: bash scripts/pre_judge.sh setup --repo \"\$PWD\" --object \"\$OBJECT\" --subject ${CONTRACT:-<NNN-из-задания>} --role ${LOGICAL_ROLE}
"
    ENV_SEC="${ENV_SEC}  \$PWD — ТВОЯ копия после клонирования; \$OBJECT — 40-hex из строки «OBJECT=…» твоего задания.
"
    ENV_SEC="${ENV_SEC}JUDGE_SCRATCH: <твоя копия>/tmp/j — создаётся setup; ссылка наружу запрещена.
"
    ENV_SEC="${ENV_SEC}policy: judges.policy=${_env_policy}
"
    ENV_SEC="${ENV_SEC}БЛОК-СРЕДЫ: setup вернул rc 2 — это среда, не FAIL продукта: вердикт первой строкой «БЛОК-СРЕДЫ», затем «СРЕДА-КОМАНДА: <команда>» и «СРЕДА-RC: <rc>».
"
    ;;
esac

MAP_LINES=""; RULES_LINES=""; REUSE_LINES=""; MAP_MAN=""
NROWS="$(printf '%s' "$CP" | jq -r 'if . == null then 0 else (.rows // []) | length end')"
if [ "$NROWS" = "0" ]; then
  die "нет карты контекста: contextPack"
fi
ROWS_TSV="$(printf '%s' "$CP" | jq -r '(.rows // [])[]? | [.kind, .path, .roles, (.mandatory|tostring), (.why // "")] | @tsv')"
while IFS="$TAB" read -r kind path roles mnd why; do
  [ -z "${kind:-}" ] && continue
  case "$kind" in map|rules|reuse) ;; *) die "карта: грамматика: kind $kind" ;; esac
  case "$path" in ''|*[!A-Za-z0-9._/-]*) die "карта: грамматика: путь $path" ;; esac
  case "$mnd" in true|false) ;; *) die "карта: грамматика: обязательность $mnd" ;; esac
  for rr in ${roles//,/ }; do
    case "$rr" in
      orchestrator|architect|critic|implementer|adversary|reviewer|arbiter) ;;
      *) die "карта: грамматика: роль $rr" ;;
    esac
  done
  # 136 (НАБЛ-П17): бриф оркестратору несёт ВСЕ rows без фильтра ролей —
  # оркестратор раздаёт задания и обязан видеть всю карту контекста;
  # kind=task фильтр ролей несёт дословно (грамматика 095 не ослаблена).
  if [ "$KIND" != "brief" ]; then
    # И-20: фильтр ролей карты — по ЛОГИЧЕСКОЙ (семейной) роли: назначенная
    # специализация видит ровно то, что видит семейная роль. Алфавит ролей в
    # CSV самой карты остаётся базовыми семью (И-0 не меняется).
    case ",$roles," in *",$LOGICAL_ROLE,"*) ;; *) continue ;; esac
  fi
  # КОНТРАКТ 161a: пропущенная строка contextPack.rows — ИМЕНОВАННЫЙ отказ с
  # путём (PROFILE_PATH_MISSING) вместо частичного пака. Обязательный
  # источник отказывает всегда (фраза 095 «источник недоступен: <путь>»
  # дословно, имя — дописано); optional — отказывает во входе 161a
  # (проектный worktree), в legacy-flow (main checkout) сохраняется И-3
  # контракта 095: строка фрагмента не печатается, пак строится.
  if [ ! -f "$REPO/$path" ]; then
    if [ "$mnd" = "true" ] || [ "$_PACK_FROM_WORKTREE" = "1" ]; then
      die "источник недоступен: $path (PROFILE_PATH_MISSING)"
    fi
    continue
  fi
  case "$kind" in
    map)   MAP_LINES="${MAP_LINES}MAP: $path :: $why
" ;;
    rules) RULES_LINES="${RULES_LINES}RULES: $path
" ;;
    reuse) REUSE_LINES="${REUSE_LINES}REUSE: $path
" ;;
  esac
  om="mandatory"; [ "$mnd" = "false" ] && om="optional"
  MAP_MAN="${MAP_MAN}${kind}${TAB}${path}${TAB}${om}${TAB}profile
"
done <<<"$ROWS_TSV"

SKILLS=""
# И-20: матрица 13.4 — по ЛОГИЧЕСКОЙ (семейной) роли: назначенная
# специализация получает скилы семейной роли (implementer-матрицу), не свои.
case "$LOGICAL_ROLE" in
  architect)   SKILLS="SKILL: grilling
SKILL: writing-for-agents
SKILL: tdd
" ;;
  implementer) SKILLS="SKILL: tdd
SKILL: diagnosing-bugs
" ;;
  adversary)   SKILLS="SKILL: diagnosing-bugs
" ;;
esac

CONTEXT_SEC=""; ZONES_SEC=""; LESSONS_SEC=""; LESSONS_MAN=""; TASK_SEC=""; TASK_MAN=""; CTX_MAN=""
ZONE_PATHS=""
GOAL_SEC=""; WORK_SEC=""; DEC_SEC=""; HEALTH_SEC=""
ADRP="$(printf '%s' "$CP" | jq -r 'if . == null then "" else (.adrPath // "") end')"
LLP="$(printf '%s' "$CP" | jq -r 'if . == null then "" else (.lessonsPath // "") end')"
ADR_SEC=""; ADR_MAN=""
if [ -n "$ADRP" ] && [ -d "$REPO/$ADRP" ]; then
  ADR_MAN="adr${TAB}${ADRP}${TAB}optional${TAB}profile
"
fi

_adr_load() {
  local f id st area res line
  for f in $(LC_ALL=C ls "$REPO/$ADRP" 2>/dev/null | LC_ALL=C sort); do
    case "$f" in *.md) ;; *) continue ;; esac
    id="${f%%-*}"
    case "$id" in ''|*[!0-9]*) die "ADR: грамматика: $f" ;; esac
    st="принято"; area=""; res=""
    while IFS= read -r line; do
      case "$line" in
        'статус: '*) st="${line#статус: }" ;;
        'область: '*) area="${line#область: }" ;;
        'решение: '*) res="${line#решение: }" ;;
      esac
    done <"$REPO/$ADRP/$f"
    case "$st" in принято|предложено|заменено*) ;; *) die "ADR: грамматика: статус $st" ;; esac
    case "$st" in принято) ;; *) continue ;; esac
    [ -n "$res" ] || die "ADR: грамматика: решение пусто: $f"
    printf '%s\t%s\t%s\n' "$id" "$area" "$res"
  done
}

# Предмет контракта для обзора WORK — ЦЕПОЧКА носителей с прецедентом
# (И-19): первая непустая строка секции «## Предмет…» → секция
# «## Обещание и граница» → inline «Предмет:» в строке → фактический H1.
# Реальное описание, не придуманный placeholder. Выдержка — 480 СИМВОЛОВ
# (jq: не байтовый обрыв). H1 с явной пометкой ЧЕРНОВИК сохраняет метку
# «черновик: » у не-заголовочного носителя (обзор не объявляет черновик
# реализованным). Пустой результат — у контракта нет НИ ОДНОГО носителя:
# это настоящая невозможность собрать (отказ брифа), а не непривычный
# заголовок.
# Правило `{ }` в awk глушит действие по умолчанию: печатается ТОЛЬКО строка
# из END — вывод не зависит от того, печатает ли awk непокрытые строки.
_brief_subject() {  # <файл контракта> → предмет (≤480 символов) | пусто
  awk '
    /^# / && title == "" { title = substr($0, 3) }
    /^## Предмет/ { section = 1; next }
    /^## Обещание и граница/ { section = 2; next }
    /^## / { section = 0 }
    section == 1 && NF && subject == "" { subject = $0 }
    section == 2 && NF && promise == "" { promise = $0 }
    inline == "" && match($0, /(^|[[:space:]])Предмет:[[:space:]]*/) { inline = substr($0, RSTART + RLENGTH) }
    { }
    END {
      s = subject != "" ? subject : promise != "" ? promise : inline != "" ? inline : title
      if (s != title && title ~ /ЧЕРНОВИК|Черновик|черновик/) s = "черновик: " s
      print s
    }' "$1" | jq -Rr 'if length > 480 then .[0:479] + "…" else . end'
}

FAST_MAN=""
if [ "$SKIP_TASK" = "0" ]; then
  [ -n "$CONTRACT" ] || die "контракт не указан"
  case "$CONTRACT" in ''|*[!0-9]*) die "номер контракта вне алфавита: $CONTRACT" ;; esac
  TAG="$("$GIT_BIN" -C "$REPO" tag -l "frozen/contracts/$CONTRACT/*" | LC_ALL=C sort -V | tail -n 1)"
  ORIGIN="draft"
  if [ -n "$TAG" ]; then
    # (з) заморозка: путь контракта ВНУТРИ блоба тега — профильный
    # (<contracts>/), корень тега — НЕ фолбэк (Frontier И-1в/И-1г).
    _fz_esc="${WP_C_REL//./\\.}"
    CPATH="$("$GIT_BIN" -C "$REPO" ls-tree --name-only "$TAG" "$WP_C_REL/" | grep -E "^$_fz_esc/${CONTRACT}-[^/]+\.md$" | head -n 1)"
    [ -n "$CPATH" ] || die "заморозка без контракта: $TAG"
    CBYTES="$("$GIT_BIN" -C "$REPO" show "$TAG:$CPATH" 2>&1)"
    ORIGIN="frozen"
  else
    # 258 FAST-TRACK (И9(а)): предмет БЕЗ frozen-контракта начинается по
    # committed карточке формата И1/И4 в своей ветке. Авторитет — regular
    # committed blob карточки на HEAD этой ветки: не --task-file, не ENV, не
    # незакоммиченный текст, не чужая ветка. Проверяются самостоятельная
    # декларация класса, форма карточки и область (base=origin/main,
    # head=однократно зафиксированный HEAD; оба — коммиты, base ≤ head).
    # Обязательная рисковая область (AGENTS.md §5) быстрый класс исключает.
    # Любой промах — прежний отказ «контракт не заморожен», без пака и без
    # манифеста; полный путь (architect/critic/arbiter — черновик) не меняется.
    if [ "$LOGICAL_ROLE" = implementer ]; then
      _ft_lib="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)/lib_fast_track.py"
      _ft_py=""
      for _ft_dir in /usr/bin /bin /usr/local/bin; do
        if [ -f "$_ft_dir/python3" ] && [ -x "$_ft_dir/python3" ]; then _ft_py="$_ft_dir/python3"; break; fi
      done
      [ -r "$_ft_lib" ] && [ -n "$_ft_py" ] || die "контракт не заморожен: $CONTRACT"
      _ft_head="$("$GIT_BIN" -C "$REPO" rev-parse --verify --end-of-options 'HEAD^{commit}' 2>/dev/null || true)"
      _ft_branch="$("$GIT_BIN" -C "$REPO" symbolic-ref --short HEAD 2>/dev/null || true)"
      [ -n "$_ft_head" ] && [ -n "$_ft_branch" ] || die "контракт не заморожен: $CONTRACT"
      case "$_ft_branch" in
        main) : ;;
        "wip/$CONTRACT/"*)
          case "${_ft_branch#"wip/$CONTRACT/"}" in
            orchestrator|architect|critic|implementer|adversary|reviewer|arbiter|implementer-glm) : ;;
            *) die "контракт не заморожен: $CONTRACT" ;;
          esac ;;
        *) die "контракт не заморожен: $CONTRACT" ;;
      esac
      _ft_base="$("$GIT_BIN" -C "$REPO" rev-parse --verify --end-of-options 'origin/main^{commit}' 2>/dev/null || true)"
      [ -n "$_ft_base" ] || die "контракт не заморожен: $CONTRACT"
      _ft_card="$("$_ft_py" -B "$_ft_lib" card-path --repo "$REPO" --head "$_ft_head" --number "$CONTRACT" 2>/dev/null || true)"
      [ -n "$_ft_card" ] || die "контракт не заморожен: $CONTRACT"
      _ft_rc=0
      _ft_verdict="$("$_ft_py" -B "$_ft_lib" admit --repo "$REPO" --card "$_ft_card" --base "$_ft_base" --head "$_ft_head" 2>&1)" || _ft_rc=$?
      [ "$_ft_rc" -eq 0 ] && [ "$_ft_verdict" = "FAST" ] || die "контракт не заморожен: $CONTRACT"
      _ft_blob="$("$GIT_BIN" -C "$REPO" rev-parse --verify --quiet "$_ft_head:$_ft_card" || true)"
      _ft_work="$("$GIT_BIN" -C "$REPO" hash-object -- "$_ft_card")"
      [ -n "$_ft_blob" ] && [ "$_ft_blob" = "$_ft_work" ] || die "контракт не заморожен: $CONTRACT"
      CPATH="$_ft_card"
      CBYTES="$("$GIT_BIN" -C "$REPO" show "$_ft_head:$_ft_card")"
      ORIGIN="fast-track"
      FAST_MAN="card${TAB}${CPATH}${TAB}mandatory${TAB}fast-track:${_ft_blob}:${_ft_base}:${_ft_head}:${_ft_branch}
"
      unset _ft_head _ft_branch _ft_base _ft_card _ft_rc _ft_verdict _ft_blob _ft_work _ft_lib _ft_py _ft_dir
    else
      # И-20: исполнительская стадия судится по ЛОГИЧЕСКОЙ (семейной) роли:
      # специализация исполнительской роли работает по заморозке так же, как
      # семейная (до заморозки — именованный отказ). До заморозки черновик
      # собирают architect/critic/ARBITER — arbiter наравне с ними (095-дельта
      # 1113), остальные роли отказаны.
      case "$LOGICAL_ROLE" in architect|critic|arbiter) ;; *) die "контракт не заморожен: $CONTRACT" ;; esac
      # (д) черновик: только <contracts>/<NNN>-*.md профиля (Frontier И-1а/И-1б).
      CPATH="$(cd "$REPO" && ls "$WP_C_REL"/${CONTRACT}-*.md 2>/dev/null | head -n 1)"
      [ -n "$CPATH" ] || die "черновик контракта не найден: $CONTRACT"
      CBYTES="$(cat "$REPO/$CPATH")"
    fi
  fi
  unset _fz_esc
  ZONES_SEC="$(printf '%s\n' "$CBYTES" | grep '^ЗОНА ' || true)"
  CONTEXT_SEC="$(printf '%s\n' "$CBYTES" | grep '^КОНТЕКСТ:' || true)"
  CONTEXT_SEC="${CONTEXT_SEC}
$(printf '%s\n' "$CBYTES" | awk '/^## Существующее$/{f=1;print;next} /^## /{f=0} f{print}')"
  ZONE_PATHS="$(printf '%s\n' "$ZONES_SEC" | sed -n 's/^ЗОНА [^:]*: //p' | tr ' ' '\n')"
  CTX_MAN="context${TAB}${CPATH}${TAB}mandatory${TAB}${ORIGIN}
zones${TAB}${CPATH}${TAB}mandatory${TAB}${ORIGIN}
"

  if [ -n "$ADRP" ] && [ -d "$REPO/$ADRP" ]; then
    an=0
    while IFS="$TAB" read -r aid aarea ares; do
      [ -z "${aid:-}" ] && continue
      m=0
      rest="$aarea"
      while [ -n "$rest" ]; do
        if [ "$rest" = "${rest%%,*}" ]; then lbl="$rest"; rest=""; else
          lbl="${rest%%,*}"; rest="${rest#*,}"
        fi
        lbl="${lbl#"${lbl%%[! ]*}"}"
        case "$lbl" in
          'роль:'*)
            ar="${lbl#роль:}"
            case "$ar" in orchestrator|architect|critic|implementer|adversary|reviewer|arbiter) ;; *) die "ADR: грамматика: роль $ar" ;; esac
            # И-20: метка роли — по ЛОГИЧЕСКОЙ (семейной) роли: ADR семейной
            # роли выдаётся её специализации; метка чужой семейной роли — нет.
            [ "$ar" = "$LOGICAL_ROLE" ] && m=1 ;;
          *)
            case "$lbl" in ''|*[!A-Za-z0-9._/*?-]*) die "ADR: грамматика: метка $lbl" ;; esac
            for zp in $ZONE_PATHS; do case "$zp" in $lbl) m=1 ;; esac; done ;;
        esac
      done
      [ "$m" = "1" ] || continue
      an=$((an+1)); [ "$an" -le 8 ] || die "зона слишком широкая, режь задание"
      ADR_SEC="${ADR_SEC}ADR: ${aid} :: ${ares}
"
    done < <(_adr_load)
  fi

  if [ -n "$LLP" ] && [ -f "$REPO/$LLP" ]; then
    cnt=0
    while IFS="$TAB" read -r lid glob ltext; do
      [ -z "${lid:-}" ] && continue
      case "$glob" in ''|*[!A-Za-z0-9._/*?-]*) die "уроки: грамматика: $lid" ;; esac
      m=0
      for zp in $ZONE_PATHS; do case "$zp" in $glob) m=1 ;; esac; done
      [ "$m" = "1" ] || continue
      cnt=$((cnt+1)); [ "$cnt" -le 5 ] || break
      LESSONS_SEC="${LESSONS_SEC}LESSON: $lid :: $ltext
"
    done <"$REPO/$LLP"
    LESSONS_MAN="lessons${TAB}${LLP}${TAB}optional${TAB}profile
"
  fi

  if [ "$ROLE" = "reviewer" ]; then
    [ -n "$TASKFILE" ] || die "нет выданного задания: $CONTRACT"
    [ -f "$TASKFILE" ] || die "нет выданного задания: $CONTRACT"
    _hash_sha256_file "$TASKFILE" || die "HASH_TOOL_UNUSABLE: $HASH_TOOL_ERROR"
    TASK_SHA="$HASH_OUT"
    TASK_BYTES="$(cat "$TASKFILE")"
    TASK_SEC="TASK: sha256=$TASK_SHA
$TASK_BYTES"
    TASK_MAN="task${TAB}${TASKFILE}${TAB}mandatory${TAB}taskfile
"
  fi
else
  # (б) бриф (Frontier И-1д): план — <registry>/plan.tsv профиля, карта WORK —
  # контракты <contracts>/*.md профиля; корневые registry/ и contracts/
  # харнеса источниками не являются.
  if [ -f "$REPO/$WP_G_REL/plan.tsv" ]; then
    GOAL_SEC="$(cat "$REPO/$WP_G_REL/plan.tsv")"
  fi
  # ── (И-12-скоуп, А-387; И-17/И-18/И-19) карта WORK: ОБЗОР РАБОТЫ ──
  # Скоуп: plan.tsv есть → его id (вне плана — счётной строкой); plan.tsv НЕТ
  # → ВСЕ контракты (отсутствие реестра ≠ пустая работа: прежнее «план пуст»
  # прятало работу за отсутствием plan.tsv).
  # Статус — ОДИН общий (lib_plan 084, plan_status): бриф не заводит третьей
  # копии статуса. done закрывает предмет; «закрыт без done» — реестр; далее
  # заморожен/номер выдан — предмет ещё открыт.
  # ПРЕДМЕТ — цепочка носителей с прецедентом (см. _brief_subject).
  # Закрытое и вне-планное не заполняют обзор, но и НЕ исчезают молча: их
  # считает счётная строка «WORK: опущено: …» (не молчаливое усечение И-0).
  LIB_PLAN_REGISTRY="$WP_G_REL"
  # shellcheck disable=SC1091
  . "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/lib_plan.sh"
  _plan_ids=""
  [ -f "$REPO/$WP_G_REL/plan.tsv" ] \
    && _plan_ids="$(awk -F'\t' 'NR>1 && $1 ~ /^[0-9]+$/ {print $1}' "$REPO/$WP_G_REL/plan.tsv")" || true
  _closed_count=0; _outside_count=0; _work_lines=""
  for cf in $(LC_ALL=C ls "$REPO/$WP_C_REL"/*.md 2>/dev/null | LC_ALL=C sort); do
    cnum="$(basename "$cf")"; cnum="${cnum%%-*}"
    if [ -f "$REPO/$WP_G_REL/plan.tsv" ] && ! printf '%s\n' "$_plan_ids" | grep -Fxq -- "$cnum"; then
      _outside_count=$((_outside_count + 1)); continue
    fi
    case "$(plan_status "$cnum" "$REPO_ABS")" in
      "$P84_ST_DONE"|"$P84_ST_CLOSED") _closed_count=$((_closed_count + 1)); continue ;;
    esac
    _prefix=""
    if [ -f "$REPO/$WP_G_REL/pauzy.tsv" ] \
      && awk -F'\t' -v id="$cnum" '$1==id {found=1} END {exit !found}' "$REPO/$WP_G_REL/pauzy.tsv"; then
      _prefix="ПАУЗА: "
    fi
    csubj="$(_brief_subject "$cf")" || die "брифинг: не прочитан контракт: $cf"
    [ -n "$csubj" ] || die "брифинг: контракт без предмета: $cf"
    _work_lines="${_work_lines}WORK: ${cnum} :: ${_prefix}${csubj}
"
  done
  WORK_SEC="WORK: опущено: закрытых ${_closed_count}, вне плана ${_outside_count}
${_work_lines}"
  if [ -n "$ADRP" ] && [ -d "$REPO/$ADRP" ]; then
    while IFS="$TAB" read -r aid _aarea ares; do
      [ -z "${aid:-}" ] && continue
      DEC_SEC="${DEC_SEC}ADR: ${aid} :: ${ares}
"
    done < <(_adr_load)
  fi
  HEALTH_SEC="$(printf 'HEALTH: branch=%s dirty=%s' "$HEALTH_BRANCH" "$HEALTH_DIRTY")"
fi

# ── КОНТРАКТ 170: бриф компонента архитектуры в паке задания ────────────────
# Вход: --arch-component id[,id...] — НЕПУСТОЙ список ID через запятую, порядок
# входа сохраняется. Признак применимости — каталог <R>/architecture/ ПРОЕКТА
# (НЕ repoId: профиль есть и у самого харнесса) и кодовый предмет — строка
# «КЛАСС ЗАДАЧИ: кодовый» в ФАКТИЧЕСКИ выбранном контракте (CBYTES). Грамматика
# класса — ОДНА на все двери (scripts/check_architecture_contract.sh,
# arch187_code_subject): маркер «КЛАСС ЗАДАЧИ:» самостоятельной строкой или
# инлайн на строке с идентификатором (180); значение класса — ровно «кодовый»
# или «КОДОВЫЙ» до разделителя (точка, «;», скобка, конец строки) — реальные
# формы: «кодовый.», «КОДОВЫЙ (реализация)», «КОДОВЫЙ; …»; регистр — двумя
# явными формами, БЕЗ -i (кириллица под LC_ALL=C не сворачивается).
# Отказы (rc 1, пустой stdout, до выдачи пака):
#   ARCHITECTURE_NET   — флаг задан, каталога architecture/ нет;
#   ARCH_COMPONENT_ID  — флаг задан, список неконформен (пустая запись, slash,
#                        «..», символ вне [A-Za-z0-9._-]); проверка ДО запуска npm;
#   ARCH_BRIEF_OTKAZ   — npm не отдал бриф (rc≠0 или пустой stdout);
#   ARCH_COMPONENT_NET — флаг НЕ задан, а предмет кодовый и архитектура
#                        ПРИМЕНИМА: каталог architecture/ есть (старое
#                        требование frozen 170/1, любой проект) ЛИБО применим
#                        lock (режим 187а: включённая политика hooks.archBrief И
#                        architecture.lock.json) — в том числе без локальной
#                        копии architecture/: бриф компонента обязателен;
#   ARCH_PIN           — закреплённый pin не конформен грамматике (не полный
#                        40-hex SHA) либо не разрешается в клоне модели
#                        (187 v3; судится до вопроса о флаге).
# Проектная команда (npm из PATH вызывающей стороны) — источник данных
# ПРОЕКТА: её stdout — бриф, её stderr — диагностика отказа (в пак не идёт и
# первой строки stderr не портит: первая строка — именованный отказ).
ARCH_SEC=""
if [ "$KIND" = task ]; then
  _arch_dir="$REPO/architecture"
  # ── КОНТРАКТ 187а: ИСТОЧНИК брифа и КОДОВЫЙ ГЕЙТ — разные признаки ───────
  # (1) ИСТОЧНИК брифа — режим 187а (arch187_scope: включённая профильная
  #     политика hooks.archBrief И pin модели в architecture.lock.json). В режиме 187а
  #     бриф компонента читается из ЗАКРЕПЛЁННОГО коммита модели (exact SHA
  #     пина); локальная architecture/ (устаревшая копия после 167) источником
  #     не является и её отсутствие бриф не отменяет. Вне режима 187а —
  #     прежний контракт 170: локальная architecture/ и `npm run brief`.
  # (2) КОДОВЫЙ ГЕЙТ — класс предмета (arch187_code_subject; грамматика
  #     класса ОДНА на все двери, см. check_architecture_contract.sh). Кодовый
  #     предмет обязан пройти arch187_check_text (строка «АРХИТЕКТУРА:», зоны)
  #     ДО выдачи пака; документальный предмет гейта не получает и прикидываться
  #     кодом не обязан. Инлайн-объявление класса 180 («Идентификатор: … .
  #     КЛАСС ЗАДАЧИ: кодовый (…)») — тот же кодовый предмет.
  _arch187_scope=0
  _arch187_code=0
  _arch187_text=""
  _MT_SCRIPTS="$(cd "$(dirname "$0")" && pwd)"
  [ -f "$_MT_SCRIPTS/check_architecture_contract.sh" ] \
    || ni "нет scripts/check_architecture_contract.sh — грамматика класса предмета недоступна"
  ARCH187_LIB=1
  # shellcheck disable=SC1091
  . "$_MT_SCRIPTS/check_architecture_contract.sh"
  # Класс предмета — по байтам ФАКТИЧЕСКИ выбранного контракта (документная
  # строка «КЛАСС ЗАДАЧИ:» либо инлайн-форма 180 на одной строке с
  # идентификатором). Класс НЕ зависит от режима 187а: документный предмет в
  # pinned scope получает бриф из пина, но гейта архитектуры не получает.
  if printf '%s' "$CBYTES" | arch187_code_subject -; then
    _arch187_code=1
  fi
  # Режим 187а — по профильной политике hooks.archBrief И пину модели.
  # Ошибка профиля (rc 2) — ОТКАЗ с названной причиной: неизвестный профиль
  # не вправе выглядеть как «дверь выключена» (226).
  _scope_rc=0
  arch187_scope "$REPO_ABS" || _scope_rc=$?
  [ "$_scope_rc" -le 1 ] || die "$ARCH187_REFUSAL"
  if [ "$_scope_rc" = 0 ]; then
    _arch187_scope=1
  fi
  # КОНТРАКТ 187 v3, ПРИМЕНИМОСТЬ требования --arch-component: требование
  # применимо при локальном каталоге architecture/ (старое требование frozen
  # 170/1 — любой проект, не сужается одним backend) ЛИБО при применимом
  # lock (режим 187а: включённая политика hooks.archBrief и architecture.lock.json)
  # — в том числе БЕЗ локальной копии architecture/ (её удаление после 167 не
  # переводит проект в legacy). Требование флага и ИСТОЧНИК pinned-brief —
  # РАЗНЫЕ предикаты: источник определяется режимом 187а, применимость —
  # этим предикатом.
  _arch_applicable=0
  if [ -d "$_arch_dir" ] || [ "$_arch187_scope" = "1" ]; then
    _arch_applicable=1
  fi
  if [ "$_arch187_code" = "1" ] && [ "$_arch187_scope" = "1" ]; then
    # Задание судится по ВЫДАННОМУ файлу задания, когда он есть: строка
    # «АРХИТЕКТУРА:» и зоны — свойства задания, а не черновика контракта.
    if [ -n "$TASKFILE" ] && [ -f "$TASKFILE" ]; then
      _arch187_text="$TASKFILE"
    else
      _A187_FILE="$(mktemp 2>/dev/null || true)"
      if [ -n "$_A187_FILE" ] && [ -f "$_A187_FILE" ]; then
        printf '%s' "$CBYTES" > "$_A187_FILE"
        _arch187_text="$_A187_FILE"
      fi
    fi
    # КОНТРАКТ 187 v4: ожидаемый предмет решения владельца для L3 передаёт
    # make_task — аргумент `--contract` (он же обязан совпадать с `SUBJECT=`
    # выданного задания); редакция — HEAD-блоб выбранного профильного контракта.
    arch187_check_text "$_arch187_text" task "$REPO_ABS" "${CONTRACT:-}" "${CPATH:-}" || die "$ARCH187_REFUSAL"
  fi
  if [ "$ARCH_COMPONENT_SET" = "1" ]; then
    if [ "$_arch187_scope" = "1" ]; then
      # Бриф 187а — из ЗАКРЕПЛЁННОГО коммита модели; локальная architecture/
      # (устаревшая копия после 167) источником не является и её отсутствие
      # бриф не отменяет.
      arch187_model_prepare "$REPO_ABS" || die "$ARCH187_REFUSAL"
    else
      [ -d "$_arch_dir" ] || die "ARCHITECTURE_NET: нет каталога architecture/ в проекте: $_arch_dir"
    fi
    case "$ARCH_COMPONENT" in
      ''|,*|*,|*,,*) die "ARCH_COMPONENT_ID: непустой список id через запятую: $ARCH_COMPONENT" ;;
    esac
    # ФОРМАТ ВСЕХ id проверяется ОТДЕЛЬНЫМ циклом ДО первого вызова npm:
    # неконформный список отказывает, ни разу не исполнив проектную команду
    # (её побочные действия не наступают).
    _arch_rest="$ARCH_COMPONENT"
    while [ -n "$_arch_rest" ]; do
      _arch_id="${_arch_rest%%,*}"
      if [ "$_arch_rest" = "$_arch_id" ]; then _arch_rest=""; else _arch_rest="${_arch_rest#*,}"; fi
      case "$_arch_id" in
        ''|[!A-Za-z0-9_]*|*[^A-Za-z0-9._-]*|*..*) die "ARCH_COMPONENT_ID: неконформный id: $_arch_id" ;;
      esac
    done
    # stderr npm — в отдельный файл: в пак идёт только stdout брифа, а первая
    # строка stderr остаётся именованным отказом.
    _NPM_ERR_FILE="$(mktemp 2>/dev/null || true)"
    [ -n "$_NPM_ERR_FILE" ] && [ -f "$_NPM_ERR_FILE" ] || _NPM_ERR_FILE=""
    _NPM_ERR_REDIR="/dev/null"
    [ -n "$_NPM_ERR_FILE" ] && _NPM_ERR_REDIR="$_NPM_ERR_FILE"
    _arch_rest="$ARCH_COMPONENT"
    while [ -n "$_arch_rest" ]; do
      _arch_id="${_arch_rest%%,*}"
      if [ "$_arch_rest" = "$_arch_id" ]; then _arch_rest=""; else _arch_rest="${_arch_rest#*,}"; fi
      # Правила проекта — только ролям, которые их читают (architect/critic/
      # arbiter); implementer/adversary/reviewer получают бриф без них.
      _arch_rules=""
      case "$ROLE" in architect|critic|arbiter) _arch_rules="--with-rules" ;; esac
      _arch_rc=0
      if [ "$_arch187_scope" = "1" ]; then
        # КОНТРАКТ 187а: бриф компонента — из закреплённого коммита модели
        # (`tooling/checks/cli.js brief --compact`); правила — ровно тем ролям,
        # которые их читают (architect/critic/arbiter).
        _arch_rules_flag=0
        [ -n "$_arch_rules" ] && _arch_rules_flag=1
        _arch_text="$(arch187_brief "$_arch_id" "$_arch_rules_flag")" || _arch_rc=$?
        if [ "$_arch_rc" -ne 0 ]; then
          die "ARCH_BRIEF_OTKAZ: $_arch_id (закреплённая модель не отдала бриф)"
        fi
      else
        if [ -n "$_arch_rules" ]; then
          _arch_text="$(npm --prefix "$_arch_dir" run brief -- --compact --with-rules --component "$_arch_id" 2>"$_NPM_ERR_REDIR")" || _arch_rc=$?
        else
          _arch_text="$(npm --prefix "$_arch_dir" run brief -- --compact --component "$_arch_id" 2>"$_NPM_ERR_REDIR")" || _arch_rc=$?
        fi
        if [ "$_arch_rc" -ne 0 ]; then
          _arch_hint="$(awk 'NR==1 { gsub(/[\r\n\t]/, " "); print substr($0, 1, 200) }' "$_NPM_ERR_REDIR" 2>/dev/null || true)"
          if [ -n "$_arch_hint" ]; then
            die "ARCH_BRIEF_OTKAZ: $_arch_id (npm rc=$_arch_rc): $_arch_hint"
          fi
          die "ARCH_BRIEF_OTKAZ: $_arch_id (npm rc=$_arch_rc)"
        fi
      fi
      [ -n "$_arch_text" ] || die "ARCH_BRIEF_OTKAZ: пустой бриф компонента: $_arch_id"
      ARCH_SEC="${ARCH_SEC}COMPONENT: $_arch_id
${_arch_text}
"
    done
  elif [ "$_arch187_code" = "1" ] && [ "$_arch_applicable" = "1" ]; then
    # Кодовый предмет без флага в применимом состоянии — отказ
    # ARCH_COMPONENT_NET (rc 1, пустой stdout, пак не выдаётся), а не
    # успешный пак без брифа. Применимость — каталог architecture/ ИЛИ
    # применимый lock (см. _arch_applicable выше).
    die "ARCH_COMPONENT_NET: требуется --arch-component (кодовый предмет, применимая архитектура)"
  fi
fi

TRACE_MAN="trace${TAB}${TRACE}${TAB}mandatory${TAB}trace
"
pack_body() {
  printf '=== make_task contract=%s role=%s kind=%s ===\n' "${CONTRACT:-none}" "$ROLE" "$KIND"
  printf '=== TRACE ===\n%s\n' "$TRACE_LINE"
  printf '=== MAP ===\n%s' "$MAP_LINES"
  printf '=== RULES ===\n%s' "$RULES_LINES"
  printf '=== REUSE ===\n%s' "$REUSE_LINES"
  [ -z "$ARCH_SEC" ] || printf '=== ARCHITECTURE BRIEF ===\n%s' "$ARCH_SEC"
  if [ -n "$SKILLS" ]; then printf '=== SKILLS ===\n%s' "$SKILLS"; fi
if [ -n "$PROJECT_SEC" ]; then printf '%s' "$PROJECT_SEC"; fi
if [ -n "$ENV_SEC" ]; then printf '%s' "$ENV_SEC"; fi
  if [ "$SKIP_TASK" = "0" ]; then
    printf '=== CONTEXT ===\n%s\n' "$CONTEXT_SEC"
    printf '=== ZONES ===\n%s\n' "$ZONES_SEC"
    if [ -n "$ADR_SEC" ]; then printf '=== ADR ===\n%s' "$ADR_SEC"; fi
    if [ -n "$LESSONS_SEC" ]; then printf '=== LESSONS ===\n%s' "$LESSONS_SEC"; fi
    if [ "$ROLE" = "reviewer" ]; then printf '=== TASK ===\n%s\n' "$TASK_SEC"; fi
  else
    if [ -n "$GOAL_SEC" ]; then printf '=== GOAL ===\n%s\n' "$GOAL_SEC"; fi
    if [ -n "$WORK_SEC" ]; then printf '=== WORK ===\n%s' "$WORK_SEC"; fi
    if [ -n "$DEC_SEC" ]; then printf '=== DECISIONS ===\n%s' "$DEC_SEC"; fi
    printf '=== HEALTH ===\n%s\n' "$HEALTH_SEC"
  fi
}
# Бюджет вклейки брифа: WORK — обзор работы, который может не поместиться
# (мир с сотнями контрактов против капа вклейки — эффективного капа профиля).
# Обязательные секции (MAP/RULES/GOAL/DECISIONS/HEALTH) не усекаются; обзор
# WORK усекается ЯВНО: хвост за бюджетом заменяется строкой остатка, а не
# молчаливым пропуском. Пакет «режь задачу» на этом пути НЕ возникает — кап
# вклейки держится (И-9 не трогается, общий кап — эффективный кап профиля).
# Размер меряется ТЕМ ЖЕ сериализатором, который отдаёт пак (pack_body): второй
# копии раскладки секций нет.
if [ "$KIND" = "brief" ]; then
  _work_lines="$WORK_SEC"; WORK_SEC=""
  _base_bytes="$(pack_body | wc -c | tr -d ' ')"
  _work_bytes="$(printf '=== WORK ===\n' | wc -c | tr -d ' ')"
  _omitted=0; _tail=0
  while IFS= read -r _work_line; do
    [ -n "$_work_line" ] || continue
    _line_bytes="$(printf '%s\n' "$_work_line" | wc -c | tr -d ' ')"
    if [ "$_tail" = 0 ] && [ "$((_base_bytes + _work_bytes + _line_bytes))" -le "$WORK_CAP" ]; then
      WORK_SEC="${WORK_SEC}${_work_line}
"
      _work_bytes=$((_work_bytes + _line_bytes))
    else
      _tail=1; _omitted=$((_omitted + 1))
    fi
  done <<< "$_work_lines"
  if [ "$_omitted" -gt 0 ]; then
    WORK_SEC="${WORK_SEC}WORK: за бюджетом брифа: ${_omitted} строк; полный план и контракты — по MAP
"
  fi
fi
VK="$(pack_body | wc -c | tr -d ' ')"
[ "$VK" -le "$MAX" ] || die "режь задачу: $VK > $MAX"
MAN_BODY="=== MANIFEST ===
${FAST_MAN}${MAP_MAN}${CTX_MAN}${ADR_MAN}${LESSONS_MAN}${TASK_MAN}${TRACE_MAN}"
# КОНТРАКТ 161a: манифест пака живёт во ВНЕШНЕМ state проекта — вне чекаута
# и его .git (живой main и его индекс не меняются). Тот же каталог читает
# spawn_agent ДО создания worktree. Запись идёт ДО печати пака: пак на
# stdout означает готовый манифест. База state — постоянная (scripts/
# lib_agent_state.sh; внутри checkout'а проекта или его .git — отказ), ключ —
# общий .git проекта,
# посчитанный доверенным sha256 (не результатом инструмента из PATH).
#
# Legacy-flow (make_task --repo <main checkout> проекта) сохраняет
# размещение 095 (<repo>/.omp/context/<NNN>.tsv) — его ждёт дверь 095
# (замороженная клетка red_dver_spawn_manifest.sh) и поток станции; во
# внешнее state в этом flow манифест НЕ дублируется. Вход 161a (проектный
# worktree) в checkout не пишет вовсе: рабочее дерево остаётся чистым.
if [ "$KIND" = "task" ] && [ -n "$CONTRACT" ]; then
  _man_num="$(printf '%03d' "$((10#$CONTRACT))")"
  if [ "$_PACK_FROM_WORKTREE" = "1" ]; then
    # Каталог манифеста — по КАНОНИЧЕСКОМУ пути (ссылка внутрь checkout'а
    # проекта или его .git отвергнута ещё на _project_state_prepare) и
    # повторно канонизируется ПОСЛЕ создания: свойство «каталог манифеста
    # вне checkout'а и его .git» проверяется на ИТОГОВОМ пути.
    _man_dir="$PROJECT_STATE_CONTEXT_CANON"
    mkdir -p "$_man_dir" || die "внешнее state проекта не создать: $_man_dir"
    _man_dir="$(_state_path_canonical "$_man_dir")" \
      || die "STATE_PATH_UNRESOLVABLE: каталог манифеста неразрешим: $_man_dir"
    _state_base_is_safe "$REPO_ABS" "$_man_dir" \
      || die "TMPDIR_INSIDE_MAIN: каталог манифеста внутри checkout проекта или его .git: $_man_dir"   # имя отказа — класс, база теперь постоянная (234)
    _man_file="$_man_dir/$_man_num.tsv"
    # Файл манифеста — тоже элемент пути: подложенная ссылка (в том числе на
    # каталог чужого checkout) удаляется КАК ССЫЛКА — цель не трогается, —
    # а запись идёт с noclobber: файл, подложенный после удаления, приводит к
    # отказу, а не к записи по ссылке.
    rm -f "$_man_file" || die "файл манифеста не удалить: $_man_file"
    ( set -C; printf '%s\n' "$MAN_BODY" >"$_man_file" ) \
      || die "манифест пака не записан: $_man_file"
  else
    mkdir -p "$REPO/.omp/context" || die "каталог манифеста не создать: $REPO/.omp/context"
    _man_file="$REPO/.omp/context/$_man_num.tsv"
    printf '%s\n' "$MAN_BODY" >"$_man_file" || die "манифест пака не записан: $_man_file"
  fi
fi
pack_body
printf '%s' "$MAN_BODY"
printf '=== BUDGET ===\nBUDGET: vklejka=%s/%s\n' "$VK" "$MAX"