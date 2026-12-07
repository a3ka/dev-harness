"""243: patches ONLY a disposable pinned installation. No production writes."""
import json

# N-39: named mutation -> observable cell, unaffected honest neighbor.
LINKS = {
    'literal-legkij': ('mobile-push', 'station-reuse'),
    'default-legkij': ('default-skipped', 'station-full'),
    'skip-required': ('required-skipped', 'mobile-push'),
    'ignore-required': ('required-missing', 'mobile-push'),
    'event-from-env': ('mobile-pr', 'mobile-push'),
    'unknown-event': ('event-unknown', 'mobile-push'),
    'unknown-key': ('profile-event-unknown', 'profile-valid'),
    'empty-name': ('profile-empty', 'profile-valid'),
    'null-absent': ('profile-null', 'profile-absent'),
    'defaults-accepted': ('profile-layer', 'profile-valid'),
    'merged-drop': ('profile-valid', 'profile-absent'),
    'warning-drop': ('profile-warning', 'profile-valid'),
    'truncated-green': ('api-truncated', 'mobile-push'),
    'empty-green': ('api-empty', 'default-success'),
    'other-failure': ('other-failure', 'mobile-push'),
    'no-reuse-proof': ('station-no-proof', 'station-full'),
    'github-token-only': ('token-gh', 'mobile-push'),
    'prefix-name': ('required-prefix', 'mobile-push'),
    'first-event': ('event-latest', 'mobile-push'),
    'foreign-sha': ('event-foreign-sha', 'mobile-push'),
    'discard-run-no-path': ('event-no-path', 'mobile-push'),
    'discard-run-no-sha': ('event-no-sha', 'mobile-push'),
    'discard-run-no-event': ('event-no-event', 'mobile-push'),
    'discard-run-no-id': ('event-no-id', 'mobile-push'),
    'discard-run-path-nonstring': ('event-path-nonstring', 'mobile-push'),
    'discard-run-id-noninteger': ('event-id-noninteger', 'mobile-push'),
    'swallow-profile-error': ('gate-profile-broken', 'mobile-push'),
    'swallow-incomplete-profile': ('gate-profile-incomplete', 'mobile-push'),
    'success-before-max': ('event-latest-failure', 'mobile-push'),
    'skip-foreign-validation': ('event-foreign-incomplete', 'event-foreign-sha'),
    'validate-run-path-only': ('event-foreign-no-id', 'event-foreign-sha'),
    'validate-run-id-only': ('event-foreign-incomplete', 'event-foreign-workflow'),
}


def one(text, old, new):
    if text.count(old) != 1:
        raise RuntimeError('ANCHOR_NOT_UNIQUE ' + repr(old))
    return text.replace(old, new, 1)


