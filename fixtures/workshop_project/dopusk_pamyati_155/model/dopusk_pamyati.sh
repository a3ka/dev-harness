#!/usr/bin/env bash
# ДОПУСК ПАМЯТИ (контракт 155 «dopusk-pamyati-zamok») — ЭТАЛОН двери допуска
# по бюджету памяти на границе спавна. Реализация харнесса (scripts/
# dopusk_pamyati.sh) несёт ту же семантику; батарея fixtures/workshop_project/
# dopusk_pamyati_155/ судит ЭТУ модель, стабы — её мутации по маркерам [An].
#
# МЕСТО В ЦЕПОЧКЕ СПАВНА: расширение .omp/extensions/spawn-guard.ts после
# алфавита ролей (104) и ДО замка предмета (140) вызывает эту дверь. Порядок
# осознан: замок занимает состояние предмета при успехе — отказ допуска не
# должен оставлять занятый замок (ложный держатель), а ожидание очереди не
# должно держать предметный мьютекс (гонка судов).
#
# ВЫЗОВ (грамматика argv замкнута, ровно одна форма):
#   dopusk_pamyati.sh --sudit --sostojanie D --cgroup C [--timeout S] <event.json>
#     --sostojanie D — корень состояния (очередь D/dopusk/ochered/);
#     --cgroup C     — каталог cgroup v2 с файлами memory.current/memory.max
#                      (расширение выводит его из СВОЕГО /proc/self/cgroup —
#                      kernel-факт, не env; CI-батарея подаёт двойник);
#     --timeout S    — ожидание очереди, секунды (умолчание OCHERED_TIMEOUT_SEC;
#                      расширение вызывает без флага; тесты подают короткий);
#     event.json     — событие двери {tasks:[{agent,name,task}], pid:…}.
#
# ЗАМКНУТЫЕ АЛФАВИТЫ (норма 041): роли — WORKERS/JUDGES (те же, что у замка
# 140); значения счётчиков — целые байты ≥0 либо литерал max; записи очереди —
# имя %010d-<pid>-<rand>, содержимое: заявка(байты), deadline(epoch), pid;
# сравнения только литеральные/числовые, значения события в regex не попадают.
#
# ПОВЕДЕНИЕ:
#   gated items нет (роли вне WORKERS/JUDGES) → PROPUST rc 0, без очереди;
#   счётчик нечитаем/не число → rc 2 NOT_IMPLEMENTED (fail-closed);
#   memory.max = max (нет потолка) → DOPUSK: BEZ_POTOLKA rc 0 (бюджета нет —
#     допуск не считается; последняя страховка — OOMPolicy=continue в orch-loop);
#   остаток ≥ заявки И (очередь пуста ИЛИ остаток ≥ заявки ГОЛОВЫ) →
#     DOPUSK: PUSCHEM rc 0, без записи в очереди;
#   иначе — встать в очередь FIFO и ждать освобождения до --timeout:
#     освободилось → DOPUSK: PUSCHEM rc 0 (запись удалена);
#     таймаут → ОТКАЗ: OCHERED_TAJMAUT rc 1 (запись удалена).
#   Заявка = ZAJAVKA_BAJT × число gated items (batch ест память каждый).
#   Голова очереди = живая запись с наименьшим seq; записи с прошедшим
#   deadline собираются любым прохожим (истёкшая очередь не голодает).
set -uo pipefail

unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE GIT_OBJECT_DIRECTORY \
      GIT_ALTERNATE_OBJECT_DIRECTORIES GIT_TEMPLATE_DIR GIT_CEILING_DIRECTORIES
export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null

# ── константы (канон; пин — source.json батареи 155) ─────────────────────────
WORKERS='architect implementer implementer-glm implementer-vision'
JUDGES='critic critic-sol adversary reviewer'
ZAJAVKA_BAJT=4294967296        # 4 GiB на gated item
OCHERED_TIMEOUT_SEC=300
OCHERED_POLL_SEC=5

usage() { printf 'использование: dopusk_pamyati.sh --sudit --sostojanie D --cgroup C [--timeout S] <event.json>\n' >&2; exit 1; }
otp()  { printf 'ОТКАЗ: %s: %s\n' "$1" "$2" >&2; exit 1; }
skip() { printf 'NOT_IMPLEMENTED: %s\n' "$1" >&2; exit 2; }

