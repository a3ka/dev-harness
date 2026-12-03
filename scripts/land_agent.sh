#!/usr/bin/env bash
# Барьер приземления (контракт 016, срез 3): merge --no-ff identity ОРКЕСТРАТОРА на main.
#
# Зачем: без явного приземления `git merge` берёт identity ВЫЗЫВАЮЩЕГО, и коммит подписан чужим
# именем — размывает authorship/committer пару и ломает судью зон (Q3, И-9). merge --no-ff
# обязателен: fast-forward стирал бы ветку wip/* из reflog-графа и терял бы автора работы.
#
# АРГУМЕНТЫ (CLI деталь реализации):
#   --branch ИМЯ         wip/<NNN>/<автор>, имя ветки для приземления (обязательно);
#   --worktree ПУТЬ      путь к worktree, где лежит предмет (обязательно);
#   --root КАТАЛОГ       корень репозитория (по умолчанию cwd);
#   --orchestrator ИМЯ   имя merge-коммита (по умолчанию orchestrator).
#
# ПРЕДМЕТ ОБЯЗАН БЫТЬ В HEAD worktree (И-8). Грязный главный чекаут → rc 1 (И-7).
# Сцепка+реестр ролей: committer==author у диапазона wip-ветки — проверка ДО merge.
# Строки-санкции ветки (И-10, контракт 065): РАЗРЕШИЛ-ВЛАДЕЛЕЦ/ALLOW-ARTIFACT-DELETE
# из тел коммитов диапазона переносятся в тело merge-коммита ДОСЛОВНО; синтез запрещён
# (зло-ленд без строки остаётся красным для check_charter). Первый абзац «land: <ветка>»
# сохранён.
#
# КОНФЛИКТ ПРИ ЛЕНДЕ (контракт 238, LAND-GENERATED): отказ `merge --no-ff` разрешается
# автоматически в ЕДИНСТВЕННОМ случае — конфликт ТОЛЬКО в generated-файле из белого
# списка, заданного КОДОМ этого скрипта. Тогда веточный ci.yml сверяется с реальной
# генерацией из веточных источников (ручной дрейф — отказ), конфликт снимается
# регенерацией на автоматически слитом реестре (настоящий gen_ci_steps.sh --write, затем
# --check с rc 0 ДО merge-коммита), и тело merge-коммита получает отдельный второй
# абзац-след резолюции. Любой иной конфликт и любой отказ самой резолюции —
# `merge --abort` (main HEAD, индекс и tracked-дерево побайтно прежние, MERGE_HEAD нет)
# и прежняя именованная причина merge-отказа с rc 1. Обычный бесконфликтный ленд,
# identity, frozen и санкции не меняются.
#
# КОНТРАКТ ВЫХОДА (контракт 022, ветвь C, И-6): rc 0 при успехе означает «посажено
# ЛОКАЛЬНО» — вывод содержит строку «LANDED main=<sha> branch=<…>», ветка wip/<NNN>/<автор>
# снесена, ref main в главном чекауте сдвинут. ПУШ НЕ ДЕЛАЕТСЯ: «авто-пуш land_agent»
# демонтирован ЦЕЛИКОМ (боль Н-78 — побочный эффект вне нормы роли, оркестратор о нём
# не знал, amend переписал публичный коммит; аналогично «пуш под условием существования
# refs/heads/main» неразличим с безусловным на НЕпустом origin, тестовый И-6 держит
# различение). Публикация — отдельный шаг оркестратора по роли (roles/orchestrator.md).
# rc 1 именованный отказ; rc 2 — нечем проверить.
#
# IDENTITY ОРКЕСТРАТОРА (контракт 238, И4): merge-коммит подписывается оркестратором
# ПО ВСЕМ ЧЕТЫРЁМ полям — author и committer, имя и email. Git отдаёт приоритет
# переменным окружения GIT_AUTHOR_*/GIT_COMMITTER_* над `-c user.name/-c user.email`,
# поэтому identity задаётся этими четырьмя переменными ЯВНО и проверяется ДО merge:
# отказ по identity атомарен — main HEAD, индекс и tracked-дерево побайтно прежние.
# Тело merge-коммита резолюции: первый абзац «land: <ветка>», отдельный ВТОРОЙ —
# точные байты следа LG_GENERATED_TRACE, санкции И-10 дословно ТРЕТЬИМ абзацем.
#
# Коды возврата: 0 — посажено локально, 1 — именованный отказ (identity расщеплена /
# identity оркестратора не применилась / имя вне реестра / грязный main / нет предмета
# в HEAD worktree / frozen-тег нарушен), 2 — нечем проверить.
set -euo pipefail

unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE GIT_OBJECT_DIRECTORY \
      GIT_ALTERNATE_OBJECT_DIRECTORIES GIT_TEMPLATE_DIR GIT_CEILING_DIRECTORIES
export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null

SELF_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck disable=SC1091
. "$SELF_DIR/lib_zones.sh"

usage() {
  cat >&2 <<USAGE
использование: land_agent.sh --branch ИМЯ [--worktree ПУТЬ] [--root КАТАЛОГ] [--orchestrator ИМЯ]
USAGE
  exit 1
}

branch_arg=""
wt_arg=""
root_arg=""
orchestrator="orchestrator"

while [ "$#" -gt 0 ]; do
  case "$1" in
    --branch)        branch_arg="${2:?}"; shift 2 ;;
    --worktree)      wt_arg="${2:?}"; shift 2 ;;
    --root)          root_arg="${2:?}"; shift 2 ;;
    --orchestrator)  orchestrator="${2:?}"; shift 2 ;;
    --help|-h)       usage ;;
    *)               printf 'land_agent: неизвестный аргумент: %s\n' "$1" >&2; usage ;;
  esac
done

[ -n "$branch_arg" ] || { printf 'land_agent: --branch обязателен\n' >&2; usage; }
[ -n "$wt_arg" ] || { printf 'land_agent: --worktree обязателен\n' >&2; usage; }

# ── IDENTITY ОРКЕСТРАТОРА (И-4 контракта 238) ─────────────────────────────────
# Git отдаёт приоритет переменным окружения GIT_AUTHOR_*/GIT_COMMITTER_* над
# `-c user.name/-c user.email`: унаследованное окружение вызова (например,
# GIT_AUTHOR_NAME=intruder) подменяло автора merge-коммита — author и committer
# расходились (К-10 вердикта Adv238a). Identity оркестратора задаётся ЯВНО всеми
# четырьмя полями (author и committer, имя и email) ДО любого git-действия, а
# проверяется ДО merge: отказ по identity атомарен — HEAD, индекс и
# tracked-дерево побайтно прежние.
ORCH_NAME="$orchestrator"
ORCH_EMAIL="${orchestrator}@dev-harness.local"
export GIT_AUTHOR_NAME="$ORCH_NAME"
export GIT_AUTHOR_EMAIL="$ORCH_EMAIL"
export GIT_COMMITTER_NAME="$ORCH_NAME"
export GIT_COMMITTER_EMAIL="$ORCH_EMAIL"

command -v git >/dev/null 2>&1 || { printf 'NOT_IMPLEMENTED: нет git\n' >&2; exit 2; }

# Корень репозитория. Главное дерево (НЕ worktree) — где HEAD main и где merge произойдёт.
if [ -z "$root_arg" ]; then
  ROOT="$(pwd -P 2>/dev/null || pwd)"
else
  ROOT="$(cd "$root_arg" 2>/dev/null && pwd -P 2>/dev/null)" || {
    printf 'NOT_IMPLEMENTED: %s не каталог\n' "$root_arg" >&2; exit 2; }
