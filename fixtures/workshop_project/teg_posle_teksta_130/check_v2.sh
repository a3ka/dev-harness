#!/usr/bin/env bash
# Исполнимая приёмка регрессии полных Git-путей после исправления production.
# --batteries: честная модель, мутации, каталог, сохранение v1, зелёный production.
# --sdacha: самостоятельный прогон штатного листа с тем же окружением.
# --gates: независимые штатные двери формы; --syntax: стандартные валидаторы.
set -uo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)"
cd "$ROOT" || exit 2
export TMPDIR
TMPDIR="$(mktemp -d)" || exit 2
trap 'rm -rf "$TMPDIR"' EXIT
export PYTHONDONTWRITEBYTECODE=1
export VALIDATE_STD_SHELLCHECK="${VALIDATE_STD_SHELLCHECK:-/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck}"
B=fixtures/workshop_project/teg_posle_teksta_130/red_teg_posle_teksta_130.sh
C=contracts/130-teg-posle-teksta.md
bad=0
run() {
  local expected="$1" rc; shift
  printf 'COMMAND'; printf ' %q' "$@"; printf '\n'
  "$@"; rc=$?
  printf 'RC %d EXPECTED %d\n' "$rc" "$expected"
  [ "$rc" -eq "$expected" ] || bad=$((bad + 1))
}
    start=$SECONDS
    while read -r load _ < /proc/loadavg && ! awk -v n="$load" 'BEGIN {exit !(n < 24)}'; do
      [ "$((SECONDS - start))" -lt 2400 ] || { printf 'NOT_IMPLEMENTED: load1 >= 24 после 40 минут\n' >&2; exit 2; }
      sleep 30
    done
case "${1:-}" in
  --batteries)
    run 0 bash "$B" --catalog
    run 0 bash "$B" --model --seed 7
    run 0 bash "$B" --stabs --seed 7
    run 0 bash "$B" --model --seed 42
    run 0 bash "$B" --stabs --seed 42
    run 0 bash "$B" --repo . --legacy --seed 7
    run 0 bash "$B" --stabs --legacy --seed 7
    # После исправления ls-tree/NUL production обязан сойтись: 83/83.
    # Отрицательный контроль — исторический клон dbf7350cc (см. SDACHA.md),
    # не ожидание красного на текущем production.
    run 0 bash "$B" --repo . --seed 7
    run 2 bash "$B" --cell net-takoj ;;
  --gates)
    run 0 bash scripts/check_ceilings.sh .
    run 0 bash scripts/check_spec_ready.sh . "$C"
    run 0 bash scripts/check_provodka.sh --grammar . "$C"
    run 0 bash scripts/check_threat_model.sh . "$C"
    run 0 bash scripts/check_precision_gate.sh . "$C"
    run 0 bash scripts/check_provodka.sh . "$C" ;;
  --sdacha)
    run 0 bash scripts/check_sdacha.sh . "$C" --run ;;
  --syntax)
    run 0 bash scripts/validate_std.sh bash "$B"
    run 0 bash scripts/validate_std.sh bash fixtures/workshop_project/teg_posle_teksta_130/model/gitw_teg_130.sh
    run 0 bash scripts/validate_std.sh bash fixtures/workshop_project/teg_posle_teksta_130/check_v2.sh ;;
  *) printf 'NOT_IMPLEMENTED: --batteries | --gates | --syntax | --sdacha\n' >&2; exit 2 ;;
esac
printf 'CHECK_V2 mismatches %d\n' "$bad"
[ "$bad" -eq 0 ]
