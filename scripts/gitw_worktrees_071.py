#!/usr/bin/env python3
# НЕ БАРЬЕР: read-only резолвер происхождения worktree (контракт 071 v3, инвариант 6) —
# соседний модуль scripts/gitw_preflight_071.sh (пин по расположению, НЕ PATH); дверью CI
# не является и фикстуры не требует; приёмка предмета — батарея
# fixtures/gitw_predpolet/provenance_071.py и fixtures/gitw_predpolet/red_predpolet_071.sh;
# коды возврата модуля перечислены в докстринге ниже.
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

Канон форм — fixtures/gitw_predpolet/provenance_071.schema.json (единственный
источник истины); проверка — стандартный движок JSON Schema (Draft 2020-12), не
самописный формат. Канон читается относительно корня репозитория (рядом с
резолвером и по --repo). Когда канон недостижим (резолвер разошён один, без
дерева fixtures/ — так строит миры батарея), работает встроенная побайтная копия
канона; когда канон достижим, встроенная копия обязана совпадать с ним
структурно, и расхождение даёт именованный отказ (fail-closed), а не молчаливый
выбор одного из двух.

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
CANON_PARTS = ('fixtures', 'gitw_predpolet', 'provenance_071.schema.json')
# Встроенная копия канона форм — побайтно текст
# fixtures/gitw_predpolet/provenance_071.schema.json. Служит страховкой там, где
# резолвер разошён один (батарея копирует только scripts/), и предметом самопроверки:
# при достижимом каноне копия обязана совпасть с ним структурно.
EMBEDDED_SCHEMA = r'''{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$defs": {
    "path": {"type": "string", "pattern": "^/[^\\u0000-\\u001f]+$"},
    "object": {"type": "string", "pattern": "^[0-9a-f]{40}$"},
    "subject": {"type": "string", "pattern": "^[0-9]{3}$"},
    "prepare": {
      "type": "object",
      "required": ["t", "repoCommonDir", "subjectId", "branch", "object", "worktree", "registrationNonce"],
      "additionalProperties": false,
      "properties": {
        "t": {"const": "RUNTIME_PREPARE_071"},
        "repoCommonDir": {"$ref": "#/$defs/path"},
        "subjectId": {"$ref": "#/$defs/subject"},
        "branch": {"type": "string", "pattern": "^wip/[0-9]{3}/[^/]+$"},
        "object": {"$ref": "#/$defs/object"},
        "worktree": {"$ref": "#/$defs/path"},
        "registrationNonce": {"type": "string", "pattern": "^[0-9a-f]{64}$"}
      }
    },
    "start": {
      "type": "object",
      "required": ["t", "repoId", "subjectId", "holder", "klass", "rol", "object", "isolated"],
      "properties": {
        "t": {"const": "START"},
        "repoId": {"type": "string", "minLength": 1},
        "subjectId": {"$ref": "#/$defs/subject"},
        "holder": {"type": "string", "pattern": "^[A-Za-z0-9._/-]+$"},
        "klass": {"const": "sudja"},
        "rol": {"enum": ["critic", "adversary", "reviewer", "arbiter"]},
        "object": {"$ref": "#/$defs/object"},
        "isolated": {"const": true}
      }
    },
    "owner": {
      "type": "object",
      "required": ["pid", "id", "startToken"],
      "additionalProperties": false,
      "properties": {
        "pid": {"type": "integer", "minimum": 1},
        "id": {"type": "string", "pattern": "^[A-Za-z0-9._/-]+$"},
        "startToken": {"type": "string", "pattern": "^[0-9]+$"}
      }
    }
  }
}
'''
ROLES = ('critic', 'adversary', 'reviewer', 'arbiter')
NONCE_NAME = 'runtime-prepare-071.nonce'
FACT_T = 'RUNTIME_PREPARE_071'

try:
    from jsonschema import Draft202012Validator
except ImportError:                                   # движок формы — предпосылка
    Draft202012Validator = None


class Fail(Exception):
    """Именованный отказ: происхождение worktree не подтверждено."""


def canon_paths(repo=None):
    """Пути канона форм: корень рядом с резолвером и корень переданного репозитория."""
    roots = [HERE.parent.parent]
    if repo is not None:
        roots.append(Path(repo).resolve())
    paths = []
    for root in roots:
        path = root.joinpath(*CANON_PARTS)
        if path not in paths:
            paths.append(path)
    return paths


def load_schema(repo=None):
    """Канон форм — с самопроверкой встроенной копии против канона.

    Канон (fixtures/gitw_predpolet/provenance_071.schema.json) — единственный
    источник истины и он предпочтителен. Встроенная копия — страховка для сборок,
    где резолвер разошён один (батарея копирует только scripts/, дерева fixtures/
    рядом нет): тогда канон недостижим и работает копия. Канон достижим — копия
    обязана совпадать с ним структурно; расхождение — именованный отказ
    (fail-closed), а не тихий выбор одного из двух.
    """
    embedded = json.loads(EMBEDDED_SCHEMA)
    for path in canon_paths(repo):
        if not path.is_file():
            continue
        try:
            canon = json.loads(path.read_text(encoding='utf-8'))
        except (OSError, ValueError) as exc:
            raise Fail('канон форм не читается: %s (%s)' % (path, exc))
        if canon != embedded:
            raise Fail('встроенная копия схемы разошлась с каноном: %s' % path)
        return canon
    return embedded


def valid(kind, value, schema):
    """Проверка формы стандартным движком JSON Schema (Draft 2020-12)."""
    if Draft202012Validator is None:
        raise Fail('нет движка JSON Schema (jsonschema) — форма не проверяется')
    validator = Draft202012Validator({'$ref': '#/$defs/' + kind, '$defs': schema['$defs']})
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


def resolve_runtime(repo, worktree, head, branch, expected_common, schema):
    """Runtime: успешный prepare (факт во внешнем учёте + nonce регистрации)."""
    state = worktree.parents[2]
    if inside(state, repo) or inside(state, worktree):
        raise Fail('состояние внутри чекаута или worktree: %s' % state)
    matching = [r for r in records(state)
                if r.get('t') == FACT_T and r.get('worktree') == str(worktree)]
    if not matching:
        raise Fail('нет записи %s для этого worktree' % FACT_T)
    fact = matching[-1]
    valid('prepare', fact, schema)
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


def valid_start(record, schema):
    """Форма START — по той же схеме; несоответствие просто не годится в факты."""
    try:
        valid('start', record, schema)
    except Fail:
        return False
    return True


def resolve_isolated(repo, worktree, head, session_root, schema):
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
    valid('owner', owner, schema)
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
    facts = [r for r in records(state) if valid_start(r, schema)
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
    schema = load_schema(repo)
    expected_common = common_dir(repo)
    actual_common = common_dir(worktree)
    if actual_common != expected_common:
        raise Fail('чужой git-common-dir: %s' % actual_common)
    toplevel = Path(git(worktree, 'rev-parse', '--show-toplevel')).resolve()
    if toplevel != worktree:
        raise Fail('toplevel не совпадает с worktree: %s' % toplevel)
    head = git(worktree, 'rev-parse', 'HEAD')
    if len(worktree.parents) >= 3 and worktree.parents[1].name == 'runtime':
        resolve_runtime(repo, worktree, head, branch, expected_common, schema)
        return
    match = re.fullmatch(r'(.+)/zones/[^/]+/\.omp/profiles/[^/]+/wt/[^/]+/m', str(worktree))
    if match:
        resolve_isolated(repo, worktree, head, Path(match.group(1)), schema)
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
