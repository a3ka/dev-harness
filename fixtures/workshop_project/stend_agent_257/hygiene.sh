#!/usr/bin/env bash
# 257: shared 041 parsing hygiene; profile grammar is JSON Schema.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck disable=SC2034
PROFILE_NAME=stend_agent_257
# shellcheck disable=SC1091
. "$HERE/../../parsing_hygiene_battery/lib.sh"
battery_delimiter_collision() {
  bash "$HERE/red_stend_agent_257.sh" --model --case newline &&
    bash "$HERE/red_stend_agent_257.sh" --model --case equivalent-json
}
battery_regex_injection() {
  bash "$HERE/red_stend_agent_257.sh" --model --case role-metachar &&
    bash "$HERE/red_stend_agent_257.sh" --model --case equivalent-json
}
battery_silent_drop() {
  bash "$HERE/red_stend_agent_257.sh" --model --case duplicate-key &&
    bash "$HERE/red_stend_agent_257.sh" --model --case trailing-json
}
battery_self_application_green() {
  bash "$HERE/red_stend_agent_257.sh" --model --case prepare
}
battery_case delimiter-collision battery_delimiter_collision
battery_case regex-injection battery_regex_injection
battery_case silent-drop battery_silent_drop
battery_case self-application-green battery_self_application_green
battery_summary
