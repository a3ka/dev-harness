#!/usr/bin/env python3
"""246: actual accounting, lock and freeze CLIs; private Git/origin per case."""
import argparse
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
sys.dont_write_bytecode = True
from build import BASE, G4_NEW, HEADING, MUTATIONS, NORM, ROLES, installation, reference, mutate

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
spec = importlib.util.spec_from_file_location('policy229', ROOT / 'fixtures/workshop_project/judges_policy_229/probe.py')
jp = importlib.util.module_from_spec(spec)
# The borrowed probe imports its own sibling build module. Keep that import
# separate from this family's already-loaded build, even as 229 gains exports.
family_build = sys.modules.pop('build')
family_path = sys.path[:]
try:
    spec.loader.exec_module(jp)
finally:
    sys.modules['build'] = family_build
    sys.path[:] = family_path
CASES = tuple('account-' + role + '-' + mode for role in ('critic', 'adversary', 'reviewer')
              for mode in ('repair', 'ordinary')) + (
    'account-history', 'account-freeze', 'lock-repair', 'lock-same-object', 'lock-invalid', 'helper-valid', 'helper-invalid',
    'cross-reviewer-after-adversary', 'cross-adversary-after-reviewer',
    'invalid-role-adversary', 'invalid-role-reviewer', 'proof-judge-author',
    'proof-valid', 'proof-missing-block', 'proof-missing-reference', 'proof-non-descendant',
    'proof-foreign-subject', 'proof-foreign-repo', 'proof-foreign-role', 'proof-substring',
    'proof-block-substring', 'proof-unaddressed', 'proof-accept', 'proof-wrong-author',
    'proof-duplicate', 'proof-no-evidence', 'proof-stale', 'proof-stale-addressed', 'proof-equal-object',
    'freeze-repair', 'freeze-invalid-receipt', 'freeze-text-repair', 'freeze-second-repair', 'freeze-ordinary-cap', 'freeze-one', 'freeze-second-cap',
    'freeze-arbiter', 'freeze-foreign-arbiter', 'future-snapshot') + tuple('norm-' + r for r in ROLES) \
    + ('norm-g4-config', 'norm-g4-role')
INVALID = {'missing-block', 'missing-reference', 'non-descendant', 'foreign-subject',
           'foreign-repo', 'foreign-role', 'block-substring', 'unaddressed', 'accept',
           'wrong-author', 'judge-author', 'duplicate', 'no-evidence', 'stale', 'equal-object'}
# The reviewer-red production candidate differs only on the two cross-class paths.
PRODUCTION_RED = {'cross-reviewer-after-adversary', 'cross-adversary-after-reviewer'}


class Infrastructure(RuntimeError):
    pass


class Red(AssertionError):
    pass


def require(condition, reason):
    if not condition:
        raise Red(reason)


def run(argv, cwd=None):
    p = subprocess.run([str(x) for x in argv], cwd=cwd, capture_output=True, text=True,
                       env={**os.environ, 'GIT_CONFIG_GLOBAL': '/dev/null', 'GIT_CONFIG_SYSTEM': '/dev/null',
                            'TMPDIR': jp.old.GIT_ENV['TMPDIR']}, timeout=120)
    if 'Traceback (most recent call last):' in p.stderr:
        raise Infrastructure('SUBJECT_CRASH ' + p.stderr)
    return p


def git(repo, *args, author='implementer'):
    p = run(['git', '-C', repo, '-c', 'user.name=' + author, '-c', 'user.email=' + author + '@fixture.invalid',
             '-c', 'commit.gpgsign=false', *args])
    if p.returncode:
        raise Infrastructure('GIT ' + p.stderr)
    return p.stdout.strip()


def commit(repo, message, author='implementer'):
    git(repo, 'add', '-A')
    git(repo, 'commit', '-qm', message, author=author)
    return git(repo, 'rev-parse', 'HEAD')


