"""Real Git worlds, fixture-only installation and existing offline GitHub transport."""
from contextlib import contextmanager
import importlib.util
import json
from pathlib import Path
import sys

import yaml
import catalog
import reference

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
FAMILY = HERE.parent / 'fast_done_reviewer_259'
sys.path.insert(0, str(FAMILY))
import world
import trusted
from adapter import commit_verdict, rehead, text, waited_run

spec = importlib.util.spec_from_file_location('v3_transfer274', FAMILY / 'ci_context_v3/verify.py')
v3 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v3)
g = world.prior.git


def historical(path):
    p = waited_run(['git', '-C', str(ROOT), 'show', catalog.BASE + ':' + path])
    if p.returncode:
        raise RuntimeError('NOT_IMPLEMENTED: pinned BASE ' + path)
    return p.stdout


@contextmanager
def installation(repo, model=False, mutation=''):
    with trusted.installation(repo) as target:
        if model:
            (target / 'scripts/lib_fast_track.py').write_text(
                reference.prepare(historical('scripts/lib_fast_track.py').decode(), mutation))
            for path in ('scripts/qualified_runners_259/contexts/complior-back-ci.yml',
                         'scripts/qualified_runners_259/contexts/manifest.json'):
                (target / path).write_bytes(historical(path))
        # Same fixture-only registration as 259/273, never controlled by candidate.
        path = target / 'scripts/qualified_runners_259/contexts/manifest.json'
        manifest = json.loads(path.read_bytes())
        manifest['contexts'][0]['runner']['source'] = 'real.py'
        path.write_text(json.dumps(manifest))
        world.prior.commit(target, '274 fixture trust before candidate')
        yield target


def update_api(w, before, after):
    for path in w['api'].glob('*.json'):
        path.write_text(path.read_text().replace(before, after))
    log = w['api'] / 'job-7.log'
    if log.exists():
        log.write_text(log.read_text().replace(before, after))


def advance(w, old, new):
    rehead(w, old, new)
    update_api(w, old, new)


def conflict_sync(w, label):
    root, old, base = w['root'], w['head'], w['base']
    workflow = '.github/workflows/test.yml'
    raw = (root / workflow).read_text()
    g(root, 'checkout', '--detach', '-q', base)
    world.prior.put(root, workflow, '# main-side ' + label + '\n' + raw)
    q = world.prior.commit(root, 'main workflow change ' + label)
    g(root, 'checkout', '--detach', '-q', old)
    world.prior.put(root, workflow, '# branch-side ' + label + '\n' + raw)
    world.prior.commit(root, 'branch workflow change ' + label)
    result = waited_run(['git', '-C', str(root), '-c', 'user.name=Fixture',
                         '-c', 'user.email=fixture@local', 'merge', '--no-ff', '--no-commit', q],
                        env=w['env'])
    if result.returncode != 1 or workflow not in g(root, 'diff', '--name-only', '--diff-filter=U').splitlines():
        raise RuntimeError('NOT_IMPLEMENTED: real workflow merge conflict')
    world.prior.put(root, workflow, '# owner conflict resolution ' + label + '\n' + raw)
    head = world.prior.commit(root, 'manual workflow resolution ' + label)
    update_api(w, base, q)
    w['base'] = q
    advance(w, old, head)
    w['conflict'] = True


