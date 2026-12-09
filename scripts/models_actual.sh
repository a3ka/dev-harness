#!/usr/bin/env bash
# Фактическая модель сессии и её делегирование — ПО ТРЕЙСУ, а не по конфигу.
#
# Заведено по измеренному расхождению: конфиг объявлял одну модель, а интерактивная сессия
# поднялась на другой — TUI восстановил ранее выбранную поверх конфига, и `modelRoleStorage`
# у omp `global`, то есть выбор живёт в доме, а не в проекте. Непрогонные запуски конфигу при
# этом подчинялись, поэтому расхождение было НЕВИДИМЫМ.
#
# Второе, что печатается здесь, — ДЕЛЕГИРОВАНИЕ. Сессия ведётся ролью `architect` на дорогой
# модели, и экономия держится ровно на том, отдаёт ли она пункты исполнителю или делает сама.
# «Отдаёт» — счётное утверждение, значит его надо считать, а не чувствовать. Субагентские
# сессии лежат в подкаталоге по имени родителя, поэтому счёт возможен.
#
#   bash scripts/models_actual.sh            последняя сессия
#   bash scripts/models_actual.sh --all      все сессии зоны, от новых к старым
#   bash scripts/models_actual.sh --tsv      TSV-адаптер трассы: `роль TAB модель
#                                            TAB allowed|denied` из того же
#                                            трейс-источника (JSONL сессий).
#                                            Человекочитаемый вывод без флага
#                                            идентичен прежнему (Решение 9
#                                            контракта 095, 028-дельта).
#   bash scripts/models_actual.sh --tsv --bind
#                                            проекция-надмножество (контракт
#                                            104, Решение 2): к каждой строке
#                                            --tsv байт-в-байт добавлены
#                                            `TAB <session-id> TAB <object-sha|->`;
#                                            session-id — basename JSONL без
#                                            .jsonl; object-sha — первая строка
#                                            `^OBJECT=[0-9a-f]{40}$` текста
#                                            задания сессии, иначе `-`.
#                                            Потребитель — оркестратор
#                                            (трасса --sud для judge_gate) и
#                                            check_sud_model --verdict; трасса
#                                            095 НЕ расширяется на месте
#                                            (make_task читает ровно 3 поля).
#                                            Дополнение 215: `model_change`,
#                                            подтверждённый квитком расширения
#                                            (customType=fallback-route-215,
#                                            причина CONTENT_FALLBACK_SWITCH),
#                                            печатается как denied: заявленная
#                                            модель отвергнута, взята запасная.
#                                            Основание — буквальное совпадение
#                                            id смены и её target с парной
#                                            квитанцией; нет квитка, чужой
#                                            id/target или другая причина —
#                                            обычный native статус остаётся
#                                            обычным.
#   bash scripts/models_actual.sh --session <id>
#                                            ОДНА сессия (контракт 174): входные
#                                            JSONL ограничиваются ДО разбора
#                                            событий, проверки `--bind` и
#                                            отчёта файлами, basename которых
#                                            без .jsonl буквально равен <id>
#                                            (тот же примитив, что у `--bind`;
#                                            вложенная сессия под каталогом
#                                            родителя — тем же basename).
#                                            Ни glob, ни regex, ни подстроки:
#                                            сравнение буквальное. ID вне
#                                            алфавита [A-Za-z0-9._-] — отказ
#                                            rc 2; сессии с таким basename в
#                                            зоне нет — тоже rc 2 (тихого
#                                            перехода к последней сессии нет).
#
# Коды возврата: 0 — модель совпала с заявленной, 1 — разошлась, 2 — нечем проверить.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
# Потребитель следует разрешённому корню (контракт 028, инвариант 7):
# HARNESS_SESSION_HOME (унаследован от сессии) — первый приоритет; иначе —
# побайтовая формула с тем же `hash8-канон-корня` (внешняя оболочка, та же
# грамматика, что в workshop: единая формула, единая ручка).
if [ -n "${HARNESS_SESSION_HOME:-}" ]; then
  ZONE="$HARNESS_SESSION_HOME"
