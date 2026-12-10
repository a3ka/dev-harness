#!/usr/bin/env bash
# 248: self-application of the shared 041 parsing-hygiene driver; no foreign edits.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# PROFILE_NAME is consumed by the sourced 041 driver.
# shellcheck disable=SC2034
PROFILE_NAME=done_perenos_248
# shellcheck disable=SC1091
. "$HERE/../../parsing_hygiene_battery/lib.sh"
battery_delimiter_collision() {
  bash "$HERE/red_done_perenos_248.sh" --model --case owner-newline &&
    bash "$HERE/red_done_perenos_248.sh" --model --case crlf
}
battery_regex_injection() {
  bash "$HERE/red_done_perenos_248.sh" --model --case regex-blob &&
    bash "$HERE/red_done_perenos_248.sh" --model --case equivalent-json
}
battery_silent_drop() {
  bash "$HERE/red_done_perenos_248.sh" --model --case late-invalid-record &&
    bash "$HERE/red_done_perenos_248.sh" --model --case hit
}
battery_self_application_green() {
  bash "$HERE/red_done_perenos_248.sh" --model --case hit
}
battery_case delimiter-collision battery_delimiter_collision
battery_case regex-injection battery_regex_injection
battery_case silent-drop battery_silent_drop
battery_case self-application-green battery_self_application_green
battery_summary
