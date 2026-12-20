#!/usr/bin/env python3
"""181: настоящие CLI, собственные Git-миры, ожидания до субъекта."""
import argparse
import importlib.util
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE))
import model

# Переиспользуется настоящий публичный done-suite 231, включая его оракул
# annotated tag/HEAD/раздельных труб, а не новый двойник селектора.
sys.path.insert(0, str(HERE.parent / 'done_round_compat_231'))
spec = importlib.util.spec_from_file_location('done231', HERE.parent / 'done_round_compat_231/probe.py')
done = importlib.util.module_from_spec(spec)
spec.loader.exec_module(done)

NAMES = ('lib_karta_sdachi.sh', 'done_contract.sh', 'check_consumers.sh')
BASE = '3b86400f232c57892f9be537f1aef5d93ff28566'
OBSERVED = {}
MAP_CASES = ('map-single', 'map-linear-sdacha', 'map-linear-karta',
             'map-other-judge', 'map-other-first',
             'map-other-object', 'map-parallel', 'map-other-phase',
             'map-identical-blob', 'map-no-object', 'map-other-email-same-name',
             'map-late-fail-empty-delta', 'map-late-fail-early-delta',
             'map-first-crlf-lf-karta', 'map-first-lf-crlf-sdacha',
             'map-first-crlf-equal-karta', 'map-merged-copy')
MAP_CASES += tuple('map-same-commit-' + door + '-' + order
                   for door in ('karta', 'sdacha') for order in ('ab', 'ba'))
CALLS = {
    'sankcija': ([('v1-vyzov5', 'accept', 'SANKCIJA 5')], 0, ''),
    'numeric': ([('v1-vyzov5', 'accept', '5')], 0, ''),
    'fraction': ([('v1-vyzov5', 'accept', '5/5')], 0, ''),
    'conflict': ([('v1-vyzov5', 'accept', 'SANKCIJA 4')], 1, 'VERDICT_ROUND_CONFLICT'),
    'zero': ([('v1-vyzov5', 'accept', 'SANKCIJA 0')], 1, 'VERDICT_ROUND_CONFLICT'),
    'leading-zero': ([('v1-vyzov5', 'accept', 'SANKCIJA 05')], 1, 'VERDICT_ROUND_CONFLICT'),
    'missing': ([('v1-vyzov5', 'accept', 'SANKCIJA')], 1, 'VERDICT_ROUND_CONFLICT'),
    'duplicate': ([('v1-vyzov5', 'accept', 'SANKCIJA 5; вызов=5')], 1, 'VERDICT_ROUND_CONFLICT'),
    'plain': ([('v5', 'accept', 'SANKCIJA 5')], 0, ''),
    'late-fail': ([('v1-vyzov4', 'accept', 'SANKCIJA 4'),
                   ('v1-vyzov5', 'FAIL', 'SANKCIJA 5')], 1, 'LATE'),
}
DONE_CASES = tuple('done-' + role + '-' + name for role in ('review', 'adversary') for name in CALLS)
CONSUMER_CASES = ('consumer-foreign-suffix', 'consumer-foreign-exact',
                  'consumer-own-priority', 'consumer-own-probed',
                  'consumer-other-role', 'consumer-empty-suffix',
                  'consumer-invalid-suffix', 'consumer-extended-name',
                  'consumer-exact-suffixed-zone', 'consumer-wrong-path',
                  'consumer-before-freeze', 'consumer-after-done',
                  'consumer-no-change', 'consumer-literal-metachar')
CONSUMER_CASES += ('consumer-suffixed-zone-prefix',)
CASES = MAP_CASES + DONE_CASES + CONSUMER_CASES


def environment():
    env = {k: v for k, v in os.environ.items()
           if not k.startswith(('GIT_', 'HARNESS_PROJECT_', 'DONE_FORMS_'))}
    env.update(GIT_CONFIG_GLOBAL='/dev/null', GIT_CONFIG_SYSTEM='/dev/null')
    return env


