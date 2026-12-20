"""Post-merge source construction and published reviewer branch binding (259 v2)."""
import json
import re

CASES = {
    'merged-carrier-head': (0, ''),
    'merged-carrier-verdict-tail': (0, ''),
    'merged-carrier-blob-mismatch': (1, 'FAST_TRACK_REVIEW'),
    'merged-carrier-source-orchestrator': (1, 'FAST_TRACK_REVIEW'),
    'merged-carrier-source-rewritten': (1, 'FAST_TRACK_REVIEW'),
    'merged-carrier-main-rewritten': (1, 'FAST_TRACK_REVIEW'),
    'merged-carrier-unpublished': (1, 'FAST_TRACK_REVIEW'),
    'merged-carrier-deleted-branch': (1, 'FAST_TRACK_REVIEW'),
    'merged-carrier-wrong-published-tip': (1, 'FAST_TRACK_REVIEW'),
    'merged-carrier-foreign-object': (1, 'FAST_TRACK_REVIEW'),
    'merged-carrier-code-tail': (1, 'FAST_TRACK_REVIEW'),
    'merged-carrier-ancestor-object': (1, 'FAST_TRACK_REVIEW'),
    'merged-carrier-fail': (1, 'FAST_TRACK_REVIEW'),
    'merged-carrier-foreign-role': (1, 'FAST_TRACK_REVIEW'),
    'merged-carrier-unmerged': (1, 'FAST_TRACK_PR'),
    'merged-carrier-foreign-merge': (1, 'FAST_TRACK_REVIEW'),
    'merged-carrier-code-reviewer': (1, 'FAST_TRACK_REVIEW'),
    'merged-carrier-reviewer2': (0, ''),
    'merged-carrier-reviewer12': (0, ''),
    'merged-carrier-reviewer-x': (1, 'FAST_TRACK_REVIEW'),
    'merged-carrier-foreign-number': (1, 'FAST_TRACK_REVIEW'),
    'merged-carrier-non-reviewer': (1, 'FAST_TRACK_REVIEW'),
    'merged-carrier-second-source': (0, ''),
}
BEFORE_RED = {'merged-carrier-head', 'merged-carrier-verdict-tail', 'merged-carrier-reviewer2',
              'merged-carrier-reviewer12', 'merged-carrier-second-source'}
LINKS = {
    'v2-ignore-blob-match': ('shell/merged-carrier-blob-mismatch', 'shell/merged-carrier-head'),
    'v2-ignore-source-author': ('shell/merged-carrier-source-orchestrator', 'shell/merged-carrier-head'),
    'v2-ignore-publication': ('shell/merged-carrier-unpublished', 'shell/merged-carrier-head'),
    'v2-object-any-descendant': ('shell/merged-carrier-code-tail', 'shell/merged-carrier-verdict-tail'),
    'v2-source-any-history': ('shell/merged-carrier-source-rewritten', 'shell/merged-carrier-verdict-tail'),
    'v2-source-exact-only': ('shell/merged-carrier-reviewer2', 'shell/merged-carrier-head'),
    'v2-source-any-suffix': ('shell/merged-carrier-reviewer-x', 'shell/merged-carrier-reviewer2'),
    'v2-source-any-number': ('shell/merged-carrier-foreign-number', 'shell/merged-carrier-reviewer12'),
    'v2-source-first-only': ('shell/merged-carrier-second-source', 'shell/merged-carrier-head'),
}


