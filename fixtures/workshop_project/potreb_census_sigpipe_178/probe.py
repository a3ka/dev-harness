#!/usr/bin/env python3
"""178: real check_consumers CLI, disposable Git worlds, no network or fake tools."""
import collections
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BASE = 'd77bdea2e0ac2ed612d7e80da853e90624b768e1'
# Accepted main+236 snapshot: keep model and its libraries coherent and immutable.
COMPAT_BASE = '2edf931db5bb3986c554e03aa6da735042485b75'
CONTRACT = 'contracts/178-test.md'
CENSUS = 'замер: `cat scripts/consumers.d/*.tsv | wc -l` = 3 census scripts/consumers.d/*.tsv\n'
PROBE = 'ПОТРЕБИТЕЛЬ fixtures/reader.sh: printf x >> calls\n'
PAD = ('ordinary contract paragraph ' + 'x' * 100 + '\n') * 4096
OLD_BODY = 'printf \'%s\\n\' "$body" | grep -Eq "$census_pattern"'
OLD_TREE = 'git -C "$ROOT" ls-tree -r --name-only "$last_frozen" -- scripts/consumers.d/ 2>/dev/null | grep -q .'
NEW_BODY = 'grep -Eq "$census_pattern" <<< "$body"'
NEW_TREE = 'git -C "$ROOT" ls-tree -r --name-only "$last_frozen" -- scripts/consumers.d/ 2>/dev/null | grep . >/dev/null'
CASES = {
    'large-start': (CENSUS + PAD, 0, False, 20, True),
    'large-middle': (PAD + CENSUS + PAD, 0, False, 20, True),
    'short-middle': ('before\n' + CENSUS + 'after\n', 0, False, 1, True),
    'large-end': (PAD + CENSUS, 0, False, 1, True),
    'missing': ('no census\n', 1, False, 1, True),
    'malformed': (CENSUS.replace('census', 'not-census'), 1, False, 1, True),
    'tree-required': ('no census\n', 1, True, 1, True),
    'tree-valid': (CENSUS, 0, True, 1, True),
    'empty-window': ('no census\n', 0, False, 1, False),
}
# Mutation -> observable branch and same-subject honest control (N-39).
LINKS = {
    'body-early-close': ('large-middle', 'short-middle'),
    'tree-early-close': ('tree-required', 'missing'),
    'remove-census': ('missing', 'short-middle'),
    'end-only': ('short-middle', 'large-end'),
}


def env():
    result = {k: v for k, v in os.environ.items() if not k.startswith('GIT_')}
    result.update(GIT_CONFIG_GLOBAL='/dev/null', GIT_CONFIG_SYSTEM='/dev/null',
                  GIT_AUTHOR_NAME='architect', GIT_AUTHOR_EMAIL='architect@dev-harness.local',
                  GIT_COMMITTER_NAME='architect', GIT_COMMITTER_EMAIL='architect@dev-harness.local')
    return result


def run(args, cwd=ROOT, check=True, **kwargs):
    p = subprocess.run(args, cwd=cwd, env=env(), text=True, capture_output=True,
                       timeout=90, **kwargs)
    if check and p.returncode:
        raise RuntimeError(f'{args}: rc={p.returncode}: {p.stderr}{p.stdout}')
    return p


def original(path):
    return run(['git', 'show', f'{BASE}:{path}']).stdout


def replace(text, old, new):
    if text.count(old) != 1:
        raise RuntimeError(f'MUTATION_ANCHOR_NOT_UNIQUE {old!r}: {text.count(old)}')
    return text.replace(old, new)


def model():
    return run(['git', 'show', f'{COMPAT_BASE}:scripts/check_consumers.sh']).stdout


def put(root, path, text):
    p = root / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text)


def commit(root, message):
    run(['git', 'add', '-A'], root)
    run(['git', '-c', 'core.hooksPath=/dev/null', 'commit', '-qm', message], root)