def run(args, cwd=None):
    return subprocess.run([str(a) for a in args], cwd=cwd, env=environment(),
                          capture_output=True, timeout=60)


def git(root, *args):
    p = run(['git', '-C', root, '-c', 'user.name=architect',
             '-c', 'user.email=architect@dev-harness.local',
             '-c', 'core.hooksPath=/dev/null', '-c', 'commit.gpgsign=false', *args])
    if p.returncode:
        raise RuntimeError('GIT ' + repr(args) + repr(p.stderr))
    return p.stdout.decode().strip()


def put(root, path, text):
    dest = root / path
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(text)


def commit(root, message, author=None):
    git(root, 'add', '-A')
    args = ['commit', '-q', '--allow-empty', '-m', message]
    if author:
        args += ['--author', author]
    git(root, *args)
    return git(root, 'rev-parse', 'HEAD')


def state(root):
    # Исключает только .git и сохраняет файлы, refs, индекс и HEAD в ПАМЯТИ.
    files = tuple((str(p.relative_to(root)), p.read_bytes())
                  for p in sorted(root.rglob('*'))
                  if p.is_file() and '.git' not in p.relative_to(root).parts)
    return files, git(root, 'rev-parse', 'HEAD'), git(root, 'show-ref'), (root / '.git/index').read_bytes()


def install(base, candidate):
    tools = base / 'tools'
    shutil.copytree(ROOT / 'scripts', tools / 'scripts')
    shutil.copytree(ROOT / 'config', tools / 'config')
    shutil.copytree(ROOT / 'registry', tools / 'registry')
    put(tools, 'ops/server/validators.tsv', (ROOT / 'ops/server/validators.tsv').read_text())
    for name, data in candidate.items():
        (tools / 'scripts' / name).write_bytes(data)
    return tools


def verdict(obj, *, first='FAIL', block=2, note='ранний', phase='1'):
    lines = [first, 'OBJECT=' + obj,
             'СУД: предмет=777; роль=critic; вызов=1/3; фаза=контракт v' + phase,
             '', '## Карта классов']
    lines += ['К-%02d: %s — вход: %s' % (k, 'блок' if k == block else 'чисто', note)
              for k in range(1, 18)]
    return '\n'.join(lines) + '\n'


def sheet(path, closed):
    lines = ['ПРЕДЫДУЩИЙ ВЕРДИКТ: ' + path, '', '## Двери',
             '- вызов · bash scripts/ok.sh · 0 · 0', '', '## Карта классов']
    lines += ['- К-%02d · чисто · вход: конформный мир 181 · - · -' % k for k in range(1, 18)]
    lines += ['', '## Дельта']
    lines += ['- К-%02d · клетка · bash scripts/ok.sh · 0 · 0' % k for k in closed]
    return '\n'.join(lines) + '\n'