VALIDATE = r'''
# Honest 243 control: schema remains owned by the resolver.
if jq -e '(.defaults.ci|type)=="object" and (.defaults.ci|has("requiredChecks"))' "$PROJECT_JSON_FD" >/dev/null; then
  die_p "CI_REQUIRED_CHECKS_LAYER: ci.requiredChecks"
fi
if jq -e '(.ci|type)=="object" and (.ci|has("requiredChecks"))' "$REPO_JSON_FD" >/dev/null; then
  jq -e '.ci.requiredChecks | if type != "object" then false else
    (length > 0) and all(to_entries[];
      (.key == "push" or .key == "pull_request" or .key == "workflow_dispatch" or .key == "schedule" or .key == "merge_group") and
      (.value | if type == "string" then test("^[A-Za-z0-9][A-Za-z0-9_.:/() ,+-]*\\z") else false end)) end' "$REPO_JSON_FD" >/dev/null \
    || die_p "CI_REQUIRED_CHECKS_VALUE: ci.requiredChecks"
fi
'''
MERGE = r'''
MERGED="$(printf '%s' "$MERGED" | jq -c --slurpfile r243 "$REPO_JSON_FD" '
  if ($r243[0].ci|type)=="object" and ($r243[0].ci|has("requiredChecks"))
  then .ci.value.requiredChecks = $r243[0].ci.requiredChecks | .ci.origin = "repo"
  else . end')"
'''
PROFILE = r'''
required_checks=null
workflow243=''
if [ -f "$ROOT/harness.project.json" ]; then
  merged243="$(HARNESS_PROJECT_LAYER_ROOT="${HARNESS_PROJECT_LAYER_ROOT:-$ROOT}" bash "$SELF_DIR/profile_resolver.sh" --repo "$ROOT")" \
    || die 'CI_REQUIRED_CHECKS_PROFILE: resolver отказал'
  required_checks="$(printf '%s' "$merged243" | jq -c '.ci.value.requiredChecks // null')"
  workflow243="$(printf '%s' "$merged243" | jq -r '.ci.value.workflow // ""')"
fi
export CI243_CHECKS="$required_checks"
export CI243_EVENT=''
if [ "$required_checks" != null ]; then
  events243="$(curl -fsS -m 20 "${auth[@]}" "https://api.github.com/repos/${repo}/actions/runs?head_sha=${sha}&per_page=100")" \
    || die 'CI_REQUIRED_CHECKS_API: события CI не ответили'
  event243="$(printf '%s' "$events243" | python3 -c '
import json, sys
try:
    d=json.load(sys.stdin)
    runs=d["workflow_runs"]
    assert type(runs) is list
    assert type(d["total_count"]) is int and d["total_count"] == len(runs)
    assert all(type(r) is dict and type(r.get("path")) is str and
               type(r.get("head_sha")) is str and type(r.get("event")) is str and
               type(r.get("id")) is int for r in runs)
    runs=[r for r in runs if r["head_sha"] == sys.argv[1] and r["path"] == sys.argv[2]]
    assert runs
    print(max(runs, key=lambda r:r["id"])["event"])
except (ValueError, KeyError, TypeError, AssertionError):
    sys.exit(1)
' "$sha" "$workflow243")" || die 'CI_REQUIRED_CHECKS_EVENT: нет полного события для sha/workflow'
  export CI243_EVENT="$event243"
  printf '%s' "$required_checks" | jq -e --arg event "$event243" 'has($event)' >/dev/null \
    || die 'CI_REQUIRED_CHECKS_EVENT: событие не объявлено'
fi
'''
PARSE = r'''
import json, os, sys
try:
    d = json.load(sys.stdin)
    runs = d["check_runs"]; total = d["total_count"]
    assert type(total) is int and total == len(runs) and total > 0
    assert all(type(r) is dict and type(r.get("name")) is str and r.get("status") == "completed" for r in runs)
except Exception:
    print("-1\n\n0\nнет"); sys.exit(0)
checks = json.loads(os.environ["CI243_CHECKS"])
event = os.environ["CI243_EVENT"]
required = checks[event] if checks is not None else None
matches = lambda name, key: name == key or name.startswith(key + " (")
selected = [r for r in runs if required is not None and matches(r["name"], required)]
bad = ""; skipped = 0
for r in runs:
    c = r.get("conclusion") or "без завершения"
    n = r["name"]
    if c not in ("success", "skipped") and not bad:
        bad = n + " → " + c
    if c == "skipped" and checks is not None:
        inactive = any(key != required and matches(n, key) for key in checks.values())
        if not inactive:
            skipped += 1
if required is not None and (not selected or any(r.get("conclusion") != "success" for r in selected)):
    bad = "CI_REQUIRED_CHECKS_REQUIRED: " + required
if required is None and not any(r.get("conclusion") == "success" for r in runs):
    bad = "CI_REQUIRED_CHECKS_EMPTY: нет успешных непропущенных проверок"
legs = "success" if selected and all(r.get("conclusion") == "success" for r in selected) else "нет"
print("%d\n%s\n%d\n%s" % (total, bad.replace("\n", " "), skipped, legs))
'''


def honest(gate, resolver):
    resolver = one(resolver, '  repo:ci:workflow:required\n',
                   '  repo:ci:workflow:required\n  repo:ci:requiredChecks:optional\n')
    resolver = one(resolver, 'scan_levels repo   "$REPO_JSON_FD"', VALIDATE + '\nscan_levels repo   "$REPO_JSON_FD"')
    resolver = one(resolver, '# ── 095-миграция:', MERGE + '\n# ── 095-миграция:')
    gate = one(gate, '# 4. check-runs:', PROFILE + '\n# 4. check-runs:')
    start = gate.index('verdict="$(printf')
    end = gate.index("')\"", start) + len("')\"")
    gate = gate[:start] + 'verdict="$(printf \'%s\' "$body" | python3 -c ' + "'" + PARSE + "')\"" + gate[end:]
    gate = one(gate, 'лёгкое задание legkij по $short:', 'обязательное задание по $short:')
    # Comments retain historical context; no executable station-specific name.
    return gate, resolver


