#!/usr/bin/env bash
# НЕ БАРЬЕР: self-application канона гигиены 041 к ревью-ноге 259.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(cd "$HERE/../../.." && pwd)"
export PROFILE_NAME=fast_done_reviewer_259
# shellcheck disable=SC1091
source "$ROOT/fixtures/parsing_hygiene_battery/lib.sh"
battery_delimiter_collision() { bash "$HERE/red_fast_done_reviewer_259.sh" --model --case shell/cr-junk; }
battery_regex_injection() { bash "$HERE/red_fast_done_reviewer_259.sh" --model --case shell/tail-prefix; }
battery_silent_drop() { bash "$HERE/red_fast_done_reviewer_259.sh" --model --case shell/duplicate-object; }
battery_self_application_green() { bash "$HERE/red_fast_done_reviewer_259.sh" --model --case shell/crlf; }
battery_temporary_cleanup() { python3 -B "$HERE/hygiene.py"; }
battery_case delimiter-collision battery_delimiter_collision
battery_case regex-injection battery_regex_injection
battery_case silent-drop battery_silent_drop
battery_case self-application-green battery_self_application_green
battery_case temporary-cleanup battery_temporary_cleanup
battery_summary
