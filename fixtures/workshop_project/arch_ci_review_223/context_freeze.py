#!/usr/bin/env python3
"""223 catalog: real Git worlds, frozen oracle and addressed census mutants."""
from pathlib import Path
import os
import re
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
from context_world import frozen_refs

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SUBJECT = '223'
CONTRACT = 'contracts/223-arch-ci-review.md'


def command(args, cwd, env=None):
    result = subprocess.run(args, cwd=cwd, env=env, capture_output=True, timeout=90)
    if result.returncode:
        raise RuntimeError(f'CONTEXT_WORLD {args!r}: {result.stderr!r}')
    return result.stdout.decode().strip()


def git(root, *args, env=None):
    return command(['git', '-C', str(root), *args], root, env)


def invoke(root, source, helper, *args):
    path = root / 'fixtures/workshop_project/arch_ci_review_223/context.py'
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(source)
    path.with_name('context_world.py').write_text(helper)
    return subprocess.run([sys.executable, '-B', str(path), *args], cwd=root,
                          capture_output=True, timeout=90)


def declarations(result):
    lines = result.stdout.decode().splitlines()
    return [line for line in lines if line.startswith('ПЕРЕСЕЧЕНИЕ ')], lines


def check(result, expected, wanted=0, extra=None):
    actual, lines = declarations(result)
    if wanted == 2:
        return (result.returncode == 2 and b'NOT_IMPLEMENTED' in result.stderr and
                b'MISSING_SNAPSHOT_TAG' in result.stderr)
    if wanted == 1:
        return (result.returncode == 1 and b'CONTRACT_OVERLAPS_INCOMPLETE' in result.stderr and
                (actual == sorted(expected + [extra]) if extra else
                 any(f' — {SUBJECT} ' in line for line in actual)))
    return (result.returncode == 0 and actual == expected and
            lines.count('ДЕКЛАРАЦИИ 75') == 1 and
            not any(line.startswith(f'ИСТОЧНИК frozen/contracts/{SUBJECT}/') for line in lines))


