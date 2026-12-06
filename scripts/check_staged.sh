#!/usr/bin/env bash
# Барьер add-A (контракт 016, срез 1): staged-множество коммитящего судится ДО коммита.
#
# Зачем: правка зоны агентом через `git add -A` прорывалась молча — обход проверки зон,
# не достигшей коммита. Контроль при `commit` не помогал: staged-объекты к моменту суда
# check_zones уже были в истории и недоступны для отката без force-push. Прецедент — 0171f1b
# (файл с именем-обрывком «открытые с адресами:\n» ушёл в коммит, чистка стоила force-push'а
# и 2 красных CI-циклов).
#
# ЧТО СУДИТСЯ. Четыре входа (документация Q1 + контракт 019 + контракт 023 + контракт 031):
#   * staged-путь вне зон КОММЯЩЕГО АВТОРА → «вне зоны: <путь>»;
#   * control-символ (U+0000–U+001F, U+007F) в ИМЕНИ staged-пути → «имя с control-символом» —
#     ВКЛЮЧАЯ случай внутри зоны: префикс-матч зон пропускает обрывок, грамматика имени ловит.
#   * контракт 019 (Н-72): staged-путь УСТАВНОГО класса у зонированного автора —
#     ДЕЛЕГИРОВАНИЕ check_charter: rc и текст вердикта наследуются (грамматика razreshil —
#     единый источник). Предикат — `is_charter_path` из check_charter.sh (CHARTER_LIB=1);
#     вторая реализация кольца запрещена.
#   * контракт 023 (ветвь iii, дверь стража): staged `contracts/<NNN>-*.md` под автором
#     `architect`, где NNN — номер из basename (три цифры из parse_artifact_basename) —
#     пропускается без суда зон, ЕСЛИ выполнены ПЯТЬ условий ВМЕСТЕ (грамматика + реестр
#     + dual-control на origin + ветка wip/<NNN>/<author> + файл не в main). См. реализацию
#     двери ниже в главном цикле. Зоны нового контракта живут в его собственном файле и
#     неактивны до заморозки.
#   * контракт 031 (ветвь i, дверь минта оркестратора — Н-81): staged `registry/contracts.tsv`
#     под автором `orchestrator` пропускается без суда зон, ЕСЛИ выполнены ШЕСТЬ условий
#     ВМЕСТЕ (форма + грамматика + реестр + провенанс-локально + провенанс-origin + ветка).
#     Дверь действительна ТОЛЬКО для автора orchestrator; implementer/прочие → «вне зоны».
#     См. реализацию двери ниже в главном цикле.
#
# ЧТО НЕ СУДИТСЯ (документация Q1, явно). staged пуст → «нечего судить». Автор не объявлен ни
# в одной заморозке → «не судится» (та же семантика, что у check_zones: владелец и прошлые
# сессии не проверяются). Маски корневого скратча (`/out*.txt` у корня) — слой `.gitignore`,
# не ветвь этого судьи: различимого входа нет, и Н-39 запрещает заводить ветвь без собственного
# входа.
#
# ИСТОЧНИК ЗОН — блоб высшей заморозки, не рабочего дерева (иначе правка файла расширяла бы зону
# без заморозки). Чтение — через ЕДИНСТВЕННУЮ реализацию `scripts/lib_zones.sh`; второй
# читатель ЗОНА-строк запрещён (прецедент lib_roles/lib_registry). Зона автора —
# объединение путей из ВСЕХ замороженных контрактов (пересечение бессмысленно: две работы,
# а не одна).

# ИДЕНТИЧНОСТЬ. Автор берётся из ЭФФЕКТИВНОЙ identity контекста хука (контракт 016, пост-доне
# фикс-пакет 016): каскад `git var GIT_AUTHOR_IDENT` (видит env `GIT_AUTHOR_*` + config
# `user.*`; при `git -c user.name=… -c user.email=… commit` родительский `git` пробрасывает
# фактические значения в hook-окружение, измерено) с fallback на `$GIT_AUTHOR_NAME` напрямую.
# Правило Н-56 о пустом локальном `user.name` сохранено: дефолта НЕТ, общий .git/config
# не несёт `user.name`, и прежний обход `git config --local user.name` (что при пустоте
# давало «не судится» на КАЖДОМ санкционированном коммите — две живые пробы оркестратора
# прорвались) закрыт. Автор ВИДЕН, пока его коммит несёт валидную identity хотя бы в
# одном из двух каналов; оба канала пусты — fail-closed (rc=1, именованная причина).

# ГРАНИЦА КАНАРЕЙКИ (РЕШЕНИЕ 67fb3b1, §(а) стандарт-А). Канарейка закрывает FAIL-CLOSED
# против БИТОЙ среды (нет python3, exit-стаб, обрезка вывода) и НЕ защищает от
# адверсариального интерпретатора-двойника в PATH, воспроизводящего канарейки и лгущего
# на цели — класс вне досягаемости метода по построению, эквивалент по мощности --no-verify
# (Q1 cognitive-only). Ловец двойника — доверенность среды прогона (герметичный PATH CI,
# пиновка интерпретатора), вне 016. Канарейку НЕ рандомизировать: угроза — поломка,
# поломка не адаптивна, а закрытия против адверсарии рандомизация не покупает.
#
#   bash scripts/check_staged.sh            проверить это дерево
#   bash scripts/check_staged.sh <корень>   проверить другое
# Коды возврата: 0 — staged в зоне автора, либо staged пуст, либо автор ВИДЕН но не объявлен
# ни в одной заморозке (владелец, прошлые сессии); 1 — вне зоны, control-символ в имени,
# судья не может исполнить проверку control-символов (нет python3, канарейка не подтверждена)
# ЛИБО identity автора пуста (fail-closed на пустоте); 2 — нечем проверить (нет git,
# нет контрактов).
set -uo pipefail

# Контракт 088, Б-2 (замер арбитража круга 5): git передаёт pre-commit хуку
# переменную `GIT_INDEX_FILE` — для plain `commit` это `.git/index` (отн.,
# от корня репо), для `commit -a` / `-i` это `<repo>/.git/index.lock` (абс.),
# для `commit -- <path>` это `<repo>/.git/next-index-<pid>.lock` (абс.).
# По гигиене 016 следующая строка снимает переменную, и тогда
# `git diff --cached …` ниже (строка 244) падает обратно на дефолтный
# `.git/index` — это индекс ДО `commit -a` / `--only` / `-i`, не тот,
# что РЕАЛЬНО попадёт в коммит, и судья выключается молча. Решение:
# запомнить `GIT_INDEX_FILE` ДО `unset` в `_orig_idx`, и ниже (после
# подключения библиотек и перед первым `git -C "$ROOT"`-вызовом в строке
# 244) вернуть его обратно ТОЛЬКО если путь абсолютный И лежит под
# `git rev-parse --absolute-git-dir` И файл существует. Подложный
# `GIT_INDEX_FILE` вне git-dir игнорируется (гигиена 016); относительный
# путь валидацию не проходит и оставляет прежнее поведение. Остальные
# `unset` (`GIT_DIR`, `GIT_WORK_TREE`, `GIT_OBJECT_DIRECTORY`,
# `GIT_ALTERNATE_OBJECT_DIRECTORIES`, `GIT_TEMPLATE_DIR`,
# `GIT_CEILING_DIRECTORIES`) — НЕ трогаем.
_orig_idx="${GIT_INDEX_FILE:-}"
unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE GIT_OBJECT_DIRECTORY \
      GIT_ALTERNATE_OBJECT_DIRECTORIES GIT_TEMPLATE_DIR GIT_CEILING_DIRECTORIES
export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null

SELF_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck disable=SC1091
. "$SELF_DIR/lib_zones.sh"
# Контракт 023, ветвь iii: дверь draft-пуска ПО ТЕГУ ВЫДАЧИ. Дверь читает тег
# `id/CONTRACT/<NNN>` локально (show-ref --verify) и провенанс на origin (dual-control —
# ls-remote + cat-file манифеста registry/contracts.tsv с ЖИВОЙ шапки refs/heads/main НА
# origin). peek удалён — резервация тега теперь явная (next_id issue + строка манифеста).
# Контракт 031, ветвь i: дверь минта оркестратора по ТЕМ ЖЕ механизмам dual-control
# (тег жив локально + достижим на origin + строка манифеста по грамматике) — отдельная
# ветвь кода: путь registry/contracts.tsv под автором orchestrator, порядок проверок
# форма → грамматика → реестр → провенанс → ветка.
NEXT_ID_LIB=1
CHARTER_LIB=1
# shellcheck disable=SC1091
. "$SELF_DIR/next_id.sh"
# shellcheck disable=SC1091
. "$SELF_DIR/check_charter.sh"
# Снимаем `set -e`, который попал из check_charter.sh через `set -euo pipefail` ПЕРЕД
# import-gate. Без `set -e` последующие ветвления и `|| true` работают как прежде.
set +e

