"""Настоящий одноразовый Git и уже существующий curl-транспорт API семьи 258."""
import importlib.util
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'fast_track_258'))
spec = importlib.util.spec_from_file_location('probe258', HERE.parent / 'fast_track_258/probe.py')
prior = importlib.util.module_from_spec(spec)
spec.loader.exec_module(prior)
from adapter import commit_verdict, rehead, text, contextmanager

CARD = prior.CARD
TAG = prior.TAG
VERDICT = '.harness/verdicts/review/contracts-777-impl-v1-vyzov1.md'


@contextmanager
def world(case):
    aliases = {'unmerged': 'done-unmerged', 'ci-red': 'done-ci-red', 'protected': 'done-protected',
               'test-missing': 'done-test-code-only'}
    with prior.world(aliases.get(case, 'done-green'), attach_review=False) as w:
        yield configure_world(case, w)


def configure_world(case, w):
    w['git'] = prior.git
    import f1f2
    if case in f1f2.CASES:
        return f1f2.configure(case, w, prior, commit_verdict, rehead, text, VERDICT)
    import v2
    if case in v2.CASES:
        return v2.configure(case, w, prior, commit_verdict, rehead, text, VERDICT)
    root, g = w['root'], prior.git
    old = obj = w['head']
    verdict = VERDICT
    if case == 'code-reviewer':
        prior.put(root, 'app/ui.js', 'code written by reviewer\n')
        g(root, 'add', '--', 'app/ui.js')
        g(root, '-c', 'user.name=reviewer', '-c', 'user.email=reviewer@dev-harness.local',
          'commit', '-qm', 'code author is reviewer')
        obj = g(root, 'rev-parse', 'HEAD')
        rehead(w, old, obj)
        old = obj
    if case in ('ordinary', 'risky'):
        value = 'обычный' if case == 'ordinary' else 'рисковый'
        file = root / CARD
        file.write_text(file.read_text().replace('КЛАСС РИСКА: быстрый', 'КЛАСС РИСКА: ' + value))
        g(root, 'add', '--', CARD)
        g(root, '-c', 'user.name=Fixture', '-c', 'user.email=fixture@local', 'commit', '-qm', 'non-fast card')
        obj = g(root, 'rev-parse', 'HEAD')
    if case == 'root-layout':
        profile = json.loads((root / 'harness.project.json').read_text())
        profile['workflowPaths']['verdicts'] = 'verdicts'
        # Политика одинакова на B/H: новый изолированный корень истории, не fast-дельта профиля.
        (root / 'harness.project.json').write_text(json.dumps(profile))
        g(root, 'add', '--', 'harness.project.json')
        g(root, '-c', 'user.name=Fixture', '-c', 'user.email=fixture@local', 'commit', '-qm', 'layout base')
        b = g(root, 'rev-parse', 'HEAD')
        prior.put(root, 'app/ui.js', 'third\n')
        prior.test_requirement.head_files(root, 'done-green', prior.put)
        prior.put(root, 'test/integration.cjs', (root / 'test/integration.cjs').read_text() + '// new test delta\n')
        obj = prior.commit(root, 'layout code')
        for path in w['api'].glob('*.json'):
            path.write_text(path.read_text().replace(w['base'], b))
        w['base'] = b
        verdict = 'verdicts/review/contracts-777-impl-v1-vyzov1.md'
    if case == 'nonancestor':
        g(root, 'checkout', '--detach', '-q', w['base'])
        prior.put(root, '.harness/verdicts/foreign.md', 'foreign\n')
        obj = prior.commit(root, 'foreign object')
        g(root, 'checkout', '--detach', '-q', old)
    if case == 'unknown-object':
        obj = 'f' * 40
    if case in ('role-adversary', 'role-critic'):
        verdict = verdict.replace('/review/', '/' + case.removeprefix('role-') + '/')
    if case == 'other-number':
        verdict = verdict.replace('777', '778')
    forms = {'form-r': 'contracts-777-r1.md', 'form-plain': 'contracts-777-v1.md',
             'form-numbered': 'contracts-777-impl-a1.md', 'form-legacy': 'contracts-777-impl-krug1.md',
             'form-single': 'contracts-777-impl.md'}
    if case in forms:
        verdict = str(Path(verdict).with_name(forms[case]))
    content = text(obj, 'FAIL' if case in ('fail', 'late-accept') else 'accept')
    if case == 'form-r':
        content = content.replace('фаза=реализация v1;', 'фаза=реализация fast;')
    # Меняется committed строка в review/, а не имя каталога или Git author.
    fields = {'role': ('роль', 'reviewer'), 'phase': ('фаза', 'реализация v1'),
              'call': ('вызов', '1'), 'model': ('модель-факт', 'fixture')}
    for suffix, (key, value) in fields.items():
        field = key + '=' + value
        if case == 'record-no-' + suffix:
            content = content.replace(field + ('\n' if suffix == 'model' else '; '),
                                      '\n' if suffix == 'model' else '')
        if case == 'record-empty-' + suffix:
            content = content.replace(field, key + '=')
        if case == 'record-duplicate-' + suffix:
            content = content.replace(field, field + '; ' + field)
    if case in ('record-role-critic', 'record-role-adversary'):
        content = content.replace('роль=reviewer', 'роль=' + case.removeprefix('record-role-'))
    if case == 'record-absent':
        content = content.split('СУД: ', 1)[0]
    call_forms = {'record-ratio': '1/2', 'record-sanction': 'SANKCIJA 1',
                  'record-note': '1 (перепривязка к потомку заморозки, норма 246)'}
    if case in call_forms:
        content = content.replace('вызов=1;', 'вызов=' + call_forms[case] + ';')
    if case == 'record-model-note':
        content = content.replace('модель-факт=fixture', 'модель-факт=fixture (models_actual --bind, allowed)')
    if case == 'record-reordered':
        lead, record = content.split('СУД: ', 1)
        content = lead + 'СУД: ' + '; '.join(reversed(record.rstrip('\n').split('; '))) + '\n'
    changes = {'second-line': 'report\naccept', 'prose': 'Review: accept', 'bom': '\ufeffaccept',
               'cr-junk': 'ac\rcept', 'spaces': ' accept ', 'accept-with': 'accept-with-notes'}
    if case in changes:
        content = content.replace('accept', changes[case], 1)
    if case == 'crlf':
        content = content.replace('\n', '\r\n')
    if case == 'no-object':
        content = content.replace('OBJECT=' + obj + '\n', '')
    if case == 'duplicate-object':
        content += 'OBJECT=' + obj + '\n'
    extra_objects = {
        'duplicate-object-invalid': 'invalid\n',
        'duplicate-object-other': w['base'] + '\n',
        'duplicate-object-empty': '\n',
        'duplicate-object-prose': obj + ' пояснение\n',
        'duplicate-object-space': obj + ' \n',
        'duplicate-object-crlf': obj + '\r\n',
    }
    if case in extra_objects:
        content += 'OBJECT=' + extra_objects[case]
    if case == 'conflict-round':
        content = content.replace('вызов=1;', 'вызов=2;')
    author = 'Fixture' if case == 'self-author' else 'reviewer'
    if case != 'approved-no-verdict':
        h = commit_verdict(w, verdict, content, author)
    else:
        h = g(root, 'rev-parse', 'HEAD')
    if case in ('late-fail', 'late-accept', 'round-ten-fail'):
        call = 10 if case == 'round-ten-fail' else 2
        path = str(Path(verdict).with_name('contracts-777-impl-v1-vyzov' + str(call) + '.md'))
        h = commit_verdict(w, path, text(obj, 'accept' if case == 'late-accept' else 'FAIL', call))
    if case == 'duplicate-round':
        h = commit_verdict(w, str(Path(verdict).with_name('contracts-777-v1-copy.md')), text(obj))
    if case == 'verdict-tail-two':
        h = commit_verdict(w, '.harness/verdicts/adversary/unrelated.md', 'not an accept carrier\n')
    if case.startswith('tail-'):
        target = {'tail-code': 'app/ui.js', 'tail-test': 'test/integration.cjs', 'tail-card': CARD,
                  'tail-other': 'notes.txt', 'tail-prefix': '.harness/verdictsx/file.md',
                  'tail-rename': '.harness/verdicts/moved.js'}[case]
        if case == 'tail-rename':
            (root / target).parent.mkdir(parents=True, exist_ok=True)
            (root / 'app/ui.js').rename(root / target)
        else:
            file = root / target
            prior.put(root, target, (file.read_text() if file.exists() else '') + '\nnew tail\n')
        h = prior.commit(root, 'post-review non-verdict delta')
    if case in ('dirty', 'work-symlink'):
        file = root / verdict
        if case == 'work-symlink':
            other = root / '.harness/verdicts/copy.md'
            other.write_bytes(file.read_bytes())
            file.unlink()
            file.symlink_to(other)
        else:
            file.write_text(file.read_text() + 'uncommitted\n')
    if case == 'untracked':
        (root / verdict).unlink()
        g(root, 'add', '--', verdict)
        g(root, '-c', 'user.name=reviewer', '-c', 'user.email=reviewer@dev-harness.local', 'commit', '-qm', 'remove carrier')
        h = g(root, 'rev-parse', 'HEAD')
        (root / verdict).write_text(content)
    if case == 'blob-symlink':
        file = root / verdict
        file.unlink()
        file.symlink_to('../copy.md')
        prior.put(root, '.harness/verdicts/copy.md', content)
        h = prior.commit(root, 'nonregular carrier')
    rehead(w, old, h)
    # root-layout had an intermediate OBJ, but old SHA replacement still handles API H.
    if case == 'root-layout':
        g(root, 'update-ref', 'refs/remotes/origin/main', h)
    rows = json.loads((w['api'] / 'reviews.json').read_text())
    row = rows[0]
    if case in ('empty-reviews', 'future-tags'):
        rows = []
    if case in ('changes', 'dismissed', 'comment-after-changes'):
        rows += [dict(row, id=6, state='CHANGES_REQUESTED')]
        if case in ('dismissed', 'comment-after-changes'):
            rows += [dict(row, id=7, state='DISMISSED' if case == 'dismissed' else 'COMMENTED')]
    if case == 'reviews-truncated':
        rows = [dict(row, id=i) for i in range(100)]
    if case == 'reviews-duplicate':
        rows += rows
    (w['api'] / 'reviews.json').write_text('{malformed' if case == 'reviews-malformed' else json.dumps(rows))
    if case == 'reviews-5xx':
        (w['api'] / 'reviews.json').unlink()
        # Тот же транспорт 258: отсутствующий endpoint отдаёт транспортный rc22 только /reviews.
        shim = w['outer'] / 'bin/curl'
        raw = shim.read_text()
        raw = raw.replace("elif '/reviews' in url: file =", "elif '/reviews' in url: sys.exit(22)\n# original review branch\nelif '/reviews' in url: file =")
        shim.write_text(raw)
    if case == 'future-tags':
        g(root, 'tag', 'frozen/contracts/777/99')
        g(root, 'tag', 'frozen/contracts/999/99')
    w['verdict'] = verdict
    return w
