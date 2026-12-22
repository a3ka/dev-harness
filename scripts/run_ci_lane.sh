#!/usr/bin/env bash
# scripts/run_ci_lane.sh — lane-раннер параллельной джобы `ci` (контракт 083,
# инвариант 2). Исполняет ключи lane В ПОРЯДКЕ АРГУМЕНТОВ, останавливаясь
# на первом отказе именем ключа. Исполнение в cwd, из которого вызван раннер.
#
# Использование: bash scripts/run_ci_lane.sh <ключ> [<ключ> ...]
#   rc 0 — все ключи lane зелёные (порядок сохранён, журнал done.log по порядку);
#   rc 1 — отказ шага (причина именует ключ) ИЛИ неизвестный ключ (тоже именованный);
#   rc ≥2 — отказ bash'а (например, пропавший registry/ci-steps.tsv).
#
# Коды возврата:
# Грамматика:
#   * registry ОБЯЗАН существовать: `registry/ci-steps.tsv` относительно cwd.
#     Отсутствие — именованный отказ rc 1, файлы не трогаются.
#   * `step`-строка резолвится: `bash <путь>` исполняется в cwd; `npm run <key>`
#     резолвится в `npm run <key>` в cwd (cwd обязан быть деревом с package.json).
#   * Неизвестный ключ — именованный отказ rc 1, ни один более ранний ключ
#     того же вызова не должен был не отработать.
#   * legkij-ключ исполняется под лимитом времени (контракт 267, И5): предел —
#     CI_LEGKIJ_TIMEOUT_SECONDS (ASCII-десятичная запись без знака, значение
#     1…999999999 секунд; нет переменной — 120 секунд); истечение лимита —
#     именованный отказ rc 124 со строкой `lane: LEGKIJ_TIMEOUT <ключ> (<секунд>s)`,
#     поздние ключи не исполняются; значение вне области — именованный отказ rc 1
#     `lane: LEGKIJ_TIMEOUT_CONFIG <ключ>` ДО запуска ключа.
#
# Защиты (модель угроз контракта 083, инвариант 2):
#   * остановка на первом отказе — fail-fast (поведение прежней последовательной
#     джобы, прецедент 082; не ослабление);
#   * неизвестный ключ — rc 1, НЕ тихий успех (НЕ пропуск);
#   * реестр открывается от cwd — никаких абсолютных путей, никаких
#     «по умолчанию» в /home/harness.
set -uo pipefail

REG="registry/ci-steps.tsv"
if [ ! -f "$REG" ]; then
  printf 'lane: предмет отсутствует: нет реестра %s\n' "$REG" >&2
  exit 1
fi
if [ "$#" -lt 1 ]; then
  printf 'lane: использование: bash scripts/run_ci_lane.sh <ключ> [<ключ> ...]\n' >&2
  exit 1
fi

# 231: среда CI — движок jsonschema по пину ops/server/validators.tsv ставится ДО ключей
# (done-дверь читает конфиг форм через validate_std.sh json); вне CI скрипт ничего не делает,
# в мирах без скрипта — пропуск. Отказ среды — отказ lane (rc скрипта).
if [ -f scripts/ci_sreda_jsonschema.sh ]; then
  bash scripts/ci_sreda_jsonschema.sh || exit $?
fi

# Сборка индекса ключ→команда в памяти (файл мал, читаем один раз).
# Контракт 087 И-2: ключи обоих видов (step ∪ legkij) исполняются одинаково —
# индекс общий. Контракт 083 И-1: грамматика строки «tab/key/weight/command»,
# комментарии — строки, начинающиеся с «#» (после tab-strip'а).
declare -A LANE_CMD=()
declare -A LANE_WEIGHT=()
declare -A LANE_KIND=()
while IFS=$'\t' read -r kind key weight command; do
  case "$kind" in
    step|legkij)
      [ -n "$key" ] || continue
      LANE_CMD["$key"]="$command"
      LANE_WEIGHT["$key"]="$weight"
      LANE_KIND["$key"]="$kind"
      ;;
  esac