def map_cell(base, tools, case):
    root = base / 'subject'
    root.mkdir()
    git(root, 'init', '-q', '-b', 'main')
    put(root, 'contracts/777-work.md', 'СДАЧА: sdacha.md\n')
    put(root, 'scripts/ok.sh', '#!/usr/bin/env bash\nexit 0\n')
    baseline = commit(root, 'world')
    obj = baseline
    oldpath = 'verdicts/critic/contracts-777-v1-vyzov1.md'
    newpath = oldpath
    old = verdict(obj)
    new = verdict(obj, block=3, note='поздний')
    same_commit = case.startswith('map-same-commit-')
    if same_commit:
        # Reverse which content sorts first; neither blob has a later origin.
        first, second = ('a', 'b') if case.endswith('-ab') else ('b', 'a')
        oldpath = 'verdicts/critic/contracts-777-v1-vyzov1-' + first + '.md'
        newpath = 'verdicts/critic/contracts-777-v1-vyzov1-' + second + '.md'
    if case == 'map-other-phase':
        newpath = 'verdicts/critic/contracts-777-v2-vyzov1.md'
    elif case == 'map-parallel':
        newpath = 'verdicts/critic/contracts-777-v1-vyzov1-side.md'
    if case == 'map-other-first':
        # 263 moves the authorized FAIL/accept transition to its own coverage.
        # Keep this refusal on a genuinely different, non-pair first line.
        new = verdict(obj, first='reject', block=0, note='поздний')
    if case == 'map-other-object':
        new = verdict('e' * 40, block=3, note='поздний')
    if case == 'map-no-object':
        old = old.replace('OBJECT=' + obj + '\n', '')
        new = new.replace('OBJECT=' + obj + '\n', '')
    if case in ('map-first-crlf-lf-karta', 'map-first-crlf-equal-karta'):
        old = old.replace('FAIL\n', 'FAIL\r\n', 1)
    if case in ('map-first-lf-crlf-sdacha', 'map-first-crlf-equal-karta'):
        new = new.replace('FAIL\n', 'FAIL\r\n', 1)
    put(root, oldpath, old)
    if same_commit:
        put(root, newpath, new)
    early = commit(root, 'earlier judgment', 'critic-a <judge@local>')
    if case == 'map-merged-copy':
        git(root, 'branch', 'side', baseline)
    if case == 'map-parallel':
        git(root, 'switch', '-q', '-c', 'side', baseline)
    if case not in ('map-single', 'map-identical-blob') and not same_commit:
        put(root, newpath, new)
        author = ('critic-b <judge@local>' if case == 'map-other-judge' else
                  'critic-a <changed@local>' if case == 'map-other-email-same-name' else
                  'critic-a <judge@local>')
        late = commit(root, 'later judgment', author)
        if case == 'map-parallel':
            if run(['git', '-C', root, 'merge-base', '--is-ancestor', early, late]).returncode != 1:
                raise RuntimeError('PARALLEL_WORLD_INVALID')
            git(root, 'switch', '-q', 'main')
            git(root, 'merge', '-q', '--no-ff', 'side', '-m', 'join independent judgments')
    elif case == 'map-identical-blob':
        put(root, 'verdicts/critic/contracts-777-v1-copy.md', old)
        commit(root, 'same blob at another name', 'critic-b <other@local>')
    if case == 'map-merged-copy':
        git(root, 'switch', '-q', 'side')
        put(root, 'side.txt', 'независимая сторона\n')
        commit(root, 'unrelated side', 'critic-b <other@local>')
        git(root, 'merge', '-q', '--no-ff', 'main', '-m', 'copy judgments from parent')
    current = 'verdicts/critic/contracts-777-v1-vyzov2.md'
    cur = verdict(obj, first='accept', block=0, note='текущий').replace('вызов=1/3', 'вызов=2/3')
    # Ссылка принуждает обе публичные двери действительно строить индекс.
    cur = cur.replace('К-01: чисто — вход: текущий', 'К-01: без изменений с вызова 1')
    put(root, current, cur)
    closed = (2,) if case in ('map-single', 'map-identical-blob', 'map-other-phase') else (3,)
    if case == 'map-late-fail-empty-delta':
        closed = ()
    elif case == 'map-late-fail-early-delta':
        closed = (2,)
    put(root, 'sdacha.md', sheet(current, closed))
    commit(root, 'current presentation')
    reject = case in ('map-other-judge', 'map-other-first', 'map-other-object', 'map-parallel',
                      'map-no-object', 'map-first-crlf-lf-karta', 'map-first-lf-crlf-sdacha')
    reject = reject or same_commit
    karta = case in ('map-linear-karta', 'map-other-judge', 'map-other-first', 'map-other-object',
                     'map-parallel', 'map-no-object', 'map-first-crlf-lf-karta',
                     'map-first-crlf-equal-karta')
    karta = karta or case.startswith('map-same-commit-karta-')
    command = (['bash', tools / 'scripts/check_verdict_karta.sh', root, current] if karta else
               ['bash', tools / 'scripts/check_sdacha.sh', root, 'contracts/777-work.md', '--run'])
    rejection = ('ОТКАЗ: ' + current + ': неоднозначный вызов 1\n' if karta else
                 'ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n')
    expected = ((1, b'', rejection.encode()) if reject else
                (0, ('КАРТА: 17/17 зелёный\n' if karta else
                     'СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=1)\n').encode(), b''))
    if case in ('map-late-fail-empty-delta', 'map-late-fail-early-delta'):
        expected = (1, b'', 'ОТКАЗ: блок К-03 предыдущего вердикта не закрыт в «## Дельта»\n'.encode())
    return check(root, command, expected, case)


