#!/usr/bin/env bash
# Reuse 041's real four-class battery without editing its shared profile registry.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(cd "$HERE/../../.." && pwd)"
PROFILE_NAME=stend-renewal-261
# shellcheck source=fixtures/parsing_hygiene_battery/lib.sh
. "$ROOT/fixtures/parsing_hygiene_battery/lib.sh"
battery_delimiter_collision() { bash "$HERE/red_stend_renewal_261.sh" --model --case config-newline; }
battery_regex_injection() { bash "$HERE/red_stend_renewal_261.sh" --model --case role-injection; }
battery_silent_drop() { bash "$HERE/red_stend_renewal_261.sh" --model --case unknown-secret; }
battery_self_application_green() { bash "$HERE/red_stend_renewal_261.sh" --model --case prepare; }
battery_case delimiter-collision battery_delimiter_collision
battery_case regex-injection battery_regex_injection
battery_case silent-drop battery_silent_drop
battery_case self-application-green battery_self_application_green
battery_summary