def line(prefix, row):
    return prefix + json.dumps(row, sort_keys=True, separators=(',', ':'), ensure_ascii=False)


def make_proof(repo, role='critic', subject='141', variant='valid', path=None):
    path = path or f'verdicts/{"review" if role == "reviewer" else role}/contracts-{subject}-v1.md'
    target = repo / 'subject.txt'
    if not target.exists():
        target.write_text('broken\n')
        commit(repo, 'supported input')
    checked = git(repo, 'rev-parse', 'HEAD')
    actual_subject = '999' if variant == 'foreign-subject' else subject
    defect = {'id': 'B1', 'paths': ['subject.txt'], 'evidence': 'reproduce: subject.txt contains broken; rc=1'}
    if variant == 'stale-addressed':
        # The newer same-class verdict lands inside the block paths: STALE_VERDICT
        # is the only distinguisher, UNADDRESSED_DIFF cannot fire (Crit246a advice 1).
        defect['paths'].append(path)
    if variant == 'contract-diff':
        defect['paths'].append('contracts/001-x.md')
    if variant == 'no-evidence':
        defect['evidence'] = ''
    heading = ('quoted ## БЛОК B1' if variant == 'block-substring' else '## БЛОК B1')
    first = 'accept' if variant == 'accept' else 'FAIL'
    body = (first + '\nOBJECT=' + checked + '\nСУД: repo=dev-harness; предмет=' + actual_subject
            + '; роль=' + role + '; сессия=Previous246\n' + heading + '\n'
            + ('' if variant == 'missing-block' else line('JUDGES_DEFECT ', defect) + '\n'))
    p = repo / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(body)
    author = 'architect' if variant == 'wrong-author' else (
        'reviewer' if variant == 'judge-author' else role)
    verdict = commit(repo, 'committed concrete defect', author)
    if variant in ('stale', 'stale-addressed'):
        p.write_text(body + '\nСОВЕТ: next verdict\n')
        commit(repo, 'newer verdict', role)
    row = {'repoId': 'other' if variant == 'foreign-repo' else 'dev-harness',
           'subjectId': actual_subject, 'role': 'adversary' if variant == 'foreign-role' else role,
           'verdictCommit': verdict, 'verdictPath': path, 'blockId': 'B1'}
    if variant == 'missing-reference':
        row.pop('verdictCommit')
    if variant == 'non-descendant':
        # A real sibling commit with a plausible proof, not an absent Git object.
        git(repo, 'checkout', '-q', '--detach', checked)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(body)
    target.write_text('fixed\n')
    if variant == 'contract-diff':
        contract = repo / 'contracts/001-x.md'
        contract.write_text(contract.read_text() + '\nchanged contract text\n')
    if variant == 'unaddressed':
        (repo / 'unrelated.txt').write_text('new feature\n')
    receipt = line('JUDGES_REPAIR ', row)
    if variant == 'substring':
        receipt = 'quoted ' + receipt
    if variant == 'duplicate':
        receipt += '\n' + receipt
    obj = commit(repo, 'addressed fix\n\n' + receipt)
    if variant == 'equal-object':
        obj = checked
    return obj, checked, verdict


def world(tmp, role='critic', variant='valid'):
    m, wt, branch, _ = jp.world(str(tmp))
    obj, checked, verdict = make_proof(m.repo, role=role, variant=variant)
    # Deliberately exhausted substantive budget, same class; two genuine START/RELEASE pairs.
    for i in range(2):
        m.start('141', 'Earlier' + str(i), klass='sudja', rol=role, obj=checked, zanyat=False)
        m.release('141', 'Earlier' + str(i), 'verdikt_zakommiten')
    return m, Path(wt), branch, obj, checked, verdict


