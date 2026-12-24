"""Exercise --sudit, including branch selection and rollback of refused admissions."""
import io
import json
from pathlib import Path
import tarfile

import reference
import worlds

HERE = Path(__file__).resolve().parent
CASES = {
    'lock-merged-safe': ('merged-safe', True),
    'lock-protected': ('protected-head', False),
    'lock-evil': ('evil-merge', False),
    'lock-worker': ('worker-merged', False),
    'lock-gc': ('gc-fallback', False),
    'lock-poison-origin': ('poison-worker-origin', False),
    'lock-unmerged': ('unmerged-safe', True),
    'lock-ff-later-merge-protected': ('judge-ff-later-merge-protected', False),
    'lock-ff-later-merge-safe': ('judge-ff-later-merge-safe', False),
}
CELLS = tuple(name + '/' + variant for name in CASES for variant in ('alpha', 'beta'))
BEFORE_RED = {name + '/' + variant for name in ('lock-merged-safe', 'lock-gc')
              for variant in ('alpha', 'beta')}


def model_installation(outer):
    dest = outer / 'model-installation'
    dest.mkdir()
    p = worlds.run(['git', '-C', reference.ROOT, 'archive', reference.BASE, 'scripts', 'config'])
    if p.returncode:
        raise RuntimeError('NOT_IMPLEMENTED: LOCK_SNAPSHOT')
    with tarfile.open(fileobj=io.BytesIO(p.stdout)) as archive:
        archive.extractall(dest, filter='data')
    script = dest / 'scripts/zamok_predmeta.sh'
    text = script.read_text()
    anchor = '--repo "$_ft_repo" --base "$_ft_base" --head "$_ft_head" --number "$sv"'
    if text.count(anchor) != 1:
        raise RuntimeError('NOT_IMPLEMENTED: LOCK_MODEL_ANCHOR')
    script.write_text(text.replace(anchor, anchor +
        ' --klass "$klass" --main-repo "$REPO" --object "$obj"'))
    (dest / 'scripts/lib_fast_track.py').write_text(
        'import sys\nsys.path.insert(0, ' + repr(str(HERE)) + ')\n'
        'from model_cli import main\nraise SystemExit(main(sys.argv[1:]))\n')
    return dest


def evaluate(cell, repo=None):
    name, variant = cell.split('/')
    case, admitted = CASES[name]
    with worlds.world(case, variant) as w:
        root, candidate, outer = w['root'], w['candidate'], w['outer']
        env = worlds.environment()
        home = outer / 'home'
        home.mkdir()
        state, sessions = outer / 'locks', outer / 'sessions'
        state.mkdir()
        sessions.mkdir()
        env.update(HOME=str(home), TMPDIR=str(outer), HARNESS_PROJECT_LAYER_ROOT=str(root),
                   HARNESS_AGENT_STATE_HOME=str(outer / 'agent-state'))
        worker_branch = 'wip/761/implementer'
        worlds.git(candidate, 'switch', '-qc', worker_branch, w['object'])
        if name == 'lock-gc':
            worlds.git(candidate, 'switch', '-q', '--detach', w['tip'])
            worlds.git(candidate, 'branch', '-D', worker_branch)
        worker = dict(repoId='Complior-mob', subjectId='761', group='mob', klass='rabochij',
                      holder='Worker268', rol='implementer', object='-',
                      worktree=str(candidate), branch=worker_branch, at='2026-12-22T01:00:00Z')
        ledger = state / 'uchet.jsonl'
        rows = [dict(worker, t='START'), dict(worker, t='RELEASE')]
        ledger.write_text(''.join(json.dumps(row) + '\n' for row in rows))
        (sessions / 'Worker268.jsonl').write_text('{"toolName":"yield"}\n')
        task = 'SUBJECT=761\nOBJECT=' + w['object']
        item = dict(agent='reviewer', name='Reviewer268', task=task)
        if name == 'lock-worker':
            item = dict(agent='implementer', name='NextWorker268', isolated=True,
                        task='SUBJECT=761\nWORKTREE=' + str(candidate) + '\nBRANCH=' + worker_branch)
        event = outer / 'event.json'
        event.write_text(json.dumps({'tasks': [item]}))
        source = repo if repo is not None else model_installation(outer)
        profile = worlds.run(['bash', source / 'scripts/project_workflow.sh', '--repo', root], env)
        if profile.returncode:
            raise RuntimeError('LOCK_PROFILE_PRECONDITION: ' + profile.stderr.decode(errors='replace'))
        # Import late: the observer is common to direct and lock seams.
        from probe import snapshot
        before = snapshot(root), snapshot(candidate), ledger.read_bytes()
        expected_out = 'PUSCHEM Reviewer268 Complior-mob/761 (sudja/reviewer)\n' if admitted else ''
        expected_err = '' if admitted else ('ОТКАЗ: FAST_TRACK_CARD: предмет 761: '
            'карточка быстрого маршрута не проходит допуск — контракт не заморожен: 761\n')
        p = worlds.run(['bash', source / 'scripts/zamok_predmeta.sh', '--sudit', '--repo', root,
                        '--sostojanie', state, '--zhurnaly', sessions, event], env)
        out, err = p.stdout.decode(errors='replace'), p.stderr.decode(errors='replace')
        errors = []
        if (out, err) != (expected_out, expected_err):
            errors.append('CHANNELS')
        if p.returncode != (0 if admitted else 1):
            errors.append('RC')
        if admitted:
            actual = [json.loads(line) for line in ledger.read_text().splitlines()]
            if actual[:len(rows)] != rows:
                errors.append('PRIOR_LEDGER')
            new = actual[len(rows):]
            if len(new) != 1 or new[0].get('t') != 'START' or new[0].get('klass') != 'sudja' \
                    or new[0].get('object') != w['object']:
                errors.append('START_EFFECT')
        else:
            if ledger.read_bytes() != before[2]:
                errors.append('DENIAL_LEDGER')
        if (snapshot(root), snapshot(candidate)) != before[:2]:
            errors.append('REPO_EFFECT')
        if 'Traceback' in out + err:
            raise RuntimeError('NOT_IMPLEMENTED: LOCK_TOOL_FAILURE')
        return not errors, ','.join(errors), dict(rc=p.returncode, stdout=out, stderr=err)
