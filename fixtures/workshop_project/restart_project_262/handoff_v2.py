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
    'profile-tip-author', 'profile-tip-date', 'profile-tip-foreign',
    'profile-tip-old', 'profile-alias', 'profile-trailing-slash',
    'profile-foreign-cwd', 'profile-path-characters', 'profile-remote-ref',
    'profile-sha-ref', 'profile-head-ref', 'profile-empty-branch',
    'profile-no-workflow', 'profile-unicode-branch', 'profile-tree',
    'profile-symlink', 'profile-project-scripts', 'profile-author-date-old',
    'profile-committer-date-old', 'station-explicit-profile',
    'station-explicit-invalid-profile', 'station-explicit-profile-alias',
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
    'no-pathspec-author': ('profile-tip-author', 'profile-main'),
    'no-pathspec-date': ('profile-tip-date', 'profile-main'),
    'no-pathspec-both': ('profile-tip-foreign', 'profile-main'),
    'strip-glob': ('profile-path-characters', 'profile-main'),
    'strip-raw-root': ('profile-alias', 'profile-main'),
    'resolver-cwd': ('profile-foreign-cwd', 'profile-main'),
    'gate-cwd': ('profile-foreign-cwd', 'profile-main'),
    'raw-resolve': ('profile-remote-ref', 'profile-main'),
    'explicit-profile': ('station-explicit-profile', 'station-unset'),
    'blob-e': ('profile-tree', 'profile-main'),
    'symlink-blob': ('profile-symlink', 'profile-main'),
    'resolver-project-first': ('profile-project-scripts', 'profile-main'),
    'at-for-ct': ('profile-committer-date-old', 'profile-main'),
}

# Test-only overlay on the old real door. No production file is written.
PROFILE_GATE = '[ -n "${ORCH_REPO_ROOT:-}" ] && [ "$REPO_ROOT" != "$ROOT" ] && [ -f "$REPO_ROOT/harness.project.json" ]'
BLOB = '''[ "$(g cat-file -t "$HANDOFF_REF:$HANDOFF_PATH" 2>/dev/null)" = blob ] &&
  case "$(g ls-tree --format='%(objectmode) %(objecttype)' "$HANDOFF_REF" -- "$HANDOFF_PATH")" in
    '100644 blob'|'100755 blob') true ;;
    *) false ;;
  esac || {
    printf 'NOT_IMPLEMENTED: handoff: нет %s:%s\\n' "$HANDOFF_REF" "$HANDOFF_PATH" >&2; exit 2;
  }'''
