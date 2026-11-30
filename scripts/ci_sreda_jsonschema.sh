#!/usr/bin/env bash
# scripts/ci_sreda_jsonschema.sh — среда CI для done-двери 231: движок jsonschema по пину
# ops/server/validators.tsv (строка `jsonschema`). Done-дверь читает конфиг форм вердиктов
# через scripts/validate_std.sh json; в образе runner'а GitHub нужной версии нет → отказ
# `done: DONE_FORMS_CONFIG` во всех батареях, гоняющих done_contract.sh.
#
# Поведение:
#   * вне CI (GITHUB_ACTIONS пуст) — ничего не ставит, rc 0 (станция ставит движок сама);
#   * идемпотентно: движок нужной версии уже виден python3 — rc 0, ничего не ставит;
#   * иначе ставит СИСТЕМНО (`sudo -n pip --break-system-packages`): миры батарей и шарды
#     анти-плацебо подменяют HOME, `--user`-установка им не видна;
#   * `--ignore-installed`: на раннере jsonschema стоит пакетом debian (без RECORD), pip не может
#     его снять — ставим пин поверх, не трогая пакет дистрибутива;
#   * версия — только из файла пинов (второго источника нет); нет строки пина или установка
#     не удалась — именованный отказ rc 2, не молчаливый успех.
#
# Коды возврата: 0 — зелёное (версия уже стоит, установлена, или вне CI), 2 — именованный отказ (нет строки пина, установка не удалась).
# Вызывается из scripts/run_ci_lane.sh и scripts/verify_antiplacebo.sh ДО прогона ключей
# (грамматика шагов реестра 083 — только `npm run`/`bash <путь>`; К5 087 — два run-шага в ci).
set -u
[ -n "${GITHUB_ACTIONS:-}" ] || exit 0
SELF_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
PINS="${VALIDATE_STD_PINS:-$SELF_DIR/../ops/server/validators.tsv}"
ver="$(awk -F'\t' '$1=="jsonschema"{print $2; exit}' "$PINS" 2>/dev/null)"
if [ -z "$ver" ]; then
  printf 'ci_sreda_jsonschema: ОТКАЗ: нет строки пина jsonschema в %s\n' "$PINS" >&2
  exit 2
fi
if python3 -c 'import sys, jsonschema; from importlib.metadata import version; sys.exit(0 if version("jsonschema") == sys.argv[1] else 1)' "$ver" >/dev/null 2>&1; then
  exit 0
fi
if sudo -n python3 -m pip install -q --break-system-packages --ignore-installed "jsonschema==$ver" >&2; then
  exit 0
fi
printf 'ci_sreda_jsonschema: ОТКАЗ: jsonschema==%s не установлен (sudo -n pip)\n' "$ver" >&2
exit 2