command -v jq    >/dev/null 2>&1 || skip 'нет jq'
command -v flock >/dev/null 2>&1 || skip 'нет flock'

MODE=''; SOST=''; CGRP=''; TIMEOUT=''; EVENT=''
while [ "$#" -gt 0 ]; do
  case "$1" in
    --sudit)     MODE='--sudit'; shift ;;
    --sostojanie) SOST="${2:?--sostojanie}"; shift 2 ;;
    --cgroup)    CGRP="${2:?--cgroup}"; shift 2 ;;
    --timeout)   TIMEOUT="${2:?--timeout}"; shift 2 ;;
    -*) usage ;;
    *)  [ -z "$EVENT" ] || usage; EVENT="$1"; shift ;;
  esac
done
[ "$MODE" = '--sudit' ] || usage
[ -n "$SOST" ] && [ -n "$CGRP" ] || usage
[ -n "$EVENT" ] && [ -f "$EVENT" ] || skip "события нет: $EVENT"
[ -d "$SOST" ] || skip "состояния нет: $SOST"
[ -d "$CGRP" ] || skip "cgroup нет: $CGRP"
case "$TIMEOUT" in
  ''|*[!0-9]*|0) TIMEOUT="$OCHERED_TIMEOUT_SEC" ;;
esac

# ── событие: число gated items (замкнутый алфавит ролей — [A7]) ─────────────
if ! N="$(jq -r '(.tasks // [.]) | length' "$EVENT" 2>/dev/null)"; then
  otp BITYJ_VHOD 'событие не разбирается (tasks/flat)'
fi
case "$N" in ''|*[!0-9]*) otp BITYJ_VHOD 'длина items не число' ;; esac
[ "$N" -gt 0 ] || otp BITYJ_VHOD 'items пуст'
GATED=0
i=0
while [ "$i" -lt "$N" ]; do
  agent="$(jq -r "(.tasks // [.])[$i].agent // \"\"" "$EVENT" 2>/dev/null)" \
    || otp BITYJ_VHOD "item $i: agent не читается"
  v_gated=0
  for r in $WORKERS $JUDGES; do [ "$r" = "$agent" ] && v_gated=1; done
  [ "$v_gated" -eq 1 ] && GATED=$((GATED + 1))
  i=$((i + 1))
done
if [ "$GATED" -eq 0 ]; then
  printf 'PROPUST: gated items нет\n'
  exit 0
fi
# [A3 zajavka] пакет: каждый gated item ест заявку.
ZAJAVKA=$(( ZAJAVKA_BAJT * GATED ))

# ── счётчики cgroup v2 (единственный источник бюджета) ───────────────────────
chitat() {  # <файл> → число|'max'; rc 1 — нечитаемо/не число
  local v
  v="$(cat "$1" 2>/dev/null)" || return 1
  v="${v%"${v##*[![:space:]]}"}"
  case "$v" in
    max) printf 'max'; return 0 ;;
    ''|*[!0-9]*) return 1 ;;
    *) printf '%s' "$v"; return 0 ;;
  esac
}

ostatok_bajt() {  # → число ≥0|'max'; rc 1 — счётчик недоступен
  local cur maks
  # [A1 schetchiki] остаток считается ИЗ текущего потребления, не из потолка.
  cur="$(chitat "$CGRP/memory.current")" || return 1
  maks="$(chitat "$CGRP/memory.max")" || return 1
  if [ "$maks" = 'max' ]; then printf 'max'; return 0; fi
  if [ "$cur" -gt "$maks" ]; then printf '0'; else printf '%s' "$(( maks - cur ))"; fi
}

# ── очередь FIFO (состояние — территория двери; истёкшие собираются) ────────
LOCK="$SOST/dopusk/ochered.lock"
OCH="$SOST/dopusk/ochered"
mkdir -p "$OCH" 2>/dev/null || skip "очередь не создать: $OCH"

kritic() { ( flock 9; "$@" ) 9>>"$LOCK"; }

