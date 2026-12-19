"""Единственный переходный адаптер канона 258 → замещаемая нога 259."""
from contextlib import contextmanager
import os
import shutil
import signal
import stat
import subprocess
import sys
import tempfile
import threading
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('reference_review259', HERE / 'review.py')
reference = importlib.util.module_from_spec(spec)
spec.loader.exec_module(reference)


@contextmanager
def cleanup_on_termination():
    """SIGTERM разворачивает finally; в потоках обработчик принадлежит main."""
    enabled = threading.current_thread() is threading.main_thread()
    def terminate(signum, frame):
        raise SystemExit(128 + signum)
    if enabled:
        previous = signal.signal(signal.SIGTERM, terminate)
    try:
        yield
    finally:
        if enabled:
            signal.signal(signal.SIGTERM, previous)


def remove_directory(path):
    """Удаляем только свой каталог; отказ уборки не подменяет исход клетки."""
    def writable_retry(function, name, error):
        if isinstance(error[1], FileNotFoundError):
            return
        target = Path(name)
        target.parent.chmod(target.parent.stat().st_mode | stat.S_IWUSR | stat.S_IXUSR)
        if not target.is_symlink():
            mode = target.stat().st_mode | stat.S_IWUSR
            target.chmod(mode | stat.S_IRUSR | stat.S_IXUSR if target.is_dir() else mode)
        if not target.is_symlink() and target.is_dir():
            # После отказа scandir/open обход уже прерван: возобновляем дерево,
            # а не просто повторяем открытие и забываем вложенные объекты.
            shutil.rmtree(target, onerror=writable_retry)
        else:
            function(name)
    try:
        shutil.rmtree(path, onerror=writable_retry)
    except Exception as error:
        print('WARNING temporary directory cleanup:', path, error, file=sys.stderr)


@contextmanager
def temporary_directory(prefix):
    with cleanup_on_termination():
        path = Path(tempfile.mkdtemp(prefix=prefix, dir=os.environ.get('TMPDIR') or '/tmp'))
        try:
            yield path
        finally:
            remove_directory(path)


def waited_run(command, *, timeout=None, **kwargs):
    """При прерывании дождаться дерева детей до удаления их TMPDIR."""
    with subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                          start_new_session=True, **kwargs) as child:
        try:
            stdout, stderr = child.communicate(timeout=timeout)
        except BaseException:
            if child.poll() is None:
                try:
                    os.killpg(child.pid, signal.SIGTERM)
                except ProcessLookupError:
                    pass
                try:
                    child.communicate(timeout=5)
                except subprocess.TimeoutExpired:
                    os.killpg(child.pid, signal.SIGKILL)
                    child.communicate()
            raise
        return subprocess.CompletedProcess(command, child.returncode, stdout, stderr)


def select_shard(items, coordinate):
    """Один примитив разбиения для исполнителей и проверки полноты."""
    names = tuple(items)
    if coordinate is None:
        return names
    index, count = map(int, coordinate.split('/'))
    if not 1 <= index <= count <= len(names):
        raise ValueError('SHARD_COORDINATE')
    return names[index - 1::count]


def worker_shards(coordinate):
    index, count = map(int, coordinate.split('/'))
    if not 1 <= index <= count:
        raise ValueError('SHARD_COORDINATE')
    return tuple(f'{index + offset * count}/{count * 2}' for offset in (0, 1))


def run_workers(script, arguments):
    """Два процесса с раздельными HOME/TMPDIR; вывод в порядке координат."""
    from concurrent.futures import ThreadPoolExecutor
    # Обработчик main сохраняется до завершения обоих потоков/детей.
    args = list(arguments)
    jobs = args.index('--jobs')
    args[jobs + 1] = '1'
    shard = args.index('--shard')
    coordinates = worker_shards(args[shard + 1])
    def run(coordinate):
        with temporary_directory('worker259-') as scratch:
            home = scratch / 'home'
            home.mkdir()
            env = {k: v for k, v in os.environ.items() if not k.startswith(('GIT_', 'GH_', 'GITHUB_'))}
            env.update(HOME=str(home), TMPDIR=str(scratch), PYTHONDONTWRITEBYTECODE='1')
            child = list(args)
            child[shard + 1] = coordinate
            return waited_run([sys.executable, '-B', str(script), *child], env=env)
    with cleanup_on_termination(), ThreadPoolExecutor(max_workers=2) as pool:
        results = list(pool.map(run, coordinates))
    for result in results:
        sys.stdout.buffer.write(result.stdout)
        sys.stderr.buffer.write(result.stderr)
    print('WORKERS 2 ISOLATED_HOME_TMPDIR ORDERED_OUTPUT', flush=True)
    return 2 if any(p.returncode < 0 for p in results) else max(p.returncode for p in results)


