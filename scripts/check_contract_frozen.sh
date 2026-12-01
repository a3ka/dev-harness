#!/usr/bin/env bash
# Замороженный план или контракт НЕИЗМЕНЕН: блоб на HEAD побайтово равен блобу высшей заморозки.
#
# Инвариант от РЕЗУЛЬТАТА, а не от способа — как у `check_protected.sh`. Способов изменить
# утверждённый текст больше, чем можно перечислить: правка, переименование с восстановлением,
# слияние, «мелкое уточнение по ходу». Результат один: то, по чему раздали работу, больше не то,
# что лежит в дереве. Именно этот результат и стоил семи кругов на шаге 5, когда спека и красные
# критерии менялись во время исполнения.
#
# ЧЕРНОВИК ЗАКОНЕН. Файл без тегов `frozen/*` — черновик, и барьер печатает про него `ok`. Запрет
# раздавать работу по черновику держит не этот барьер, а роль исполнителя: его первое действие —
# убедиться, что контракт заморожен. Здесь запрещать нечего: план в работе пишется правками, и
# гейт, краснеющий на черновике, заставил бы морозить недописанное.
#
# ВЕРДИКТ КРИТИКА ПРОВЕРЯЕТСЯ НА КАЖДУЮ ВЕРСИЮ, а не только на высшую: тег, поставленный рукой
# мимо `freeze_contract.sh`, иначе прошёл бы незамеченным. Диагноз здесь ОДИН на все значения,
# отличные от `accept` («заморозка лежит поверх вердикта, который её не разрешил»), и это
# осознанно: разводить `FAIL`, `ESCALATE` и мусор обязан ПИСАТЕЛЬ, который решает, ставить ли тег.
# Читателю тег уже дан, и его предмет — что этот тег не имел права появиться, а не почему судья
# отказал.
#
# ЭТО ЧИТАТЕЛЬ реестра, поэтому `unknown-remote` (origin объявлен, но недоступен) годится как
# `full`: предмет барьера — совпадение блобов и наличие вердиктов, и от доступности сети он не
# зависит. Барьер, краснеющий от обрыва связи, выключают, а выключенный барьер не проверяет
# ничего. Писателю (`freeze_contract.sh`) то же слово означает отказ, и там это обосновано:
# выдача идентификатора необратима.
#
#   bash scripts/check_contract_frozen.sh            проверить это дерево
#   bash scripts/check_contract_frozen.sh <корень>   проверить другое (так предъявляется красным)
#
# Коды возврата: 0 — замороженное не изменено, 1 — изменено либо объявление вне грамматики,
# 2 — нечем проверить.
set -euo pipefail

# Унаследованные git-переменные подменяют предмет до первой команды: адверсарий предъявил ложное
# ЗЕЛЁНОЕ через `GIT_DIR` и `GIT_WORK_TREE` на механизме 2.
unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE GIT_OBJECT_DIRECTORY \
      GIT_ALTERNATE_OBJECT_DIRECTORIES GIT_TEMPLATE_DIR GIT_CEILING_DIRECTORIES
export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null

SELF_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# РЕШЕНИЯ ВЛАДЕЛЬЦА — ДАННЫЕ, А НЕ SHA-ЛИТЕРАЛЫ В КОДЕ (контракт 228, Ш-3): исторические
# исключения читает scripts/lib_owner.sh из registry/owner-overrides.tsv. Импорт библиотеки
# определяет функции и ничего не запускает (ни чтения чужого ROOT, ни CLI).
if [ -f "$SELF_DIR/lib_owner.sh" ]; then
  # shellcheck disable=SC1091
  . "$SELF_DIR/lib_owner.sh"
