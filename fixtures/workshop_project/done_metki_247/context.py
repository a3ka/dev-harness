#!/usr/bin/env python3
"""247: ПЕРЕСЕЧЕНИЕ-строки из высших frozen (А-962).

По умолчанию — живой census для подготовки контракта. --snapshot сверяет
неизменную область 247 с историческими владельцами из evidence.txt на
1ca782d75: полный census уже записан там, необходимые commit-объекты доступны
в истории клона без тегов. Новые зоны требуют нового полного census."""
import argparse
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CONTRACT = 'contracts/247-done-nechislovye-metki-vyzova.md'
ROLE = r'[A-Za-z0-9_-]+'
SNAPSHOT = '1ca782d753892177db60e917d45c92bf84377d17'
EVIDENCE = 'fixtures/workshop_project/done_metki_247/evidence.txt'

REASONS = {
    ('implementer', 'scripts/done_contract.sh'):
        'только реестр исторических нечисловых меток 247; прочие двери сохраняются',
    ('implementer', 'registry/karta-exceptions.json'):
        'только записи 247 без map; формат 232 сохраняется',
    ('implementer', 'registry/karta-exceptions.schema.json'):
        'только необязательность map; канон 232 сохраняется',
    ('implementer', 'scripts/karta_registry.py'):
        'только пропуск записей без map при выборе карты; обязательства 232 сохраняются',
    ('architect', 'contracts/247-done-nechislovye-metki-vyzova.md'):
        'только 247; прежние семьи сохраняются',
    ('architect', 'fixtures/workshop_project/done_metki_247/'):
        'только своя семья 247; чужие строки сохраняются',
    ('orchestrator', 'registry/ci-steps.tsv'):
        'только свой шаг 247; чужие строки сохраняются',
    ('orchestrator', 'registry/ci-zamery.tsv'):
        'только свой замер 247; чужие строки сохраняются',
    ('orchestrator', '.github/workflows/ci.yml'):
        'только свой шаг 247; чужие строки сохраняются',
}


def git(root, *args):
    return subprocess.run(['git', '-C', str(root), *args], check=True,
                          capture_output=True, text=True).stdout


def zones(text):
    return {(role, path) for role, body in re.findall(r'^ЗОНА (' + ROLE + r'): (.*)$', text, re.M)
            for path in body.split()}


def overlaps(path, other):
    path, other = path.rstrip('/'), other.rstrip('/')
    return (path == other or path.startswith(other + '/') or other.startswith(path + '/')
            or (other.endswith('/') and path.startswith(other))
            or (path.endswith('/') and other.startswith(path)))


def census(root, text, snapshot=False):
    latest = {}
    if snapshot:
        original = git(root, 'show', SNAPSHOT + ':' + CONTRACT)
        if zones(text) != zones(original):
            raise RuntimeError('SNAPSHOT_SCOPE_CHANGED')
        evidence = git(root, 'show', SNAPSHOT + ':' + EVIDENCE)
        for tag, commit, name in re.findall(
                r'^ИСТОЧНИК (frozen/contracts/\d{3}/[1-9][0-9]*) '
                r'([0-9a-f]{40})\s+(contracts/[^ \n]+\.md)$', evidence, re.M):
            number = tag.split('/')[2]
            if number in latest:
                raise RuntimeError('SNAPSHOT_DUPLICATE ' + number)
            latest[number] = (commit, tag)
            if git(root, 'ls-tree', '--name-only', commit, name).strip() != name:
                raise RuntimeError('SNAPSHOT_CONTRACT_MISSING ' + name)
        if not latest:
            raise RuntimeError('EMPTY_FROZEN_SNAPSHOT')
    else:
        for tag in git(root, 'tag', '-l', 'frozen/contracts/*').splitlines():
            match = re.fullmatch(r'frozen/contracts/(\d{3})/(\d+)', tag)
            if match:
                number, version = match.groups()
                if int(version) > latest.get(number, (0, ''))[0]:
                    latest[number] = (int(version), tag)
    own = {(role, path) for role, path in zones(text) if not path.startswith('verdicts/')}
    found, checked, sources = set(), 0, []
    for number, (version_or_commit, tag) in sorted(latest.items()):
        if number == '247':
            continue
        ref = version_or_commit if snapshot else tag
        names = [p for p in git(root, 'ls-tree', '-r', '--name-only', ref, 'contracts').splitlines()
                 if p.startswith('contracts/' + number + '-') and p.endswith('.md')]
        if len(names) != 1:
            raise RuntimeError('FROZEN_CONTRACT_AMBIGUOUS ' + tag)
        for name in names:
            checked += 1
            foreign = zones(git(root, 'show', ref + '^{commit}:' + name))
            # ПЕРЕСЕЧЕНИЕ — собственный путь против ЧУЖОЙ зоны той же/иной роли.
            hits = {(role, path, number) for role, path in own
                    if any(overlaps(path, other) for author, other in foreign)}
            if hits:
                sources.append('ИСТОЧНИК ' + tag + ' ' +
                               git(root, 'rev-parse', ref + '^{commit}') + ' ' + name)
            found.update(hits)
    if not checked:
        raise RuntimeError('EMPTY_FROZEN_SAMPLE')
    declared = set(re.findall(r'^ПЕРЕСЕЧЕНИЕ (' + ROLE + r'): ([^ ]+) — (\d{3}) ', text, re.M))
    return len(latest), checked, found, declared, sources


def declaration(row):
    role, path, number = row
    reason = REASONS.get((role, path))
    if reason is None:
        raise RuntimeError('NO_REASON ' + role + ' ' + path)
    return f'ПЕРЕСЕЧЕНИЕ {role}: {path} — {number} {reason}'
def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--repo', type=Path, default=ROOT)
    parser.add_argument('--emit', action='store_true')
    parser.add_argument('--write', action='store_true')
    parser.add_argument('--snapshot', action='store_true',
                        help='историческая сверка без зависимости от живых frozen refs')
    args = parser.parse_args()
    contract = args.repo / CONTRACT
    text = contract.read_text()
    frozen, checked, found, declared, sources = census(args.repo, text, args.snapshot)
    rows = sorted(found)
    if args.emit:
        print('\n'.join(declaration(row) for row in rows))
        return 0
    if args.write:
        block = '\n'.join(declaration(row) for row in rows)
        head, marker = '<!-- BEGIN FROZEN CENSUS -->', '<!-- END FROZEN CENSUS -->'
        if text.count(marker) != 1 or text.count(head) != 1:
            raise RuntimeError('CENSUS_MARKERS')
        before = text[:text.index(head)]
        after = text[text.index(marker) + len(marker):]
        contract.write_text(before + head + '\n' + block + '\n' + marker + after)
        print('WROZEN', len(rows))
        return 0
    missing = found - declared
    extra = declared - found
    for line in sources:
        print(line)
    print('SNAPSHOT_OWNERS' if args.snapshot else 'FROZEN', frozen,
          'BLOBS', checked, 'OVERLAPS', len(found),
          'DECLARED', len(declared), 'MISSING', len(missing), 'EXTRA', len(extra))
    for row in sorted(missing):
        print('MISSING', *row)
    for row in sorted(extra):
        print('EXTRA', *row)
    return int(bool(missing or extra))


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except subprocess.CalledProcessError:
        print('NOT_IMPLEMENTED: недоступен Git-снимок frozen census', file=sys.stderr)
        raise SystemExit(2)
