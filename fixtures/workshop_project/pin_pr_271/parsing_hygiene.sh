#!/usr/bin/env bash
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(cd "$HERE/../../.." && pwd)"
export PROFILE_NAME=pin_pr_271
MODE=("$@")
if [ "$#" -eq 0 ]; then MODE=(--model); fi
# shellcheck disable=SC1091
. "$ROOT/fixtures/parsing_hygiene_battery/lib.sh"
battery_delimiter_collision() {
  bash "$HERE/red_pin_pr_271.sh" "${MODE[@]}" --case prepare-parent-file || return
  bash "$HERE/red_pin_pr_271.sh" "${MODE[@]}" --case prepare
}
battery_regex_injection() {
  bash "$HERE/red_pin_pr_271.sh" "${MODE[@]}" --case prepare-source-not-head
}
battery_silent_drop() {
  bash "$HERE/red_pin_pr_271.sh" "${MODE[@]}" --case duplicate-field || return
  bash "$HERE/red_pin_pr_271.sh" "${MODE[@]}" --case json-type-preserved
}
battery_self_application_green() {
  bash "$HERE/red_pin_pr_271.sh" "${MODE[@]}" --case prepare-equivalent-lock || return
  bash "$HERE/red_pin_pr_271.sh" "${MODE[@]}" --case json-equivalent
}
battery_case delimiter-collision battery_delimiter_collision
battery_case regex-injection battery_regex_injection
battery_case silent-drop battery_silent_drop
battery_case self-application-green battery_self_application_green
battery_summary
