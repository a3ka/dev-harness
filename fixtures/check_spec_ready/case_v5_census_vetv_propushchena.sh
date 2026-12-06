#!/usr/bin/env bash
# ПРИЧИНА: спек-гейт 036: замер расходится: заявлено 7, команда даёт 6
# 201 К-08 / R-0528: В2 не может молча пропустить цикл census.
# Н-39: именно этот вход привязан к м1 (пустой вход цикла) кодом ниже.
# Положительный контроль: шесть файлов, шесть строк, заявлено шесть.
# Красный сосед: те же дерево и команда, заявлено семь. Мутант принимает
# его rc 0 / OK, настоящий субъект должен отказать rc 1 с причиной шапки.
# Стаб — копия закреплённого исторического потребителя в своём Git-мире;
# REPO только читается. Нет зависимости от будущих frozen-тегов установки.
# Конформность: ASCII-глоб внутри корня входит в исполняемую команду;
# замер имеет целочисленный вывод. Ожидания — в памяти до субъекта.
# Строки контракта и мутации — литеральный shell-код для другого процесса.
# shellcheck disable=SC2016
set -euo pipefail

G="$WORK/zelenyj"; H="$WORK/propushchennyj"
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
printf '%s\n' 'замер: `cat items/*.txt | wc -l` = 6 census items/*.txt' > "$G/$CONTRACT"
printf '%s\n' 'замер: `cat items/*.txt | wc -l` = 7 census items/*.txt' > "$H/$CONTRACT"

# Точное одноразовое изменение строки цикла, не второй оракул census.
if ! source_text="$(git -C "$REPO" show '17cb73b2aecacac6798483c826c4e02d139c99de:scripts/check_spec_ready.sh')"; then
  printf 'NOT_IMPLEMENTED: исторический субъект м1 недоступен\n' >&2; exit 2
fi
needle="$(cat <<'NEEDLE'
done < <(printf '%s\n' "$DRAFT_FULL" | grep '^замер: ' || true)
NEEDLE
)"
if [[ "$source_text" != *"$needle"* ]]; then
  printf 'NOT_IMPLEMENTED: якорь м1 census не найден\n' >&2; exit 2
fi
rest="${source_text#*"$needle"}"
if [[ "$rest" == *"$needle"* ]]; then
  printf 'NOT_IMPLEMENTED: якорь м1 census неоднозначен\n' >&2; exit 2
fi
printf '%s\n' "${source_text/"$needle"/'done < /dev/null'}" > "$H/scripts/check_spec_ready.sh"
if ! git -C "$REPO" show '17cb73b2aecacac6798483c826c4e02d139c99de:scripts/lib_registry.sh' > "$H/scripts/lib_registry.sh"; then
  printf 'NOT_IMPLEMENTED: историческая библиотека м1 недоступна\n' >&2; exit 2
fi

# Честный контроль проходит через канал проверяющего, не через стаб.
out="$("$BARRIER" "$G" "$CONTRACT")"
[ "$out" = OK ] || { printf 'census-контроль: ожидался OK, получено %s\n' "$out" >&2; exit 1; }
# Свидетельство дефекта только на адресном неверном census.
rc=0; out="$(bash "$H/scripts/check_spec_ready.sh" "$H" "$CONTRACT" 2>&1)" || rc=$?
if [ "$rc" -ne 0 ] || [ "$out" != OK ]; then
  printf 'м1 не предъявлен: ожидались rc 0 / OK, получены rc %s / %s\n' "$rc" "$out" >&2
  exit 1
fi
printf 'свидетельство м1: пропущенный census принимает 7 вместо 6, rc 0 / OK\n' >&2
"$BARRIER" "$H" "$CONTRACT"
