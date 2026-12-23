"""Literal publication outcomes, fixed before running the subject (contract 270)."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Case:
    layout: str
    extras: tuple = ()
    outcome: str = 'publish'
    change: str = ''
    fault: str = ''


CASES = {
    'station-layout': Case('station'),
    'project-layout': Case('project'),
    'sibling-product-dir': Case('project', ('product-dir',)),
    'sibling-other-number': Case('project', ('other-number',)),
    'sibling-extension': Case('project', ('extension',)),
    'sibling-nested-number': Case('project', ('nested-number',)),
    'station-priority': Case('both', change='project-fail'),
    'station-invalid-no-fallback': Case('both', outcome='count-2', change='duplicate'),
    'empty-both': Case('empty', outcome='count-0'),
    'station-draft-priority': Case('both', outcome='count-0', change='draft-only'),
    'station-with-draft': Case('station', ('draft',)),
    'project-with-draft': Case('project', ('draft',)),
    'station-duplicate': Case('station', outcome='count-2', change='duplicate'),
    'project-duplicate': Case('project', outcome='count-2', change='duplicate'),
    'station-stale-blob': Case('station', outcome='blob', change='stale'),
    'project-stale-blob': Case('project', outcome='blob', change='stale'),
    'station-no-verdict': Case('station', outcome='verdict', change='missing-verdict'),
    'project-no-verdict': Case('project', outcome='verdict', change='missing-verdict'),
    'late-verdict-fail': Case('project', outcome='late-verdict', change='late-fail'),
    'unreadable-main': Case('project', outcome='main', change='no-main'),
    'ls-tree-error': Case('project', outcome='tree-station', fault='all'),
    'ls-tree-station-first-fail/both-layouts': Case('both', outcome='tree-station', change='station-fail', fault='station-first'),
    'ls-tree-station-first-fail/project-only': Case('project', outcome='tree-station', fault='station-first'),
    'ls-tree-project-fail': Case('project', outcome='tree-project', fault='project'),
    'station-fail-no-fallback': Case('both', outcome='station-verdict', change='station-fail'),
    'project-future-tags': Case('project', change='future-tags'),
}
# Both supported dirs, independent numbers/versions and non-ASCII basename.
VARIANTS = {
    'contracts': ('contracts', '172', 1, 'text'),
    'plans': ('plans', '583', 2, 'текст'),
}
CELLS = tuple(f'{name}/{variant}' for name in CASES for variant in VARIANTS)
FAULT_RED = frozenset(f'{name}/{variant}' for name in (
    'ls-tree-error', 'ls-tree-station-first-fail/both-layouts',
    'ls-tree-station-first-fail/project-only', 'ls-tree-project-fail')
    for variant in VARIANTS)
BEFORE_RED = FAULT_RED | frozenset(f'{name}/{variant}' for name in (
    'sibling-product-dir', 'sibling-other-number', 'sibling-extension',
    'sibling-nested-number') for variant in VARIANTS)
