"""Н-39: адресные связи живут в коде; у каждого дефекта свой честный сосед."""
LINKS = {
    'exists-only': ('shell/fail', 'shell/verdict-descendant'),
    'no-object': ('shell/nonancestor', 'shell/verdict-descendant'),
    'equal-only': ('shell/verdict-descendant', 'shell/approved-no-verdict'),
    'any-tail': ('shell/tail-code', 'shell/verdict-descendant'),
    'first-accept': ('shell/late-fail', 'shell/verdict-descendant'),
    'any-role': ('shell/role-adversary', 'shell/verdict-descendant'),
    'foreign-record-role': ('shell/record-role-critic', 'shell/empty-reviews'),
    'untracked': ('shell/untracked', 'shell/verdict-descendant'),
    'self-author': ('shell/self-author', 'shell/verdict-descendant'),
    'require-approved': ('shell/empty-reviews', 'shell/verdict-descendant'),
    'swallow-unknown': ('shell/unknown-object', 'shell/verdict-descendant'),
    'writes-register': ('shell/verdict-descendant', 'shell/fail'),
}