def accounting(source, m, role, obj, phase='spawn'):
    return run(['python3', '-B', source / 'scripts/judges_policy.py', 'accounting', '--repo', m.repo,
                '--ledger', m.ledger, '--repo-id', 'dev-harness', '--subject', '141',
                '--role', role, '--object', obj, '--phase', phase])


def check_repair(p, reason='REPAIR_WARNING'):
    require(p.returncode == 0 and p.stdout == 'repair\n' and p.stderr == '',
            reason + ' ' + repr((p.returncode, p.stdout, p.stderr)))


def ordinary(p, reason='ORDINARY_BUDGET'):
    require(p.returncode == 0 and p.stdout.startswith('WARNING ARBITRATION_REQUIRED ')
            and p.stderr.startswith('ПРЕДУПРЕЖДЕНИЕ: ARBITRATION_REQUIRED '),
            reason + ' ' + repr((p.returncode, p.stdout, p.stderr)))


def prepare_lock(m, wt, branch, obj, tmp):
    bare = tmp / 'remote/dev-harness.git'
    bare.parent.mkdir()
    git(m.repo, 'init', '-q', '--bare', str(bare))
    git(m.repo, 'remote', 'set-url', 'origin', str(bare))
    git(wt, 'remote', 'set-url', 'origin', str(bare))
    git(wt, 'fetch', '-q', str(m.repo), obj)
    git(wt, 'checkout', '-q', '-B', branch, obj)
    git(wt, 'push', '-q', 'origin', branch)
    git(m.repo, 'fetch', '-q', 'origin', branch)


def cross_class(source, name, tmp):
    _, role, _, owner = name.split('-')
    m, wt, branch, obj, _, _ = world(tmp, role=owner)
    before = m.ledger.read_bytes()
    check_repair(accounting(source, m, owner, obj), 'CROSS_OWNER_REPAIR')
    require(m.ledger.read_bytes() == before, 'CROSS_OWNER_ACCOUNT_CHANGED_LEDGER')
    m.start('141', 'Owner246', klass='sudja', rol=owner, obj=obj, zanyat=False)
    m.release('141', 'Owner246', 'verdikt_zakommiten')
    prepare_lock(m, wt, branch, obj, tmp)
    before = m.ledger.read_bytes()
    helper = run(['python3', '-B', source / 'scripts/judges_repair.py', '--repo', m.repo,
                  '--role', role, '--object', obj, '--subject', '141', '--repo-id', 'dev-harness'])
    helper_ok = (helper.returncode, helper.stdout, helper.stderr) == (0, 'ordinary\n', '')
    require(m.ledger.read_bytes() == before, 'CROSS_HELPER_CHANGED_LEDGER')
    account = accounting(source, m, role, obj)
    # Accounting's established under-budget ordinary status is "retry".
    account_ok = (account.returncode, account.stdout, account.stderr) == (0, 'retry\n', '')
    require(m.ledger.read_bytes() == before, 'CROSS_ACCOUNT_CHANGED_LEDGER')
    # Exercise the real door even when accounting is wrong: both observations
    # belong to this path, not to another cell or an inferred implementation.
    door = jp.old.sudit(source / 'scripts/zamok_predmeta.sh', m,
                        jp.attempt(m, role, 'Other246', obj))
    after = m.ledger.read_bytes()
    suffix = after[len(before):].splitlines() if after.startswith(before) else []
    added = [json.loads(row) for row in suffix]
    start_ok = (len(added) == 1 and added[0].get('t') == 'START'
                and added[0].get('holder') == 'Other246' and added[0].get('rol') == role
                and added[0].get('object') == obj)
    require(helper_ok and account_ok and door.returncode == 0 and start_ok
            and 'ARBITRATION_REQUIRED' not in door.stderr, 'CROSS_ROLE_ORDINARY ' +
            repr({'account': (account.returncode, account.stdout, account.stderr),
                  'helper': (helper.returncode, helper.stdout, helper.stderr),
                  'door': (door.returncode, door.stdout, door.stderr),
                  'added': added, 'prefix_unchanged': after.startswith(before)}))


