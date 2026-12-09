#!/usr/bin/env python3
"""Real Git/CLI worlds; mutants must fail their own assertion, not any refusal."""
import argparse
import ast
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
sys.dont_write_bytecode = True
from build import BASE, FILES, MUTATIONS, reference, mutate
from committed import COMMITTED_CASES, committed_cell

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
ENV = {**os.environ, 'GIT_CONFIG_GLOBAL': '/dev/null', 'GIT_CONFIG_SYSTEM': '/dev/null',
       'GIT_CONFIG_NOSYSTEM': '1', 'HARNESS_PROJECT_LAYER_ROOT': ''}
CASES = ('repeat', 'same-subject', 'clean', 'accept', 'foreign-repo', 'other-session',
         'outside-section', 'arbiter', 'receipt', 'off-path-receipt', 'project-receipt',
         'project-off-path-receipt', 'prefix-dir-receipt', 'prefix-file-receipt', 'nested-receipt',
         'project-prefix-dir-receipt', 'project-prefix-file-receipt', 'project-nested-receipt',
         'case-title-receipt', 'case-upper-receipt', 'misplaced-component-receipt',
         'project-case-title-receipt', 'project-case-upper-receipt', 'project-misplaced-component-receipt',
         'wrong-author', 'wrong-scope', 'wrong-class',
         'uncommitted-receipt', 'wrong-evidence', 'prepare', 'precritic', 'spawn-wiring',
         'behind-below', 'behind-equal', 'behind-above', 'behind-layer', 'behind-invalid',
         'behind-absent', 'ledger-broken', 'prepare-arbiter', 'repeat-reviewer', 'repeat-adversary', 'project-paths')
HISTORICAL_CASES = (
    'historical-empty', 'historical-missing-call', 'historical-extended-status',
    'historical-phrase', 'historical-mixed', 'historical-mixed-receipt',
    'historical-git-error', 'historical-profile-error', 'historical-ledger-error',
    'historical-record-error', 'historical-record-schema-error', 'historical-state-error',
    'historical-arbiter', 'historical-valid', 'historical-non-utf8')
CASES += HISTORICAL_CASES
CASES += COMMITTED_CASES


class Infrastructure(Exception):
    pass


class Red(Exception):
    def __init__(self, reason, detail):
        self.reason = reason
        super().__init__(reason + ' ' + detail)


def run(argv, cwd=None, env=None):
    return subprocess.run([str(a) for a in argv], cwd=cwd, env={**ENV, **(env or {})},
                          capture_output=True, text=True, timeout=45)


def git(repo, *args, author='critic'):
    p = run(['git', '-C', repo, '-c', 'user.name=' + author, '-c', 'user.email=' + author + '@test.local',
             '-c', 'commit.gpgsign=false', *args])
    if p.returncode:
        raise Infrastructure('GIT ' + p.stderr)
    return p.stdout.strip()


def world(base, verdict_dir='verdicts'):
    repo, state = base / 'repo', base / 'state'
    repo.mkdir(); state.mkdir()
    git(repo, 'init', '-q')
    git(repo, 'commit', '-q', '--allow-empty', '-m', 'base')
    profile = json.loads((ROOT / 'harness.project.json').read_text())
    profile.pop('contextPack', None)
    profile['repoId'] = 'world171'
    profile['workflowPaths']['verdicts'] = verdict_dir
    profile['git']['behindWarningCommits'] = 2
    layer = json.loads((ROOT / 'registry/harness-project.json').read_text())
    layer['defaults'].pop('contextPack', None)
    (repo / 'registry').mkdir()
    for directory in ('contracts', verdict_dir, 'fixtures', '.github/workflows'):
        (repo / directory).mkdir(parents=True, exist_ok=True)
    (repo / '.github/workflows/ci.yml').write_text('name: fixture\n')
    (repo / 'contracts/363-proba.md').write_text('# Проба\nКЛАСС РИСКА: обычный\n')
    (repo / 'registry/harness-project.json').write_text(json.dumps(layer))
    (repo / 'harness.project.json').write_text(json.dumps(profile))
    (state / 'uchet.jsonl').write_text('')
    return repo, state


