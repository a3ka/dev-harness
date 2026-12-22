#!/usr/bin/env python3
"""Literal public observations; deceptive subjects are linked only in reference.py."""
CHARTER = {
    'd7-boundary': ('d7_kesh_linii', 'incr', 1),
    'foreign-after-base': ('d0_chistoe', 'incr', 1),
    'foreign-clean': ('d0_chistoe', 'incr', 0),
    'foreign-clean-renamed': ('d0_chistoe', 'incr', 0),
    'foreign-legal-prefix': ('d2_merge', 'incr', 0),
    'foreign-legal-after-base': ('d2_merge', 'incr', 1),
    'ahead-violation': ('d7_kesh_linii', 'incr', 1),
    'ahead-clean': ('d0_chistoe', 'incr', 0),
    'unrelated-violation': ('d8_kesh_valid', 'full', 1),
    'unrelated-clean': ('d0_chistoe', 'full', 0),
    'missing-object': ('d8_kesh_valid', 'full', 1),
    'missing-cache': ('d0_chistoe', 'full', 0),
    'corrupt-cache': ('d0_chistoe', 'corrupt', 1),
    'd8-valid': ('d8_kesh_valid', 'incr', 1),
    'ancestor-advanced': ('d0_chistoe', 'incr', 0),
    'ancestor-violation': ('d0_chistoe', 'incr', 1),
    'd9-per-document': ('d9_bokovaja_zamorozka', 'incr', 1),
}
LANE = {'timeout': ('legkij', 'touch started; sleep 3', 124),
        'lane-success': ('legkij', 'touch started; printf executed', 0),
        'lane-refusal': ('legkij', 'touch started; exit 7', 7),
        'lane-status-137': ('legkij', 'touch started; exit 137', 137),
        'heavy-unlimited': ('step', 'touch started; sleep 2; printf executed', 0),
        'timeout-selftest': ('legkij', 'touch started; sleep 3', 124),
        'timeout-kill': ('legkij', "touch started; trap '' TERM; sleep 30", 124),
        'timeout-config-zero': ('legkij', 'touch started; printf executed', 1),
        'timeout-config-negative': ('legkij', 'touch started; printf executed', 1),
        'timeout-config-text': ('legkij', 'touch started; printf executed', 1),
        'timeout-config-value': ('legkij', 'touch started; sleep 2; printf executed', 0),
        'timeout-config-canonical': ('legkij', 'touch started; printf executed', 0)}
LIMITS = {'timeout-config-zero': '0', 'timeout-config-negative': '-1',
          'timeout-config-text': 'abc', 'timeout-config-value': '3',
          'timeout-config-canonical': '2'}
# Fixture facts, not a second implementation of the certificate predicate.
FULL_DOCUMENTS = {'d7-boundary': ('plans/001-p.md',),
                  'ahead-violation': ('plans/001-p.md',),
                  'foreign-legal-prefix': ('AGENTS.md',),
                  'foreign-legal-after-base': ('AGENTS.md',),
                  'd9-per-document': ('plans/001-p.md',)}
LIBRARY = tuple('library-' + name for name in ('check_charter', 'check_zones', 'check_ids', 'check_protected'))
CONSUMERS = {name + '-' + state: (name, state == 'violation')
             for name in ('check_zones', 'check_ids', 'check_protected')
             for state in ('violation', 'clean')}
CELLS = tuple(CHARTER) + tuple(LANE) + LIBRARY + tuple(CONSUMERS) + ('cache-start-head', 'pr-cache-independent')
BEFORE_RED = {'d7-boundary', 'foreign-after-base', 'foreign-clean', 'foreign-clean-renamed',
              'foreign-legal-prefix', 'foreign-legal-after-base', 'ahead-violation', 'ahead-clean',
              'timeout', 'timeout-selftest', 'timeout-kill', 'timeout-config-zero',
              'timeout-config-negative', 'timeout-config-text', 'library-check_charter'}
