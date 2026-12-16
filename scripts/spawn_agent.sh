#!/usr/bin/env bash
# Барьер спавна (контракт 016, срез 2): ветка wip/<NNN>/<автор> + worktree ВНЕ стерегомого дерева.
#
# Зачем: без явного спавна агент коммитит прямо в HEAD общего дерева, и судья зон судит историю
# задним числом — предмет «выход за зону» ловится ПОСЛЕ ухода в main, откат стоит force-push'а.
# Прецедент 0171f1b: «14 worktree все подписаны reviewer» — общий дефолт user.name размывал
# identity на всех ветках; изоляция worktree должна закрываться явной identity (Н-61/А-25).
#
# КОНТРАКТ ВЫХОДА (stdout, машинно-читаемо, ровно две строки):
#   WORKTREE=<абсолютный путь к worktree>
#   BRANCH=wip/<NNN>/<автор>
# ОРКЕСТРАТОР вставляет WORKTREE в задание субагента ДО спавна (контракт §6.2а); никакого
# другого выхода скрипт не печатает.
#
# ОТКАЗЫ rc 1 (поимённо, документированы в контракте):
#   * контракт 161a: слой проекта (HARNESS_PROJECT_LAYER_ROOT) из чужого
#     git-проекта → «LAYER_FOREIGN: слой проекта из чужого git-проекта» —
#     ДО любых сверок и ДО создания ветки/worktree;
#   * контракт 161a: внешнее state — TMPDIR_UNAVAILABLE (база непригодна; имя
#     отказа — устоявшийся класс, сама база с 234 постоянная
#     (scripts/lib_agent_state.sh), TMPDIR — только скратч),
#     TMPDIR_INSIDE_MAIN (база state или ИТОГОВЫЙ каталог манифеста, с учётом
#     компонента dev-harness-project-state, каталога ключа и context, лежит
#     внутри checkout'а проекта или его общего .git),
#     STATE_PATH_UNRESOLVABLE (каталог манифеста неразрешим),
#     MANIFEST_LINK_UNSAFE (файл манифеста — символьная ссылка),
#     HASH_TOOL_UNUSABLE (инструмент sha256 непригоден) — все ДО чтения
#     манифеста, ветки и worktree, stdout пуст, ветка и worktree не создаются;
#   * контракт 095 (И-15): нет манифеста пака → «нет манифеста make_task: N»;
#   * контракт 023 (ii): `--nnn N` без живого refs/tags/id/CONTRACT/N →
#     «номер N не выдан — спавн мимо реестра»;
#   * контракт 023 (ii): DUAL-CONTROL провален (нет тега на origin / нет строки
#     манифеста / sha разошёлся) → «тег N не выдан авторитетом»;
#   * контракт 023 (ii): origin недоступен → «авторитет недоступен» (fail-closed,
#     сетевой сбой не есть санкция; имя ОТДЕЛЬНОЕ от «не выдан авторитетом»);
#   * живая ветка wip/<NNN>/<автор> уже есть в refs/heads/;
#   * контракт 016 (явный recovery): --recover-missing — RECOVERY_LIVE (каталог
#     или его регистрация живы), RECOVERY_BRANCH_MISSING (ветки нет),
#     RECOVERY_NOT_REGISTERED (ветка не зарегистрирована как worktree),
#     RECOVERY_ADD_FAILED (git worktree add отказал);
#   * путь worktree оказался ВНУТРИ стерегомого дерева (корень репо);
#   * вызов вне корня репозитория git;
#   * HEAD репо не main.
#
# АТОМАРНОСТЬ. Ветка+worktree одной транзакцией: если worktree add отказывает после создания
# ветки, ветка удаляется. Если git отказывает сразу — никаких побочных эффектов.
#
# IDENTITY. Все git-вызовы идут с явным -c user.name/-c user.email (Н-61/А-25). Канарейка
# И-5 проверяет grep'ом эту строку по всему scripts/.
#
# Коды возврата: 0 — спавн успешен (WORKTREE + BRANCH на stdout), 1 — именованный отказ,
# 2 — нечем проверить (нет git, не репозиторий, не HEAD).

set -euo pipefail

unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE GIT_OBJECT_DIRECTORY \
      GIT_ALTERNATE_OBJECT_DIRECTORIES GIT_TEMPLATE_DIR GIT_CEILING_DIRECTORIES \
      GIT_COMMON_DIR \
      GIT_LITERAL_PATHSPECS GIT_GLOB_PATHSPECS GIT_NOGLOB_PATHSPECS GIT_ICASE_PATHSPECS
export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null

SELF_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

usage() {
  cat >&2 <<USAGE
использование: spawn_agent.sh --author <имя> [--nnn <номер>] [--root <каталог>] [--recover-missing]

Аргументы:
  --author ИМЯ     имя автора (user.name), обязательно
  --nnn НОМЕР      номер артефакта (3 цифры). По умолчанию — следующий свободный.
  --root КАТАЛОГ   корень репозитория. По умолчанию — текущий.
  --recover-missing  ЯВНАЯ операция: восстановить рабочий каталог ветки, чей
                    каталог утрачен. Ветка берётся из её фактического tip (не
                    main), регистрация worktree обязана отсутствовать физически.
                    Ничего не удаляется, ветка не пересоздаётся. Обычный спавн
                    на существующей ветке по-прежнему отказывает.

Контракт: печатает WORKTREE=<путь> и BRANCH=wip/<NNN>/<автор> на stdout, rc 0.
USAGE
  exit 1
}