# DECIMAL STRING DECREMENT (Б1/Б2, контракт 049 v2 ревьюера): корректное вычитание единицы
# из decimal-строки ЛЮБОЙ длины. `$((vmax - 1))` ломается дважды — (1) leading zero →
# восьмеричная интерпретация (08 → SYNTAX ERROR, цифры 8/9 в восьмеричном — обрыв скрипта
# на «value too great for base»); (2) переполнение 64-битного диапазона. Этот хелпер
# работает ТОЛЬКО на ИНДЕКСАХ цикла и ОДИНОЧНЫХ цифрах 0-9, никогда на многозначном числе
# целиком. Алгоритм: обход справа налево, одалживаем десятку из старшего разряда;
# «0» → «9», иначе декремент цифры и стоп. Вход нормализован (без ведущих нулей, кроме «0»).
decimal_sub1() {
  local s="$1" n=${#1} i d
  local out="$s"
  i=$((n - 1))
  while [ "$i" -ge 0 ]; do
    d="${out:$i:1}"
    if [ "$d" != "0" ]; then
      out="${out:0:$i}$((d - 1))${out:$((i + 1))}"
      break
    fi
    out="${out:0:$i}9${out:$((i + 1))}"
    i=$((i - 1))
  done
  out="${out#"${out%%[!0]*}"}"
  [ -n "$out" ] || out="0"
  printf '%s' "$out"
}

ROOT="${1:-$SELF_DIR/..}"
case "$ROOT" in
  /*) ;;
  *)  ROOT="$PWD/$ROOT" ;;
esac
ROOT="$(cd "$ROOT" 2>/dev/null && pwd -P 2>/dev/null)" || {
  printf 'NOT_IMPLEMENTED: %s не каталог\n' "$ROOT" >&2; exit 2; }

command -v git >/dev/null 2>&1 || { printf 'NOT_IMPLEMENTED: нет git\n' >&2; exit 2; }
git -C "$ROOT" rev-parse --git-dir >/dev/null 2>&1 \
  || { printf 'NOT_IMPLEMENTED: %s не репозиторий git\n' "$ROOT" >&2; exit 2; }

# 996 (Б-5/Б-9): ЕДИНЫЙ резолв workflowPaths через функцию project_paths_resolve
# из подключённой выше scripts/next_id.sh (пакет A/Б-5, исправление toy-миров —
# см. freeze_contract.sh:84-96). Дверь больше НЕ вызывает project_workflow.sh
# отдельным bash-процессом.
# НЕТ-ПРОФИЛЬНЫЙ обход (Б-5 fall-back): при отсутствии harness.project.json
# резолвер отдаёт корневую раскладку без jq (см. project_paths_resolve:LEGACY-FALLBACK),
# но jq всё равно нужен на стороне двери, чтобы разобрать JSON. Раньше дверь
# обходилась без jq (default "registry/" относительный); возвращаем то же поведение —
# на LEGACY-FALLBACK обходим json-разбор и не требуем jq, иначе зелёный контроль
# toy-миров (check_staged/_repo.sh, PATH=$WORK/bin без /usr/bin) краснеет.
if [ ! -f "$ROOT/harness.project.json" ]; then
  _PROFILE_REGISTRY_PATH="registry"
else
  _pr_paths="$(project_paths_resolve "$ROOT" 2>/dev/null)" \
    || { printf 'workflow ОТКАЗ: профиль битый или workflowPaths вне репо\n' >&2; exit 1; }
  _PROFILE_REGISTRY_PATH="$(printf '%s' "$_pr_paths" | jq -r '.registry' 2>/dev/null || true)"
  [ -n "$_PROFILE_REGISTRY_PATH" ] || { printf 'workflow ОТКАЗ: registry пуст\n' >&2; exit 1; }
  unset _pr_paths
fi
# Relative form (для сравнения с $f из git diff --name-only и `cat-file`):
case "$_PROFILE_REGISTRY_PATH" in
  "$ROOT"/*) _PROFILE_REGISTRY_PATH="${_PROFILE_REGISTRY_PATH#"$ROOT"/}" ;;
  *)         _PROFILE_REGISTRY_PATH="${_PROFILE_REGISTRY_PATH#/}" ;;
esac
_PROFILE_REGISTRY_FILE="${_PROFILE_REGISTRY_PATH%/}/contracts.tsv"

# Чтение зон через ЕДИНСТВЕННУЮ реализацию. На пустом реестре — функция возвращает пустой
# каталог и 0; зон нет → «не судится» (см. ниже).
out="$(zones_load "$ROOT" 2>/dev/null)"; rc=$?
case "$rc" in
  0) ;;
  *) printf 'NOT_IMPLEMENTED: реестр заморозок недоступен\n' >&2; exit 2 ;;
esac
ident="$(git -C "$ROOT" var GIT_AUTHOR_IDENT 2>/dev/null || true)"
# Формат: "Name <email> timestamp tz"; имя = всё до '<'.
author=""
# Разбор: имя = всё до первого '<'; var печатает "Name <email> timestamp tz".
# Снимаем trailing whitespace (var сохраняет пробел между именем и '<').
if [ "$ident" != "${ident#*<}" ]; then
  name_piece="${ident%%<*}"
  # `${var##*[![:space:]]}` оставляет trailing-whitespace-сегмент (если он есть);
  # удаляем его хвостом `%` — одной подстановкой. На «всё-пробелы» и пустой строке
  # подстановка снимает всю строку до пустоты.
  name_piece="${name_piece%"${name_piece##*[![:space:]]}"}"
  author="$name_piece"
fi
# Fallback: прямая проба $GIT_AUTHOR_NAME — на случай, когда var отказывает (нет email,
# битая среда, прочая аномалия каскада). Тот же приём снятия хвостового whitespace.
if [ -z "$author" ] && [ -n "${GIT_AUTHOR_NAME:-}" ]; then
  fallback="${GIT_AUTHOR_NAME%%<*}"
  fallback="${fallback%"${fallback##*[![:space:]]}"}"
  author="$fallback"
fi

# ── Нога (д') 080: pre-commit отказ при загрязнении ОБЩЕГО git-config ─────
# `git worktree` делит ОДИН общий git-config со всеми worktree; запись
# `git config --local user.{name,email}=X` (без -c/env — прямая запись в
# file-config) из ЛЮБОГО worktree (включая linked worktree) пишет в общий
# git-dir. Нога исполняется ПЕРВОЙ после git-preflight (есть
# репозиторий/реестр), ДО cascade-определения автора, иначе fail-closed
# «identity автора пуста» маскировал бы загрязнение. Чтение — НАПРЯМУЮ
# ФАЙЛА общего git-config (не каскадный git config, который env/-c
# перекрывали бы): `git rev-parse --git-common-dir` + `git config --file`.
COMMON_DIR="$(git -C "$ROOT" rev-parse --git-common-dir 2>/dev/null)" || {
  printf 'NOT_IMPLEMENTED: общий git-dir недоступен\n' >&2; exit 2; }
[ -n "$COMMON_DIR" ] || {
  printf 'NOT_IMPLEMENTED: общий git-dir пуст\n' >&2; exit 2; }
case "$COMMON_DIR" in
  /*) ;;
  *) COMMON_DIR="$ROOT/$COMMON_DIR" ;;
esac
SHARED_CFG="$COMMON_DIR/config"
# Канарейка отличает законный rc=1 «ключа нет» от отказа/заглушки
# `git config --file --get`: на контролируемом файле ключ обязан быть
# прочитан с rc=0 и точным значением. Иначе загрязнённый shared config
# мог бы выглядеть как файл без user.name/user.email.
_csid_probe="$(mktemp)" || {
  printf 'NOT_IMPLEMENTED: не создана канарейка общего .git/config\n' >&2; exit 2; }
printf '[user]\n\tname = check-staged-probe\n' > "$_csid_probe" || {
  rm -f "$_csid_probe"
  printf 'NOT_IMPLEMENTED: не записана канарейка общего .git/config\n' >&2; exit 2; }
_csid_probe_value="$(git -C "$ROOT" config --file "$_csid_probe" --get user.name 2>/dev/null)"
_csid_probe_rc=$?
rm -f "$_csid_probe"
if [ "$_csid_probe_rc" -ne 0 ] || [ "$_csid_probe_value" != 'check-staged-probe' ]; then
  printf 'NOT_IMPLEMENTED: канарейка чтения общего .git/config не подтверждена\n' >&2
  exit 2
fi
if [ -f "$SHARED_CFG" ]; then
  # Судим НАЛИЧИЕ ключа (rc `git config --get`), не значение: пустой
  # `user.name =` в общем config — ключ ПРИСУТСТВУЕТ, значение пустое,
  # `--get` вернёт пустую строку (rc 0). `-n "$значение"` пропустил бы
  # это запрещённое состояние; rc --get его ловит (предмет (д') 080,
  # инв. 18 — судьёй должен быть запрещён сам факт присутствия ключа
  # в общем git-config, не непустое значение). rc=1 означает только
  # отсутствие ключа; иной rc — ошибка чтения и не может стать проходом.
  git -C "$ROOT" config --file "$SHARED_CFG" --get user.name  >/dev/null 2>&1
  _csid_has_name=$?
  case "$_csid_has_name" in
    0|1) ;;
    *) printf 'NOT_IMPLEMENTED: общий .git/config не прочитан (user.name, rc=%d)\n' "$_csid_has_name" >&2; exit 2 ;;
  esac
  git -C "$ROOT" config --file "$SHARED_CFG" --get user.email >/dev/null 2>&1
  _csid_has_email=$?
  case "$_csid_has_email" in
    0|1) ;;
    *) printf 'NOT_IMPLEMENTED: общий .git/config не прочитан (user.email, rc=%d)\n' "$_csid_has_email" >&2; exit 2 ;;
  esac
  if [ "$_csid_has_name" -eq 0 ] && [ "$_csid_has_email" -eq 0 ]; then
    printf 'ОТКАЗ: identity в общем .git/config запрещена: user.name и user.email в shared worktree config (рецидив 2026-10-03); передавай через -c или env\n' >&2
    exit 1
  elif [ "$_csid_has_name" -eq 0 ]; then
    printf 'ОТКАЗ: identity в общем .git/config запрещена: user.name в shared worktree config (рецидив 2026-10-03); передавай через -c или env\n' >&2
    exit 1
  elif [ "$_csid_has_email" -eq 0 ]; then
    printf 'ОТКАЗ: identity в общем .git/config запрещена: user.email в shared worktree config (рецидив 2026-10-03); передавай через -c или env\n' >&2
    exit 1
  fi
fi
# (д') чистый файл или загрязнения нет — проход; остальные ветви судимы далее.

# Fail-closed: оба канала пусты — коммит попал бы «empty ident» дальше по конвейеру
# (правило Н-56), а здесь судья ОБЯЗАН зафиксировать факт пустой identity именованной
# причиной. Ветка «не судится» ниже срабатывает ТОЛЬКО когда автор ВИДЕН и не объявлен
# ни в одной заморозке (владелец, прошлые сессии); пустая identity — другое, не маскируем.
if [ -z "$author" ]; then
  printf 'ОТКАЗ: identity автора пуста (GIT_AUTHOR_IDENT и GIT_AUTHOR_NAME оба пусты) — судья не может определить автора, fail-closed\n' >&2
  exit 1
fi

# Контракт 088, Б-2 (фикс path-traversal, adversary 088 круг 7): принять обратно
# `GIT_INDEX_FILE` ТОЛЬКО если путь абсолютный И его КАНОНИЧЕСКОЕ представление
# (symlink- и `..`-резолвленное) лежит под канонизированным
# `git rev-parse --absolute-git-dir` И файл существует к моменту вызова.
#
# Зачем канонизация (а не лексический префикс). Предыдущее сравнение
#   case "$_orig_idx" in "${_idx_dir}/"*) true ;; *) false ;; esac
# принимало ЛЮБОЙ путь, лексически начинающийся со строки `<repo>/.git/` —
# включая `<repo>/.git/../evil-index`, который после физического резолва `..`
# оказывается ВНЕ git-dir. Атакующий устанавливал такой `GIT_INDEX_FILE` и
# подсовывал внешний индекс с HEAD-деревом; судья читал ЕГО (staged пуст),
# rc=0, а запрещённый staged HANDOFF.md в дефолтном `.git/index` оставался
# незамеченным. B30 ловит только очевидный внешний путь (мимо `.git/` лексически),
# обход через `..` пропускает. Канонизация ОБЕИХ сторон (путь индекса и
# git-dir) делает сравнение неуязвимым к `..` и symlink-цепочкам.
#
# `readlink -f` разрешает `..` И symlink-цепочки; на нерезолвимом компоненте
# (битая symlink, отказ FS, путь исчез) — пустая строка. Канонизация ОБЕИХ сторон
# ОБЯЗАТЕЛЬНА: в worktree `.git` — gitfile с `gitdir: <путь>`, `--absolute-git-dir`
# уже отдаёт физический путь, но он сам может быть symlink-ом.
#
# Fail-closed на отказ readlink: если readlink -f недоступен (PATH-шим, rc 127)
# или не справился с канонизацией — НЕЛЬЗЯ доказать, что индекс под git-dir
# корня, а значит, нельзя безопасно судить содержимое этого индекса. Прежний код
# через `readlink -f … || true` тихо падал к дефолтному `.git/index`: подложный
# staged HANDOFF.md в альтернативном индексе при чистом дефолтном проскакивал
# без суда (adversary 088 круг 9 Б-2). Теперь — именованный отказ.
#
# Относительный путь (plain `commit` без `-a`/`--only`/`-i` даёт `.git/index`
# от cwd хука) валидацию не проходит и поведение остаётся прежним — дефолтный
# `.git/index`. Подложный путь вне git-dir игнорируется (гигиена 016): readlink
# отработал, при сравнении выпал из-под префикса — экспорт не происходит, судья
# работает с дефолтным индексом, а не судит подложный. Принятие — только когда
# канонизированный путь лежит под канонизированным git-dir, тогда
# `export GIT_INDEX_FILE=<канонизированный путь>`, чтобы дочерние
# `git -C "$ROOT" …`-вызовы ниже читали индекс коммита (НЕ индекс до `-a`/`--only`).
if [ -n "$_orig_idx" ]; then
  case "$_orig_idx" in
    /*)
      _idx_dir="$(git -C "$ROOT" rev-parse --absolute-git-dir 2>/dev/null || true)"
      if [ -n "$_idx_dir" ] && [ -e "$_orig_idx" ]; then
        _orig_resolved="$(readlink -f -- "$_orig_idx" 2>/dev/null)"; _rl_orig=$?
        _dir_resolved="$(readlink -f -- "$_idx_dir" 2>/dev/null)"; _rl_dir=$?
        if [ "$_rl_orig" -ne 0 ] || [ "$_rl_dir" -ne 0 ] \
           || [ -z "$_orig_resolved" ] || [ -z "$_dir_resolved" ]; then
          printf 'ОТКАЗ: канонизация путей не удалась — readlink rc=%s для индекса «%s», rc=%s для git-dir «%s»; индекс коммита не может быть принят без подтверждения «под git-dir», отказ (контракт 088)\n' \
            "$_rl_orig" "$_orig_idx" "$_rl_dir" "$_idx_dir" >&2
          exit 1
        fi
        if case "$_orig_resolved" in "${_dir_resolved}/"*) true ;; *) false ;; esac; then
          export GIT_INDEX_FILE="$_orig_resolved"
        fi
        unset _orig_resolved _dir_resolved _rl_orig _rl_dir
      fi
      unset _idx_dir
      ;;
  esac
fi
unset _orig_idx

# Временный каталог ВНЕ стерегомого дерева — сюда идёт ВЕСЬ скратч (staged-выборка,
# ls-remote для dual-control). trap на EXIT срабатывает на КАЖДОМ пути выхода (нормальный
# rc, именованный rc 1, NOT_IMPLEMENTED, signal) — закрывает блокер 31e1686 «скратч
# остаётся в корне $ROOT при error-ветви ls-remote»: ранее `.staged_ls_{tag,main}.$$`
# удалялись только в ветви успеха, а при отказе сети или недостижимости origin оставались
# ВНУТРИ проверяемого дерева.
scratch_dir="$(mktemp -d)" || { printf 'NOT_IMPLEMENTED: mktemp -d не сработал\n' >&2; exit 2; }
staged_tmp="$scratch_dir/staged"
trap 'rm -rf "$scratch_dir"' EXIT
git -C "$ROOT" diff --cached --name-only -z 2>/dev/null > "$staged_tmp"; diff_rc=$?
if [ "$diff_rc" -ne 0 ]; then
  printf 'ОТКАЗ: staged не прочитан (git diff --cached --name-only -z завершился кодом %d)\n' "$diff_rc" >&2
  exit 1
fi
mapfile -d '' staged < "$staged_tmp"

# ── Контракт 088, ветвь Б: pre-commit суд staged HANDOFF.md ────────────────
# Судья судит индексный блоб `:HANDOFF.md`, не рабочее дерево (И-5):
# грамматика клетки k7 (074) — первая секция «## ГДЕ МЫ» индекса обязана
# нести самостоятельную строку-указатель (`grep -Fxq`). Граница секции —
# от первой строки, начинающейся «## ГДЕ МЫ», до следующей строки `^## `
# или конца файла; подразделы `### ` внутри секции считаются содержимым.
# Судится ТОЛЬКО корневой HANDOFF.md (точное равенство пути): `docs/HANDOFF.md`
# — не предмет (B13). Staged-удаление (B11) → отказ: блоб `:HANDOFF.md`
# отсутствует, индекс «пустой», строка-указатель не находится. Судья
# исполняется ДО выходов «нечего судить» / «не судится» (И-6), для любого
# автора, включая необъявленного оркестратора, — поэтому сам оркестраторский
# коммит HANDOFF.md не судится «не судится: автор orchestrator не объявлен»
# (измерено 17:53: тоу-репо `_repo.sh`, rc 0 без суда).
#
# Источник строки-указателя — ЖЁСТКАЯ КОНСТАНТА судьи, побайтово равная
# `HANDOFF_PTR` клетки k7 фикстуры `fixtures/ops_server/red_server_obvjazka_074.sh`
# (контракт 088 §Frontier п.5 «одна производственная реализация», п.6 «расхождение
# производственной строки с k7 краснит клетки B0/B1», §Остаточный риск п.3 «правка
# HANDOFF_PTR в 074 без правки check_staged.sh краснит B0/B1»). Синхронность
# константы с k7 держит батарея architect — её дрейф краснит B0/B1 (стаб sb1
# ловит «нет проверки»). Чтение 074 в production снято: на fb08e98 любое из
# `staged-удаление 074` / `два присваивания HANDOFF_PTR=` / `staged-подмена`
# коммитилось rc 0 (З-1 арбитража круга 5), потому что блоб пуст и
# `_handoff_ptr` остаётся пустым — проверка ВЫКЛЮЧЕНА молча. Литерал ниже —
# прямая копия k7 на момент правки; никаких зависимостей от фикстуры в
# production-пути нет.
_handoff_ptr='- Серверная обвязка станции — единый источник: ops/server/README.md (инвентарь механизмов, установка, настройка).'
if [ -n "$_handoff_ptr" ]; then
  _handoff_staged=0
  for _s in "${staged[@]}"; do
    if [ "$_s" = HANDOFF.md ]; then _handoff_staged=1; break; fi
  done
  if [ "$_handoff_staged" -eq 1 ]; then
    # Блоб `:HANDOFF.md` индекса: пустой/битый → отказ (B11 — staged-удаление
    # даёт именно пустой блоб, `git show :HANDOFF.md` пуст).
    _handoff_blob="$(git -C "$ROOT" show :HANDOFF.md 2>/dev/null || true)"
    if [ -z "$_handoff_blob" ]; then
      printf '%s\n' 'ОТКАЗ: HANDOFF.md — в первой секции «## ГДЕ МЫ» нет строки-указателя (контракт 088)' >&2
      exit 1
    fi
    # Граница секции — та же, что в клетке k7 (074): awk '!d && index($0,"## ГДЕ МЫ")==1{f=1;d=1;next} f && /^## /{exit} f'.
    # grep -Fxq требует самостоятельной строки (И-7). Текст отказа —
    # ЖЁСТКАЯ КОНСТАНТА судьи, НЕ из окружения коммитёра (адверсарий круга 3
    # Б-2: `OTKAZ_088=ATTACKER-CONTROLLED-REFUSAL` в env коммитёра подменял
    # обязательную грамматику И-7; env-перебивка удалена, единый источник —
    # константа в коде судьи).
    # Б-5-pipefail (измерено 2026-10-07, большой HANDOFF.md): `awk` с `exit` внутри
    # действия закрывает stdin ДОСРОЧНО, как только находит вторую «## »-строку —
    # оставшийся непрочитанный хвост `printf`'а (секции 2..N файла) рвёт `printf`
    # SIGPIPE'ом (код 141). Под `set -o pipefail` это делает СТАТУС ВСЕЙ ЦЕПОЧКИ
    # ненулевым (141 — самый правый ненулевой из PIPESTATUS), даже когда `grep -Fxq`
    # НАШЁЛ строку (rc 0): `if ! pipeline; then …` ложно уходит в ОТКАЗ. Живой замер:
    # `PIPESTATUS=141 0 0` на HANDOFF.md 36872 байт. Фикс круга 9 (ревьюер
    # Н-214/Б-1) — awk пишет в ПЕРЕМЕННУЮ (`$()`), и `grep -Fxq` читает секцию
    # через here-string `<<<"$_handoff_section"` (не `printf … | grep`). Важно:
    # here-string создаёт временный fd в текущей оболочке — SIGPIPE писателю
    # невозможен (писателя нет), grep выполняется в текущей оболочке, и при
    # досрочном выходе SIGPIPE просто не возникает. Замер на HANDOFF.md 151 КБ,
    # указатель в первой строке первой секции: 0/30 ложных отказов (было 30/30).
    # Такой же приём применён к остальным `printf '%s\n' "$X" | grep …` в файле
    # (строки 624, 775, 779) — форма одного класса.
    _handoff_section="$(printf '%s\n' "$_handoff_blob" \
         | awk '!d && index($0,"## ГДЕ МЫ")==1{f=1;d=1;next} f && /^## /{exit} f')"
    if ! grep -Fxq -- "$_handoff_ptr" <<<"$_handoff_section"; then
      printf '%s\n' 'ОТКАЗ: HANDOFF.md — в первой секции «## ГДЕ МЫ» нет строки-указателя (контракт 088)' >&2
      exit 1
    fi
    unset _handoff_section
  fi
  unset _handoff_staged _handoff_blob
fi
unset _handoff_ptr

if [ "${#staged[@]}" -eq 0 ]; then
  printf 'нечего судить: staged пуст\n'
  exit 0
fi

# Защитная ветка: пустой `author` — недостижимо в норме (выше fail-closed на пустоте),
# оставлено как страховка от регресса детектора identity. Старая семантика check_zones
# (владелец и прошлые сессии не проверяются) уже закрыта «не судится».
if [ -z "$author" ]; then
  printf 'не судится: identity автора пуста (барьер ВЫШЕ fail-closed в норме)\n'
  exit 0
fi

# Автор есть, но ни одной ЗОНА-строки ему не принадлежит — то же «не судится»: владелец
# или прошлая сессия, у которых зон не заведено. Семантика check_zones.
my_count="$(awk -F'\t' -v a="$author" '$1 == a { c++ } END { print c+0 }' "$out/zones_scoped")"
if [ "$my_count" -eq 0 ]; then
  printf 'не судится: автор «%s» не объявлен ни в одной заморозке\n' "$author"
  exit 0
fi

# Страж «ветка, не main» (срез 1 контракта 018; тяжесть чужой wip понижена контрактом 242,
# слово владельца R-0589). ПОСЛЕ «не судится» и ДО суда путей.
# Если автора спавнили в worktree (жива wip/<NNN>/<author>) И текущий чекаут — НЕ его
# СОБСТВЕННАЯ wip/<*>/<author>:
#   • main, не-wip ветка, detached HEAD, ошибка чтения ветки — именованный отказ rc 1;
#   • чужая/похожая wip/* (последний компонент != author) — ПРЕДУПРЕЖДЕНИЕ в stderr и
#     запись ::warning:: (экранирование %, CR, LF по грамматике workflow-команд) в stdout,
#     rc не меняется, суд путей ниже продолжается (зона автора не смягчена).
# «Своя» ⟺ префикс wip/ И последний компонент (после последнего /) == author (замер 4
# арбитража contracts-018-krasnyj-kontur-vetki.md: подстрочное/глоб-срезание ловит Р4).
# Судья (нет своей wip-ветки) и владелец (не зонирован, fail-open выше) — main-direct
# легитимен; защита коллизии (Q4) премисы. Канарейка И-5 016 не судит (чтение, не commit/merge).
# ИСКЛЮЧЕНИЕ для двери минта оркестратора (контракт 031): при НЕ своей wip (текущая main
# или чужая wip) дверь минта обязана отказать «дверь не на main», а не «вне своей ветки»;
# поэтому страж 018 для оркестратора ослаблен НИЖЕ проверкой: если путь = манифест и автор
# = orchestrator — сначала идёт дверь минта, и её ветка-проверка (6) поймает «не на main».
has_own_wip=0
while IFS= read -r ref; do
  bname="${ref#refs/heads/}"
  last="${bname##*/}"
  if [ "$last" = "$author" ]; then
    has_own_wip=1
    break
  fi
