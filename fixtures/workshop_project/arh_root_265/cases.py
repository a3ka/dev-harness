#!/usr/bin/env python3
"""Literal oracle, fixed before the subject. Cell names are not contract grammar."""
SCENARIOS = {
    'accept': (0, 'EXTERNAL_VERDICT_READY\n', ''),
    'renamed-accept': (0, 'EXTERNAL_VERDICT_READY\n', ''),
    'other-model': (1, 'CRITIC_TRACE_REJECTED\n', ''),
    'other-object': (1, 'CRITIC_TRACE_REJECTED\n', ''),
    'foreign-session': (1, 'CRITIC_TRACE_REJECTED\n', ''),
    'empty-trace': (1, 'CRITIC_TRACE_REJECTED\n', ''),
    'wrong-pr': (1, 'VERDICT_BINDING_MISMATCH\n', ''),
    'wrong-head': (1, 'EXTERNAL_OBJECT_MISMATCH\n', ''),
    'native-empty': (2, '', 'DOOR_INFRA_ERROR'),
}
CELLS = tuple(mode + '-' + case for mode in ('project', 'station') for case in SCENARIOS)
STATIC = ('static-no-judge-root', 'static-preserved-260')
CELLS += STATIC
BEFORE_RED = frozenset(('project-accept', 'project-renamed-accept', 'static-no-judge-root'))