def verdict(repo, state, subject, number, status='блок', outcome='FAIL', foreign=False, outside=False,
            transform=None):
    obj = git(repo, 'rev-parse', 'HEAD')
    holder = 'Judge.' + subject + '.' + str(number)
    profile = json.loads((repo / 'harness.project.json').read_text())
    directory = repo / profile['workflowPaths']['verdicts'] / 'critic'
    directory.mkdir(parents=True, exist_ok=True)
    path = directory / ('contracts-' + subject + '-v1' + ('b' if number == 2 else '') + '.md')
    text = (outcome + '\nOBJECT=' + obj + '\nСУД: предмет=' + subject + '; роль=critic; вызов=' + str(number)
            + '; сессия=' + holder + ';\n## Карта классов\n')
    for n in range(1, 18):
        text += f'К-{n:02}: {status if n == 6 else "н/п"} — вход {subject}\n'
    if outside:
        text = text.replace('К-06: блок —', 'К-06: чисто —') + '\n## Проза\nК-06: блок — не в карте\n'
    if transform is not None:
        text = transform(text)
    path.write_text(text)
    git(repo, 'add', str(path.relative_to(repo)))
    git(repo, 'commit', '-q', '-m', holder)
    sha = git(repo, 'rev-parse', 'HEAD')
    event = {'t': 'START', 'repoId': 'foreign171' if foreign else 'world171', 'subjectId': subject,
             'klass': 'sudja', 'rol': 'critic', 'object': obj, 'holder': holder}
    with (state / 'uchet.jsonl').open('a') as f:
        f.write(json.dumps(event) + '\n')
    return sha


def receipt(repo, state, ids, name):
    record = {'scope': hashlib.sha256(str(state.resolve()).encode()).hexdigest(),
              'repoId': 'world171', 'class': 'К-06', 'verdicts': ids}
    if name == 'wrong-scope':
        record['scope'] = '0' * 64
    if name == 'wrong-class':
        record['class'] = 'К-07'
    if name == 'wrong-evidence':
        record['verdicts'] = [ids[0], git(repo, 'rev-list', '--max-parents=0', 'HEAD')]
    profile = json.loads((repo / 'harness.project.json').read_text())
    directory = repo / profile['workflowPaths']['verdicts']
    paths = {
        'off-path-receipt': 'critic/not-arbitration.md',
        'project-off-path-receipt': 'critic/not-arbitration.md',
        'prefix-dir-receipt': 'arbitration-fake/klass.md',
        'project-prefix-dir-receipt': 'arbitration-fake/klass.md',
        'prefix-file-receipt': 'arbitration-klass.md',
        'project-prefix-file-receipt': 'arbitration-klass.md',
        'nested-receipt': 'arbitration/sub/klass.md',
        'project-nested-receipt': 'arbitration/sub/klass.md',
        'case-title-receipt': 'Arbitration/klass.md',
        'project-case-title-receipt': 'Arbitration/klass.md',
        'case-upper-receipt': 'ARBITRATION/klass.md',
        'project-case-upper-receipt': 'ARBITRATION/klass.md',
        'misplaced-component-receipt': 'critic/arbitration/klass.md',
        'project-misplaced-component-receipt': 'critic/arbitration/klass.md',
    }
    path = directory / paths.get(name, 'arbitration/klass-171.md')
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text('РЕШЕНИЕ\nОДИН-КЛАСС: ' + json.dumps(record, ensure_ascii=False) + '\n')
    if name != 'uncommitted-receipt':
        git(repo, 'add', str(path.relative_to(repo)))
        git(repo, 'commit', '-q', '-m', 'class arbitration', author='critic' if name == 'wrong-author' else 'arbiter')


def assertion(p, rc, stdout, stderr):
    # Infrastructure never counts as catching a semantic mutant.
    if p.stderr.startswith('Traceback (most recent call last):'):
        raise Infrastructure('SUBJECT_CRASH ' + p.stderr)
    if p.returncode == 2 and rc != 2:
        if p.stderr.startswith('использование:'):
            raise Red('CAPABILITY_ABSENT', p.stderr.splitlines()[0])
        raise Infrastructure('SUBJECT_UNAVAILABLE ' + p.stderr)
    if p.returncode != rc:
        raise Red('RESULT_RC', f'{p.returncode}!={rc}; stdout={p.stdout!r}; stderr={p.stderr!r}')
    if stdout is not None and p.stdout != stdout:
        raise Red('RESULT_STDOUT', repr(p.stdout) + ' != ' + repr(stdout))
    if stderr is not None and p.stderr != stderr:
        raise Red('RESULT_DIAG', repr(p.stderr) + ' != ' + repr(stderr))