else
  # БАРЬЕР СКОПИРОВАН БЕЗ БИБЛИОТЕКИ ЧТЕНИЯ (инструмент 992, проба слабых реализаций и
  # проба 083 копируют барьер со СВОИМ списком библиотек): молчать о носителе ПОЛНОМОЧИЯ
  # нельзя. Реестр в судимом дереве ЕСТЬ — ОТКАЗ (fail-closed, И1/И3); реестра нет —
  # исключений нет (как при пустом файле). Это НЕ второй читатель: файл реестра здесь
  # не открывается — проверяется только его наличие.
  owner_override_stub() {  # <has|validate>
    if [ -e "${ROOT:-}/registry/owner-overrides.tsv" ]; then
      printf 'OWNER_OVERRIDES_INVALID: registry/owner-overrides.tsv:0: библиотека чтения реестра недоступна\n' >&2
      return 2
    fi
    if [ "${1:-}" = "validate" ]; then
      return 0
    fi
    return 1
  }
  owner_override_has()      { owner_override_stub has; }
  owner_override_validate() { owner_override_stub validate; }
fi
# Библиотеки — от СВОЕГО каталога, а не от проверяемого дерева: иначе код барьера приходил бы из
# предмета проверки.
NEXT_ID_LIB=1
# shellcheck disable=SC1091
. "$SELF_DIR/next_id.sh"
# shellcheck disable=SC1091
. "$SELF_DIR/lib_registry.sh"
# Грамматика РАЗРЕШИЛ-ВЛАДЕЛЕЦ и разбор дельты коммита — ИЗ УСТАВА, не копия: второй парсер
# разрешения владельца разъехался бы с первым первым же исключением из грамматики razreshil
# (она заморожена, 065/019/074/080). Библиотечный импорт определяет только функции; их `g` и
# `bad` разрешаются в наши — динамическая область bash.
CHARTER_LIB=1
# shellcheck disable=SC1091
. "$SELF_DIR/check_charter.sh"

# ── РЕЖИМ PR (контракт 218, инвариант 1) ─────────────────────────────────────
# Режим выбирает СОБЫТИЕ или явный --pr; имя ветки, владелец и detached HEAD на
# решение не смотрят. Push и локальный вызов без --pr сохраняют прежний
# режим: область всех планов и контрактов на HEAD и прежняя конъюнкция
# предстоящего v+1. Явный --pr снимается из аргументов — иначе он стал бы
# позиционным корнем («cd: --: invalid option»).
PR_ACTIVE=0
[ "${GITHUB_EVENT_NAME:-}" != pull_request ] || PR_ACTIVE=1
__pr_args=()
for __pr_arg in "$@"; do
  if [ "$__pr_arg" = --pr ]; then PR_ACTIVE=1; else __pr_args+=("$__pr_arg"); fi
done
set -- "${__pr_args[@]}"
unset __pr_args __pr_arg

ROOT="$(cd "${1:-"$SELF_DIR/.."}" && pwd)"

fails=0
ok()   { printf '  ok   %s\n' "$*" >&2; }
bad()  { fails=$((fails + 1)); printf '  FAIL %s\n' "$*" >&2; }
skip() { printf 'NOT_IMPLEMENTED: %s\n' "$*" >&2; exit 2; }

command -v git >/dev/null 2>&1 || skip "нет git — реестр заморозок прочитать нечем"
git -C "$ROOT" rev-parse --git-dir >/dev/null 2>&1 || skip "$ROOT не репозиторий git — реестра заморозок нет"
git -C "$ROOT" rev-parse --verify HEAD >/dev/null 2>&1 || skip "в $ROOT нет ни одного коммита"

g() { git -C "$ROOT" "$@"; }

# ИСТОЧНИК ПОЛНОМОЧИЯ ПРОВЕРЯЕТСЯ ДО СУДА (контракт 228, И3): битый или нечитаемый
# реестр — ОТКАЗ, а не «исключений нет». Проверка идёт ДО применения любого
# исключения, и поздняя ошибка не скрывается ранним совпадением.
owner_override_validate || exit 1

