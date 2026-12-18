#!/usr/bin/env bash
# ДВЕРЬ ПРЕДДВЕРИЯ СУДЕЙСКОЙ ПРОВОДКИ (контракт 172).
#
# ЧТО ДЕЛАЕТ. Публичная дверь вокруг судейского спавна: готовит объект
# (OBJECT), внешнее состояние (SOSTOJANIE), чистоту манифестов и детектора
# утечки ПЕРЕД КАЖДЫМ спавном судьи; fast-forward'ит основной чекаут после
# fetch; проверяет границу судейского вердикта; требует чистоты archive/*.
# Форма prepare дополнительно удостоверяет успех (071 v3): nonce экземпляра
# созданной Git-регистрации и запись RUNTIME_PREPARE_071 во внешнем учёте.
#
# ВЫЗОВ (грамматика argv замкнута, семь форм):
#   bash scripts/pre_judge.sh prepare   --repo R --branch B --sostojanie S [--timeout T] [--role ROLE]
#   bash scripts/pre_judge.sh sync-main --repo R
#   bash scripts/pre_judge.sh verdict   --repo R --file V
#   bash scripts/pre_judge.sh archive   --repo R
#   bash scripts/pre_judge.sh setup     --repo R --object O --subject N --role ROLE
#   bash scripts/pre_judge.sh architecture-prepare --repo R --project P --repository OWNER/REPO --pr N --head SHA40
#   bash scripts/pre_judge.sh architecture-verdict --repo R --project P --repository OWNER/REPO --pr N --head SHA40 --file V --critic-session ID
#
# Коды возврата:
#   0 — преддверие готово. Машинный вывод — stdout (OBJECT=, RUNTIME_WORKTREE=,
#        SOSTOJANIE=, MAIN=, VERDICT_BRANCH=, ARCHIVE_WORKTREE=), диагностика —
#        stderr.
#   1 — именованный отказ: ПЕРВАЯ строка stderr — «ОТКАЗ: <КОД>», следом —
#        готовая команда или пояснение (никогда в той же строке).
#   2 — нечем проверить (NOT_IMPLEMENTED): нет git/bash, нет репозитория, нет
#        детектора утечки, git не отдал нужный ref. Фиктивного зелёного не бывает.
#
# ФОРМА setup (контракт 229, Г-1) — отдельная ветка: своя грамматика argv и свои
# коды. Готовая среда — stdout в три строки (OBJECT=, JUDGE_SCRATCH=,
# JUDGE_BRANCH=); отказ hook — rc 2 с «БЛОК-СРЕДЫ: hooks.judgeSetup rc=<rc>»
# (среда, не дефект продукта); неверный OBJECT/ветка/роль/предмет — rc 1 с
# «POLICY_INVALID: <причина>».
#
# ИМЕНОВАННЫЕ ОТКАЗЫ (rc 1):
#   NE_POLNYJ_VHOD        — неполный/некорректный вход: нет --branch/--sostojanie/
#                           --file/--repo, S не абсолютный, --timeout не число
#   VETKA_NE_FIT_AUTORA   — --branch не вида wip/<NNN>/<автор>
#   VETKA_NET_LOKALNO     — локальной ветки --branch в репозитории нет
#   VETKA_NE_OPUBLIKOVANA — origin/B отсутствует либо tip разошёлся с локальным
#   OBJECT_NE_KANONICHEN — носитель не сохраняет канонический OBJECT предмета:
#                           общий resolver (scripts/zamok_predmeta.sh --object)
#                           отверг tip (пустая дельта, неразрешённый вердиктный
#                           хвост) либо runtime-checkout не создан
#   SOSTOJANIE_V_CHECKOUT — состояние внутри основного чекаута
#   SOSTOJANIE_NE_NAIDEN  — каталога состояния по --sostojanie нет
#   MANIFESTY_NE_UBRANY   — манифесты .omp/context/*.tsv не убраны за --timeout
#   CHECK_NO_LEAK_KRASEN  — scripts/check_no_leak.sh --check <R> вернул rc≠0
#   RUNTIME_FAKT_NE_UDOSTOVEREN — удостоверение успешного prepare (071 v3) не
#                           записано: nonce экземпляра Git-регистрации либо
#                           строка RUNTIME_PREPARE_071 во внешнем учёте
#                           S/uchet.jsonl
#   MAIN_NE_FAST_FORWARD  — main разошёлся с origin/main (divergence или локальный
#                           ahead); локальный tip НЕ тронут, автосброса нет
#   MAIN_NE_CHISTY        — в основном чекауте есть незакоммиченные правки
#                           tracked-файлов: ff их перезаписал бы
#   NE_NA_MAIN            — checkout не на ветке main
#   VERDIKT_V_MAIN        — вердикт уже staged либо committed в main
#   NE_SUDJSKAJA_VETKA    — ветка не судейская
#   KARTA_NE_SHTATNA      — карта классов вердикта не штатна (контракт 232 И7/И8):
#                           дверь карты обязательна, если выполнено ЛЮБОЕ из
#                           оснований: контракт ПРЕДЪЯВЛЕННОГО предмета (имя
#                           файла contracts-<NNN>-… либо строка «СУД: …
#                           предмет=<NNN>»; имя ветки предметом НЕ является) со
#                           «СДАЧА:» в effective contracts/<NNN>-*.md — либо
#                           прежний HEAD-блоб вердикта со штатным заголовком
#                           карты — либо самостоятельная штатная строка
#                           «## Карта классов» в РАБОЧИХ байтах предъявленного
#                           файла (достаточное, НЕ необходимое основание);
#                           отказ — нештатная карта, путь вердикта вне
#                           effective critic-грамматики, нечитаемый/не-файл,
#                           непрочитанный контракт, рабочий файл или HEAD,
#                           либо индекс, не совпадающий с проверенными байтами
#   VERDIKT_VNE_REPO      — --file вне репозитория
#   ARCHIVE_WORKTREE      — на refs/heads/archive/* висит worktree
#
# ГИГИЕНА Н-85: GIT_DIR/GIT_WORK_TREE и прочие сняты — дверь работает с тем
# чекаутом, который указан --repo, а не с тем, что подставило окружение.
# Глобальный git-конфиг НЕ обнуляется: safe.directory из него может быть
# нужен чужому чекауту; источник истины — локальный конфиг R.
#
# НОРМА-СТРОКА роли: роли оркестратора преддверие спавна судьи описано в
# roles/orchestrator.md (контракт 172, ПРОВОДКА) — этот файл и есть guard.
set -uo pipefail

unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE GIT_OBJECT_DIRECTORY \
      GIT_ALTERNATE_OBJECT_DIRECTORIES GIT_TEMPLATE_DIR GIT_CEILING_DIRECTORIES

# 260: внешние формы архитектурного объекта — преддверие и материализация по
# ЯВНОЙ тройке repository/pr/head (контракт 260 «Дверь архитектуры»). Формы
# расширяют существующую дверь, а не вводят обычный task-спавн мимо неё:
# подготовка зовёт ШТАТНЫЙ setup 229, материализация — ШТАТНЫЙ verdict и
# настоящие models_actual/check_sud_model. Ветка стоит ДО общего разбора argv:
# её грамматика — argv самих внешних форм.
case "${1:-}" in
  architecture-prepare|architecture-verdict)
    exec python3 "$(dirname "${BASH_SOURCE[0]}")/architecture_object.py" "$@" ;;
esac

# 229 (Г-1): новая форма `setup` — подготовка среды судьи В ЕГО СОБСТВЕННОЙ
# копии (HEAD=OBJECT, ветка wip/NNN/роль, JUDGE_SCRATCH=<копия>/tmp/j, запуск
# hooks.judgeSetup). Исполнение — argv-массивом в scripts/judges_policy.py
# (политика и учёт — данные, конфиг один); отказ hook — rc 2 с БЛОК-СРЕДЫ.
# Ветка стоит ДО разбора argv: её грамматика — argv самого setup, а не общий
# разбор преддверия. Нулевой hook rc — готовая среда (stdout: OBJECT=,
# JUDGE_SCRATCH=, JUDGE_BRANCH=).
if [ "${1:-}" = setup ]; then
  shift
  exec python3 "$(dirname "${BASH_SOURCE[0]}")/judges_policy.py" setup "$@"
fi

# ── грамматика отказа ────────────────────────────────────────────────────────
# Первая строка отказа несёт ТОЛЬКО код: «ОТКАЗ: <КОД>». Пояснение и готовая
# команда — следующими строками (иначе код перестаёт быть разбираемым).
refuse() {
  printf 'ОТКАЗ: %s\n' "$1" >&2
  if [ -n "${2:-}" ]; then printf '%s\n' "$2" >&2; fi
  if [ -n "${3:-}" ]; then printf '%s\n' "$3" >&2; fi
  # Контракт 206, инвариант 4: отказ сохраняет код и первую строку, а форму
  # продолжения несёт ОТДЕЛЬНОЙ строкой. Форма — не разрешение сменить цель
  # на чужую и не обход стража.
  case "$1" in
    VERDIKT_VNE_REPO) printf 'ФОРМА: --repo <своя-копия> --file <абсолют-вердикта-в-своей-копии>\n' >&2 ;;
    NE_SUDJSKAJA_VETKA) printf 'ФОРМА: в своей копии git switch -c wip/<NNN>/<роль>; не коммить в detached runtime-checkout\n' >&2 ;;
  esac
  exit 1
}
skip() { printf 'NOT_IMPLEMENTED: %s\n' "$1" >&2; exit 2; }
usage() {
  cat >&2 <<'USAGE'
использование:
  pre_judge.sh prepare   --repo R --branch B --sostojanie S [--timeout T] [--role ROLE]
  pre_judge.sh sync-main --repo R
  pre_judge.sh verdict   --repo R --file V
  pre_judge.sh archive   --repo R
  pre_judge.sh setup     --repo R --object O --subject N --role ROLE
rc 0 — преддверие готово; rc 1 — именованный отказ; rc 2 — нечем проверить.
--role (prepare, контракт 171) — судейская роль спавна: critic|adversary|reviewer|arbiter,
по умолчанию critic. Роль решает class-check ODIN_KLASS: arbiter — выход.
USAGE
  exit 2
}

# Судейские роли (172 §Предмет: critic|adversary|reviewer|arbiter; critic-sol —
# роль харнеса, в преддверии вердикта она судейской веткой не считается).
JUDGE_ROLES='critic adversary reviewer arbiter'

is_judge_role() {
  case " $JUDGE_ROLES " in
    *" $1 "*) return 0 ;;
  esac
  return 1
}

# ── разбор argv ──────────────────────────────────────────────────────────────
MODE=''; REPO_ARG=''; BRANCH=''; SOSTOJANIE=''; TIMEOUT='30'; VFILE=''; ROLE171='critic'
while [ $# -gt 0 ]; do
  case "$1" in
    prepare|sync-main|verdict|archive)
      [ -z "$MODE" ] || usage
      MODE="$1"; shift
      ;;
    --role)       [ $# -ge 2 ] || usage; ROLE171="$2"; is_judge_role "$ROLE171" || usage; shift 2 ;;
    --repo)       [ $# -ge 2 ] || usage; REPO_ARG="$2";   shift 2 ;;
    --branch)     [ $# -ge 2 ] || usage; BRANCH="$2";     shift 2 ;;
    --sostojanie) [ $# -ge 2 ] || usage; SOSTOJANIE="$2"; shift 2 ;;
    --timeout)    [ $# -ge 2 ] || usage; TIMEOUT="$2";    shift 2 ;;
    --file)       [ $# -ge 2 ] || usage; VFILE="$2";      shift 2 ;;
    -h|--help)    usage ;;
    *)            usage ;;
  esac