def historical_cell(source, name, base):
    repo, state = world(base)
    first = verdict(repo, state, '361', 1)
    expected_rc, expected_stderr = 0, ''
    if name in ('historical-empty', 'historical-missing-call', 'historical-extended-status',
                'historical-phrase', 'historical-mixed', 'historical-mixed-receipt',
                'historical-arbiter'):
        subject = '090' if name == 'historical-extended-status' else '362'
        if name in ('historical-mixed', 'historical-mixed-receipt'):
            second = verdict(repo, state, '362', 1)
            subject = '363'
            expected_rc = 1
        number = 2 if name == 'historical-missing-call' else 1
        if name in ('historical-empty', 'historical-arbiter'):
            transform = lambda text: text.replace('\nК-', '\n- К-')
            reason = 'карта 0 строк: нет:' + ''.join(f' К-{n:02}' for n in range(1, 18))
        else:
            status = {
                'historical-missing-call': 'без изменений с вызова 1',
                'historical-extended-status': 'чисто по дельте — вход ' + subject,
            }.get(name, 'проверены гейты выше')
            transform = lambda text: text.replace(
                'К-17: н/п — вход ' + subject, 'К-17: ' + status)
            reason = ('отсутствует вызов 1 (К-17)' if name == 'historical-missing-call' else
                      'статус вне алфавита (чисто|блок|н/п|ссылка) или нет « — »: К-17: ' + status)
        commit = verdict(repo, state, subject, number, transform=transform)
        path = f'verdicts/critic/contracts-{subject}-v1' + ('b' if number == 2 else '') + '.md'
        # Literal policy expectation is frozen in memory before invoking the subject.
        warning = 'ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED ' + json.dumps(
            {'commit': commit, 'path': path, 'reason': reason},
            ensure_ascii=False, separators=(',', ':')) + '\n'
        expected_stderr = warning
        if name == 'historical-mixed':
            expected_stderr += 'ОТКАЗ: ODIN_KLASS К-06\n'
        if name == 'historical-mixed-receipt':
            receipt(repo, state, [first, second], 'receipt')
            expected_rc = 0
        if name == 'historical-arbiter':
            expected_stderr = ''
    elif name == 'historical-non-utf8':
        # Б1 09.12: публикация через `tee | head` обрезала вердикт на 8192 байте
        # посреди кириллицы. Такой blob — историческая карта вне грамматики:
        # пропуск целиком с адресным предупреждением (слово владельца
        # harness/ODIN-KLASS-UTF8), а не отказ инструмента; его блок не считается.
        verdict(repo, state, '362', 1, transform=lambda text: text + '\n## Проза\nусечено')
        path = 'verdicts/critic/contracts-362-v1.md'
        data = (repo / path).read_bytes()[:-1]
        (repo / path).write_bytes(data)
        git(repo, 'add', path)
        git(repo, 'commit', '-q', '--amend', '--no-edit')
        commit = git(repo, 'rev-parse', 'HEAD')
        try:
            data.decode('utf-8')
            raise Infrastructure('FIXTURE_DECODES ' + path)
        except UnicodeDecodeError as error:
            reason = 'blob не UTF-8: ' + str(error)
        expected_stderr = 'ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED ' + json.dumps(
            {'commit': commit, 'path': path, 'reason': reason},
            ensure_ascii=False, separators=(',', ':')) + '\n'
    elif name == 'historical-valid':
        verdict(repo, state, '362', 1, status='чисто')
    elif name in ('historical-record-error', 'historical-record-schema-error'):
        path = repo / 'verdicts/arbitration/broken.md'
        path.parent.mkdir(parents=True)
        path.write_text('РЕШЕНИЕ\nОДИН-КЛАСС: ' +
                        ('{' if name == 'historical-record-error' else '{}') + '\n')
        git(repo, 'add', str(path.relative_to(repo)))
        git(repo, 'commit', '-q', '-m', 'invalid receipt', author='arbiter')
    elif name == 'historical-profile-error':
        (repo / 'harness.project.json').write_text('{broken\n')
    elif name == 'historical-ledger-error':
        (state / 'uchet.jsonl').write_text('{broken\n')
    head = git(repo, 'rev-parse', 'HEAD')
    before = (state / 'uchet.jsonl').read_bytes()
    if name == 'historical-git-error':
        # Real Git failure, not a fake Git/PATH: retain refs and remove the named object.
        (repo / '.git/objects' / head[:2] / head[2:]).unlink()
    helper = source / 'scripts/lib_klass_nahodki.py'
    if not helper.is_file():
        raise Red('CAPABILITY_ABSENT', str(helper))
    state_arg = base / 'missing-state' if name == 'historical-state-error' else state
    cmd = ['python3', helper, '--repo', repo, '--sostojanie', state_arg,
           '--role', 'arbiter' if name == 'historical-arbiter' else 'critic']
    if name.endswith('-error'):
        prefixes = {
            'historical-git-error': 'TOOL_UNAVAILABLE ',
            'historical-profile-error': 'TOOL_UNAVAILABLE ',
            'historical-ledger-error': 'Expecting property name enclosed in double quotes:',
            'historical-record-error': 'Expecting property name enclosed in double quotes:',
            'historical-record-schema-error': "'scope' is a required property",
            'historical-state-error': 'STATE_UNAVAILABLE',
        }
        expected_prefix = 'NOT_IMPLEMENTED: ODIN_KLASS_UNAVAILABLE ' + prefixes[name]
        p = run(cmd, env={'HARNESS_PROJECT_LAYER_ROOT': str(repo)})
        if p.stderr.startswith('Traceback (most recent call last):'):
            raise Infrastructure('SUBJECT_CRASH ' + p.stderr)
        if p.returncode != 2:
            raise Red('RESULT_RC', repr((p.returncode, p.stdout, p.stderr)))
        if p.stdout != '' or not p.stderr.startswith(expected_prefix):
            raise Red('RESULT_DIAG', repr((p.stdout, p.stderr)) + ' expected ' + expected_prefix)
    else:
        p = run(cmd, env={'HARNESS_PROJECT_LAYER_ROOT': str(repo)})
        # Only the specified old policy refusal is a product red, not an infrastructure red.
        if p.returncode == 2 and p.stderr.startswith('NOT_IMPLEMENTED: ODIN_KLASS_UNAVAILABLE KARTA_INVALID '):
            raise Red('RESULT_RC', f'2!={expected_rc}; stdout={p.stdout!r}; stderr={p.stderr!r}')
        # Pre-hotfix refusal on a non-UTF-8 blob (harness-stable/13) is the product red of this cell.
        if (name == 'historical-non-utf8' and p.returncode == 2 and p.stderr.startswith(
                'NOT_IMPLEMENTED: ODIN_KLASS_UNAVAILABLE KARTA_UNAVAILABLE KARTA_REGISTRY_INVALID')):
            raise Red('RESULT_RC', f'2!={expected_rc}; stdout={p.stdout!r}; stderr={p.stderr!r}')
        assertion(p, expected_rc, '', expected_stderr)
    if before != (state / 'uchet.jsonl').read_bytes() or head != git(repo, 'rev-parse', 'HEAD'):
        raise Red('STATE_CHANGED', 'historical policy changed HEAD/ledger')