@contextmanager
def candidate(case):
    # The canonical workflow comes from pinned history, not the tested installation.
    v3.CANON = yaml.safe_load(historical('scripts/qualified_runners_259/contexts/complior-back-ci.yml'))
    with world.world('lane-real-pinned') as w:
        v3.configure(w, 'v4')
        root = w['root']
        obj = (root / world.VERDICT).read_text().split('OBJECT=', 1)[1].splitlines()[0]
        if case.startswith('r1397-'):
            conflict_sync(w, case)
        elif case != 'ordinary-tail':
            old = w['head']
            world.prior.put(root, 'app/ui.js', 'post-review product delta ' + case + '\n')
            advance(w, old, world.prior.commit(root, 'unreviewed linear tail'))
        content = (root / world.VERDICT).read_text()
        if case == 'review-object':
            # Known valid sibling commit: failure is ancestry, not missing Git data.
            obj = g(root, '-c', 'user.name=Fixture', '-c', 'user.email=fixture@local',
                    'commit-tree', g(root, 'rev-parse', w['base'] + '^{tree}'),
                    '-p', w['base'], '-m', 'foreign object')
            content = text(obj)
        if case == 'review-carrier':
            content = content.replace('роль=reviewer', 'роль=critic')
        if case == 'review-round':
            content = content.replace('вызов=1;', 'вызов=2;')
        if case == 'review-decision':
            content = content.replace('accept\n', 'FAIL\n', 1)
        if case in ('review-object', 'review-carrier', 'review-round', 'review-decision', 'review-identity'):
            old = w['head']
            if case == 'review-identity':
                content += 'independence still required after transfer\n'
            h = commit_verdict(w, world.VERDICT, content,
                               'Fixture' if case == 'review-identity' else 'reviewer')
            advance(w, old, h)
        if case == 'foreign-subject':
            old = w['head']
            other = world.VERDICT.replace('777', '778')
            h = commit_verdict(w, other, content.replace('предмет=777;', 'предмет=778;'))
            advance(w, old, h)
            w['foreign_blob'] = g(root, 'rev-parse', h + ':' + other)
        if case == 'foreign-pr':
            w['foreign_head'] = g(root, '-c', 'user.name=Fixture', '-c', 'user.email=fixture@local',
                                  'commit-tree', g(root, 'rev-parse', w['head'] + '^{tree}'),
                                  '-p', w['base'], '-m', 'independent other PR head')
        if case == 'scope':
            old = w['head']
            world.prior.put(root, 'secure/auth.js', 'protected delta\n')
            advance(w, old, world.prior.commit(root, 'protected scope'))
        if case == 'test-ci':
            path = w['api'] / 'jobs.json'
            jobs = json.loads(path.read_text())
            step = next(s for s in jobs['jobs'][0]['steps'] if s['name'].startswith('Run python3 '))
            step['conclusion'] = 'failure'
            path.write_text(json.dumps(jobs))
        if case == 'pr':
            path = w['api'] / 'pr.json'
            detail = json.loads(path.read_text())
            detail['head']['sha'] = w['base']
            path.write_text(json.dumps(detail))
        if case == 'ci':
            path = w['api'] / 'checks.json'
            checks = json.loads(path.read_text())
            checks['check_runs'].append(dict(checks['check_runs'][0], id=88, name='other', conclusion='failure'))
            checks['total_count'] += 1
            path.write_text(json.dumps(checks))
        blob = g(root, 'rev-parse', w['head'] + ':' + world.VERDICT)
        w.update(obj=obj, blob=blob, verdict=world.VERDICT, decision='R-1397')
        # An empty candidate file makes project-source's honest no-row neighbor valid.
        world.prior.put(root, catalog.TABLE, '')
        yield w


def table(target, w, case):
    cells = [w['blob'], w['obj'], w['head'], 'R-1397', 'synthetic owner transfer']
    if case.startswith('r1397-'):
        row = (HERE / 'r1397.tsv').read_text().splitlines()[0 if case.endswith('147') else 1].split('\t')
        w['mapping'] = dict(zip(row[:3], cells[:3]))
        cells[3:] = row[3:]
    if case == 'wrong-blob':
        cells[0] = g(w['root'], 'rev-parse', w['base'] + ':app/ui.js')
    if case == 'foreign-subject':
        cells[0] = w['foreign_blob']
    if case == 'wrong-object':
        cells[1] = w['base']
    if case == 'wrong-head':
        cells[2] = g(w['root'], 'rev-parse', w['head'] + '^')
    if case == 'foreign-pr':
        cells[2] = w['foreign_head']
    decisions = {'short-decision': 'R-12', 'lower-decision': 'r-1397', 'empty-decision': '',
                 'decision-suffix': 'R-1397junk', 'decision-space': 'R-1397 ',
                 'long-decision': 'R-1234567'}
    if case in decisions:
        cells[3] = decisions[case]
    if case == 'long-decision':
        w['decision'] = cells[3]
    row = '\t'.join(cells[:4] if case == 'four-columns' else cells) + '\n'
    if case == 'short-row':
        row = '\t'.join(cells[:3]) + '\n'
    if case == 'duplicates':
        row += row
    if case == 'comments-with-match':
        row = '# comment\n\n' + row
    if case == 'invalid-before-match':
        row = '\t'.join([cells[0], cells[1], cells[2], 'R-12']) + '\n' + row
    if case in ('comments-only', 'ordinary-tail'):
        row = '# ' + row + '\n'
    if case in ('no-row', 'project-only', 'installation-index-only'):
        row = ''
    if case == 'project-only':
        world.prior.put(w['root'], catalog.TABLE, '\t'.join(cells) + '\n')
    path = target / catalog.TABLE
    if path.exists() or path.is_symlink():
        path.unlink()
    if case not in ('missing-table', 'ordinary-tail'):
        if case == 'unreadable-table':
            # Git mode 120000 cannot be read as a regular installation blob, even as root.
            path.symlink_to('absent-transfer-table')
        else:
            path.write_bytes(b'\xff\xfe' if case == 'invalid-utf8' else row.replace('\n', '\r\n').encode()
                             if case == 'crlf' else row.encode())
    g(target, 'add', '-A')
    g(target, '-c', 'user.name=Fixture', '-c', 'user.email=fixture@local',
      'commit', '--allow-empty', '-qm', '274 table committed on installation I: ' + case)
    if case == 'installation-worktree-shadow':
        path.write_text('')
    if case == 'installation-index-only':
        path.write_text('\t'.join(cells) + '\n')
        g(target, 'add', '--', catalog.TABLE)