def world(root, tree=False, touched=True, registrar=False):
    run(['git', 'init', '-q', str(root)])
    put(root, CONTRACT, '# test\n')
    put(root, 'fixtures/reader.sh', ':\n')
    for writer in ('freeze_contract.sh', 'lib_registry.sh', 'done_contract.sh'):
        put(root, 'scripts/' + writer, '# writer\n')
        if not registrar:
            put(root, 'scripts/consumers.d/' + writer + '__reader_sh.tsv',
                f'scripts/{writer}\tfixtures/reader.sh\n')
    if tree:
        # Nested, tracked non-mapping files are conformant: maxdepth-1 *.tsv unchanged.
        for i in range(1600):
            put(root, f'scripts/consumers.d/archive/{i:05d}-' + 'x' * 90, '')
    commit(root, 'base')
    run(['git', 'tag', 'frozen/contracts/178/1'], root)
    # A separate, controlled origin advertises only the pre-window base. No live
    # installation refs or network are authorities for these disposable worlds.
    origin = root.parent / (root.name + '-origin.git')
    run(['git', 'init', '--bare', '-q', str(origin)])
    shutil.copytree(root / '.git/objects', origin / 'objects', dirs_exist_ok=True)
    frozen = run(['git', 'rev-parse', 'HEAD'], root).stdout.strip()
    run(['git', '--git-dir', str(origin), 'update-ref', 'refs/heads/main', frozen])
    run(['git', 'remote', 'add', 'origin', str(origin)], root)
    if registrar:
        for writer in ('freeze_contract.sh', 'lib_registry.sh', 'done_contract.sh'):
            put(root, 'scripts/consumers.d/' + writer + '__reader_sh.tsv',
                f'scripts/{writer}\tfixtures/reader.sh\n')
    if touched:
        put(root, 'scripts/freeze_contract.sh', '# writer changed\n')
    put(root, 'draft-note', 'window\n')
    commit(root, 'draft window')


def install(scratch, subject):
    scripts = scratch / 'subject' / 'scripts'
    scripts.mkdir(parents=True)
    put(scripts, 'check_consumers.sh', subject)
    for name in ('lib_registry.sh', 'lib_zones.sh'):
        # lib_zones now provides delivery_main_sha/delivery_window (236).
        # next_id is optional for unprofiled worlds; owner-import's charter
        # parser is unreachable here: the controlled origin has no merges.
        put(scripts, name, run(['git', 'show', f'{COMPAT_BASE}:scripts/{name}']).stdout)
    return scripts / 'check_consumers.sh'


def existing_c5(subject):
    with tempfile.TemporaryDirectory(prefix='c5-178-', dir=os.environ.get('TMPDIR', ROOT)) as tmp:
        gate = install(Path(tmp), subject)
        repo = gate.parent.parent
        for name in ('_toy.sh', 'red_C5_zamer_mapping_net.sh'):
            path = 'fixtures/check_consumers/' + name
            put(repo, path, original(path))
        p = run(['bash', str(repo / 'fixtures/check_consumers/red_C5_zamer_mapping_net.sh')], check=False)
        print(f'EXISTING_C5 rc={p.returncode}', flush=True)
        return p.returncode


def exercise(subject, selected=None):
    failures = []
    with tempfile.TemporaryDirectory(prefix='sigpipe178-', dir=os.environ.get('TMPDIR', ROOT)) as tmp:
        scratch = Path(tmp)
        gate = install(scratch, subject)
        for name in selected or list(CASES) + ['registrar', 'window-unavailable']:
            if name in CASES:
                body, expected, tree, repeats, touched = CASES[name]
            else:
                body, expected, tree, repeats, touched = ('no census\n', 0 if name == 'registrar' else 1, False, 1, True)
            root = scratch / name
            world(root, tree, touched, name == 'registrar')
            if name == 'window-unavailable':
                # Listing a ref succeeds, resolving its boundary fails: real git, not a double.
                run(['git', 'update-ref', '-d', 'refs/tags/frozen/contracts/178/1'], root)
                put(root, '.git/refs/tags/frozen/contracts/178/1', 'a' * 40 + '\n')
            # Keep the census literally first without dropping the live consumer probe.
            put(root, CONTRACT, body + PROBE if name == 'large-start' else PROBE + body)
            before = len((root / 'calls').read_text()) if (root / 'calls').exists() else 0
            results = []
            outputs = []
            for i in range(repeats):
                time.sleep((i % 3) * .001)
                p = run(['bash', str(gate), str(root), CONTRACT], check=False)
                results.append(p.returncode)
                outputs.append(p.stdout + p.stderr)
                if p.returncode not in (0, 1):
                    raise RuntimeError(f'INFRASTRUCTURE {name}: rc={p.returncode}: {outputs[-1]}')
            after = len((root / 'calls').read_text()) if (root / 'calls').exists() else 0
            wanted_calls = repeats if touched and name != 'window-unavailable' else 0
            ok = all(rc == expected for rc in results) and after - before == wanted_calls
            if expected == 1:
                reason = 'список судимых коммитов окна недоступен' if name == 'window-unavailable' else 'замер маппинга отсутствует'
                ok = ok and all(reason in out for out in outputs)
            print(json.dumps(dict(cell=name, runs=repeats, expected=expected,
                                  rc_counts=dict(collections.Counter(results)),
                                  calls_delta=after-before, calls_expected=wanted_calls,
                                  red=not ok), ensure_ascii=False), flush=True)
            if not ok:
                failures.append(name)
    print(f'КЛЕТКИ {len(selected or list(CASES) + ["registrar", "window-unavailable"])} КРАСНЫХ {len(failures)}', flush=True)
    return failures


