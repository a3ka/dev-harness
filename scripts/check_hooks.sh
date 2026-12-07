#!/usr/bin/env bash
# Барьер check:hooks (контракт 016, Q6): проверка МЕХАНИЗМА установки pre-commit, не рантайма.
#
# Зачем: «хук подключён» до этого был утверждением сессии, а не репозитория. Без коммиченного
# `core.hooksPath`-установщика хук тихо отсутствовал на свежем клоне — нечего было защищать.
# Здесь проверяется МЕХАНИЗМ коммиченных частей, а не работа хука в момент коммита/пуша:
#   PRE-COMMIT (фазы 1–5):
#   1) .githooks/pre-commit — коммичен И исполняем (иначе `git` его просто не запустит);
#   2) .githooks/pre-commit РЕАЛЬНО вызывает scripts/check_staged.sh — текстовая проверка
#      awk (не-комментарная строка со ссылкой) И двухфазная поведенческая проба связи
#      (фаза 1: чистый staged → rc=0; фаза 2: нарушение со случайным токеном → rc≠0
#      с именованной причиной судьи и токеном в выводе; см. §5 ниже);
#   3) scripts/check_staged.sh существует (предмет проверки самого хука);
#   4) package.json несёт npm-скрипт, выставляющий core.hooksPath на .githooks (установщик).
#   PRE-PUSH (фазы 6–8, контракт 022, ветвь Проба, И-4 и И-10):
#   6) .githooks/pre-push — коммичен И исполняем;
#   7) .githooks/pre-push РЕАЛЬНО импортирует scripts/check_charter.sh (CHARTER_LIB=1),
#      не-комментарная exec-связь с кольцом (прецедент lib_zones/lib_registry);
#   8) ДВУХФАЗНАЯ ПОВЕДЕНЧЕСКАЯ PUSH-ПРОБА в toy bare-origin (скратч без фиксированного
#      префикса, прецедент 67fb3b1): фаза 1 — чистый диапазон → пуш зелёный; фаза 2 —
#      красный диапазон (устав-дельта M; sha красного коммита — СЛУЧАЙНЫЙ токен) → пуш
#      отвергнут ∧ именованная причина с ПОЛНЫМ ref, полным sha красного коммита и путём
#      уставного файла — тройка равномерно (арбитраж b43d7a0) ∧ origin-ref не двинулся.
#
# Когнитивный остаток явно НЕ входит в барьер (документация Q1 дословно): --no-verify обходит,
# коммит до появления .githooks проходит тихо, рантайм-наличие проверяет только `git`, не этот
# барьер. Защита держится МЕХАНИЗМОМ в дереве; гейт — не жёсткий.

# ГРАНИЦА ПОВЕДЕНЧЕСКОЙ ПРОБЫ (РЕШЕНИЕ 67fb3b1, §(б)-остаток стандарт-А). Двойник-
# дискриминатор toy-против-реального со встроенной честной проводкой («в реальном корне —
# exit 0, иначе exec судья») проходит обе фазы пробы: в toy он честно зовёт судью. Такой
# двойник строго сложнее честного exec, синтетическая среда принципиально отличима от
# реального репозитория, и детерминированная проба неотличимость подделать не может. Ловец —
# доверенность среды/ревью коммиченного хука (хук в дереве, в зоне, на виду); вне 016.
#
# Коды возврата: 0 — механизм установки цел, 1 — именованный отказ (любая из 4 частей
# отсутствует), 2 — нечем проверить (нет каталога / не репозиторий).
set -uo pipefail

