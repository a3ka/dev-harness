"""Literal outcomes and code-only addressed stub bindings (Н-39)."""
CASES = {
    'real-workflow-projection': 0, 'yaml-equivalent': 0,
    'explicit-head-expression': 0, 'push-only': 0,
    'foreign-job': 0, 'after-target': 0, 'pr-absent': 0,
    'env-job': 1, 'env-target': 1, 'runs-on': 1, 'services-missing': 1,
    'service-image': 1, 'extra-prefix': 1, 'missing-prefix': 1,
    'action-unknown': 1, 'action-tag': 1, 'action-parameters': 1,
    'unknown-workflow-key': 1, 'unknown-job-key': 1, 'unknown-target-key': 1,
    'runner-blob': 1, 'lane-other': 1, 'ref-branch': 1, 'ref-other-sha': 1,
    'base-not-ancestor': 1, 'base-unreachable': 1,
    'log-head-other': 1, 'log-two-heads': 1, 'log-empty': 1,
    'log-truncated': 1, 'log-unavailable': 1, 'log-gone': 1,
    'log-merge-mismatch': 1, 'log-pr-other': 1, 'log-fetch-extra': 1,
    'log-other-step': 1, 'log-other-job': 1, 'log-other-run': 1,
    'log-checkout-pr-other': 1, 'log-other-attempt': 1,
    'run-head-other': 1, 'push-head-other': 1, 'push-on-mixed-trigger': 1,
    'step-failure': 1, 'step-skipped': 1, 'split-run-proof': 1,
    'test-argv-not-two': 1,
    'lifecycle-no-scripts': 0, 'lifecycle-tests-only': 0, 'lifecycle-nested-unused': 0,
    'lifecycle-preinstall-hook-runner': 1, 'lifecycle-install-hook-runner': 1,
    'lifecycle-postinstall-hook-runner': 1, 'lifecycle-prepublish-hook-runner': 1,
    'lifecycle-preprepare-hook-runner': 1, 'lifecycle-prepare-hook-runner': 1,
    'lifecycle-postprepare-hook-runner': 1,
    'lifecycle-predependencies-hook-runner': 1, 'lifecycle-dependencies-hook-runner': 1,
    'lifecycle-postdependencies-hook-runner': 1,
    'witness-job-split': 1, 'witness-run-job-split': 1,
    'witness-foreign-run-unavailable': 0, 'witness-foreign-run-irrelevant': 0,
}
REASONS = {name: 'CONTEXT_NOT_QUALIFIED' for name in (
    'env-job', 'env-target', 'runs-on', 'services-missing', 'service-image',
    'extra-prefix', 'missing-prefix', 'action-unknown', 'action-tag',
    'action-parameters', 'unknown-workflow-key', 'unknown-job-key',
    'unknown-target-key', 'ref-branch', 'ref-other-sha')}
REASONS.update({name: 'CHECKOUT_MERGE_REF_UNPROVEN' for name in (
    'base-unreachable', 'run-head-other', 'push-head-other',
    'push-on-mixed-trigger', 'log-other-run', 'log-other-attempt')})
REASONS['base-not-ancestor'] = 'CHECKOUT_MERGE_REF_BASE_NOT_ANCESTOR'
REASONS.update({name: 'CHECKOUT_MERGE_REF_LOG_UNAVAILABLE' for name in (
    'log-unavailable', 'log-gone', 'log-other-job')})
REASONS.update({name: 'CHECKOUT_MERGE_REF_LOG_FORMAT' for name in (
    'log-head-other', 'log-two-heads', 'log-empty', 'log-truncated',
    'log-merge-mismatch', 'log-pr-other', 'log-checkout-pr-other',
    'log-fetch-extra', 'log-other-step')})
REASONS.update({name: 'CONTEXT_NOT_QUALIFIED' for name in CASES
                if name.startswith('lifecycle-') and name.endswith('-hook-runner')})
BEFORE_RED = frozenset(door + '/' + name for door in ('shell', 'lib') for name in CASES
                       if name in ('lifecycle-predependencies-hook-runner',
                                   'lifecycle-dependencies-hook-runner',
                                   'lifecycle-postdependencies-hook-runner'))
LINKS = {
    'allow-all': ('env-job', 'real-workflow-projection'),
    'ignore-runner': ('runner-blob', 'real-workflow-projection'),
    'ignore-ref': ('ref-branch', 'explicit-head-expression'),
    'ignore-step': ('step-failure', 'real-workflow-projection'),
    'ignore-base': ('base-not-ancestor', 'real-workflow-projection'),
    'other-step': ('log-other-step', 'real-workflow-projection'),
    'checkout-pr-number-skip': ('log-checkout-pr-other', 'real-workflow-projection'),
    'run-attempt-skip': ('log-other-attempt', 'real-workflow-projection'),
    'lifecycle-skip': ('lifecycle-install-hook-runner', 'lifecycle-tests-only'),
    'lifecycle-install-only': ('lifecycle-postinstall-hook-runner', 'lifecycle-tests-only'),
    'lifecycle-dependencies-skip': (('lifecycle-predependencies-hook-runner',
                                     'lifecycle-dependencies-hook-runner',
                                     'lifecycle-postdependencies-hook-runner'), 'lifecycle-tests-only'),
    'witness-run-skip': ('witness-foreign-run-unavailable', 'witness-foreign-run-irrelevant'),
    'witness-job-skip': ('witness-job-split', 'real-workflow-projection'),
    'witness-both-skip': ('witness-run-job-split', 'real-workflow-projection'),
}
HISTORICAL = ('271',)
