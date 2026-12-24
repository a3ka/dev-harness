"""Literal oracle and executable mutation bindings; contract freezes invariants only."""
BASE = 'f4d9bb49b57eb255a34046098e7dd03491d3103e'
CANON_PATH = 'scripts/qualified_runners_259/contexts/complior-back-ci.yml'
COMMAND = 'npm ci --ignore-scripts --no-audit --no-fund'
DOORS = ('shell', 'lib')
# (payload, lane exit, done exit). Installation failure is observed separately.
CASES = {
    'canon': ('clean', 0, 0),
    'clean': ('clean', 0, 0),
    'lane-failure': ('clean', 7, 1),
    'binding-gyp': ('binding-gyp', 7, 1),
    'script-shell': ('script-shell', 7, 1),
    'dependency-postinstall': ('dependency', 7, 1),
    'workspace-lifecycle': ('workspace', 7, 1),
    'env-false': ('dependency', 7, 1),
    'binding-gyp-pass': ('binding-gyp', 0, 0),
    'script-shell-pass': ('script-shell', 0, 0),
    'dependency-postinstall-pass': ('dependency', 0, 0),
    'workspace-lifecycle-pass': ('workspace', 0, 0),
    'env-false-pass': ('dependency', 0, 0),
    'prefix-failure': ('broken-lock', None, 1),
    'unknown-runner': ('clean', 0, 1),
    'candidate-no-flag': ('clean', 0, 1),
    'candidate-install': ('clean', 0, 1),
    'candidate-separator': ('clean', 0, 1),
    'root-hook-defense': ('root-hook', 0, 1),
    'yaml-equivalent': ('clean', 0, 0),
}
# Mutation -> (addressed cells, unaffected honest neighbor), on each public CLI.
LINKS = {
    'no-flag': (('canon', 'binding-gyp', 'script-shell', 'dependency-postinstall',
                 'workspace-lifecycle'), 'unknown-runner'),
    'shell-only': (('lib/canon',), 'unknown-runner'),
    'lib-only': (('shell/canon',), 'unknown-runner'),
    'after-separator': (('canon',), 'unknown-runner'),
    'npm-install': (('canon',), 'unknown-runner'),
    'env-override': (('env-false',), 'unknown-runner'),
    'swallow-rc': (('prefix-failure',), 'unknown-runner'),
}
import canon
CASES.update({case: ('clean', 0, 0) for case in canon.CASES})
LINKS.update(canon.links())
CELLS = tuple(door + '/' + case for door in DOORS for case in CASES)
# The historical canon lacks the flag. Negative candidates are compared against
# the new canon too: the old command is intentionally no longer qualified.
BEFORE_RED = frozenset(door + '/' + case for door in DOORS for case in (
    'canon', 'binding-gyp', 'script-shell', 'dependency-postinstall',
    'workspace-lifecycle', 'env-false', 'candidate-no-flag', 'root-hook-defense',
    'binding-gyp-pass', 'script-shell-pass', 'dependency-postinstall-pass',
    'workspace-lifecycle-pass', 'env-false-pass'))
BEFORE_RED |= frozenset(door + '/' + case for door in DOORS for case in canon.CASES
                        if not case.startswith('canon-manifest'))


def mutation_command(mutation, door):
    if mutation == 'no-flag' or mutation == 'shell-only' and door == 'lib' or mutation == 'lib-only' and door == 'shell':
        return 'npm ci --no-audit --no-fund'
    if mutation == 'after-separator':
        return 'npm ci --no-audit --no-fund -- --ignore-scripts'
    if mutation == 'npm-install':
        return 'npm install --ignore-scripts --no-audit --no-fund'
    if mutation == 'env-override':
        return 'npm_config_ignore_scripts=false npm ci --no-audit --no-fund'
    if mutation == 'swallow-rc':
        return COMMAND + ' || true'
    return COMMAND


def addresses(names):
    return tuple(name if '/' in name else door + '/' + name
                 for name in names for door in (DOORS if '/' not in name else ('',)))