fi
git -C "$ROOT" rev-parse --git-dir >/dev/null 2>&1 \
  || { printf 'NOT_IMPLEMENTED: %s не репозиторий git\n' "$ROOT" >&2; exit 2; }

# Worktree — где живёт предмет. Канонизируем.
WT="$(cd "$wt_arg" 2>/dev/null && pwd -P 2>/dev/null)" || {
  printf 'NOT_IMPLEMENTED: %s не каталог\n' "$wt_arg" >&2; exit 2; }

g() { git -C "$ROOT" "$@"; }
gw() { git -C "$WT" "$@"; }

# Проверка identity ДО merge: git сам сообщает, какую identity он подставит в
# следующий коммит («Имя <почта> <время> <зона>»). Расхождение с identity
# оркестратора — именованный отказ rc 1 ДО merge: main HEAD, индекс и
# tracked-дерево побайтно прежние (атомарный отказ по identity).
lg_refuse_identity() {
  printf 'ОТКАЗ: identity оркестратора не применилась: author=%s committer=%s, ожидалось %s <%s> — merge не начат\n' \
    "$1" "$2" "$ORCH_NAME" "$ORCH_EMAIL" >&2
  exit 1
}

lg_check_identity() {
  local lg_author lg_committer
  lg_author="$(g var GIT_AUTHOR_IDENT 2>/dev/null || true)"
  lg_committer="$(g var GIT_COMMITTER_IDENT 2>/dev/null || true)"
  case "$lg_author" in
    "$ORCH_NAME <$ORCH_EMAIL>"|"$ORCH_NAME <$ORCH_EMAIL> "*) : ;;
    *) lg_refuse_identity "$lg_author" "$lg_committer" ;;
  esac
  case "$lg_committer" in
    "$ORCH_NAME <$ORCH_EMAIL>"|"$ORCH_NAME <$ORCH_EMAIL> "*) : ;;
    *) lg_refuse_identity "$lg_author" "$lg_committer" ;;
  esac
}

lg_check_identity

# Ветка wip/<NNN>/<автор> должна существовать.
if ! g show-ref --verify --quiet "refs/heads/$branch_arg"; then
  printf 'ОТКАЗ: ветка %s не существует — приземлять нечего\n' "$branch_arg" >&2
  exit 1
fi

# И-7: грязный главный чекаут → rc 1. Главное дерево — рабочее дерево, к которому привязан
# refs/heads/main (НЕ worktree с wip/*). Детект через `git status --porcelain` без -uall
# (А-30: readdir-глоб, не точечный прогон).
if [ -n "$(git -C "$ROOT" status --porcelain)" ]; then
  printf 'ОТКАЗ: главное дерево загрязнено мимо worktree — приземление отвергнуто\n' >&2
  exit 1
fi

# И-8: предмет ОБЯЗАН быть в HEAD worktree. Две независимые проверки:
#   (a) wt_head != main_head — иначе ветка пуста (частный случай приёмки-OK-без-ветки);
#   (b) wt_head == tip_sha  — иначе в worktree лежит ЧУЖОЙ предмет и merge перенесёт его
#       на main. R016-1: до фикса проверка (b) отсутствовала, merge исполнялся, и лишь
#       постфактум И-4 краснел из-за не-снесённого чужого worktree; main был мутирован.
# tip_sha поднимается выше, чтобы (b) не зависел от порядка с И-9 ниже.
wt_head="$(gw rev-parse HEAD)"
main_head="$(g rev-parse main)"
tip_sha="$(g rev-parse "refs/heads/$branch_arg")"
if [ "$wt_head" = "$main_head" ]; then
  printf 'ОТКАЗ: HEAD worktree не отличается от main — предмета в ветке нет (И-8)\n' >&2
  exit 1
fi
if [ "$wt_head" != "$tip_sha" ]; then
  printf 'ОТКАЗ: HEAD worktree %s не совпадает с tip ветки %s — предмет не в worktree (И-8)\n' \
    "${wt_head:0:8}" "${tip_sha:0:8}" >&2
  exit 1