def diagnose():
    baseline = original('scripts/check_consumers.sh')
    # Exact producer/reader operations, PIPESTATUS captured immediately in checker memory.
    pattern = next(line.strip().split('=', 1)[1] for line in baseline.splitlines() if line.strip().startswith('census_pattern='))
    with tempfile.TemporaryDirectory(prefix='mechanism178-', dir=os.environ.get('TMPDIR', ROOT)) as tmp:
        root = Path(tmp) / 'world'
        world(root, tree=True)
        body = PAD + CENSUS + PAD
        put(root, 'body', body)
        print(f'BODY_BYTES={len(body.encode())}', flush=True)
        for label, command in [('body', OLD_BODY), ('tree', OLD_TREE)]:
            for i in range(20):
                script = f'set -o pipefail\nROOT=$1\nlast_frozen=frozen/contracts/178/1\nbody=$(cat "$ROOT/body")\ncensus_pattern={pattern}\n{command}\nprintf "PIPESTATUS=%s\\n" "${{PIPESTATUS[*]}}"\n'
                p = run(['bash', '-c', script, 'diagnostic', str(root)], check=False)
                print(f'MECHANISM {label} {i+1} {p.stdout.strip()}', flush=True)
        for n in ('168', '229'):
            paths = run(['git', 'ls-tree', '-r', '--name-only', BASE, '--', 'contracts']).stdout.splitlines()
            path = next(p for p in paths if Path(p).name.startswith(n + '-'))
            text = original(path)
            put(root, 'body', text)
            counts = collections.Counter()
            for i in range(20):
                script = f'set -o pipefail\nbody=$(cat "$1/body")\ncensus_pattern={pattern}\n{OLD_BODY}\nprintf "%s\\n" "${{PIPESTATUS[*]}}"'
                counts[run(['bash', '-c', script, 'diagnostic', str(root)], check=False).stdout.strip()] += 1
            print(f'ACTUAL {n} bytes={len(text.encode())} PIPESTATUS={dict(counts)}', flush=True)
    red = exercise(baseline, ['large-middle', 'tree-required'])
    return 0 if set(red) == {'large-middle', 'tree-required'} else 1


def stabs():
    honest = model()
    if exercise(honest, ['short-middle', 'missing']):
        raise RuntimeError('HONEST_CONTROL_RED')
    mutations = {
        'body-early-close': replace(honest, NEW_BODY, OLD_BODY),
        'tree-early-close': replace(honest, NEW_TREE, OLD_TREE),
        'remove-census': replace(honest, 'if ! ' + NEW_BODY + '; then', 'if false; then'),
        'end-only': replace(honest, NEW_BODY, 'tail -n 1 <<< "$body" | grep -Eq "$census_pattern"'),
    }
    living = []
    for name, (target, control) in LINKS.items():
        red = exercise(mutations[name], [target, control])
        if red != [target]:
            living.append(name)
        print(f'STAB {name} target={target} control={control} red={red}', flush=True)
    if existing_c5(honest) != 0 or existing_c5(mutations['remove-census']) != 1:
        living.append('existing-C5')
    # Two semantically equivalent full-draining/no-pipeline implementations.
    equivalents = [honest, replace(honest, NEW_BODY, 'printf \'%s\\n\' "$body" | grep -E "$census_pattern" >/dev/null')]
    for i, subject in enumerate(equivalents):
        if exercise(subject, ['large-start', 'short-middle', 'large-middle', 'large-end', 'missing', 'tree-required', 'tree-valid']):
            living.append('equivalent-' + str(i))
    print(f'СТАБЫ {len(mutations)} ЖИВЫХ {len(living)}', flush=True)
    return bool(living)


