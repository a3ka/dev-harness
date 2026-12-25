"""229 v3: actual door, private Git origin, append-only one-use authorization.

Owner intent is a publication prerequisite, not inferred from a Git author.
Literal observations are captured before invoking the candidate.
"""
import copy
import json
from pathlib import Path
import shutil
import tempfile

GRANT_CASES = (
    'grant-interruption', 'grant-environment', 'grant-stop',
    'grant-second-use', 'grant-replayed-row', 'grant-future-refs', 'grant-new-commit',
    'grant-other-repo', 'grant-other-subject', 'grant-other-role', 'grant-other-object',
    'grant-missing', 'grant-malformed', 'grant-unpublished', 'grant-forged-message',
    'grant-ordinary-sanction', 'grant-content-limit', 'grant-content-repeat',
    'grant-extra-field', 'grant-owner-mismatch',
    'grant-git-replace', 'grant-two-lines', 'grant-crlf-line',
    'grant-duplicate-key', 'grant-owner-suffix',
    'grant-git-grafts', 'grant-git-grafts-env',
)


def append(m, record):
    with m.ledger.open('a') as stream:
        stream.write(json.dumps(record) + '\n')


def authorization(p, m, obj, name, bare):
    payload = dict(t='SANKCIJA', kind='tekhnicheskij-dopusk', repoId='dev-harness',
                   subjectId='141', rol='critic', object=obj, ownerDecision='R-0780/V-0339')
    field = {'grant-other-repo': ('repoId', 'other'),
             'grant-other-subject': ('subjectId', '142'),
             'grant-other-role': ('rol', 'adversary'),
             'grant-other-object': ('object', 'e' * 40)}.get(name)
    if field:
        payload[field[0]] = field[1]
    if name == 'grant-malformed':
        payload['ownerDecision'] = None
    elif name == 'grant-owner-suffix':
        payload['ownerDecision'] += 'suffix'
    elif name == 'grant-ordinary-sanction':
        payload['kind'] = 'soderzhatelnyj-povtor'
    line = 'JUDGES_TECHNICAL_GRANT ' + json.dumps(payload, sort_keys=True, separators=(',', ':'))
    if name == 'grant-forged-message':
        line = 'untrusted comment containing ' + line
    elif name == 'grant-two-lines':
        line += '\n\nJUDGES_TECHNICAL_GRANT {}'
    canonical = line
    if name in ('grant-git-replace', 'grant-git-grafts', 'grant-git-grafts-env'):
        line = 'unrelated published commit'
    p.command(m.git(['commit', '-q', '--allow-empty', '-m', line]), 0)
    cid = m.git(['rev-parse', 'HEAD']).stdout.strip()
    if name == 'grant-crlf-line':
        # commit porcelain strips CR; construct the actual commit bytes instead.
        raw = p.run(['git', '-C', str(m.repo), 'cat-file', 'commit', cid])
        p.command(raw, 0)
        commit = Path(m.root) / 'crlf.commit'
        commit.write_bytes(raw.stdout.split(b'\n\n', 1)[0] + b'\n\n'
                           + canonical.encode() + b'\r\n')
        hashed = p.run(['git', '-C', str(m.repo), 'hash-object', '-t', 'commit',
                        '-w', str(commit)])
        p.command(hashed, 0)
        cid = hashed.stdout.decode().strip()
        p.command(m.git(['update-ref', 'HEAD', cid]), 0)
    if name != 'grant-unpublished':
        # Private fixture publication, never the installation's refs or origin.
        p.command(p.run(['git', '-C', str(bare), 'fetch', '-q', str(m.repo),
                         cid + ':refs/heads/main']), 0)
        p.command(m.git(['fetch', '-q', 'origin', 'main:refs/remotes/origin/main']), 0)
    if name == 'grant-git-replace':
        p.command(m.git(['commit', '-q', '--allow-empty', '-m', canonical]), 0)
        replacement = m.git(['rev-parse', 'HEAD']).stdout.strip()
        p.command(m.git(['replace', cid, replacement]), 0)
        original = p.run(['git', '--no-replace-objects', '-C', str(m.repo),
                          'show', '-s', '--format=%B', cid])
        p.command(original, 0)
        p.check(original.stdout == b'unrelated published commit\n\n',
                'GRANT_REPLACE_CHANGED_TRUSTED_OBJECT')
        p.check(m.git(['show', '-s', '--format=%B', cid]).stdout ==
                canonical + '\n\n', 'GRANT_REPLACE_NOT_INSTALLED')
    if name in ('grant-git-grafts', 'grant-git-grafts-env'):
        # A parentless, unpublished authorization: no cycle and no replace refs.
        tree = m.git(['rev-parse', 'HEAD^{tree}']).stdout.strip()
        grant = m.git(['commit-tree', tree, '-m', canonical])
        p.command(grant, 0)
        authorization_id = grant.stdout.strip()
        graft = (m.repo / '.git/info/grafts' if name == 'grant-git-grafts'
                 else m.root / 'attacker.grafts')
        graft.write_text(cid + ' ' + authorization_id + '\n')
        attack_env = ({'GIT_GRAFT_FILE': str(graft)}
                      if name == 'grant-git-grafts-env' else {})
        git = ['git', '--no-replace-objects', '-C', str(m.repo)]
        ancestry = ['merge-base', '--is-ancestor', authorization_id,
                    'refs/remotes/origin/main']
        p.command(p.run(git + ancestry, env={**attack_env, 'GIT_GRAFT_FILE': '/dev/null'}), 1)
        p.command(p.run(git + ancestry, env=attack_env), 0)
        p.check(m.git(['rev-parse', 'refs/remotes/origin/main']).stdout.strip() == cid,
                'GRANT_GRAFT_CHANGED_TRUSTED_REF')
        p.check(not (m.repo / '.git/refs/replace').exists(), 'GRANT_GRAFT_HAS_REPLACE')
        p.check(name != 'grant-git-grafts-env' or not (m.repo / '.git/info/grafts').exists(),
                'GRANT_GRAFT_ENV_HAS_DEFAULT_FILE')
        print('GRANT229 GRAFT', name, 'isolated ancestry rc 1; attacked ancestry rc 0; origin/main unchanged')
        cid = authorization_id
    record = dict(payload, authorization=cid)
    if name == 'grant-extra-field':
        record['unexpected'] = True
    elif name == 'grant-owner-mismatch':
        record['ownerDecision'] = 'R-0781/V-0340'
    return record


