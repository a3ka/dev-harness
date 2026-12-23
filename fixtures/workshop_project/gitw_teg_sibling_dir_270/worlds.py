"""Real Git worlds; full outcomes and effects frozen in memory before publish."""
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

import cases

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
REAL_GIT = shutil.which('git')


def run(argv, cwd, env, check=False):
    p = subprocess.run([str(x) for x in argv], cwd=cwd, env=env,
                       capture_output=True, text=True, timeout=90)
    if check and p.returncode:
        raise RuntimeError('NOT_IMPLEMENTED: WORLD_COMMAND ' + repr(argv) + '\n' + p.stderr)
    return p


def clean_env(home):
    env = {k: v for k, v in os.environ.items() if not k.startswith('GIT_')}
    env.update(HOME=str(home), LC_ALL='C.UTF-8', GIT_CONFIG_GLOBAL='/dev/null',
               GIT_CONFIG_SYSTEM='/dev/null', GIT_TERMINAL_PROMPT='0')
    return env


def g(repo, env, *args, check=True):
    return run([REAL_GIT, '-C', repo, '-c', 'user.name=Fixture270', '-c',
                'user.email=fixture270@local', '-c', 'core.hooksPath=/dev/null',
                '-c', 'commit.gpgsign=false', '-c', 'tag.gpgsign=false', *args],
               repo.parent, env, check)


def put(repo, path, text):
    path = repo / path
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)


def refs(repo, env):
    return dict(line.split(' ', 1) for line in
                g(repo, env, 'for-each-ref', '--format=%(refname) %(objectname)').stdout.splitlines())


def files(repo):
    return {str(p.relative_to(repo)): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in repo.rglob('*') if p.is_file() and '.git' not in p.relative_to(repo).parts}


