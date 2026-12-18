# Sourced by the existing parsing-hygiene driver (041).
_260_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd -P)"
_260_case() { bash "$_260_root/fixtures/workshop_project/architecture_door_260/red_architecture_260.sh" --model --case "$1"; }
battery_delimiter_collision() { _260_case exception-text; }
battery_regex_injection() { _260_case exception-r-suffix; }
battery_silent_drop() { _260_case l2-invalid-record; }
battery_self_application_green() { _260_case l2-owner; }
