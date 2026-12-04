#!/usr/bin/env bash
# ПРИЧИНА: спек-гейт 036: замер расходится: заявлено 6, команда даёт 7
# 201 К-08 / R-0528: фактический вывод M1 нельзя заменить константой.
# Н-39: именно этот вход привязан к м2 (n != 6 вместо M1 != n) кодом.
# Дерево и N равны шести НА ОБОИХ входах: независимый M2 не может
# случайно покрасить мутанта вместо отсутствующего сравнения M1.
# Контроль: по одной строке в файле; красный сосед: в одном две строки.
# Мутант принимает сосед rc 0 / OK, настоящий субъект отказывает rc 1.
# Стаб — копия закреплённого исторического потребителя в своём Git-мире, REPO
# только читается. Ожидания заданы в памяти до вызовов. Конформность:
# относительный ASCII-глоб внутри команды, её stdout — целое число.
# Строки контракта и мутации — литеральный shell-код для другого процесса.
# shellcheck disable=SC2016
set -euo pipefail

G="$WORK/zelenyj"; H="$WORK/konstanta"
export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null
unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE GIT_OBJECT_DIRECTORY \
      GIT_ALTERNATE_OBJECT_DIRECTORIES GIT_TEMPLATE_DIR GIT_CEILING_DIRECTORIES
for root in "$G" "$H"; do
  mkdir -p "$root/contracts" "$root/items" "$root/scripts"
  git init -q -b main "$root"
  git -C "$root" -c user.name=Фикстура -c user.email=fixture@local \
    -c core.hooksPath=/dev/null -c commit.gpgsign=false \
    commit -q --allow-empty -m 'изолированный census-мир'
  for ((i = 1; i <= 6; i++)); do
    printf 'counted\n' > "$root/items/$i.txt"
  done
done
CONTRACT=contracts/998-census.md
for root in "$G" "$H"; do
  printf '%s\n' 'замер: `cat items/*.txt | wc -l` = 6 census items/*.txt' > "$root/$CONTRACT"
done
printf 'counted\ncounted\n' > "$H/items/1.txt"

if ! source_text="$(git -C "$REPO" show '17cb73b2aecacac6798483c826c4e02d139c99de:scripts/check_spec_ready.sh')"; then
  printf 'NOT_IMPLEMENTED: исторический субъект м2 недоступен\n' >&2; exit 2
fi
needle='if [ "$M1" -ne "$n" ]; then'
replacement='if [ "$n" -ne 6 ]; then'
if [[ "$source_text" != *"$needle"* ]]; then
  printf 'NOT_IMPLEMENTED: якорь м2 census не найден\n' >&2; exit 2
fi
rest="${source_text#*"$needle"}"
if [[ "$rest" == *"$needle"* ]]; then
  printf 'NOT_IMPLEMENTED: якорь м2 census неоднозначен\n' >&2; exit 2
fi
printf '%s\n' "${source_text/"$needle"/"$replacement"}" > "$H/scripts/check_spec_ready.sh"
if ! git -C "$REPO" show '17cb73b2aecacac6798483c826c4e02d139c99de:scripts/lib_registry.sh' > "$H/scripts/lib_registry.sh"; then
  printf 'NOT_IMPLEMENTED: историческая библиотека м2 недоступна\n' >&2; exit 2
fi

out="$("$BARRIER" "$G" "$CONTRACT")"
[ "$out" = OK ] || { printf 'census-контроль: ожидался OK, получено %s\n' "$out" >&2; exit 1; }
rc=0; out="$(bash "$H/scripts/check_spec_ready.sh" "$H" "$CONTRACT" 2>&1)" || rc=$?
if [ "$rc" -ne 0 ] || [ "$out" != OK ]; then
  printf 'м2 не предъявлен: ожидались rc 0 / OK, получены rc %s / %s\n' "$rc" "$out" >&2
  exit 1
fi
printf 'свидетельство м2: константа принимает M1=7 при N=M2=6, rc 0 / OK\n' >&2
"$BARRIER" "$H" "$CONTRACT"