author=""
nnn=""
root_arg=""
recover=0
while [ "$#" -gt 0 ]; do
  case "$1" in
    --author) author="${2:?}"; shift 2 ;;
    --nnn)    nnn="${2:?}"; shift 2 ;;
    --root)   root_arg="${2:?}"; shift 2 ;;
    --recover-missing) recover=1; shift ;;
    --help|-h) usage ;;
    *)        printf 'spawn_agent: неизвестный аргумент: %s\n' "$1" >&2; usage ;;
  esac
done

[ -n "$author" ] || { printf 'spawn_agent: --author обязателен\n' >&2; usage; }

command -v git >/dev/null 2>&1 || { printf 'NOT_IMPLEMENTED: нет git\n' >&2; exit 2; }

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
[ -n "$GIT_BIN" ] \
  || { printf 'NOT_IMPLEMENTED: нет git в доверенных системных каталогах\n' >&2; exit 2; }

# ── ДОВЕРЕННЫЙ SHA-256 ─────────────────────────────────────────────────────
# Идентичность внешнего state нельзя строить на результате `sha256sum`, найденной
# в PATH вызывающей стороны: подмена с корректным 64-hex склеила бы два разных
# проекта (адверсарий 161 r2). Поэтому вывод инструмента из PATH проверяется
# ТОЛЬКО на rc и форме (сбойный/нестандартный инструмент — отказ), а значение
# ключа берётся из системного инструмента закрытого списка каталогов.
# Сбой инструмента отказывает ДО чтения манифеста, ветки и worktree.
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
[ -n "$HASH_TRUSTED_SHA256SUM" ] \
  || { printf 'NOT_IMPLEMENTED: нет sha256sum в доверенных системных каталогах\n' >&2; exit 2; }
HASH_CALLER_SHA256SUM="$(type -P sha256sum 2>/dev/null || true)"
[ -n "$HASH_CALLER_SHA256SUM" ] && [ -x "$HASH_CALLER_SHA256SUM" ] \
  || { printf 'NOT_IMPLEMENTED: нет sha256sum\n' >&2; exit 2; }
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
_hash_sha256_text "" \
  || { printf 'ОТКАЗ: HASH_TOOL_UNUSABLE: %s\n' "$HASH_TOOL_ERROR" >&2; exit 1; }

# Канонический корень. Если не задан — cwd.
if [ -z "$root_arg" ]; then
  ROOT="$(pwd -P 2>/dev/null || pwd)"
else
  ROOT="$(cd "$root_arg" 2>/dev/null && pwd -P 2>/dev/null)" || {
    printf 'NOT_IMPLEMENTED: %s не каталог\n' "$root_arg" >&2; exit 2; }
fi
"$GIT_BIN" -C "$ROOT" rev-parse --git-dir >/dev/null 2>&1 \
  || { printf 'NOT_IMPLEMENTED: %s не репозиторий git\n' "$ROOT" >&2; exit 2; }
"$GIT_BIN" -C "$ROOT" rev-parse --verify HEAD >/dev/null 2>&1 \
  || { printf 'NOT_IMPLEMENTED: в %s нет ни одного коммита\n' "$ROOT" >&2; exit 2; }

# HEAD обязан быть main. wip/* ответвляются от main, и если HEAD смотрит мимо — спавн мимо
# границы, контракт это именует.
current_head="$("$GIT_BIN" -C "$ROOT" rev-parse --abbrev-ref HEAD)"
if [ "$current_head" != "main" ]; then
  printf 'ОТКАЗ: HEAD не main (текущая ветка: %s) — спавн wip/* только от main\n' "$current_head" >&2
  exit 1
fi
# Все git-вызовы ниже идут с явным `-c user.name/-c user.email` (Н-61/А-25). Канарейка
# И-5 проверяет grep'ом эту строку по всему scripts/.
g() {
  "$GIT_BIN" -C "$ROOT" \
    -c user.name=implementer \
    -c user.email=implementer@dev-harness.local \
    -c commit.gpgsign=false \
    "$@"
}