def evaluate(cell, scripts):
    name, variant = cell.rsplit('/', 1)
    case = cases.CASES[name]
    directory, nnn, v, basename = cases.VARIANTS[variant]
    # The late refusal must be beyond the first verdict for either variant.
    if case.change == 'late-fail':
        v = 2
    with tempfile.TemporaryDirectory(prefix='teg270-') as tmp:
        w = Path(tmp)
        repo, bare, home = w / 'work', w / 'origin.git', w / 'home'
        home.mkdir()
        env = clean_env(home)
        run([REAL_GIT, 'init', '-q', '--bare', '-b', 'main', bare], w, env, True)
        run([REAL_GIT, 'init', '-q', '-b', 'main', repo], w, env, True)
        g(repo, env, 'remote', 'add', 'origin', str(bare))
        put(repo, 'README.md', 'independent fixture 270\n')
        prefixes = {'station': ('',), 'project': ('.harness/',),
                    'both': ('', '.harness/'), 'empty': ()}[case.layout]
        prefix = '.harness/' if case.layout == 'project' else ''
        text_path = f'{prefix}{directory}/{nnn}-{basename}.md'
        for pre in prefixes:
            put(repo, f'{pre}{directory}/{nnn}-{basename}.md', 'contract 270 literal body\n' + pre)
            for k in range(1, v + 1):
                put(repo, f'{pre}verdicts/critic/{directory}-{nnn}-v{k}.md', 'accept\n')
        for extra in case.extras:
            path = {'product-dir': f'{directory}/unaided/README.md',
                    'other-number': f'{directory}/904-other.md',
                    'extension': f'{directory}/{nnn}-note.md.bak',
                    'nested-number': f'{directory}/nested/{nnn}-note.md',
                    'draft': f'{prefix}{directory}/{nnn}-v02-draft.md'}[extra]
            put(repo, path, 'unrelated product content\n')
        if case.change == 'project-fail':
            put(repo, f'.harness/verdicts/critic/{directory}-{nnn}-v1.md', 'FAIL\n')
        elif case.change == 'station-fail':
            put(repo, f'verdicts/critic/{directory}-{nnn}-v1.md', 'FAIL\n')
        elif case.change == 'duplicate':
            put(repo, f'{prefix}{directory}/{nnn}-second.md', 'second real text\n')
        elif case.change == 'draft-only':
            (repo / text_path).unlink()
            put(repo, f'{directory}/{nnn}-v2-draft.md', 'next draft\n')
        elif case.change == 'missing-verdict':
            (repo / f'{prefix}verdicts/critic/{directory}-{nnn}-v1.md').unlink()
        elif case.change == 'late-fail':
            put(repo, f'{prefix}verdicts/critic/{directory}-{nnn}-v2.md', 'FAIL\n')
        g(repo, env, 'add', '-A')
        g(repo, env, 'commit', '-q', '-m', 'fixture main')
        main = g(repo, env, 'rev-parse', 'HEAD').stdout.strip()
        # Only disposable local origin; no installation remote or network.
        g(repo, env, 'push', '-q', 'origin', 'main' if case.change != 'no-main' else 'main:other')
        if case.change == 'stale':
            put(repo, text_path, 'new text not landed\n')
            g(repo, env, 'add', '-A')
            g(repo, env, 'commit', '-q', '-m', 'unlanded text')
        tag = f'frozen/{directory}/{nnn}/{v}'
        ref = 'refs/tags/' + tag
        hold = f'refs/frozen-hold/{directory}/{nnn}/{v}'
        g(repo, env, 'tag', '-a', tag, '-m', 'freeze fixture')
        obj = g(repo, env, 'rev-parse', ref).stdout.strip()
        if case.change == 'future-tags':
            g(repo, env, 'tag', 'frozen/contracts/270/99')
            g(repo, env, 'tag', 'frozen/contracts/999/99')
        env['GIT_EXCHANGE_GUARD_CANONICAL'] = str(bare)
        held = run(['bash', scripts / 'gitw_teg_130.sh', 'hold', tag], repo, env)
        if (held.returncode, held.stdout, held.stderr) != (0, '', ''):
            raise RuntimeError('NOT_IMPLEMENTED: HONEST_HOLD ' + held.stderr)
        local_before, remote_before = refs(repo, env), refs(bare, env)
        if local_before.get(hold) != obj or ref in local_before:
            raise RuntimeError('NOT_IMPLEMENTED: HOLD_EFFECT')
        files_before = files(repo)
        index_before = (repo / '.git/index').read_bytes()
        expected_local, expected_remote = dict(local_before), dict(remote_before)
        expected_rc = 0 if case.outcome == 'publish' else 1
        expected_stderr = ''
        if expected_rc == 0:
            expected_local.pop(hold)
            expected_local[ref] = obj
            expected_remote[ref] = obj
            expected_stderr = f'To {bare}\n * [new tag]         {tag} -> {tag}\n'
        else:
            head = f'gitw ТЕГ-ОТКАЗ: {tag}: '
            if case.outcome.startswith('count-'):
                expected_stderr = (head + f'текст не в main цели: под тегом файлов {directory}/{nnn}-*.md: '
                                   + case.outcome[-1] + ' (нужен ровно один)\n')
            elif case.outcome == 'blob':
                blob_tag = g(repo, env, 'rev-parse', f'HEAD:{text_path}').stdout.strip()
                blob_main = g(repo, env, 'rev-parse', f'{main}:{text_path}').stdout.strip()
                expected_stderr = (head + f'текст не в main цели: {text_path} blob {blob_tag}, '
                    + f'в main цели {main[:12]}: {blob_main} — тег в удержание (gitw_teg_130.sh hold), '
                    + 'ленд текста, затем publish\n')
            elif case.outcome in ('verdict', 'late-verdict', 'station-verdict'):
                k, first = {'verdict': (1, 'нет'), 'late-verdict': (2, 'FAIL'),
                            'station-verdict': (1, 'FAIL')}[case.outcome]
                path = f'{prefix}verdicts/critic/{directory}-{nnn}-v{k}.md'
                expected_stderr = head + f'вердикт критика не в main цели: {path} в main цели {main[:12]}: {first} (нужно accept)\n'
            elif case.outcome in ('tree-station', 'tree-project'):
                tree_path = (directory + '/' if case.outcome == 'tree-station'
                             else '.harness/' + directory + '/')
                expected_stderr = head + f'дерево под тегом не читается: ls-tree {tree_path} упал\n'
            elif case.outcome == 'main':
                expected_stderr = head + 'main цели не читается: ls-remote refs/heads/main пуст или упал\n'
            else:
                raise RuntimeError('NOT_IMPLEMENTED: UNKNOWN_ORACLE ' + case.outcome)
        expected = (expected_rc, '', expected_stderr)
        # Fault is enabled only after setup/oracles, never for fixture observations.
        if case.fault:
            fault = w / 'fault'
            fault.mkdir()
            shutil.copyfile(HERE / 'git_fault.sh', fault / 'git')
            (fault / 'git').chmod(0o755)
            env.update(PATH=str(fault) + os.pathsep + env['PATH'], FIXTURE_REAL_GIT=REAL_GIT,
                       FIXTURE_FAULT=case.fault, FIXTURE_DIR=directory,
                       FIXTURE_FAULT_MARKER=str(fault / 'first-read'))
        actual = run(['bash', scripts / 'gitw_teg_130.sh', 'publish', tag], repo, env)
        if actual.returncode not in (0, 1) or 'NOT_IMPLEMENTED' in actual.stderr or 'Traceback' in actual.stderr:
            raise RuntimeError('NOT_IMPLEMENTED: SUBJECT_RUNTIME ' + actual.stderr)
        outcome = (actual.returncode, actual.stdout, actual.stderr)
        errors = []
        if outcome != expected:
            errors.append('outcome')
        if refs(repo, env) != expected_local:
            errors.append('local-refs')
        if refs(bare, env) != expected_remote:
            errors.append('remote-refs')
        if files(repo) != files_before or (repo / '.git/index').read_bytes() != index_before:
            errors.append('worktree-index')
        observed = {'rc': actual.returncode, 'stdout': actual.stdout, 'stderr': actual.stderr}
        return not errors, errors, observed
