#!/usr/bin/env bash
# ПРИЧИНА: спек-гейт 036: замер расходится: заявлено 6, дерево даёт 7
# 201 К-08 / R-0528: независимый положительный контроль В2.
# Реальная команда считает строки, независимая мера — явно созданные файлы.
# Честные census 2 и 7 зелены: константа 6 не заменяет проверку равенства.
# Красный сосед сохраняет вывод команды 6, но содержит семь файлов:
# единственная расходящаяся мера — M2. Ожидания заданы до вызова субъекта.
# Конформность: относительный ASCII-глоб литерально входит в команду,
# команда исполняется и печатает целое; собственный .git без frozen-тегов.
# Строки контракта — литеральный shell-код для другого процесса.
# shellcheck disable=SC2016
set -euo pipefail

G="$WORK/chestnyj"
mkdir -p "$G/contracts" "$G/items"
export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null
unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE GIT_OBJECT_DIRECTORY \
      GIT_ALTERNATE_OBJECT_DIRECTORIES GIT_TEMPLATE_DIR GIT_CEILING_DIRECTORIES
git init -q -b main "$G"
git -C "$G" -c user.name=Фикстура -c user.email=fixture@local \
  -c core.hooksPath=/dev/null -c commit.gpgsign=false \
  commit -q --allow-empty -m 'изолированный census-мир'
CONTRACT=contracts/998-census.md

for count in 2 7; do
  for ((i = 1; i <= count; i++)); do
    printf 'counted\n' > "$G/items/$i.txt"
  done
  printf 'замер: `cat items/*.txt | wc -l` = %s census items/*.txt\n' "$count" > "$G/$CONTRACT"
  # Сверка целого вывода, а не произвольной подстроки OK.
  out="$("$BARRIER" "$G" "$CONTRACT")"
  [ "$out" = OK ] || { printf 'census-контроль %s: ожидался OK, получено %s\n' "$count" "$out" >&2; exit 1; }
done

# Семь файлов, только шесть строк counted: M1 == N, M2 != N.
printf 'uncounted\n' > "$G/items/7.txt"
printf '%s\n' 'замер: `cat items/*.txt | grep -c "^counted$"` = 6 census items/*.txt' > "$G/$CONTRACT"
"$BARRIER" "$G" "$CONTRACT"