# [235] ДОПУСК ЗАКРЫТИЯ (контракт 235 «ZAKRYT-SPAWN», И4): спавн по закрытому
# номеру не начинается. Проверка идёт ДО ноги И-15 (095) и ДО сверок 023
# (тег/реестр/dual-control), ДО создания ветки и worktree и ДО печати пина:
# отказ не оставляет ни ветки, ни worktree, ни записей. Общая дверь — та же,
# что у прочих входов (scripts/check_closed_subject.sh); своего читателя
# спавн не заводит.
#
# Дверь закрытия читает реестр ТОТ ЖЕ резолвером (next_id.sh →
# profile_resolver.sh), а резолвер требует на диске объявленный ci.workflow.
# Поэтому на время вызова двери создаётся тот же временный placeholder, что и
# в сборщике пака (scripts/make_task.sh), и снимается сразу после вызова:
# вердикт реестра закрытия и вердикт профиля спавна (103; Рв96-14 — резолвер
# зовётся на дереве как есть) не расходятся, а в дереве проекта после вызова
# не остаётся ни байта.
_closed_cw_placeholder=""
_closed_cw_cleanup() {
  if [ -n "${_closed_cw_placeholder:-}" ] && [ -e "$ROOT/$_closed_cw_placeholder" ]; then
    rm -f "$ROOT/$_closed_cw_placeholder" 2>/dev/null || true
  fi
  _closed_cw_placeholder=""
}
trap '_closed_cw_cleanup' EXIT
_closed_gate_check() {  # <NNN> — общая дверь закрытия; отказ ДО любых эффектов
  local n="$1" cw cw_dir
  # Общая дверь — сосед по расположению (пин по установке); если соседа нет
  # (спавн запущен копией вне своей scripts/) — сосед берётся из репозитория
  # рабочего каталога, как у соседа next_id.sh. Соседа нет — нечем проверить
  # (rc 2), а не тихий пропуск.
  _closed_gate="$SELF_DIR/check_closed_subject.sh"
  if [ ! -r "$_closed_gate" ]; then
    _closed_top="$(git rev-parse --show-toplevel 2>/dev/null)" || _closed_top=''
    [ -n "$_closed_top" ] && [ -r "$_closed_top/scripts/check_closed_subject.sh" ] \
      && _closed_gate="$_closed_top/scripts/check_closed_subject.sh"
  fi
  [ -r "$_closed_gate" ] || { printf 'NOT_IMPLEMENTED: нет общей двери закрытия предмета\n' >&2; exit 2; }
  # Временный placeholder объявленного ci.workflow — только если каталог для
  # него УЖЕ есть (никаких mkdir: в дереве проекта не появляется новых
  # каталогов). Файл пустой и снимается сразу после вызова двери.
  cw="$(jq -r '.ci.workflow // empty' "$ROOT/harness.project.json" 2>/dev/null || true)"
  if [ -n "$cw" ] && [ ! -e "$ROOT/$cw" ]; then
    cw_dir="$(dirname "$ROOT/$cw")"
    case "$cw" in
      /*|*../*) cw='' ;;
      *) [ -d "$cw_dir" ] || cw='' ;;
    esac
    if [ -n "$cw" ]; then
      : > "$ROOT/$cw" 2>/dev/null || cw=''
      [ -n "$cw" ] && _closed_cw_placeholder="$cw"
    fi
  fi
  _closed_rc=0
  _closed_out="$(bash "$_closed_gate" --repo "$ROOT" --subject "$n" 2>&1)" || _closed_rc=$?
  _closed_cw_cleanup
  # Ответ двери — поимённо, и ЛЮБОЙ ненулевой ответ закрывает спавн ДО
  # ветки/worktree/печати пина (И4/И6): «закрыт» (PREDMET_ZAKRYT) отменяет
  # спавн; «профиль не удостоверен» (PROFIL_NEDOSTUPEN) и «реестр не
  # удостоверен» (REESTR_ZAKRYTIJ_NEDOSTUPEN) — дверь не может ответить ни
  # «закрыт», ни «открыт», а неудостоверенное НЕ есть отсутствующее
  # (И1/И2, модель угроз): предмет в работу не идёт. Прежние
  # отказы (манифест/дуал-контроль/изоляция) по открытым номерам остаются в
  # силе (И6). Прочие ответы (дверь сломана) — fail-closed.
  _closed_line="$(printf '%s\n' "$_closed_out" | tail -n 1)"
  # Префикс кода ответа (1:) — у КАЖДОЙ альтернативы отдельно: в case список
  # «a|b|c» префикс относится только к первой альтернативе.
  case "${_closed_rc}:$_closed_line" in
    0:*) return 0 ;;
    1:'ОТКАЗ: PROFIL_NEDOSTUPEN:'*|1:'ОТКАЗ: REESTR_ZAKRYTIJ_NEDOSTUPEN:'*|1:'ОТКАЗ: PREDMET_ZAKRYT:'*) printf '%s\n' "$_closed_line" >&2; exit 1 ;;
    *) printf '%s\n' "$_closed_out" >&2; exit 1 ;;
  esac
}

# ── КОНТРАКТ 161a: слой проекта — СВОЙ git-проект целевого корня ──────────
# Профиль и реестр dual-control определяются проектом ЦЕЛЕВОГО корня, а не
# HARNESS_PROJECT_LAYER_ROOT станции или другого проекта. Конфликт слоёв
# (корень слоя — чужой git-проект с собственным репо-слоем профиля
# harness.project.json) — именованный отказ LAYER_FOREIGN ДО любых сверок и
# ДО создания ветки/worktree. Слой-клон 054 (корень без репо-слоя профиля) —
# не «другой проект»: прежнее поведение сохранено. Тот же git-проект
# (main ↔ его worktree) — не конфликт.
#
# Внешнее state проекта: каталог ВНЕ чекаута и его .git, общий с make_task
# (вызов из project-worktree). Ключ — общий .git проекта: один и тот же
# проект даёт один и тот же каталог из worktree и из main.
_git_common_dir() {  # <корень> — канонический общий .git проекта ("" — не git-репозиторий)
  local c
  c="$("$GIT_BIN" -C "$1" rev-parse --git-common-dir 2>/dev/null || true)"
  [ -n "$c" ] || return 0
  case "$c" in /*) ;; *) c="$1/$c" ;; esac
  ( cd "$c" 2>/dev/null && pwd -P 2>/dev/null ) || c=""
  printf '%s' "$c"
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
# в любом из них уводит чтение манифеста в checkout проекта или его .git.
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
  # них ведёт чтение манифеста в checkout проекта или его .git. Итоговый
  # каталог канонизируется ДО чтения манифеста, ветки и worktree — отказ
  # наступает до любого побочного эффекта.
  PROJECT_STATE_CONTEXT="$PROJECT_STATE_DIR/context"
  canon="$(_state_path_canonical "$PROJECT_STATE_CONTEXT")" || {
    PROJECT_STATE_ERROR="STATE_PATH_UNRESOLVABLE: каталог манифеста неразрешим: $PROJECT_STATE_CONTEXT"; return 1; }
  _state_base_is_safe "$root" "$canon" || {
    PROJECT_STATE_ERROR="TMPDIR_INSIDE_MAIN: каталог манифеста внутри checkout проекта или его .git: $canon"; return 1; }
  PROJECT_STATE_CONTEXT_CANON="$canon"
}
if [ -r "$ROOT/harness.project.json" ]; then
  _sl_root="${HARNESS_PROJECT_LAYER_ROOT:-$ROOT}"
  _sl_root_abs="$(cd "$_sl_root" 2>/dev/null && pwd -P 2>/dev/null || true)"
  if [ -n "$_sl_root_abs" ] && [ "$_sl_root_abs" != "$ROOT" ]; then
    _sl_repo="$(_git_common_dir "$ROOT")"
    _sl_layer="$(_git_common_dir "$_sl_root_abs")"
    if [ -n "$_sl_repo" ] && [ -n "$_sl_layer" ] && [ "$_sl_layer" != "$_sl_repo" ] \
       && [ -f "$_sl_root_abs/harness.project.json" ]; then
      printf 'ОТКАЗ: LAYER_FOREIGN: слой проекта из чужого git-проекта: %s (целевой проект: %s)\n' \
        "$_sl_root_abs" "$ROOT" >&2
      exit 1
    fi
  fi
fi

# Внешнее state готовится ДО чтения манифеста, ветки и worktree: канонический
# постоянной базы вне checkout'а проекта и его .git, ключ — общий .git через доверенный
# sha256. Тот же каталог пишет make_task из project-worktree.
_project_state_prepare "$ROOT" \
  || { printf 'ОТКАЗ: %s\n' "$PROJECT_STATE_ERROR" >&2; exit 1; }

# И-15 (095, Решение 5): ОБЯЗАТЕЛЬНОСТЬ пака на двери — общий гейт для обеих
# ветвей (явный --nnn И авто-режим). Нога стоит В НАЧАЛЕ своей ветви: для
# явного --nnn — ДО сверок 023 (тег/реестр), чтобы отказ «нет манифеста
# make_task» имел приоритет над «номер N не выдан» / «тег N не выдан
# авторитетом»; для авто-режима — в самом конце ветви, сразу после
# разрешения номера (auto-номер определяется for-each-ref в ветке).
# Файл манифеста make_task обязан существовать и не быть пустым; иначе —
# rc 1 «ОТКАЗ: нет манифеста make_task: <NNN>» (II-3 дословно; класс
# MANIFEST_MISSING контракта 161a — грамматику фразы несёт модель
# fixtures/context_pack_095/model/dver_spawn.sh, поэтому фраза дословна).
# После построенного пака манифест-файл живёт и нога не отказывает. (И-15-скоуп)
# нога правит спавны живого дерева харнеса (А-385): маркер —
# harness.project.json, якорь репо-слоя профиля 054; toy-миры чужих батарей
# (016/019/023: make_repo — один пустой коммит) его не несут — там нога
# молчит, отказы 023 дословно.
i15_gate() {
  local p="$1" mf
  if [ -r "$ROOT/harness.project.json" ]; then
    # КОНТРАКТ 161a: манифест пака — во внешнем state проекта (вне чекаута и
    # его .git); тот же каталог, куда пишет make_task из project-worktree.
    # Читается КАНОНИЧЕСКИЙ каталог (ссылка в компоненте пути уже отвергнута
    # на _project_state_prepare), а сам файл манифеста не принимается, если он
    # символьная ссылка: дверь не читает манифест через ссылку.
    mf="${PROJECT_STATE_CONTEXT_CANON:-$PROJECT_STATE_DIR/context}/$p.tsv"
    if [ -L "$mf" ]; then
      printf 'ОТКАЗ: MANIFEST_LINK_UNSAFE: файл манифеста — символьная ссылка: %s\n' "$mf" >&2
      exit 1
    fi
    if [ ! -s "$mf" ]; then
      # Устаревшее размещение манифеста (095: <root>/.omp/context/<NNN>.tsv) —
      # ЧИТАЕТСЯ (пак, собранный прежней сборкой), но не создаётся.
      mf="$ROOT/.omp/context/$p.tsv"
      if [ ! -s "$mf" ]; then
        printf 'ОТКАЗ: нет манифеста make_task: %s\n' "$p" >&2
        exit 1
      fi
    fi
    # 258 FAST-TRACK (И9(б)): ПРОИСХОЖДЕНИЕ карточки. Манифест make_task
    # несёт строку card<путь><mandatory><fast-track:<blob>:<B>:<H>:<ветка>>;
    # путь, blob, B, H и ветка повторно сверяются с committed tip исходной
    # ветки, а карточка сама обязана быть быстрой и пройти область. Прежние
    # frozen-манифесты (без строки card) остаются совместимы: наличие любого
    # старого TSV само по себе быстрый маршрут НЕ открывает.
    _ft_spawn_admit "$p" "$mf"
  fi
}

# Проверка происхождения карточки по манифесту (И9(б)). Пусто в _ft_spawn_head —
# быстрый маршрут не заявлен (прежний путь); sha — commit, на котором
# закрепляется ветка спавна. Промах — именованный отказ, ветка и worktree не
# создаются.
_ft_spawn_head=""
_ft_spawn_admit() {  # <NNN> <файл манифеста>
  local number="$1" manifest="$2" rc=0 out="" py=""
  if [ ! -r "$SELF_DIR/lib_fast_track.py" ]; then
    printf 'ОТКАЗ: контракт не заморожен: %s\n' "$number" >&2
    exit 1
  fi
  # python3 — из закрытого списка доверенных системных каталогов: подмена
  # интерпретатора из PATH подделала бы происхождение карточки.
  for py in /usr/bin /bin /usr/local/bin; do
    if [ -f "$py/python3" ] && [ -x "$py/python3" ]; then py="$py/python3"; break; fi
  done
  case "$py" in /*) : ;; *) printf 'ОТКАЗ: контракт не заморожен: %s\n' "$number" >&2; exit 1 ;; esac
  out="$("$py" -B "$SELF_DIR/lib_fast_track.py" spawn-admit --repo "$ROOT" \
         --manifest "$manifest" --number "$number" 2>&1)" || rc=$?
  if [ "$rc" -ne 0 ]; then
    printf 'ОТКАЗ: контракт не заморожен: %s\n' "$number" >&2
    exit 1
  fi
  case "$out" in
    NO_FAST) _ft_spawn_head="" ;;
    *) _ft_spawn_head="$out" ;;
  esac
}

# Номер артефакта. CLI-вызов next_id — он не экспортирует функцию как библиотеку (только
# parse_artifact_basename); подмножество контракта next_id используется через subprocess.
# Номер артефакта — следующий свободный в refs/heads/wip/*. Локальная нумерация: номера
# spawn_agent не пересекаются с contracts/* и существуют только в пределах дерева, где
# спавнятся. Это выделено из next_id, который выдаёт номера для классов (PLAN, VERDICT, ADR),
# а wip/<NNN> — собственный класс, лежащий вне реестра артефактов.
# ── КОНТРАКТ 023, ВЕТВЬ (ii): ГЕЙТ ЯВНОГО НОМЕРА ─────────────────────────────
# `--nnn N` требует живого refs/tags/id/CONTRACT/N (show-ref --verify) И ПРОВЕНАНС =
# DUAL-CONTROL — та же верификация, что условие 3 двери (iii): три якоря ВМЕСТЕ:
#   (а) тот же тег достижим на origin (ls-remote точного имени) непуст, даёт <sha-origin>;
#   (б) манифест registry/contracts.tsv по ЖИВОЙ шапке refs/heads/main НА origin несёт
#       строку «N → <tag-object-sha>»;
#   (в) sha-origin == sha-манифеста.
# Self-mint и агентский origin-push без манифеста открывают спавну любую дверь не хуже,
# чем draft-пуску (Б6). Отказы rc 1 именованные:
#   * «номер N не выдан — спавн мимо реестра» — тега нет вовсе;
#   * «тег N не выдан авторитетом» — тег не на origin ИЛИ строки манифеста нет
#     ИЛИ sha разошёлся;
#   * «авторитет недоступен» — origin не отвечает/не настроен (fail-closed,
#     обрыв сети НЕ открывает дверь; имя отдельное от «не выдан авторитетом»).
# Место: ПОСЛЕ разбора аргументов и HEAD-main, ДО локальной нумерации wip/*.
# Спавн БЕЗ `--nnn` не меняется: локальная нумерация wip/* живёт (пробные
# и служебные спавны легитимны).
# ДЕФЕКТ-ПРИЧИНА НУЛЕВОЙ НУМЕРАЦИИ (пост-доне фикс-пакет 016): g() вызывался в строке ~108
# ДО определения (был ниже, в теле транзакции) — bash маскировал неизвестную `g` молча,
# цикл по for-each-ref уходил пустым, max_nnn оставался 0, и каждый следующий спавн
# получал wip/001. Подъём `g()` сюда закрывает этот дефект.
if [ -n "$nnn" ]; then
  nnn_padded_gate="$(printf '%03d' "$((10#$nnn))")"
  # [235] ДОПУСК ЗАКРЫТИЯ (контракт 235 «ZAKRYT-SPAWN», И4): спавн по закрытому
  # номеру не начинается. Проверка идёт ДО ноги И-15 и ДО сверок 023
  # (тег/реестр/dual-control), ДО создания ветки и worktree и ДО печати пина:
  # отказ не оставляет ни ветки, ни worktree, ни записей. Номер — канонический
  # трёхзначный (прежняя нормация номера: 10# без октального сдвига), как его
  # дальше судит сама дверь.
  _closed_gate_check "$nnn_padded_gate"
  # И-15 — нога стоит ДО «1. тег жив локально», чтобы «нет манифеста make_task»
  # имел приоритет над отказами 023 (тег/реестр/dual-control).
  i15_gate "$nnn_padded_gate"
  # 1. тег жив локально
  if ! "$GIT_BIN" -C "$ROOT" show-ref --verify --quiet "refs/tags/id/CONTRACT/$nnn_padded_gate"; then
    printf 'ОТКАЗ: номер %s не выдан — спавн мимо реестра (тег id/CONTRACT/%s отсутствует)\n' "$nnn_padded_gate" "$nnn_padded_gate" >&2
    exit 1
  fi
  # КОНТРАКТ 103 (Frontier И-3): путь манифеста dual-control — из эффективного
  # workflowPaths.registry проекта --root, не зашитый реестр харнеса.
  # Рв96-2: ЕДИНСТВЕННЫЙ источник merge-логики — scripts/profile_resolver.sh
  # (Предмет 103: второй резолвер запрещён): слой проекта ищется по
  # HARNESS_PROJECT_LAYER_ROOT (умолчание — сам --root, как у make_task), а не
  # под $ROOT. Рв96-14: placeholder ci.workflow НЕ создаётся — резолвер зовётся
  # на дереве как есть (чтение, без записи в дерево проекта), его отказ
  # печатается дословно. Маркер профиля —
  # harness.project.json (тот же якорь, что у ноги И-15): репо без профиля
  # (toy-миры 016/023) держит harness-layout «registry» — грамматика строки
  # и membership-сверка 2а/2б/2в не меняются; фраза 3б несёт фактический путь.
  MANIFEST_REG="registry"
  if [ -r "$ROOT/harness.project.json" ]; then
    command -v jq >/dev/null 2>&1 \
      || { printf 'NOT_IMPLEMENTED: нет jq\n' >&2; exit 2; }
    _sp_resolver="$SELF_DIR/profile_resolver.sh"
    [ -x "$_sp_resolver" ] \
      || { printf 'NOT_IMPLEMENTED: нет profile_resolver.sh: %s\n' "$_sp_resolver" >&2; exit 2; }
    _sp_err="$(mktemp)"
    if ! _sp_merged="$(HARNESS_PROJECT_LAYER_ROOT="${HARNESS_PROJECT_LAYER_ROOT:-$ROOT}" "$_sp_resolver" --repo "$ROOT" 2>"$_sp_err")"; then
      _sp_reason="$(cat "$_sp_err" 2>/dev/null || true)"
      rm -f "$_sp_err"
      printf 'ОТКАЗ: %s\n' "${_sp_reason#profile ОТКАЗ: }" >&2
      exit 1
    fi
    rm -f "$_sp_err"
    MANIFEST_REG="$(printf '%s' "$_sp_merged" | jq -r '.workflowPaths.registry.value // empty')"
    unset _sp_merged _sp_resolver _sp_err _sp_reason
    [ -n "$MANIFEST_REG" ] || { printf 'ОТКАЗ: профиль без workflowPaths.registry\n' >&2; exit 1; }
  fi
  MANIFEST_PATH="${MANIFEST_REG}/contracts.tsv"
  # 2. dual-control. ls-remote/fetch/cat-file могут отказать (сеть/объект); весь блок — в subshell
  # с set +e (set -e внешнего скрипта не должен убивать прогон при сетевом сбое — контракт 023
  # именует это fail-closed «авторитет недоступен»).
  dual_result="$(
    set +e
    ROOT="$ROOT" nnn_padded_gate="$nnn_padded_gate" MANIFEST_PATH="$MANIFEST_PATH" \
    GIT_BIN="$GIT_BIN" bash -c '
      ROOT="$1"; nnn_padded_gate="$2"; MANIFEST_PATH="$3"; GIT_BIN="$4"
      export ROOT nnn_padded_gate MANIFEST_PATH GIT_BIN
      # 2а. ls-remote origin по обоим пространствам имён тегов номера NNN:
      # id/CONTRACT/<NNN> (минт, якорь dual-control, 023) и frozen/contracts/<NNN>/*
      # (заморозка, 036-г5б). Строка реестра санкционирована, если её sha совпал с
      # tag-object-sha ЛЮБОГО из этих тегов на origin (membership вместо одного
      # одно-sha-сравнения; регресс А-198). Anchor 2а: минт-тег id/CONTRACT/<NNN>
      # обязан жить на origin — freeze_contract минт-тег не удаляет; его отсутствие
      # на origin трактуется как MISSING|tag (fail-closed; не молчаливо).
      # Peeled-строки ^{} (sha коммита, на который указывает аннотированный тег) исключаем:
      # в membership идёт tag-object-sha (sha самого аннотированного тега с tagger/
      # временем/сообщением). Фильтр — grep -v по '}' (peeled-refname кончается на
      # ^{}, sha — hex без '}').
      mint_out="$("$GIT_BIN" -C "$ROOT" ls-remote "origin" "refs/tags/id/CONTRACT/$nnn_padded_gate" 2>/dev/null)"
      mint_rc=$?
      if [ "$mint_rc" -ne 0 ]; then printf "NETERR|tag\n"; exit 0; fi
      mint_sha_origin="$(printf "%s\n" "$mint_out" | grep -v "}" | head -1 | awk "{print \$1}")"
      if [ -z "$mint_sha_origin" ]; then printf "MISSING|tag\n"; exit 0; fi
      # Frozen-теги номера NNN на origin (множество tag-object-sha). Сходимость:
      # переминт id/CONTRACT/<NNN> не меняет frozen-теги — membership остаётся
      # стабильным на любом frozen-состоянии авторитета (дизайн «а»).
      frozen_out="$("$GIT_BIN" -C "$ROOT" ls-remote "origin" "refs/tags/frozen/contracts/$nnn_padded_gate/*" 2>/dev/null)"
      frozen_rc=$?
      if [ "$frozen_rc" -ne 0 ]; then printf "NETERR|frozen\n"; exit 0; fi
      frozen_shas="$(printf "%s\n" "$frozen_out" | grep -v "}" | awk "{print \$1}")"
      # 2б. живая шапка origin/main
      main_out="$("$GIT_BIN" -C "$ROOT" ls-remote "origin" "refs/heads/main" 2>/dev/null)"
      main_rc=$?
      if [ "$main_rc" -ne 0 ]; then printf "NETERR|main\n"; exit 0; fi
      origin_main_sha="$(printf "%s\n" "$main_out" | head -1 | awk "{print \$1}")"
      if [ -z "$origin_main_sha" ]; then printf "EMPTY|main\n"; exit 0; fi
      # 2в. fetch объекта с origin (контракт 023: ls-remote шапки → fetch объекта → show).
      # Без fetch cat-file -p на ${origin_main_sha}:registry/contracts.tsv провалится для
      # URL-origin (объект не реплицирован) и даст ложный отказ честному полному резерву.
      # fetch приносит коммит + tree + blob манифеста; затем cat-file работает.
      # Отказ fetch трактуется как «авторитет недоступен» — сетевой сбой, имя НЕ путать
      # с «не выдан авторитетом». (Эталон семантики — check_staged.sh:336-343.)
      if ! "$GIT_BIN" -C "$ROOT" fetch origin refs/heads/main 2>/dev/null; then
        printf "NETERR|fetch\n"; exit 0
      fi
      manifest_text="$("$GIT_BIN" -C "$ROOT" cat-file -p "${origin_main_sha}:${MANIFEST_PATH}" 2>/dev/null)"
      manifest_rc=$?
      if [ "$manifest_rc" -ne 0 ] || [ -z "$manifest_text" ]; then printf "MISSING|manifest\n"; exit 0; fi
      # Грамматика строки (единый источник — контракт 023): «<NNN> → <40-hex>» — NNN
      # ровно %03d, разделитель U+2192, 40-hex ША ОБЪЕКТА аннотированного тега
      # (НЕ peeled-коммит: tagger/время/сообщение входят в объект).
      # grep фильтрует строку «NNN → » (фикс-разделитель U+2192 в heredoc — через переменную,
      # чтобы awk внутри не интерпретировал UTF-8), awk печатает третье поле (40-hex sha).
      manifest_sha="$(printf "%s\n" "$manifest_text" | grep -F "${nnn_padded_gate} → " | head -1 | awk "{print \$3}")"
      if [ -z "$manifest_sha" ]; then printf "MISSING|line\n"; exit 0; fi
      # 3в: membership — manifest_sha ∈ {mint_sha_origin} ∪ {frozen_shas}. Дверь
      # dual-control не ослаблена: посторонний 40-hex (даже настоящий тег-объект
      # другого номера) не входит во множество тегов NNN → отказ «не выдан
      # авторитетом». MISMATCH-формат сохранён для диагностики: вторая sha —
      # mint_sha_origin (якорь 2а, первичный представитель авторитета).
      found=0
      if [ "$manifest_sha" = "$mint_sha_origin" ]; then found=1; fi
      if [ "$found" -eq 0 ]; then
        while IFS= read -r fs; do
          [ -z "$fs" ] && continue
          if [ "$manifest_sha" = "$fs" ]; then found=1; break; fi
        done <<< "$frozen_shas"
      fi
      if [ "$found" -eq 0 ]; then
        printf "MISMATCH|%s|%s\n" "$manifest_sha" "$mint_sha_origin"
        exit 0
      fi
      printf "OK|%s\n" "$manifest_sha"
    ' _ "$ROOT" "$nnn_padded_gate" "$MANIFEST_PATH" "$GIT_BIN"
  )"
  case "$dual_result" in
    NETERR\|tag|NETERR\|main|NETERR\|frozen|EMPTY\|main)
      printf 'ОТКАЗ: авторитет недоступен (ls-remote origin не ответил: %s) — fail-closed, обрыв сети НЕ открывает дверь\n' "${dual_result#NETERR|}" >&2
      exit 1
      ;;
    NETERR\|fetch)
      printf 'ОТКАЗ: авторитет недоступен: fetch origin refs/heads/main отказал — fail-closed, обрыв сети НЕ открывает дверь\n' >&2
      exit 1
      ;;
    MISSING\|tag)
      printf 'ОТКАЗ: тег %s не выдан авторитетом: тег не достижим на origin (3а — достижимости мало, авторитет санкционирует СТРОКОЙ манифеста)\n' "$nnn_padded_gate" >&2
      exit 1
      ;;
    MISSING\|manifest)
      printf 'ОТКАЗ: тег %s не выдан авторитетом: манифест %s отсутствует на origin/main (3б)\n' "$nnn_padded_gate" "$MANIFEST_PATH" >&2
      exit 1
      ;;
    MISSING\|line)
      printf 'ОТКАЗ: тег %s не выдан авторитетом: строка «%s → <sha>» отсутствует в манифесте origin/main (3б)\n' "$nnn_padded_gate" "$nnn_padded_gate" >&2
      exit 1
      ;;
    MISMATCH\|*)
      mfsha="${dual_result#MISMATCH|}"; mfsha="${mfsha%%|*}"
      ofsha="${dual_result##*|}"
      printf 'ОТКАЗ: тег %s не выдан авторитетом: sha манифеста (%s) ≠ sha тега на origin (%s) (3в)\n' "$nnn_padded_gate" "$mfsha" "$ofsha" >&2
      exit 1
      ;;
    OK\|*)
      # anchors met — proceed
      ;;
    *)
      printf 'ОТКАЗ: гейт не смог проверить провенанс (неожиданный ответ проверки): %s\n' "$dual_result" >&2
      exit 1
      ;;
  esac
  unset dual_result
fi
if [ -z "$nnn" ]; then
  max_nnn=0
  while IFS= read -r b; do
    [ -n "$b" ] || continue
    bn="${b#refs/heads/wip/}"
    num="${bn%%/*}"
    case "$num" in
      ''|*[!0-9]*) continue ;;
    esac
    n=$((10#$num))
    [ "$n" -gt "$max_nnn" ] && max_nnn="$n"
  done < <(g for-each-ref --format='%(refname)' 'refs/heads/wip/' 2>/dev/null)
  nnn=$((max_nnn + 1))
  # [235] ДОПУСК ЗАКРЫТИЯ (контракт 235 «ZAKRYT-SPAWN», И4): авто-номер —
  # такой же предмет, и он тоже закрытым быть не может. Проверка — ДО ноги
  # И-15, ДО создания ветки/worktree и ДО печати пина.
  _closed_gate_check "$(printf '%03d' "$nnn")"
  # И-15 — нога в авто-режиме: авто-номер определяется здесь, и нога срабатывает
  # в конце ветви, перед общим продолжением (rc-1 «нет манифеста make_task»).
  i15_gate "$(printf '%03d' "$((10#$nnn))")"
fi
nnn_padded="$(printf '%03d' "$((10#$nnn))")"
branch="wip/${nnn_padded}/${author}"
# Отказ: живая ветка того же имени. wip/<NNN>/<автор> — УНИКАЛЬНЫЙ ключ спавна, повтор
# запрещён (контракт Q2: «общий .git — ref ветки виден без push»). Явная операция
# --recover-missing — единственный путь, где существующая ветка не отказывает:
# там ветка не создаётся, а её worktree восстанавливается (см. ниже).
branch_exists=0
if "$GIT_BIN" -C "$ROOT" show-ref --verify --quiet "refs/heads/$branch"; then
  branch_exists=1
  if [ "$recover" = 0 ]; then
    printf 'ОТКАЗ: ветка %s уже существует — повторный спавн запрещён\n' "$branch" >&2
    exit 1
  fi
fi

# Префикс размещения worktree — ВНЕ стерегомого дерева. Контракт пинует критерий, конкретный
# путь — нет. Префикс по умолчанию — <база внешнего state>/dev-harness-worktrees/<hash8 корня>;
# тот же hash8, что использует verify_antiplacebo, чтобы скратч разных барьеров не
# пересекался при параллельных прогонах.
canon_root="$ROOT"
_hash_sha256_text "$canon_root" \
  || { printf 'ОТКАЗ: HASH_TOOL_UNUSABLE: %s\n' "$HASH_TOOL_ERROR" >&2; exit 1; }
hash8="${HASH_OUT:0:8}"
wt_base="$PROJECT_STATE_BASE/dev-harness-worktrees/$hash8"
mkdir -p "$wt_base" 2>/dev/null || {
  printf 'NOT_IMPLEMENTED: каталог worktrees не создать: %s\n' "$wt_base" >&2
  exit 2
}

wt_path="$wt_base/wip-${nnn_padded}-${author}"

# Каталог worktree НЕ ДОЛЖЕН лежать ВНУТРИ стерегомого дерева (контракт, когнитивный остаток
# «вход в worktree» — инструкция в задании, omp-принуждения нет). Префикс базы
# канонически ВНЕ корня — это контракт 014 §Предмет инв. 1; но проверяем явно,
# потому что база может оказаться внутри checkout'а.
case "$wt_path" in
  "$canon_root"|"$canon_root"/*)
    printf 'ОТКАЗ: путь worktree %s внутри стерегомого дерева %s\n' "$wt_path" "$canon_root" >&2
    exit 1
    ;;
esac

# Каталог уже занят — другая фикстура/агент занял. Именованный отказ.
if [ -e "$wt_path" ]; then
  if [ "$recover" = 1 ]; then
    printf 'ОТКАЗ: RECOVERY_LIVE\n' >&2
    exit 1
  fi
  printf 'ОТКАЗ: каталог worktree %s уже существует — повторный спавн запрещён\n' "$wt_path" >&2
  exit 1
fi

# ── ЯВНАЯ ВОССТАНОВКА утраченного рабочего каталога (--recover-missing) ─────
# Ветка уже есть — значит, спавн состоялся, а каталог worktree утрачен. Штатный
# повтор без флага по-прежнему отказывает (защита от повторного спавна).
# Восстановление берёт ФАКТИЧЕСКИЙ tip существующей ветки (не main) и требует,
# чтобы её регистрация worktree отсутствовала ФИЗИЧЕСКИ: живой каталог —
# RECOVERY_LIVE. Ничего не удаляется, ветка не пересоздаётся.
if [ "$recover" = 1 ]; then
  [ "$branch_exists" = 1 ] || { printf 'ОТКАЗ: RECOVERY_BRANCH_MISSING\n' >&2; exit 1; }
  _rec_path=''
  _rec_scan=''
  while IFS= read -r _rec_row; do
    case "$_rec_row" in
      'worktree '*) _rec_scan="${_rec_row#worktree }" ;;
      "branch refs/heads/$branch") _rec_path="$_rec_scan" ;;
    esac
  done < <(g worktree list --porcelain)
  [ -n "$_rec_path" ] || { printf 'ОТКАЗ: RECOVERY_NOT_REGISTERED\n' >&2; exit 1; }
  [ ! -e "$_rec_path" ] && [ ! -L "$_rec_path" ] || { printf 'ОТКАЗ: RECOVERY_LIVE\n' >&2; exit 1; }
  g worktree add --force "$wt_path" "$branch" >/dev/null 2>&1 \
    || { printf 'ОТКАЗ: RECOVERY_ADD_FAILED\n' >&2; exit 1; }
  printf 'WORKTREE=%s\nBRANCH=%s\n' "$wt_path" "$branch"
  exit 0
fi

# АТОМАРНАЯ ТРАНЗАКЦИЯ: ветка + worktree. Если worktree add откажет после создания ветки,
# ветка удаляется (rollback). Если сразу — никаких побочных эффектов. `g` определена выше —
# до нумерации, чтобы for-each-ref видел существующие ветки wip/* и нумерация шла дальше 001.

# 258 FAST-TRACK: ветка спавна закрепляется на commit карточки (H из
# манифеста make_task), а не на tip main: карточка и код предмета живут в
# ветке автора. Прежний путь (frozen-манифест) закрепляется на main, как было.
_ft_branch_base="main"
[ -n "$_ft_spawn_head" ] && _ft_branch_base="$_ft_spawn_head"

if ! g branch "$branch" "$_ft_branch_base" >/dev/null 2>&1; then
  printf 'ОТКАЗ: git branch %s отказал\n' "$branch" >&2
  exit 1
fi

if ! g worktree add "$wt_path" "$branch" >/dev/null 2>&1; then
  # Rollback: ветка создана, но worktree не привязался. Удаляем.
  g branch -D "$branch" >/dev/null 2>&1 || true
  printf 'ОТКАЗ: git worktree add %s отказал — ветка %s откатнута\n' "$wt_path" "$branch" >&2
  exit 1
fi

# Финальный контрактный вывод: ровно две строки на stdout.
printf 'WORKTREE=%s\n' "$wt_path"
printf 'BRANCH=%s\n' "$branch"