else
  _028_ROOT_TAIL=""
  _028_ROOT="$HERE"
  while [ ! -d "$_028_ROOT" ] && [ "$_028_ROOT" != "/" ]; do
    _028_ROOT_TAIL="/${_028_ROOT##*/}$_028_ROOT_TAIL"
    _028_ROOT="${_028_ROOT%/*}"
  done
  if [ -d "$_028_ROOT" ]; then
    _028_CANON="$(cd "$_028_ROOT" && pwd -P)$_028_ROOT_TAIL"
  else
    _028_CANON="$(cd "$HERE" && pwd -P)"
  fi
  _028_HASH8="$(printf '%s' "$_028_CANON" | sha256sum | cut -c1-8)"
  ZONE="${HARNESS_SCRATCH:-${XDG_STATE_HOME:-$HOME/.local/state}/dev-harness-sessions/$_028_HASH8}/zones/dev"
fi

ALL=0
TSV=0
BIND=0
SESSION_ID=""
while [ "$#" -gt 0 ]; do
  case "$1" in
    --all)  ALL=1 ;;
    --tsv)  TSV=1 ;;
    --bind) TSV=1; BIND=1 ;;
    --session) [ "$#" -ge 2 ] && [ -n "$2" ] || { printf 'NOT_IMPLEMENTED: --session требует ID\n' >&2; exit 2; }
               SESSION_ID="$2"; shift ;;
    "")     ;;
    *)      printf 'NOT_IMPLEMENTED: неизвестный флаг: %s\n' "$1" >&2; exit 2 ;;
  esac
  shift
done

# ID выбранной сессии — непустая самостоятельная строка в алфавите
# [A-Za-z0-9._-] (тот же, что у `--bind` в 104): вне алфавита — именованный
# отказ rc 2 ДО всякого отбора, иначе «не найдена» замала бы неверный вход.
if [ -n "$SESSION_ID" ]; then
  case "$SESSION_ID" in
    *[!A-Za-z0-9._-]*) printf 'NOT_IMPLEMENTED: session-id вне алфавита [A-Za-z0-9._-]: %s\n' "$SESSION_ID" >&2; exit 2 ;;
  esac
fi

# Отбор по basename (без .jsonl) — тот же примитив, что у `--bind`: вложенная
# сессия под каталогом родителя узнаётся по basename своего файла. Сравнение
# буквальное: ни glob, ни regex, ни подстроки. Порядок совпавших файлов —
# прежний (mtime от новых к старым).
_select_session_traces() {
  local f _basename
  for f in "$@"; do
    # basename без .jsonl — байтосохраняющими примитивами (арбитраж 245):
    # command substitution срезала бы конечные LF идентичности, а имя ровно
    # из `.jsonl` суффиксом не режется — прежнее правило basename. Выход
    # NUL-разделён: путь не делится по байту, допустимому внутри него.
    _basename="${f##*/}"; [ "$_basename" = .jsonl ] || _basename="${_basename%.jsonl}"
    if [ "$_basename" = "$SESSION_ID" ]; then
      printf '%s\0' "$f"
    fi
  done
}

