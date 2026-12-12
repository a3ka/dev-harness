#!/usr/bin/env python3
# НЕ БАРЬЕР: общий helper 246, не писатель — удостоверяет повторную проверку
# исправления ДОКАЗАННОГО дефекта по настоящим Git ancestry/author/blob/diff.
# Журнал не пишет, START не пишет, тег не ставит, второго журнала не заводит:
# только классификация `repair` | `ordinary` либо именованный отказ
# JUDGES_REPAIR_INVALID. Потребители — scripts/judges_policy.py (учёт),
# scripts/zamok_predmeta.sh (дверь) и scripts/freeze_contract.sh (кап кругов).
"""Общий helper 246: удостоверение ремонта доказанного дефекта.

Предмет — строка допуска. Коммит нового OBJECT несёт РОВНО ОДНУ самостоятельную
каноническую строку `JUDGES_REPAIR <JSON>` (repoId, subjectId, role,
verdictCommit, verdictPath, blockId); предыдущий закоммиченный FAIL судьи в
workflowPaths.verdicts своей роли несёт самостоятельный раздел `## БЛОК <id>` с
одной канонической строкой `JUDGES_DEFECT <JSON>` (id, paths, evidence). Формы
определены config/judges-repair.schema.json (стандартный JSON Schema, не второй
самописный разбор JSON); канонизация —
json.dumps(sort_keys=True, separators=(',', ':'), ensure_ascii=False), строка
сравнивается целиком. Подстрока/цитата строкой допуска НЕ является.

Проверяется (всё — настоящим Git, не печатью APPROVED):
  * профиль существующим резолвером (repoId, workflowPaths.verdicts);
  * адрес: repoId/subjectId строки допуска против профиля и аргументов; роль
    строки допуска — класс судьи, чей вердикт она удостоверяет;
  * путь вердикта — внутри каталога вердиктов этого класса, *.md;
  * verdictCommit — строгий предок нового OBJECT, автор коммита — буквальное
    имя класса роли, указанный путь есть именно в изменениях этого коммита;
  * первая строка вердикта — FAIL, ровно один OBJECT= (предок verdictCommit),
    ровно одна строка СУД: с тем же адресом, новый OBJECT ≠ проверенному;
  * раздел `## БЛОК <id>` — самостоятельный (не цитата), в нём ровно одна
    строка JUDGES_DEFECT с тем же id;
  * между verdictCommit и OBJECT нет более нового вердикта того же класса по
    этому предмету (STALE_VERDICT);
  * непустой diff verdictCommit..OBJECT целиком ограничен путями блока.

Строка допуска адресована одному классу судьи (поле `role`) и удостоверяется
по правилам СВОЕГО класса. Класс, которому строка не адресована, получает
обычный режим (`ordinary`) — иначе удостоверенный ремонт одного класса запирал
бы счётный круг другого на том же OBJECT (И2 контракта 246: порядок
adversary→reviewer и обязательный accept обоих на одном OBJECT). Неконформная
строка (ни для какого класса) — прежний именованный отказ.

Семантическую адресность дельты и воспроизведение evidence оценивает тот же
класс судьи, не парсер. `--freeze-contract` — текст замораживаемого контракта:
его правка в дельте исключает исключение (возврат `ordinary`).

Коды возврата CLI: 0 — классификация на stdout; 1 — именованный отказ
`ОТКАЗ: JUDGES_REPAIR_INVALID <причина>` на stderr, без записи в журнал.
"""
import sys

# Байткод в scripts/__pycache__/ НЕ пишем: модуль импортируется соседями
# (scripts/judges_policy.py) и при записи .pyc область-скан verify_antiplacebo
# (scripts/ на любой глубине) считает такой файл неклассифицированным — он не
# объявляет роль шапкой. Флаг действует на весь процесс: и прямой запуск
# модуля, и любой импорт из соседнего.
sys.dont_write_bytecode = True

import argparse
import json
import os
from pathlib import Path
import re
import subprocess

INSTALL = Path(__file__).resolve().parents[1]
SCHEMA_PATH = INSTALL / 'config/judges-repair.schema.json'
JUDGE_ROLES = ('critic', 'adversary', 'reviewer')
VERDICT_DIRS = {'critic': 'critic', 'adversary': 'adversary', 'reviewer': 'review'}
REPAIR_PREFIX = 'JUDGES_REPAIR '
DEFECT_PREFIX = 'JUDGES_DEFECT '
COURT_PREFIX = 'СУД: '
SHA = re.compile(r'[0-9a-f]{40}')