done < <(awk -F'	' '/^[[:space:]]*#/ {next} $1=="step" || $1=="legkij" {print}' "$REG")

# Исполнение ключей в порядке вызова; rc 0 на всех, любое отклонение —
# именованный отказ, остановка. Контракт 087 И-9: после КАЖДОГО исполненного
# ключа печатается строка замера отдельной строкой stdout: «замер: <key> <sec>».
for k in "$@"; do
  cmd="${LANE_CMD[$k]:-}"
  if [ -z "$cmd" ]; then
    printf 'lane: неизвестный ключ: %s\n' "$k" >&2
    exit 1
  fi
  printf '+ %s\n' "$cmd" >&2
  t0="$(date +%s)"
  # ЛИМИТ legkij-КЛЮЧА (контракт 267, И5): зависший лёгкий ключ заканчивается
  # ИМЕНОВАННЫМ отказом rc124, поздние ключи не исполняются (fail-fast ниже).
  # Предел — документированный runtime-шов CI_LEGKIJ_TIMEOUT_SECONDS: ASCII-десятичная
  # запись без знака (полное совпадение ^0*[1-9][0-9]*$), значение 1…999999999 секунд
  # ПОСЛЕ строкового удаления ведущих нулей (без восьмеричной интерпретации и без
  # ограничения длины исходной записи). Нет переменной — 120 секунд; заданная пустая
  # строка и всё вне области (не-цифры, «+1», «1000000000») — именованный отказ
  # rc 1 «lane: LEGKIJ_TIMEOUT_CONFIG <ключ>» ДО запуска ключа, без насыщения и без
  # замены default. Тяжёлый шаг (kind=step) этого лимита не получает.
  limit=""
  timer=()
  timer_log=""
  if [ "${LANE_KIND[$k]}" = "legkij" ]; then
    limit="${CI_LEGKIJ_TIMEOUT_SECONDS-120}"
    if [[ ! "$limit" =~ ^0*[1-9][0-9]*$ ]]; then
      printf 'lane: LEGKIJ_TIMEOUT_CONFIG %s\n' "$k" >&2
      exit 1
    fi
    limit="${limit#"${limit%%[!0]*}"}"
    if [ "${#limit}" -gt 9 ]; then
      printf 'lane: LEGKIJ_TIMEOUT_CONFIG %s\n' "$k" >&2
      exit 1
    fi
    timer=(timeout --verbose --kill-after=2s "${limit}s")
    # Диагностика таймера — в отдельный файл: по ней отличается ЭСКАЛАЦИЯ
    # SIGKILL (таймер убит — приходит 137) от собственного exit 137 ключа.
    timer_log="$(mktemp)" || exit 1
  fi
  # КАНАЛ ФАКТА «ВНЕШНИЙ ТАЙМЕР ДОБИЛ КОМАНДУ» (контракт 267, И5; правка К-01):
  # доказательство эскалации — строка таймера о KILL, и она должна приходить ИЗ
  # ТАЙМЕРА, а не из stderr исполняемой команды. Иначе ИСТОЧНИК факта подделывается:
  # команда, сама вызывающая timeout (вложенный), печатает ту же строку о KILL, и
  # собственный exit 137 ключа выдаётся за эскалацию (ложные rc124 LEGKIJ_TIMEOUT).
  # Поэтому каналы разведены:
  #   fd 3 — ИСХОДНЫЙ stderr раннера (копия снимается ДО подмены fd 2);
  #   fd 2 на время исполнения — файл диагностики ТАЙМЕРА (пишет ТОЛЬКО таймер);
  #   stderr исполняемой команды уходит в fd 3 напрямую, минуя файл таймера.
  # Диагностика таймера возвращается в поток после исполнения — так строка о KILL
  # доступна для разбора отказа.
  exec 3>&2
  if [ -n "$timer_log" ]; then exec 2>"$timer_log"; fi
  # GITHUB_EVENT_NAME у self-test'ов СНИМАЕТСЯ (решение консультанта m2541 п.3,
  # вариант (б)). Джоба pull_request экспортирует GITHUB_EVENT_NAME=pull_request
  # в окружение ВСЕХ шагов lane, а замороженное И1 218
  # (contracts/218-okno-frozen-v-pr.md) включает по этой переменной режим
  # окна PR: его включают проверки check_charter/check_contract_frozen по
  # переменной окружения GITHUB_EVENT_NAME=pull_request; миру нужна база
  # origin/main, которой в мирах батарей НЕТ — зелёные на push шаги краснеют
  # PR_WINDOW_BASE_MISSING (PR #1442, run 45772933886: l6
  # check:charter-tekst-do-tega-210-family-selftest, l7
  # check:incr-pustoe-okno-217-family-selftest, l4 check:document, l2
  # drill:contract-change). Правило — данные/узкий предикат по КЛАССАМ ключей
  # (R-0102), не «все шаги»:
  #   * `*-family-selftest` — self-test'ы батарей семей (измерено красны
  #     210/217; остальные члены класса переменную не читают, чистка им
  #     безразлична);
  #   * `check:document` — doc-батарея строит миры с check_charter без
  #     PR-базы;
  #   * `drill:contract-change` — учебный прогон ведёт check_contract_frozen
  #     в toy-мире без origin/main.
  # Реальные проверки уставной защиты (legkij: check:charter,
  # check:contract-frozen и др.) переменную СОХРАНЯЮТ: окно PR в бою обязано
  # видеть событие.
  # stderr исполняемой команды уходит в fd 3 (исходный stderr раннера) — в файл
  # диагностики таймера он НЕ попадает (см. «КАНАЛ ФАКТА» выше): так файл остаётся
  # каналом ТОЛЬКО таймера, и вложенный timeout либо напечатанная ключом строка
  # «timeout: sending signal KILL to command …» не подделывают эскалацию.
  case "$k" in
    *-family-selftest|check:document|drill:contract-change)
      env -u GITHUB_EVENT_NAME "${timer[@]}" bash -c "exec 2>&3; $cmd"
      ;;
    *)
      "${timer[@]}" bash -c "exec 2>&3; $cmd"
      ;;
  esac
  rc=$?
  exec 2>&3 3>&-
  if [ -n "$timer_log" ]; then
    cat "$timer_log" >&2
    # ЭСКАЛАЦИЯ SIGKILL (kill-after=2с): таймер убит — приходит 137. Это НЕ
    # собственный exit 137 ключа: доказательство эскалации — строка таймера о KILL,
    # а файл диагностики содержит ТОЛЬКО вывод таймера (каналы разведены выше),
    # поэтому ни вложенный timeout, ни напечатанная ключом строка не выдают себя
    # за эскалацию. Собственный 137 ключа остаётся 137 (его проксирует
    # «lane: отказ ключа …»).
    if [ "$rc" -eq 137 ] && grep -q '^timeout: sending signal KILL to command ' "$timer_log"; then
      rc=124
    fi
    rm -f "$timer_log"
  fi
  # ИСТЕЧЕНИЕ ЛИМИТА (контракт 267, И5): rc 124 — именованный отказ таймера; имя
  # таймаута — отдельная строка stderr, чтобы отказ читался без разбора кодов.
  if [ "$rc" -eq 124 ] && [ "${LANE_KIND[$k]}" = "legkij" ]; then
    printf 'lane: LEGKIJ_TIMEOUT %s (%ss)\n' "$k" "$limit" >&2
  fi
  t1="$(date +%s)"
  printf 'замер: %s %d\n' "$k" "$((t1 - t0))"
  if [ "$rc" -ne 0 ]; then
    printf 'lane: отказ ключа %s (rc=%s)\n' "$k" "$rc" >&2
    exit "$rc"
  fi
done
exit 0
