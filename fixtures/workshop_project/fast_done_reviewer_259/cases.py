"""Литеральный оракул публичных CLI, зафиксированный до запуска субъекта."""
CASES = {
    'empty-reviews': (0, ''),
    'verdict-descendant': (0, ''),
    'verdict-tail-two': (0, ''),
    'crlf': (0, ''),
    'record-role-critic': (1, 'FAST_TRACK_REVIEW'),
    'record-role-adversary': (1, 'FAST_TRACK_REVIEW'),
    'record-no-role': (1, 'FAST_TRACK_REVIEW'),
    'record-no-phase': (1, 'FAST_TRACK_REVIEW'),
    'record-no-call': (1, 'FAST_TRACK_REVIEW'),
    'record-no-model': (1, 'FAST_TRACK_REVIEW'),
    'record-empty-role': (1, 'FAST_TRACK_REVIEW'),
    'record-empty-phase': (1, 'FAST_TRACK_REVIEW'),
    'record-empty-call': (1, 'FAST_TRACK_REVIEW'),
    'record-empty-model': (1, 'FAST_TRACK_REVIEW'),
    'record-duplicate-role': (1, 'FAST_TRACK_REVIEW'),
    'record-duplicate-phase': (1, 'FAST_TRACK_REVIEW'),
    'record-duplicate-call': (1, 'FAST_TRACK_REVIEW'),
    'record-duplicate-model': (1, 'FAST_TRACK_REVIEW'),
    'record-absent': (1, 'FAST_TRACK_REVIEW'),
    'record-ratio': (0, ''),
    'record-sanction': (0, ''),
    'record-note': (0, ''),
    'record-reordered': (0, ''),
    'record-model-note': (0, ''),
    'approved-no-verdict': (1, 'FAST_TRACK_REVIEW'),
    'fail': (1, 'FAST_TRACK_REVIEW'),
    'late-fail': (1, 'FAST_TRACK_REVIEW'),
    'late-accept': (0, ''),
    'round-ten-fail': (1, 'FAST_TRACK_REVIEW'),
    'duplicate-round': (1, 'FAST_TRACK_REVIEW'),
    'conflict-round': (1, 'FAST_TRACK_REVIEW'),
    'role-adversary': (1, 'FAST_TRACK_REVIEW'),
    'role-critic': (1, 'FAST_TRACK_REVIEW'),
    'other-number': (1, 'FAST_TRACK_REVIEW'),
    'nonancestor': (1, 'FAST_TRACK_REVIEW'),
    'unknown-object': (2, 'NOT_DETERMINED'),
    'no-object': (1, 'FAST_TRACK_REVIEW'),
    'duplicate-object': (1, 'FAST_TRACK_REVIEW'),
    'duplicate-object-invalid': (1, 'FAST_TRACK_REVIEW'),
    'duplicate-object-other': (1, 'FAST_TRACK_REVIEW'),
    'duplicate-object-empty': (1, 'FAST_TRACK_REVIEW'),
    'duplicate-object-prose': (1, 'FAST_TRACK_REVIEW'),
    'duplicate-object-space': (1, 'FAST_TRACK_REVIEW'),
    'duplicate-object-crlf': (1, 'FAST_TRACK_REVIEW'),
    'tail-code': (1, 'FAST_TRACK_REVIEW'),
    'tail-test': (1, 'FAST_TRACK_REVIEW'),
    'tail-card': (1, 'FAST_TRACK_REVIEW'),
    'tail-other': (1, 'FAST_TRACK_REVIEW'),
    'tail-prefix': (1, 'FAST_TRACK_REVIEW'),
    'tail-rename': (1, 'FAST_TRACK_REVIEW'),
    'dirty': (1, 'FAST_TRACK_REVIEW'),
    'untracked': (1, 'FAST_TRACK_REVIEW'),
    'work-symlink': (1, 'FAST_TRACK_REVIEW'),
    'blob-symlink': (2, 'NOT_DETERMINED'),
    'second-line': (1, 'FAST_TRACK_REVIEW'),
    'prose': (1, 'FAST_TRACK_REVIEW'),
    'bom': (1, 'FAST_TRACK_REVIEW'),
    'cr-junk': (1, 'FAST_TRACK_REVIEW'),
    'spaces': (1, 'FAST_TRACK_REVIEW'),
    'accept-with': (1, 'FAST_TRACK_REVIEW'),
    'self-author': (1, 'FAST_TRACK_REVIEW'),
    'code-reviewer': (1, 'FAST_TRACK_REVIEW'),
    'changes': (1, 'FAST_TRACK_REVIEW'),
    'dismissed': (0, ''),
    'comment-after-changes': (1, 'FAST_TRACK_REVIEW'),
    'reviews-5xx': (0, ''),
    'reviews-malformed': (2, 'NOT_DETERMINED'),
    'reviews-truncated': (2, 'NOT_DETERMINED'),
    'reviews-duplicate': (2, 'NOT_DETERMINED'),
    'unmerged': (1, 'FAST_TRACK_PR'),
    'ci-red': (1, 'FAST_TRACK_CI'),
    'protected': (1, 'FAST_TRACK_SCOPE'),
    'test-missing': (1, 'FAST_TRACK_TEST_DIFF'),
    'future-tags': (0, ''),
    'root-layout': (0, ''),
    'form-r': (0, ''),
    'form-plain': (0, ''),
    'form-numbered': (0, ''),
    'form-legacy': (0, ''),
    'form-single': (0, ''),
    'ordinary': (1, 'FAST_TRACK_NOT_FAST'),
    'risky': (1, 'FAST_TRACK_NOT_FAST'),
}
from v2 import CASES as V2_CASES, BEFORE_RED as V2_BEFORE_RED
CASES.update(V2_CASES)
from f1f2 import CASES as F1F2_CASES, NEIGHBORS as F1F2_NEIGHBORS
CASES.update(F1F2_CASES)
from cli_environment import CASES as CLI_CASES, NEIGHBORS as CLI_NEIGHBORS
CASES.update(CLI_CASES)
# Честные соседи обеих публичных дверей: то же поле, без второй строки.
OBJECT_NEIGHBORS = {
    'duplicate-object': 'empty-reviews',
    'duplicate-object-invalid': 'empty-reviews',
    'duplicate-object-other': 'empty-reviews',
    'duplicate-object-empty': 'empty-reviews',
    'duplicate-object-prose': 'empty-reviews',
    'duplicate-object-space': 'empty-reviews',
    'duplicate-object-crlf': 'crlf',
    'object-single-invalid': 'empty-reviews',
}
# Production /37 already implements all v1 obligations.
BEFORE_RED = V2_BEFORE_RED
CELLS = {door + '/' + name: outcome for door in ('shell', 'lib') for name, outcome in CASES.items()}
CELLS['full-path-unchanged'] = (0, '')
BEFORE_CELLS = {door + '/' + name for door in ('shell', 'lib') for name in BEFORE_RED}
NEIGHBORS = {door + '/' + name: door + '/' + neighbor
             for door in ('shell', 'lib') for name, neighbor in OBJECT_NEIGHBORS.items()}
NEIGHBORS.update({door + '/' + name: door + '/' + neighbor
                  for door in ('shell', 'lib') for name, neighbor in F1F2_NEIGHBORS.items()})
NEIGHBORS.update({door + '/' + name: door + '/' + neighbor
                  for door in ('shell', 'lib') for name, neighbor in CLI_NEIGHBORS.items()})
