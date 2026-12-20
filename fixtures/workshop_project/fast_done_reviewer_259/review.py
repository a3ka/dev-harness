"""Эталон только фикстуры: Git-свидетельство reviewer; не устанавливается в scripts."""
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[3]
REASONS = ('missing', 'carrier', 'round', 'decision', 'dirty', 'object', 'tail', 'identity', 'changes')


def allowed_path(repo, path, before, after, directory, git, mutation, identity=False):
    if path.startswith(directory + '/'):
        return True
    if identity and mutation == 'review-any-path':
        return True
    if mutation == ('review-verdicts-only' if identity else 'review-tail-verdicts-only'):
        return False
    if mutation == 'review-any-note':
        return path.startswith(('.review/', '.harness/.review/'))
    if re.fullmatch(r'\.review/[0-9]{4}-[0-9]{2}-[0-9]{2}-[0-9]{2,}\.md', path) is None:
        return False
    # Deletions and both sides of renames are checked in their respective trees.
    found = False
    for tree in (before, after):
        entry = git(repo, 'ls-tree', '-z', tree, '--', path)
        if entry:
            found = True
            if mutation != 'review-any-type' and not entry.startswith((b'100644 blob ', b'100755 blob ')):
                return False
    return found


def check(repo, base, head, number, git, refusal, mutation='', carrier_ref=None, reviewer_ref=None, merge=None):
    def deny(why):
        raise refusal(1, 'FAST_TRACK_REVIEW ' + why)

    profile = json.loads(git(repo, 'show', head + ':harness.project.json'))
    directory = profile.get('workflowPaths', {}).get('verdicts', 'verdicts').rstrip('/')
    if not directory or directory.startswith('/') or any(p in ('', '.', '..') for p in directory.split('/')):
        raise refusal(2, 'NOT_DETERMINED: verdicts')
    prefix = directory + '/review/contracts-' + number + '-'
    tree = carrier_ref or head
    entries = git(repo, 'ls-tree', '-r', '-z', tree).split(b'\0')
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
        blob = git(repo, 'show', tree + ':' + path)
        work = Path(repo) / path
        if carrier_ref is None and mutation != 'untracked':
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
            if mutation in ('no-review', 'review-foreign-is-verdict'):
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
    elif len(objects) != 1 or (mutation != 'object-no-fullmatch' and re.fullmatch(r'[0-9a-f]{40}', objects[0]) is None):
        deny('object')
    else:
        obj = objects[0]
    if mutation == 'equal-only' and obj != head:
        deny('object')
    if mutation not in ('no-object', 'stale-review'):
        # resolve отдельно отличает отсутствующий commit от определённого non-ancestor.
        git(repo, 'cat-file', '-e', obj + '^{commit}')
        endpoint = reviewer_ref or head
        ancestors = git(repo, 'rev-list', endpoint).decode().splitlines()
        if obj not in ancestors:
            deny('object')
        if carrier_ref and head not in git(repo, 'rev-list', obj).decode().splitlines():
            deny('object')
        paths = git(repo, 'diff', '--no-renames', '--ignore-submodules=none', '--name-only', '-z', head if carrier_ref else obj, obj if carrier_ref else head).split(b'\0')
        if mutation not in ('any-tail', 'v2-object-any-descendant') and any(
                not allowed_path(repo, p.decode(), head if carrier_ref else obj,
                                 obj if carrier_ref else head, directory, git, mutation) for p in paths if p):
            deny('tail')
        if carrier_ref:
            source_paths = git(repo, 'diff', '--no-renames', '--ignore-submodules=none', '--name-only', '-z', obj, endpoint).split(b'\0')
            if any(not allowed_path(repo, p.decode(), obj, endpoint, directory, git, mutation) for p in source_paths if p):
                deny('tail')
            main_cid = git(repo, 'log', '-1', '--format=%H', tree, '--', path).decode().strip()
            if main_cid == merge or merge not in git(repo, 'rev-list', main_cid).decode().splitlines():
                deny('carrier')
            entry = git(repo, 'ls-tree', '-z', endpoint, '--', path)
            if not entry.startswith((b'100644 blob ', b'100755 blob ')):
                deny('carrier')
            if mutation != 'v2-ignore-blob-match' and git(repo, 'show', tree + ':' + path) != git(repo, 'show', endpoint + ':' + path):
                deny('identity')
    if mutation not in ('self-author', 'untracked'):
        cid = git(repo, 'log', '-1', '--format=%H', reviewer_ref or head, '--', path).decode().strip()
        if not cid:
            raise refusal(2, 'NOT_DETERMINED: verdict')
        identity = git(repo, 'show', '-s', '--format=%an', cid).decode().strip()
        if identity != 'reviewer' and mutation == 'v2-source-any-history':
            identity = 'reviewer' if 'reviewer' in git(repo, 'log', '--format=%an', reviewer_ref or head, '--', path).decode().splitlines() else identity
        if identity != 'reviewer' and mutation != 'v2-ignore-source-author':
            deny('identity')
        for commit in git(repo, 'rev-list', base + '..' + head).decode().splitlines():
            paths = git(repo, 'diff-tree', '--root', '-m', '--no-commit-id', '--no-renames', '--name-only', '-r', '-z', commit).split(b'\0')
            if git(repo, 'show', '-s', '--format=%an', commit).decode().strip() == 'reviewer':
                parents = git(repo, 'show', '-s', '--format=%P', commit).decode().split()
                if any(not allowed_path(repo, p.decode(), parent, commit, directory, git, mutation, True)
                       for parent in parents for p in paths if p):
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