fi

# И-9: committer == author в диапазоне main..HEAD. Здесь идёт СЦЕПКА ПАРЫ ПОЛЕЙ —
# committer==author. Расцепка (committer != author) → rc 1 поимённо.
# Диапазон: main..<tip ветки>, где tip = refs/heads/<branch_arg> (см. И-8 выше).
range="main..$tip_sha"
if [ -z "$(g rev-list "$range" 2>/dev/null)" ]; then
  # Пустой диапазон (fast-forward до main) — уже поймали И-8.
  printf 'ОТКАЗ: ветка %s не несёт коммитов относительно main\n' "$branch_arg" >&2
  exit 1
fi
while IFS= read -r sha; do
  [ -n "$sha" ] || continue
  an="$(g log -1 --format='%an' "$sha")"
  cn="$(g log -1 --format='%cn' "$sha")"
  # ГРАНДФАЗЕР И-9 (слово владельца 2026-10-16, рекомендация консультанта Astra, Н-293):
  # восемь исторических коммитов контракта 105 (предки frozen/contracts/105/1) созданы
  # оркестратором под identity architect/critic (author≠committer). Тег не переставляется,
  # история не переписывается. Исключение ТОЛЬКО из сравнения author/committer; членство
  # committer в реестре ролей (ниже), И-3, зоны и устав проверяются как обычно. Другие SHA — нет.
  # ГРАНДФАЗЕР И-9 (слово владельца 2026-12-01, R-0397): три коммита контракта 217 Complior-back
  # (48a9deb6, 67c10db0, 9c87b339) созданы оркестратором под identity architect; frozen 217/1–3
  # стоят на их потомках. Исключение ТОЛЬКО из сравнения author/committer, как выше.
  case "$sha" in
    8bf82cbe495b7c0a9248205018e35098649c1601|84552398e40688b506a92dab35c5c6016165356d|\
    33476a1ef8d831e460497662c7688f452d1221b8|4d5fdfa275bb1f81b41f8f7c6402494b6fcb9197|\
    eb5668c6acea9d0f9232cb8ccd0d7e181f521315|b681c5e3a82802f95259f1d6273a90173d083cd0|\
    3d0226154a3ab4be215ba08f123c99f4671a81df|f3bf76d664fb4c09d815fe4cfe4eb1a7547a7448|\
    48a9deb60706d00ca790891a3daf5dfe5806bc2b|67c10db05370354a122b40eb8c1549aac745306e|\
    9c87b339aec85ae599bd7cb9b640b7c2bed6c5c5)
      continue ;;
  esac
  if [ "$an" != "$cn" ]; then
    printf 'ОТКАЗ: identity расщеплена: %s author=%s committer=%s — committer и author обязаны совпадать (И-9)\n' \
      "${sha:0:8}" "$an" "$cn" >&2
    exit 1
  fi
done < <(g rev-list "$range")

# И-9 (продолжение): committer каждого коммита диапазона обязан быть в реестре ролей
# замороженных контрактов. Реестр — авторы ЗОНА-строк (тот же список, что собирает
# check_zones, через lib_zones). Это СЦЕПКА+РЕЕСТР делает поле check_zones (author)
# тождественным полю land_agent (committer).
out="$(zones_load "$ROOT" 2>/dev/null)" || {
  printf 'NOT_IMPLEMENTED: реестр заморозок недоступен\n' >&2; exit 2; }
