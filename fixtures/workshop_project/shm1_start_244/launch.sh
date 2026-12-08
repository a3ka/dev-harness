#!/usr/bin/env bash
# Real launcher, real resolver/generator; only checker outcome and omp are shims.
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
if [ "$SHM_MODE" = launch-integration ]; then
  exec bash "$(dirname "$0")/check_project_session.real" "$@"
fi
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
for file in config.yml models.db skill-descriptions.db agent.db; do
  printf 'independent-%s\n' "$file" > "$ZONE/.omp/profiles/dev/agent/$file"
done
run_live candidate
if [ "$SHM_MODE" = launch-model-switch ]; then
  run_live candidate --models "$TOY_OVERLAY"
  [ "$RC" = 0 ] && [ "$(argv_vals candidate --model)" = "$TOY_MODEL" ] || exit 1
  printf 'modelRoles:\n  default: "x/другая-модель"\n' > "$TOY_OVERLAY"
  run_live changed --models "$TOY_OVERLAY"
  [ "$RC" = 0 ] && [ "$(launch_n changed)" = 1 ] && [ "$(argv_vals changed --model)" = 'x/другая-модель' ] || exit 1
fi
if [ "$SHM_CHECK_RC" = 0 ]; then
  [ "$RC" = 0 ] && [ "$(launch_n candidate)" = 1 ] && [ -s "$SHM_CHECK_CALL" ] || exit 1
else
  [ "$RC" = 1 ] && [ "$(launch_n candidate)" = 0 ] && [ -s "$SHM_CHECK_CALL" ] || exit 1
fi
if [ "$SHM_MODE" = launch-integration ] && [ "$RC" != 0 ]; then
  cat "$WORK/candidate.err" >&2
  exit 1
fi