def main():
    source = (HERE / 'context.py').read_text()
    helper = (HERE / 'context_world.py').read_text()
    # Frozen contract, not subject output, is the independent pre-call oracle.
    contract = git(ROOT, 'show', f'frozen/contracts/{SUBJECT}/1^{{commit}}:{CONTRACT}')
    expected = sorted(line for line in contract.splitlines() if line.startswith('ПЕРЕСЕЧЕНИЕ '))
    if len(expected) != 75 or len(set(expected)) != 75:
        raise RuntimeError('CONTEXT_CANON_NOT_75')
    latest = {}
    for tag in frozen_refs(ROOT, SUBJECT):
        match = re.fullmatch(r'frozen/contracts/([0-9]{3})/([0-9]+)', tag)
        if match:
            number, version = match.groups()
            if number != SUBJECT and int(version) > latest.get(number, (0, ''))[0]:
                latest[number] = int(version), tag
    blobs = []
    for number, (_, tag) in sorted(latest.items()):
        paths = [path for path in git(ROOT, 'ls-tree', '-r', '--name-only', tag, '--', 'contracts/').splitlines()
                 if re.fullmatch('contracts/' + number + r'-[^/]+\.md', path)]
        if len(paths) != 1:
            raise RuntimeError('CONTEXT_AMBIGUOUS_CANON ' + tag)
        blobs.append((tag, paths[0], git(ROOT, 'show', tag + '^{commit}:' + paths[0])))
    if '000' in latest:
        raise RuntimeError('CONTEXT_BOUNDARY_NUMBER_OCCUPIED')
    scratch = ROOT / 'tmp'
    scratch.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='context223-', dir=scratch) as temporary:
        root = Path(temporary)
        git(root, 'init', '-q')
        for _, path, text in blobs + [('', CONTRACT, contract)]:
            target = root / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text + '\n')
        # Independent fixture clock: base refs strictly older than the snapshot;
        # annotated boundary and later refs have explicit Git tagger dates.
        (root / 'contracts/000-equal-date.md').write_text('ЗОНА implementer: scripts/done_contract.sh\n')
        env = dict(os.environ, GIT_AUTHOR_DATE='@946684800 +0000',
                   GIT_COMMITTER_DATE='@946684800 +0000')
        git(root, 'add', 'contracts')
        git(root, '-c', 'user.name=architect', '-c', 'user.email=architect@dev-harness.local',
            'commit', '-qm', 'frozen census world', env=env)
        for tag, _, _ in blobs:
            git(root, 'tag', tag)

        def annotated(tag, date):
            git(root, '-c', 'user.name=architect', '-c', 'user.email=architect@dev-harness.local',
                'tag', '-a', tag, '-m', 'census boundary',
                env=dict(env, GIT_COMMITTER_DATE=f'@{date} +0000'))

        extra = 'ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 000 только пути SHA*, остальные гейты сохранены'
        tag = 'frozen/contracts/000/1'
        for state in ('before-freeze', 'own-frozen', 'own-highest-frozen'):
            args = ('--live',) if state == 'before-freeze' else ()
            if state != 'before-freeze':
                version = '1' if state == 'own-frozen' else '999'
                annotated(f'frozen/contracts/{SUBJECT}/{version}',
                          946684801 if state == 'own-frozen' else 946684803)
            if state == 'own-highest-frozen':
                # A later own version must not move the first-freeze cutoff:
                # this foreign tag lies strictly between the two own dates.
                annotated(tag, 946684802)
            result = invoke(root, source, helper, *args)
            if not check(result, expected):
                print(f'CONTEXT {state} RED rc={result.returncode}', file=sys.stderr)
                sys.stderr.buffer.write(result.stderr)
                return 1
            print(f'CONTEXT {state} rc=0 DECLARATIONS=75')
            if state == 'before-freeze':
                missing = invoke(root, source, helper)
                if not check(missing, expected, 2):
                    print(f'CONTEXT missing-snapshot RED rc={missing.returncode}', file=sys.stderr)
                    return 1
                print('CONTEXT missing-snapshot rc=2 expected=2')
            if state == 'own-highest-frozen':
                anchor = '        snapshot = int(created)\n'
                if helper.count(anchor) != 1:
                    raise RuntimeError('CONTEXT_ANCHOR_MUTATION_ANCHOR')
                highest = (
                    "        own = git('for-each-ref',\n"
                    "                  '--format=%(refname:short) %(creatordate:unix)',\n"
                    "                  f'refs/tags/frozen/contracts/{subject}/')\n"
                    "        snapshot = max((int(ref.rsplit('/', 1)[1]), int(date))\n"
                    "                       for ref, date in (line.split() for line in own.splitlines()))[1]\n"
                )
                # Н-39: highest-own-version-anchor is observable on this world,
                # not on own-frozen, where both anchor choices coincide.
                result = invoke(root, source, helper.replace(anchor, highest))
                print('CONTEXT highest-own-version-anchor -> own-highest-frozen '
                      f'rc={result.returncode} expected=1 RED')
                if not check(result, expected, 1, extra):
                    return 1
                git(root, 'tag', '-d', tag)

        boundary = 'int(created) > snapshot'
        # The boundary worlds reuse the now-free foreign tag name.
        # Н-39: >= is judged ONLY on equal-date-annotated; ignore-filter ONLY
        # on later-date-annotated. Both worlds have an actual annotated tag.
        for cell, date, wanted, mutant in (
                ('equal-date-annotated', 946684801, 1, helper.replace(boundary, 'int(created) >= snapshot')),
                ('later-date-annotated', 946684802, 0, helper.replace(boundary, 'False'))):
            annotated(tag, date)
            if git(root, 'cat-file', '-t', tag) != 'tag' or int(git(
                    root, 'for-each-ref', '--format=%(creatordate:unix)', 'refs/tags/' + tag)) != date:
                raise RuntimeError('CONTEXT_BOUNDARY_WORLD')
            result = invoke(root, source, helper)
            print(f'CONTEXT {cell} rc={result.returncode} expected={wanted}')
            if not check(result, expected, wanted, extra):
                print(f'CONTEXT {cell} RED rc={result.returncode}', file=sys.stderr)
                return 1
            if helper.count(boundary) != 1:
                raise RuntimeError('CONTEXT_BOUNDARY_MUTATION_ANCHOR')
            result = invoke(root, source, mutant)
            opposite = 0 if wanted else 1
            print(f'CONTEXT boundary-mutant -> {cell} rc={result.returncode} expected={opposite} RED')
            if not check(result, expected, opposite, extra):
                return 1
            equivalent = helper.replace(boundary, 'snapshot < int(created)')
            if not check(invoke(root, source, equivalent), expected, wanted, extra):
                return 1
            if not wanted:
                # --live stays informative; --write keeps its pre-freeze/live
                # authoring role and is never used as the acceptance door.
                if not check(invoke(root, source, helper, '--live'), expected, 1, extra):
                    return 1
                written = invoke(root, source, helper, '--write')
                if written.returncode != 0 or extra not in (root / CONTRACT).read_text().splitlines():
                    return 1
                (root / CONTRACT).write_text(contract + '\n')
            git(root, 'tag', '-d', tag)
        print('CONTEXT boundary-equivalent rc=0 expected=0 (equal/later)')
        # One foreign subject has competing widths, including a conforming
        # leading-zero spelling ([0-9]+). Width alone must not choose /0009.
        # Neither the declarations nor the required source come from the CLI.
        version_path = root / 'contracts/000-equal-date.md'
        for version, text in (
                ('0009', 'ЗОНА implementer: docs/version-0009/\n'),
                ('9', 'ЗОНА implementer: docs/version-9/\n'),
                ('10', 'ЗОНА implementer: docs/version-10/\n'),
                ('99', 'ЗОНА implementer: docs/version-99/\n'),
                ('100', 'ЗОНА implementer: docs/version-100/\n'),
                ('1000', 'ЗОНА implementer: scripts/done_contract.sh\n')):
            version_path.write_text(text)
            git(root, 'add', str(version_path))
            git(root, '-c', 'user.name=architect', '-c', 'user.email=architect@dev-harness.local',
                'commit', '-qm', 'competing numeric version ' + version, env=env)
            annotated('frozen/contracts/000/' + version, 946684800)
        cell = 'numeric-highest-frozen'
        highest = 'frozen/contracts/000/1000'
        highest_sha = git(root, 'rev-parse', highest + '^{commit}')
        required_source = f'ИСТОЧНИК {highest} {highest_sha} contracts/000-equal-date.md'
        result = invoke(root, source, helper)
        if (not check(result, expected, 1, extra) or
                declarations(result)[1].count(required_source) != 1):
            print(f'CONTEXT {cell} RED rc={result.returncode}', file=sys.stderr)
            return 1
        print(f'CONTEXT {cell} rc=1 expected=1 SOURCE={highest}')
        comparison = 'int(v) > tags[n][0]'
        storage = 'tags[n] = int(v), ref'
        if source.count(comparison) != 1 or source.count(storage) != 1:
            raise RuntimeError('CONTEXT_VERSION_MUTATION_ANCHOR')
        # Н-39: lexical/padded selectors and truncated storage choose /99;
        # a width selector chooses /0009. Only /1000 has an overlap.
        versions = (
            ('lexical-version-comparison', source.replace(comparison, 'v > str(tags[n][0])')),
            ('lexical-version-max', source.replace(comparison, 'max(v, str(tags[n][0])) == v')),
            ('truncate-one-digit', source.replace(storage, 'tags[n] = int(v[-1:]), ref')),
            ('truncate-two-digits', source.replace(storage, 'tags[n] = int(v[-2:]), ref')),
            ('truncate-three-digits', source.replace(storage, 'tags[n] = int(v[-3:]), ref')),
            ('string-pad-two', source.replace(comparison, 'v.zfill(2) > str(tags[n][0]).zfill(2)')),
            ('version-width-max', source.replace('int(v)', 'len(v)')),
        )
        for name, candidate in versions:
            result = invoke(root, candidate, helper)
            print(f'CONTEXT {name} -> {cell} rc={result.returncode} expected=0 RED')
            if not check(result, expected):
                return 1
        equivalent = source.replace(comparison, 'max(int(v), tags[n][0]) == int(v)')
        result = invoke(root, equivalent, helper)
        if (not check(result, expected, 1, extra) or
                declarations(result)[1].count(required_source) != 1):
            return 1
        print(f'CONTEXT numeric-version-equivalent -> {cell} rc=1 expected=1')
        for version in ('0009', '9', '10', '99', '100', '1000'):
            git(root, 'tag', '-d', 'frozen/contracts/000/' + version)
        # Distinct self-exclusion world: keep 999 inside the true snapshot so
        # the time filter cannot neutralize only-first-self-excluded.
        git(root, 'tag', '-d', f'frozen/contracts/{SUBJECT}/999')
        annotated(f'frozen/contracts/{SUBJECT}/999', 946684800)
        result = invoke(root, source, helper)
        if not check(result, expected):
            print(f'CONTEXT own-highest-in-snapshot RED rc={result.returncode}', file=sys.stderr)
            return 1
        print('CONTEXT own-highest-in-snapshot rc=0 DECLARATIONS=75')
        guard = '            if n == SUBJECT:\n                continue\n'
        if source.count(guard) != 1:
            raise RuntimeError('CONTEXT_MUTATION_ANCHOR')
        variants = (
            ('self-included', source.replace(guard, ''), 1),
            ('only-first-self-excluded', source.replace('if n == SUBJECT:', 'if n == SUBJECT and int(v) == 1:'), 1),
            ('literal-equality-equivalent', source.replace('if n == SUBJECT:', 'if SUBJECT == n:'), 0),
        )
        for name, candidate, wanted in variants:
            result = invoke(root, candidate, helper)
            print(f'CONTEXT {name} rc={result.returncode} expected={wanted}')
            if not check(result, expected, wanted):
                return 1
    print('CONTEXT KLETKI 8 STABY 12 EKVIVALENTY 3 ZHIVYH 0')
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as error:
        print('NOT_IMPLEMENTED: CONTEXT223: ' + str(error), file=sys.stderr)
        sys.exit(2)