def canonical(prefix, row):
    return prefix + json.dumps(row, sort_keys=True, separators=(',', ':'), ensure_ascii=False)


def git(repo, *args):
    """Чтение Git: ненулевой rc — отказ проверки (для строки допуска — INVALID)."""
    result = subprocess.run(['git', '-C', str(repo), *args], capture_output=True)
    if result.returncode:
        raise ValueError('GIT_' + args[0].upper().replace('-', '_'))
    return result.stdout.decode('utf-8', errors='replace')


def require_ancestor(repo, ancestor, descendant):
    result = subprocess.run(['git', '-C', str(repo), 'merge-base', '--is-ancestor',
                             ancestor, descendant], capture_output=True)
    if result.returncode:
        raise ValueError('NOT_DESCENDANT')


def record(lines, prefix, kind):
    """Ровно одна самостоятельная каноническая строка допуска/блока или None."""
    selected = [line for line in lines if line.startswith(prefix)]
    if not selected:
        return None
    if len(selected) != 1:
        raise ValueError('DUPLICATE_RECORD')
    try:
        row = json.loads(selected[0][len(prefix):])
    except ValueError as error:
        raise ValueError('RECORD_JSON') from error
    try:
        from jsonschema import Draft202012Validator
    except ImportError as error:
        # Нечем проверить форму — fail-closed: строка допуска не удостоверяется.
        raise ValueError('SCHEMA_UNAVAILABLE') from error
    schema = json.loads(SCHEMA_PATH.read_bytes())
    try:
        Draft202012Validator({'$ref': '#/$defs/' + kind, '$defs': schema['$defs']}).validate(row)
    except Exception as error:
        if not error.__class__.__module__.startswith('jsonschema'):
            raise
        raise ValueError('SCHEMA') from error
    if selected[0] != canonical(prefix, row):
        raise ValueError('NONCANONICAL_RECORD')
    for target in ([row['verdictPath']] if kind == 'repair' else row['paths']):
        if any(part in ('.', '..') for part in target.split('/')):
            raise ValueError('PATH_COMPONENT')
    return row


def fields(text):
    return dict(piece.strip().split('=', 1) for piece in text.split(';') if '=' in piece)


