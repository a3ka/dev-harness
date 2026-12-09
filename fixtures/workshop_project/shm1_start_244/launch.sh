#!/usr/bin/env bash
# Real launcher/resolver/generator; new isolation cases use the real checker.
set -euo pipefail
export W105_ROOT="${SHM_TOOLS:?}" W105_SUBJECT="$SHM_TOOLS/workshop"
# shellcheck disable=SC1091
source "$SHM_TOOLS/fixtures/workshop_project/_mir_105.sh"
rm "$INSTALL/scripts"
cp -a "$ROOT/scripts" "$INSTALL/scripts"
cp "$INSTALL/scripts/check_project_session.sh" "$INSTALL/scripts/check_project_session.real"
cat > "$INSTALL/scripts/check_project_session.sh" <<'CHECK'
#!/usr/bin/env bash
set -euo pipefail
printf '%s\n' "$@" > "$SHM_CHECK_CALL"
case "$SHM_MODE" in
  launch-integration|launch-w8|launch-sev-missing|launch-fresh-no-models|launch-w8-no-models|launch-empty-refusal|launch-fresh-no-agentdb|launch-r0)
    rc=0
    bash "$(dirname "$0")/check_project_session.real" "$@" > "$SHM_CHECK_CALL.out" 2> "$SHM_CHECK_CALL.err" || rc=$?
    cat "$SHM_CHECK_CALL.out"
    cat "$SHM_CHECK_CALL.err" >&2
    printf '%s\n' "$rc" > "$SHM_CHECK_CALL.rc"
    exit "$rc" ;;
esac
while [ "$#" -gt 0 ]; do
  case "$1" in
    --main-argv|--main-env|--project-argv|--project-env)
      [ "$#" -ge 2 ] && [ -s "$2" ] || exit 2
      shift 2 ;;
    *) exit 2 ;;
  esac
done
printf 'РАСХОЖДЕНИЕ synthetic-preflight\n'
exit "$SHM_CHECK_RC"
CHECK
export SHM_CHECK_CALL="$WORK/check.argv" SHM_CHECK_RC=0
case "$SHM_MODE" in
  launch-refusal) SHM_CHECK_RC=1 ;;
  launch-unverifiable) SHM_CHECK_RC=2 ;;
esac
export SHM_CHECK_RC
RUN_HOME="$WORK/station"
export RUN_HOME
ZONE="$RUN_HOME.state/dev-harness-sessions/$(printf '%s' "$INSTALL" | sha256sum | cut -c1-8)/zones/dev"
mkdir -p "$ZONE/.omp/profiles/dev/agent"
SOURCE="$ZONE/.omp/profiles/dev/agent"
mkdir -p "$SOURCE"
for file in config.yml models.db skill-descriptions.db agent.db; do
  printf 'independent-%s\n' "$file" > "$SOURCE/$file"
done
DEST="$RUN_HOME.state/dev-harness-projects/p1/home/.omp/profiles/dev/agent/agent.db"
case "$SHM_MODE" in
  launch-w8|launch-w8-no-models)
    mkdir -p "$(dirname "$DEST")"
    printf 'project-owned-244\n' > "$DEST" ;;
  launch-empty-refusal|launch-r0)
    mkdir -p "$(dirname "$DEST")"
    : > "$DEST" ;;
esac
case "$SHM_MODE" in
  launch-sev-missing) rm -f "$SOURCE/config.yml" ;;
  launch-fresh-no-models|launch-w8-no-models) rm -f "$SOURCE/models.db" ;;
  launch-empty-refusal|launch-fresh-no-agentdb) rm -f "$SOURCE/agent.db" ;;