def mutate(gate, resolver, name):
    if name == 'literal-legkij':
        gate = one(gate, 'required = checks[event] if checks is not None else None', 'required = "legkij" if checks is not None else None')
    elif name == 'default-legkij':
        gate = one(gate, 'required = checks[event] if checks is not None else None', 'required = checks[event] if checks is not None else "legkij"')
    elif name == 'skip-required':
        gate = one(gate, 'selected = [r for r in runs', 'for r in runs:\n    if required is not None and matches(r["name"], required) and r.get("conclusion") == "skipped":\n        r["conclusion"] = "success"\nselected = [r for r in runs')
    elif name == 'ignore-required':
        gate = one(gate, 'not selected or any(', 'False and any(')
    elif name == 'event-from-env':
        gate = one(gate, 'export CI243_EVENT="$event243"', 'export CI243_EVENT="${GITHUB_EVENT_NAME:-push}"')
    elif name == 'unknown-event':
        gate = one(gate, "|| die 'CI_REQUIRED_CHECKS_EVENT: событие не объявлено'", "|| export CI243_EVENT=push")
    elif name == 'unknown-key':
        resolver = one(resolver, '(.key == "push" or .key == "pull_request" or .key == "workflow_dispatch" or .key == "schedule" or .key == "merge_group")', 'true')
    elif name == 'empty-name':
        resolver = one(resolver, '^[A-Za-z0-9][A-Za-z0-9_.:/() ,+-]*', '^[A-Za-z0-9_.:/() ,+-]*')
    elif name == 'null-absent':
        resolver = one(resolver, 'if type != "object" then false else', 'if . == null then true elif type != "object" then false else')
    elif name == 'defaults-accepted':
        resolver = one(resolver, '  die_p "CI_REQUIRED_CHECKS_LAYER: ci.requiredChecks"', '  :')
    elif name == 'merged-drop':
        resolver = one(resolver, 'then .ci.value.requiredChecks = $r243[0].ci.requiredChecks | .ci.origin = "repo"', 'then .')
    elif name == 'warning-drop':
        resolver = one(resolver, '|| warn_unknown "${level_label}" "${branch}.${k2}"', '|| :')
    elif name == 'truncated-green':
        gate = one(gate, 'total == len(runs) and total > 0', 'total > 0')
    elif name == 'empty-green':
        gate = one(gate, 'total == len(runs) and total > 0', 'total == len(runs)')
        # Both legacy empty guards must be removed for this deception to be observable.
        gate = gate.replace('[ "$total" -gt 0 ] || die "прогонов CI по $short нет: чек-раны пусты — workflow не запускался"', ':')
        gate = one(gate, 'if required is None and not any(', 'if False and not any(')
    elif name == 'other-failure':
        gate = one(gate, '[ -z "$bad_run" ] || die', ': || die')
        gate = one(gate, 'if c not in ("success", "skipped") and not bad:', 'if False:')
    elif name == 'no-reuse-proof':
        gate = one(gate, 'dk="$(cd "$ROOT"', 'exit 0\ndk="$(cd "$ROOT"')
    elif name == 'github-token-only':
        gate = gate.replace('${GITHUB_TOKEN:-${GH_TOKEN:-}}', '${GITHUB_TOKEN:-}')
    elif name == 'prefix-name':
        gate = one(gate, 'name == key or name.startswith(key + " (")', 'name.startswith(key)')
    elif name == 'first-event':
        gate = one(gate, 'max(runs, key=lambda r:r["id"])', 'min(runs, key=lambda r:r["id"])')
    elif name == 'foreign-sha':
        gate = one(gate, 'r["head_sha"] == sys.argv[1] and r["path"] == sys.argv[2]', 'r["path"] == sys.argv[2]')
    elif name.startswith('discard-run-'):
        field, typename = {
            'no-path': ('path', 'str'), 'no-sha': ('head_sha', 'str'),
            'no-event': ('event', 'str'), 'no-id': ('id', 'int'),
            'path-nonstring': ('path', 'str'), 'id-noninteger': ('id', 'int'),
        }[name.removeprefix('discard-run-')]
        anchor = '    assert all(type(r) is dict and type(r.get("path")) is str and'
        gate = one(gate, anchor,
                   f'    runs=[r for r in runs if type(r.get("{field}")) is {typename}]\n' + anchor)
    elif name in ('swallow-profile-error', 'swallow-incomplete-profile'):
        gate = one(gate, "|| die 'CI_REQUIRED_CHECKS_PROFILE: resolver отказал'", '|| exit 0')
    elif name == 'success-before-max':
        gate = one(gate, '    assert runs',
                   '    runs=[r for r in runs if r.get("conclusion") == "success"]\n    assert runs')
    elif name == 'skip-foreign-validation':
        # Reproduce production: skip foreign string SHAs only during validation,
        # leaving total_count and the later sha/workflow selection untouched.
        gate = one(gate, 'type(r.get("id")) is int for r in runs)',
                   'type(r.get("id")) is int for r in runs if not '
                   '(type(r) is dict and type(r.get("head_sha")) is str and r["head_sha"] != sys.argv[1]))')
    elif name in ('validate-run-path-only', 'validate-run-id-only'):
        full = ('    assert all(type(r) is dict and type(r.get("path")) is str and\n'
                '               type(r.get("head_sha")) is str and type(r.get("event")) is str and\n'
                '               type(r.get("id")) is int for r in runs)')
        field, typename = ('path', 'str') if name == 'validate-run-path-only' else ('id', 'int')
        gate = one(gate, full,
                   f'    assert all(type(r) is dict and type(r.get("{field}")) is {typename} for r in runs)')
    else:
        raise RuntimeError('UNKNOWN_MUTATION ' + name)
    return gate, resolver
