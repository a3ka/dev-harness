#!/usr/bin/env python3
"""Literal public observations; deceptive subjects are linked only in reference.py."""
CHARTER = {
    'd7-boundary': ('d7_kesh_linii', 'incr', 1),
    'foreign-after-base': ('d0_chistoe', 'incr', 1),
    'foreign-clean': ('d0_chistoe', 'incr', 0),
    'foreign-clean-renamed': ('d0_chistoe', 'incr', 0),
    'foreign-legal-prefix': ('d2_merge', 'incr', 0),
    'foreign-legal-after-base': ('d2_merge', 'incr', 1),
    'cert-boundary-event-after-B-narrows': ('after-B', 'incr', 0),
    'foreign-cache-landmerge-in-S-B': ('landmerge', 'certificate', 1),
    'cert-single-enumeration': ('landmerge', 'certificate', 1),
    'cert-ancestry-failclosed-any': ('landmerge', 'certificate', 1),
    'cert-ancestry-failclosed-S': ('landmerge', 'certificate', 1),
    'cert-ancestry-failclosed-B': ('landmerge', 'certificate', 1),
    'cert-index-unreadable': ('landmerge', 'certificate', 1),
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
        'lane-nested-timeout-137': ('legkij', "touch started; timeout --verbose --kill-after=0.2s 0.2s bash -c 'trap \"\" TERM; sleep 4'", 137),
        'lane-fake-escalation-stderr': ('legkij', "touch started; printf 'timeout: sending signal KILL to command example\\n' >&2; exit 137", 137),
        'heavy-unlimited': ('step', 'touch started; sleep 2; printf executed', 0),
        'lane-own-rc124-not-escalation': ('legkij', 'touch started; exit 124', 124),
        'timeout-selftest': ('legkij', 'touch started; sleep 3', 124),
        'timeout-kill': ('legkij', "touch started; trap '' TERM; sleep 30", 124),
        'timeout-config-zero': ('legkij', 'touch started; printf executed', 1),
        'timeout-config-negative': ('legkij', 'touch started; printf executed', 1),
        'timeout-config-text': ('legkij', 'touch started; printf executed', 1),
        'timeout-config-value': ('legkij', 'touch started; sleep 2; printf executed', 0),
        'timeout-config-canonical': ('legkij', 'touch started; printf executed', 0),
        'timeout-config-leading-zero': ('legkij', 'touch started; printf executed', 0),
        'timeout-leading-zero-active': ('legkij', 'touch started; sleep 3', 124),
        'timeout-config-decimal-ten': ('legkij', 'touch started; sleep 9; printf executed', 0),
        'timeout-config-decimal-eight': ('legkij', 'touch started; printf executed', 0),
        'timeout-config-decimal-nine': ('legkij', 'touch started; printf executed', 0),
        'timeout-config-long-padding': ('legkij', 'touch started; printf executed', 0),
        'timeout-config-maximum': ('legkij', 'touch started; printf executed', 0),
        'timeout-config-padded-maximum': ('legkij', 'touch started; printf executed', 0),
        'timeout-config-beyond-signed64': ('legkij', 'touch started; printf executed', 1),
        'timeout-decimal-eight-active': ('legkij', 'touch started; sleep 12', 124),
        'timeout-decimal-nine-active': ('legkij', 'touch started; sleep 12', 124),
        **{name: ('legkij', 'touch started; printf executed', 1) for name in (
            'timeout-config-double-zero', 'timeout-config-triple-zero', 'timeout-config-plus',
            'timeout-config-fraction', 'timeout-config-empty', 'timeout-config-space',
            'timeout-config-leading-space', 'timeout-config-trailing-space',
            'timeout-config-newline', 'timeout-config-too-large')}}
