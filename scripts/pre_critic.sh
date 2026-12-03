#!/usr/bin/env bash
# ДВЕРЬ ПЕРЕЗАПУСКА КРИТИКА (контракт 072, v2.2 — адверсарий 072-r1 Б1).
# КОНТРАКТ 103 (Frontier И-2): флаг --repo <R> — контракт резолвится от корня
# ПРОЕКТА (cwd-независимо); нога (г) вооружается профильным реестром
# <workflowPaths.registry>/contracts.tsv в R. Без --repo — 072 дословно.
# ЕДИНСТВЕННЫЙ вход к спавну критика: критик зовётся только после rc 0
# этой двери; отказ (rc 1) = назад архитектору, критик не зовётся.
#
# Три ноги, порядок строгий (а)→(б)→(в):
#   (а) npm run check:precision-gate -- . <contract> → красное = отказ
#                                                       (маркер «precision-gate»)
#   (б) npm run check:spec-ready -- . <contract>     → красное = отказ
#                                                       (маркер «spec-ready»)
#   (в) эвристика Н-39 по тексту контракта: связка, где стаб
#       (s<N>|стаб|обманка) связан глаголом привязки
#       (умирает|ловится|краснеет|падает) с клеткой/входом/кейсом →
#       отказ ДОСЛОВНО «Н-39: привязка стаба в прозе, строка N»
#       (N — номер строки; порог отсекает отметку от предложения,
#       правило 8: совпадение внутри ЦИТАТЫ «…» „…" "…" `…` — отметка,
#       не предложение). Связка ловится и ОДНОЙ строкой, и РАЗНЕСЁННОЙ
#       переводом строки на соседнюю непустую строку (адверсарий 072-r1
#       Б1: перенос строки не меняет утверждения) — N тогда ПЕРВАЯ
#       строка связки.
#   (г) ФОРМА КОНТЕКСТ:/§Существующее (Решение 6 контракта 095, §13.3
#       слова владельца 2026-10-03). pre_critic проверяет ФОРМУ (наличие
#       обеих меток); критик — полноту содержимого. Без `КОНТЕКСТ:`-
#       строк или без секции `## Существующее` — именованный отказ ДО
#       критика. Существующие контракты до-095 правомерно несут эту
#       форму; контракты, написанные после, обязаны (это и есть
#       базовый формат контракта, §13.3).
#   (д2) ГЕЙТ ПРЕДПОСЫЛОК (контракт 122 §Г3), ПОСЛЕ ног (а)-(д):
#       контракт, заявляющий CI-пути, обязан нести поле `ПРЕДПОСЫЛКИ:`.
#       Вызов без --freeze; судьба — код возврата гейта.
#   (д3) ГЕЙТ ТРЕКА ЭКРАНА (контракт 158, И-6), ПОСЛЕ ноги (д2):
#       экран набора (маркер ekrannyj_nabor_158 в разделе приёмки) обязан
#       нести ТРЕК; риск-экран без строки ТРЕК: ПОЛНЫЙ и без слова
#       владельца — именованный отказ (маркер «трек-гейт красен»).
#   (ж) МОДЕЛЬ УГРОЗ (контракт 041, форма секции «## Модель угроз»):
#       bash "$BASE/scripts/check_threat_model.sh" BASE CONTRACT.
#   (з) ПОТОЛКИ И НЕЗАПОЛНЕННЫЕ ТРЕБОВАНИЯ (контракт 004):
#       bash "$BASE/scripts/check_ceilings.sh" BASE.
#   (и) ГРАММАТИКА КАНАЛОВ ПРОВОДКИ (контракт 038, режим --grammar):
#       bash "$BASE/scripts/check_provodka.sh" --grammar BASE CONTRACT.
#       Ноги (ж)/(з)/(и) — ПОСЛЕ ног (а)–(е), порядок ж → з → и. Вооружение
#       ОТ BASE (корень СУДИМОГО дерева): и скрипт гейта, и проверка его
#       существования — в BASE; без --repo BASE=ROOT. Отсутствие гейта в
#       BASE → нога пропускается МОЛЧА (канон ног (д2)/(д3): чужие toy-миры
#       и проектные --repo-деревья без гейтов формы ведут себя как раньше).
#       Любой ненулевой rc гейта (1 и 2) — именованный отказ двери rc 1
#       (fail-closed: «нечем проверить» ≠ «проверено»); критик не зовётся.
#
# Команды (а)/(б) — дословное расширение БЕЗАРГУМЕНТНЫХ npm-ключей
# («bash scripts/check_…sh . <contract>»). Снятие запечённых аргументов с
# ключа check:precision-gate — package.json/ci.yml (инвариант 15).
#
# Коды возврата:
#   0 — черновик прошёл, критика можно звать
#   1 — именованный отказ (маркер ноги в stderr; критик не зовётся)
#   2 — нечем проверить (NOT_IMPLEMENTED: …; fail-closed, критик не зовётся)