trap 'rm -rf "$out"' EXIT
author_set="$(awk -F'\t' '{print $1}' "$out/zones_scoped" | sort -u)"
while IFS= read -r sha; do
  [ -n "$sha" ] || continue
  cn="$(g log -1 --format='%cn' "$sha")"
  # ТОЧНОЕ ЧЛЕНСТВО В РЕЕСТРЕ (И-9, находка 1 адверсария): case-шаблон `*"$cn"*` ранее
  # совпадал с подстрокой — committer=imple пропускался против реестра `implementer`.
  # Здесь членство — по строкам реестра (новая строка = разделитель записей от
  # `awk | sort -u`); grep -qxF «fixed string на целой строке» ловит имя в любой
  # позиции (первая/середина/последняя) и отказывает подстроке.
  if ! printf '%s\n' "$author_set" | grep -qxF "$cn"; then
    printf 'ОТКАЗ: имя вне реестра ролей: %s — committer %s не объявлен ни одной ЗОНА-строкой замороженных контрактов (И-9)\n' \
      "${sha:0:8}" "$cn" >&2
    exit 1
  fi
done < <(g rev-list "$range")

# Замороженные теги (И-3): ДО merge фиксируем blob-имена всех frozen/* файлов, чтобы после
# merge убедиться, что они НЕ изменились. Побайтовая сверка с блобом высшей заморозки — то же,
# что в check_contract_frozen.
mkdir -p "$ROOT/tmp"
TMPF="$(mktemp -d "$ROOT/tmp/land_agent.XXXXXX")"
trap 'rm -rf "$TMPF" "$out"' EXIT
g for-each-ref --format='%(refname)' 'refs/tags/frozen/' 2>/dev/null | sort > "$TMPF/tags_before" || : > "$TMPF/tags_before"
# ── И-10 (контракт 065): перенос строк-санкций ветки в тело merge-коммита ─────
# check_charter (019 И-7) судит merge по дельте к ПЕРВОМУ родителю: ленд ветки с
# санкционированной frozen-правкой (строка РАЗРЕШИЛ-ВЛАДЕЛЕЦ в теле КОММИТА ВЕТКИ)
# создавал merge с уставной дельтой и без строки — и красил CI (боли 037/043/045,
# 060: merge f2b911f, санкция в веточном 7b0bc92). Переносятся строки тех же
# грамматик, что читают razreshil() в check_charter и разбор ALLOW в check_protected:
# маркер РАЗРЕШИЛ-ВЛАДЕЛЕЦ: либо ALLOW-ARTIFACT-DELETE: в ПЕРВОЙ КОЛОНКЕ строки тела.
# Перенос ДОСЛОВНЫЙ (байты не меняются; --cleanup=verbatim ниже не даёт git стрипнуть
# строки), дедупликация — только точных повторов. СИНТЕЗ ЗАПРЕЩЁН: строки берутся
# исключительно из тел коммитов диапазона main..tip, поэтому зло-ленд ветки без
# строки даёт merge-тело без строки и остаётся красным для check_charter.
g log --format=%B "$range" | awk '(/^РАЗРЕШИЛ-ВЛАДЕЛЕЦ:/ || /^ALLOW-ARTIFACT-DELETE:/) && !seen[$0]++' > "$TMPF/sanctions"
# Сообщение merge: первый абзац И-6/016 сохранён, строки-санкции — следующими строками
# без отступа (первая колонка — требование грамматики). Пустое множество строк даёт
# сообщение байт-в-байт как до 065.
{
  printf 'land: %s\n' "$branch_arg"
  cat "$TMPF/sanctions"
} > "$TMPF/msg"

# Готовим env-identity для merge. git -c ... -c ... выставляет identity для ОДНОГО вызова.
# Это и есть merge identity ОРКЕСТРАТОРА, зашитая в скрипте, а не наследуемая (контракт Q2/Q3).
MERGE_ARGS=(
  -c user.name="$orchestrator"
  -c user.email="${orchestrator}@dev-harness.local"
  -c commit.gpgsign=false
)