LANE_124_VARIANTS = {
    'nested124': 'touch started; timeout --verbose 0.2s sleep 4',
    'exit124': 'touch started; exit 124',
}
LIMITS = {'timeout-config-zero': '0', 'timeout-config-negative': '-1',
          'timeout-config-text': 'abc', 'timeout-config-value': '3',
          'lane-nested-timeout-137': '5', 'lane-fake-escalation-stderr': '7',
          'lane-own-rc124-not-escalation': '5',
          'timeout-config-canonical': '2', 'timeout-config-leading-zero': '01',
          'timeout-leading-zero-active': '01', 'timeout-config-decimal-ten': '010',
          'timeout-config-decimal-eight': '08', 'timeout-config-decimal-nine': '09',
          'timeout-config-long-padding': '00000000001',
          'timeout-config-maximum': '999999999',
          'timeout-config-padded-maximum': '0' * 300 + '999999999',
          'timeout-config-beyond-signed64': '9223372036854775808',
          'timeout-decimal-eight-active': '08', 'timeout-decimal-nine-active': '09',
          'timeout-config-double-zero': '00', 'timeout-config-triple-zero': '000',
          'timeout-config-plus': '+1', 'timeout-config-fraction': '1.5',
          'timeout-config-empty': '', 'timeout-config-space': ' ',
          'timeout-config-leading-space': ' 1', 'timeout-config-trailing-space': '1 ',
          'timeout-config-newline': '1\n', 'timeout-config-too-large': '1000000000'}
# Literal locale observations fixed before invoking the runner.
LOCALES = {'lane-key-locale-unset-preserved': (None, '<unset>'),
           'lane-key-locale-set-preserved': ('C.UTF-8', 'C.UTF-8')}
LANE.update({name: ('legkij', '''printf '%s\\n' "${LC_ALL-<unset>}"''', 0)
             for name in LOCALES})
# Reuse the real expiry scenario, rather than inventing another timer world.
LANE['lane-timer-still-english'] = LANE['timeout']
# Fixture facts, not a second implementation of the certificate predicate.
FULL_DOCUMENTS = {'d7-boundary': ('plans/001-p.md',),
                  'ahead-violation': ('plans/001-p.md',),
                  'foreign-cache-landmerge-in-S-B': ('plans/001-p.md',),
                  'foreign-legal-prefix': ('AGENTS.md',),
                  'foreign-legal-after-base': ('AGENTS.md',),
                  'd9-per-document': ('plans/001-p.md',)}
CERT_FAULTS = {'cert-single-enumeration': '',
               'cert-ancestry-failclosed-any': 'any',
               'cert-ancestry-failclosed-S': 'S',
               'cert-ancestry-failclosed-B': 'B',
               'cert-index-unreadable': 'index'}
FULL_DOCUMENTS.update({name: ('plans/001-p.md',) for name in CERT_FAULTS})
FULL_DOCUMENTS['cert-index-unreadable'] = ('AGENTS.md', 'ROADMAP.md', 'plans/001-p.md')
LIBRARY = tuple('library-' + name for name in ('check_charter', 'check_zones', 'check_ids', 'check_protected'))
CONSUMERS = {name + '-' + state: (name, state == 'violation')
             for name in ('check_zones', 'check_ids', 'check_protected')
             for state in ('violation', 'clean')}
CELLS = tuple(CHARTER) + tuple(LANE) + LIBRARY + tuple(CONSUMERS) + ('cache-start-head', 'pr-cache-independent')
BEFORE_RED = {'d7-boundary', 'foreign-after-base', 'foreign-clean', 'foreign-clean-renamed',
              'cert-boundary-event-after-B-narrows',
              'foreign-legal-prefix', 'foreign-legal-after-base', 'ahead-violation', 'ahead-clean',
              'timeout', 'timeout-selftest', 'timeout-kill', 'timeout-config-zero',
              'timeout-config-negative', 'timeout-config-text', 'library-check_charter',
              'timeout-leading-zero-active',
              'timeout-config-double-zero', 'timeout-config-triple-zero', 'timeout-config-plus',
              'timeout-config-fraction', 'timeout-config-empty', 'timeout-config-space',
              'timeout-config-leading-space', 'timeout-config-trailing-space',
              'timeout-config-newline', 'timeout-config-too-large', 'timeout-config-beyond-signed64',
              'timeout-decimal-eight-active', 'timeout-decimal-nine-active'}
TIMEOUT_SECONDS = {'timeout-decimal-eight-active': 8, 'timeout-decimal-nine-active': 9}