done < <(git -C "$ROOT" for-each-ref --format='%(refname)' refs/heads/wip/ 2>/dev/null)
if [ "$has_own_wip" -eq 1 ]; then
  # Ненулевой rc symbolic-ref не удостоверяет ветку даже при непустом stdout (fail-closed):
  # cur_branch пуст → отказ «detached HEAD».
  cur_branch="$(git -C "$ROOT" symbolic-ref --short HEAD 2>/dev/null)" || cur_branch=""
  is_own_wip=0
  if [ -n "$cur_branch" ]; then
    case "$cur_branch" in
      wip/*) [ "${cur_branch##*/}" = "$author" ] && is_own_wip=1 ;;
    esac
  fi
  if [ "$is_own_wip" -ne 1 ]; then
    cur_descr="${cur_branch:-detached HEAD}"
    # Дверь минта оркестратора (031) — единый путь, на котором страж 018 НЕ краснеет
    # раньше двери. Для прочих путей страж 018 остаётся первозданным.
    orchestrator_mint_path=0
    if [ "$author" = "orchestrator" ]; then
      for _p in "${staged[@]}"; do
        if [ "$_p" = "$_PROFILE_REGISTRY_FILE" ]; then
          orchestrator_mint_path=1
          break
        fi
      done
    fi
    if [ "$orchestrator_mint_path" -eq 0 ]; then
      msg="вне своей ветки wip/ — автор «$author» спавнен в worktree (жива wip/<NNN>/$author), но коммитит в «$cur_descr» (коммит-в-main / чужой worktree / detached) — это и есть «коммит мимо своего worktree»"
      case "$cur_branch" in
        wip/*)
          warning="ПРЕДУПРЕЖДЕНИЕ: $msg"
          printf '%s\n' "$warning" >&2
          escaped="${warning//'%'/'%25'}"
          escaped="${escaped//$'\r'/'%0D'}"
          escaped="${escaped//$'\n'/'%0A'}"
          printf '::warning::%s\n' "$escaped"
          ;;
        *) printf 'ОТКАЗ: %s\n' "$msg" >&2; exit 1 ;;
      esac
    fi
  fi
fi

# Главный цикл. Каждый staged-путь судится ДВУМЯ входами: грамматика имени И зона автора.
# Порядок — грамматика ВПЕРЕДИ: control-символ ловится и ВНУТРИ зоны (Н-39: ветвь зон не
# покрывает вход обрывка имени, грамматика покрывает).
#
# ДЕТЕКТ CONTROL-СИМВОЛОВ — через python3. GNU grep с диапазоном \x00-\x1f нестабилен в разных
# локалях (измерено: «grep: Invalid regular expression» на некоторых платформах); python
# детерминирован и по §Зоны уже задействован в gc_agent_branches для Н-60.

#
# Находка 2 адверсария (первый круг): `if … | python3 …` трактовал rc=127 от ненайденного
# python3 как «нет control-символа» — staged с переносом ВНУТРИ зоны проходил зелёным.
# Закрыто проверкой `command -v python3` ДО цикла и отказом с названной причиной.
#
# Находка 1 раунда 2 адверсария (`fake-python3-exit-1`, вердикт e344421): подменённый
# python3 (exit 0, exit 1, обрезка вывода) проходил `command -v` и давал судье
# ЛОЖНО-чистое имя. Закрыто само-канарейкой: тот же python3-конвейер обязан подтвердить
# поведение на заведомо содержащем control-символ stdin И на чистом — И по exit code,
# И по маркеру stdout. Stub `exit 0` печатает пустоту — расхождение маркера ловит; stub
# `exit 1` ловится расхождением exit code; обрезка вывода ловится пустым stdout. Любая
# неисправность python3 → канарейка красная → fail-closed rc=1 «судья не может исполнить
# проверку».
if ! command -v python3 >/dev/null 2>&1; then
  printf 'ОТКАЗ: невозможно проверить control-символ в имени — python3 отсутствует в PATH (судья не может исполнить проверку control-символов, fail-closed)\n' >&2
  exit 1
fi
_py_check() {
  python3 -c '
import sys
s = sys.stdin.read()
r = any((ord(c) < 0x20) or (ord(c) == 0x7f) for c in s)
sys.stdout.write("1" if r else "0")
sys.exit(0 if r else 1)'
}
# Канарейка: тот же конвейер на заведомо с control-символом stdin И на чистом. Оба
# прогона обязаны вернуть ожиданный exit code И маркер stdout; любое расхождение —
# подменённый/битый python3, fail-closed.
cc_out="$(printf 'a\nb' | _py_check)"
cc_rc=$?
cl_out="$(printf 'clean' | _py_check)"
cl_rc=$?
if [ "$cc_rc" -ne 0 ] || [ "$cc_out" != "1" ] || [ "$cl_rc" -ne 1 ] || [ "$cl_out" != "0" ]; then
  printf 'ОТКАЗ: судья не может исполнить проверку control-символов — канарейка не подтверждена (python3 подменён, exit≠0, 0-rc заглушка или обрезка вывода)\n' >&2
  exit 1
fi
rc=0


for f in "${staged[@]}"; do
  m="$(printf '%s' "$f" | _py_check)"
  if [ "$m" = "1" ]; then
    printf 'ОТКАЗ: имя с control-символом: %q\n' "$f" >&2
    rc=1
    continue
  fi

  # ── Контракт 019, ветвь 1: уставной класс → делегирование check_charter ─────
  # Предикат is_charter_path (CHARTER_LIB=1) проверяет живой тег ustav/1 или
  # frozen/<dir>/<NNN>/1. Делегирование: запускаем check_charter.sh на корне, наследуем
  # rc и ВЫВОД — именованные причины «изменён без разрешения владельца», «не назвала путь»,
  # «без причины» (грамматика razreshil — единый источник в check_charter.sh, фикстура
  # грамматику не переизобретает). rc 0 → путь пропущен; ненулевой → отказ с наследованным
  # текстом. ok-строка check_charter с числом просмотренных коммитов проходит наверх.
  charter_rc=0
  if is_charter_path "$f" "$ROOT"; then
    printf 'judged: %s (делегировано check_charter)\n' "$f"
    charter_out="$(bash "$SELF_DIR/check_charter.sh" "$ROOT" 2>&1)" || charter_rc=$?
    printf '%s' "$charter_out"
    if [ "$charter_rc" -ne 0 ]; then
      rc=1
    fi
    continue
  fi

  # ── Контракт 023, ветвь iii: дверь draft-пуска по тегу выдачи (Н-77(г)) ──────
  # ПЯТЬ условий ВМЕСТЕ для пропуска staged-пути contracts/<NNN>-<slug>.md под architect:
  #   1. грамматика пути contracts/[0-9][0-9][0-9]-* (case выше уже отфильтровал);
  #   2. тег id/CONTRACT/<NNN> жив локально (show-ref --verify);
  #   3. ПРОВЕНАНС = DUAL-CONTROL (вердикт 57c8141 блокер 1): три якоря ВМЕСТЕ —
  #      (3а) тег достижим на origin (ls-remote точного имени);
  #      (3б) манифест registry/contracts.tsv по ЖИВОЙ шапке refs/heads/main НА origin
  #           несёт строку «<NNN> → <tag-object-sha>»;
  #      (3в) sha-origin == sha-манифеста;
  #   4. текущая ветка wip/<NNN>/<автор>;
  #   5. contracts/<NNN>-* отсутствует в refs/heads/main.
  # Порядок проверки (контракт 023): грамматика → реестр (2) → провенанс (3) → ветка (4) →
  # приземление (5). Мёртвый тег отвергает ДО разбора ветки (реестр первичен, отказ «номер
  # <NNN> не выдан» не маскируется отказом по ветке). Self-mint и агентский origin-push
  # без манифеста → «не выдан авторитетом» прежде ветки (гейминг реестра глубже дисциплины
  # ветки). Недоступный origin → «авторитет недоступен» (fail-closed, сетевой сбой не
  # открывает дверь; имя ОТДЕЛЬНОЕ от «не выдан авторитетом»).
  #
  # FETCH МАНИФЕСТА ПО ЖИВОЙ ШАПКЕ (предмет B вердикта 31e1686): контракт требует
  # «ls-remote шапки → fetch объекта → show». Предыдущая реализация делала только локальный
  # `git cat-file -p` и ложно отказывала честному полному резерву при нереплицированном
  # объекте (URL-origin, file-path bare без alternates). Здесь `git fetch origin refs/heads/main`
  # приносит коммит + tree + blob registry/contracts.tsv; затем cat-file работает. fetch
  # сам трактуется как сетевой сбой — fail-closed «авторитет недоступен».
  if [ "$author" = "architect" ]; then
    case "$f" in
      contracts/[0-9][0-9][0-9]-*)
        base="${f##*/}"
        path_nnn="${base%%-*}"
        # 2. тег жив локально
        if ! git -C "$ROOT" show-ref --verify --quiet "refs/tags/id/CONTRACT/$path_nnn"; then
          printf 'ОТКАЗ: номер %s не выдан — спавн мимо реестра (тег id/CONTRACT/%s отсутствует)\n' "$path_nnn" "$path_nnn" >&2
          rc=1
          continue
        fi
        # 3. dual-control. Скратч — во временном каталоге $scratch_dir, НЕ в $ROOT
        # (Н-39 — скратч вне стерегомого дерева; trap на EXIT чистит на КАЖДОМ результате,
        # блокер 31e1686).
        dual_rc=0
        dual_msg=""
        # 3а. ls-remote origin tag
        sha_origin=""
        ls_tag_err="$(git -C "$ROOT" ls-remote "origin" "refs/tags/id/CONTRACT/$path_nnn" 2>&1 >"$scratch_dir/ls_tag")"
        ls_tag_rc=$?
        if [ "$ls_tag_rc" -ne 0 ]; then
          dual_rc=1; dual_msg="авторитет недоступен: ls-remote origin refs/tags/id/CONTRACT/$path_nnn завершился кодом $ls_tag_rc"
        else
          sha_origin="$(awk '{print $1}' "$scratch_dir/ls_tag" 2>/dev/null | head -1)"
          if [ -z "$sha_origin" ]; then
            dual_rc=1; dual_msg="тег $path_nnn не выдан авторитетом: тег не достижим на origin (достижимости мало — авторитет санкционирует СТРОКОЙ манифеста)"
          else
            # 3б. живая шапка origin/main + манифест
            origin_main_sha=""
            ls_main_err="$(git -C "$ROOT" ls-remote "origin" "refs/heads/main" 2>&1 >"$scratch_dir/ls_main")"
            ls_main_rc=$?
            if [ "$ls_main_rc" -ne 0 ]; then
              dual_rc=1; dual_msg="авторитет недоступен: ls-remote origin refs/heads/main завершился кодом $ls_main_rc"
            else
              origin_main_sha="$(awk '{print $1}' "$scratch_dir/ls_main" 2>/dev/null | head -1)"
              if [ -z "$origin_main_sha" ]; then
                dual_rc=1; dual_msg="авторитет недоступен: пустая шапка origin/main"
              else
                # FETCH объекта с origin (контракт 023: ls-remote шапки → fetch объекта → show).
                # Без fetch cat-file -p на ${origin_main_sha}:registry/contracts.tsv провалится
                # для URL-origin (объект не реплицирован) и даст ложный отказ честному полному
                # резерву. fetch приносит коммит + tree + blob registry/contracts.tsv; затем
                # cat-file работает. Отказ fetch трактуется как «авторитет недоступен» — тот же
                # класс, что отказ ls-remote (сетевой сбой, имя НЕ путать с «не выдан авторитетом»).
                if ! git -C "$ROOT" fetch origin refs/heads/main 2>/dev/null; then
                  dual_rc=1; dual_msg="авторитет недоступен: fetch origin refs/heads/main отказал"
                else
                  manifest_text="$(git -C "$ROOT" cat-file -p "${origin_main_sha}:registry/contracts.tsv" 2>/dev/null || true)"
                  if [ -z "$manifest_text" ]; then
                    dual_rc=1; dual_msg="тег $path_nnn не выдан авторитетом: манифест registry/contracts.tsv отсутствует на origin/main (3б)"
                  else
                    # Грамматика строки: «<NNN> → <40-hex>» — NNN ровно %03d, разделитель
                    # U+2192, 40-hex ША ОБЪЕКТА аннотированного тега.
                    # here-string (не `printf … | grep …`): SIGPIPE писателю невозможен —
                    # нет живого pipe (см. блок «## ГДЕ МЫ» ниже про Н-214/Б-1).
                    manifest_sha="$(grep -F "${path_nnn} → " <<<"$manifest_text" | head -1 | awk '{print $3}')"
                    if [ -z "$manifest_sha" ]; then
                      dual_rc=1; dual_msg="тег $path_nnn не выдан авторитетом: строка «$path_nnn → <sha>» отсутствует в манифесте origin/main (3б)"
                    elif [ "$manifest_sha" != "$sha_origin" ]; then
                      dual_rc=1; dual_msg="тег $path_nnn не выдан авторитетом: sha манифеста ($manifest_sha) ≠ sha тега на origin ($sha_origin) (3в)"
                    fi
                  fi
                fi
              fi
            fi
          fi
        fi
        if [ "$dual_rc" -ne 0 ]; then
          printf 'ОТКАЗ: %s\n' "$dual_msg" >&2
          rc=1
          continue
        fi
        # 4. текущая ветка wip/<NNN>/<автор>
        current_branch="$(git -C "$ROOT" rev-parse --abbrev-ref HEAD 2>/dev/null || echo detached)"
        expected_branch="wip/$path_nnn/architect"
        if [ "$current_branch" != "$expected_branch" ]; then
          printf 'ОТКАЗ: дверь не на своей ветке: путь %s требует ветку %s, текущая %s\n' "$f" "$expected_branch" "$current_branch" >&2
          rc=1
          continue
        fi
        # 5. contracts/<NNN>-* отсутствует в refs/heads/main
        if git -C "$ROOT" ls-tree -r --name-only refs/heads/main 2>/dev/null | grep -qE "^contracts/${path_nnn}-"; then
          printf 'ОТКАЗ: контракт %s уже приземлён в main (путь contracts/%s-* есть в refs/heads/main)\n' "$path_nnn" "$path_nnn" >&2
          rc=1
          continue
        fi
        printf 'judged: %s (дверь по тегу id/CONTRACT/%s пропущена под architect)\n' "$f" "$path_nnn"
        continue
        ;;
    esac
  fi

  # ── Контракт 031, ветвь i: дверь минта оркестратора (Н-81, расширена 049) ─
  # staged-путь registry/contracts.tsv под автором orchestrator пропускается БЕЗ
  # суда зон, если дельта держит ОДНУ ИЗ ДВУХ ФОРМ:
  #   ФОРМА ADD (только-добавление; ШЕСТЬ условий, как до 049):
  #     1. форма: ТОЛЬКО добавления (N ≥ 1 +<content>, ноль -<content>);
  #     2. грамматика каждой добавленной строки: «^[0-9]{3} → [0-9a-f]{40}$»
  #        (NNN ровно %03d, U+2192, 40-hex = ША ОБЪЕКТА аннотированного тега);
  #     3. реестр: NNN отсутствует в манифесте HEAD И в манифесте ЖИВОЙ шапки
  #        origin/main (механика 023 (iii) — ls-remote шапки → fetch → cat-file);
  #     4. провенанс-локально: тег id/CONTRACT/<NNN> жив локально (show-ref --verify),
  #        объект — ANNOTATED TAG (`cat-file -t` == `tag`); tag-object-sha == sha строки;
  #     5. провенанс-origin: тот же тег достижим на origin (ls-remote), sha на origin ==
  #        sha строки; отказ сети → «авторитет недоступен» (имя ОТДЕЛЬНОЕ от «не выдан
  #        авторитетом» — 023:289-290 дословно);
  #     6. ветка: текущая ветка = main.
  #   ФОРМА REPLACE (замена строки NNN на tag-object frozen-тега ТОГО ЖЕ NNN; ЧЕТЫРЕ условия):
  #     1. форма: дельта = ровно одна -<content> и ровно одна +<content>, NNN одинаковый
  #        у обеих; позиция строк в файле не судится (форма freeze: grep -v + дописать
  #        в конец даёт два хунка на одном NNN — обязано проходить);
  #     2. грамматика обеих сторон (как в ФОРМЕ ADD); новая сторона = tag-object
  #        аннотированного refs/tags/frozen/contracts/<NNN>/<vmax> ЛОКАЛЬНО (без ls-remote
  #        origin, §Риски 1 владелец (а)), старая сторона = tag-object id/CONTRACT/<NNN>
  #        ИЛИ refs/tags/frozen/contracts/<NNN>/<vmax-1>; vmax — наибольшее целое среди
  #        ЖИВЫХ ЛОКАЛЬНО тегов refs/tags/frozen/contracts/<NNN>/<v> по грамматике [0-9]+,
  #        той же мерой, что check_zones.sh выбирает высшую заморозку; vmax-1 < 1 — ветви (б) нет;
  #     3. провенанс обеих сторон ТОЛЬКО ЛОКАЛЬНО: show-ref --verify ∧ cat-file -t = tag ∧
  #        tag-object-sha = sha строки; ls-remote origin форма замены НЕ зовёт — отказ сети
  #        её не касается (§Инварианты п.3 контракта 049); условие 3 ADD-формы (NNN отсутствует
  #        в манифесте) к замене не применяется, так как NNN по построению есть в HEAD;
  #     4. ветка: текущая ветка = main (как ADD-форма).
  # Любая другая дельта (удаление без замены, add≥2 del≥1, разные NNN у − и +, новая сторона
  # вне правила, старая сторона вне правила) — отказ с прежним префиксом «дверь минта 031:»;
  # имена новых причин — за тем же префиксом.
  # Прочие staged-пути того же коммита судятся обычным порядком (дверь — НЕ
  # индульгенция на весь коммит, инвариант 021 :337-339).
  # Дверь действительна ТОЛЬКО для автора orchestrator: implementer/прочие агенты
  # → «вне зоны» как сегодня.
  if [ "$author" = "orchestrator" ] && [ "$f" = "$_PROFILE_REGISTRY_FILE" ]; then
    door_rc=0
    door_msg=""
    form_mode=""
    # 1. форма: ТОЛЬКО-добавление (N≥1 +строка, 0 −строк) ИЛИ замена (ровно 1 −строка, ровно 1 +строка).
    diff_out="$(git -C "$ROOT" diff --cached -U0 -- "$_PROFILE_REGISTRY_FILE" 2>/dev/null || true)"
    hunk_body="$(printf '%s\n' "$diff_out" | awk '/^@@/ { h=1; next } /^diff / { h=0 } h')"
    add_count="$(printf '%s\n' "$hunk_body" | awk '/^\+/ { c++ } END { print c+0 }')"
    del_count="$(printf '%s\n' "$hunk_body" | awk '/^-/ { c++ } END { print c+0 }')"
    if [ "$add_count" -ge 1 ] && [ "$del_count" -eq 0 ]; then
      form_mode="add"
    elif [ "$add_count" -eq 1 ] && [ "$del_count" -eq 1 ]; then
      form_mode="replace"
      # Парсим −строку и проверяем её грамматику (та же, что у +строки).
      removed_lines="$(printf '%s\n' "$hunk_body" | sed -n 's/^-\([0-9]\{3\} \xe2\x86\x92 [0-9a-f]\{40\}\)$/\1/p')"
      rem_valid="$(printf '%s\n' "$removed_lines" | awk 'NF { c++ } END { print c+0 }')"
      if [ "$rem_valid" -ne 1 ]; then
        door_rc=1; door_msg="дверь минта 031: строка не по грамматике манифеста"
      else
        rem_nnn="$(printf '%s\n' "$removed_lines" | awk 'NR==1 { print substr($0,1,3); exit }')"
        rem_sha="$(printf '%s\n' "$removed_lines" | awk 'NR==1 { print substr($0,length($0)-39); exit }')"
        if [ -z "$rem_nnn" ] || [ -z "$rem_sha" ]; then
          door_rc=1; door_msg="дверь минта 031: строка не по грамматике манифеста"
        fi
      fi
    else
      door_rc=1; door_msg="дверь минта 031: дельта манифеста не только-добавление"
    fi
    # 2. грамматика + парсинг (NNN, sha) каждой +строки (как до расширения 049).
    # ALL-LINES predicate (контракт 031/4, механизм 1, условие 2): грамматику
    # «^[0-9]{3} → [0-9a-f]{40}$» обязана держать КАЖДАЯ + содержательная строка манифеста.
    added_lines="$(printf '%s\n' "$hunk_body" | sed -n 's/^+\([0-9]\{3\} \xe2\x86\x92 [0-9a-f]\{40\}\)$/\1/p')"
    valid_count="$(printf '%s\n' "$added_lines" | awk 'NF { c++ } END { print c+0 }')"
    if [ "$valid_count" -ne "$add_count" ]; then
      door_rc=1; door_msg="дверь минта 031: строка не по грамматике манифеста"
    else
      door_pairs="$scratch_dir/door_pairs"
      : > "$door_pairs"
      while IFS= read -r ln; do
        [ -n "$ln" ] || continue
        nnn="${ln%% *}"
        sha_ln="${ln##* }"
        if [ -z "$nnn" ] || [ -z "$sha_ln" ]; then
          door_rc=1; door_msg="дверь минта 031: строка не по грамматике манифеста"
        else
          printf '%s\t%s\n' "$nnn" "$sha_ln" >> "$door_pairs"
        fi
      done <<< "$added_lines"
      # NNN − и + строк формы REPLACE должны совпадать.
      if [ "$door_rc" -eq 0 ] && [ "$form_mode" = "replace" ]; then
        add_nnn="$(awk -F'\t' 'NR==1 { print $1; exit }' "$door_pairs")"
        if [ "$add_nnn" != "$rem_nnn" ]; then
          door_rc=1; door_msg="дверь минта 031: номера − и + строк разные"
        fi
      fi
      if [ "$door_rc" -eq 0 ] && [ "$form_mode" = "add" ]; then
        head_manifest="$(git -C "$ROOT" cat-file -p "HEAD:registry/contracts.tsv" 2>/dev/null || true)"
        ls_main_err="$(git -C "$ROOT" ls-remote "origin" "refs/heads/main" 2>&1 >"$scratch_dir/ls_main031")"
        ls_main_rc=$?
        if [ "$ls_main_rc" -ne 0 ]; then
          door_rc=1; door_msg="дверь минта 031: авторитет недоступен"
        else
          origin_main_sha="$(awk '{print $1}' "$scratch_dir/ls_main031" 2>/dev/null | head -1)"
          if [ -z "$origin_main_sha" ]; then
            door_rc=1; door_msg="дверь минта 031: авторитет недоступен"
          else
            if ! git -C "$ROOT" fetch origin refs/heads/main 2>/dev/null; then
              door_rc=1; door_msg="дверь минта 031: авторитет недоступен"
            else
              origin_manifest="$(git -C "$ROOT" cat-file -p "${origin_main_sha}:registry/contracts.tsv" 2>/dev/null || true)"
              pair_fail=0
              # 3. реестр: NNN отсутствует в HEAD и в origin/main (повторный минт запрещён).
              # here-string (не `printf … | grep -q …`): SIGPIPE писателю невозможен —
              # нет живого pipe (см. блок «## ГДЕ МЫ» про Н-214/Б-1).
              while IFS=$'\t' read -r nnn sha_ln; do
                [ -n "$nnn" ] || continue
                if [ "$pair_fail" -ne 0 ]; then break; fi
                if grep -qF "${nnn} → " <<<"$head_manifest"; then
                  door_rc=1; door_msg="дверь минта 031: номер ${nnn} уже в манифесте — повторный минт"
                  pair_fail=1; break
                fi
                if grep -qF "${nnn} → " <<<"$origin_manifest"; then
                  door_rc=1; door_msg="дверь минта 031: номер ${nnn} уже в манифесте — повторный минт"
                  pair_fail=1; break
                fi
              done < "$door_pairs"
              # 4. провенанс-локально: тег id/CONTRACT/<NNN> жив, ANNOTATED, sha == sha строки.
              if [ "$pair_fail" -eq 0 ]; then
                while IFS=$'\t' read -r nnn sha_ln; do
                  [ -n "$nnn" ] || continue
                  if [ "$pair_fail" -ne 0 ]; then break; fi
                  if ! git -C "$ROOT" show-ref --verify --quiet "refs/tags/id/CONTRACT/$nnn"; then
                    door_rc=1; door_msg="дверь минта 031: тег id/CONTRACT/$nnn не жив локально"
                    pair_fail=1; break
                  fi
                  tag_obj_type="$(git -C "$ROOT" cat-file -t "refs/tags/id/CONTRACT/$nnn" 2>/dev/null || true)"
                  if [ "$tag_obj_type" != "tag" ]; then
                    door_rc=1; door_msg="дверь минта 031: тег id/CONTRACT/$nnn не аннотированный"
                    pair_fail=1; break
                  fi
                  tag_obj_sha="$(git -C "$ROOT" rev-parse "refs/tags/id/CONTRACT/$nnn" 2>/dev/null || true)"
                  if [ "$tag_obj_sha" != "$sha_ln" ]; then
                    door_rc=1; door_msg="дверь минта 031: sha строки ≠ tag-object-sha живого тега"
                    pair_fail=1; break
                  fi
                done < "$door_pairs"
              fi
              # 5. провенанс-origin: тег достижим, sha на origin == sha строки.
              if [ "$pair_fail" -eq 0 ]; then
                while IFS=$'\t' read -r nnn sha_ln; do
                  [ -n "$nnn" ] || continue
                  if [ "$pair_fail" -ne 0 ]; then break; fi
                  ls_err="$(git -C "$ROOT" ls-remote "origin" "refs/tags/id/CONTRACT/$nnn" 2>&1 >"$scratch_dir/ls_tag031")"
                  ls_rc=$?
                  if [ "$ls_rc" -ne 0 ]; then
                    door_rc=1; door_msg="дверь минта 031: авторитет недоступен"
                    pair_fail=1; break
                  fi
                  sha_origin="$(awk '{print $1}' "$scratch_dir/ls_tag031" 2>/dev/null | head -1)"
                  if [ -z "$sha_origin" ]; then
                    door_rc=1; door_msg="дверь минта 031: тег ${nnn} не выдан авторитетом: тег не достижим на origin"
                    pair_fail=1; break
                  fi
                  if [ "$sha_origin" != "$sha_ln" ]; then
                    door_rc=1; door_msg="дверь минта 031: sha тега на origin ≠ sha строки (дрейф авторитета)"
                    pair_fail=1; break
                  fi
                done < "$door_pairs"
              fi
              # 6. ветка = main.
              if [ "$pair_fail" -eq 0 ]; then
                current_branch="$(git -C "$ROOT" rev-parse --abbrev-ref HEAD 2>/dev/null || echo detached)"
                if [ "$current_branch" != "main" ]; then
                  door_rc=1; door_msg="дверь минта 031: дверь не на main"
                fi
              fi
            fi
          fi
        fi
      fi
      # ФОРМА REPLACE: 1− 1+ с тем же NNN. Только локальный провенанс; vmax — наибольшее
      # целое среди ЖИВЫХ ЛОКАЛЬНО тегов refs/tags/frozen/contracts/<NNN>/<v> (грамматика [0-9]+).
      if [ "$door_rc" -eq 0 ] && [ "$form_mode" = "replace" ]; then
        add_nnn="$(awk -F'\t' 'NR==1 { print $1; exit }' "$door_pairs")"
        add_sha="$(awk -F'\t' 'NR==1 { print $2; exit }' "$door_pairs")"
        vmax="$(git -C "$ROOT" for-each-ref --format='%(refname)' "refs/tags/frozen/contracts/$add_nnn/" 2>/dev/null \
                | awk -F/ '{ v=$NF; if (v ~ /^[0-9]+$/) print v }' \
                | sort -n | tail -1)"
        if [ -z "$vmax" ]; then
          door_rc=1; door_msg="дверь минта 031: дельта манифеста не только-добавление (нет frozen-тегов для замены)"
        else
          ref_new="refs/tags/frozen/contracts/$add_nnn/$vmax"
          if ! git -C "$ROOT" show-ref --verify --quiet "$ref_new"; then
            door_rc=1; door_msg="дверь минта 031: тег frozen/contracts/$add_nnn/$vmax не жив локально"
          else
            new_tag_type="$(git -C "$ROOT" cat-file -t "$ref_new" 2>/dev/null || true)"
            if [ "$new_tag_type" != "tag" ]; then
              door_rc=1; door_msg="дверь минта 031: тег frozen/contracts/$add_nnn/$vmax не аннотированный"
            else
              new_tag_sha="$(git -C "$ROOT" rev-parse "$ref_new" 2>/dev/null || true)"
              if [ "$new_tag_sha" != "$add_sha" ]; then
                door_rc=1; door_msg="дверь минта 031: sha новой строки ≠ tag-object-sha frozen/contracts/$add_nnn/$vmax"
              else
                # Старая сторона: tag-object id/CONTRACT/<NNN> ИЛИ frozen/contracts/<NNN>/<vmax-1>.
                old_ok=0
                ref_mint="refs/tags/id/CONTRACT/$add_nnn"
                if git -C "$ROOT" show-ref --verify --quiet "$ref_mint" \
                   && [ "$(git -C "$ROOT" cat-file -t "$ref_mint" 2>/dev/null || true)" = "tag" ] \
                   && [ "$(git -C "$ROOT" rev-parse "$ref_mint" 2>/dev/null || true)" = "$rem_sha" ]; then
                  old_ok=1
                fi
                if [ "$old_ok" -eq 0 ]; then
                  vmax_prev=$(decimal_sub1 "$vmax")
                  if [ -n "$vmax_prev" ] && [ "$vmax_prev" != "0" ]; then
                    ref_prev="refs/tags/frozen/contracts/$add_nnn/$vmax_prev"
                    if git -C "$ROOT" show-ref --verify --quiet "$ref_prev" \
                       && [ "$(git -C "$ROOT" cat-file -t "$ref_prev" 2>/dev/null || true)" = "tag" ] \
                       && [ "$(git -C "$ROOT" rev-parse "$ref_prev" 2>/dev/null || true)" = "$rem_sha" ]; then
                      old_ok=1
                    fi
                  fi
                fi
                # Единственное допущение (слово владельца 2026-11-15 через консультанта, шаг 2 из 2): 148 v4 вытеснена
                # v5 до публикации — догон строки реестра 148 идёт с v3 прямо на v5.
                if [ "$old_ok" -eq 0 ] && [ "$add_nnn" = "148" ] && [ "$vmax" = "5" ]; then
                  ref_skip="refs/tags/frozen/contracts/148/3"
                  if git -C "$ROOT" show-ref --verify --quiet "$ref_skip" \
                     && [ "$(git -C "$ROOT" cat-file -t "$ref_skip" 2>/dev/null || true)" = "tag" ] \
                     && [ "$(git -C "$ROOT" rev-parse "$ref_skip" 2>/dev/null || true)" = "$rem_sha" ]; then
                    old_ok=1
                  fi
                fi
                # Разовые допущения (слово владельца 2026-11-19 ~23:55 UTC через консультанта): REPLACE для 140/3, 140/4
                # и 193/2 не приземлялись — догон строки реестра 140 с v2 прямо на v5 и 193 с v1 прямо на v3.
                for skip in 140:5:2 193:3:1; do
                  skip_nnn=${skip%%:*}; skip_rest=${skip#*:}; skip_v=${skip_rest%%:*}; skip_prev=${skip_rest#*:}
                  if [ "$old_ok" -eq 0 ] && [ "$add_nnn" = "$skip_nnn" ] && [ "$vmax" = "$skip_v" ]; then
                    ref_skip="refs/tags/frozen/contracts/$skip_nnn/$skip_prev"
                    if git -C "$ROOT" show-ref --verify --quiet "$ref_skip" \
                       && [ "$(git -C "$ROOT" cat-file -t "$ref_skip" 2>/dev/null || true)" = "tag" ] \
                       && [ "$(git -C "$ROOT" rev-parse "$ref_skip" 2>/dev/null || true)" = "$rem_sha" ]; then
                      old_ok=1
                    fi
                  fi
                done
                if [ "$old_ok" -eq 0 ]; then
                  door_rc=1; door_msg="дверь минта 031: sha старой строки ≠ ни tag-object id/CONTRACT/$add_nnn, ни tag-object frozen/contracts/$add_nnn/$vmax_prev"
                fi
              fi
            fi
          fi
          # 4. ветка = main (REPLACE-форма тоже — §Инварианты п.3 контракта 049).
          if [ "$door_rc" -eq 0 ]; then
            current_branch="$(git -C "$ROOT" rev-parse --abbrev-ref HEAD 2>/dev/null || echo detached)"
            if [ "$current_branch" != "main" ]; then
              door_rc=1; door_msg="дверь минта 031: дверь не на main"
            fi
          fi
        fi
      fi
    fi
    if [ "$door_rc" -ne 0 ]; then
      printf 'ОТКАЗ: %s\n' "$door_msg" >&2
      rc=1
      continue
    fi
    n_added="$(wc -l < "$door_pairs" | tr -d ' ')"
    printf 'judged: %s (дверь минта 031: +%s строк ↔ живые dual-control теги)\n' "$f" "$n_added"
    continue
  fi

  # Зона автора. Каталог-префикс совпадает матчем префикса; точный файл — равенством.
  # Со-локализованная печать «напечатано ⟺ судимо» (контракт 018, класс-замыкающее усиление
  # F-4): строка `judged: <путь>` идёт НЕПОСРЕДСТВЕННО ПЕРЕД zones_match_path, в той же итерации;
  # путь, отказанный грамматикой имени, сюда не доходит — дублей в judging-loop грамматики нет.
  printf 'judged: %s\n' "$f"
  if ! zones_match_path "$out" "$author" "$f"; then
    printf 'ОТКАЗ: вне зоны: %s\n' "$f" >&2
    rc=1
  fi
done

if [ "$rc" -eq 0 ]; then
  printf 'ok: staged в зоне автора %s (%d путь/путей)\n' "$author" "${#staged[@]}"
fi
exit "$rc"