REFUSAL = ('потребители 116: писатель scripts/freeze_contract.sh изменён, '
           'потребитель fixtures/reader.sh не верифицирован: нет ПОТРЕБИТЕЛЬ-пробы\n').encode()


def consumer_cell(base, tools, case):
    root = base / 'subject'
    root.mkdir()
    git(root, 'init', '-q', '-b', 'main')
    remote = base / 'origin.git'
    git(root, 'init', '--bare', '-q', remote)
    git(root, 'remote', 'add', 'origin', remote)
    for writer, reader in (('freeze_contract.sh', 'fixtures/reader.sh'),
                           ('lib_registry.sh', 'scripts/spawner.sh'),
                           ('done_contract.sh', 'scripts/speccer.sh')):
        put(root, 'scripts/' + writer, '#!/usr/bin/env bash\nexit 0\n')
        put(root, reader, '#!/usr/bin/env bash\nexit 0\n')
        put(root, 'scripts/consumers.d/' + writer + '__' + Path(reader).name.replace('.', '_') + '.tsv',
            'scripts/' + writer + '\t' + reader + '\n')
    own = case in ('consumer-own-priority', 'consumer-own-probed')
    zone = 'ЗОНА implementer: scripts/freeze_contract.sh\n'
    body = '# Контракт 100\n' + (zone if own else '')
    if case == 'consumer-own-probed':
        body += ('ПОТРЕБИТЕЛЬ fixtures/reader.sh: bash fixtures/reader.sh\n'
                 'замер: `cat scripts/consumers.d/*.tsv | wc -l` = 3 census scripts/consumers.d/*.tsv\n')
    put(root, 'contracts/100-work.md', body)
    commit(root, 'mapping world')
    git(root, 'tag', '-a', 'frozen/contracts/100/1', '-m', 'own boundary')
    foreign = zone
    author = 'implementer-b'
    if case == 'consumer-foreign-exact':
        author = 'implementer'
    elif case == 'consumer-other-role':
        author = 'critic-b'
    elif case == 'consumer-empty-suffix':
        author = 'implementer-'
    elif case == 'consumer-invalid-suffix':
        author = 'implementer-b/x'
    elif case == 'consumer-extended-name':
        author = 'implementerX-b'
    elif case == 'consumer-exact-suffixed-zone':
        foreign = 'ЗОНА implementer-b: scripts/freeze_contract.sh\n'
    elif case == 'consumer-suffixed-zone-prefix':
        foreign = 'ЗОНА implementer-b: scripts/freeze_contract.sh\n'
        author = 'implementer-b-c'
    elif case == 'consumer-literal-metachar':
        foreign = 'ЗОНА implementer.b: scripts/freeze_contract.sh\n'
        author = 'implementerXb'
    elif case == 'consumer-wrong-path':
        foreign = 'ЗОНА implementer: fixtures/reader.sh\n'
    if case == 'consumer-before-freeze':
        put(root, 'scripts/freeze_contract.sh', '# изменён раньше чужой заморозки\n')
        commit(root, 'writer before foreign range', author + ' <impl@local>')
    put(root, 'contracts/200-work.md', '# Контракт 200\n' + foreign)
    commit(root, 'foreign contract')
    git(root, 'tag', '-a', 'frozen/contracts/200/1', '-m', 'foreign boundary')
    if case == 'consumer-after-done':
        git(root, 'tag', '-a', 'done/contracts/200/1', '-m', 'foreign closed')
    # Настоящий контролируемый origin/main, не tracking-ref и не сеть станции.
    git(root, 'push', '-q', 'origin', 'main')
    if case not in ('consumer-no-change', 'consumer-before-freeze'):
        put(root, 'scripts/freeze_contract.sh', '# writer changed in current window\n')
        commit(root, 'writer', author + ' <impl@local>')
    reject = case in ('consumer-own-priority', 'consumer-other-role', 'consumer-empty-suffix',
                      'consumer-invalid-suffix', 'consumer-extended-name', 'consumer-wrong-path',
                      'consumer-before-freeze', 'consumer-after-done', 'consumer-literal-metachar')
    reject = reject or case == 'consumer-suffixed-zone-prefix'
    expected = (1, b'', REFUSAL) if reject else (0, b'', b'')
    return check(root, ['bash', tools / 'scripts/check_consumers.sh', root, 'contracts/100-work.md'], expected, case)