# ── ОКНО PR — СУД СВОЕЙ ИСТОРИИ (контракт 218) ───────────────────────────────
# В PR-режиме замораживается окно ветки: HEAD, main по живому origin и единственная
# merge-base фиксируются ОДИН раз, и судятся собственные коммиты ветки. Импорт
# main и поздние теги соседей в суд не входят; собственная правка — входит.
if [ "$PR_ACTIVE" = "1" ]; then
  mkdir -p "$ROOT/tmp"
  pr_prepare check_contract_frozen
  # НОСИТЕЛЬ ПОЛНОМОЧИЯ — суд 228 И5 в окне PR (Rev218 Б-1): самовнесённый
  # реестр не выдаёт permit через razreshil этому CLI, пока не разрешён сам.
  pr_owner_carriers || exit 1
fi

# ── реестр ────────────────────────────────────────────────────────────────────
state="$(registry_state "$ROOT" 'frozen/')"
case "$state" in
  full|unknown-remote) ;;
  *)
    printf 'ОТКАЗ: реестр заморозок (refs/tags/frozen/*) недоступен: %s\n' "$state" >&2
    printf 'Лечится: %s\n' "$(registry_cure "$state")" >&2
    exit 1
    ;;
esac

# ── предмет: планы и контракты на HEAD ────────────────────────────────────────
mkdir -p "$ROOT/tmp"
TMP="$(mktemp -d "$ROOT/tmp/frozen.XXXXXX")"
trap 'rm -rf "$TMP"' EXIT

# ИМЕНА ОБЛАСТИ — NUL-ТРАНСПОРТ (контракт 210): `ls-tree -z` печатает имя вербатим, и
# запись с кавычкой, обратной косой или не-ASCII остаётся ОДНОЙ записью. Прежняя
# форма (`ls-tree --name-only` + `awk '/\.md$/'`) такое имя ТЕРЯЛА: Git цитировал его
# C-кавычками, `awk` отбрасывал запись по несовпадению `.md$` — и документ целиком
# выпадал из области устава (находка Adv210c: контракт с кавычкой давал rc 0 и «на
# HEAD: 0» вместо отказа по несовпавшему блобу).
# Отбор `*.md` — ПО ЗАПИСИ, не по строке: имя с пробелом или control-байтом не должно
# ни потеряться, ни совпасть с посторонним путём. Список области остаётся построчным
# (как был): его читает основной цикл ниже, а запись NUL — граница имени.
# колонка 0 — механический шов замороженной батареи 210 (transport.py frozen_scope ищет '\ng ls-tree')
g ls-tree -r -z --name-only HEAD -- ':(literal)plans/' ':(literal)contracts/' > "$TMP/ls-raw" 2>/dev/null || true
if [ "$PR_ACTIVE" = "1" ]; then
  # ОБЛАСТЬ PR — только то, что затронула СОБСТВЕННАЯ история ветки: нетронутый
  # старый черновик на отстающей ветке не сверяется с поздним тегом соседнего
  # main (инвариант 4).
  pr_files > "$TMP/pr-files"
  while IFS= read -r p; do printf '%s\0' "$p"; done < "$TMP/pr-files" > "$TMP/ls-raw"
else
  :
fi
while IFS= read -r -d '' p; do
  [ -n "$p" ] || continue
  case "$p" in *.md) printf '%s\n' "$p" ;; esac
done < "$TMP/ls-raw" | sort > "$TMP/files" || true

# Все теги заморозок — один раз, а не по файлу: иначе N обращений к реестру там, где хватает
# одного, и вердикт зависел бы от того, сколько файлов в дереве.
if [ "$PR_ACTIVE" = "1" ]; then
  # В окне PR реестр — только заморозки ОБЛАСТИ PR: заморозка чужого, позднего
  # артефакта в суд не входит (инвариант 4).
  pr_tags > "$TMP/tags"