done
[ -n "$MODE" ] || usage
[ -n "$REPO_ARG" ] || refuse NE_POLNYJ_VHOD

command -v git >/dev/null 2>&1 || skip 'нет git'
command -v bash >/dev/null 2>&1 || skip 'нет bash'

# ── репозиторий-цель ─────────────────────────────────────────────────────────
# R — канонический корень основного чекаута: без --repo цели не угадать.
R="$(cd "$REPO_ARG" 2>/dev/null && pwd -P)" || skip "нет каталога: $REPO_ARG"
git -C "$R" rev-parse --git-dir >/dev/null 2>&1 || skip "не репозиторий: $R"
# R обязан быть КОРНЕМ чекаута: все пути двери (.omp/context, scripts/…) и
# список worktree считаются от корня. Поиск git вверх по дереву (чужой .git
# выше R) не должен превращать подкаталог в «репозиторий-цель».
top="$(git -C "$R" rev-parse --show-toplevel 2>/dev/null)" || top=''
[ "$top" = "$R" ] || skip "не корень чекаута: $R (верх репозитория: ${top:-нет})"

# Канонизация состояния: realpath (pwd -P) — сравнение с R идёт по канону.
canon_dir() { (cd "$1" 2>/dev/null && pwd -P); }

# Внутри ли путь child лежит в parent (оба — канонические).
path_inside() {
  [ "$1" = "$2" ] && return 0
  case "$1" in
    "$2"/*) return 0 ;;
  esac
  return 1
}

# Полный tip локальной/опубликованной ветки; пусто — ветки нет.
tip_of() {
  local out
  out="$(git -C "$R" rev-parse --verify --quiet "$1" 2>/dev/null)" || out=''
  printf '%s' "$out"
}

# --timeout в миллисекунды (дробный срок — тоже конечен).
timeout_ms() {
  local int frac
  case "$TIMEOUT" in
    *.*) int="${TIMEOUT%%.*}"; frac="${TIMEOUT#*.}"; frac="${frac}000"; frac="${frac:0:3}" ;;
    *)   int="$TIMEOUT"; frac='000' ;;
  esac
  printf '%s' $(( int * 1000 + 10#$frac ))
}

# Имя ветки-схоронки локального tip main: wip/<NNN>/<автор|judge>-main-saved
# (172 §Предмет). Ветка-схоронка выводится ИЗ ЛОКАЛЬНЫХ refs чекаута — в
# sync-main других входов нет; авторская ветка предпочтительнее судейской,
# уже занятое имя не переиспользуется (на конце — порядковый хвост).
save_branch_name() {
  local _ts name role base n
  local -a plain=() judge=()
  while read -r _ts name; do
    [ -n "$name" ] || continue
    case "$name" in
      wip/*/*) ;;
      *) continue ;;
    esac
    case "$name" in
      wip/[0-9][0-9][0-9]/*) ;;
      *) continue ;;
    esac
    case "${name#wip/*/}" in
      */*) continue ;;          # ровно один сегмент после номера предмета
    esac
    case "$name" in
      *-main-saved) continue ;;  # сама схоронка — не кандидат
    esac
    role="${name##*/}"
    if is_judge_role "$role"; then judge+=("$name"); else plain+=("$name"); fi
  done < <(git -C "$R" for-each-ref --format='%(committerdate:unix) %(refname:short)' \
             refs/heads/wip/ 2>/dev/null | LC_ALL=C sort -rn)
  for name in ${plain[@]+"${plain[@]}"} ${judge[@]+"${judge[@]}"}; do
    base="${name}-main-saved"
    n=2
    while git -C "$R" show-ref --verify --quiet "refs/heads/$base"; do
      base="${name}-main-saved-$n"
      n=$((n + 1))
    done
    printf '%s' "$base"
    return 0
  done
  # Авторской ветки в чекауте нет — имя-схоронка по умолчанию.
  base='main-saved'
  n=2
  while git -C "$R" show-ref --verify --quiet "refs/heads/$base"; do
    base="main-saved-$n"
    n=$((n + 1))
  done
  printf '%s' "$base"
}

