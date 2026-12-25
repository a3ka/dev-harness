#!/usr/bin/env bash
# НЕ БАРЬЕР: шов подготовки PIN-PR 271 (контракт 271, И1–И6) — две независимые
# операции prepare и compare; общий код — соседний модуль
# scripts/lib_pin_pr_271.py (пин по расположению, НЕ PATH); приёмка — красная
# батарея fixtures/workshop_project/pin_pr_271/red_pin_pr_271.sh
# (--repo/--model/--stabs/--catalog/--sintaksis), персональной фикстуры у шва нет.
#
# Публичный интерфейс:
#   bash scripts/prepare_pin_pr_271.sh prepare ARCH SHA PRODUCT --branch pin/NAME --work-item PREFIX-N
#   bash scripts/prepare_pin_pr_271.sh compare ARCH OLD_SHA NEW_SHA PACKAGE
#
# Подготовка, НЕ допуск пина: коммит не создаётся, push/fetch/pull/merge не
# выполняются, прежние официальные побайтные двери не меняются. Смысловое
# равенство пакета — информационный сигнал: rc 0 ТОЛЬКО при побайтном равенстве.
#
# Возвращает: 0 — операция выполнена (stdout — один JSON, stderr пуст);
#             1 — именованный отказ контракта (stdout пуст, stderr — причина);
#             2 — нечем выполнить (PIN_INFRA / NOT_IMPLEMENTED) — зеленью не зачёт.
set -uo pipefail

unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE GIT_OBJECT_DIRECTORY \
      GIT_ALTERNATE_OBJECT_DIRECTORIES GIT_TEMPLATE_DIR GIT_CEILING_DIRECTORIES \
      GIT_LITERAL_PATHSPECS GIT_GLOB_PATHSPECS GIT_NOGLOB_PATHSPECS GIT_ICASE_PATHSPECS
# Каналы подмены конфигурации Git из окружения: GIT_CONFIG_PARAMETERS и
# GIT_CONFIG_COUNT с парами GIT_CONFIG_KEY_n/GIT_CONFIG_VALUE_n задают
# конфигурацию извне — в том числе исполняемые команды фильтров. Здесь
# внешняя подмена снимается целиком (И1, И3); внутренний шов повторяет
# то же для каждого вызова git — на случай запуска модуля без обёртки.
unset GIT_CONFIG_PARAMETERS GIT_CONFIG_COUNT
for _pin271_var in ${!GIT_CONFIG_KEY_@} ${!GIT_CONFIG_VALUE_@}; do
  unset "$_pin271_var"
done
export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null

SELF_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"

command -v python3 >/dev/null 2>&1 \
  || { printf 'PIN_INFRA: нет python3\n' >&2; exit 2; }
[ -r "$SELF_DIR/lib_pin_pr_271.py" ] \
  || { printf 'PIN_INFRA: нет lib_pin_pr_271.py\n' >&2; exit 2; }
# python3 — из закрытого списка доверенных системных каталогов: подмена
# интерпретатора из PATH выдала бы зелёную подготовку за чужую.
_pin271_py=""
for _pin271_dir in /usr/bin /bin /usr/local/bin; do
  if [ -f "$_pin271_dir/python3" ] && [ -x "$_pin271_dir/python3" ]; then
    _pin271_py="$_pin271_dir/python3"
    break
  fi
done
[ -n "$_pin271_py" ] \
  || { printf 'PIN_INFRA: нет python3 в доверенных каталогах\n' >&2; exit 2; }

exec "$_pin271_py" -B "$SELF_DIR/lib_pin_pr_271.py" "$@"