def freeze_world(source, tmp):
    repo = tmp / 'freeze-repo'
    p = run(['bash', '-c', '. "$1"; make_repo "$2"', 'fixture',
             source / 'fixtures/freeze_contract/_repo.sh', repo])
    if p.returncode:
        raise Infrastructure('FREEZE_WORLD ' + p.stderr)
    jp.profile(repo)
    profile = json.loads((repo / 'harness.project.json').read_text())
    profile['git']['canonicalRemote'] = git(repo, 'remote', 'get-url', 'origin')
    (repo / 'harness.project.json').write_text(json.dumps(profile))
    commit(repo, 'profile before checked object')
    return repo


def freeze(source, repo):
    return run(['bash', source / 'scripts/freeze_contract.sh', 'contracts/001-x.md',
                '246 scoped fixture', repo])


def freeze_case(source, name, tmp):
    repo = freeze_world(source, tmp)
    v = repo / 'verdicts/critic/contracts-001-v1.md'
    if name in ('freeze-second-cap', 'freeze-second-repair'):
        p = freeze(source, repo)
        require(p.returncode == 0, 'FREEZE_BASE ' + p.stderr)
    if name != 'freeze-one':
        if name == 'freeze-second-repair':
            v = repo / 'verdicts/critic/contracts-001-v2.md'
        if name in ('freeze-repair', 'freeze-invalid-receipt', 'freeze-text-repair', 'freeze-second-repair'):
            variant = {'freeze-text-repair': 'contract-diff', 'freeze-invalid-receipt': 'unaddressed'}.get(name, 'valid')
            obj, _, _ = make_proof(repo, subject='001', path=str(v.relative_to(repo)), variant=variant)
            v.write_text('accept\nOBJECT=' + obj + '\n')
            commit(repo, 'accept repaired defect', 'critic')
        else:
            v.write_text('FAIL\n')
            commit(repo, 'ordinary FAIL', 'critic')
            if name == 'freeze-second-cap':
                v = repo / 'verdicts/critic/contracts-001-v2.md'
            v.write_text('accept\n')
            commit(repo, 'ordinary accept', 'critic')
    if name in ('freeze-arbiter', 'freeze-foreign-arbiter'):
        p = repo / 'verdicts/arbitration/decision.md'
        p.parent.mkdir(parents=True)
        p.write_text('РЕШЕНИЕ (контракт ' + ('001' if name == 'freeze-arbiter' else '999') + ')\n')
        commit(repo, 'arbitration', 'arbiter')
    before = git(repo, 'for-each-ref', '--format=%(refname):%(objectname)', 'refs/tags/frozen/')
    p = freeze(source, repo)
    if name == 'freeze-invalid-receipt':
        # Nonconform receipt-OBJECT is a named freeze refusal before any tag (Crit246a advice 2).
        require(p.returncode == 1 and 'ОТКАЗ: JUDGES_REPAIR_INVALID' in p.stderr and 'кап кругов' not in p.stderr,
                'FREEZE_INVALID_RECEIPT ' + repr((p.returncode, p.stdout, p.stderr)))
        require(git(repo, 'for-each-ref', '--format=%(refname):%(objectname)', 'refs/tags/frozen/') == before,
                'FREEZE_INVALID_TAGGED')
    elif name in ('freeze-ordinary-cap', 'freeze-second-cap', 'freeze-foreign-arbiter', 'freeze-text-repair'):
        require(p.returncode == 1 and 'вердикта арбитра по этому предмету нет' in p.stderr,
                'FREEZE_CAP ' + repr((p.returncode, p.stdout, p.stderr)))
        require(git(repo, 'for-each-ref', '--format=%(refname):%(objectname)', 'refs/tags/frozen/') == before,
                'FREEZE_REFUSAL_TAGGED')
    else:
        require(p.returncode == 0, ('FREEZE_REPAIR ' if name in ('freeze-repair', 'freeze-second-repair') else 'FREEZE_HONEST ') + p.stderr)