SELECT = r'''
HANDOFF_PATH=HANDOFF.md
HANDOFF_REF=HEAD
if PROFILE_GATE; then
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
  REGULAR_BLOB
else
  [ -f "$REPO_ROOT/HANDOFF.md" ] || { printf 'NOT_IMPLEMENTED: нет HANDOFF.md\n' >&2; exit 2; }
fi
'''.replace('PROFILE_GATE', PROFILE_GATE).replace('REGULAR_BLOB', BLOB)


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
    if mutation.startswith('no-pathspec-'):
        fields = ('an', 'ct') if mutation.endswith('both') else ('an',) if mutation.endswith('author') else ('ct',)
        for field in fields:
            text = replace(text, f'g log -1 --format=%{field} "$HANDOFF_REF" -- "$HANDOFF_PATH"',
                           f'g log -1 --format=%{field} "$HANDOFF_REF"')
        return text
    if mutation == 'raw-resolve':
        for token in ('g rev-parse --verify "$HANDOFF_REF^{commit}"',
                      'g cat-file -t "$HANDOFF_REF:$HANDOFF_PATH"',
                      'g ls-tree --format=\'%(objectmode) %(objecttype)\' "$HANDOFF_REF"',
                      'g log -1 --format=%an "$HANDOFF_REF"', 'g log -1 --format=%ct "$HANDOFF_REF"'):
            text = replace(text, token, token.replace('$HANDOFF_REF', '${HANDOFF_REF#refs/heads/}'))
        return text
    edits = {
        'root-handoff': ('HANDOFF_PATH="${_handoff#"$REPO_ROOT"/}"', 'HANDOFF_PATH=HANDOFF.md'),
        'guess-harness': ('HANDOFF_PATH="${_handoff#"$REPO_ROOT"/}"', 'HANDOFF_PATH=.harness/HANDOFF.md'),
        'head-author': ('--format=%an "$HANDOFF_REF"', '--format=%an HEAD'),
        'head-date': ('--format=%ct "$HANDOFF_REF"', '--format=%ct HEAD'),
        'head-file': ('\'%(objectmode) %(objecttype)\' "$HANDOFF_REF"', '\'%(objectmode) %(objecttype)\' HEAD'),
        'skip-state-author': ('{ [ -n "$la" ] && [ -n "$me" ] && [ "$la" = "$me" ]; }', 'true'),
        'skip-state-date': ('[ "$c_ep" -gt "$t_ep" ]', 'true'),
        'branch-fallback': ('HANDOFF_REF="${ORCH_STATE_BRANCH:-}"', 'HANDOFF_REF="${ORCH_STATE_BRANCH:-main}"'),
        'path-fallback': ('exit 2;\n  }\n  _handoff=', '_paths=\'{"handoff":"\'"$REPO_ROOT"\'/HANDOFF.md"}\'\n  }\n  _handoff='),
        'branch-expression': ('g check-ref-format "$HANDOFF_REF" >/dev/null 2>&1 &&', 'true &&'),
        'manual-state': ('_paths="$(project_paths_resolve "$REPO_ROOT" 2>/dev/null)"',
                         '_paths="$(jq -n --arg handoff "$REPO_ROOT/.harness/HANDOFF.md" \'{handoff:$handoff}\')"'),
        'strip-glob': ('${_handoff#"$REPO_ROOT"/}', '${_handoff#$REPO_ROOT/}'),
        'strip-raw-root': ('${_handoff#"$REPO_ROOT"/}', '${_handoff#"$ORCH_REPO_ROOT"/}'),
        'resolver-cwd': ('project_paths_resolve "$REPO_ROOT" 2>/dev/null', 'project_paths_resolve "$PWD" 2>/dev/null'),
        'gate-cwd': ('[ -f "$REPO_ROOT/harness.project.json" ]', '[ -f harness.project.json ]'),
        'explicit-profile': (' && [ "$REPO_ROOT" != "$ROOT" ]', ''),
        'blob-e': (BLOB, 'g cat-file -e "$HANDOFF_REF:$HANDOFF_PATH"'),
        'symlink-blob': ("'100644 blob'|'100755 blob'", "'100644 blob'|'100755 blob'|'120000 blob'"),
        'resolver-project-first': ('NEXT_ID_LIB=1 . "$ROOT/scripts/next_id.sh"',
                                   '_next_id="$ROOT/scripts/next_id.sh"; [ ! -f "$REPO_ROOT/scripts/next_id.sh" ] || _next_id="$REPO_ROOT/scripts/next_id.sh"; NEXT_ID_LIB=1 . "$_next_id"'),
        'at-for-ct': ('--format=%ct "$HANDOFF_REF"', '--format=%at "$HANDOFF_REF"'),
    }
    return replace(text, *edits[mutation])


def write_profile(repo, state):
    for directory in (state, '.harness/contracts', '.harness/verdicts', '.harness/registry', '.harness/fixtures'):
        (repo / directory).mkdir(parents=True, exist_ok=True)
    profile = {'schemaVersion': 1, 'repoId': 'toy262', 'language': 'bash',
               'projectLayer': {'version': '1', 'profilePath': '.harness/project-layer.json'},
               'workflowPaths': {'contracts': '.harness/contracts', 'verdicts': '.harness/verdicts',
                                 'registry': '.harness/registry', 'fixtures': '.harness/fixtures', 'state': state}}
    (repo / 'harness.project.json').write_text(json.dumps(profile) + '\n')
    (repo / '.harness/project-layer.json').write_text(json.dumps(
        {'schemaVersion': 1, 'version': '1', 'projectId': 'toy262', 'workspaceId': 'toy262'}) + '\n')
    return profile