def classify(repo, role, obj, subject=None, repo_id=None, freeze_contract=None):
    """`repair` — удостоверенный повтор; `ordinary` — прежний режим.

    Строка допуска адресована одному классу судьи (поле `role`) и
    удостоверяется по правилам ЭТОГО класса: происхождение, автор, путь и
    адрес вердикта сверяются с классом строки, а не с классом текущего
    вызова. Класс, которому строка не адресована, получает обычный режим;
    неконформная строка (ни для какого класса) — прежний именованный отказ.

    ValueError — явная неконформная строка допуска (отказ до любой записи).
    """
    if role not in JUDGE_ROLES or not isinstance(obj, str) or not SHA.fullmatch(obj):
        return 'ordinary'
    message = subprocess.run(['git', '-C', str(repo), 'show', '-s', '--format=%B', obj],
                             capture_output=True)
    if message.returncode:
        # OBJECT не читается — строки допуска нет; его существование судят двери.
        return 'ordinary'
    row = record(message.stdout.decode('utf-8', errors='replace').splitlines(),
                 REPAIR_PREFIX, 'repair')
    if row is None:
        return 'ordinary'
    resolver = subprocess.run(['bash', str(INSTALL / 'scripts/profile_resolver.sh'),
                               '--repo', str(repo)], capture_output=True,
                              env={**os.environ, 'HARNESS_PROJECT_LAYER_ROOT': str(repo)})
    if resolver.returncode:
        raise ValueError('PROFILE')
    try:
        profile = json.loads(resolver.stdout)
        actual_repo = profile['repoId']['value']
        verdict_dir = profile['workflowPaths']['verdicts']['value'].rstrip('/')
    except (ValueError, KeyError, TypeError) as error:
        raise ValueError('PROFILE') from error
    if (row['repoId'] != actual_repo or (repo_id is not None and row['repoId'] != repo_id)
            or (subject is not None and row['subjectId'] != subject)):
        raise ValueError('ADDRESS')
    # Роль строки допуска — класс судьи, чей вердикт она удостоверяет: все
    # проверки происхождения идут по этому классу, а не по классу вызова.
    proof_role = row['role']
    directory = VERDICT_DIRS[proof_role]
    path = row['verdictPath']
    if not path.startswith(verdict_dir + '/' + directory + '/') or not path.endswith('.md'):
        raise ValueError('VERDICT_PATH')
    commit = row['verdictCommit']
    require_ancestor(repo, commit, obj)
    if git(repo, 'show', '-s', '--format=%an', commit).strip() != proof_role:
        raise ValueError('VERDICT_AUTHOR')
    changed = git(repo, 'diff-tree', '--no-commit-id', '--name-only', '-r', commit).splitlines()
    if path not in changed:
        raise ValueError('VERDICT_NOT_WRITTEN')
    lines = git(repo, 'show', commit + ':' + path).splitlines()
    if lines[:1] != ['FAIL']:
        raise ValueError('NOT_FAIL')
    objects = [line[7:] for line in lines if line.startswith('OBJECT=')]
    if len(objects) != 1 or not SHA.fullmatch(objects[0]):
        raise ValueError('VERDICT_OBJECT')
    checked = objects[0]
    require_ancestor(repo, checked, commit)
    if checked == obj or commit == obj:
        raise ValueError('NO_NEW_OBJECT')
    court = [line for line in lines if line.startswith(COURT_PREFIX)]
    if len(court) != 1:
        raise ValueError('COURT_ROW')
    address = fields(court[0][len(COURT_PREFIX):])
    if any(address.get(key) != value for key, value in
           [('repo', row['repoId']), ('предмет', row['subjectId']), ('роль', proof_role)]):
        raise ValueError('COURT_ADDRESS')
    # Блок — самостоятельный раздел Markdown, а не цитата внутри строки.
    heading = '## БЛОК ' + row['blockId']
    if lines.count(heading) != 1:
        raise ValueError('BLOCK_ID')
    start = lines.index(heading) + 1
    end = next((i for i in range(start, len(lines)) if lines[i].startswith('## ')), len(lines))
    defect = record(lines[start:end], DEFECT_PREFIX, 'defect')
    if defect is None or defect['id'] != row['blockId']:
        raise ValueError('DEFECT_RECORD')
    # Строка допуска обязана называть непосредственно предыдущий вердикт своего
    # класса по этому предмету: более новый вердикт делает её устаревшей.
    history = git(repo, 'log', '--format=%H', commit + '..' + obj, '--',
                  verdict_dir + '/' + directory + '/').splitlines()
    for newer in history:
        if git(repo, 'show', '-s', '--format=%an', newer).strip() != proof_role:
            continue
        for name in git(repo, 'diff-tree', '--no-commit-id', '--name-only', '-r', newer,
                        '--', verdict_dir + '/' + directory + '/').splitlines():
            for line in git(repo, 'show', newer + ':' + name).splitlines():
                if line.startswith(COURT_PREFIX) and \
                        fields(line[len(COURT_PREFIX):]).get('предмет') == row['subjectId']:
                    raise ValueError('STALE_VERDICT')
    delta = set(filter(None, git(repo, 'diff', '--name-only', '-z', commit, obj).split('\0')))
    if not delta or not delta.issubset(set(defect['paths'])):
        raise ValueError('UNADDRESSED_DIFF')
    if proof_role != role:
        return 'ordinary'
    if freeze_contract in delta:
        return 'ordinary'
    return 'repair'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--repo', required=True)
    parser.add_argument('--role', required=True, choices=JUDGE_ROLES)
    parser.add_argument('--object', required=True)
    parser.add_argument('--subject')
    parser.add_argument('--repo-id')
    parser.add_argument('--freeze-contract')
    args = parser.parse_args()
    try:
        print(classify(args.repo, args.role, args.object, args.subject, args.repo_id,
                       args.freeze_contract))
        return 0
    except (ValueError, KeyError, OSError, subprocess.SubprocessError) as error:
        print('ОТКАЗ: JUDGES_REPAIR_INVALID ' + str(error), file=sys.stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
