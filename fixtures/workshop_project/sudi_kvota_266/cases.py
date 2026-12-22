"""266: literal outcomes fixed before the subject; bindings are code, not prose."""
JUDGES = {'adversary': ('advisor', 'gpt-terra', 'glm'),
          'critic': ('apex-sol', 'gpt-terra', 'glm'),
          'critic-sol': ('apex-sol', 'gpt-terra', 'glm'),
          'reviewer': ('audit', 'opus', 'gpt-sol'),
          'arbiter': ('plan', 'gpt-astra', 'fable')}
CASES = {}
for role, (tier, primary, fallback) in JUDGES.items():
    for variant, modes, status, trace, receipt in (
        ('healthy', {}, 'completed', (primary,), None),
        ('within-tier', {primary: 'quota'}, 'completed', (primary, fallback), None),
        ('exhausted', {primary: 'quota', fallback: 'quota'}, 'failed', (primary, fallback),
         {'reason': 'TIER_QUOTA_EXHAUSTED', 'tier': tier, 'role': role, 'retryAfterMs': '31561000'}),
        ('not-quota', {primary: 'validation'}, 'completed', (primary, fallback), None),
    ):
        CASES[role + '/' + variant] = dict(role=role, modes=modes, status=status, trace=trace, receipt=receipt)

CASES.update({
    'adversary/parent-sonnet': dict(CASES['adversary/exhausted'], parent='sonnet'),
    'adversary/parent-opus': dict(CASES['adversary/exhausted'], parent='opus'),
    'adversary/reset-unknown': dict(CASES['adversary/exhausted'],
        modes={'gpt-terra': 'quota-unknown', 'glm': 'quota-unknown'}, max_requests=12,
        receipt={'reason': 'TIER_QUOTA_EXHAUSTED', 'tier': 'advisor', 'role': 'adversary', 'retryAfterMs': 'unknown'}),
    'adversary/manual-fallback': dict(role='adversary', modes={'gpt-terra': 'quota'},
        auto_fallback=False, status='failed', trace=('gpt-terra',),
        receipt={'reason': 'TIER_QUOTA_EXHAUSTED', 'tier': 'advisor', 'role': 'adversary', 'retryAfterMs': '31561000'}),
    'adversary/null-fallback': dict(CASES['adversary/exhausted'], auto_fallback=None,
        modes={'gpt-terra': 'quota'}, trace=('gpt-terra',)),
    'adversary/assigned-other': dict(role='adversary', assigned='opus', modes={},
        status='completed', trace=('opus',), receipt=None),
    'adversary/assigned-exhausted': dict(role='adversary', assigned='glm', modes={'glm': 'quota'},
        status='failed', trace=('glm',),
        receipt={'reason': 'TIER_QUOTA_EXHAUSTED', 'tier': 'advisor', 'role': 'adversary', 'retryAfterMs': '31561000'}),
    'adversary/assigned-outside-quota': dict(role='adversary', assigned='opus', modes={'opus': 'quota'},
        status='failed', trace=('opus',), receipt=None),
    # 400 is not quota exhaustion, even when the next permitted model returns 429.
    'adversary/validation-then-quota': dict(role='adversary',
        modes={'gpt-terra': 'validation', 'glm': 'quota'}, status='completed',
        trace=('gpt-terra', 'glm', 'sonnet'), receipt=None),
    'adversary/effort-exhausted': dict(CASES['adversary/exhausted'], role_effort='high'),
    'architect/healthy': dict(role='architect', modes={}, status='completed', trace=('gpt-sol',), receipt=None),
    'architect/within-tier': dict(role='architect', modes={'gpt-sol': 'quota'},
        status='completed', trace=('gpt-sol', 'glm'), receipt=None),
    'architect/legacy-cascade': dict(role='architect', modes={'gpt-sol': 'quota', 'glm': 'quota'},
        status='completed', trace=('gpt-sol', 'glm', 'sonnet'), receipt=None),
    'implementer-glm/legacy-cascade': dict(role='implementer-glm', modes={'glm': 'quota'},
        status='completed', trace=('glm', 'sonnet'), receipt=None),
    'orchestrator/healthy': dict(role='orchestrator', parent='sonnet', modes={}, status='completed', trace=('sonnet',), receipt=None),
    'protected-sources': dict(kind='protected'),
    'gate/allowed-fallback': dict(kind='gate', family='glm', expected_rc=0),
    'gate/denied-sonnet': dict(kind='gate', family='sonnet', expected_rc=1),
})

# Each mutation deletes a property in the actual executable control. A named red
# and a surviving equivalent neighbour must both be observed on real omp.
STABS = {
    'no-stop': ('adversary/exhausted', 'adversary/healthy'),
    'early-stop': ('adversary/within-tier', 'adversary/healthy'),
    'generic-marker': ('adversary/exhausted', 'adversary/healthy'),
    'no-reset': ('adversary/exhausted', 'adversary/within-tier'),
    'wrong-role': ('reviewer/exhausted', 'reviewer/within-tier'),
    'all-roles': ('architect/legacy-cascade', 'architect/within-tier'),
    'marker-on-400': ('adversary/not-quota', 'adversary/healthy'),
    'config-route': ('protected-sources', 'gate/allowed-fallback'),
    'metadata-primary': ('adversary/effort-exhausted', 'adversary/healthy'),
    'tier-primary': ('adversary/assigned-exhausted', 'adversary/assigned-other'),
    'no-status': ('adversary/validation-then-quota', 'adversary/not-quota'),
}