def check(root, command, expected, case):
    before = state(root)
    result = run(command, cwd=root)
    if result.returncode not in (0, 1):
        raise RuntimeError('SUBJECT_ENV ' + case + repr(result.stderr))
    unchanged = state(root) == before
    OBSERVED[case] = (result.returncode, result.stdout, result.stderr)
    ok = (result.returncode, result.stdout, result.stderr) == expected and unchanged
    print(case, 'GREEN' if ok else 'RED', 'RAW_RC', result.returncode,
          'stdout=' + repr(result.stdout.decode()), 'stderr=' + repr(result.stderr.decode()), 'UNCHANGED', unchanged, flush=True)
    if not ok:
        print('EXPECTED', expected, flush=True)
    return ok


def suite(candidate, cases, scratch):
    errors = 0
    done_cases = [case for case in cases if case in DONE_CASES]
    if done_cases:
        for name, world in CALLS.items():
            done.WORLDS[name] = world
        selected = [case[5:] for case in done_cases]
        original_run = done.run
        def traced_run(args, cwd=None, env=None):
            result = original_run(args, cwd=cwd, env=env)
            if len(done_cases) == 1 and str(args[0]) == 'bash' and Path(args[1]).name == 'done_contract.sh':
                OBSERVED[done_cases[0]] = (result.returncode, result.stdout, result.stderr)
            return result
        done.run = traced_run
        try:
            errors += done.suite(candidate['done_contract.sh'], selected, '181', ROOT)
        finally:
            done.run = original_run
    other = [case for case in cases if case not in DONE_CASES]
    if other:
        with tempfile.TemporaryDirectory(prefix='worlds181-', dir=scratch) as temporary:
            work = Path(temporary)
            tools = install(work, candidate)
            for i, case in enumerate(other):
                base = work / str(i)
                base.mkdir()
                fn = map_cell if case in MAP_CASES else consumer_cell
                errors += not fn(base, tools, case)
    return errors


def expected_mutation(name):
    if name == 'map-old-refusal':
        return 1, b'', 'ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n'.encode()
    if name == 'map-old-content':
        return 1, b'', 'ОТКАЗ: блок К-02 предыдущего вердикта не закрыт в «## Дельта»\n'.encode()
    if name == 'map-ignore-last-fail':
        return 0, 'СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n'.encode(), b''
    if name.startswith('map-'):
        return 0, 'КАРТА: 17/17 зелёный\n'.encode(), b''
    if name in ('done-old-parser', 'done-review-only'):
        role = 'adversary' if name == 'done-review-only' else 'review'
        return 1, b'', ('done: VERDICT_ROUND_CONFLICT: ' + role +
                        ': verdicts/' + role + '/contracts-777-impl-v1-vyzov5.md\n').encode()
    if name == 'consumer-old-match':
        return 1, b'', REFUSAL
    return 0, b'', b''


