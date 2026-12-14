"""Each invariant mutation is bound to an observable input and honest neighbor."""
LINKS = {
    'always-green': ('scope-protected', 'scope-safe'),
    'ignore-space': ('scope-space', 'scope-safe'),
    'ignore-leading-dash': ('scope-dash', 'scope-safe'),
    'ignore-deletion': ('scope-delete', 'scope-safe'),
    'ignore-rename-source': ('scope-rename-out', 'scope-rename-in'),
    'empty-policy': ('scope-empty-policy', 'scope-safe'),
    'no-review': ('done-no-review', 'done-green'),
    'stale-review': ('done-stale-review', 'done-green'),
    'free-text-class': ('done-quoted-class', 'done-green')
}
