"""Единственный переходный адаптер канона 258 → замещаемая нога 259."""
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('reference_review259', HERE / 'review.py')
reference = importlib.util.module_from_spec(spec)
spec.loader.exec_module(reference)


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
        if mutation != 'swallow-unknown' or error.rc != 2:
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
        'Закоммиченный вердикт reviewer с первой строкой accept закрывает быстрый маршрут; OBJECT равен HEAD либо предшествует ему с хвостом только workflowPaths.verdicts/**. APPROVED на GitHub сам по себе done не открывает.',
}


def migrated_norm(value):
    for before, after in NORM_REPLACEMENTS.items():
        value = value.replace(before, after)
    # Точная старая фраза orchestrator считывается из единого исторического канона.
    value = value.replace('После зелёного CI и APPROVED независимого reviewer на HEAD того же PR merge/done допускается только установленным FAST-TRACK из harness-stable; отдельный PR вердикта не нужен.',
                          'После зелёного CI и закоммиченного независимого reviewer accept, связанного с HEAD по контракту 259, merge/done допускается только установленным FAST-TRACK из harness-stable; отдельный PR вердикта не нужен.')
    return value