def configure(case, w, prior, commit_verdict, text, verdict):
    root, g, head = w['root'], w['git'], w['head']
    if case == 'merged-carrier-code-reviewer':
        prior.put(root, 'app/ui.js', 'reviewer wrote code\n')
        g(root, 'add', '--', 'app/ui.js')
        g(root, '-c', 'user.name=reviewer', '-c', 'user.email=reviewer@local', 'commit', '-qm', 'code author')
        new = g(root, 'rev-parse', 'HEAD')
        from adapter import rehead
        rehead(w, head, new)
        head = new
    # A true two-parent main merge, then an independently authored source branch.
    g(root, 'checkout', '--detach', '-q', w['base'])
    prior.put(root, '.harness/verdicts/main-side.md', 'independent main advance\n')
    main = prior.commit(root, 'main side')
    g(root, '-c', 'user.name=Fixture', '-c', 'user.email=fixture@local', 'merge', '--no-ff', '-qm', 'merged PR', head)
    merge = g(root, 'rev-parse', 'HEAD')
    g(root, 'checkout', '--detach', '-q', head)
    obj = head
    if case in ('merged-carrier-verdict-tail', 'merged-carrier-source-rewritten', 'merged-carrier-code-tail'):
        obj = commit_verdict(w, '.harness/verdicts/review/previous.md', 'previous round evidence\n')
        if case == 'merged-carrier-code-tail':
            prior.put(root, 'app/ui.js', 'unreviewed extra code\n')
            obj = prior.commit(root, 'code after merged head')
    if case == 'merged-carrier-foreign-object': obj = main
    if case == 'merged-carrier-ancestor-object': obj = w['base']
    content = text(obj, 'FAIL' if case == 'merged-carrier-fail' else 'accept')
    if case == 'merged-carrier-foreign-role': content = content.replace('роль=reviewer', 'роль=critic')
    author = 'orchestrator' if case == 'merged-carrier-source-orchestrator' else 'reviewer'
    source = commit_verdict(w, verdict, content, author)
    if case == 'merged-carrier-source-rewritten':
        source = commit_verdict(w, verdict, content + 'rewritten by carrier\n', 'orchestrator')
        content += 'rewritten by carrier\n'
    branch_name = {
        'merged-carrier-reviewer2': 'wip/777/reviewer2',
        'merged-carrier-reviewer12': 'wip/777/reviewer12',
        'merged-carrier-reviewer-x': 'wip/777/reviewer-x',
        'merged-carrier-foreign-number': 'wip/778/reviewer2',
        'merged-carrier-non-reviewer': 'wip/777/critic',
        'merged-carrier-second-source': 'wip/777/reviewer2',
    }.get(case, 'wip/777/reviewer')
    if case != 'merged-carrier-deleted-branch':
        g(root, 'update-ref', 'refs/remotes/origin/' + branch_name, source)
    g(root, 'checkout', '--detach', '-q', merge)
    carried = content + ('main-only edit\n' if case == 'merged-carrier-blob-mismatch' else '')
    carrier = commit_verdict(w, verdict, carried, 'orchestrator')
    if case == 'merged-carrier-main-rewritten':
        carrier = commit_verdict(w, verdict, content + 'post-accept edit\n', 'orchestrator')
    g(root, 'update-ref', 'refs/remotes/origin/main', carrier)
    g(root, 'checkout', '--detach', '-q', head)
    detail = json.loads((w['api'] / 'pr.json').read_text())
    detail['merge_commit_sha'] = main if case == 'merged-carrier-foreign-merge' else merge
    if case == 'merged-carrier-unmerged':
        detail['merged'] = False
        pulls = json.loads((w['api'] / 'pulls.json').read_text())
        pulls[0]['merged_at'] = None
        (w['api'] / 'pulls.json').write_text(json.dumps(pulls))
    (w['api'] / 'pr.json').write_text(json.dumps(detail))
    publication = {'ref': 'refs/heads/' + branch_name, 'object': {'type': 'commit', 'sha': source}}
    if case == 'merged-carrier-unpublished': publication = {'message': 'Not Found'}
    if case == 'merged-carrier-wrong-published-tip': publication['object']['sha'] = head
    (w['api'] / 'reviewer-ref.json').write_text(json.dumps(publication))
    routes = {branch_name: 'reviewer-ref.json'}
    if case == 'merged-carrier-second-source':
        # An earlier, published reviewer branch does not carry the selected blob.
        g(root, 'update-ref', 'refs/remotes/origin/wip/777/reviewer', head)
        (w['api'] / 'reviewer-old-ref.json').write_text(json.dumps(
            {'ref': 'refs/heads/wip/777/reviewer', 'object': {'type': 'commit', 'sha': head}}))
        routes['wip/777/reviewer'] = 'reviewer-old-ref.json'
    shim = w['outer'] / 'bin/curl'
    shim.write_text(shim.read_text().replace("if '/check-runs' in url:",
                    'if "/git/ref/heads/" in url: file = ' + repr(routes)
                    + '.get(url.split("/git/ref/heads/", 1)[1], "missing-ref.json")\nelif \'/check-runs\' in url:'))
    return w


def published_sources(repo, number, prefix, git, run, refusal, mutation):
    def deny(): raise refusal(1, 'FAST_TRACK_REVIEW identity')
    refs = git(repo, 'for-each-ref', '--format=%(refname)', 'refs/remotes/origin/wip/').decode().splitlines()
    pattern = r'wip/' + re.escape(number) + r'/reviewer[0-9]*'
    if mutation == 'v2-source-exact-only':
        pattern = r'wip/' + re.escape(number) + r'/reviewer'
    if mutation == 'v2-source-any-suffix':
        pattern = r'wip/' + re.escape(number) + r'/reviewer.*'
    if mutation == 'v2-source-any-number':
        pattern = r'wip/[0-9]+/reviewer[0-9]*'
    branches = [ref.removeprefix('refs/remotes/origin/') for ref in refs
                if re.fullmatch(pattern, ref.removeprefix('refs/remotes/origin/'))]
    tips = []
    for branch in branches:
        p = run(['curl', '-fsS', '--max-time', '20', prefix + '/git/ref/heads/' + branch])
        if p.returncode: raise refusal(2, 'NOT_DETERMINED: verdict')
        try:
            row = json.loads(p.stdout)
            if mutation != 'v2-ignore-publication':
                if row.get('ref') != 'refs/heads/' + branch or row.get('object', {}).get('type') != 'commit':
                    continue
            tip = git(repo, 'rev-parse', '--verify', 'refs/remotes/origin/' + branch).decode().strip()
            if mutation != 'v2-ignore-publication' and row.get('object', {}).get('sha') != tip:
                continue
            tips.append(tip)
        except (ValueError, KeyError, TypeError):
            continue
    if not tips:
        deny()
    return tips[:1] if mutation == 'v2-source-first-only' else tips