esac
if [ "$SHM_MODE" = launch-dev ]; then
  # No project argument: checker must not run even without any source seeds.
  rm -f "$SOURCE/"*
  RC=0
  env PATH="$SHIMDIR:$PATH" HOME="$RUN_HOME" XDG_STATE_HOME="$RUN_HOME.state" \
    ZAI_API_KEY=toy-key MINIMAX_API_KEY=toy-key METERING_PROXY_TOKEN=toy-token \
    METERING_PROXY_URL=http://toy.invalid:1 SHIM_CALLS="$WORK/candidate.calls" \
    SHIM_ARGV="$WORK/candidate.argv" SHIM_ENV="$WORK/candidate.env" \
    bash "$INSTALL/workshop" > "$WORK/candidate.out" 2> "$WORK/candidate.err" || RC=$?
  [ "$RC" = 0 ] && [ "$(launch_n candidate)" = 1 ] && [ ! -e "$SHM_CHECK_CALL" ] || exit 1
  ! grep -F 'AGENTDB:' "$WORK/candidate.out" || exit 1
  ! grep -F '(W8)' "$WORK/candidate.err" || exit 1
  printf 'LAUNCH %s RC %s OMP 1 CHECK none\n' "$SHM_MODE" "$RC"
  exit 0
fi
dump() { cat "$WORK/candidate.out" "$WORK/candidate.err" >&2; exit 1; }
run_live candidate
case "$SHM_MODE" in
  launch-w8|launch-sev-missing|launch-fresh-no-models|launch-w8-no-models|launch-empty-refusal|launch-fresh-no-agentdb)
    expected=2
    case "$SHM_MODE" in
      launch-w8) expected=1; reason='РАСХОЖДЕНИЕ agent-db' ;;
      launch-sev-missing) reason='НЕЧЕМ-ПРОВЕРИТЬ osnovnaya-bez-config-yml' ;;
      launch-fresh-no-models|launch-w8-no-models) reason='НЕЧЕМ-ПРОВЕРИТЬ osnovnaya-bez-models-db' ;;
      *) reason='НЕЧЕМ-ПРОВЕРИТЬ osnovnaya-bez-agent-db' ;;
    esac
    [ "$(cat "$SHM_CHECK_CALL.rc" 2>/dev/null || printf x)" = "$expected" ] || dump checkrc
    { [ "$RC" = 1 ] && [ "$(launch_n candidate)" = 0 ]; } || dump rc-launch
    grep -F "$reason" "$WORK/candidate.out" || dump reason
    case "$SHM_MODE" in
      launch-w8|launch-w8-no-models)
        { [ ! -L "$DEST" ] && [ "$(cat "$DEST")" = project-owned-244 ]; } || dump dest-bytes
        grep -F '(W8)' "$WORK/candidate.err" || dump w8 ;;
      launch-empty-refusal) { [ -f "$DEST" ] && [ ! -L "$DEST" ] && [ ! -s "$DEST" ]; } || dump empty-kept ;;
      launch-fresh-no-agentdb) { [ ! -e "$DEST" ] && [ ! -L "$DEST" ]; } || dump no-agentdb ;;
    esac
    printf 'LAUNCH %s RC %s OMP 0 CHECK %s REASON %s\n' "$SHM_MODE" "$RC" "$expected" "$reason"
    exit 0 ;;
  launch-r0)
    [ "$RC" = 0 ] && [ "$(launch_n candidate)" = 1 ] && \
      [ "$(cat "$SHM_CHECK_CALL.rc")" = 0 ] && [ -L "$DEST" ] && \
      [ "$(readlink "$DEST")" = "$SOURCE/agent.db" ] || exit 1
    printf 'LAUNCH %s RC 0 OMP 1 CHECK 0\n' "$SHM_MODE"
    exit 0 ;;
esac
if [ "$SHM_MODE" = launch-model-switch ]; then
  run_live candidate --models "$TOY_OVERLAY"
  [ "$RC" = 0 ] && [ "$(argv_vals candidate --model)" = "$TOY_MODEL" ] || exit 1
  printf 'modelRoles:\n  default: "x/другая-модель"\n' > "$TOY_OVERLAY"
  run_live changed --models "$TOY_OVERLAY"
  [ "$RC" = 0 ] && [ "$(launch_n changed)" = 1 ] && [ "$(argv_vals changed --model)" = 'x/другая-модель' ] || exit 1
fi
if [ "$SHM_CHECK_RC" = 0 ]; then
  { [ "$RC" = 0 ] && [ "$(launch_n candidate)" = 1 ] && [ -s "$SHM_CHECK_CALL" ]; } || dump
else
  { [ "$RC" = 1 ] && [ "$(launch_n candidate)" = 0 ] && [ -s "$SHM_CHECK_CALL" ]; } || dump
fi
