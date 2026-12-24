"""Literal outcomes; mutation bindings are executable data, never contract prose."""
CASES = {
    'merged-safe': (0, 'FAST\n', ''),
    'merged-later-main': (0, 'FAST\n', ''),
    'merged-ancestor-second': (0, 'FAST\n', ''),
    'protected-head': (1, '', 'PROTECTED_PATH: "secure/key.js"\n'),
    'judge-admit-on-merge-not-head': (1, '', 'PROTECTED_PATH: "secure/key.js"\n'),
    # И3 checks M with the unchanged scope(B,M): malformed JSON on its
    # head side has the inherited profile.head reason, not refs.base.
    'judge-merge-policy-not-read': (2, '', 'NOT_DETERMINED: profile.head\n'),
    'evil-merge': (1, '', 'PROTECTED_PATH: "secure/key.js"\n'),
    'evil-policy': (1, '', 'PROTECTED_PATH: "harness.project.json"\n'),
    'policy-removal': (1, '', 'PROTECTED_PATH: "harness.project.json"\n'),
    'ff': (2, '', 'NOT_DETERMINED: refs.base:judge-no-merge\n'),
    'judge-ff-later-merge-protected': (2, '', 'NOT_DETERMINED: refs.base:judge-no-merge\n'),
    'judge-ff-later-merge-safe': (2, '', 'NOT_DETERMINED: refs.base:judge-no-merge\n'),
    'judge-ff-later-merge-honest': (0, 'FAST\n', ''),
    'judge-ff-later-merge-y-from-b': (2, '', 'NOT_DETERMINED: refs.base:judge-no-merge\n'),
    'rebase': (2, '', 'NOT_DETERMINED: refs.base:judge-unreachable\n'),
    'octopus': (2, '', 'NOT_DETERMINED: refs.base:judge-octopus\n'),
    'ambiguous': (2, '', 'NOT_DETERMINED: refs.base:judge-ambiguous\n'),
    'unreachable': (2, '', 'NOT_DETERMINED: refs.base:judge-unreachable\n'),
    'base-not-ancestor': (2, '', 'NOT_DETERMINED: refs.base:judge-base\n'),
    'off-mainline': (2, '', 'NOT_DETERMINED: refs.base:judge-mainline\n'),
    'worker-merged': (2, '', 'NOT_DETERMINED: refs.base\n'),
    'unmerged-safe': (0, 'FAST\n', ''),
    'unmerged-protected': (1, '', 'PROTECTED_PATH: "secure/key.js"\n'),
    'scope-merged': (2, '', 'NOT_DETERMINED: refs.base\n'),
    'scope-safe': (0, 'FAST_TRACK_SCOPE 0\n', ''),
    'scope-empty': (0, 'FAST_TRACK_SCOPE 0\n', ''),
    'scope-protected': (1, '', 'PROTECTED_PATH: "secure/key.js"\n'),
    'poison-author-base': (1, '', 'PROTECTED_PATH: "secure/key.js"\n'),
    'poison-card-base': (1, '', 'PROTECTED_PATH: "secure/key.js"\n'),
    'poison-worker-origin': (1, '', 'PROTECTED_PATH: "secure/key.js"\n'),
    'object-mismatch': (2, '', 'NOT_DETERMINED: refs.base:judge-head\n'),
    'gc-fallback': (2, '', 'NOT_DETERMINED: refs.base:judge-head\n'),
    'case-sensitive': (0, 'FAST\n', ''),
    'safe-symlink': (2, '', 'NOT_DETERMINED: "app/link"\n'),
    'safe-gitlink': (2, '', 'NOT_DETERMINED: "app/submodule"\n'),
    'builtin': (1, '', 'PROTECTED_PATH: "AGENTS.md"\n'),
    'empty-merged': (0, 'FAST\n', ''),
    'future-tags': (0, 'FAST\n', ''),
}
# These two addressed cells extend the catalog by two; stabs additionally
# exercise both object/branch variants for each new counterexample.
SINGLE_VARIANT_CASES = ('judge-admit-on-merge-not-head', 'judge-merge-policy-not-read')
CELLS = tuple(f'{name}/{variant}' for name in CASES
              for variant in (('alpha',) if name in SINGLE_VARIANT_CASES else ('alpha', 'beta')))
BEFORE_RED = {cell for cell in CELLS if cell.split('/')[0] not in {
    'worker-merged', 'unmerged-safe', 'unmerged-protected', 'scope-merged',
    'scope-safe', 'scope-empty', 'scope-protected'}}
LINKS = {
    'always-admit': ('protected-head', 'merged-safe'),
    'tip-without-ancestor': ('evil-merge', 'merged-safe'),
    'author-base': ('poison-author-base', 'merged-safe'),
    'head-only': ('evil-merge', 'merged-safe'),
    'accept-ff': ('ff', 'merged-safe'),
    'worker-too': ('worker-merged', 'merged-safe'),
    'worker-origin': ('poison-worker-origin', 'merged-safe'),
    'ignore-object': ('object-mismatch', 'merged-safe'),
    'first-candidate': ('ambiguous', 'merged-safe'),
    'ignore-mainline': ('off-mainline', 'merged-safe'),
    'admit-on-merge': ('judge-admit-on-merge-not-head', 'merged-safe'),
    'merge-policy-skip': ('judge-merge-policy-not-read', 'merged-safe'),
    'accept-preexisting-head': ('judge-ff-later-merge-protected', 'judge-ff-later-merge-honest'),
}
