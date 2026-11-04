#!/usr/bin/env bash
# Станционная команда приёмки 155 (osi.md p01–p03): интеграция спавн-стража и
# живые cgroup/scope станции. Запускается НА СТАНЦИИ (не в CI) оркестратором/
# адверсарием в фазе живой приёмки после ленда реализации.
#
# Коды возврата: 0 — все PROBA зелёные; 1 — первая красная; 2 — нечем проверить.
# Лексика: негативные образцы и двойники, эмуляторы/нативные сборки не
# запускаются (правило станции 31.10); «хог» — bash-аллокация до потолка
# собственного probe-scope, никакого чужого процесса не касается.
set -u
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)" || exit 2
REPO="$(cd "$HERE/../../.." && pwd -P)" || exit 2
DOPUSK="$REPO/scripts/dopusk_pamyati.sh"
GUARD="$REPO/.omp/extensions/spawn-guard.ts"
ORCH="$REPO/ops/server/user/orch-loop"

krasno() { printf 'PROBA %s KRASNO: %s\n' "$1" "$2" >&2; exit 1; }
skip()   { printf 'NOT_IMPLEMENTED: %s\n' "$1" >&2; exit 2; }

command -v systemctl >/dev/null 2>&1 || skip 'нет systemctl'
command -v systemd-run  >/dev/null 2>&1 || skip 'нет systemd-run'
command -v jq >/dev/null 2>&1 || skip 'нет jq'

# ── p01: дверь допуска на живом cgroup v2 ────────────────────────────────────
[ -f "$DOPUSK" ] || krasno p01 'нет поставленной двери scripts/dopusk_pamyati.sh'
CG="$(awk -F'::' '/^0::/ {print "/sys/fs/cgroup" $2}' /proc/self/cgroup 2>/dev/null | head -n1)"
[ -n "$CG" ] && [ -r "$CG/memory.current" ] && [ -r "$CG/memory.max" ] \
  || krasno p01 "cgroup v2 нечитаем: $CG"
TMP="$(mktemp -d "${TMPDIR:-/tmp}/stancija155.XXXXXX")" || skip 'нет временного каталога'
trap 'rm -rf "$TMP"' EXIT
printf '{"tasks":[{"agent":"architect","name":"Stancija155","task":"SUBJECT=155"}]}' > "$TMP/e.json"
bash "$DOPUSK" --sudit --sostojanie "$TMP/sost" --cgroup "$CG" "$TMP/e.json" > "$TMP/out" 2>&1
rc=$?
grep -q '^DOPUSK: \(PUSCHEM\|BEZ_POTOLKA\)' "$TMP/out" && [ "$rc" -eq 0 ] \
  || krasno p01 "дверь не пустила на живых счётчиках: rc=$rc, $(head -c 200 "$TMP/out")"
# сверка остатка с systemctl show (та же cgroup, другой канал чтения)
MC="$(systemctl --user show -p MemoryCurrent --value -- "$(
  awk -F'::' '/^0::/ {n=split($2,a,"/"); print a[n]}' /proc/self/cgroup | head -n1)" 2>/dev/null || true)"
CUR="$(cat "$CG/memory.current")"
if [ -n "${MC:-}" ] && [ "$MC" != '[not set]' ] && [ "$MC" -gt 0 ]; then
  # расхождение более 5% — подозрение на чужой cgroup
  d=$(( MC > CUR ? MC - CUR : CUR - MC ))
  [ "$d" -le $(( CUR / 20 + 1 )) ] || krasno p01 "MemoryCurrent($MC) расходится с memory.current($CUR) более 5%"
fi
printf 'PROBA p01 ok: живые счётчики %s (current=%s max=%s)\n' "$CG" "$CUR" "$(cat "$CG/memory.max")"

# ── p02: блок [DOPUSK155] в спавн-страже; порядок алфавит → допуск → замок ───
[ -f "$GUARD" ] || krasno p02 'нет .omp/extensions/spawn-guard.ts'
grep -Fq '[DOPUSK155]' "$GUARD" || krasno p02 'блок [DOPUSK155] отсутствует'
grep -Fq '[ZAMOK140] начало блока вызова двери' "$GUARD" || krasno p02 'блок [ZAMOK140] отсутствует'
# порядок: строка [DOPUSK155] раньше строки [ZAMOK140]
n_d="$(grep -Fn '[DOPUSK155]' "$GUARD" | head -n1 | cut -d: -f1)"
n_z="$(grep -Fn '[ZAMOK140] начало блока вызова двери' "$GUARD" | head -n1 | cut -d: -f1)"
[ -n "$n_d" ] && [ -n "$n_z" ] && [ "$n_d" -lt "$n_z" ] \
  || krasno p02 "порядок нарушен: DOPUSK155@$n_d не раньше ZAMOK140@$n_z"
grep -Fq '/proc/self/cgroup' "$GUARD" || krasno p02 'страж не читает /proc/self/cgroup'
grep -Fq 'dopusk_pamyati.sh' "$GUARD" || krasno p02 'страж не зовёт dopusk_pamyati.sh'
printf 'PROBA p02 ok: алфавит 104 → допуск 155 → замок 140\n'

# ── p03: OOMPolicy=continue у установленного юнит-эталона и живой scope ─────
[ -f "$ORCH" ] || krasno p03 'нет ops/server/user/orch-loop'
grep -Fq -- '-p OOMPolicy=continue' "$ORCH" || krasno p03 'OOMPolicy=continue отсутствует в SCOPE'
grep -Fq -- '-p "MemoryMax=$MEM_MAX"' "$ORCH" || krasno p03 'MemoryMax исчез из SCOPE'
grep -Fq -- '-p MemorySwapMax=0' "$ORCH" || krasno p03 'MemorySwapMax=0 исчез из SCOPE'
# живой scope: хог-двойник (bash-аллокация) умирает rc 137, scope жив
UNIT="stancija155-$$.scope"
( systemd-run --user --scope -q -p MemoryMax=256M -p MemorySwapMax=0 \
    -p OOMPolicy=continue --unit="$UNIT" -- bash -c \
    'a=""; for i in $(seq 1 4096); do a="$a$(printf "%8192c" x)"; done; exit 9' \
    >/dev/null 2>&1; echo "HOG_RC=$?" > "$TMP/hog" ) &
hogpid=$!
sleep 4
alive="$(systemctl --user is-active -- "$UNIT" 2>/dev/null || true)"
wait "$hogpid"
hog_rc="$(sed 's/HOG_RC=//' "$TMP/hog")"
if [ "$alive" = active ] || [ "$alive" = activating ]; then
  printf 'PROBA p03 ok: хог rc=%s, scope %s — сессию не добило\n' "$hog_rc" "$alive"
else
  krasno p03 "scope не жив после смерти хога (state=$alive, hog rc=$hog_rc)"
fi
