# TOKEN-API 240: один оракул публичного transport CLI, четыре класса 041.
# До production профиль честной модели выбирается явно TOKEN240_PARSING_MODEL=1;
# без него исполняется настоящий production, не модельный fallback.
T240_ROOT="$(cd "$HERE/../.." && pwd -P)"
_t240_case() {
  local mode=(--repo "$T240_ROOT")
  if [ "${TOKEN240_PARSING_MODEL:-}" = 1 ]; then mode=(--model); fi
  bash "$T240_ROOT/fixtures/workshop_project/token_api_240/red_token_api_240.sh" "${mode[@]}" --case "$1"
}
battery_delimiter_collision() { _t240_case token-newline; }
battery_regex_injection() { _t240_case host-suffix; }
battery_silent_drop() { _t240_case userinfo; }
battery_self_application_green() { _t240_case origin-equivalent; }