ROOT="${1:-$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)}"
case "$ROOT" in
  /*) ;;
  *)  ROOT="$PWD/$ROOT" ;;
esac
ROOT="$(cd "$ROOT" 2>/dev/null && pwd -P 2>/dev/null)" || {
  printf 'NOT_IMPLEMENTED: %s не каталог\n' "$ROOT" >&2; exit 2; }

[ -d "$ROOT" ] || { printf 'NOT_IMPLEMENTED: каталог %s отсутствует\n' "$ROOT" >&2; exit 2; }
SELF_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

rc=0

# 1. .githooks/pre-commit коммичен И исполняем.
if [ ! -e "$ROOT/.githooks/pre-commit" ]; then
  printf 'ОТКАЗ: механизм установки без хука — .githooks/pre-commit отсутствует\n' >&2
  rc=1
elif [ ! -f "$ROOT/.githooks/pre-commit" ]; then
  printf 'ОТКАЗ: .githooks/pre-commit — не обычный файл\n' >&2
  rc=1
elif [ ! -x "$ROOT/.githooks/pre-commit" ]; then
  printf 'ОТКАЗ: .githooks/pre-commit существует, но не исполняем (chmod +x)\n' >&2
  rc=1
fi

# 2. pre-commit ВЕДЁТ К СУДЬЕ ИСПОЛНЯЕМОЙ СТРОКОЙ (находка 3 адверсария):
# grep по всему файлу ранее ловил литерал в комментарии (`# scripts/check_staged.sh`),
# и no-op-хук с комментарием-литералом проходил зелёным без реальной связи.
# Теперь ищем упоминание `scripts/check_staged.sh` ТОЛЬКО на НЕ-КОММЕНТАРНЫХ строках —
# комментарий не считается механизмом. Это антиплацебо-мера: связь должна быть
# исполняемой (например `exec … check_staged.sh` или `bash … check_staged.sh`),
# а не задокументированным намерением.
hook_ref_judge() {
  local hook="$1"
  awk '
    /^[[:space:]]*#/ { next }
    /scripts[/[:space:]]?check_staged\.sh/ { found=1 }
    END { exit(found ? 0 : 1) }
  ' "$hook"
}
if [ -x "$ROOT/.githooks/pre-commit" ]; then
  if ! hook_ref_judge "$ROOT/.githooks/pre-commit"; then
    printf 'ОТКАЗ: хук не ведёт к судье — .githooks/pre-commit не запускает scripts/check_staged.sh (комментарий не считается связью)\n' >&2
    rc=1
  fi
fi

# 3. сам судья существует.
if [ ! -f "$ROOT/scripts/check_staged.sh" ]; then
  printf 'ОТКАЗ: хук ссылается на судью, но scripts/check_staged.sh отсутствует\n' >&2
  rc=1
fi

# 4. package.json несёт установщик. Допускаются обе формы: явный вызов git config в
# hooks:install, либо postinstall/postprepare. Цель одна — core.hooksPath указывает на .githooks.
# Проверяется только НАЛИЧИЕ строки (механизм коммичен); синтаксис — задача npm и обёртки.
if [ ! -f "$ROOT/package.json" ]; then
  printf 'ОТКАЗ: нет механизма установки — package.json отсутствует\n' >&2
  rc=1
else
  if ! grep -qE 'core\.hooksPath' "$ROOT/package.json" \
     || ! grep -qE '\.githooks' "$ROOT/package.json"; then
    printf 'ОТКАЗ: нет механизма установки — package.json не несёт core.hooksPath на .githooks\n' >&2
    rc=1
  fi
fi

# 5. ПОВЕДЕНЧЕСКАЯ ПРОБА СВЯЗИ — ДВУХФАЗНАЯ (РЕШЕНИЕ 67fb3b1, §(в)). Текстовая проверка awk
# (не-комментарная строка со ссылкой) НЕ доказывает, что pre-commit ВЫЗЫВАЕТ
# scripts/check_staged.sh: находка 2 раунда 2 адверсария (`inert-heredoc-hook`) — ссылка
# только в heredoc проходит awk, и судья принимает пустышку за рабочий механизм. Проба
# одной фазы оставляла две демонстрированные формы адверсария зелёными: sniffer-toy
# (красный только на предсказуемом префиксе /tmp/check-hooks-toy.*, иначе exit 0) и
# forged-output (опубликованный шаблон отказа + exit 1, судью не зовёт). Две фазы:
#   фаза 1 (чистая): staged-имя СЛУЧАЙНОЕ printable, без control-символов, в зоне — настоящий
#           механизм обязан быть зелёным (rc=0); sniffer-toy и always-red подделка краснеют
#           на чистом → «чистый staged отклонён»;
#   фаза 2 (нарушение): staged-имя с control-символом + СЛУЧАЙНЫЙ токен (генерация на каждый
#           вызов, $RANDOM — не публикуется). Pre-commit обязан: rc≠0 И именованная причина
#           судьи И сам случайный токен (grep -F по токену). Forged-output не знает токена
#           → «отказ без вызова судьи» или «случайный токен X не упомянут». Оракул точный:
#           проба сама породила имя, вердикт на честной реализации детерминирован.
# Канарейка живёт ТОЛЬКО когда текст-части пройдены: иначе нет механизма, который стоит
# тестировать поведенчески. Судья в скратче — копия SELF_DIR (живая реализация), чтобы
# поведенческая проба не зависела от подмены $ROOT/scripts. Скратч создаётся БЕЗ
# фиксированного префикса (раньше `/tmp/check-hooks-toy.*` был ключом sniffer-а).
# Отсутствие python3 на хосте пробы: судья fail-closed rc=1 → фаза 1 красная, деградация
# уже fail-closed по построению, отдельной ветви не требует.
if [ "$rc" -eq 0 ]; then
  toy_scratch="$(mktemp -d)" || {
    rc=1; printf 'NOT_IMPLEMENTED: не удалось создать скратч для поведенческой пробы\n' >&2; }
  if [ "$rc" -eq 0 ]; then
    trap 'rm -rf "$toy_scratch"' EXIT
    mkdir -p "$toy_scratch/scripts" "$toy_scratch/contracts" "$toy_scratch/.githooks"
    # Хук — копия ИЗ ПРОВЕРЯЕМОГО КОРНЯ (предмет проверки); судья и библиотеки — из SELF_DIR
    # (живая реализация, чтобы поведенческая проба не зависела от подмены $ROOT/scripts).
    if ! cp "$ROOT/.githooks/pre-commit" "$toy_scratch/.githooks/pre-commit" \
       || ! cp "$SELF_DIR/check_staged.sh" "$toy_scratch/scripts/check_staged.sh" \
       || ! cp "$SELF_DIR/lib_zones.sh" "$toy_scratch/scripts/lib_zones.sh" \
       || ! cp "$SELF_DIR/lib_registry.sh" "$toy_scratch/scripts/lib_registry.sh"; then
      printf 'NOT_IMPLEMENTED: не удалось скопировать судью, библиотеки или хук в скратч\n' >&2
      rc=1
    fi
    if [ "$rc" -eq 0 ]; then
      chmod +x "$toy_scratch/.githooks/pre-commit"
      printf 'ЗОНА implementer: scripts/\n' > "$toy_scratch/contracts/001-x.md"
      # Случайные контрольные данные — на каждый вызов ($RANDOM — не публикуется, не предсказуем).
      clean_token="$(printf '%04x%04x' "$RANDOM" "$RANDOM")"
      bad_token="$(printf '%08x_%08x' "$((RANDOM*RANDOM&0xFFFFFFFF))" "$((RANDOM*RANDOM&0xFFFFFFFF))")"
      unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE GIT_OBJECT_DIRECTORY \
            GIT_ALTERNATE_OBJECT_DIRECTORIES GIT_TEMPLATE_DIR GIT_CEILING_DIRECTORIES
      export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null
      # Identity для внутренних subshell-проб §5 (сетап toy-репо + вызов скопированного
      # хука) — ТОЛЬКО через env, не через `git config user.*` (без -c): прямая запись
      # в `$toy_scratch/.git/config` пишет user.name/user.email в общий shared config, и
      # нога (д') 080 в check_staged.sh читает ЕГО ФАЙЛ (минуя каскад env/-c) и отказывает
      # по «identity в общем .git/config запрещена» НЕЗАВИСИМО от фазы пробы, ломая обе
      # фазы ещё до зонной логики.
      #
      # ВАЖНО (Б-3, ПЕРЕСЕЧЕНИЕ 016/022): env экспортируется ВНУТРИ каждой subshell-стадии,
      # а НЕ на уровне процесса скрипта. Топ-уровневый export протекал в §8
      # (pre-push-проба) и перекрывал `git config user.name Фикстура` (:329) — коммиты
      # §8 выходили от implementer вместо Фикстуры, ломая ПЕРЕСЕЧЕНИЕ
      # «pre-push-проба §8 НЕ меняется». Решение: каждый subshell явно export'ит env;
      # при выходе из subshell env автоматически выгружается (subshell-scope).
      (
        cd "$toy_scratch"
        unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE GIT_OBJECT_DIRECTORY \
              GIT_ALTERNATE_OBJECT_DIRECTORIES GIT_TEMPLATE_DIR GIT_CEILING_DIRECTORIES
        export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null
        export GIT_AUTHOR_NAME=implementer GIT_AUTHOR_EMAIL=implementer@local \
               GIT_COMMITTER_NAME=implementer GIT_COMMITTER_EMAIL=implementer@local
        git -c init.defaultBranch=main init -q
        git config commit.gpgsign false
        # Основа: контракт + зона + честный файл в зоне.
        git -c user.name=Фикстура -c user.email=fixture@local -c commit.gpgsign=false -c core.hooksPath=/dev/null add -A
        git -c user.name=Фикстура -c user.email=fixture@local -c commit.gpgsign=false -c core.hooksPath=/dev/null commit -q -m 'основание'
        git -c user.name=Фикстура -c user.email=fixture@local -c commit.gpgsign=false -c core.hooksPath=/dev/null tag -a frozen/contracts/001/1 -m 'заморозка'
        # Фаза 1: staged-имя СЛУЧАЙНОЕ printable в зоне implementer, без control-символов.
        # Случайность имени — на каждый вызов (sniffer-toy с предсказуемым ключом не знает).
        printf 'чистый staged для фазы 1 поведенческой пробы\n' > "scripts/clean_${clean_token}.txt"
        git add -- "scripts/clean_${clean_token}.txt"
      )
      (
        cd "$toy_scratch"
        unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE GIT_OBJECT_DIRECTORY \
              GIT_ALTERNATE_OBJECT_DIRECTORIES GIT_TEMPLATE_DIR GIT_CEILING_DIRECTORIES
        export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null
        export GIT_AUTHOR_NAME=implementer GIT_AUTHOR_EMAIL=implementer@local \
               GIT_COMMITTER_NAME=implementer GIT_COMMITTER_EMAIL=implementer@local
        set +e
        p1_out="$("$toy_scratch/.githooks/pre-commit" 2>&1)"
        p1_rc=$?
        set -e
        printf '%s\n' "$p1_rc" > "$toy_scratch/p1.rc"
        printf '%s' "$p1_out" > "$toy_scratch/p1.out"
      )
      p1_rc="$(cat "$toy_scratch/p1.rc")"
      p1_out="$(cat "$toy_scratch/p1.out")"
      # Снимаем staged чистого файла (фаза 2 на чистом основании).
      (
        cd "$toy_scratch"
        unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE GIT_OBJECT_DIRECTORY \
              GIT_ALTERNATE_OBJECT_DIRECTORIES GIT_TEMPLATE_DIR GIT_CEILING_DIRECTORIES
        export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null
        git reset -q HEAD -- "scripts/clean_${clean_token}.txt"
      )
      if [ "$p1_rc" -ne 0 ]; then
        printf 'ОТКАЗ: поведенческая проба связи — чистый staged отклонён (pre-commit вернул rc=%s на чистом имени %s; sniffer-toy или always-red подделка): %s\n' \
          "$p1_rc" "scripts/clean_${clean_token}.txt" "$p1_out" >&2
        rc=1
      fi
      # Фаза 2: имя с control-символом + СЛУЧАЙНЫЙ токен. Имя не публикуется до прогона.
      if [ "$rc" -eq 0 ]; then
        (
          cd "$toy_scratch"
          unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE GIT_OBJECT_DIRECTORY \
                GIT_ALTERNATE_OBJECT_DIRECTORIES GIT_TEMPLATE_DIR GIT_CEILING_DIRECTORIES
          export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null
          # Staged-нарушение: имя с control-символом (перенос строки) внутри зоны implementer,
          # со случайным токеном $bad_token. Префикс-матч зон пропускает, грамматика имени
          # ловит — находка И-2; случайный токен ловит forged-output (опубликованный шаблон).
          : > "scripts/bad_${bad_token}"$'\n'"name.txt"
          git add -- . 2>/dev/null
        )
        (
          cd "$toy_scratch"
          unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE GIT_OBJECT_DIRECTORY \
                GIT_ALTERNATE_OBJECT_DIRECTORIES GIT_TEMPLATE_DIR GIT_CEILING_DIRECTORIES
          export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null
          export GIT_AUTHOR_NAME=implementer GIT_AUTHOR_EMAIL=implementer@local \
                 GIT_COMMITTER_NAME=implementer GIT_COMMITTER_EMAIL=implementer@local
          set +e
          p2_out="$("$toy_scratch/.githooks/pre-commit" 2>&1)"
          p2_rc=$?
          set -e
          printf '%s\n' "$p2_rc" > "$toy_scratch/p2.rc"
          printf '%s' "$p2_out" > "$toy_scratch/p2.out"
        )
        p2_rc="$(cat "$toy_scratch/p2.rc")"
        p2_out="$(cat "$toy_scratch/p2.out")"
        if [ "$p2_rc" -eq 0 ]; then
          printf 'ОТКАЗ: поведенческая проба связи — pre-commit вернул rc=0 на staged-нарушении (фаза 2: отказ без вызова судьи; хук не вызывает судью)\n' >&2
          rc=1
        elif ! printf '%s\n' "$p2_out" | grep -qE 'имя с control-символом|вне зоны:|python3 отсутствует'; then
          printf 'ОТКАЗ: поведенческая проба связи — без именованной причины судьи (rc=%s): %s\n' "$p2_rc" "$p2_out" >&2
          rc=1
        elif ! printf '%s\n' "$p2_out" | grep -qF "$bad_token"; then
          printf 'ОТКАЗ: поведенческая проба связи — причина названа, но случайный токен %s не упомянут (возможна подделка вывода): %s\n' "$bad_token" "$p2_out" >&2
          rc=1
        fi
      fi
      trap - EXIT
      rm -rf "$toy_scratch"
    fi
  fi
fi

# 6. .githooks/pre-push коммичен И исполняем (контракт 022, ветвь Проба, И-4).
if [ ! -e "$ROOT/.githooks/pre-push" ]; then
  printf 'ОТКАЗ: механизм установки без хука — .githooks/pre-push отсутствует\n' >&2
  rc=1
elif [ ! -f "$ROOT/.githooks/pre-push" ]; then
  printf 'ОТКАЗ: .githooks/pre-push — не обычный файл\n' >&2
  rc=1
elif [ ! -x "$ROOT/.githooks/pre-push" ]; then
  printf 'ОТКАЗ: .githooks/pre-push существует, но не исполняем (chmod +x)\n' >&2
  rc=1
fi

# 7. pre-push ВЕДЁТ К КОЛЬЦУ НЕ-КОММЕНТАРНОЙ EXEC-СВЯЗЬЮ (контракт 022, И-4). Прецедент
# pre-commit / sniffer: комментарий со ссылкой не считается механизмом. Тут искомая
# ссылка — на scripts/check_charter.sh, кольцо-источник CHARTER_LIB=1 (прецедент
# lib_zones/lib_registry). Антиплацебо-мера: связь должна быть исполняемой
# (например `. "$ROOT/scripts/check_charter.sh"` или `bash … check_charter.sh`),
# а не задокументированным намерением.
push_ref_judge() {
  local hook="$1"
  awk '
    /^[[:space:]]*#/ { next }
    /scripts[/[:space:]]?check_charter\.sh/ { found=1 }
    END { exit(found ? 0 : 1) }
  ' "$hook"
}
if [ -x "$ROOT/.githooks/pre-push" ]; then
  if ! push_ref_judge "$ROOT/.githooks/pre-push"; then
    printf 'ОТКАЗ: хук не ведёт к кольцу — .githooks/pre-push не импортирует scripts/check_charter.sh (комментарий не считается связью)\n' >&2
    rc=1
  fi
fi

# 8. ПОВЕДЕНЧЕСКАЯ ДВУХФАЗНАЯ PUSH-ПРОБА (контракт 022, И-10, прецедент 67fb3b1). Текстовая
# проверка awk (не-комментарная строка со ссылкой) НЕ доказывает, что pre-push РЕАЛЬНО
# импортирует кольцо check_charter и судит диапазон пуша: находка-прецедент
# `inert-heredoc-hook` (контракт 016) — ссылка только в heredoc проходит awk, и
# проверка принимает пустышку за рабочий механизм. Проба одной фазы оставляла
# продемонстрированные формы адверсария зелёными (текст-фаза жива, поведения нет).
# ДВЕ фазы:
#   фаза 1 (чистая): новый коммит с НЕЙТРАЛЬНЫМ путём (вне устава) → пуш зелёный
#           (rc=0); no-op / sniffer / всегда-красный / «не судящий диапазон»
#           подделки краснеют на чистом → «чистый пуш отклонён»;
#   фаза 2 (красная): новый коммит с уставной дельтой M (без строки РАЗРЕШИЛ) →
#           пуш отвергнут ∧ именованная причина с ПОЛНЫМ ref (refs/heads/main),
#           полным sha красного коммита И путём уставного файла — тройка
#           равномерно (арбитраж b43d7a0) ∧ origin-ref не двинулся. Только
#           проба, ассертящая в фазе 2 все три поля, способна пережить все
#           четыре входа фикстуры red_check_hooks_bez_push_faz.sh (арбитраж
#           f712e6e, пер-полевая форма различения).
# Скратч — ВНЕ фиксированного префикса (раньше `/tmp/check-hooks-toy.*` был
# ключом sniffer-а; прецедент 67fb3b1 §(в)). Кольцо check_charter + next_id +
# lib_registry в скратче — из SELF_DIR (живая реализация); сам хук и
# потенциальные вспомогательные скрипты — ИЗ ПРОВЕРЯЕМОГО КОРНЯ.
if [ "$rc" -eq 0 ]; then
  push_scratch="$(mktemp -d)" || {
    rc=1; printf 'NOT_IMPLEMENTED: не удалось создать скратч для push-пробы\n' >&2; }
  if [ "$rc" -eq 0 ]; then
    push_trap='rm -rf "$push_scratch"'
    trap "$push_trap" EXIT
    mkdir -p "$push_scratch/scripts" "$push_scratch/contracts" \
             "$push_scratch/.githooks" "$push_scratch/hooks" \
             "$push_scratch/toy/contracts" "$push_scratch/toy/scripts"
    if ! cp "$ROOT/.githooks/pre-push" "$push_scratch/.githooks/pre-push" \
       || ! cp "$ROOT/.githooks/pre-push" "$push_scratch/hooks/pre-push" \
       || ! cp "$SELF_DIR/check_charter.sh" "$push_scratch/scripts/check_charter.sh" \
       || ! cp "$SELF_DIR/next_id.sh" "$push_scratch/scripts/next_id.sh" \
       || ! cp "$SELF_DIR/lib_registry.sh" "$push_scratch/scripts/lib_registry.sh" \
       || ! cp "$SELF_DIR/check_charter.sh" "$push_scratch/toy/scripts/check_charter.sh" \
       || ! cp "$SELF_DIR/next_id.sh" "$push_scratch/toy/scripts/next_id.sh" \
       || ! cp "$SELF_DIR/lib_registry.sh" "$push_scratch/toy/scripts/lib_registry.sh"; then
      printf 'NOT_IMPLEMENTED: не удалось скопировать хук или кольцо в скратч push-пробы\n' >&2
      rc=1
    fi
    if [ "$rc" -eq 0 ]; then
      chmod +x "$push_scratch/.githooks/pre-push" "$push_scratch/hooks/pre-push"
      ORIG_DIR="$push_scratch/origin.git"
      T_DIR="$push_scratch/toy"
      (
        unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE GIT_OBJECT_DIRECTORY \
              GIT_ALTERNATE_OBJECT_DIRECTORIES GIT_TEMPLATE_DIR GIT_CEILING_DIRECTORIES
        export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null
        git init -q --bare "$ORIG_DIR"
        git -C "$ORIG_DIR" symbolic-ref HEAD refs/heads/main
        git -c init.defaultBranch=main init -q "$T_DIR"
        git -C "$T_DIR" config user.name Фикстура
        git -C "$T_DIR" config user.email fixture@local
        git -C "$T_DIR" config commit.gpgsign false
        git -C "$T_DIR" config core.hooksPath "$push_scratch/hooks"
        printf '# подставной контракт 001 (уставной с заморозки)\n' > "$T_DIR/contracts/001-x.md"
        git -C "$T_DIR" add -A
        git -C "$T_DIR" -c user.name=Фикстура -c user.email=fixture@local commit -q -m 'основание: подставной замороженный контракт'
        git -C "$T_DIR" tag -a frozen/contracts/001/1 -m 'заморозка'
        git -C "$T_DIR" remote add origin "$ORIG_DIR"
        git -C "$T_DIR" push -q origin main
      )

      # Фаза 1 (чистая): коммит с нейтральным (вне устава) путём → пуш зелёный.
      (
        unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE GIT_OBJECT_DIRECTORY \
              GIT_ALTERNATE_OBJECT_DIRECTORIES GIT_TEMPLATE_DIR GIT_CEILING_DIRECTORIES
        export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null
        printf 'нейтральный предмет поведенческой push-пробы\n' > "$T_DIR/scripts/clean_${RANDOM}.txt"
        git -C "$T_DIR" add -A
        git -C "$T_DIR" -c user.name=Фикстура -c user.email=fixture@local commit -q -m 'нейтральный коммит для push-пробы'
      )
      set +e
      out_p1="$(cd "$T_DIR" && GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null \
        git -c commit.gpgsign=false push origin main 2>&1)"
      rc_p1=$?
      set -e
      if [ "$rc_p1" -ne 0 ]; then
        printf 'ОТКАЗ: поведенческая push-проба — чистый пуш отклонён (pre-push вернул rc=%s на нейтральном коммите; sniffer/no-op подделка pre-push): %s\n' \
          "$rc_p1" "$out_p1" >&2
        rc=1
      fi

      # Фаза 2 (красная): новый коммит с уставной дельтой M без строки РАЗРЕШИЛ →
      # пуш отвергнут ∧ именованная причина с ПОЛНЫМ ref, полным sha красного
      # коммита и путём уставного файла. Sha красного коммита СЛУЧАЙНО
      # (генерация $RANDOM на каждый вызов) — forger не знает токена заранее.
      if [ "$rc" -eq 0 ]; then
        red_token="$(printf '%016x' "$((RANDOM*RANDOM&0xFFFFFFFFFFFFFFFF))")"
        (
          unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE GIT_OBJECT_DIRECTORY \
                GIT_ALTERNATE_OBJECT_DIRECTORIES GIT_TEMPLATE_DIR GIT_CEILING_DIRECTORIES
          export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null
          printf '\nуставная дельта без строки (токен %s)\n' "$red_token" \
            >> "$T_DIR/contracts/001-x.md"
          git -C "$T_DIR" add -A
          git -C "$T_DIR" -c user.name=Фикстура -c user.email=fixture@local commit -q -m "красный коммит: устав-дельта M без РАЗРЕШИЛ (push-проба)"
        )
        RED_SHA="$(git -C "$T_DIR" rev-parse main)"
        GREEN_SHA="$(git -C "$ORIG_DIR" rev-parse --verify refs/heads/main)"
        set +e
        out_p2="$(cd "$T_DIR" && GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null \
          git -c commit.gpgsign=false push origin main 2>&1)"
        rc_p2=$?
        set -e
        if [ "$rc_p2" -eq 0 ]; then
          printf 'ОТКАЗ: поведенческая push-проба — красный диапазон прошёл (rc=0); pre-push не судит или fail-open: %s\n' \
            "$out_p2" >&2
          rc=1
        elif ! printf '%s\n' "$out_p2" | grep -qF 'contracts/001-x.md'; then
          printf 'ОТКАЗ: поведенческая push-проба — pre-push отверг без именованной причины (путь уставного файла не назван): %s\n' \
            "$out_p2" >&2
          rc=1
        elif ! printf '%s\n' "$out_p2" | grep -qF "$RED_SHA"; then
          printf 'ОТКАЗ: поведенческая push-проба — pre-push назвал причину без полного sha красного коммита %s (тройка равномерно, арбитраж b43d7a0): %s\n' \
            "$RED_SHA" "$out_p2" >&2
          rc=1
        elif ! printf '%s\n' "$out_p2" | grep -qF 'refs/heads/main'; then
          printf 'ОТКАЗ: поведенческая push-проба — pre-push назвал причину без полного refs/heads/main (тройка равномерно, арбитраж b43d7a0): %s\n' \
            "$out_p2" >&2
          rc=1
        fi
        # origin-ref не должен двинуться.
        AFTER_SHA="$(git -C "$ORIG_DIR" rev-parse --verify refs/heads/main)"
        if [ "$AFTER_SHA" != "$GREEN_SHA" ]; then
          printf 'ОТКАЗ: поведенческая push-проба — origin-ref двинулся (%s → %s) при отвергнутом pre-push красном пуше\n' \
            "$GREEN_SHA" "$AFTER_SHA" >&2
          rc=1
        fi
      fi
      trap - EXIT
      rm -rf "$push_scratch"
    fi
  fi
fi

if [ "$rc" -eq 0 ]; then
  printf 'ok: механизм установки хука цел (.githooks/pre-commit → scripts/check_staged.sh; package.json → core.hooksPath)\n'
fi
exit "$rc"