def future_door_control(p, door, m, obj, before):
    """Two copies of the same Git world, not a second accounting-only probe."""
    with tempfile.TemporaryDirectory(prefix='jp229-twin-', dir=p.old.GIT_ENV['TMPDIR']) as tmp:
        shutil.copytree(m.root, tmp, dirs_exist_ok=True)
        twin = copy.copy(m)
        twin.root = Path(tmp)
        for attr in ('sost', 'zhurnaly', 'repo', 'ledger'):
            setattr(twin, attr, twin.root / getattr(m, attr).relative_to(m.root))
        p.command(twin.git(['remote', 'set-url', 'origin',
                            str(twin.root / 'remote/dev-harness.git')]), 0)
        p.check(twin.ledger.read_bytes() == before, 'GRANT_TWIN_INITIAL_HISTORY')
        result = p.old.sudit(door, twin, p.attempt(twin, 'critic', 'Extra229', obj))
        p.command(result, 0)
        p.check(twin.ledger.read_bytes().startswith(before), 'GRANT_TWIN_REWROTE_HISTORY')
        rows = [json.loads(line) for line in twin.ledger.read_bytes()[len(before):].splitlines()]
        p.check(len(rows) == 1 and rows[0].get('t') == 'START', 'GRANT_TWIN_START')
        return result, [{key: value for key, value in row.items() if key != 'at'} for row in rows]