# `--tsv` — адаптер трассы для make_task.sh: печатает строки
# `роль TAB модель TAB allowed|denied` из ТОГО ЖЕ источника (JSONL сессий
# в ZONE), что и человекочитаемый режим. Семантика 028 не меняется:
# `resolvedModelIsFallback=false` → заявленная модель РАЗРЕШЕНА (allowed),
# `true` → ЗАЯВЛЕННАЯ отвергнута и взята запасная (denied). Выход — на
# stdout; rc 0 если есть хоть одна строка, иначе 2. Не требует
# SESSION_ROLE/declared сверки (другая роль — другая задача).
if [ "$TSV" = "1" ]; then
  TAB="$(printf '\t')"
  mapfile -d '' -t _tsv_traces < <(find "$ZONE" -name '*.jsonl' -printf '%T@ %p\0' 2>/dev/null | LC_ALL=C sort -z -rn | cut -z -d' ' -f2-)
  if [ -n "$SESSION_ID" ]; then
    mapfile -d '' -t _selected < <(_select_session_traces "${_tsv_traces[@]}")
    _tsv_traces=("${_selected[@]}")
    [ "${#_tsv_traces[@]}" -gt 0 ] || { printf 'NOT_IMPLEMENTED: сессия не найдена: %s\n' "$SESSION_ID" >&2; exit 2; }
  fi
  [ "${#_tsv_traces[@]}" -gt 0 ] || { printf 'NOT_IMPLEMENTED: трейсов в зоне нет\n' >&2; exit 2; }
  if [ "$BIND" = "1" ]; then
    command -v jq >/dev/null 2>&1 || { printf 'NOT_IMPLEMENTED: нет jq — текст задания сессии нечем разобрать\n' >&2; exit 2; }
  fi
  _tsv_found=0
  for f in "${_tsv_traces[@]}"; do
    # Роль — наиболее частое значение `"agent":"..."` в файле (агент,
    # ведший сессию). Пустая роль — пустое поле в TSV (cons make_task
    # тогда отказывает «нет свидетельства модели» — это не наш отказ).
    _role="$(grep -ohE '"agent"[[:space:]]*:[[:space:]]*"[a-z][a-z0-9-]*"' "$f" 2>/dev/null \
             | sed 's/.*"\([a-z][a-z0-9-]*\)"$/\1/' | LC_ALL=C sort | LC_ALL=C uniq -c \
             | LC_ALL=C sort -rn | head -1 | awk '{print $2}' || true)"
    # Ведущая сессия лаунчера (workshop: SESSION_ROLE=orchestrator) — файл с заголовком
    # `"type":"session"` БЕЗ `parentSession`; в ней `"agent"` встречается только в вызовах
    # task (кого она спавнит), и «самая частая роль» давала architect. Субагентские сессии
    # несут `parentSession`; файлы без заголовка session (прежний формат, фикстуры) — как прежде.
    _hdr="$(grep -m1 -F '"type":"session"' "$f" 2>/dev/null || true)"
    if [ -n "$_hdr" ] && ! printf '%s' "$_hdr" | grep -qF '"parentSession"'; then _role="orchestrator"; fi
    # Каждое событие `model_change` — отдельная строка TSV. Регекс
    # однострочный: эти события короткие и не содержат переводов строк.
    # omp 18.18.8 добавил в событие вложенный объект `"runtime":{"version":"…"}` — `[^{]*` на нём
    # обрывался, и ни одно событие новых сессий не находилось («model_change событий в зоне нет»).
    # Вложенный runtime вырезается ДО того же регекса; события прежнего формата не меняются.
    _events="$(sed -E 's/"runtime":\{[^{}]*\},?//g' "$f" 2>/dev/null | grep -ohE '"type":"model_change"[^{]*"model":"[^"]+"[^{]*"resolvedModelIsFallback":[a-z]+' || true)"
    # `--bind` (контракт 104, Решение 2): привязка сессии и объекта суда.
    # session-id — basename JSONL без .jsonl (тот же примитив, что норма 037);
    # алфавит [A-Za-z0-9._-] — TAB в значении невозможен по построению. Контракт
    # 245 (И1): чужой basename вне алфавита в МАССОВОЙ трассе не роняет остальные —
    # он пропускается со строкой stderr `ПРЕДУПРЕЖДЕНИЕ: SESSION_ID_SKIPPED <basename>`;
    # остальные строки TSV прежние. Не осталось ни одной строки — rc 2 (ниже).
    # Явный `--session` вне алфавита отказан выше (rc 2) и сюда не доходит.
    # object-sha — первая строка `^OBJECT=[0-9a-f]{40}$` текста ЗАДАНИЯ сессии
    # (сообщения роли user; jq -r разворачивает \n — якоря ^…$ работают
    # построчно), иначе `-`.
    if [ "$BIND" = "1" ]; then
      # Тот же байтосохраняющий basename: конечные LF доходят до проверки
      # алфавита и дают SESSION_ID_SKIPPED, а не молчаливую легализацию.
      _session="${f##*/}"; [ "$_session" = .jsonl ] || _session="${_session%.jsonl}"
      case "$_session" in ''|*[!A-Za-z0-9._-]*)
        printf 'ПРЕДУПРЕЖДЕНИЕ: SESSION_ID_SKIPPED %s\n' "$_session" >&2; continue ;;
      esac
      _object="$(jq -r 'select(.type == "message" and .message.role == "user") | .message.content[]?.text' "$f" 2>/dev/null \
                 | grep -m1 -E '^OBJECT=[0-9a-f]{40}$' | sed 's/^OBJECT=//' || true)"
      _object="${_object:--}"
      _tsv_tail="$TAB$_session$TAB$_object"
    else
      _tsv_tail=""
    fi
    if [ -z "$_events" ]; then continue; fi
    # Квитки 215 (контракт 215): подтверждение смены модели расширением
    # fallback-route (customType=fallback-route-215, причина
    # CONTENT_FALLBACK_SWITCH) — единственное основание пометить ЭТОТ
    # model_change как denied. Пара — буквальное совпадение id смены и её
    # target; нет квитка, чужой id/target или другая причина — обычный native
    # статус остаётся обычным (прежний native true остаётся denied).
    _receipts="$(grep -E '"type"[[:space:]]*:[[:space:]]*"custom"' "$f" 2>/dev/null \
                 | grep -E '"customType"[[:space:]]*:[[:space:]]*"fallback-route-215"' \
                 | grep -E '"reason"[[:space:]]*:[[:space:]]*"CONTENT_FALLBACK_SWITCH"' || true)"
    _pairs=""
    while IFS= read -r _receipt; do
      [ -z "$_receipt" ] && continue
      _rid="$(printf '%s' "$_receipt" | sed -n 's/.*"modelChangeId"[[:space:]]*:[[:space:]]*"\([^"]*\)".*/\1/p')"
      [ -n "$_rid" ] || continue
      _rtarget="$(printf '%s' "$_receipt" | sed -n 's/.*"target"[[:space:]]*:[[:space:]]*"\([^"]*\)".*/\1/p')"
      _pairs="${_pairs}${_rid}${TAB}${_rtarget}"$'\n'
    done <<<"$_receipts"
    while IFS= read -r ev; do
      [ -z "$ev" ] && continue
      _m="$(printf '%s' "$ev" | sed -n 's/.*"model":"\([^"]*\)".*/\1/p')"
      _fb="$(printf '%s' "$ev" | sed -n 's/.*"resolvedModelIsFallback":\([a-z][a-z]*\).*/\1/p')"
      case "$_fb" in
        false) _perm="allowed" ;;
        true)  _perm="denied"  ;;
        *)     _perm="$_fb"    ;;
      esac
      # 215: смена, подтверждённая квитком расширения (id смены И её target
      # совпадают буквально), — заявленная модель отвергнута, взята запасная.
      if [ "$_perm" != "denied" ] && [ -n "$_pairs" ]; then
        _id="$(printf '%s' "$ev" | sed -n 's/.*"id"[[:space:]]*:[[:space:]]*"\([^"]*\)".*/\1/p')"
        if [ -n "$_id" ]; then
          while IFS="$TAB" read -r _pid _ptarget; do
            [ -z "$_pid" ] && continue
            if [ "$_pid" = "$_id" ] && [ "$_ptarget" = "$_m" ]; then _perm="denied"; break; fi
          done <<<"$_pairs"
        fi
      fi
      printf '%s%s%s%s%s%s\n' "${_role:-}" "$TAB" "$_m" "$TAB" "$_perm" "$_tsv_tail"
      _tsv_found=$((_tsv_found + 1))
    done <<<"$_events"
  done
  [ "$_tsv_found" -gt 0 ] || { printf 'NOT_IMPLEMENTED: model_change событий в зоне нет\n' >&2; exit 2; }
  exit 0
fi

# Заявлено — модель РОЛИ СЕССИИ, а не `default`: сессию ведёт роль, и сверять надо с её моделью.
SESSION_ROLE="architect"
mr="$(grep -oE '^model: \["@[a-z]+"\]' "$HERE/.omp/agents/$SESSION_ROLE.md" 2>/dev/null | sed 's/.*@//;s/"\]//' || true)"
[ -n "$mr" ] || { printf 'NOT_IMPLEMENTED: у роли %s не объявлена роль модели\n' "$SESSION_ROLE" >&2; exit 2; }
declared="$(grep -oE "^\s+${mr}:\s*\"[^\"]+\"" "$HERE/.omp/config.yml" | sed 's/.*"\(.*\)"/\1/')"
[ -n "$declared" ] || { printf 'NOT_IMPLEMENTED: роль модели @%s не объявлена в .omp/config.yml\n' "$mr" >&2; exit 2; }

mapfile -d '' -t traces < <(find "$ZONE" -name '*.jsonl' -printf '%T@ %p\0' 2>/dev/null | LC_ALL=C sort -z -rn | cut -z -d' ' -f2-)
if [ -n "$SESSION_ID" ]; then
  mapfile -d '' -t _selected < <(_select_session_traces "${traces[@]}")
  traces=("${_selected[@]}")
  [ "${#traces[@]}" -gt 0 ] || { printf 'NOT_IMPLEMENTED: сессия не найдена: %s\n' "$SESSION_ID" >&2; exit 2; }
fi
[ "${#traces[@]}" -gt 0 ] || { printf 'NOT_IMPLEMENTED: трейсов в зоне нет — сессий ещё не было\n' >&2; exit 2; }

printf 'роль сессии %s, заявлена модель %s\n\n' "$SESSION_ROLE" "$declared"

bad=0; shown=0
for f in "${traces[@]}"; do
  # Полная форма `провайдер/модель`: короткая встречается в теле ответов и свидетельством о
  # том, чем работала сессия, не является.
  actual="$(grep -ohE '"model":"[a-z-]+/[^"]+"' "$f" 2>/dev/null | sed 's/.*:"\(.*\)"/\1/' | sort -u | tr '\n' ' ' | sed 's/ $//')"
  when="$(date -r "$f" '+%d.%m %H:%M' 2>/dev/null || echo '?')"

  kids_dir="${f%.jsonl}"
  kids=0; roles=''
  if [ -d "$kids_dir" ]; then
    # Счёт файлов, а не строк путей: NUL-разделённый вывод find не режет
    # имена с LF (остаток отображения из решения арбитра закрыт дёшево).
    kids="$(find "$kids_dir" -name '*.jsonl' -print0 2>/dev/null | tr -cd '\0' | wc -c)"
    roles="$(grep -rhoE '"agent"[[:space:]]*:[[:space:]]*"[a-z-]+"' "$kids_dir" 2>/dev/null \
             | sed 's/.*"\([a-z-]*\)"$/\1/' | sort -u | tr '\n' ',' | sed 's/,$//')"
  fi
  deleg="делегировано $kids"
  [ -n "$roles" ] && deleg="$deleg ($roles)"

  # ГЕЙТ — только ПОСЛЕДНЯЯ сессия. Прошлые могли идти на другой модели законно: роль сессии
  # или её модель менялись, и это записано в git. История — контекст, а не нарушение; гейт,
  # краснеющий на прошлом, которое уже нельзя исправить, отучает себе верить.
  mark='  '
  if [ -z "$actual" ]; then mark='? '
  elif [ "$actual" = "$declared" ]; then mark='ok'
  else
    mark='!!'
    [ "$shown" -eq 0 ] && bad=$((bad + 1))
  fi
  printf '  %s  %s  %-30s %s\n' "$when" "$mark" "${actual:-модель не названа}" "$deleg"
  shown=$((shown + 1))
  [ "$ALL" -eq 1 ] || break
done

printf '\nсессий показано: %d · гейт по ПОСЛЕДНЕЙ: %s\n' "$shown" "$([ "$bad" -eq 0 ] && echo 'совпала с заявленной' || echo 'РАСХОЖДЕНИЕ')"
[ "$ALL" -eq 1 ] && printf 'знаки: ok совпало · !! разошлось (для прошлых сессий это норма, если модель меняли) · ? не названа\n'
[ "$bad" -eq 0 ] || exit 1
