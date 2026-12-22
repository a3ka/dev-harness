#!/usr/bin/env python3
"""Literal public observations; links to deceptive subjects live in reference.py."""
CHARTER = {
    'd7-boundary': ('d7_kesh_linii', 'full', 1),
    'foreign-after-base': ('d0_chistoe', 'incr', 1),
    'foreign-clean': ('d0_chistoe', 'incr', 0),
    'foreign-clean-renamed': ('d0_chistoe', 'incr', 0),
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
LANE = {'timeout': ('legkij', 'sleep 3', 124),
        'lane-success': ('legkij', 'printf executed', 0),
        'lane-refusal': ('legkij', 'exit 7', 7),
        'heavy-unlimited': ('step', 'sleep 2; printf executed', 0),
        'timeout-selftest': ('legkij', 'sleep 3', 124)}
LIBRARY = tuple('library-' + name for name in ('check_charter', 'check_zones', 'check_ids', 'check_protected'))
CELLS = tuple(CHARTER) + tuple(LANE) + LIBRARY + ('cache-start-head',)
BEFORE_RED = {'foreign-after-base', 'foreign-clean', 'foreign-clean-renamed', 'timeout', 'timeout-selftest', *LIBRARY}
