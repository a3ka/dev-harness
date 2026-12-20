#!/usr/bin/env python3
"""262 v2: profile paths use the real 996 resolver; branch is caller's pin."""
import json
import shlex
import shutil

CELLS = [
    'profile-main', 'profile-custom-state', 'profile-state-branch',
    'profile-state-author', 'profile-state-old', 'profile-main-decoy',
    'profile-no-branch', 'profile-missing-ref', 'profile-missing-file',
    'profile-invalid', 'profile-state-ahead', 'profile-state-dirty',
    'profile-no-path', 'profile-root', 'profile-invalid-branch',
    'station-profile-unset', 'station-profile-empty',
]
LINKS = {
    'root-handoff': ('profile-main', 'project-green'),
    'guess-harness': ('profile-custom-state', 'profile-main'),
    'head-author': ('profile-state-author', 'profile-state-branch'),
    'head-date': ('profile-state-old', 'profile-state-branch'),
    'head-file': ('profile-state-branch', 'profile-main'),
    'skip-state-author': ('profile-state-author', 'profile-state-branch'),
    'skip-state-date': ('profile-state-old', 'profile-state-branch'),
    'branch-fallback': ('profile-no-branch', 'profile-main'),
    'path-fallback': ('profile-invalid', 'project-green'),
    'branch-expression': ('profile-invalid-branch', 'profile-main'),
    'manual-state': ('profile-main', 'station-unset'),
}

# Test-only overlay on the old real door. No production file is written.
SELECT = r'''
HANDOFF_PATH=HANDOFF.md
HANDOFF_REF=HEAD
if [ -n "${ORCH_REPO_ROOT:-}" ] && [ -f "$REPO_ROOT/harness.project.json" ]; then
  NEXT_ID_LIB=1 . "$ROOT/scripts/next_id.sh"
  _paths="$(project_paths_resolve "$REPO_ROOT" 2>/dev/null)" || {
    printf 'NOT_IMPLEMENTED: project_paths_resolve: %s/harness.project.json\n' "$REPO_ROOT" >&2; exit 2;
  }
  _handoff="$(printf '%s' "$_paths" | jq -er '.handoff | select(type == "string" and length > 0)')" || {
    printf 'NOT_IMPLEMENTED: project_paths_resolve: handoff\n' >&2; exit 2;
  }
  HANDOFF_PATH="${_handoff#"$REPO_ROOT"/}"
  HANDOFF_REF="${ORCH_STATE_BRANCH:-}"
  [ -n "$HANDOFF_REF" ] || {
    printf 'NOT_IMPLEMENTED: ORCH_STATE_BRANCH: не объявлена ветка состояния\n' >&2; exit 2;
  }
  HANDOFF_REF="refs/heads/$HANDOFF_REF"
  g check-ref-format "$HANDOFF_REF" >/dev/null 2>&1 &&
    g rev-parse --verify "$HANDOFF_REF^{commit}" >/dev/null 2>&1 || {
    printf 'NOT_IMPLEMENTED: ORCH_STATE_BRANCH: нет %s\n' "$HANDOFF_REF" >&2; exit 2;
  }
  [ "$(g cat-file -t "$HANDOFF_REF:$HANDOFF_PATH" 2>/dev/null)" = blob ] || {
    printf 'NOT_IMPLEMENTED: handoff: нет %s:%s\n' "$HANDOFF_REF" "$HANDOFF_PATH" >&2; exit 2;
  }
else
  [ -f "$REPO_ROOT/HANDOFF.md" ] || { printf 'NOT_IMPLEMENTED: нет HANDOFF.md\n' >&2; exit 2; }
fi
'''