set -uo pipefail

# Гигиена Н-85: снять GIT_DIR и пр.
unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE GIT_OBJECT_DIRECTORY \
      GIT_ALTERNATE_OBJECT_DIRECTORIES GIT_TEMPLATE_DIR GIT_CEILING_DIRECTORIES \
      GIT_CONFIG_GLOBAL GIT_CONFIG_SYSTEM

# Тест-швы
#
# CLI (контракт 103, И-2): [--repo <R>] <отн-путь-контракта>. Путь контракта
# резолвится ТОЛЬКО от R (корень проекта), никогда от cwd; без --repo —
# поведение 072 дословно: путь от ROOT = место скрипта (харнес сам себе
# проект). Вердикт (rc, первая строка stderr) от cwd не зависит.
#
# --sostojanie <S> (контракт 171): живое состояние сессии. С ним дверь перед
# критиком спрашивает общий class-check (ODIN_KLASS): незакрытый повтор
# класса между предметами останавливает нового критика. Без флага class-check
# не выполняется — формой двери спавн не разрешается.
REPO_ARG=""
SOSTOJANIE=""
CONTRACT=""
while [ $# -gt 0 ]; do
  case "$1" in
    --repo)
      REPO_ARG="${2:?использование: pre_critic.sh [--repo R] [--sostojanie S] <отн-путь-контракта>}"
      shift 2
      ;;
    --sostojanie)
      SOSTOJANIE="${2:?использование: pre_critic.sh [--repo R] [--sostojanie S] <отн-путь-контракта>}"
      shift 2
      ;;
    *)
      [ -z "$CONTRACT" ] || { printf 'использование: pre_critic.sh [--repo R] [--sostojanie S] <отн-путь-контракта>\n' >&2; exit 1; }
      CONTRACT="$1"
      shift
      ;;
  esac
done
[ -n "$CONTRACT" ] || { printf 'использование: pre_critic.sh [--repo R] <отн-путь-контракта>\n' >&2; exit 1; }

# ROOT резолвится по месту скрипта (Н-85).
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd -P 2>/dev/null)" \
  || { printf 'NOT_IMPLEMENTED: нет корня скрипта\n' >&2; exit 2; }

# База контракта (И-2): --repo R → R; без флага → ROOT (072 дословно).
if [ -n "$REPO_ARG" ]; then
  BASE="$(cd "$REPO_ARG" 2>/dev/null && pwd -P 2>/dev/null)" \
    || { printf 'NOT_IMPLEMENTED: нет корня проекта: %s\n' "$REPO_ARG" >&2; exit 2; }
else
  BASE="$ROOT"
fi

command -v git >/dev/null 2>&1 \
  || { printf 'NOT_IMPLEMENTED: нет git\n' >&2; exit 2; }
command -v bash >/dev/null 2>&1 \
  || { printf 'NOT_IMPLEMENTED: нет bash\n' >&2; exit 2; }

# ODIN-KLASS (контракт 171): общий class-check дверей. Правило (что считается
# повтором, что его снимает) живёт ОДИН раз — в scripts/lib_klass_nahodki.py;
# здесь только вызов шва. Шва в этой установке нет — значит class-check в этой
# установке не стоит: дверь идёт дальше (тишина, не ложный отказ).
klass171() {
  [ -f "$ROOT/scripts/lib_klass_nahodki.py" ] || return 0
  python3 "$ROOT/scripts/lib_klass_nahodki.py" --repo "$1" --sostojanie "$2" --role "$3"
}

# klass171-precritic: незакрытый повтор класса останавливает нового критика
# (все предметы scope). Без --sostojanie живого state нет — дверь проверяет
# форму, а не разрешает живой спавн, и class-check не выполняется.
if [ -n "$SOSTOJANIE" ]; then klass171 "$BASE" "$SOSTOJANIE" critic || exit "$?"; fi