def cell(source, name, tmp):
    if name.startswith('norm-g4-'):
        # Г-4 migrates by extension only: every 229 sentence stays byte-for-byte
        # in both carriers and only the 246 sentence is added (Crit246a К-03/К-08).
        carrier = name[8:]
        if carrier == 'config':
            value = json.loads((source / 'config/judges-policy.json').read_bytes())['norms']['roles/orchestrator.md']['Г-4']
        else:
            found = [ln for ln in (source / 'roles/orchestrator.md').read_text().splitlines()
                     if ln.startswith('Содержательный предел judges.policy')]
            require(len(found) == 1 and found[0] == G4_NEW, 'G4_MIGRATION_ROLE ' + repr(found))
            return
        require(value == G4_NEW, 'G4_MIGRATION_CONFIG ' + repr(value))
        return
    if name.startswith('norm-'):
        lines = (source / ('roles/' + name[5:] + '.md')).read_text().splitlines()
        require(HEADING in lines and NORM in lines[lines.index(HEADING) + 1:], 'NORM_MISSING ' + name)
        return
    if name.startswith('freeze-'):
        freeze_case(source, name, tmp)
        return
    if name.startswith('cross-'):
        cross_class(source, name, tmp)
        return
    if name.startswith('invalid-role-'):
        # A receipt claiming adversary but carrying critic path/author is not
        # conformant for any class: it must never become another class's ordinary.
        m, _, _, obj, _, _ = world(tmp, variant='foreign-role')
        before = m.ledger.read_bytes()
        p = accounting(source, m, name.removeprefix('invalid-role-'), obj)
        require(p.returncode == 0 and p.stdout.startswith('JUDGES_REPAIR_INVALID ')
                and p.stderr == '', 'INVALID_ALL_ROLES ' + repr((p.returncode, p.stdout, p.stderr)))
        require(m.ledger.read_bytes() == before, 'INVALID_ROLE_CHANGED_LEDGER')
        return
    role = name.split('-')[1] if name.startswith('account-') and name.split('-')[1] in ROLES else 'critic'
    variant = name[6:] if name.startswith('proof-') else (
        'missing-reference' if name in ('lock-invalid', 'helper-invalid') else 'valid')
    m, wt, branch, obj, checked, verdict = world(tmp, role, variant)
    before = m.ledger.read_bytes()
    if name.startswith('helper-'):
        p = run(['python3', '-B', source / 'scripts/judges_repair.py', '--repo', m.repo,
                 '--role', role, '--object', obj, '--subject', '141', '--repo-id', 'dev-harness'])
        if name == 'helper-valid':
            require(p.returncode == 0 and p.stdout == 'repair\n' and p.stderr == '',
                    'HELPER_VALID ' + repr((p.returncode, p.stdout, p.stderr)))
        else:
            require(p.returncode == 1 and p.stderr.startswith('ОТКАЗ: JUDGES_REPAIR_INVALID '),
                    'HELPER_INVALID ' + repr((p.returncode, p.stdout, p.stderr)))
        require(m.ledger.read_bytes() == before, 'HELPER_CHANGED_LEDGER')
        return
    if name == 'future-snapshot':
        # Same immutable input, later own and foreign versions in this world's own bare origin.
        bare = tmp / 'future-origin.git'
        git(m.repo, 'init', '-q', '--bare', str(bare))
        first = accounting(source, m, role, obj)
        first_effect = m.ledger.read_bytes()[len(before):]
        m.ledger.write_bytes(before)
        for tag in ('frozen/contracts/246/2', 'frozen/contracts/998/1'):
            git(m.repo, 'tag', tag, checked)
            git(m.repo, 'push', '-q', str(bare), 'refs/tags/' + tag)
            result = accounting(source, m, role, obj)
            require((result.returncode, result.stdout, result.stderr) ==
                    (first.returncode, first.stdout, first.stderr), 'FUTURE_RESULT')
            require(m.ledger.read_bytes()[len(before):] == first_effect, 'FUTURE_EFFECT')
            m.ledger.write_bytes(before)
        return
    if name.startswith('lock-'):
        prepare_lock(m, wt, branch, obj, tmp)
        if name == 'lock-same-object':
            m.start('141', 'Already246', klass='sudja', rol=role, obj=obj, zanyat=False)
            m.release('141', 'Already246', 'verdikt_zakommiten')
            before = m.ledger.read_bytes()
        event = jp.attempt(m, role, 'Next246', obj)
        p = jp.old.sudit(source / 'scripts/zamok_predmeta.sh', m, event)
        if name == 'lock-invalid':
            require(p.returncode == 1 and 'JUDGES_REPAIR_INVALID' in p.stderr, 'LOCK_PROOF ' + p.stderr)
            require(m.ledger.read_bytes() == before, 'INVALID_PROOF_WROTE_START')
        elif name == 'lock-same-object':
            require(p.returncode == 1 and 'OBJECT_UZHE_SUZHEN' in p.stderr, 'D11_SAME_OBJECT ' + p.stderr)
            require(not any(r.get('holder') == 'Next246' for r in m.ledg()), 'D11_WROTE_START')
        else:
            require(p.returncode == 0 and 'ARBITRATION_REQUIRED' not in p.stderr, 'LOCK_REPAIR ' + p.stderr)
            rows = [r for r in m.ledg() if r.get('holder') == 'Next246' and r.get('t') == 'START']
            require(len(rows) == 1 and rows[0]['object'] == obj, 'REPAIR_START')
        return
    if name == 'account-history':
        # A completed repair remains auditable but does not spend the ordinary search budget.
        m.ledger.write_bytes(b'')
        m.start('141', 'Recheck246', klass='sudja', rol=role, obj=obj, zanyat=False)
        m.release('141', 'Recheck246', 'verdikt_zakommiten')
        jp.profile(m.repo, dict(jp.DATA['defaults'], criticCalls=1))
        before = m.ledger.read_bytes()
        p = accounting(source, m, role, checked)
        require(p.returncode == 0 and p.stdout == 'retry\n' and p.stderr == '',
                'REPAIR_SPENT_BUDGET ' + repr((p.returncode, p.stdout, p.stderr)))
    elif name.startswith('proof-') and variant in INVALID:
        p = accounting(source, m, role, obj)
        # checked itself carries no receipt: equal-object remains ordinary, never an exception.
        if variant == 'equal-object':
            ordinary(p, 'PROOF_KIND')
            return
        if variant == 'judge-author':
            require(p.returncode == 0 and p.stdout == 'JUDGES_REPAIR_INVALID VERDICT_AUTHOR\n'
                    and p.stderr == '', 'VERDICT_AUTHOR ' + repr((p.returncode, p.stdout, p.stderr)))
        require(p.returncode == 0 and p.stdout.startswith('JUDGES_REPAIR_INVALID ') and p.stderr == '',
                'PROOF_INVALID ' + repr((p.returncode, p.stdout, p.stderr)))
    elif name == 'proof-stale-addressed':
        p = accounting(source, m, role, obj)
        require(p.returncode == 0 and p.stdout.startswith('JUDGES_REPAIR_INVALID STALE_VERDICT') and p.stderr == '',
                'STALE_VERDICT ' + repr((p.returncode, p.stdout, p.stderr)))
    elif name.endswith('-ordinary'):
        p = accounting(source, m, role, checked)
        ordinary(p)
        return
    elif name == 'proof-substring':
        p = accounting(source, m, role, obj)
        ordinary(p, 'PROOF_KIND')
        p = accounting(source, m, role, checked)
        ordinary(p)
        return
    else:
        p = accounting(source, m, role, obj, 'freeze' if name == 'account-freeze' else 'spawn')
        check_repair(p)
    require(m.ledger.read_bytes() == before, 'PROOF_OR_REPAIR_CHANGED_LEDGER')