def setup(world, name):
    if name not in CELLS:
        return False
    if name.startswith(('station-profile-', 'station-explicit-')):
        world.target = world.install
        world.cwd = world.install
        world.env.pop('ORCH_REPO_ROOT')
        if name.startswith('station-explicit-'):
            write_profile(world.install, '.')
            world.env['ORCH_REPO_ROOT'] = str(world.install)
            if name == 'station-explicit-invalid-profile':
                (world.install / 'harness.project.json').write_text('{invalid\n')
            if name == 'station-explicit-profile-alias':
                alias = world.base / 'installation alias'
                alias.symlink_to(world.install, target_is_directory=True)
                world.env['ORCH_REPO_ROOT'] = str(alias) + '/'
        else:
            world.env['ORCH_STATE_BRANCH'] = 'not-a-ref~1'
            if name == 'station-profile-empty':
                world.env['ORCH_REPO_ROOT'] = ''
            (world.install / 'harness.project.json').write_text('{invalid\n')
        world.commit(world.install)
        world.git(world.install, 'update-ref', 'refs/remotes/origin/main', 'HEAD')
        return True
    state = '.' if name in ('profile-root', 'profile-no-workflow') else '.workflow-state' if name == 'profile-custom-state' else '.harness'
    world.profile_mode = True
    repo = world.project
    profile = write_profile(repo, state)
    handoff = repo / state / 'HANDOFF.md'
    if name in ('profile-main', 'profile-custom-state', 'profile-state-branch',
                'profile-alias', 'profile-trailing-slash', 'profile-foreign-cwd',
                'profile-path-characters'):
        (repo / 'HANDOFF.md').unlink()
    handoff.write_text('main checkpoint\n')
    world.commit(repo)
    world.git(repo, 'update-ref', 'refs/remotes/origin/main', 'HEAD')
    world.env['ORCH_STATE_BRANCH'] = 'main'
    if name in ('profile-state-branch', 'profile-state-author', 'profile-state-old',
                'profile-main-decoy', 'profile-missing-file', 'profile-unicode-branch') or name.startswith('profile-tip-'):
        if name != 'profile-main-decoy':
            handoff.unlink()
            world.commit(repo)
            world.git(repo, 'update-ref', 'refs/remotes/origin/main', 'HEAD')
        wt = world.base / 'state-worktree'
        branch = 'wip/136/автор.тест' if name == 'profile-unicode-branch' else 'wip/136/demo'
        world.git(repo, 'worktree', 'add', '-q', '-b', branch, wt)
        world.env['ORCH_STATE_BRANCH'] = branch
        target = wt / state / 'HANDOFF.md'
        if name != 'profile-missing-file':
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text('state checkpoint\n')
            world.commit(wt, author='foreign262' if name in ('profile-state-author', 'profile-tip-author') else 'architect',
                         when='1990-01-01T00:00:00+00:00' if name in ('profile-state-old', 'profile-tip-date') else '2020-02-01T00:00:00+00:00')
        if name == 'profile-main-decoy':
            target.unlink()
            world.commit(wt)
        if name.startswith('profile-tip-'):
            (wt / state / 'ROADMAP.md').write_text('later commit outside HANDOFF\n')
            world.commit(wt, author='foreign262' if name == 'profile-tip-foreign' else 'architect',
                         when='1990-01-01T00:00:00+00:00' if name == 'profile-tip-old' else '2020-03-01T00:00:00+00:00')
        world.state_wt = wt
    if name == 'profile-no-branch':
        world.env.pop('ORCH_STATE_BRANCH')
    if name == 'profile-empty-branch':
        world.env['ORCH_STATE_BRANCH'] = ''
    if name == 'profile-missing-ref':
        world.env['ORCH_STATE_BRANCH'] = 'wip/136/missing'
    if name == 'profile-invalid-branch':
        world.env['ORCH_STATE_BRANCH'] = 'main~1'
    if name in ('profile-remote-ref', 'profile-sha-ref', 'profile-head-ref'):
        world.env['ORCH_STATE_BRANCH'] = {'profile-remote-ref': 'origin/main',
                                         'profile-sha-ref': world.git(repo, 'rev-parse', 'HEAD').strip(),
                                         'profile-head-ref': 'HEAD'}[name]
    if name == 'profile-alias':
        alias = world.base / 'profile alias'
        alias.symlink_to(repo, target_is_directory=True)
        world.env['ORCH_REPO_ROOT'] = str(alias)
    if name == 'profile-trailing-slash':
        world.env['ORCH_REPO_ROOT'] += '/'
    if name == 'profile-foreign-cwd':
        world.cwd = world.install
    if name in ('profile-invalid', 'profile-no-path', 'profile-no-workflow', 'profile-tree',
                'profile-symlink', 'profile-project-scripts'):
        if name == 'profile-invalid':
            (repo / 'harness.project.json').write_text('{invalid\n')
        elif name in ('profile-no-path', 'profile-no-workflow'):
            if name == 'profile-no-path':
                del profile['workflowPaths']['contracts']
            else:
                del profile['workflowPaths']
            (repo / 'harness.project.json').write_text(json.dumps(profile) + '\n')
        elif name in ('profile-tree', 'profile-symlink'):
            handoff.unlink()
            if name == 'profile-tree':
                handoff.mkdir()
                (handoff / 'child').write_text('not a blob\n')
            else:
                handoff.symlink_to('../HANDOFF.md')
        else:
            trap = 'printf PROJECT_CODE_EXECUTED >> ' + shlex.quote(str(world.resolver_calls)) + '\n'
            (repo / 'scripts/next_id.sh').write_text(trap + '. ' + shlex.quote(str(world.install / 'scripts/next_id.sh')) + '\n')
            (repo / 'scripts/profile_resolver.sh').write_text(trap + 'return 0\n')
        world.commit(repo)
        world.git(repo, 'update-ref', 'refs/remotes/origin/main', 'HEAD')
    if name in ('profile-author-date-old', 'profile-committer-date-old'):
        world.git(repo, 'commit', '--amend', '--no-edit', '--date=' + (
            '1990-01-01T00:00:00+00:00' if name == 'profile-author-date-old' else '2020-02-01T00:00:00+00:00'),
            when='1990-01-01T00:00:00+00:00' if name == 'profile-committer-date-old' else '2020-02-01T00:00:00+00:00')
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
    if name in ('profile-state-author', 'profile-tip-author'):
        return 1, '', 'ОТКАЗ: HANDOFF.md изменён не этой сессией\n'
    if name in ('profile-state-old', 'profile-tip-date', 'profile-committer-date-old'):
        return 1, '', 'ОТКАЗ: HANDOFF.md изменён до стартового следа сессии\n'
    if name in ('profile-no-branch', 'profile-empty-branch'):
        return 2, '', 'NOT_IMPLEMENTED: ORCH_STATE_BRANCH: не объявлена ветка состояния\n'
    if name in ('profile-missing-ref', 'profile-invalid-branch', 'profile-remote-ref', 'profile-sha-ref', 'profile-head-ref'):
        return 2, '', 'NOT_IMPLEMENTED: ORCH_STATE_BRANCH: нет refs/heads/' + world.env['ORCH_STATE_BRANCH'] + '\n'
    if name in ('profile-missing-file', 'profile-main-decoy'):
        return 2, '', 'NOT_IMPLEMENTED: handoff: нет refs/heads/wip/136/demo:.harness/HANDOFF.md\n'
    if name in ('profile-tree', 'profile-symlink'):
        return 2, '', 'NOT_IMPLEMENTED: handoff: нет refs/heads/main:.harness/HANDOFF.md\n'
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
