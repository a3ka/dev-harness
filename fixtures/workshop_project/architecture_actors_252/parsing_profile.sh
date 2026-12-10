# Sourced by the existing 041 driver; lives inside the assigned 252 family.
_252_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd -P)"
_252_case() { bash "$_252_root/fixtures/workshop_project/architecture_actors_252/red_actors_252.sh" --model --case "$1"; }
battery_delimiter_collision() { _252_case model-delimiter; }
battery_regex_injection() { _252_case invalid-session; }
battery_silent_drop() { _252_case foreign-model-field; }
battery_self_application_green() { _252_case one-account; }
