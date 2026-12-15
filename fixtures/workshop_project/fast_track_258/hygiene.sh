#!/usr/bin/env bash
# НЕ БАРЬЕР: self-application канона гигиены 041 к новому scope.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(cd "$HERE/../../.." && pwd)"
export PROFILE_NAME=fast_track_258
# shellcheck disable=SC1091
source "$ROOT/fixtures/parsing_hygiene_battery/lib.sh"
battery_delimiter_collision() { bash "$HERE/red_fast_track_258.sh" --model --case scope-space; }
battery_regex_injection() { bash "$HERE/red_fast_track_258.sh" --model --case scope-negation; }
battery_silent_drop() { bash "$HERE/red_fast_track_258.sh" --model --case scope-newline-path; }
battery_self_application_green() { bash "$HERE/red_fast_track_258.sh" --model --case scope-safe; }
battery_case delimiter-collision battery_delimiter_collision
battery_case regex-injection battery_regex_injection
battery_case silent-drop battery_silent_drop
battery_case self-application-green battery_self_application_green
battery_summary