def fetch_reviews(prefix, run, refusal):
    p = run(['curl', '-fsS', '--max-time', '20', prefix + '/reviews?per_page=100'])
    if p.returncode:
        return []  # Необязательный отрицательный GitHub-сигнал, не источник accept.
    try:
        rows = json.loads(p.stdout)
    except (ValueError, UnicodeDecodeError):
        raise refusal(2, 'NOT_DETERMINED: reviews')
    reference.reviews(rows, refusal)
    return rows


def review(repo, base, head, number, prefix, git, run, refusal, mutation=''):
    try:
        reference.check(repo, base, head, number, git, refusal, mutation)
    except refusal as error:
        if error.reason == 'FAST_TRACK_REVIEW missing':
            api_prefix = prefix.rsplit('/pulls/', 1)[0]
            result = run(['curl', '-fsS', '--max-time', '20', prefix])
            if result.returncode:
                raise refusal(2, 'NOT_DETERMINED: verdict')
            try:
                detail = json.loads(result.stdout)
                merge = detail.get('merge_commit_sha')
                if detail.get('merged') is not True or detail.get('head', {}).get('sha') != head:
                    raise refusal(1, 'FAST_TRACK_REVIEW object')
                main = git(repo, 'rev-parse', 'refs/remotes/origin/main').decode().strip()
                if not isinstance(merge, str) or head not in git(repo, 'rev-list', merge).decode().splitlines() or merge not in git(repo, 'rev-list', main).decode().splitlines():
                    raise refusal(1, 'FAST_TRACK_REVIEW object')
            except (ValueError, KeyError, TypeError):
                raise refusal(1, 'FAST_TRACK_REVIEW object')
            spec = importlib.util.spec_from_file_location('carrier_reference259', HERE / 'carrier_v2.py')
            carrier = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(carrier)
            sources = carrier.published_sources(repo, number, api_prefix, git, run, refusal, mutation)
            for source in sources:
                try:
                    reference.check(repo, base, head, number, git, refusal, mutation, main, source, merge)
                    break
                except refusal as source_error:
                    if source_error.rc != 1:
                        raise
            else:
                raise refusal(1, 'FAST_TRACK_REVIEW identity')
        elif mutation != 'swallow-unknown' or error.rc != 2:
            raise
    rows = fetch_reviews(prefix, run, refusal)
    if mutation == 'require-approved' and not any(r['state'] == 'APPROVED' for r in rows):
        raise refusal(1, 'FAST_TRACK_REVIEW missing')


def commit_verdict(w, path, text, author='reviewer'):
    root = w['root']
    file = root / path
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_bytes(text.encode())
    g = w['git']
    g(root, 'add', '--', path)
    g(root, '-c', 'user.name=' + author, '-c', 'user.email=' + author + '@dev-harness.local', 'commit', '-qm', 'review verdict')
    return g(root, 'rev-parse', 'HEAD')


def text(obj, decision='accept', call=1):
    return (decision + '\nOBJECT=' + obj + '\nСУД: repo=toy; предмет=777; фаза=реализация v1; роль=reviewer; вызов=' + str(call) + '; сессия=Fixture259; модель-факт=fixture\n')


def rehead(w, old, new):
    # API-значения меняются ДО субъекта, отношения B/H сохраняются.
    for path in w['api'].glob('*.json'):
        path.write_text(path.read_text().replace(old, new))
    if w['git'](w['root'], 'rev-parse', 'refs/remotes/origin/main') == old:
        w['git'](w['root'], 'update-ref', 'refs/remotes/origin/main', new)
    w['head'] = new


def attach258(w, case, git):
    if not case.startswith('done-') or case in ('done-no-review', 'done-other-pr-review'):
        return w
    old = w['head']
    w['git'] = git
    obj = w['base'] if case == 'done-stale-review' else old
    decision = 'FAIL' if case == 'done-dismissed' else 'accept'
    author = 'Fixture' if case == 'done-self-review' else 'reviewer'
    new = commit_verdict(w, '.harness/verdicts/review/contracts-777-impl-v1-vyzov1.md', text(obj, decision), author)
    rehead(w, old, new)
    return w


# Ровно две устаревшие фразы, остальной канон 258 сохраняется побайтно.
NORM_REPLACEMENTS = {
    'APPROVED на GitHub PR — accept быстрого маршрута; при новой голове требуется новый accept.':
        'Закоммиченный вердикт reviewer с первой строкой accept закрывает быстрый маршрут; OBJECT и происхождение reviewer-носителя связаны с HEAD по контракту 259. APPROVED на GitHub сам по себе done не открывает.',
}


def migrated_norm(value):
    for before, after in NORM_REPLACEMENTS.items():
        value = value.replace(before, after)
    # Точная старая фраза orchestrator считывается из единого исторического канона.
    value = value.replace('После зелёного CI и APPROVED независимого reviewer на HEAD того же PR merge/done допускается только установленным FAST-TRACK из harness-stable; отдельный PR вердикта не нужен.',
                          'После зелёного CI и закоммиченного независимого reviewer accept, связанного с HEAD по контракту 259, merge/done допускается только установленным FAST-TRACK из harness-stable; отдельный PR вердикта не нужен.')
    return value