else
  g for-each-ref --format='%(refname)' 'refs/tags/frozen/' 2>/dev/null | sort > "$TMP/tags" || true
fi

# ТЕГ РЕЕСТРА — АННОТИРОВАННЫЙ (Н-35: судья поставил лёгкий тег руками мимо писателя).
# freeze_contract.sh — единственный писатель — создаёт тег всегда с причиной в сообщении:
# `git tag -a`. Лёгкий тег сообщения не имеет и механизмом заморозки не создаётся;
# его появление в реестре — след мимо процедуры. Различие механическое: тип объекта
# по ссылке — `tag` для аннотированного, `commit` для лёгкого.
while IFS= read -r t; do
  [ -n "$t" ] || continue
  objtype="$(g cat-file -t "$t" 2>/dev/null || true)"
  if [ -n "$objtype" ] && [ "$objtype" != tag ]; then
    bad "тег $t — лёгкий (объект $objtype, без сообщения-причины): реестр заморозок пишет только freeze_contract.sh (Н-35)"
  fi
done < "$TMP/tags"

checked=0; drafts=0; frozen=0
while IFS= read -r f; do
  [ -n "$f" ] || continue
  dir="${f%%/*}"
  base="${f##*/}"
  # Вложенные пути внутрь plans/ и contracts/ грамматикой не предусмотрены: номер выдаётся на
  # файл, и подкаталог означал бы два артефакта с одним номером.
  if [ "$dir/$base" != "$f" ]; then
    bad "объявление вне грамматики: $f — plans/ и contracts/ не имеют подкаталогов, номер выдаётся на файл"
    continue
  fi
  ARTIFACT_NUMBER=""
  rc=0
  parse_artifact_basename "$base" || rc=$?
  if [ "$rc" -ne 0 ] || [ -z "${ARTIFACT_NUMBER:-}" ]; then
    bad "объявление вне грамматики: $f — имя обязано быть NNN-<slug>.md (ровно три цифры, дефис, не-цифра)"
    continue
  fi
  checked=$((checked + 1))
  NNN="$(printf '%03d' "$ARTIFACT_NUMBER")"

  vmax=0
  while IFS= read -r t; do
    [ -n "$t" ] || continue
    if [[ "$t" =~ ^refs/tags/frozen/${dir}/${NNN}/([0-9]+)$ ]]; then
      k=$((10#${BASH_REMATCH[1]}))
      [ "$k" -gt "$vmax" ] && vmax="$k"
    fi
  done < "$TMP/tags"

  if [ "$vmax" -eq 0 ]; then
    drafts=$((drafts + 1))
    ok "$f — черновик, не заморожен"
    continue
  fi
  frozen=$((frozen + 1))

  # Побайтово: сравниваются ИМЕНА БЛОБОВ, а не текст. Текстовое сравнение зависело бы от локали и
  # переводов строк, а имя блоба есть sha1 содержимого — та же мера, которой пользуется сам git.
  head_blob="$(g rev-parse --verify --quiet "HEAD:$f" || true)"
  tag_blob="$(g rev-parse --verify --quiet "refs/tags/frozen/$dir/$NNN/$vmax^{commit}:$f" || true)"
  # НОСИТЕЛИ ПРАВКИ В ОКНЕ PR: собственные коммиты ветки, менявшие этот путь.
  # Их наличие — САМО ПО СЕБЕ отказ, даже когда итоговый блоб совпал с
  # заморожкой: собственная правка с последующим revert не амнистируется
  # равенством конечных блобов (инвариант 3).
  pr_pending=""
  if [ "$PR_ACTIVE" = "1" ]; then pr_pending="$(pr_changes)"; fi
  if [ -z "$tag_blob" ]; then
    bad "$f заморожен как v$vmax, но в коммите заморозки этого файла нет — тег поставлен не на то состояние"
  elif [ "$head_blob" != "$tag_blob" ] || [ -n "$pr_pending" ]; then
    # ПРЕДСТОЯЩЕЕ v+1 (слово владельца 2026-10-22 ~21:20, пункт 1 — дефект цикла 130 ×
    # contract-frozen): текст следующей версии УЖЕ в дереве, а тег v+1 публикуется ШТАТНО
    # ПОСЛЕ ленда текста (контракт 130: тег — после текста). До публикации тега дерево
    # проходит, когда одновременно:
    #   (а) на HEAD есть accept-вердикт критика версии v+1 — та же грамматика, что и у
    #       freeze_contract (первая строка `accept`);
    #   (б) КАЖДЫЙ коммит, меняющий текст после заморозки v$vmax, несёт валидную строку
    #       РАЗРЕШИЛ-ВЛАДЕЛЕЦ этого пути — грамматика razreshil из check_charter.sh,
    #       переиспользованная, а не скопированная;
    #   (в) блоб на HEAD равен блобу ЛОКАЛЬНОГО удержания v+1 (refs/frozen-hold/… — то, что
    #       gitw_teg_130.sh hold снял с тега писателя); в CI удержание недостижимо — оно не
    #       покидает машину писателя, — и вместо него судится консистентность дельты: коммиты
    #       текста не меняют ни одного другого файла contracts/*.md и plans/*.md.
    # Без (а)∧(б) отказ прежний ДОСЛОВНО: его текст уже называет выход, и вторая формулировка
    # разводила бы один предмет на два имени.
    vnext=$((vmax + 1))
    verdict_next="verdicts/critic/${dir}-${NNN}-v${vnext}.md"
    first_next="$(printf '%s\n' "$(g cat-file -p "HEAD:$verdict_next" 2>/dev/null || true)" \
      | sed -n 1p | tr -d '\r')"
    first_next="${first_next#"${first_next%%[![:space:]]*}"}"
    first_next="${first_next%"${first_next##*[![:space:]]}"}"

    pred_komity=""
    if [ "$first_next" = accept ]; then
      # (б): разрешение обязано лежать в каждом коммите-носителе текста — как у устава,
      # merge несёт строку в теле merge-коммита, а --diff-merges=first-parent предъявляет
      # evil merge, меняющий текст поверх первого родителя.
      if [ "$PR_ACTIVE" = "1" ]; then
        # В окне PR носители — собственные коммиты ветки, менявшие этот путь:
        # чужие коммиты main и поздние заморозки носителями не являются.
        pred_komity="$(pr_changes)"
      else
        pred_komity="$(g log -s --format=%H --no-renames --diff-merges=first-parent \
          "refs/tags/frozen/$dir/$NNN/$vmax"..HEAD -- "$f" 2>/dev/null || true)"
      fi
      # 200: окно (б) — коммит входит в список ТОЛЬКО когда diff пути $f
      # к ПЕРВОМУ родителю НЕ пуст. git log по пути в этом режиме отбирает
      # и merge, равные первому родителю, но отличные от боковой ветки
      # (int-merge без правки пути): такие merge текст контракта не меняют,
      # а требовали РАЗРЕШИЛ и порождали ручные grandfather-пары. Обычные и
      # корневые коммиты отбираются log по пути ровно правилу «изменил/
      # добавил путь» — фильтр их не трогает.
      otobr_200=""
      while IFS= read -r c; do
        [ -n "$c" ] || continue
        if [ "$(g rev-list --parents -n 1 "$c" | wc -w)" -gt 2 ]; then
          g diff --quiet --no-renames "${c}^1" "$c" -- "$f" 2>/dev/null && continue
        fi
        otobr_200="${otobr_200}${c}"$'\n'
      done <<<"$pred_komity"
      pred_komity="${otobr_200%$'\n'}"
    fi
    razrechen=0
    if [ -n "$pred_komity" ]; then
      razrechen=1
      while IFS= read -r c; do
        [ -n "$c" ] || continue
        razreshil "$c" "$f" || { razrechen=0; break; }
      done <<<"$pred_komity"
    fi

    if [ "$razrechen" -ne 1 ]; then
      bad "$f изменён без новой заморозки: на HEAD блоб $head_blob, в заморозке v$vmax — $tag_blob. Выход: новый вердикт критика v$((vmax + 1)), freeze_contract.sh и строка РАЗРЕШИЛ-ВЛАДЕЛЕЦ: в изменяющем коммите"
    else
      hold="refs/frozen-hold/$dir/$NNN/$vnext"
      hold_blob="$(g rev-parse --verify --quiet "$hold^{commit}:$f" 2>/dev/null || true)"
      if [ -n "$hold_blob" ]; then
        # (в) локально: удержание писателя — точная мера того, что замораживалось.
        if [ "$hold_blob" = "$head_blob" ]; then
          ok "$f — предстоящее v$vnext: accept-вердикт критика на HEAD, разрешение владельца в коммитах текста, блоб равен локальному удержанию $hold; тег v$vnext публикуется после ленда (контракт 130)"
        else
          bad "$f: предстоящее v$vnext не совпадает с локальным удержанием $hold — на HEAD блоб $head_blob, в удержании $hold_blob; текст ушёл от замороженного"
        fi
      else
        # (в) в CI: удержания нет — судим дельту коммитов текста по уставным семьям.
        soglasno=1; chuzhoj=""
        while IFS= read -r c; do
          [ -n "$c" ] || continue
          # Исторический grandfather-коммит этого пути (check_charter.sh, grandfather_pair) — не носитель
          # текста v+1: его дельта по другим контрактам — прошлое, не переписываемое (слово владельца 2026-11-10).
          grandfather_pair "$c" "$f" && continue
          # Поток charter_diff_paths — NUL-записи (контракт 210): имя пути с
          # кавычкой/пробелом/control-байтом читается ОДНОЙ записью и не может
          # ни потеряться, ни совпасть с посторонним путём. Решение, окно и
          # сообщения прежние.
          while IFS= read -r -d '' df; do
            [ -n "$df" ] || continue
            if [ "$df" != "$f" ]; then
              case "$df" in
                contracts/*.md|plans/*.md) soglasno=0; chuzhoj="$df"; break ;;
              esac
            fi
          done < <(charter_diff_paths "$c" "$ROOT")
          [ "$soglasno" -eq 1 ] || break
        done <<<"$pred_komity"
        if [ "$soglasno" -eq 1 ]; then
          ok "$f — предстоящее v$vnext: accept-вердикт критика на HEAD, разрешение владельца в коммитах текста, локальное удержание недостижимо (CI), коммиты текста не трогают других файлов contracts/ и plans/; тег v$vnext публикуется после ленда (контракт 130)"
        else
          bad "$f: предстоящее v$vnext судится только по своему контракту и его вердиктам, но коммит текста меняет ещё и $chuzhoj"
        fi
      fi
    fi
  fi

  # Каждая версия от 1 до vmax обязана иметь разрешающий вердикт. Пропуск версии — тоже отказ:
  # реестр без v2 при существующем v3 означает тег, поставленный мимо писателя.
  #
  # Счётчик отказов по ЭТОМУ файлу нужен, чтобы зелёное было названо: барьер, молча проходящий по
  # замороженному файлу, не даёт доказательств, ЧТО он проверил. Молчаливое зелёное неотличимо от
  # барьера, который файл вовсе не увидел, — а именно это и есть класс пусто-зелёного.
  local_fails_before="$fails"
  k=1
  while [ "$k" -le "$vmax" ]; do
    if ! grep -qxF "refs/tags/frozen/$dir/$NNN/$k" "$TMP/tags"; then
      # Единственное допущение пропуска (слово владельца 2026-11-15 через консультанта): 148 v4 вытеснена
      # v5 до публикации (удержание refs/frozen-hold/contracts/148/4 не предок main; 148/5 опубликован).
      # Допущение — ДАННЫЕ (контракт 228, Ш-3): строка check_contract_frozen/skip-version
      # в registry/owner-overrides.tsv (область contracts/148/4), читает её
      # scripts/lib_owner.sh.
      if owner_override_has check_contract_frozen/skip-version - "$dir/$NNN/$k"; then
        ok "$f: v4 не опубликована — вытеснена v5 (допущение пропуска, слово владельца 2026-11-15)"
        k=$((k + 1))
        continue
      fi
      bad "$f: версия v$k пропущена в реестре при существующей v$vmax — тег поставлен мимо freeze_contract.sh"
      k=$((k + 1))
      continue
    fi
    verdict="verdicts/critic/${dir}-${NNN}-v${k}.md"
    if [ "$PR_ACTIVE" -eq 1 ]; then
      # ТЕЛО ВЕРДИКТА — ИЗ ЗАПИСИ ДЕРЕВА HEAD: доказанное отсутствие записи,
      # непрочитанный блоб и существующее пустое тело — РАЗНЫЕ состояния
      # (arbiter 218, Б-1). Прежний `cat-file … || true` смешивал их, и при
      # непрочитанном блоке подставлялось историческое тело основания.
      pr_verdict "$PR_HEAD" "$verdict"
      body="$PR_VERDICT_BODY"
      head_present="$PR_VERDICT_PRESENT"
    else
      body="$(g cat-file -p "HEAD:$verdict" 2>/dev/null || true)"
      head_present=1
    fi
    if [ "$PR_ACTIVE" -eq 1 ] && [ -z "$body" ]; then
      # ИСТОРИЧЕСКОЕ ТЕЛО ОСНОВАНИЯ — только при доказанном отсутствии записи в
      # дереве HEAD: успешно прочитанное дерево без записи. Существующая запись —
      # уже свидетельство: пустое её тело означает неразрешающий вердикт, а не
      # отсутствие записи, и историческое тело её не заменяет. Основание берётся,
      # только когда оно принадлежит окну PR (инвариант 4); вердикт, найденный на
      # HEAD, историческим не заменяется.
      if [ "$head_present" -eq 1 ] && [ -z "$body" ]; then
        # Запись на HEAD есть, но тело не разрешает: тело остаётся пустым, и
        # прежний отказ «заморозка без вердикта критика» скажет об этом сам.
        body=""
      else
        anchor="$(g rev-parse --verify "refs/tags/frozen/$dir/$NNN/$k^{commit}")" || pr_refuse TAG_UNREADABLE
        case $'\n'"$PR_COMMITS"$'\n' in *$'\n'"$anchor"$'\n'*)
          pr_verdict "$anchor" "$verdict"
          body="$PR_VERDICT_BODY"
          ;;
        esac
      fi
    fi
    if [ -z "$body" ]; then
      bad "$f: заморозка v$k без вердикта критика — на HEAD нет $verdict"
    else
      first="$(printf '%s\n' "$body" | sed -n 1p | tr -d '\r')"
      first="${first#"${first%%[![:space:]]*}"}"
      first="${first%"${first##*[![:space:]]}"}"
      if [ "$first" != accept ]; then
        bad "$f: заморозка v$k лежит поверх вердикта, который её не разрешил: первая строка «$first» в $verdict"
      fi
    fi
    k=$((k + 1))
  done
  if [ "$fails" -eq "$local_fails_before" ] && [ "$head_blob" = "$tag_blob" ]; then
    ok "$f — заморожен v$vmax, блоб совпадает побайтово, вердикты v1..v$vmax разрешают"
  fi
done < "$TMP/files"

printf '\nпланов и контрактов на HEAD: %d · черновиков: %d · заморожено: %d · реестр: %s\n' \
  "$checked" "$drafts" "$frozen" "$state" >&2

[ "$fails" -eq 0 ] || exit 1