def overlay(text, replace, mutation=None):
    if '[ -f "$REPO_ROOT/HANDOFF.md" ]' not in text:
        return text  # Existing v1 git-only mutant remains unchanged.
    text = replace(text, '[ -f "$REPO_ROOT/HANDOFF.md" ] \\\n  || { printf \'NOT_IMPLEMENTED: нет HANDOFF.md\\n\' >&2; exit 2; }', SELECT)
    for field in ('an', 'ct'):
        old = f'g log -1 --format=%{field} -- HANDOFF.md'
        if old in text:
            text = replace(text, old, f'g log -1 --format=%{field} "$HANDOFF_REF" -- "$HANDOFF_PATH"')
    if mutation is None:
        return text
    edits = {
        'root-handoff': ('HANDOFF_PATH="${_handoff#"$REPO_ROOT"/}"', 'HANDOFF_PATH=HANDOFF.md'),
        'guess-harness': ('HANDOFF_PATH="${_handoff#"$REPO_ROOT"/}"', 'HANDOFF_PATH=.harness/HANDOFF.md'),
        'head-author': ('--format=%an "$HANDOFF_REF"', '--format=%an HEAD'),
        'head-date': ('--format=%ct "$HANDOFF_REF"', '--format=%ct HEAD'),
        'head-file': ('"$HANDOFF_REF:$HANDOFF_PATH"', '"HEAD:$HANDOFF_PATH"'),
        'skip-state-author': ('{ [ -n "$la" ] && [ -n "$me" ] && [ "$la" = "$me" ]; }', 'true'),
        'skip-state-date': ('[ "$c_ep" -gt "$t_ep" ]', 'true'),
        'branch-fallback': ('HANDOFF_REF="${ORCH_STATE_BRANCH:-}"', 'HANDOFF_REF="${ORCH_STATE_BRANCH:-main}"'),
        'path-fallback': ('exit 2;\n  }\n  _handoff=', '_paths=\'{"handoff":"\'"$REPO_ROOT"\'/HANDOFF.md"}\'\n  }\n  _handoff='),
        'branch-expression': ('g check-ref-format "$HANDOFF_REF" >/dev/null 2>&1 &&', 'true &&'),
        'manual-state': ('_paths="$(project_paths_resolve "$REPO_ROOT" 2>/dev/null)"',
                         '_paths="$(jq -n --arg handoff "$REPO_ROOT/.harness/HANDOFF.md" \'{handoff:$handoff}\')"'),
    }
    return replace(text, *edits[mutation])


def setup(world, name):
    if name not in CELLS:
        return False
    if name.startswith('station-profile-'):
        world.target = world.install
        world.cwd = world.install
        world.env.pop('ORCH_REPO_ROOT')
        world.env['ORCH_STATE_BRANCH'] = 'not-a-ref~1'
        if name == 'station-profile-empty':
            world.env['ORCH_REPO_ROOT'] = ''
        (world.install / 'harness.project.json').write_text('{invalid\n')
        world.commit(world.install)
        world.git(world.install, 'update-ref', 'refs/remotes/origin/main', 'HEAD')
        return True
    state = '.' if name == 'profile-root' else '.workflow-state' if name == 'profile-custom-state' else '.harness'
    world.profile_mode = True
    repo = world.project
    for directory in (state, '.harness/contracts', '.harness/verdicts', '.harness/registry', '.harness/fixtures'):
        (repo / directory).mkdir(parents=True, exist_ok=True)
    profile = {'schemaVersion': 1, 'repoId': 'toy262', 'language': 'bash',
               'projectLayer': {'version': '1', 'profilePath': '.harness/project-layer.json'},
               'workflowPaths': {'contracts': '.harness/contracts', 'verdicts': '.harness/verdicts',
                                 'registry': '.harness/registry', 'fixtures': '.harness/fixtures', 'state': state}}
    (repo / 'harness.project.json').write_text(json.dumps(profile) + '\n')
    (repo / '.harness/project-layer.json').write_text(json.dumps(
        {'schemaVersion': 1, 'version': '1', 'projectId': 'toy262', 'workspaceId': 'toy262'}) + '\n')
    handoff = repo / state / 'HANDOFF.md'
    if name in ('profile-main', 'profile-custom-state', 'profile-state-branch'):
        (repo / 'HANDOFF.md').unlink()
    # Main carries a plausible decoy; state-specific tests distinguish its author/date.
    handoff.write_text('main checkpoint\n')
    world.commit(repo)
    world.git(repo, 'update-ref', 'refs/remotes/origin/main', 'HEAD')
    world.env['ORCH_STATE_BRANCH'] = 'main'
    if name in ('profile-state-branch', 'profile-state-author', 'profile-state-old',
                'profile-main-decoy', 'profile-missing-file'):
        if name != 'profile-main-decoy':
            handoff.unlink()
            world.commit(repo)
            world.git(repo, 'update-ref', 'refs/remotes/origin/main', 'HEAD')
        wt = world.base / 'state-worktree'
        world.git(repo, 'worktree', 'add', '-q', '-b', 'wip/136/demo', wt)
        world.env['ORCH_STATE_BRANCH'] = 'wip/136/demo'
        target = wt / state / 'HANDOFF.md'
        if name != 'profile-missing-file':
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text('state checkpoint\n')
            world.commit(wt, author='foreign262' if name == 'profile-state-author' else 'architect',
                         when='1990-01-01T00:00:00+00:00' if name == 'profile-state-old' else '2020-02-01T00:00:00+00:00')
        # HANDOFF on main is not sufficient when a different ref is declared.
        if name == 'profile-main-decoy':
            target.unlink()
            world.commit(wt)
        world.state_wt = wt
    if name == 'profile-no-branch':
        world.env.pop('ORCH_STATE_BRANCH')
    if name == 'profile-missing-ref':
        world.env['ORCH_STATE_BRANCH'] = 'wip/136/missing'
    if name == 'profile-invalid-branch':
        world.env['ORCH_STATE_BRANCH'] = 'main~1'
    if name == 'profile-no-path':
        del profile['workflowPaths']['contracts']
        (repo / 'harness.project.json').write_text(json.dumps(profile) + '\n')
        world.commit(repo)
        world.git(repo, 'update-ref', 'refs/remotes/origin/main', 'HEAD')
    if name == 'profile-invalid':
        (repo / 'harness.project.json').write_text('{invalid\n')
        world.commit(repo)
        world.git(repo, 'update-ref', 'refs/remotes/origin/main', 'HEAD')
    if name == 'profile-state-ahead':
        world.defect(repo, 'ahead')
    if name == 'profile-state-dirty':
        world.defect(repo, 'dirty')
    return True