def cell(source, name, base):
    if name in COMMITTED_CASES:
        committed_cell(source, name, base, sys.modules[__name__])
        return
    if name in HISTORICAL_CASES:
        historical_cell(source, name, base)
        return
    repo, state = world(base, '.harness/court' if name in
                        ('project-paths', 'project-receipt', 'project-off-path-receipt',
                         'project-prefix-dir-receipt', 'project-prefix-file-receipt',
                         'project-nested-receipt', 'project-case-title-receipt',
                         'project-case-upper-receipt', 'project-misplaced-component-receipt') else 'verdicts')
    if name.startswith('behind-'):
        profile = json.loads((repo / 'harness.project.json').read_text())
        if name in ('behind-layer', 'behind-absent'):
            profile['git'].pop('behindWarningCommits')
        if name == 'behind-invalid':
            profile['git']['behindWarningCommits'] = True
        (repo / 'harness.project.json').write_text(json.dumps(profile))
        if name == 'behind-layer':
            path = repo / 'registry/harness-project.json'
            layer = json.loads(path.read_text())
            layer['defaults']['git']['behindWarningCommits'] = 2
            path.write_text(json.dumps(layer))
        git(repo, 'branch', 'wip/361/architect')
        count = {'behind-below': 1, 'behind-equal': 2}.get(name, 3)
        for n in range(count):
            git(repo, 'commit', '-q', '--allow-empty', '-m', 'main-' + str(n))
        git(repo, 'update-ref', 'refs/remotes/origin/main', 'HEAD')
        head = git(repo, 'rev-parse', 'HEAD')
        if '--behind' not in (source / 'ops/server/user/orch-tablo').read_text():
            raise Red('CAPABILITY_ABSENT', 'orch-tablo --behind')
        p = run(['python3', source / 'ops/server/user/orch-tablo', '--behind', '--repo', repo,
                 '--branch', 'wip/361/architect'], env={'HARNESS_PROJECT_LAYER_ROOT': str(repo)})
        if name == 'behind-invalid':
            if p.returncode != 2 or not p.stderr.startswith('NOT_IMPLEMENTED: BEHIND_UNAVAILABLE PROFILE_UNAVAILABLE'):
                raise Red('RESULT_DIAG', repr((p.returncode, p.stderr)))
        else:
            expected = 'ОТСТАВАНИЕ wip/361/architect: 3 > 2\n' if name in ('behind-above', 'behind-layer') else ''
            assertion(p, 0, expected, '')
        if git(repo, 'rev-parse', 'HEAD') != head:
            raise Red('STATE_CHANGED', 'tablo changed HEAD')
        return
    first = verdict(repo, state, '361', 1)
    subject = '361' if name == 'same-subject' else '362'
    second = verdict(repo, state, subject, 2 if subject == '361' else 1,
                     status='чисто' if name == 'clean' else 'блок',
                     outcome='accept' if name == 'accept' else 'FAIL',
                     foreign=name == 'foreign-repo', outside=name == 'outside-section')
    if name in ('receipt', 'off-path-receipt', 'project-receipt', 'project-off-path-receipt',
                'prefix-dir-receipt', 'prefix-file-receipt', 'nested-receipt',
                'project-prefix-dir-receipt', 'project-prefix-file-receipt', 'project-nested-receipt',
                'case-title-receipt', 'case-upper-receipt', 'misplaced-component-receipt',
                'project-case-title-receipt', 'project-case-upper-receipt', 'project-misplaced-component-receipt',
                'wrong-author', 'wrong-scope', 'wrong-class', 'uncommitted-receipt', 'wrong-evidence'):
        receipt(repo, state, [first, second], name)
    if name == 'other-session':
        state = base / 'other-state'
        state.mkdir(); (state / 'uchet.jsonl').write_text('')
    if name == 'ledger-broken':
        (state / 'uchet.jsonl').write_text('{broken\n')
    before = (state / 'uchet.jsonl').read_bytes()
    head = git(repo, 'rev-parse', 'HEAD')
    helper = source / 'scripts/lib_klass_nahodki.py'
    if name in ('prepare', 'prepare-arbiter'):
        cmd = ['bash', source / 'scripts/pre_judge.sh', 'prepare', '--repo', repo, '--sostojanie', state,
               '--branch', 'wip/363/architect']
        if name == 'prepare-arbiter':
            cmd += ['--role', 'arbiter']
    elif name == 'precritic':
        cmd = ['bash', source / 'scripts/pre_critic.sh', '--repo', repo, '--sostojanie', state, 'contracts/363-proba.md']
    elif name == 'spawn-wiring':
        journals = base / 'journals'; journals.mkdir()
        event = base / 'event.json'
        event.write_text(json.dumps({'tasks': [{'agent': 'critic', 'name': 'Judge363',
                                              'task': 'SUBJECT=363\nOBJECT=' + head}]}))
        cmd = ['bash', source / 'scripts/zamok_predmeta.sh', '--sudit', '--repo', repo,
               '--sostojanie', state, '--zhurnaly', journals, event]
    else:
        if not helper.is_file():
            raise Red('CAPABILITY_ABSENT', 'scripts/lib_klass_nahodki.py')
        cmd = ['python3', helper, '--repo', repo, '--sostojanie', state,
               '--role', {'arbiter': 'arbiter', 'repeat-reviewer': 'reviewer',
                          'repeat-adversary': 'adversary'}.get(name, 'critic')]
    p = run(cmd, env={'HARNESS_PROJECT_LAYER_ROOT': str(repo)})
    green = name in ('same-subject', 'clean', 'accept', 'foreign-repo', 'outside-section',
                     'other-session', 'receipt', 'project-receipt', 'nested-receipt',
                     'project-nested-receipt', 'arbiter')
    if name == 'prepare-arbiter':
        assertion(p, 1, '', f'ОТКАЗ: VETKA_NET_LOKALNO\nлокальной ветки wip/363/architect нет: {repo}\n')
    elif name == 'ledger-broken':
        if p.returncode != 2 or not p.stderr.startswith('NOT_IMPLEMENTED: ODIN_KLASS_UNAVAILABLE '):
            raise Red('RESULT_DIAG', repr((p.returncode, p.stderr)))
    else:
        assertion(p, 0 if green else 1, '', '' if green else 'ОТКАЗ: ODIN_KLASS К-06\n')
    if before != (state / 'uchet.jsonl').read_bytes() or head != git(repo, 'rev-parse', 'HEAD'):
        raise Red('STATE_CHANGED', 'class door changed history/ledger')


