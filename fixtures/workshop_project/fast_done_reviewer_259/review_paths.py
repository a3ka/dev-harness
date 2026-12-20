"""Root .review notes are not verdict carriers; identity and tail are separate."""
CASES = {
    'review-note': (0, ''),
    'review-note-long-number': (0, ''),
    'review-code': (1, 'FAST_TRACK_REVIEW identity'),
    'review-subdirectory': (1, 'FAST_TRACK_REVIEW identity'),
    'review-extension': (1, 'FAST_TRACK_REVIEW identity'),
    'review-short-number': (1, 'FAST_TRACK_REVIEW identity'),
    'review-symlink-history': (1, 'FAST_TRACK_REVIEW identity'),
    'review-gitlink-history': (1, 'FAST_TRACK_REVIEW identity'),
    'review-foreign-author': (0, ''),
    'review-foreign-no-verdict': (1, 'FAST_TRACK_REVIEW'),
    'review-tail-note': (0, ''),
    'review-tail-code': (1, 'FAST_TRACK_REVIEW tail'),
    'review-tail-subdirectory': (1, 'FAST_TRACK_REVIEW tail'),
    'review-tail-extension': (1, 'FAST_TRACK_REVIEW tail'),
    'review-profile-relative': (1, 'FAST_TRACK_REVIEW identity'),
    'object-single-invalid': (1, 'FAST_TRACK_REVIEW object'),
}
BEFORE_RED = {'review-note', 'review-note-long-number', 'review-foreign-author', 'review-tail-note'}
LINKS = {
    'review-verdicts-only': ('shell/review-note', 'shell/review-code'),
    'review-tail-verdicts-only': ('shell/review-tail-note', 'shell/review-tail-code'),
    'review-any-path': ('shell/review-code', 'shell/review-note'),
    'review-any-note': ('shell/review-subdirectory', 'shell/review-note'),
    'review-any-type': ('shell/review-symlink-history', 'shell/review-note'),
    'review-foreign-is-verdict': ('shell/review-foreign-no-verdict', 'shell/review-foreign-author'),
    'object-no-fullmatch': ('shell/object-single-invalid', 'shell/empty-reviews'),
}
# Every new cell is also presented to a named mutant on its own input.
MUTANTS = {
    'review-note': 'review-verdicts-only',
    'review-note-long-number': 'review-verdicts-only',
    'review-code': 'review-any-path',
    'review-subdirectory': 'review-any-note',
    'review-extension': 'review-any-note',
    'review-short-number': 'review-any-note',
    'review-symlink-history': 'review-any-type',
    'review-gitlink-history': 'review-any-type',
    'review-foreign-author': 'review-tail-verdicts-only',
    'review-foreign-no-verdict': 'review-foreign-is-verdict',
    'review-tail-note': 'review-tail-verdicts-only',
    'review-tail-code': 'any-tail',
    'review-tail-subdirectory': 'review-any-note',
    'review-tail-extension': 'review-any-note',
    'review-profile-relative': 'review-any-note',
    'object-single-invalid': 'object-no-fullmatch',
}


def configure(case, w, prior, commit_verdict, rehead, text, verdict):
    root, g, old = w['root'], w['git'], w['head']
    note = '.review/2026-12-19-01.md'
    paths = {'review-code': 'scripts/x', 'review-subdirectory': '.review/sub/x.md',
             'review-extension': '.review/x.txt', 'review-short-number': '.review/2026-12-19-1.md',
             'review-profile-relative': '.harness/.review/2026-12-19-01.md',
             'review-note-long-number': '.review/2026-12-19-123.md',
             'review-tail-code': 'scripts/x', 'review-tail-subdirectory': '.review/sub/x.md',
             'review-tail-extension': '.review/x.txt'}
    note = paths.get(case, note)
    tail = case.startswith('review-tail-') or case == 'review-foreign-author'
    if case == 'object-single-invalid':
        h = commit_verdict(w, verdict, text('invalid'))
    else:
        if tail:
            h = commit_verdict(w, verdict, text(old))
        if case in ('review-symlink-history', 'review-gitlink-history'):
            (root / '.review').mkdir()
            if case == 'review-symlink-history':
                (root / note).symlink_to('../app/ui.js')
                g(root, 'add', '--', note)
            else:
                g(root, 'update-index', '--add', '--cacheinfo', '160000,' + old + ',' + note)
        else:
            prior.put(root, note, 'reviewer finding, not an accept\n')
            g(root, 'add', '--', note)
        author = 'Fixture' if tail or case == 'review-foreign-no-verdict' else 'reviewer'
        g(root, '-c', 'user.name=' + author, '-c', 'user.email=' + author + '@dev-harness.local',
          'commit', '-qm', 'review finding')
        if case in ('review-symlink-history', 'review-gitlink-history'):
            g(root, 'rm', '-q', '--', note)
            g(root, '-c', 'user.name=Fixture', '-c', 'user.email=fixture@local', 'commit', '-qm', 'remove nonregular note')
        if not tail and case != 'review-foreign-no-verdict':
            obj = g(root, 'rev-parse', 'HEAD')
            h = commit_verdict(w, verdict, text(obj))
        else:
            h = g(root, 'rev-parse', 'HEAD')
    rehead(w, old, h)
    return w
