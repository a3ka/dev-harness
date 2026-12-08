#!/usr/bin/env bash
# ПРИЧИНА: заявленная зависшая ветка не наблюдается
# ОКРУЖЕНИЕ: HARNESS_AGENT_STATE_HOME=$WORK/dev-harness-agent-state
# ОКРУЖЕНИЕ: XDG_STATE_HOME=$WORK/ignored-xdg
# WT-071-234: census fifo/битой ссылки старой И постоянной базы; ни удаления,
# ни печати live linked-WT/непустого/пустого каталога. Оракулы сняты до GC.
# Н-39: omit-state различим на новом fifo/ссылке, print-live — только на live
# WT, не на fifo. Привязка и честные соседи — _state_census_071.py MUTANTS.
# Rc=1 --expect-kept — только обязательный sentinel протокола anti-placebo;
# не выдаётся за свидетельство новой census-ноги. Её проверяют named assertions.
set -euo pipefail
export HARNESS_AGENT_STATE_HOME="$WORK/dev-harness-agent-state"
export XDG_STATE_HOME="$WORK/ignored-xdg"
export TMPDIR="$WORK"
python3 -B "$REPO/fixtures/gc_agent_branches/_state_census_071.py" --repo "$REPO" --model
python3 -B "$REPO/fixtures/gc_agent_branches/_state_census_071.py" --repo "$REPO" --stabs
python3 -B "$REPO/fixtures/gc_agent_branches/_state_census_071.py" \
  --repo "$REPO" --fixture --barrier "$BARRIER" --work "$WORK"
