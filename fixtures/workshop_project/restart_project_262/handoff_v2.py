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
    'profile-literal-safe-fresh',
    'profile-literal-top-fresh', 'profile-literal-top-author',
    'profile-literal-top-old', 'profile-literal-top-missing',
    'profile-literal-glob-fresh', 'profile-literal-glob-author',
    'profile-literal-glob-old', 'profile-literal-glob-missing',
    'profile-literal-exclude-fresh', 'profile-literal-exclude-author',
    'profile-literal-exclude-old', 'profile-literal-exclude-missing',
    'profile-literal-exclude-caret-fresh', 'profile-literal-exclude-caret-author',
    'profile-literal-exclude-caret-old', 'profile-literal-exclude-caret-missing',
    'profile-literal-star-fresh', 'profile-literal-star-author',
    'profile-literal-star-old', 'profile-literal-star-missing',
    'profile-literal-question-fresh', 'profile-literal-question-author',
    'profile-literal-question-old', 'profile-literal-question-missing',
    'profile-literal-bracket-fresh', 'profile-literal-bracket-author',
    'profile-literal-bracket-old', 'profile-literal-bracket-missing',
    'profile-literal-colon-fresh', 'profile-literal-colon-author',
    'profile-literal-colon-old', 'profile-literal-colon-missing',
    'profile-literal-colon-slash-fresh', 'profile-literal-colon-slash-author',
    'profile-literal-colon-slash-old', 'profile-literal-colon-slash-missing',
    'profile-literal-embedded-colon-fresh', 'profile-literal-embedded-colon-author',
    'profile-literal-embedded-colon-old', 'profile-literal-embedded-colon-missing',
    'profile-env-glob', 'profile-env-icase', 'profile-env-literal',
    'profile-env-noglob', 'profile-env-icase-missing',
    'station-env-glob', 'station-env-icase', 'station-env-literal',
    'station-env-noglob', 'station-env-icase-missing',
    'station-env-icase-literal', 'station-env-glob-noglob', 'station-env-all',
    'station-env-literal-noglob',
    'station-explicit-env-icase-literal', 'station-explicit-env-glob-noglob',
    'station-explicit-env-all', 'station-explicit-env-literal-noglob',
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
    'pathspec-magic': ('profile-literal-top-fresh', 'profile-literal-safe-fresh'),
    'literal-tree-only': ('profile-literal-star-author', 'profile-literal-safe-fresh'),
    'literal-top-only': ('profile-literal-star-fresh', 'profile-literal-top-fresh'),
    'literal-env-unisolated': ('profile-env-glob', 'profile-env-literal'),
    'literal-env-glob-only': ('profile-env-icase', 'profile-env-glob'),
    'literal-env-tree-only': ('station-env-icase', 'station-env-literal'),
    'station-env-isolate-all': ('station-env-icase-literal', 'station-env-literal-noglob'),
    'station-env-isolate-pair': ('station-env-icase-literal', 'station-env-glob-noglob'),
    'station-env-profile-unisolated': ('profile-env-glob', 'station-env-icase-literal'),
}