def main():
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--repo', type=Path)
    for flag in ('model', 'stabs', 'catalog', 'sintaksis'):
        group.add_argument('--' + flag, action='store_true')
    parser.add_argument('--door', choices=('map', 'done', 'consumer'))
    args = parser.parse_args()
    scratch = ROOT / 'tmp/remont181'
    scratch.mkdir(parents=True, exist_ok=True)
    os.environ['TMPDIR'] = str(scratch)
    originals = {}
    for name in NAMES:
        result = run(['git', '-C', ROOT, 'show', BASE + ':scripts/' + name])
        if result.returncode:
            raise RuntimeError('SNAPSHOT_ABSENT ' + BASE)
        originals[name] = result.stdout
    honest = {name: model.repair(name, data) for name, data in originals.items()}
    cases = tuple(c for c in CASES if not args.door or c.startswith(args.door + '-'))
    if not cases or len(CASES) != len(set(CASES)):
        raise RuntimeError('EMPTY_OR_DUPLICATE_CATALOG')
    if args.catalog:
        print('KLETKI', len(CASES), 'STABY', len(model.LINKS))
        print('\n'.join(CASES))
        return 0
    if args.sintaksis:
        for path in HERE.glob('*.py'):
            compile(path.read_bytes(), str(path), 'exec')
        with tempfile.TemporaryDirectory(prefix='syntax181-', dir=scratch) as tmp:
            for name, data in honest.items():
                path = Path(tmp) / name
                # Imported full-door legacy diagnostics: same exclusions as 231.
                # Production is not rewritten merely to lint the reference carrier.
                if name == 'done_contract.sh':
                    data = data.replace(b'#!/usr/bin/env bash\n',
                                        b'#!/usr/bin/env bash\n# shellcheck disable=SC2034,SC2295,SC1010\n', 1)
                elif name == 'check_consumers.sh':
                    # Existing cross-library global and literal census shell grammar.
                    data = data.replace(b'LIB_ZONES_ROOT="$ROOT"\n',
                                        b'# shellcheck disable=SC2034\nLIB_ZONES_ROOT="$ROOT"\n', 1)
                    data = data.replace(b"  census_pattern='",
                                        b"  # shellcheck disable=SC2016\n  census_pattern='", 1)
                path.write_bytes(data)
                result = run(['bash', ROOT / 'scripts/validate_std.sh', 'bash', path])
                if result.returncode:
                    print(result.stdout.decode(), result.stderr.decode())
                    return result.returncode
        return run(['bash', ROOT / 'scripts/validate_std.sh', 'bash', HERE / 'red_remont_181.sh']).returncode
    if args.stabs:
        if suite(honest, CASES, scratch):
            return 1
        alive = 0
        for name, (red, green) in model.LINKS.items():
            target, data = model.mutant(name, originals)
            mutated = dict(honest, **{target: data})
            rejected = suite(mutated, [red], scratch) != 0
            killed = rejected and OBSERVED.get(red) == expected_mutation(name)
            neighbor = suite(mutated, [green], scratch) == 0
            print('STAB', name, 'NAMED_RED', killed, 'HONEST_NEIGHBOR', neighbor, flush=True)
            alive += not (killed and neighbor)
        print('STABY', len(model.LINKS), 'ZHIVYH', alive)
        return int(alive != 0)
    candidate = honest if args.model else {name: (args.repo.resolve() / 'scripts' / name).read_bytes() for name in NAMES}
    errors = suite(candidate, cases, scratch)
    print('KLETKI', len(cases), 'KRASNYH', errors)
    return int(errors != 0)


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, RuntimeError, ValueError, subprocess.SubprocessError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        sys.exit(2)
