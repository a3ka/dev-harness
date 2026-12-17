"""Эталон только фикстуры: Git-свидетельство reviewer; не устанавливается в scripts."""
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[3]
REASONS = ('missing', 'carrier', 'round', 'decision', 'dirty', 'object', 'tail', 'identity', 'changes')


def check(repo, base, head, number, git, refusal, mutation=''):
    def deny(why):
        raise refusal(1, 'FAST_TRACK_REVIEW ' + why)

    profile = json.loads(git(repo, 'show', head + ':harness.project.json'))
    directory = profile.get('workflowPaths', {}).get('verdicts', 'verdicts').rstrip('/')
    if not directory or directory.startswith('/') or any(p in ('', '.', '..') for p in directory.split('/')):
        raise refusal(2, 'NOT_DETERMINED: verdicts')
    prefix = directory + '/review/contracts-' + number + '-'
    entries = git(repo, 'ls-tree', '-r', '-z', head).split(b'\0')
    carriers = []
    forms = json.loads(git(ROOT, 'show', 'HEAD:config/done_forms.json'))
    for entry in filter(None, entries):
        meta, raw_path = entry.split(b'\t', 1)
        path = raw_path.decode('utf-8')
        selected = path.startswith(prefix) and '/' not in path[len(prefix):] and path.endswith('.md')
        if mutation == 'any-role':
            selected |= any(path.startswith(directory + '/' + role + '/contracts-' + number + '-') for role in ('critic', 'adversary'))
        if not selected:
            continue
        if meta.split()[:2] not in ([b'100644', b'blob'], [b'100755', b'blob']):
            deny('carrier')
        blob = git(repo, 'show', head + ':' + path)
        work = Path(repo) / path
        if mutation != 'untracked':
            if work.is_symlink() or not work.is_file():
                deny('dirty')
            try:
                if work.read_bytes() != blob:
                    deny('dirty')
            except OSError:
                raise refusal(2, 'NOT_DETERMINED: verdict')
        text = blob.decode('utf-8', 'replace').replace('\r\n', '\n')
        name = Path(path).name
        version, call, mode = 1, 0, ''
        for form in forms['verdicts']:
            match = re.search(form['pattern'], name)
            if match:
                version = int(match[form['version_group']]) if form['version_group'] else form['default_version']
                call = int(match[form['number_group']]) if form['number_group'] else 0
                mode = form['mode']
                break
            if form.get('reject_on_miss') and re.search(form['reject_on_miss'], name):
                deny('round')
        if not mode and any(re.search(p, name) for p in forms['reserved']):
            deny('round')
        # Обязательные поля берутся только из единственной строки СУД, не из прозы.
        records = re.findall(r'^СУД: ([^\n]*)$', text, re.M)
        if len(records) != 1:
            deny('carrier')
        fields = {}
        for field in records[0].split(';'):
            key, separator, value = field.strip().partition('=')
            if separator:
                fields.setdefault(key, []).append(value)
        required = ('роль', 'фаза', 'вызов', 'модель-факт')
        if any(len(fields.get(key, ())) != 1 or not fields[key][0].strip() for key in required):
            deny('carrier')
        if mutation != 'foreign-record-role' and fields['роль'][0] != 'reviewer':
            deny('carrier')
        declared = fields['вызов']
        if len(declared) > 1:
            deny('round')
        if declared:
            token = declared[0].removeprefix('SANKCIJA ').split(' ')[0]
            match = re.fullmatch(r'([1-9][0-9]*)(?:/[1-9][0-9]*)?', token)
            if not match:
                deny('round')
            record_call = int(match[1])
            if mode == 'explicit' and call != record_call:
                deny('round')
            if mode == 'legacy' and version != record_call:
                deny('round')
            if mode == 'plain' and forms['plain_call_from_record']:
                version = record_call
        phase = re.findall(r'^реализация v([1-9][0-9]*)(?: |$)', fields['фаза'][0])
        if len(phase) > 1:
            deny('round')
        if phase:
            if not declared or (mode == 'explicit' and version != int(phase[0])):
                deny('round')
            version, call = int(phase[0]), record_call
        carriers.append(((version, call), path, text, mode))
    if not carriers:
        if mutation == 'untracked':
            candidates = sorted((Path(repo) / directory / 'review').glob('contracts-' + number + '-*.md'))
            if candidates:
                carriers = [((1, 1), str(candidates[0].relative_to(repo)), candidates[0].read_text(), 'explicit')]
        if not carriers:
            if mutation == 'no-review':
                return
            deny('missing')
    keys = [c[0] for c in carriers]
    if len(set(keys)) != len(keys) or (len(carriers) > 1 and any(not c[3] for c in carriers)):
        deny('round')
    _, path, text, _ = sorted(carriers, reverse=mutation != 'first-accept')[0]
    if mutation != 'exists-only' and text.split('\n')[0] != 'accept':
        deny('decision')
    # Сначала число полей независимо от грамматики их значений.
    objects = [line[len('OBJECT='):] for line in text.split('\n') if line.startswith('OBJECT=')]
    if mutation == 'no-object':
        obj = head
    elif len(objects) != 1 or re.fullmatch(r'[0-9a-f]{40}', objects[0]) is None:
        deny('object')
    else:
        obj = objects[0]
    if mutation == 'equal-only' and obj != head:
        deny('object')
    if mutation not in ('no-object', 'stale-review'):
        # resolve отдельно отличает отсутствующий commit от определённого non-ancestor.
        git(repo, 'cat-file', '-e', obj + '^{commit}')
        ancestors = git(repo, 'rev-list', head).decode().splitlines()
        if obj not in ancestors:
            deny('object')
        paths = git(repo, 'diff', '--no-renames', '--ignore-submodules=none', '--name-only', '-z', obj, head).split(b'\0')
        if mutation != 'any-tail' and any(not p.decode().startswith(directory + '/') for p in paths if p):
            deny('tail')
    if mutation not in ('self-author', 'untracked'):
        cid = git(repo, 'log', '-1', '--format=%H', head, '--', path).decode().strip()
        if not cid:
            raise refusal(2, 'NOT_DETERMINED: verdict')
        if git(repo, 'show', '-s', '--format=%an', cid).decode().strip() != 'reviewer':
            deny('identity')
        for commit in git(repo, 'rev-list', base + '..' + head).decode().splitlines():
            paths = git(repo, 'diff-tree', '--root', '-m', '--no-commit-id', '--no-renames', '--name-only', '-r', '-z', commit).split(b'\0')
            if any(not p.decode().startswith(directory + '/') for p in paths if p):
                if git(repo, 'show', '-s', '--format=%an', commit).decode().strip() == 'reviewer':
                    deny('identity')


def reviews(rows, refusal):
    if not isinstance(rows, list) or len(rows) >= 100:
        raise refusal(2, 'NOT_DETERMINED: reviews')
    latest, ids = {}, set()
    try:
        for row in sorted(rows, key=lambda x: x['id']):
            if type(row['id']) is not int or row['id'] in ids or row['state'] not in ('APPROVED', 'CHANGES_REQUESTED', 'DISMISSED', 'COMMENTED', 'PENDING'):
                raise ValueError()
            ids.add(row['id'])
            user = row['user']['login']
            if not isinstance(user, str) or not user:
                raise ValueError()
            if row['state'] not in ('COMMENTED', 'PENDING'):
                latest[user] = row['state']
    except (KeyError, TypeError, ValueError):
        raise refusal(2, 'NOT_DETERMINED: reviews')
    if 'CHANGES_REQUESTED' in latest.values():
        raise refusal(1, 'FAST_TRACK_REVIEW changes')