# [A4 golova]/[A5 istekshie]: решение под мьютексом очереди; stdout PUSK|ZHDI.
reshenie() {  # <заявка>
  local f name zajavka_f dl golova='' cb now
  now="$(date +%s)"
  for f in "$OCH"/*; do
    [ -f "$f" ] || continue
    zajavka_f="$(sed -n '1p' "$f" 2>/dev/null)"; dl="$(sed -n '2p' "$f" 2>/dev/null)"
    case "${zajavka_f}${dl}" in ''|*[!0-9]*) rm -f -- "$f"; continue ;; esac
    # [A5 istekshie] истёкшая запись собирается любым прохожим.
    if [ "$dl" -lt "$now" ]; then rm -f -- "$f"; continue; fi
    if [ -z "$golova" ]; then golova="$zajavka_f"; fi
  done
  cb="$(ostatok_bajt)" || return 1
  # [A2 bez-potolka] конечного бюджета нет — допуск не считается (не отказ).
  if [ "$cb" = 'max' ]; then printf 'BEZ_POTOLKA'; return 0; fi
  if [ "$cb" -ge "$1" ] && { [ -z "$golova" ] || [ "$cb" -ge "$golova" ]; }; then
    printf 'PUSK'
  else
    printf 'ZHDI'
  fi
}

vstat_v_ochered() {  # → путь своей записи (seq = max+1 под мьютексом)
  local f name s maxseq=0 seq
  for f in "$OCH"/*; do
    [ -f "$f" ] || continue
    name="${f##*/}"; s="${name%%-*}"
    case "$s" in ''|*[!0-9]*) continue ;; esac
    [ "$s" -gt "$maxseq" ] && maxseq="$s"
  done
  seq=$(( maxseq + 1 ))
  f="$OCH/$(printf '%010d' "$seq")-$$-$RANDOM"
  printf '%s\n%s\n%s\n' "$ZAJAVKA" "$(( $(date +%s) + TIMEOUT ))" "$$" > "$f" || return 1
  printf '%s' "$f"
}

ubrat_zapis() { rm -f -- "$1"; return 0; }

# ── быстрый путь ─────────────────────────────────────────────────────────────
RESH=''
RESH="$(kritic reshenie "$ZAJAVKA")" || skip 'счётчики памяти недоступны'
if [ "$RESH" = 'PUSK' ]; then
  printf 'DOPUSK: PUSCHEM gated=%s zajavka=%s\n' "$GATED" "$ZAJAVKA"
  exit 0
fi
if [ "$RESH" = 'BEZ_POTOLKA' ]; then
  printf 'DOPUSK: BEZ_POTOLKA (бюджет памяти не ограничен — допуск не считается)\n'
  exit 0
fi

# ── ожидание очереди ─────────────────────────────────────────────────────────
ZAPIS=''
ZAPIS="$(kritic vstat_v_ochered)" || skip 'запись очереди не создать'
deadline=$(( $(date +%s) + TIMEOUT ))
while :; do
  now="$(date +%s)"
  [ "$now" -lt "$deadline" ] || break
  sp=$(( deadline - now ))
  [ "$sp" -gt "$OCHERED_POLL_SEC" ] && sp="$OCHERED_POLL_SEC"
  sleep "$sp"
  RESH=''
  RESH="$(kritic reshenie "$ZAJAVKA")" || { kritic ubrat_zapis "$ZAPIS"; skip 'счётчики памяти недоступны'; }
  if [ "$RESH" = 'PUSK' ]; then
    printf 'DOPUSK: PUSCHEM gated=%s zajavka=%s (ochered)\n' "$GATED" "$ZAJAVKA"
    exit 0
  fi
  if [ "$RESH" = 'BEZ_POTOLKA' ]; then
    kritic ubrat_zapis "$ZAPIS"
    printf 'DOPUSK: BEZ_POTOLKA (бюджет памяти не ограничен — допуск не считается)\n'
    exit 0
  fi
done
# [A6 tajmaut] отказ именованный, своя запись убрана.
kritic ubrat_zapis "$ZAPIS"
otp OCHERED_TAJMAUT "остаток бюджета ниже заявки ${ZAJAVKA} байт дольше ${TIMEOUT} с (очередь FIFO, голова впереди)"