def execute(source, selected, scratch):
    failed = []
    for name in selected:
        with tempfile.TemporaryDirectory(prefix='cell246-', dir=scratch) as tmp:
            try:
                cell(source, name, Path(tmp))
                print('ok', name, flush=True)
            except Red as error:
                failed.append(name)
                print('RED', name, str(error), flush=True)
    print('CELLS', len(selected), 'FAILURES', len(failed), flush=True)
    return failed


def catalog():
    require(CASES and len(CASES) == len(set(CASES)), 'EMPTY_DUPLICATE_CATALOG')
    require(all(v[0] in CASES and v[1] in CASES for v in MUTATIONS.values()), 'UNKNOWN_STAB_CELL')
    print('CELLS', len(CASES), 'STABS', len(MUTATIONS), 'PRODUCTION_RED', len(PRODUCTION_RED))


def main():
    p = argparse.ArgumentParser()
    mode = p.add_mutually_exclusive_group(required=True)
    mode.add_argument('--repo', type=Path)
    for name in ('model', 'catalog', 'stabs', 'sintaksis'):
        mode.add_argument('--' + name, action='store_true')
    p.add_argument('--case', choices=CASES)
    a = p.parse_args()
    scratch = Path(os.environ.get('TMPDIR') or tempfile.gettempdir()).resolve()
    jp.old.GIT_ENV.update({'TMPDIR': str(scratch), 'HOME': os.environ.get('HOME', str(scratch))})
    catalog()
    if a.catalog:
        return 0
    if a.sintaksis:
        for path in HERE.glob('*.py'):
            compile(path.read_text(), str(path), 'exec')
        r = run(['bash', ROOT / 'scripts/validate_std.sh', 'bash', HERE / 'red_bjudzhet_krugov_246.sh'])
        if r.returncode:
            raise Infrastructure(r.stderr)
        print('SYNTAX 0')
        return 0
    with tempfile.TemporaryDirectory(prefix='installation246-', dir=scratch) as tmp:
        source = a.repo.resolve() if a.repo else Path(tmp) / 'installation'
        if not a.repo:
            installation(source)
            reference(source)
        if not a.stabs:
            failures = execute(source, (a.case,) if a.case else CASES, scratch)
            if failures:
                if a.repo and not a.case:
                    require(set(failures) == PRODUCTION_RED, 'UNEXPECTED_PRODUCTION_RED ' + repr(sorted(set(failures) ^ PRODUCTION_RED)))
                return 1
        if a.stabs:
            live = 0
            for name, (red, neighbor, _, _, _, reason) in MUTATIONS.items():
                dest = Path(tmp) / ('stab-' + name)
                shutil.copytree(source, dest)
                mutate(dest, name)
                with tempfile.TemporaryDirectory(prefix='stab246-', dir=scratch) as d:
                    try:
                        cell(dest, red, Path(d))
                        observed = ''
                    except Red as error:
                        observed = str(error)
                with tempfile.TemporaryDirectory(prefix='neighbor246-', dir=scratch) as d:
                    try:
                        cell(dest, neighbor, Path(d))
                    except Red as error:
                        raise Infrastructure('HONEST_NEIGHBOR_FAILED ' + name + ' ' + str(error)) from error
                named = reason in observed
                live += not named
                print('STAB', name, 'NAMED_RED', named, 'HONEST_NEIGHBOR', True, flush=True)
            print('STABS', len(MUTATIONS), 'ЖИВЫХ', live)
            return int(bool(live))
    return 0


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except (OSError, RuntimeError, subprocess.SubprocessError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        raise SystemExit(2)
