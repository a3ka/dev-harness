#!/usr/bin/env python3
"""071 v3 — происхождение worktree: resolver допуска штатных runtime/isolated.

Инвариант 6 контракта 071 v3: кроме прежней ноги (ветка refs/heads/wip/<NNN>/
<автор> под ${TMPDIR:-/tmp}/dev-harness-worktrees/<hash8>/) допустимы только две
ветви — штатный runtime суда и штатный isolated-worktree omp. Допуск — по
ПРОИСХОЖДЕНИЮ, а не по пути, имени ветки или наличию файла-маркера.

  * runtime — успешный настоящий `pre_judge prepare`: запись RUNTIME_PREPARE_071
    в существующий внешний учёт S/uchet.jsonl (путь, предмет, ветка, OBJECT) плюс
    nonce экземпляра АКТУАЛЬНОЙ linked-регистрации, найденной настоящим Git
    (`rev-parse --absolute-git-dir` внутри runtime-worktree) и лежащей прямо под
    <common-dir>/worktrees/; nonce буквально равен registrationNonce записи.
    Штатная замена регистрации remove/add того же пути/OBJECT nonce не несёт —
    допуска не даёт.
  * isolated — внешний <dirname(m)>/.omp-isolation-owner.json (pid/id/startToken)
    с живым /proc (startToken) и соответствующий START существующего
    <session-root>/zamok/uchet.jsonl.

Общие условия: real Git toplevel кандидата == путь кандидата; canonical
git-common-dir кандидата буквально равен common-dir репозитория push.
Сравнения недоверенных значений — буквальные; JSON/JSONL читаются построчно,
каждая запись — самостоятельная строка.

Канон форм — scripts/gitw_worktrees_071.schema.json (побайтно из fixture-канона
fixtures/gitw_predpolet/provenance_071.schema.json); проверка — стандартный
движок JSON Schema (Draft 2020-12), не самописный формат.

Вызов:
    python3 scripts/gitw_worktrees_071.py --repo R --worktree W [--branch B]
Коды возврата:
    0 — происхождение подтверждено;
    1 — не подтверждено (причина в stderr);
    2 — нечем проверить (нет движка JSON Schema).
"""
import argparse
import json
from pathlib import Path
import re
import subprocess
import sys

HERE = Path(__file__).resolve()
SCHEMA_PATH = HERE.with_suffix('.schema.json')
ROLES = ('critic', 'adversary', 'reviewer', 'arbiter')
NONCE_NAME = 'runtime-prepare-071.nonce'
FACT_T = 'RUNTIME_PREPARE_071'

try:
    from jsonschema import Draft202012Validator
except ImportError:                                   # движок формы — предпосылка
    Draft202012Validator = None


class Fail(Exception):
    """Именованный отказ: происхождение worktree не подтверждено."""


def schema_defs():
    return json.loads(SCHEMA_PATH.read_text(encoding='utf-8'))['$defs']


def valid(kind, value):
    """Проверка формы стандартным движком JSON Schema (Draft 2020-12)."""
    if Draft202012Validator is None:
        raise Fail('нет движка JSON Schema (jsonschema) — форма не проверяется')
    validator = Draft202012Validator({'$ref': '#/$defs/' + kind, '$defs': schema_defs()})
    if not validator.is_valid(value):
        raise Fail('запись не соответствует схеме $defs/' + kind)


def run(argv, check=True):
    proc = subprocess.run([str(x) for x in argv], stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE, text=True)
    if check and proc.returncode:
        raise Fail('%s: rc=%d' % (' '.join(str(x) for x in argv), proc.returncode))
    return proc


def git(repo, *args):
    return run(['git', '-C', str(repo), *args]).stdout.strip()


def common_dir(repo):
    """Канонический общий каталог Git (симлинки разрешены)."""
    return Path(git(repo, 'rev-parse', '--path-format=absolute', '--git-common-dir')).resolve()


def safe_branch(branch):
    """Побайтовая safe-форма имени ветки (тот же tr, что в pre_judge.sh)."""
    return re.sub(rb'[^A-Za-z0-9._-]', b'_', branch.encode()).decode('ascii')


def inside(path, root):
    return path == root or root in path.parents


def records(state):
    """Записи внешнего учёта: построчно, каждая строка — самостоятельный JSON."""
    ledger = state / 'uchet.jsonl'
    if ledger.is_symlink():
        return []
    try:
        values = [json.loads(line) for line in ledger.read_text(encoding='utf-8').splitlines()]
    except (OSError, ValueError):
        return []
    return values if all(isinstance(value, dict) for value in values) else []


def start_token(pid):
    """Поле starttime живого процесса (/proc/<pid>/stat, 20-е поле после comm)."""
    return Path('/proc/%d/stat' % pid).read_text().rsplit(')', 1)[1].split()[19]


def registration_dir(worktree):
    """Admin-каталог АКТУАЛЬНОЙ linked-регистрации worktree (настоящий Git)."""
    admin = Path(git(worktree, 'rev-parse', '--absolute-git-dir')).resolve()
    if admin.parent != common_dir(worktree) / 'worktrees':
        raise Fail('регистрация не linked-worktree этого репозитория: %s' % admin)
    return admin