# ── 238 (контракт 238, LAND-GENERATED): резолюция конфликта при ленде ─────────
# Белый список допуска — КОНСТАНТА КОДА этого скрипта (главная копия). Копия
# scripts/land_agent.sh из ветки или из автоматически слитого дерева источником
# допуска НЕ является: значение задано литералом ниже и нигде не перечитывается
# из дерева, из CLI или из ENV. Список не расширяем: единственный элемент.
LG_GENERATED_PATH='.github/workflows/ci.yml'
# Канонические байты следа резолюции — отдельный второй абзац тела merge-коммита
# (И4). Парсящей грамматики внешнего ввода это не вводит: байты заданы константой.
LG_GENERATED_TRACE='LAND-GENERATED: .github/workflows/ci.yml; gen_ci_steps.sh --write; gen_ci_steps.sh --check rc=0'

# И5: отказ резолюции — `merge --abort` (main HEAD, индекс и tracked-дерево побайтно
# прежние, MERGE_HEAD отсутствует, ветка/tip/worktree предмета сохранены), затем
# прежняя именованная причина merge-отказа.
lg_refuse_merge() {
  g merge --abort >/dev/null 2>&1 || true
  printf 'ОТКАЗ: merge --no-ff %s отказал — конфликт или иная ошибка git (LAND_GENERATED: %s)\n' \
    "$branch_arg" "$1" >&2
  exit 1
}

# Резолюция конфликта ленда: единственный допустимый случай — конфликт ТОЛЬКО в
# generated-файле из белого списка кода. Всё прочее — прежний именованный отказ.
lg_resolve_generated() {
  local lg_path
  local -a lg_unmerged=()

  # (И2) Множество РЕАЛЬНО unmerged-путей — Git plumbing с NUL-разделителем: имена
  # путей — произвольные допустимые байты, не строки для regex/glob.
  while IFS= read -r -d '' lg_path; do
    [ -n "$lg_path" ] || continue
    lg_unmerged+=("$lg_path")
  done < <(g diff --name-only --diff-filter=U -z)
  # Отказ merge без unmerged-путей — не предмет регенерации.
  [ "${#lg_unmerged[@]}" -gt 0 ] || lg_refuse_merge 'NO_UNMERGED_PATHS'

  # (И2) Авторезолюция допустима ТОЛЬКО если ВСЕ пути буквально входят в список кода.
  for lg_path in "${lg_unmerged[@]}"; do
    [ "$lg_path" = "$LG_GENERATED_PATH" ] || lg_refuse_merge 'OUTSIDE_LIST'
  done

  # (И3) Ручной дрейф веточного генерата: веточный ci.yml обязан соответствовать
  # реальной генерации из веточных источников. Сверка — на развёрнутом tip ветки.
  mkdir -p "$TMPF/branch"
  g archive "$tip_sha" | tar -x -C "$TMPF/branch" || lg_refuse_merge 'BRANCH_SNAPSHOT_FAILED'
  [ -f "$TMPF/branch/scripts/gen_ci_steps.sh" ] || lg_refuse_merge 'BRANCH_GENERATOR_MISSING'
  bash "$TMPF/branch/scripts/gen_ci_steps.sh" --check --root "$TMPF/branch" >/dev/null 2>&1 \
    || lg_refuse_merge 'BRANCH_GENERATED_DRIFT'

  # (И3) Регенерация на АВТОМАТИЧЕСКИ слитом реестре: статическая оболочка workflow —
  # из прежнего main, тела блоков — из настоящего генератора. --write, затем --check
  # с rc 0 ДО merge-коммита; отказ любой из команд запрещает ленд.
  g show "$main_head:$LG_GENERATED_PATH" > "$ROOT/$LG_GENERATED_PATH" \
    || lg_refuse_merge 'MAIN_SHELL_RESTORE_FAILED'
  bash "$ROOT/scripts/gen_ci_steps.sh" --write --root "$ROOT" >/dev/null 2>&1 \
    || lg_refuse_merge 'GENERATOR_WRITE_FAILED'
  bash "$ROOT/scripts/gen_ci_steps.sh" --check --root "$ROOT" >/dev/null 2>&1 \
    || lg_refuse_merge 'GENERATOR_CHECK_FAILED'
  g add -- "$LG_GENERATED_PATH" || lg_refuse_merge 'RESOLUTION_STAGE_FAILED'

  # (И4) Тело merge-коммита: первый абзац «land: <ветка>», ОТДЕЛЬНЫЙ второй абзац —
  # ровно след резолюции (LG_GENERATED_TRACE), санкции И-10 дословно — ОТДЕЛЬНЫМ
  # третьим абзацем после следа (синтез запрещён). Без санкций абзацев ровно два.
  {
    printf 'land: %s\n\n' "$branch_arg"
    printf '%s\n' "$LG_GENERATED_TRACE"
    [ ! -s "$TMPF/sanctions" ] || printf '\n'
    cat "$TMPF/sanctions"
  } > "$TMPF/msg_generated"
  git -C "$ROOT" -c user.name="$orchestrator" -c user.email="${orchestrator}@dev-harness.local" \
    -c commit.gpgsign=false commit --cleanup=verbatim -F "$TMPF/msg_generated" >/dev/null 2>&1 \
    || lg_refuse_merge 'RESOLUTION_COMMIT_FAILED'
}

