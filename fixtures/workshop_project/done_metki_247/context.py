#!/usr/bin/env python3
"""247: ПЕРЕСЕЧЕНИЕ-строки механически из ВЫСШИХ живых заморозок (А-962).

Каждая строка контракта обязана совпадать с выводом генератора: наивный
пересчёт по всем версиям даёт кратное завышение, источник — только высшие
frozen по NNN. Режим по умолчанию СВЕРЯЕТ контракт (MISSING → rc 1)."""
import argparse
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CONTRACT = 'contracts/247-done-nechislovye-metki-vyzova.md'
ROLE = r'[A-Za-z0-9_-]+'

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


def census(root, text):
    latest = {}
    for tag in git(root, 'tag', '-l', 'frozen/contracts/*').splitlines():
        match = re.fullmatch(r'frozen/contracts/(\d{3})/(\d+)', tag)
        if match:
            number, version = match.groups()
            if int(version) > latest.get(number, (0, ''))[0]:
                latest[number] = (int(version), tag)
    own = {(role, path) for role, path in zones(text) if not path.startswith('verdicts/')}
    found, checked, sources = set(), 0, []
    for number, (_, tag) in sorted(latest.items()):
        if number == '247':
            continue
        names = [p for p in git(root, 'ls-tree', '-r', '--name-only', tag, 'contracts').splitlines()
                 if p.startswith('contracts/' + number + '-') and p.endswith('.md')]
        if len(names) != 1:
            raise RuntimeError('FROZEN_CONTRACT_AMBIGUOUS ' + tag)
        for name in names:
            checked += 1
            foreign = zones(git(root, 'show', tag + '^{commit}:' + name))
            hits = {(role, path, number) for role, path in own
                    if any(author != role or True for author, _ in [(a, o) for a, o in foreign
                                                                    if overlaps(path, o)])}
            # ПЕРЕСЕЧЕНИЕ — собственный путь против ЧУЖОЙ зоны той же/иной роли.
            hits = {(role, path, number) for role, path in own
                    if any(overlaps(path, other) for author, other in foreign)}
            if hits:
                sources.append('ИСТОЧНИК ' + tag + ' ' +
                               git(root, 'rev-parse', tag + '^{commit}') + ' ' + name)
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
    args = parser.parse_args()
    contract = args.repo / CONTRACT
    text = contract.read_text()
    frozen, checked, found, declared, sources = census(args.repo, text)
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
    print('FROZEN', frozen, 'BLOBS', checked, 'OVERLAPS', len(found),
          'DECLARED', len(declared), 'MISSING', len(missing), 'EXTRA', len(extra))
    for row in sorted(missing):
        print('MISSING', *row)
    for row in sorted(extra):
        print('EXTRA', *row)
    return int(bool(missing or extra))


if __name__ == '__main__':
    raise SystemExit(main())