# Контракт существует и читается (отн-путь от базы: ROOT либо R)
[ -f "$BASE/$CONTRACT" ] \
  || { printf 'NOT_IMPLEMENTED: контракт не найден: %s\n' "$CONTRACT" >&2; exit 2; }
[ -r "$BASE/$CONTRACT" ] \
  || { printf 'NOT_IMPLEMENTED: контракт не читается: %s\n' "$CONTRACT" >&2; exit 2; }
CONTRACT_FILE="$BASE/$CONTRACT"

refuse() { printf 'ОТКАЗ: %s\n' "$1" >&2; exit 1; }

# ── (а) precision-гейт и (б) spec-preflight на ПЕРЕДАННОМ контракте ──
# Без --repo — 072 дословно: cd в ROOT, гейты идут с `.` == ROOT.
# С --repo R (Frontier И-2, Рв96-3) ноги (а)/(б) зовутся ВСЕГДА, с R
# вместо `.` — без условия «есть scripts/check_precision_gate.sh в R»:
# гейты харнеса судят чужой контракт (§Остаточный риск 103: если
# precision/spec-гейт отвергнет toy, это дефект toy, не ослабление гейта).
if [ -n "$REPO_ARG" ]; then
  GATE_ROOT="$BASE"
else
  GATE_ROOT="$ROOT"
fi
# cd в ROOT — ноги (а)/(б) гейтов ожидают `.` == ROOT-пути (а не чужого cwd);
# прецедент stub-двери батареи 072. Гейт идёт ОТНОСИТЕЛЬНЫМ путём
# (bash scripts/check_…sh), чтобы `.` при вызове гейта резолвилось в
# cwd-окружения (== ROOT после cd); с --repo корень гейта — сам R.
cd "$ROOT" || { printf 'NOT_IMPLEMENTED: нет корня\n' >&2; exit 2; }
if ! bash scripts/check_precision_gate.sh "$GATE_ROOT" "$CONTRACT" >/dev/null 2>&1; then
  refuse "precision-gate красен: $CONTRACT"
fi
if ! bash scripts/check_spec_ready.sh "$GATE_ROOT" "$CONTRACT" >/dev/null 2>&1; then
  refuse "spec-ready красен: $CONTRACT"
fi