# MERGE --no-ff на main. Слияние выполняет САМ СКРИПТ (И-1: наблюдается переход, не состояние).
# Делается из главного дерева, поскольку это merge main-ветки.
# ВАЖНО: не делаем `cd` в worktree — main приземляется из основного checkout, и `git merge`
# И-5: grep-канарейка требует, чтобы В ОДНОЙ СТРОКЕ с `git merge` стояла явная identity.
# Подстановка через переменную канарейку обходит — grep ищет буквально `user.(name|email)=`
# в той же строке, что и `merge`. Потому пишем identity литералом.
if ! git -C "$ROOT" -c user.name="$orchestrator" -c user.email="${orchestrator}@dev-harness.local" -c commit.gpgsign=false merge --no-ff --cleanup=verbatim -F "$TMPF/msg" "$branch_arg" >/dev/null 2>&1; then
  # 238: отказ merge разрешается автоматически ТОЛЬКО для конфликта исключительно в
  # generated-файле из белого списка кода. Любой иной конфликт, непредметный отказ
  # merge и отказ самой резолюции — `merge --abort` и прежняя именованная причина
  # merge-отказа с rc 1 (И5).
  lg_resolve_generated
fi

# Сверка после merge: identity merge-коммита == оркестратор ПО ВСЕМ ЧЕТЫРЁМ полям
# (author и committer, имя и email) — И-9 продолжается, И-4 контракта 238.
new_main="$(g rev-parse main)"
merge_an="$(g log -1 --format='%an' "$new_main")"
merge_ae="$(g log -1 --format='%ae' "$new_main")"
merge_cn="$(g log -1 --format='%cn' "$new_main")"
merge_ce="$(g log -1 --format='%ce' "$new_main")"
if [ "$merge_an" != "$ORCH_NAME" ] || [ "$merge_ae" != "$ORCH_EMAIL" ] \
   || [ "$merge_cn" != "$ORCH_NAME" ] || [ "$merge_ce" != "$ORCH_EMAIL" ]; then
  # Отказ по identity атомарен: main HEAD, индекс и tracked-дерево — побайтно прежние.
  g update-ref refs/heads/main "$main_head" >/dev/null 2>&1 || true
  g reset --hard "$main_head" >/dev/null 2>&1 || true
  printf 'ОТКАЗ: merge-коммит подписан %s|%s|%s|%s (author|email|committer|email), ожидалось %s|%s|%s|%s — identity оркестратора не применилась\n' \
    "$merge_an" "$merge_ae" "$merge_cn" "$merge_ce" \
    "$ORCH_NAME" "$ORCH_EMAIL" "$ORCH_NAME" "$ORCH_EMAIL" >&2
  exit 1