def resolve_runtime(repo, worktree, head, branch, expected_common):
    """Runtime: успешный prepare (факт во внешнем учёте + nonce регистрации)."""
    state = worktree.parents[2]
    if inside(state, repo) or inside(state, worktree):
        raise Fail('состояние внутри чекаута или worktree: %s' % state)
    matching = [r for r in records(state)
                if r.get('t') == FACT_T and r.get('worktree') == str(worktree)]
    if not matching:
        raise Fail('нет записи %s для этого worktree' % FACT_T)
    fact = matching[-1]
    valid('prepare', fact)
    subject = fact.get('subjectId', '')
    name = fact.get('branch', '')
    if run(['git', 'check-ref-format', 'refs/heads/' + name], check=False).returncode:
        raise Fail('ветка не проходит git check-ref-format: %s' % name)
    if name.split('/')[1] != subject:
        raise Fail('предмет записи не совпадает с веткой: %s' % subject)
    if worktree.parent.name != subject:
        raise Fail('каталог предмета не совпадает с записью: %s' % worktree.parent.name)
    if worktree.name != safe_branch(name):
        raise Fail('имя каталога не совпадает с safe-формой ветки: %s' % worktree.name)
    if branch != 'detached':
        raise Fail('runtime-worktree не detached: %s' % branch)
    if fact.get('repoCommonDir') != str(expected_common):
        raise Fail('repoCommonDir записи чужой: %s' % fact.get('repoCommonDir'))
    nonce_file = registration_dir(worktree) / NONCE_NAME
    if nonce_file.is_symlink():
        raise Fail('nonce — симлинк: %s' % nonce_file)
    try:
        nonce = nonce_file.read_text(encoding='utf-8')
    except OSError:
        raise Fail('nonce не читается: %s' % nonce_file)
    if not re.fullmatch(r'[0-9a-f]{64}\n', nonce):
        raise Fail('nonce не 64 hex + LF')
    if nonce != fact.get('registrationNonce', '') + '\n':
        raise Fail('nonce не совпадает с записью prepare')
    if fact.get('object') != head:
        raise Fail('OBJECT записи не совпадает с HEAD worktree')


def valid_start(record):
    """Форма START — по той же схеме; несоответствие просто не годится в факты."""
    try:
        valid('start', record)
    except Fail:
        return False
    return True


def resolve_isolated(repo, worktree, head, session_root):
    """Isolated omp: внешний owner-факт + живой процесс + START в учёте сессии."""
    state = session_root / 'zamok'
    if inside(state, repo) or inside(state, worktree):
        raise Fail('состояние внутри чекаута или worktree: %s' % state)
    owner_path = worktree.parent / '.omp-isolation-owner.json'
    if owner_path.is_symlink():
        raise Fail('owner-файл — симлинк: %s' % owner_path)
    try:
        owner = json.loads(owner_path.read_text(encoding='utf-8'))
    except (OSError, ValueError):
        raise Fail('owner-файл не читается: %s' % owner_path)
    valid('owner', owner)
    try:
        token = start_token(owner['pid'])
    except (OSError, IndexError, KeyError, TypeError, ValueError):
        raise Fail('живой pid не сверяем: %s' % owner.get('pid'))
    if str(owner.get('startToken')) != token:
        raise Fail('startToken не совпадает с живым процессом')
    branch = git(worktree, 'symbolic-ref', '--short', 'HEAD')
    match = re.fullmatch(r'wip/([0-9]{3})/(' + '|'.join(ROLES) + ')', branch)
    if not match:
        raise Fail('ветка isolated не судейская: %s' % branch)
    url = git(repo, 'remote', 'get-url', 'origin')
    repo_id = url.rsplit('/', 1)[-1]
    if repo_id.endswith('.git'):
        repo_id = repo_id[:-4]
    facts = [r for r in records(state) if valid_start(r)
             and r.get('repoId') == repo_id and r.get('holder') == owner['id']
             and r.get('subjectId') == match.group(1) and r.get('rol') == match.group(2)]
    if not facts:
        raise Fail('нет START в учёте сессии для этого owner')
    if facts[-1].get('object') != head:
        raise Fail('OBJECT START не совпадает с HEAD worktree')


def resolve(repo_arg, worktree_arg, branch):
    """Допуск worktree по происхождению (инвариант 6)."""
    repo = Path(repo_arg).resolve()
    worktree = Path(worktree_arg).resolve()
    expected_common = common_dir(repo)
    actual_common = common_dir(worktree)
    if actual_common != expected_common:
        raise Fail('чужой git-common-dir: %s' % actual_common)
    toplevel = Path(git(worktree, 'rev-parse', '--show-toplevel')).resolve()
    if toplevel != worktree:
        raise Fail('toplevel не совпадает с worktree: %s' % toplevel)
    head = git(worktree, 'rev-parse', 'HEAD')
    if len(worktree.parents) >= 3 and worktree.parents[1].name == 'runtime':
        resolve_runtime(repo, worktree, head, branch, expected_common)
        return
    match = re.fullmatch(r'(.+)/zones/[^/]+/\.omp/profiles/[^/]+/wt/[^/]+/m', str(worktree))
    if match:
        resolve_isolated(repo, worktree, head, Path(match.group(1)))
        return
    raise Fail('путь не runtime и не isolated: %s' % worktree)


def main():
    parser = argparse.ArgumentParser(
        description='071 v3: допуск worktree по происхождению')
    parser.add_argument('--repo', required=True)
    parser.add_argument('--worktree', required=True)
    parser.add_argument('--branch', default='detached')
    args = parser.parse_args()
    if Draft202012Validator is None:
        print('NOT_IMPLEMENTED: нет движка JSON Schema (jsonschema)', file=sys.stderr)
        return 2
    try:
        resolve(args.repo, args.worktree, args.branch)
    except Fail as exc:
        print('происхождение не подтверждено: %s' % exc, file=sys.stderr)
        return 1
    except (OSError, ValueError, KeyError, IndexError, TypeError) as exc:
        print('происхождение не подтверждено: %s' % exc, file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