# ── (в) Н-39 — привязка стаба в прозе; порог (правило 8): цитата в
# кавычках — отметка, не предложение; вырезаем кавычные спаны до поиска.
#
# Словари токенов/глаголов — дословно из слова владельца (контракт 072 §Предмет):
#   стаб-токены:   s[0-9]+ | стаб | обманка
#   глаголы:       умирает | ловится | краснеет | падает
#   связки:        клетк | вход | кейс
#
# Все три словаря должны присутствовать в одной строке ВНЕ кавычек → отказ.
# Б1 (адверсарий 072-r1): связка «sN + глагол + клетка/вход/кейс»,
# РАЗНЕСЁННАЯ переводом строки на соседнюю непустую строку, — то же
# утверждение, что и однострочная форма; перенос строки не меняет смысла.
# Проверяем КАЖДУЮ строку (как раньше) И КАЖДУЮ пару физически соседних
# непустых строк (n-1,n) — склейка через пробел; номер отказа — ПЕРВАЯ
# строка связки (n-1 для пары). Однострочная ЗАКАВЫЧЕННАЯ цитата
# остаётся зелёной — кавычки вырезаются ДО склейки, на каждой строке.
n=0
n39_pattern_stub='s[0-9]+|стаб|обманка'
n39_pattern_verb='умирает|ловится|краснеет|падает'
n39_pattern_link='клетк[а-яё]*|вход|кейс'
n39_match() { # $1 = текст (кавычки уже вырезаны)
  printf '%s\n' "$1" | LC_ALL=C grep -Eq "$n39_pattern_stub" \
    && printf '%s\n' "$1" | LC_ALL=C grep -Eq "$n39_pattern_verb" \
    && printf '%s\n' "$1" | LC_ALL=C grep -Eq "$n39_pattern_link"
}
prev_scan=""
prev_n=0
while IFS= read -r line || [ -n "$line" ]; do
  n=$((n + 1))
  # Порог (правило 8): цитата в кавычках — отметка, не предложение.
  scan="$(printf '%s\n' "$line" | sed -e 's/«[^»]*»//g' -e 's/„[^“]*“//g' -e 's/"[^"]*"//g' -e 's/`[^`]*`//g')"
  if n39_match "$scan"; then
    refuse "Н-39: привязка стаба в прозе, строка $n"
  fi
  if [ -n "$scan" ] && [ -n "$prev_scan" ] && [ "$prev_n" -eq $((n - 1)) ] \
     && n39_match "$prev_scan $scan"; then
    refuse "Н-39: привязка стаба в прозе, строка $prev_n"
  fi
  prev_scan="$scan"; prev_n="$n"
done < "$CONTRACT_FILE"

# ── (д) КОНТРАКТ 996: гейт сверки с источниками ─────────────────────────
# При объявленном sourceCanon вызывается check_project_sources.sh
# (stage=pre_critic). Без канона gate не запускается (К6 «без канона →
# rc 0 без запуска»). pre_critic при отказе — rc 1 с маркером
# SOURCE_GATE_FAILED/INVALID/MISSING/UNAVAILABLE.
if [ -n "$REPO_ARG" ] && [ -x "$ROOT/scripts/check_project_sources.sh" ]; then
  srcs_out="$(bash "$ROOT/scripts/check_project_sources.sh" --repo "$BASE" --contract "$CONTRACT" --stage pre_critic 2>&1)"
  srcs_rc=$?
  if [ "$srcs_rc" -ne 0 ]; then
    refuse "source gate: $srcs_out"
  fi
fi

# ── (г) ФОРМА КОНТЕКСТ:/§Существующее (Решение 6 контракта 095, §13.3) ──
# Скоуп: правило А-384 — нога вооружена ТОЛЬКО в живом дереве/клоне харнеса
# (где есть реестр контрактов); toy-миры 072/verify_antiplacebo его
# не несут — там судится СВОЯ механика ног (а)-(в), нога (г) не
# применяется (приёмка 095 п.7: нога формы не ослабляет дверь 072).
# Контракт 103 (Frontier И-2): на проектном --repo нога вооружается
# ПРОФИЛЬНЫМ реестром — <workflowPaths.registry>/contracts.tsv в R
# (эффективное значение: репо-слой, иначе defaults слоя проекта), не
# корневым реестром харнеса; А-384 закрывается тем же движением.
# Контракт без строк `КОНТЕКСТ:` ИЛИ без секции `## Существующее` —
# именованный отказ ДО критика (И-13 инварианта 095; форма проверяется
# здесь, полнота содержимого — критиком). grep -qE '^КОНТЕКСТ:' ищет
# префикс строки; маркер `## Существующее` — точный заголовок секции
# (любой уровень вложенности, без хвостового `:`). Локаль C для
# стабильности диапазонов кириллицы.
_arm_reg_dir=""
if [ -n "$REPO_ARG" ]; then
  if [ -f "$BASE/harness.project.json" ]; then
    command -v jq >/dev/null 2>&1 \
      || { printf 'NOT_IMPLEMENTED: нет jq\n' >&2; exit 2; }
    # Рв96-2: эффективный registry — из scripts/profile_resolver.sh
    # (Предмет 103: второй резолвер запрещён): слой проекта ищется по
    # HARNESS_PROJECT_LAYER_ROOT (умолчание — сам R), не под R.
    # Рв96-14: placeholder ci.workflow НЕ создаётся — резолвер зовётся
    # на дереве как есть (чтение, без записи в дерево проекта), его
    # отказ печатается дословно.
    _pc_resolver="$ROOT/scripts/profile_resolver.sh"
    [ -x "$_pc_resolver" ] \
      || { printf 'NOT_IMPLEMENTED: нет profile_resolver.sh\n' >&2; exit 2; }
    _pc_err="$(mktemp)"
    if ! _pc_merged="$(HARNESS_PROJECT_LAYER_ROOT="${HARNESS_PROJECT_LAYER_ROOT:-$BASE}" "$_pc_resolver" --repo "$BASE" 2>"$_pc_err")"; then
      _pc_reason="$(cat "$_pc_err" 2>/dev/null || true)"
      rm -f "$_pc_err"
      printf 'ОТКАЗ: %s\n' "${_pc_reason#profile ОТКАЗ: }" >&2
      exit 1
    fi
    rm -f "$_pc_err"
    _arm_reg_dir="$(printf '%s' "$_pc_merged" | jq -r '.workflowPaths.registry.value // empty')"
    unset _pc_merged _pc_resolver _pc_err _pc_reason
  fi
  [ -n "$_arm_reg_dir" ] || _arm_reg_dir="registry"
else
  _arm_reg_dir="registry"
fi
if [ -r "$BASE/$_arm_reg_dir/contracts.tsv" ]; then
if ! LC_ALL=C grep -qE '^КОНТЕКСТ:' "$CONTRACT_FILE"; then
  refuse "форма: контракт без строк КОНТЕКСТ:"
fi
if ! LC_ALL=C grep -qE '^##[[:space:]]+Существующее([[:space:]]*|[[:space:]]+.*)$' "$CONTRACT_FILE"; then
  refuse "форма: контракт без секции ## Существующее"
fi
fi
unset _arm_reg_dir

# ── (д2) ГЕЙТ ПРЕДПОСЫЛОК (контракт 122 §Г3) ──────────────────────────────────
# Контракт, текст которого заявляет CI-пути (.github/workflows/ или
# .harness/ci.json), обязан нести поле `ПРЕДПОСЫЛКИ:` с полным списком
# secret/variable/environment/setting (боль 995 п.4: незаведённый секрет виден
# только на CI). Вызов БЕЗ --freeze: заморозка со сверкой gh — прерогатива
# freeze_contract, здесь живого gh ещё нет. Судьба КОДА возврата гейта, а не его
# текста: отказ, напечатанный с rc 0, дверь не открывает. Ноги (а)-(г) выше не
# тронуты.
# ОТСУТСТВИЕ ГЕЙТА ЗДЕСЬ ПРОПУСКАЕТСЯ (`-x`) — в отличие от freeze_contract, где
# гейт fail-closed: замер показал, что fail-closed здесь ломает ЗАМОРОЖЕННУЮ
# батарею 072 — её мир (fixtures/pre_critic/_toy.sh) копирует подмножество гейтов
# и check_predposylki.sh в нём нет (замер: bash scripts/verify_antiplacebo.sh
# --scope pre_critic → rc 1, «нет положительного контроля» на обеих фикстурах).
# Смена поведения 072 — не зона implementer контракта 122.
if [ -x "$ROOT/scripts/check_predposylki.sh" ]; then
  pp_rc=0
  pp_out="$(bash "$ROOT/scripts/check_predposylki.sh" "$BASE" "$CONTRACT_FILE" 2>&1)" || pp_rc=$?
  # rc 2 (ошибка вызова/среды) трактуется как fail-closed: нечем проверить ≠
  # проверено (тот же приём, что 6а-тери в freeze).
  [ "$pp_rc" -eq 0 ] \
    || refuse "гейт предпосылок 122 красен (rc=$pp_rc): $(printf '%s' "$pp_out" | head -n 1)"
  printf '  ok   гейт предпосылок: %s\n' "$(printf '%s' "$pp_out" | tail -n 1)" >&2
fi

# ── (д3) ГЕЙТ ТРЕКА ЭКРАНА (контракт 158, И-6) ────────────────────────────
# Экран набора (маркер ekrannyj_nabor_158 в разделе приёмки контракта) обязан
# нести ТРЕК; риск-экран без строки ТРЕК: ПОЛНЫЙ и без слова владельца —
# именованный отказ. Гейт — носитель грамматики: он зовёт тот же эталон,
# что и батарея набора, поэтому «эталон ↔ гейт» не расходятся.
#
# Нога (д3) и гейт ставятся ОДНИМ коммитом реализации контракта 158 (окна
# «нога без гейта» нет). ОТСУТСТВИЕ ГЕЙТА ЗДЕСЬ ПРОПУСКАЕТСЯ (`-x`) — как
# нога (д2): в чужих toy-мирах двери гейта трека нет, и их отсутствие не
# должно ломать дверь; в дереве харнеса гейт есть.
if [ -x "$ROOT/scripts/check_trek_ekrana.sh" ]; then
  trek_rc=0
  trek_out="$(bash "$ROOT/scripts/check_trek_ekrana.sh" "$BASE" "$CONTRACT" 2>&1)" || trek_rc=$?
  # Судьба — код возврата гейта, а не его текст: отказ, напечатанный с rc 0,
  # дверь не открывает.
  [ "$trek_rc" -eq 0 ] \
    || refuse "трек-гейт красен (rc=$trek_rc): $(printf '%s' "$trek_out" | head -n 1)"
  printf '  ok   гейт трека: %s\n' "$(printf '%s' "$trek_out" | tail -n 1)" >&2
fi

# ── (е) КОНТРАКТ 187а: ДВЕРЬ АРХИТЕКТУРЫ ────────────────────────────────────
# На проектном --repo дверь архитектуры (scripts/check_architecture_contract.sh)
# судит закреплённую модель: `check --base` против утверждённого снимка.
# rc модели 1 → ARCH_CHECK; rc 2/NOT_EVALUATED → ARCH_NOT_EVALUATED. Зелёного
# результата у rc 2 не бывает: «не вынесено» ≠ «сошлось». Нога вооружена
# ТОЛЬКО для проекта в режиме 187а (backend с закреплённой моделью) и ТОЛЬКО
# для кодового предмета: харнесс, mob и документальные предметы её не видят.
# Отказ — именованный (маркер в stderr), критик не зовётся.
if [ -n "$REPO_ARG" ] && [ -x "$ROOT/scripts/check_architecture_contract.sh" ]; then
  _a187_rc=0
  _a187_out="$(cd "$ROOT" && bash scripts/check_architecture_contract.sh --repo "$BASE" --model-only "$CONTRACT" 2>&1)" || _a187_rc=$?
  if [ "$_a187_rc" -ne 0 ]; then
    _a187_first="$(printf '%s' "$_a187_out" | head -n 1)"
    refuse "дверь архитектуры 187а красна: $_a187_first"
  fi
  printf '  ok   дверь архитектуры 187а: %s\n' "$(printf '%s' "$_a187_out" | tail -n 1)" >&2
fi

# ── (ж)/(з)/(и) — ФОРМА ДО КРИТИКА (контракт 191) ─────────────────────────────
# Три ноги формы, порядок ж → з → и, ПОСЛЕ существующих ног (а)–(е). Ноги
# вооружены ОТ BASE — корень СУДИМОГО дерева (ROOT без --repo, R с --repo):
# и скрипт гейта, и проверка его существования — в BASE. Гейта в BASE нет →
# нога пропускается МОЛЧА (канон ног (д2)/(д3): чужие toy-миры и проектные
# --repo-деревья без гейтов формы ведут себя как раньше). Fail-closed: ЛЮБОЙ
# ненулевой rc гейта (1 и 2) — именованный отказ двери rc 1 («нечем проверить»
# ≠ «проверено»), критик не зовётся.
noga_formy() { # <маркер> <скрипт-гейта> [аргументы…]
  local marker="$1" script="$2"; shift 2
  [ -x "$BASE/$script" ] || return 0
  local rc=0 out
  out="$(bash "$BASE/$script" "$@" 2>&1)" || rc=$?
  if [ "$rc" -ne 0 ]; then
    refuse "$marker (rc=$rc): $(printf '%s' "$out" | head -n 1)"
  fi
  printf '  ok   %s\n' "$marker" >&2
}

# (ж) модель угроз — форма секции «## Модель угроз» (контракт 041)
noga_formy "модель угроз красна" "scripts/check_threat_model.sh" "$BASE" "$CONTRACT"
# (з) потолки персон и раздел «Незаполненные требования:» (контракт 004)
noga_formy "потолки красны" "scripts/check_ceilings.sh" "$BASE"
# (и) грамматика каналов поля ПРОВОДКА (контракт 038, режим --grammar)
noga_formy "проводка красна" "scripts/check_provodka.sh" --grammar "$BASE" "$CONTRACT"

# (к) сдаточный лист: дверь листа (контракт 193, Л2) — ПОСЛЕ ноги (и), последняя
# нога перед маркером двери. Вооружение ОТ BASE (канон ног ж/з/и): и скрипт
# двери, и проверка его существования — в BASE; двери в BASE нет → нога
# пропускается МОЛЧА (toy-миры 072/103 и проектные --repo-деревья ведут себя
# как раньше). Любой ненулевой rc двери (1 и 2) — отказ двери rc 1
# fail-closed: «нечем проверить» ≠ «проверено» (И6 контракта 193).
# SDACHA_OKRUG=1 — маркер внутреннего прогона двери листа: под ним нога молчит
# (разрыв рекурсии лист↔дверь: лист, чей ряд «Двери» зовёт pre_critic,
# завершается бюджетно, а не зацикливается).
if [ "${SDACHA_OKRUG:-0}" != "1" ] && [ -x "$BASE/scripts/check_sdacha.sh" ]; then
  noga_formy "сдаточный лист красен" "scripts/check_sdacha.sh" "$BASE" "$CONTRACT" --run
fi

printf 'КРИТИК: дверь зелёная\n'
exit 0