fi

# И-1: main^1 == main_before, main^2 == tip. Проверяем.
main_parent1="$(g rev-parse 'main^1')"
main_parent2="$(g rev-parse 'main^2')"
# main_before — HEAD main ДО merge, зафиксированный выше.
main_before="$main_head"
if [ "$main_parent1" != "$main_before" ]; then
  printf 'ОТКАЗ: main^1 (%s) != main_before (%s) — первый родитель не main\n' \
    "${main_parent1:0:8}" "${main_before:0:8}" >&2
  exit 1
fi
if [ "$main_parent2" != "$tip_sha" ]; then
  printf 'ОТКАЗ: main^2 (%s) != tip (%s) — второй родитель не ветка\n' \
    "${main_parent2:0:8}" "${tip_sha:0:8}" >&2
  exit 1
fi

# И-3: после приземления ВСЕ frozen/* теги достижимы из HEAD и побайтово равны блобам
# высшей заморозки. Идём по каждому файлу refs/tags/frozen/contracts/<NNN>/<v>^{commit} и
# сверяем блоб.
g for-each-ref --format='%(refname)' 'refs/tags/frozen/contracts/' 2>/dev/null | sort > "$TMPF/tags_after" || : > "$TMPF/tags_after"
fails_frozen=0
while IFS= read -r t; do
  [ -n "$t" ] || continue
  # Берём файлы contracts/ из этого тега и сверяем с HEAD.
  while IFS= read -r f; do
    [ -n "$f" ] || continue
    head_blob="$(g rev-parse --verify --quiet "HEAD:$f" 2>/dev/null || true)"
    tag_blob="$(g rev-parse --verify --quiet "${t}^{commit}:$f" 2>/dev/null || true)"
    if [ -z "$tag_blob" ]; then
      printf 'FAIL: %s заморожен, но файла %s в коммите заморозки нет\n' "$t" "$f" >&2
      fails_frozen=$((fails_frozen + 1))
      continue
    fi
    if [ "$head_blob" != "$tag_blob" ]; then
      printf 'FAIL: %s изменён без новой заморозки (%s vs %s)\n' "$f" "$head_blob" "$tag_blob" >&2
      fails_frozen=$((fails_frozen + 1))
    fi
  done < <(g ls-tree -r --name-only "${t}^{commit}" -- ':(literal)contracts/' 2>/dev/null \
            | awk -v t="$t" '
                match($0, /contracts\/[0-9]+-[a-z0-9-]+\.md$/) { print; exit }
              ')
done < "$TMPF/tags_after"
if [ "$fails_frozen" -gt 0 ]; then
  printf 'ОТКАЗ: замороженные контракты изменились в результате приземления (И-3)\n' >&2
  exit 1
fi


# Снос worktree и ветки wip/<NNN>/<автор> (И-4: после приземления веток wip/<NNN>/<автор>
# нет в for-each-ref). ПОРЯДОК НЕСУЩИЙ: пока worktree жив, ветка в нём вычекана, и
# `git branch -D` отказывает «used by worktree» — ветка переживала приземление, а И-4
# молча не держался (замер: for-each-ref после rc=0 печатал refs/heads/wip/001/implementer).
# Поэтому сначала снимается worktree, потом удаляется ветка, и результат НАБЛЮДАЕТСЯ.
g worktree remove --force "$WT" 2>/dev/null || true
g branch -D "$branch_arg" 2>/dev/null || true
if g show-ref --verify --quiet "refs/heads/$branch_arg"; then
  printf 'ОТКАЗ: ветка %s пережила приземление — И-4 не держится\n' "$branch_arg" >&2
  exit 1
fi

# Финал — на stdout имя нового HEAD main и имя ветки.
printf 'LANDED main=%s branch=%s\n' "$new_main" "$branch_arg"