def first_line():
    honest = model()
    mutant = replace(honest, NEW_BODY, 'sed \'1d\' <<< "$body" | grep -E "$census_pattern" >/dev/null')
    with tempfile.TemporaryDirectory(prefix='first-line178-', dir=os.environ.get('TMPDIR', ROOT)) as tmp:
        gate = install(Path(tmp), mutant)
        p = run(['bash', str(HERE / 'red_potreb_census_sigpipe_178.sh'),
                 '--repo', str(gate.parent.parent)], check=False)
        print(p.stdout, end='', flush=True)
        if p.stderr:
            print(p.stderr, file=sys.stderr, end='', flush=True)
        rows = [json.loads(line) for line in p.stdout.splitlines() if line.startswith('{')]
        red = [row['cell'] for row in rows if row['red']]
        if p.returncode != 1 or len(rows) != len(CASES) + 2 or red != ['large-start']:
            raise RuntimeError(f'FIRST_LINE_MUTANT_NOT_DISTINGUISHED rc={p.returncode} red={red}')
        print('FIRST_LINE_MUTANT --repo rc=1 red=large-start', flush=True)
    # Neighboring equivalent omission, not a second production obligation.
    neighbor = replace(honest, NEW_BODY, 'tail -n +2 <<< "$body" | grep -E "$census_pattern" >/dev/null')
    red = exercise(neighbor, ['large-start', 'large-middle', 'large-end'])
    if red != ['large-start']:
        raise RuntimeError(f'FIRST_LINE_NEIGHBOR_NOT_DISTINGUISHED red={red}')
    print('FIRST_LINE_NEIGHBOR red=large-start', flush=True)
    return 0


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else '--repo'
    if mode == '--catalog':
        print(json.dumps(dict(cells=list(CASES) + ['registrar', 'window-unavailable'], links=LINKS), ensure_ascii=False, indent=2))
        return 0
    if mode == '--diagnose':
        return diagnose()
    if mode == '--stabs':
        return stabs()
    if mode == '--first-line':
        return first_line()
    if mode == '--model':
        return bool(exercise(model()))
    if mode == '--repo':
        repo = Path(sys.argv[2]).resolve() if len(sys.argv) > 2 else ROOT
        return bool(exercise((repo / 'scripts/check_consumers.sh').read_text()))
    if mode == '--regression':
        cases = []
        for n in ('168', '229'):
            path = next(ROOT.glob('contracts/' + n + '-*.md'))
            text = path.read_text()
            # Current real large contract text, surrounded only by conformant prose.
            CASES[n + '-valid'] = (text + '\n' + CENSUS, 0, False, 1, True)
            CASES[n + '-missing'] = ('\n'.join(line for line in text.splitlines() if not line.startswith('замер:')) + '\n', 1, False, 1, True)
            cases.extend([n + '-valid', n + '-missing'])
        subject = model() if '--model' in sys.argv else (ROOT / 'scripts/check_consumers.sh').read_text()
        red = exercise(subject, cases)
        return bool(red or existing_c5(subject))
    if mode == '--sintaksis':
        for path in (Path(__file__), HERE / 'context.py'):
            compile(path.read_text(), str(path), 'exec')
        run(['bash', str(ROOT / 'scripts/validate_std.sh'), 'bash', str(HERE / 'red_potreb_census_sigpipe_178.sh')])
        return 0
    raise RuntimeError('UNKNOWN_MODE ' + mode)


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, RuntimeError, subprocess.SubprocessError) as error:
        print(f'INFRASTRUCTURE: {error}', file=sys.stderr)
        sys.exit(2)