def grant_case(p, source, name):
    with tempfile.TemporaryDirectory(prefix='jp229-grant-', dir=p.old.GIT_ENV['TMPDIR']) as tmp:
        m, wt, branch, obj = p.world(tmp)
        p.profile(m.repo, dict(p.DATA['defaults'], onExhaustion='stop' if name == 'grant-stop' else 'arbiter'))
        bare = Path(tmp) / 'remote/dev-harness.git'
        bare.parent.mkdir()
        p.command(p.run(['git', 'init', '-q', '--bare', str(bare)]), 0)
        p.command(m.git(['remote', 'set-url', 'origin', str(bare)]), 0)
        reason = 'blok_sredy' if name == 'grant-environment' else 'obryv_bez_verdikta'
        if name != 'grant-content-repeat':
            p.add_failed(m, obj, 3, reason)
        if name in ('grant-content-limit', 'grant-content-repeat'):
            p.add_failed(m, obj, 2 if name == 'grant-content-limit' else 1, 'verdikt_zakommiten')
        record = authorization(p, m, obj, name, bare)
        if name == 'grant-duplicate-key':
            # Nine members with identical repeated t; json.loads alone loses it.
            with m.ledger.open('a') as stream:
                stream.write(json.dumps(record)[:-1] + ', "t": "SANKCIJA"}\n')
        elif name != 'grant-missing':
            append(m, record)
        before = m.ledger.read_bytes()
        config_before = (source / 'config/judges-policy.json').read_bytes()
        profile_before = (m.repo / 'harness.project.json').read_bytes()
        allowed = name in ('grant-interruption', 'grant-environment', 'grant-stop',
                           'grant-second-use', 'grant-replayed-row', 'grant-future-refs',
                           'grant-new-commit')
        door = source / 'scripts/zamok_predmeta.sh'
        observations = []
        baseline = future_door_control(p, door, m, obj, before) if name == 'grant-future-refs' else None
        if allowed:
            argv = ['python3', str(source / 'scripts/judges_policy.py'), 'accounting',
                    '--repo', str(m.repo), '--ledger', str(m.ledger), '--repo-id', 'dev-harness',
                    '--subject', '141', '--role', 'critic', '--object', obj]
            for index in range(2):
                if name == 'grant-future-refs' and index == 1:
                    p.command(m.git(['commit', '-q', '--allow-empty', '-m', 'later unrelated version']), 0)
                    for tag in ('frozen/contracts/229/999', 'frozen/contracts/090/999'):
                        p.command(m.git(['tag', tag]), 0)
                        p.command(p.run(['git', '-C', str(bare), 'fetch', '-q', str(m.repo),
                                         'refs/tags/' + tag + ':refs/tags/' + tag]), 0)
                    p.command(m.git(['fetch', '-q', '--tags', 'origin']), 0)
                observation = p.run(argv)
                p.command(observation, 0)
                observations.append(observation)
                p.check(m.ledger.read_bytes() == before, 'GRANT_PREFLIGHT_CONSUMED_OR_REWROTE')
        event = p.attempt(m, 'critic', 'Extra229', obj)
        if name == 'grant-git-grafts-env':
            result = p.old.sohrani_stderr(p.old.run(
                [p.old.BASH, str(door), '--sudit', '--sostojanie', str(m.sost),
                 '--zhurnaly', str(m.zhurnaly), '--repo', str(m.repo), str(event)],
                env={**p.old.GIT_ENV, 'GIT_GRAFT_FILE': str(m.root / 'attacker.grafts')}))
        else:
            result = p.old.sudit(door, m, event)
        if name in ('grant-git-replace', 'grant-two-lines', 'grant-crlf-line',
                    'grant-duplicate-key', 'grant-owner-suffix',
                    'grant-git-grafts', 'grant-git-grafts-env'):
            added = [json.loads(line) for line in m.ledger.read_bytes()[len(before):].splitlines()]
            print('GRANT229 OBSERVED', name, 'rc', result.returncode,
                  'stdout', repr(result.stdout), 'stderr', repr(result.stderr),
                  'new_rows', json.dumps(added, sort_keys=True))
        p.command(result, 0 if allowed else 1, None if allowed else 'OBJECT_UZHE_SUZHEN')
        for observation in observations:
            p.check(observation.stdout == b'retry\n' and observation.stderr == b'',
                    'GRANT_ACCOUNTING_REFUSED ' + repr(observation.stdout))
        p.check((source / 'config/judges-policy.json').read_bytes() == config_before,
                'GRANT_CHANGED_GLOBAL_LIMIT')
        p.check((m.repo / 'harness.project.json').read_bytes() == profile_before,
                'GRANT_DISABLED_POLICY')
        if not allowed:
            p.check(m.ledger.read_bytes() == before, 'GRANT_REFUSAL_CHANGED_HISTORY')
            if name != 'grant-content-repeat':
                p.check('ARBITRATION_REQUIRED' in result.stderr, 'GRANT_WRONG_REFUSAL')
            return
        p.check(m.ledger.read_bytes().startswith(before), 'GRANT_REWROTE_HISTORY')
        rows = [json.loads(line) for line in m.ledger.read_bytes()[len(before):].splitlines()]
        p.check(len(rows) == 1 and rows[0].get('t') == 'START'
                and rows[0].get('klass') == 'sudja' and rows[0].get('holder') == 'Extra229'
                and rows[0].get('repoId') == 'dev-harness' and rows[0].get('subjectId') == '141'
                and rows[0].get('rol') == 'critic' and rows[0].get('object') == obj,
                'GRANT_OWN_START_MISSING ' + repr(rows))
        if baseline is not None:
            baseline_result, baseline_rows = baseline
            p.check((result.returncode, result.stdout, result.stderr) ==
                    (baseline_result.returncode, baseline_result.stdout, baseline_result.stderr),
                    'GRANT_FUTURE_DOOR_RESULT_CHANGED')
            p.check([{key: value for key, value in row.items() if key != 'at'} for row in rows]
                    == baseline_rows, 'GRANT_FUTURE_DOOR_EFFECT_CHANGED')
            print('GRANT229 future door before/after: identical rc/output/START; timestamps excluded')
        # Release through the actual public door; the next attempt must fail even
        # if the extra attempt ended technically or a grant row is replayed.
        m.zhurnal('Extra229', sdal=True)
        p.command(p.old.osvobodit(door, m, '141', 'Extra229'), 0)
        if name == 'grant-replayed-row':
            append(m, record)
        if name == 'grant-new-commit':
            # R-1411: a NEW published owner commit gives exactly one more START;
            # replaying that spent commit afterwards gives nothing.
            renewed = authorization(p, m, obj, name, bare)
            p.check(renewed['authorization'] != record['authorization'], 'GRANT_NEW_COMMIT_SAME_ID')
            append(m, renewed)
            before_new = m.ledger.read_bytes()
            result = p.old.sudit(door, m, p.attempt(m, 'critic', 'ExtraNew229', obj))
            p.command(result, 0)
            p.check(m.ledger.read_bytes().startswith(before_new), 'GRANT_NEW_COMMIT_REWROTE_HISTORY')
            rows = [json.loads(line) for line in m.ledger.read_bytes()[len(before_new):].splitlines()]
            p.check(len(rows) == 1 and rows[0].get('t') == 'START'
                    and rows[0].get('holder') == 'ExtraNew229' and rows[0].get('object') == obj,
                    'GRANT_NEW_COMMIT_NO_START ' + repr(rows))
            m.zhurnal('ExtraNew229', sdal=True)
            p.command(p.old.osvobodit(door, m, '141', 'ExtraNew229'), 0)
            append(m, renewed)
        before_second = m.ledger.read_bytes()
        result = p.old.sudit(door, m, p.attempt(m, 'critic', 'ExtraAgain229', obj))
        diagnosis = 'BUDGET_EXHAUSTED' if name == 'grant-stop' else 'ARBITRATION_REQUIRED'
        p.command(result, 1, diagnosis)
        p.check(m.ledger.read_bytes() == before_second, 'GRANT_SECOND_USE_WROTE_START')
        print('GRANT229', name, 'one START; second refused; history unchanged')