def cells(source, names, temp):
    failures = []
    for index, name in enumerate(names):
        base = temp / str(index)
        base.mkdir()
        try:
            cell(source, name, base)
        except Red as error:
            failures.append((name, error.reason))
            print('KRASNO', name, str(error), flush=True)
    print(f'KLETKI={len(names)} ZELENYE={len(names)-len(failures)} KRASNYE={len(failures)}', flush=True)
    return failures


def main():
    p = argparse.ArgumentParser()
    modes = p.add_mutually_exclusive_group(required=True)
    for name in ('model', 'stabs', 'catalog', 'sintaksis'):
        modes.add_argument('--' + name, action='store_true')
    modes.add_argument('--repo', type=Path)
    p.add_argument('--case', choices=CASES)
    args = p.parse_args()
    try:
        if args.catalog:
            assert len(CASES) == len(set(CASES)) and CASES and MUTATIONS
            for _, _, _, bindings in MUTATIONS.values():
                assert bindings and all(case in CASES and reason for case, reason in bindings)
            print(f'CELLS={len(CASES)} STABS={len(MUTATIONS)} BINDINGS={sum(len(v[3]) for v in MUTATIONS.values())}')
            return 0
        if args.sintaksis:
            for file in HERE.glob('*.py'):
                ast.parse(file.read_text())
            shell = HERE / 'red_klass_nahodki_171.sh'
            for cmd in (['bash', '-n', shell], [os.environ['VALIDATE_STD_SHELLCHECK'], shell]):
                result = run(cmd)
                if result.returncode:
                    raise Infrastructure(result.stdout + result.stderr)
            (ROOT / 'tmp').mkdir(exist_ok=True)
            with tempfile.TemporaryDirectory(prefix='syntax171-', dir=ROOT / 'tmp') as scratch:
                target = Path(scratch)
                reference(target)
                for path in FILES:
                    if path.endswith('.sh'):
                        result = run(['bash', '-n', target / path])
                        if result.returncode:
                            raise Infrastructure(result.stderr)
            print('SYNTAX rc=0')
            return 0
        # All writable scratch stays in this isolated tree, never in the delivery WORKTREE.
        (ROOT / 'tmp').mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(prefix='klass171-', dir=ROOT / 'tmp') as scratch:
            temp = Path(scratch)
            source = args.repo.resolve() if args.repo else temp / 'reference'
            if not args.repo:
                reference(source)
            if args.stabs:
                control = temp / 'control'; control.mkdir()
                if cells(source, CASES, control):
                    raise Infrastructure('HONEST_CONTROL_RED')
                caught = 0
                for name, (_, _, _, bindings) in MUTATIONS.items():
                    target = temp / ('mutant-' + name)
                    shutil.copytree(source, target)
                    mutate(target, name)
                    for number, (case, reason) in enumerate(bindings):
                        place = temp / ('case-' + name + '-' + str(number)); place.mkdir()
                        try:
                            cell(target, case, place)
                        except Red as error:
                            if error.reason != reason:
                                raise Infrastructure(f'WRONG_CAUSE {name}/{case}: {error.reason}!={reason}')
                            print('POIMAN', name, case, error.reason, flush=True)
                            caught += 1
                        else:
                            print('STAB_ZHIV', name, case)
                            return 1
                print(f'STABS={len(MUTATIONS)} BINDINGS={caught} ZHIVYH=0')
                return 0
            work = temp / 'worlds'; work.mkdir()
            return int(bool(cells(source, [args.case] if args.case else CASES, work)))
    except (Infrastructure, OSError, ValueError, KeyError, AssertionError, subprocess.SubprocessError) as error:
        print('NOT_IMPLEMENTED:', str(error), file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