def expected(world):
    name = world.name
    if name not in CELLS:
        return None
    if name == 'profile-state-author':
        return 1, '', 'ОТКАЗ: HANDOFF.md изменён не этой сессией\n'
    if name == 'profile-state-old':
        return 1, '', 'ОТКАЗ: HANDOFF.md изменён до стартового следа сессии\n'
    if name == 'profile-no-branch':
        return 2, '', 'NOT_IMPLEMENTED: ORCH_STATE_BRANCH: не объявлена ветка состояния\n'
    if name == 'profile-missing-ref':
        return 2, '', 'NOT_IMPLEMENTED: ORCH_STATE_BRANCH: нет refs/heads/wip/136/missing\n'
    if name == 'profile-invalid-branch':
        return 2, '', 'NOT_IMPLEMENTED: ORCH_STATE_BRANCH: нет refs/heads/main~1\n'
    if name in ('profile-missing-file', 'profile-main-decoy'):
        return 2, '', 'NOT_IMPLEMENTED: handoff: нет refs/heads/wip/136/demo:.harness/HANDOFF.md\n'
    if name in ('profile-invalid', 'profile-no-path'):
        return 2, '', f'NOT_IMPLEMENTED: project_paths_resolve: {world.project}/harness.project.json\n'
    if name == 'profile-state-ahead':
        return 1, '', 'ОТКАЗ: HEAD расходится с origin/main\n'
    if name == 'profile-state-dirty':
        return 1, '', 'ОТКАЗ: porcelain непуст\n'
    return 0, 'ПЕРЕЗАПУСК: маркер поставлен\n', ''


def install(world, scripts, root):
    world.resolver_calls = world.base / 'resolver-calls'
    for file in ('next_id.sh', 'profile_resolver.sh'):
        shutil.copyfile(root / 'scripts' / file, scripts / file)
        (scripts / file).chmod(0o755)
    path = scripts / 'next_id.sh'
    source = path.read_text()
    anchor = 'project_paths_resolve() {\n'
    assert source.count(anchor) == 1, 'RESOLVER_WITNESS_ANCHOR'
    path.write_text(source.replace(anchor, anchor +
                    "  printf '%s\\0' \"$1\" >> " + shlex.quote(str(world.resolver_calls)) + '\n'))


def before(world):
    if hasattr(world, 'state_wt'):
        world.before_state = world.fingerprint(world.state_wt)


def after(world, errors):
    expected_calls = (str(world.project).encode() + b'\0') if getattr(world, 'profile_mode', False) else b''
    actual_calls = world.resolver_calls.read_bytes() if world.resolver_calls.exists() else b''
    if actual_calls != expected_calls:
        errors.append('SOURCE_RESOLVER')
    if hasattr(world, 'state_wt') and world.state_wt.is_dir():
        if world.fingerprint(world.state_wt) != world.before_state:
            errors.append('STATE_CHANGED')