# Test-only overlay on the old real door. No production file is written.
PROFILE_GATE = '[ -n "${ORCH_REPO_ROOT:-}" ] && [ "$REPO_ROOT" != "$ROOT" ] && [ -f "$REPO_ROOT/harness.project.json" ]'
BLOB = '''[ "$(g cat-file -t "$HANDOFF_REF:$HANDOFF_PATH" 2>/dev/null)" = blob ] &&
  case "$(g --literal-pathspecs ls-tree --format='%(objectmode) %(objecttype)' "$HANDOFF_REF" -- "$HANDOFF_PATH" 2>/dev/null)" in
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


def unisolated_overlay(text, replace, mutation=None):
    if '[ -f "$REPO_ROOT/HANDOFF.md" ]' not in text:
        return text  # Existing v1 git-only mutant remains unchanged.
    text = replace(text, '[ -f "$REPO_ROOT/HANDOFF.md" ] \\\n  || { printf \'NOT_IMPLEMENTED: нет HANDOFF.md\\n\' >&2; exit 2; }', SELECT)
    for field in ('an', 'ct'):
        old = f'g log -1 --format=%{field} -- HANDOFF.md'
        if old in text:
            text = replace(text, old, f'g --literal-pathspecs log -1 --format=%{field} "$HANDOFF_REF" -- "$HANDOFF_PATH"')
    if mutation is None:
        return text
    if mutation in ('pathspec-magic', 'literal-tree-only', 'literal-top-only'):
        # Production-like omissions: never alter a verdict, identity, or marker.
        commands = ('log',) if mutation == 'literal-tree-only' else ('ls-tree', 'log')
        for command in commands:
            text = text.replace('g --literal-pathspecs ' + command, 'g ' + command)
        if mutation == 'literal-top-only':
            text = replace(text, 'HANDOFF_PATH=HANDOFF.md',
                           'g_pathspec() { if [[ "$HANDOFF_PATH" == ":(top)/"* ]]; then g --literal-pathspecs "$@"; else g "$@"; fi; }\nHANDOFF_PATH=HANDOFF.md')
            for command in commands:
                text = text.replace('g ' + command, 'g_pathspec ' + command)
        return text
    if mutation.startswith('no-pathspec-'):
        fields = ('an', 'ct') if mutation.endswith('both') else ('an',) if mutation.endswith('author') else ('ct',)
        for field in fields:
            text = replace(text, f'g --literal-pathspecs log -1 --format=%{field} "$HANDOFF_REF" -- "$HANDOFF_PATH"',
                           f'g --literal-pathspecs log -1 --format=%{field} "$HANDOFF_REF"')
        return text
    if mutation == 'raw-resolve':
        for token in ('g rev-parse --verify "$HANDOFF_REF^{commit}"',
                      'g cat-file -t "$HANDOFF_REF:$HANDOFF_PATH"',
                      'g --literal-pathspecs ls-tree --format=\'%(objectmode) %(objecttype)\' "$HANDOFF_REF"',
                      'g --literal-pathspecs log -1 --format=%an "$HANDOFF_REF"', 'g --literal-pathspecs log -1 --format=%ct "$HANDOFF_REF"'):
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


def overlay(text, replace, mutation=None):
    env_mutation = mutation is not None and mutation.startswith(('literal-env-', 'station-env-'))
    text = unisolated_overlay(text, replace, None if env_mutation else mutation)
    if mutation == 'literal-env-unisolated':
        return text
    settings = 'GIT_GLOB_PATHSPECS GIT_ICASE_PATHSPECS GIT_NOGLOB_PATHSPECS GIT_LITERAL_PATHSPECS'
    if mutation == 'literal-env-glob-only':
        settings = settings.replace('GIT_ICASE_PATHSPECS ', '')
    # Subshell isolation reaches both command substitutions, not only ls-tree.
    helper = '( unset ' + settings + '; g --literal-pathspecs "$@" )'
    if mutation == 'literal-env-tree-only':
        helper = 'if [ "$1" = ls-tree ]; then ' + helper + '; else g --literal-pathspecs "$@"; fi'
    text = text.replace('g --literal-pathspecs ', 'g_literal ')
    if mutation == 'station-env-profile-unisolated':
        helper = 'g --literal-pathspecs "$@"'
    if mutation not in ('literal-env-tree-only', 'station-env-isolate-all'):
        # Station history retains BASE's Git environment, including refusals.
        station = 'g "$@"'
        if mutation == 'station-env-isolate-pair':
            station = '( unset GIT_ICASE_PATHSPECS GIT_LITERAL_PATHSPECS; g "$@" )'
        route = 'g_handoff() { if ' + PROFILE_GATE + '; then g_literal "$@"; else ' + station + '; fi; }\n'
        text = route + text.replace('g_literal log ', 'g_handoff log ')
    return 'g_literal() { ' + helper + '; }\n' + text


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


# Input vocabulary, not a path parser: the real resolver/Git judge these values.
PATHSPEC_STATES = {
    'safe': ('safe-state', 'decoy/HANDOFF.md'),
    'top': (':(top)', 'HANDOFF.md'),
    'glob': (':(glob)x', 'x/HANDOFF.md'),
    'exclude': (':!x', 'y/HANDOFF.md'),
    'exclude-caret': (':^x', 'y/HANDOFF.md'),
    'star': ('*', 'decoy/HANDOFF.md'),
    'question': ('?x', 'ax/HANDOFF.md'),
    'bracket': ('[ab]', 'a/HANDOFF.md'),
    'colon': (':state', 'state/HANDOFF.md'),
    'colon-slash': (':/state', 'state/HANDOFF.md'),
    'embedded-colon': ('a:b', 'decoy/HANDOFF.md'),
}


def setup_literal(world, name):
    key, variant = name.removeprefix('profile-literal-').rsplit('-', 1)
    state, decoy = PATHSPEC_STATES[key]
    repo = world.project
    world.profile_mode = True
    write_profile(repo, state)
    (repo / 'HANDOFF.md').unlink()
    if variant != 'missing':
        (repo / state / 'HANDOFF.md').write_text('literal checkpoint\n')
    world.commit(repo, author='foreign262' if variant == 'author' else 'architect',
                 when='1990-01-01T00:00:00+00:00' if variant == 'old' else '2020-02-01T00:00:00+00:00')
    # A later matching file must not supply the literal file's author or date.
    # In missing worlds it is foreign: no regular literal blob exists at all.
    target = repo / decoy
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text('different checkpoint, never the resolved literal\n')
    world.commit(repo, author='architect' if variant in ('author', 'old') else 'foreign262',
                 when='2020-03-01T00:00:00+00:00')
    world.git(repo, 'update-ref', 'refs/remotes/origin/main', 'HEAD')
    world.env['ORCH_STATE_BRANCH'] = 'main'


# Applied only after fixture Git operations and snapshots; clean_env stays strict.
ENV_CASES = {
    'profile-env-glob': ('profile-main', ('GIT_GLOB_PATHSPECS',)),
    'profile-env-icase': ('profile-main', ('GIT_ICASE_PATHSPECS',)),
    'profile-env-literal': ('profile-main', ('GIT_LITERAL_PATHSPECS',)),
    'profile-env-noglob': ('profile-main', ('GIT_NOGLOB_PATHSPECS',)),
    'profile-env-icase-missing': ('profile-main', ('GIT_ICASE_PATHSPECS',)),
    'station-env-glob': ('station-unset', ('GIT_GLOB_PATHSPECS',)),
    'station-env-icase': ('station-unset', ('GIT_ICASE_PATHSPECS',)),
    'station-env-literal': ('station-unset', ('GIT_LITERAL_PATHSPECS',)),
    'station-env-noglob': ('station-unset', ('GIT_NOGLOB_PATHSPECS',)),
    'station-env-icase-missing': ('station-no-handoff', ('GIT_ICASE_PATHSPECS',)),
    'station-env-icase-literal': ('station-unset', ('GIT_ICASE_PATHSPECS', 'GIT_LITERAL_PATHSPECS')),
    'station-env-glob-noglob': ('station-unset', ('GIT_GLOB_PATHSPECS', 'GIT_NOGLOB_PATHSPECS')),
    'station-env-all': ('station-unset', ('GIT_GLOB_PATHSPECS', 'GIT_ICASE_PATHSPECS',
                                          'GIT_NOGLOB_PATHSPECS', 'GIT_LITERAL_PATHSPECS')),
    'station-env-literal-noglob': ('station-unset', ('GIT_LITERAL_PATHSPECS', 'GIT_NOGLOB_PATHSPECS')),
    'station-explicit-env-icase-literal': ('station-explicit-profile', ('GIT_ICASE_PATHSPECS', 'GIT_LITERAL_PATHSPECS')),
    'station-explicit-env-glob-noglob': ('station-explicit-profile', ('GIT_GLOB_PATHSPECS', 'GIT_NOGLOB_PATHSPECS')),
    'station-explicit-env-all': ('station-explicit-profile', ('GIT_GLOB_PATHSPECS', 'GIT_ICASE_PATHSPECS',
                                                             'GIT_NOGLOB_PATHSPECS', 'GIT_LITERAL_PATHSPECS')),
    'station-explicit-env-literal-noglob': ('station-explicit-profile', ('GIT_LITERAL_PATHSPECS', 'GIT_NOGLOB_PATHSPECS')),
}
STATION_ENV_DENIALS = (
    'station-env-icase-literal', 'station-env-glob-noglob', 'station-env-all',
    'station-explicit-env-icase-literal', 'station-explicit-env-glob-noglob',
    'station-explicit-env-all',
)


def named_red(name, result):
    """New stabs must fail by the named defect, not merely return nonzero."""
    expected = {
        'pathspec-magic': (2, '', 'NOT_IMPLEMENTED: handoff: нет refs/heads/main::(top)/HANDOFF.md\n'),
        'literal-tree-only': (0, 'ПЕРЕЗАПУСК: маркер поставлен\n', ''),
        'literal-top-only': (1, '', 'ОТКАЗ: HANDOFF.md изменён не этой сессией\n'),
        'literal-env-unisolated': (2, '', 'NOT_IMPLEMENTED: handoff: нет refs/heads/main:.harness/HANDOFF.md\n'),
        'literal-env-glob-only': (2, '', 'NOT_IMPLEMENTED: handoff: нет refs/heads/main:.harness/HANDOFF.md\n'),
        'literal-env-tree-only': (2, '', 'NOT_IMPLEMENTED: нет HANDOFF.md\n'),
        'station-env-isolate-all': (0, 'ПЕРЕЗАПУСК: маркер поставлен\n', ''),
        'station-env-isolate-pair': (0, 'ПЕРЕЗАПУСК: маркер поставлен\n', ''),
        'station-env-profile-unisolated': (2, '', 'NOT_IMPLEMENTED: handoff: нет refs/heads/main:.harness/HANDOFF.md\n'),
    }
    return not result['ok'] and (name not in expected or
        (result['rc'], result['stdout'], result['stderr']) == expected[name])


def setup(world, name):
    if name not in CELLS:
        return False
    if name in ENV_CASES:
        base, settings = ENV_CASES[name]
        world.change(base)
        if name == 'profile-env-icase-missing':
            (world.project / '.harness/HANDOFF.md').unlink()
            world.commit(world.project)
            world.git(world.project, 'update-ref', 'refs/remotes/origin/main', 'HEAD')
        world.external_env = {setting: '1' for setting in settings}
        return True
    if name.startswith('profile-literal-'):
        setup_literal(world, name)
        return True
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
    if name in ENV_CASES:
        if name == 'profile-env-icase-missing':
            return 2, '', 'NOT_IMPLEMENTED: handoff: нет refs/heads/main:.harness/HANDOFF.md\n'
        if name == 'station-env-icase-missing' or name in STATION_ENV_DENIALS:
            return 2, '', 'NOT_IMPLEMENTED: нет HANDOFF.md\n'
        return 0, 'ПЕРЕЗАПУСК: маркер поставлен\n', ''
    if name.startswith('profile-literal-'):
        key, variant = name.removeprefix('profile-literal-').rsplit('-', 1)
        if variant == 'author':
            return 1, '', 'ОТКАЗ: HANDOFF.md изменён не этой сессией\n'
        if variant == 'old':
            return 1, '', 'ОТКАЗ: HANDOFF.md изменён до стартового следа сессии\n'
        if variant == 'missing':
            return 2, '', 'NOT_IMPLEMENTED: handoff: нет refs/heads/main:' + PATHSPEC_STATES[key][0] + '/HANDOFF.md\n'
        return 0, 'ПЕРЕЗАПУСК: маркер поставлен\n', ''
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
    if world.name in STATION_ENV_DENIALS:
        if world.fingerprint(world.install) != world.before_install:
            errors.append('INSTALL_CHANGED')
        if world.calls.exists():
            errors.append('DELEGATION_ON_DENIAL')
    expected_calls = (str(world.project).encode() + b'\0') if getattr(world, 'profile_mode', False) else b''
    actual_calls = world.resolver_calls.read_bytes() if world.resolver_calls.exists() else b''
    if actual_calls != expected_calls:
        errors.append('SOURCE_RESOLVER')
    if hasattr(world, 'state_wt') and world.state_wt.is_dir():
        if world.fingerprint(world.state_wt) != world.before_state:
            errors.append('STATE_CHANGED')