# ── prepare: объект + состояние перед спавном судьи ─────────────────────────
if [ "$MODE" = 'prepare' ]; then
  # [235] ДОПУСК ЗАКРЫТИЯ (контракт 235 «ZAKRYT-SPAWN», И4): преддверие судьи
  # по закрытому предмету не готовится. Проверка идёт ДО всякой проверки и
  # ДО runtime-checkout канонического OBJECT: отказ не оставляет ни каталога
  # состояния, ни checkout'а, ни записей. Общая дверь — та же, что у прочих
  # входов (scripts/check_closed_subject.sh); своего читателя преддверие не
  # заводит. Предмет — из номера ветки носителя (wip/<NNN>/<роль>); ветка вне
  # грамматики номера — прежний отказ грамматики ветки (ниже).
  _closed_n="${BRANCH#wip/}"; _closed_n="${_closed_n%%/*}"
  if [[ "$_closed_n" =~ ^[0-9]{3}$ ]]; then
    # Общая дверь — сосед по расположению (пин по установке); если соседа нет
    # (преддверие запущено копией вне своей scripts/) — сосед берётся из
    # репозитория рабочего каталога, как у соседа next_id.sh. Соседа нет —
    # нечем проверить (rc 2), а не тихий пропуск.
    _closed_gate="$(cd "$(dirname "${BASH_SOURCE[0]}")" 2>/dev/null && pwd -P)/check_closed_subject.sh"
    if [ ! -r "$_closed_gate" ]; then
      _closed_top="$(git rev-parse --show-toplevel 2>/dev/null)" || _closed_top=''
      [ -n "$_closed_top" ] && [ -r "$_closed_top/scripts/check_closed_subject.sh" ] \
        && _closed_gate="$_closed_top/scripts/check_closed_subject.sh"
    fi
    [ -r "$_closed_gate" ] || skip 'нет общей двери закрытия предмета'
    # Ответ двери — поимённо, и ЛЮБОЙ ненулевой ответ закрывает преддверие
    # ДО runtime-worktree (И4/И6): «закрыт» (PREDMET_ZAKRYT) отменяет
    # преддверие; «профиль не удостоверен» (PROFIL_NEDOSTUPEN) и «реестр не
    # удостоверен» (REESTR_ZAKRYTIJ_NEDOSTUPEN) — дверь не может ответить ни
    # «закрыт», ни «открыт», а неудостоверенное НЕ есть отсутствующее
    # (И1/И2, модель угроз): предмет в работу не идёт.
    # Прежние отказы (ветка/состояние/OBJECT) по открытым номерам остаются в
    # силе (И6). Прочие ответы (дверь сломана) — fail-closed.
    _closed_rc=0
    _closed_out="$(bash "$_closed_gate" --repo "$R" --subject "$_closed_n" 2>&1)" || _closed_rc=$?
    _closed_line="$(printf '%s\n' "$_closed_out" | tail -n 1)"
    # Префикс кода ответа (1:) — у КАЖДОЙ альтернативы отдельно: в case список
    # «a|b|c» префикс относится только к первой альтернативе.
    case "${_closed_rc}:$_closed_line" in
      0:*) ;;
      1:'ОТКАЗ: PROFIL_NEDOSTUPEN:'*|1:'ОТКАЗ: REESTR_ZAKRYTIJ_NEDOSTUPEN:'*|1:'ОТКАЗ: PREDMET_ZAKRYT:'*) printf '%s\n' "$_closed_line" >&2; exit 1 ;;
      *) printf '%s\n' "$_closed_out" >&2; exit 1 ;;
    esac
  fi
  # Вход неполный — отказ ДО любой проверки: без внешнего состояния спавн
  # судьи не имеет предмета (172 §Предмет: S обязателен).
  [ -n "$BRANCH" ] && [ -n "$SOSTOJANIE" ] || refuse NE_POLNYJ_VHOD
  printf '%s' "$TIMEOUT" | grep -Eq '^[0-9]+([.][0-9]+)?$' || refuse NE_POLNYJ_VHOD
  case "$SOSTOJANIE" in
    /*) ;;
    *) refuse NE_POLNYJ_VHOD ;;   # S — абсолютный каталог из живого ctx
  esac
  printf '%s' "$BRANCH" | grep -Eq '^wip/[0-9]{3}/[^/]+$' || refuse VETKA_NE_FIT_AUTORA

  # Состояние: каталог есть, лежит СТРОГО ВНЕ основного чекаута.
  [ -d "$SOSTOJANIE" ] || refuse SOSTOJANIE_NE_NAIDEN
  S_CANON="$(canon_dir "$SOSTOJANIE")" || refuse SOSTOJANIE_NE_NAIDEN
  [ -n "$S_CANON" ] || refuse SOSTOJANIE_NE_NAIDEN
  if path_inside "$S_CANON" "$R"; then
    refuse SOSTOJANIE_V_CHECKOUT "SOSTOJANIE=$S_CANON лежит внутри чекаута $R"
  fi

  # ODIN-KLASS (контракт 171): общий class-check дверей. Правило (что
  # считается повтором, что его снимает) живёт ОДИН раз — в
  # scripts/lib_klass_nahodki.py; здесь только вызов шва. Шва в этой
  # установке нет — class-check в этой установке не стоит: дверь идёт дальше.
  klass171() {
    local seam
    seam="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)/lib_klass_nahodki.py" || return 0
    [ -f "$seam" ] || return 0
    python3 "$seam" --repo "$1" --sostojanie "$2" --role "$3"
  }

  # klass171-prepare: незакрытый повтор класса останавливает нового судью
  # (все предметы scope) — ДО публикации ветки, до OBJECT и до START.
  # Роль arbiter — выход: арбитраж повтор снимает, его не блокирует.
  klass171 "$R" "$SOSTOJANIE" "$ROLE171" || exit "$?"

  # Публикация авторской ветки: локальный tip == опубликованный origin/B.
  # OBJECT всегда — tip origin/B; локальный ahead и HEAD никогда не подменяются.
  local_tip="$(tip_of "refs/heads/$BRANCH")"
  [ -n "$local_tip" ] || refuse VETKA_NET_LOKALNO "локальной ветки $BRANCH нет: $R"
  remote_tip="$(tip_of "refs/remotes/origin/$BRANCH")"
  if [ -z "$remote_tip" ] || [ "$remote_tip" != "$local_tip" ]; then
    refuse VETKA_NE_OPUBLIKOVANA "bash scripts/gitw push origin $BRANCH"
  fi

  # Манифесты: ждём, пока уборщик снимет .omp/context/*.tsv. За уборщика НЕ
  # удаляем — срок конечен, истёк → именованный отказ.
  t_ms="$(timeout_ms)"
  deadline_ns=$(( $(date +%s%N) + t_ms * 1000000 ))
  while :; do
    found=''
    if [ -d "$R/.omp/context" ]; then
      found="$(find "$R/.omp/context" -maxdepth 1 -name '*.tsv' -print -quit 2>/dev/null)"
    fi
    [ -n "$found" ] || break
    if [ "$(date +%s%N)" -ge "$deadline_ns" ]; then
      refuse MANIFESTY_NE_UBRANY "манифест не убран: $found"
    fi
    sleep 0.02
  done

  # Детектор утечки — ВСЕГДА детектор УСТАНОВКИ (каталог этого pre_judge.sh):
  # судим корень R (канонический git-корень из --repo) установочным
  # scripts/check_no_leak.sh. Локальный $R/scripts/check_no_leak.sh не
  # используется НИКОГДА: поддельный «exit 0» в проекте не должен подменять
  # доверенный детектор перед судьёй (контракт 185, маршрут (а)).
  # Отсутствие установочного детектора — rc 2 NOT_IMPLEMENTED, не зелёный.
  HARNESS_SCRIPTS="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)" \
    || skip "нет каталога скриптов харнесса"
  DETECTOR="$HARNESS_SCRIPTS/check_no_leak.sh"
  [ -f "$DETECTOR" ] || skip "нет детектора утечки харнесса: scripts/check_no_leak.sh"
  leak_out="$(bash "$DETECTOR" --check "$R" 2>&1)"; leak_rc=$?
  if [ "$leak_rc" -ne 0 ]; then
    [ -n "$leak_out" ] && printf '%s\n' "$leak_out" >&2
    refuse CHECK_NO_LEAK_KRASEN "scripts/check_no_leak.sh --check $R вернул rc=$leak_rc"
  fi

  # Канонический OBJECT носителя — общий resolver предмета (контракт 140,
  # инвариант 5/5б): дверь scripts/zamok_predmeta.sh РЯДОМ с этим файлом
  # (пин по расположению — тот же, что у детектора утечки). Тот же resolver
  # у D9 (суд двери) и у проверяемой передачи: вердиктный хвост не сдвигает
  # объект суда, пустой tip сдачи — отказ.
  NNN="${BRANCH#wip/}"; NNN="${NNN%%/*}"
  DOOR="$HARNESS_SCRIPTS/zamok_predmeta.sh"
  [ -f "$DOOR" ] || skip "нет двери предмета: $DOOR"
  obj_out="$(bash "$DOOR" --object --repo "$R" "$NNN" "$BRANCH" 2>&1)"; obj_rc=$?
  case "$obj_rc" in
    0) : ;;
    1) refuse OBJECT_NE_KANONICHEN "resolver предмета отверг носитель: $obj_out" ;;
    *) skip "resolver предмета не ответил (rc=$obj_rc): $obj_out" ;;
  esac
  CANON_OBJECT="$(printf '%s\n' "$obj_out" | sed -n '1p')"
  printf '%s' "$CANON_OBJECT" | grep -Eq '^[0-9a-f]{40}$' \
    || refuse OBJECT_NE_KANONICHEN "resolver вернул не 40-hex OBJECT: $CANON_OBJECT"

  # Runtime-checkout канонического OBJECT: отдельный detached worktree
  # (контракт 140, инвариант 5б). Ветка носителя и исходный START не
  # сдвигаются, учёт не пишется; фактический cwd runtime-команд судьи —
  # этот checkout, не tip носителя.
  RUNTIME_ROOT="$S_CANON/runtime"
  SAFE_BRANCH="$(printf '%s' "$BRANCH" | tr -c 'A-Za-z0-9._-' '_')"
  RT_DIR="$RUNTIME_ROOT/$NNN/$SAFE_BRANCH"
  mkdir -p "$RUNTIME_ROOT/$NNN" 2>/dev/null \
    || skip "каталог runtime не создать: $RUNTIME_ROOT/$NNN"
  if [ -e "$RT_DIR" ]; then
    # Прежний checkout этого предмета — не новый объект: снимаем ровно его.
    git -C "$R" worktree remove --force "$RT_DIR" >/dev/null 2>&1 || rm -rf -- "$RT_DIR"
    git -C "$R" worktree prune >/dev/null 2>&1 || true
  fi
  snap_out="$(bash "$DOOR" --snapshot --repo "$R" "$NNN" "$BRANCH" "$RT_DIR" 2>&1)"; snap_rc=$?
  case "$snap_rc" in
    0) : ;;
    1) refuse OBJECT_NE_KANONICHEN "runtime-checkout OBJECT не создан: $snap_out" ;;
    *) skip "runtime-checkout OBJECT не создан (rc=$snap_rc): $snap_out" ;;
  esac
  RUNTIME_WT="$(printf '%s\n' "$snap_out" | sed -n 's/^RUNTIME_WORKTREE=//p' | sed -n '1p')"
  [ -n "$RUNTIME_WT" ] && [ -d "$RUNTIME_WT" ] \
    || skip "runtime-checkout не подтверждён: $snap_out"

  # 071 v3 (инвариант 6): удостоверение успешного prepare — nonce ЭКЗЕМПЛЯРА
  # созданной Git-регистрации (runtime-prepare-071.nonce в admin-каталоге этой
  # linked-регистрации, который находит настоящий Git внутри runtime-worktree)
  # и атомарный append одной JSONL-записи RUNTIME_PREPARE_071 в существующий
  # внешний учёт S/uchet.jsonl. Ошибка записи nonce или факта — отказ: успех
  # prepare не выдаётся. Прежнее поведение (публикация, manifests, установочный
  # leak-detector, ff/verdict/archive, собственный runtime lifecycle, snapshot)
  # не меняется; чтение фактов — resolver допуска scripts/gitw_worktrees_071.py.
  command -v jq >/dev/null 2>&1 || skip 'нет jq'
  ADMIN_DIR="$(git -C "$RUNTIME_WT" rev-parse --absolute-git-dir 2>/dev/null)" || ADMIN_DIR=''
  [ -n "$ADMIN_DIR" ] \
    || refuse RUNTIME_FAKT_NE_UDOSTOVEREN "admin-каталог runtime-worktree не читается: $RUNTIME_WT"
  COMMON_DIR="$(git -C "$R" rev-parse --path-format=absolute --git-common-dir 2>/dev/null)" || COMMON_DIR=''
  COMMON_DIR="$(cd "$COMMON_DIR" 2>/dev/null && pwd -P)" || COMMON_DIR=''
  RUNTIME_WT_CANON="$(cd "$RUNTIME_WT" 2>/dev/null && pwd -P)" || RUNTIME_WT_CANON=''
  [ -n "$COMMON_DIR" ] && [ -n "$RUNTIME_WT_CANON" ] \
    || refuse RUNTIME_FAKT_NE_UDOSTOVEREN "канонические пути runtime-worktree не разрешены"
  # nonce экземпляра регистрации: 32 случайных байта → 64 lowercase hex + LF
  NONCE="$(LC_ALL=C head -c 32 /dev/urandom | od -An -tx1 | tr -d ' \n')"
  printf '%s' "$NONCE" | grep -Eq '^[0-9a-f]{64}$' \
    || refuse RUNTIME_FAKT_NE_UDOSTOVEREN "nonce экземпляра регистрации не сгенерирован"
  NONCE_FILE="$ADMIN_DIR/runtime-prepare-071.nonce"
  TMP_NONCE="$ADMIN_DIR/.runtime-prepare-071.nonce.tmp.$$"
  if ! printf '%s\n' "$NONCE" > "$TMP_NONCE" 2>/dev/null \
     || ! mv -f "$TMP_NONCE" "$NONCE_FILE" 2>/dev/null; then
    rm -f "$TMP_NONCE" 2>/dev/null
    refuse RUNTIME_FAKT_NE_UDOSTOVEREN "nonce экземпляра регистрации не записан: $NONCE_FILE"
  fi
  LEDGER="$S_CANON/uchet.jsonl"
  if ! jq -nc --arg t RUNTIME_PREPARE_071 --arg rcd "$COMMON_DIR" --arg sid "$NNN" \
        --arg br "$BRANCH" --arg ob "$CANON_OBJECT" --arg wt "$RUNTIME_WT_CANON" \
        --arg nonce "$NONCE" \
        '{t:$t,repoCommonDir:$rcd,subjectId:$sid,branch:$br,object:$ob,worktree:$wt,registrationNonce:$nonce}' \
        >> "$LEDGER"; then
    refuse RUNTIME_FAKT_NE_UDOSTOVEREN "факт успешного prepare не записан: $LEDGER"
  fi

  printf 'OBJECT=%s\n' "$CANON_OBJECT"
  printf 'RUNTIME_WORKTREE=%s\n' "$RUNTIME_WT"
  printf 'SOSTOJANIE=%s\n' "$S_CANON"
  exit 0
fi

# ── sync-main: основной чекаут — только fast-forward ────────────────────────
if [ "$MODE" = 'sync-main' ]; then
  head_branch="$(git -C "$R" symbolic-ref --short HEAD 2>/dev/null)" || head_branch=''
  [ "$head_branch" = 'main' ] || refuse NE_NA_MAIN "checkout на '${head_branch:-отсоединённом HEAD}', а не на main"

  # Незакоммиченные правки tracked-файлов: ff их перезаписал бы — стоп.
  dirty="$(git -C "$R" status --porcelain --untracked-files=no 2>/dev/null)" || dirty=''
  if [ -n "$dirty" ]; then
    printf '%s\n' "$dirty" >&2
    refuse MAIN_NE_CHISTY "в чекауте $R есть незакоммиченные правки tracked-файлов"
  fi

  local_main="$(tip_of 'refs/heads/main')"
  [ -n "$local_main" ] || skip "нет локального main: $R"
  remote_main="$(tip_of 'refs/remotes/origin/main')"
  [ -n "$remote_main" ] || skip "нет origin/main (fetch через scripts/gitw не выполнен): $R"

  if [ "$local_main" = "$remote_main" ]; then
    printf 'MAIN=%s\n' "$remote_main"
    exit 0
  fi

  if git -C "$R" merge-base --is-ancestor "$local_main" "$remote_main"; then
    # Ровно один ff: checkout наблюдаемо обновляется, коммитов не создаётся.
    merge_out="$(git -c user.name=orchestrator -c user.email=orchestrator@dev-harness.local -C "$R" merge --ff-only origin/main 2>&1)"; merge_rc=$?
    if [ "$merge_rc" -ne 0 ]; then
      [ -n "$merge_out" ] && printf '%s\n' "$merge_out" >&2
      skip "ff-main не сошёлся: $R"
    fi
    head_after="$(git -C "$R" rev-parse HEAD 2>/dev/null)" || head_after=''
    [ "$head_after" = "$remote_main" ] || skip "checkout не обновился: $R"
    [ -n "$merge_out" ] && printf '%s\n' "$merge_out" >&2
    printf 'MAIN=%s\n' "$remote_main"
    exit 0
  fi

  # Divergence или локальный ahead: main НЕ трогаем (ни автосброса, ни
  # auto-merge). Отказ несёт ГОТОВУЮ команду: сохранить локальный tip и
  # только потом вернуть main к origin/main.
  save_branch="$(save_branch_name)"
  refuse MAIN_NE_FAST_FORWARD \
    "git -C \"$R\" branch $save_branch $local_main && git -C \"$R\" reset --hard origin/main" \
    "main=$local_main, origin/main=$remote_main: команда выше сохраняет локальный tip веткой $save_branch и возвращает main к origin/main"
fi

# ── verdict: граница судейского вердикта ─────────────────────────────────────
if [ "$MODE" = 'verdict' ]; then
  [ -n "$VFILE" ] || refuse NE_POLNYJ_VHOD

  # Путь вердикта — относительно репозитория (как git -C R): относительный
  # аргумент не привязан к cwd вызывающего. Граница файла проверяется ПОСЛЕ
  # нормализации: абсолютный путь или относительный от repo, с разрешением
  # «..» и symlink каталогов/файла (контракт 206, инвариант 6).
  command -v realpath >/dev/null 2>&1 || skip 'нет realpath'
  case "$VFILE" in
    /*) vcandidate="$VFILE" ;;
    *) vcandidate="$R/$VFILE" ;;
  esac
  vcanon="$(realpath -m -- "$vcandidate")" || skip 'не канонизирован --file'
  if path_inside "$vcanon" "$R" && [ "$vcanon" != "$R" ]; then
    VREL="${vcanon#"$R"/}"
  else
    refuse VERDIKT_VNE_REPO "файл вердикта вне репозитория: $VFILE"
  fi

  head_branch="$(git -C "$R" symbolic-ref --short HEAD 2>/dev/null)" || head_branch=''

  # Вердикт в main — либо ещё staged, либо уже committed: отказ.
  if [ "$head_branch" = 'main' ]; then
    staged="$(git -C "$R" status --porcelain -- "$VREL" 2>/dev/null)" || staged=''
    committed="$(git -C "$R" log -1 --format=%H -- "$VREL" 2>/dev/null)" || committed=''
    if [ -n "$staged" ] || [ -n "$committed" ]; then
      refuse VERDIKT_V_MAIN "вердикт $VREL уже в main (staged/committed)"
    fi
  fi

  # Ветка судьи: wip/<NNN>/<critic|adversary|reviewer|arbiter>.
  printf '%s' "$head_branch" | grep -Eq '^wip/[0-9]{3}/(critic|adversary|reviewer|arbiter)$' \
    || refuse NE_SUDJSKAJA_VETKA "ветка '${head_branch:-отсоединённый HEAD}' не судейская"

  # 232 (И7/И8): обязательность карты — ИЛИ прежних оснований и нового
  # достаточного. Дверь карты обязательна, когда предмет по своему контракту
  # несёт непустую самостоятельную «СДАЧА:» (effective contracts/<NNN>-*.md)
  # ЛИБО прежний HEAD-блоб вердикта нёс штатный заголовок «## Карта классов»
  # ЛИБО в РАБОЧИХ байтах предъявленного файла есть самостоятельная штатная
  # строка «## Карта классов» (арбитраж 232 b2). Рабочий заголовок —
  # ДОСТАТОЧНОЕ, НЕ необходимое основание: он не выключает и не заменяет
  # прежние основания, а бескартный сосед без раздела и без прежних оснований
  # остаётся допустимым. Убранный, искажённый или подменённый заголовок дверь
  # не выключает (Adv232c Б-1): обязанность по СДАЧА/HEAD переживает правку
  # рабочего файла. Путь вердикта — по эффективному workflowPaths: чужой
  # каталог с компонентом critic разрешения не даёт (Б-2); ошибка чтения —
  # отказ (Б-3), а не «карты нет». Дверь — установленная рядом
  # scripts/check_verdict_karta.sh, не скрипт проверяемого проекта; любой её
  # ненулевой rc — fail-closed.
  if [[ "$head_branch" == */critic || "$VREL" == */critic/* ]]; then
    map_scripts="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
    # 996: раскладка с профилем — настоящий резолвер путей (next_id.sh), его
    # отказ — отказ, а не запасной корень. Без профиля — корневые каталоги
    # репо: минимальные установки не знают ни профиля, ни соседних дверей.
    map_verdicts="$R/verdicts"
    map_contracts="$R/contracts"
    if [ -e "$R/harness.project.json" ] || [ -L "$R/harness.project.json" ]; then
      [ -r "$map_scripts/next_id.sh" ] \
        || refuse KARTA_NE_SHTATNA "карта не штатная: нет резолвера путей рядом с pre_judge.sh"
      command -v jq >/dev/null 2>&1 \
        || refuse KARTA_NE_SHTATNA "карта не штатная: нет jq для чтения workflowPaths"
      export NEXT_ID_LIB=1
      # shellcheck disable=SC1091
      . "$map_scripts/next_id.sh" 2>/dev/null \
        || refuse KARTA_NE_SHTATNA "карта не штатная: резолвер путей не подключён"
      map_paths="$(project_paths_resolve "$R" 2>&1)" \
        || refuse KARTA_NE_SHTATNA "карта не штатная: $map_paths"
      map_verdicts="$(jq -er '.verdicts' <<<"$map_paths" 2>/dev/null)" \
        || refuse KARTA_NE_SHTATNA "карта не штатная: workflowPaths.verdicts"
      map_contracts="$(jq -er '.contracts' <<<"$map_paths" 2>/dev/null)" \
        || refuse KARTA_NE_SHTATNA "карта не штатная: workflowPaths.contracts"
    fi
    # Грамматика пути — та же, что у двери карты: относительный эффективный
    # каталог вердиктов и компонент critic/ (резолвер 996 отдаёт путь внутри
    # корня; дверь собирает critic-каталог из того же значения).
    case "$map_verdicts" in
      "$R"/*) map_verdicts_rel="${map_verdicts#"$R"/}" ;;
      *) refuse KARTA_NE_SHTATNA "карта не штатная: workflowPaths.verdicts вне корня: $map_verdicts" ;;
    esac
    map_verdicts_rel="${map_verdicts_rel%/}"
    case "$VREL" in
      "$map_verdicts_rel"/critic/*) : ;;
      *) refuse KARTA_NE_SHTATNA "карта не штатная: путь вердикта вне грамматики ${map_verdicts_rel}/critic/…: $VREL" ;;
    esac
    # Обычный читаемый файл: каталог, отсутствие или нечитаемость — отказ.
    [ -f "$R/$VREL" ] && [ -r "$R/$VREL" ] \
      || refuse KARTA_NE_SHTATNA "карта не штатная: файл вердикта отсутствует или нечитаем: $VREL"
    # Предикат обязательности. ПРЕДМЕТ берётся из ПРЕДЪЯВЛЕННОГО вердикта:
    # из имени файла (contracts-<NNN>-…) ИЛИ из строки «СУД: … предмет=<NNN>»;
    # имя ветки предметом НЕ является. Обязательность несёт ЛЮБАЯ из двух
    # идентичностей (расхождение между ними — не отказ), отсутствие обеих —
    # тоже не отказ. СДАЧА: читается из effective-контрактов найденного
    # предмета. Код grep разбирается РАЗДЕЛЬНО: 0 — совпадение, 1 — отсутствия
    # нет, ≥2 — отказ (не «нет заголовка»): подмена или поломка grep не
    # превращается в пропуск.
    karta_predmet=0
    map_file_subject='' map_court_subject=''
    map_name="${VREL##*/}"
    if [[ "$map_name" =~ ^contracts-([0-9]{3})- ]]; then
      map_file_subject="${BASH_REMATCH[1]}"
    fi
    # Те же поля прозы СУД, что и в karta_metadannye: «;» — разделитель,
    # ведущие пробелы поля снимаются, предмет — строго «предмет=<NNN>».
    while IFS= read -r map_line || [ -n "$map_line" ]; do
      [[ "$map_line" == 'СУД: '* ]] || continue
      IFS=';' read -r -a map_fields <<<"${map_line#СУД: }"
      for map_field in "${map_fields[@]}"; do
        map_field="${map_field#"${map_field%%[![:space:]]*}"}"
        if [[ "$map_field" =~ ^предмет=([0-9]{3})$ ]]; then
          map_court_subject="${BASH_REMATCH[1]}"
        fi
      done
    done < "$R/$VREL"
    map_subjects=("$map_file_subject" "$map_court_subject")
    for map_subject in "${map_subjects[@]}"; do
      [ -n "$map_subject" ] || continue
      for map_contract in "$map_contracts/$map_subject"-*.md; do
        [ -e "$map_contract" ] || continue
        [ -f "$map_contract" ] && [ -r "$map_contract" ] \
          || refuse KARTA_NE_SHTATNA "карта не штатная: контракт не прочитан: $map_contract"
        command grep -Eq '^СДАЧА:[[:blank:]]*[^[:blank:]]' -- "$map_contract"
        map_rc=$?
        case "$map_rc" in
          0) karta_predmet=1 ;;
          1) : ;;
          *) refuse KARTA_NE_SHTATNA "карта не штатна: контракт не прочитан: $map_contract" ;;
        esac
      done
    done
    # НОВОЕ ДОСТАТОЧНОЕ ОСНОВАНИЕ (арбитраж 232 b2): самостоятельная штатная
    # строка «## Карта классов» в РАБОЧИХ байтах предъявленного файла. Основание
    # достаточное, НЕ необходимое: прежние основания (СДАЧА предмета, прежний
    # HEAD-блоб) сохраняются, а бескартный файл без раздела и без прежних
    # оснований остаётся допустимым. Строка ищется самостоятельной: подстрока
    # внутри абзаца, другой регистр, лишний пробел или CR — не заголовок. Код
    # grep разбирается РАЗДЕЛЬНО: 0 — совпадение (основание), 1 — нового
    # основания нет, ≥2 — отказ (ошибка чтения/подмена grep ≠ отсутствие
    # совпадения).
    command grep -q '^## Карта классов$' -- "$R/$VREL"
    map_rc=$?
    case "$map_rc" in
      0) karta_predmet=1 ;;
      1) : ;;
      *) refuse KARTA_NE_SHTATNA "карта не штатная: файл не прочитан: $VREL" ;;
    esac
    # HEAD-обязательство: прежний блоб нёс карту — обязанность сохраняется,
    # даже если заголовок убран из рабочего файла. Блоб читается потоком, а
    # не подстановкой: NUL в байтах не теряет разделителей и не печатает
    # предупреждение shell перед строкой отказа. Коды git и grep разбираются
    # РАЗДЕЛЬНО: код git ≠ 0 — блоб не прочитан (отказ), grep 0 — совпадение,
    # grep 1 — заголовка нет, grep ≥2 — отказ.
    if git -C "$R" cat-file -e "HEAD:$VREL" 2>/dev/null; then
      git -C "$R" cat-file -p "HEAD:$VREL" 2>/dev/null \
        | command grep '^## Карта классов$' >/dev/null 2>&1
      map_pipes=("${PIPESTATUS[@]}")
      [ "${map_pipes[0]:-1}" -eq 0 ] \
        || refuse KARTA_NE_SHTATNA "карта не штатная: HEAD не прочитан: $VREL"
      case "${map_pipes[1]:-2}" in
        0) karta_predmet=1 ;;
        1) : ;;
        *) refuse KARTA_NE_SHTATNA "карта не штатная: HEAD не прочитан: $VREL" ;;
      esac
    fi
    if [ "$karta_predmet" -eq 1 ]; then
      if ! map_out="$(bash "$map_scripts/check_verdict_karta.sh" "$R" --file "$VREL" 2>&1)"; then
        refuse KARTA_NE_SHTATNA "карта не штатная: $map_out"
      fi
      # Уже существующая индексная запись обязана называть ровно проверенные
      # СЫРЫЕ рабочие байты (без clean/text/eol-преобразований).
      index_blob="$(git -C "$R" rev-parse --verify ":$VREL" 2>/dev/null)" || index_blob=''
      file_blob="$(git -C "$R" hash-object --no-filters -- "$R/$VREL")" \
          || refuse KARTA_NE_SHTATNA "карта не штатная: файл не прочитан"
      if [ -n "$index_blob" ] && [ "$index_blob" != "$file_blob" ]; then
        refuse KARTA_NE_SHTATNA "карта не штатная: индекс отличается от --file"
      fi
    fi
  fi

  printf 'VERDICT_BRANCH=%s\n' "$head_branch"
  exit 0
fi

# ── archive: на archive/* не должно висеть ни одного worktree ────────────────
if [ "$MODE" = 'archive' ]; then
  wt_out="$(git -C "$R" worktree list --porcelain 2>/dev/null)" || skip "worktree list не отдан: $R"
  while IFS= read -r line; do
    case "$line" in
      'branch refs/heads/archive/'*)
        refuse ARCHIVE_WORKTREE "worktree на archive-ветке: $line" ;;
    esac
  done <<EOF
$wt_out
EOF
  printf 'ARCHIVE_WORKTREE=0\n'
  exit 0
fi

usage
