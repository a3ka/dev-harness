#!/usr/bin/env bash
# ЛОКАЛЬНЫЙ ПРЕДПОЛЁТ CI проекта — контракт 122 «CI проекта» (Г2), v+1 + дельта-205.
#
#   bash scripts/ci_preflight.sh --repo R [--workflow F] [--job J] [--contract C]
#
# Судит ЛЮБОЙ workflow-файл (и сгенерированный .github/workflows/ci.yml, и рукописный
# mobile.yml): YAML валиден (yaml-nevaliden).
#   (а) сверка объявленности ДО исполнения: при --contract C каждое упоминание
#       secrets.X / vars.X (X ∈ [A-Z][A-Z0-9_]*) во ВСЕМ тексте файла — любое поле
#       (run, env workflow/джобы/шага, with, if), любая джоба, включая station —
#       обязано быть объявлено в поле `ПРЕДПОСЫЛКИ:` контракта, иначе
#       sekrety-ne-perechisleny: X. Это текстовое сверх-приближение: выражения
#       GitHub Actions вне этого алфавита здесь НЕ вычисляются.
#   (б) рабочий каталог каждого run-шага — по старшинству GitHub Actions:
#       working-directory шага > defaults.run.working-directory джобы >
#       defaults.run.working-directory workflow > корень R; каталог ОБЯЗАН лежать
#       в репозитории: путь канонизируется (realpath) и проверяется «под
#       одноразовой копией», иначе working-directory-otsutstvuet — абсолютный путь
#       и `..` не исполняются (иначе шаг исполнился бы в самом R и мутировал его).
#       v+1: побег из копии ЧЕРЕЗ отображённое выражение ${{ github.workspace }}
#       (например `..`-хвост или симлинк наружу) — отдельная причина
#       working-directory-vne-kopii с ИСХОДНЫМ значением поля (до подстановки).
#   (в) ВЫЧИСЛЯЕМЫЙ АЛФАВИТ ВЫРАЖЕНИЙ (v+1, замкнутый): точные формы
#       ${{ secrets.X }} / ${{ vars.X }} — непустые заглушки; точная форма
#       ${{ github.workspace }} — ТОЛЬКО корень внутренней одноразовой копии
#       (working-directory шага и умолчаний workflow/джобы, текст run, значения env
#       цепочки). ВСЯКОЕ иное выражение ${{ … }} на исполнительной поверхности
#       run-шага (working-directory, run, значения env цепочки) — отказ
#       vyrazhenie-ne-podderzhano ДО исполнения шага: не молчаливый успех и не
#       bash-падение. Границы выражения вычисляет СКАНЕР: терминатор `}}` ищется
#       вне кавычек, поэтому скобка `}` внутри строкового аргумента функции
#       (format('}', …)) выражение не рвёт. uses:-шаги не исполняются, их `with:`
#       выражением не судятся; `if:` не вычисляется.
#       ДЕЛЬТА-205: у джоб class station (литерал job.env.PREFLIGHT_CLASS: station)
#       текст run и значения env вычисляемым алфавитом НЕ судятся — локально они
#       не исполняются; класс читается ДО отказа выражений. Сохранены для station:
#       сверка (а) по всему файлу, YAML, разбор working-directory с realpath-границей
#       копии и перечисление STATION-JOB.
# Джобы PREFLIGHT_CLASS: local (умолчание для рукописных) исполняются в одноразовой
# копии R (R не мутируется): каждый run-шаг — `bash -c` В ЭТОМ каталоге с окружением
# env workflow < env джобы < env шага (литералы как есть; выражения вычисляемого
# алфавита подставлены). Джобы station (эмулятор/облако) не исполняются,
# перечисляются строкой `STATION-JOB: <key>`; их секреты сверены по (а). Честный
# конец — `CIPREFLIGHT_OK jobs=<n> station=<m>` rc 0.
#
# v7 — ОТДЕЛЬНАЯ ветвь command-witness (Г2; не расширение выражений):
#
#   bash scripts/ci_preflight.sh --repo R --workflow F --witness-plan PLAN \
#        --base BASE --head HEAD --evidence OUT [--contract C]
#
# Исходные команды workflow получают локальный typed-свидетель, пригодный ТОЛЬКО
# для предъявления перед отправкой ТОГО ЖЕ sourceHead на существующий required CI
# (не required-success, не CI_SUCCESS, не основание для freeze/merge/done).
# PLAN судятся по схеме `witness.schema.json` семьи 122; станционный словарь и
# формы выражений — `witness_canon.json`: production ЧИТАЕТ эти данные рядом с
# собой и ничего не копирует. Локальные run извлекаются из YAML ДО subprocess и
# исполняются байтово (`bash -e -o pipefail -c`) ровно по одному разу во внутренней
# одноразовой копии СО СВОИМ .git и тем же каноническим origin — источник R/HEAD/
# refs не меняются. Станционные run не исполняются и остаются NOT_RUN вместе со
# всеми неисполненными YAML-поверхностями (checkout/setup/services, event/if/
# needs, env/defaults/with/outputs/permissions). Честный конец — ровно строка
# `CIPREFLIGHT_WITNESS_OK` rc 0 и `OUT/result.json`; `CIPREFLIGHT_OK` в этой ветви
# запрещён.
#
# Коды возврата: 0 — предполёт зелёный; 1 — именованный отказ из алфавита 122
# (`preflight ОТКАЗ: <причина>[: детали]` на stderr); 2 — ошибка вызова и средовая
# ветвь python-yaml-nedostupen. Отказ с rc 0 — дефект: правило 2 контракта 122
# (PASS только кодом возврата).
set -u

R=""
WF=".github/workflows/ci.yml"
JOB=""
C=""
PLAN=""
BASE=""
HEAD=""
EVIDENCE=""
# Признак встречи witness-ключей: ветвь command-witness включается ЛЮБЫМ из
# --witness-plan/--base/--head/--evidence, даже с пустым значением (иначе вызов
# с --base/--head/--evidence без плана молча уходит в прежнюю ветвь Г2).
WITNESS_KEYS=""
while [ $# -gt 0 ]; do
  case "$1" in
    --repo)         R=${2-}; shift ;;
    --workflow)     WF=${2-}; shift ;;
    --job)          JOB=${2-}; shift ;;
    --contract)     C=${2-}; shift ;;
    --witness-plan) PLAN=${2-}; WITNESS_KEYS=1; shift ;;
    --base)         BASE=${2-}; WITNESS_KEYS=1; shift ;;
    --head)         HEAD=${2-}; WITNESS_KEYS=1; shift ;;
    --evidence)     EVIDENCE=${2-}; WITNESS_KEYS=1; shift ;;
    -h|--help)
      printf 'usage: ci_preflight.sh --repo <R> [--workflow <F>] [--job <J>] [--contract <C>]\n'
      printf '       ci_preflight.sh --repo <R> --workflow <F> --witness-plan <PLAN> --base <BASE> --head <HEAD> --evidence <OUT> [--contract <C>]\n'
      exit 0 ;;
    *) printf 'preflight ОТКАЗ: неизвестный ключ: %s\n' "$1" >&2; exit 2 ;;
  esac
  shift
done
[ -n "$R" ] || {
  printf 'preflight ОТКАЗ: usage: ci_preflight.sh --repo <R> [--workflow <F>] [--job <J>] [--contract <C>]\n' >&2
  exit 2
}

export PYTHONDONTWRITEBYTECODE=1
if [ -n "$PLAN" ] || [ -n "$WITNESS_KEYS" ]; then
  # Ошибка вызова command-witness: обязательные аргументы на месте.
  # Пустой/отсутствующий --witness-plan при встреченном witness-ключе — ошибка
  # вызова этой ветви (rc 2), а не прежняя Г2.
  [ -n "$PLAN" ] || {
    printf 'preflight ОТКАЗ: usage: ci_preflight.sh --repo <R> --workflow <F> --witness-plan <PLAN> --base <BASE> --head <HEAD> --evidence <OUT> [--contract <C>]\n' >&2
    exit 2
  }
  [ -n "$BASE" ] && [ -n "$HEAD" ] && [ -n "$EVIDENCE" ] || {
    printf 'preflight ОТКАЗ: usage: ci_preflight.sh --repo <R> --workflow <F> --witness-plan <PLAN> --base <BASE> --head <HEAD> --evidence <OUT> [--contract <C>]\n' >&2
    exit 2
  }
  [ -z "$JOB" ] || {
    printf 'preflight ОТКАЗ: --job не применим к --witness-plan\n' >&2
    exit 2
  }
  # Канон формата и станционный словарь — данные семьи 122; штатный резолвер
  # профиля — соседний скрипт. Оба берутся ОТ САМОГО СКРИПТА, не от проверяемого
  # репозитория: проверяемый R может быть чужим.
  SCRIPTS_DIR="$(cd -- "$(dirname -- "$0")" && pwd -P)"
  exec python3 - "$R" "$WF" "$PLAN" "$BASE" "$HEAD" "$EVIDENCE" "$C" \
    "$SCRIPTS_DIR" "$SCRIPTS_DIR/../fixtures/workshop_project/ci_proekta_122" <<'PY'
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
from urllib.parse import quote

try:
    import jsonschema
    import yaml
except ImportError:
    print('preflight ОТКАЗ: witness-tool-unavailable', file=sys.stderr)
    raise SystemExit(2)

ROOT, WF, PLAN_PATH, BASE, HEAD, EVIDENCE, CONTRACT, SCRIPTS_DIR, FAMILY = sys.argv[1:10]
FAMILY_DIR = Path(FAMILY)


def digest(value):
    """sha256: байты — как есть, текст — UTF-8."""
    return hashlib.sha256(value if isinstance(value, bytes) else value.encode()).hexdigest()


def reject(reason, rc=1):
    """Именованный отказ: одна строка на stderr; значения не печатаются."""
    print('preflight ОТКАЗ: ' + reason, file=sys.stderr)
    raise SystemExit(rc)


def strict_json(text):
    """Строгий JSON: повтор ключа, NaN/Infinity и хвост после JSON — отказ."""
    def pairs(items):
        result = {}
        for key, value in items:
            if key in result:
                raise ValueError('duplicate key')
            result[key] = value
        return result
    return json.loads(text, object_pairs_hook=pairs,
                      parse_constant=lambda _: (_ for _ in ()).throw(ValueError('constant')))


def call(argv, **kw):
    """Запуск без наследования stdout/stderr: наружу уходит только маркер."""
    return subprocess.run([str(x) for x in argv], capture_output=True, **kw)


def git(root, *args):
    p = call(['git', '-C', root, *args])
    if p.returncode:
        reject('witness-revision-mismatch')
    return p.stdout.decode().strip()


def inside(root, path):
    return path == root or root in path.parents


def inherited_env(doc, job, step):
    """env цепочки workflow < job < step; литералы — из источника, без вычисления."""
    result = {}
    for node in (doc, job, step):
        values = node.get('env', {})
        if not isinstance(values, dict):
            reject('witness-source-mismatch')
        result.update(values)
    return result


def obligations(doc):
    """ВСЕ неисполненные YAML-поверхности: JSON Pointer к исходному значению.

    Значение описывается digest канонического JSON: содержимое наружу не идёт,
    но адрес (указатель) и байты исходника остаются проверяемыми.
    """
    out = []

    def add(parts, value):
        path = '/' + '/'.join(str(x).replace('~', '~0').replace('/', '~1') for x in parts)
        out.append({'path': path,
                    'sourceSha256': digest(json.dumps(value, sort_keys=True, ensure_ascii=False,
                                                     separators=(',', ':'))),
                    'status': 'NOT_RUN'})

    for key, value in doc.items():
        if key != 'jobs':
            add([key], value)
    for name, job in doc['jobs'].items():
        for key, value in job.items():
            if key != 'steps':
                add(['jobs', name, key], value)
        for index, step in enumerate(job.get('steps', [])):
            for key, value in step.items():
                if key != 'run':
                    add(['jobs', name, 'steps', index, key], value)
    return out


def declared_names(path):
    """Поле `ПРЕДПОСЫЛКИ:` контракта: строки `- secret ИМЯ` / `- variable ИМЯ`.

    Контракт без поля — прежняя причина Г3 `predposylki-otsutstvuyut`: сверять
    объявленность нечем, а «ничего не объявлено» молча пропустило бы секрет.
    """
    try:
        text = Path(path).read_text()
    except OSError:
        reject('predposylki-otsutstvuyut')
    names = set()
    inside_block = False
    for line in text.splitlines():
        if line.startswith('ПРЕДПОСЫЛКИ:'):
            inside_block = True
            continue
        if not inside_block:
            continue
        if not line.strip():
            break
        match = re.match(r'^- (secret|variable) ([A-Z][A-Z0-9_]*)$', line)
        if match:
            names.add((match.group(1), match.group(2)))
    if not inside_block:
        reject('predposylki-otsutstvuyut')
    return names


def main():
    try:
        schema = json.loads((FAMILY_DIR / 'witness.schema.json').read_text())
        canon = json.loads((FAMILY_DIR / 'witness_canon.json').read_text())
    except (OSError, ValueError):
        reject('witness-tool-unavailable', 2)

    # ── PLAN: строгий JSON и схема; ни одного приведения типов ──────────────
    try:
        plan = strict_json(Path(PLAN_PATH).read_text())
        jsonschema.Draft202012Validator(schema).validate(plan)
    except (OSError, ValueError, jsonschema.ValidationError):
        reject('witness-plan-invalid')

    # ── Изоляция источника: свой .git, без alternates, чистое дерево ─────────
    root = Path(ROOT).resolve()
    if not (root / '.git').is_dir() or (root / '.git').is_symlink():
        reject('witness-isolation-mismatch')
    common = Path(git(root, 'rev-parse', '--path-format=absolute', '--git-common-dir')).resolve()
    if common != root / '.git' or (common / 'objects/info/alternates').exists():
        reject('witness-isolation-mismatch')
    if git(root, 'status', '--porcelain', '--untracked-files=no'):
        reject('witness-isolation-mismatch')

    # ── Происхождение: actual origin буквально равен repository плана ─────────
    origins = git(root, 'config', '--get-all', 'remote.origin.url').splitlines()
    if origins != [plan['repository']]:
        reject('witness-project-mismatch')

    # ── Идентичность проекта — штатный effective profile ─────────────────────
    resolved = call(['bash', str(Path(SCRIPTS_DIR) / 'profile_resolver.sh'), '--repo', str(root)],
                    env=dict(os.environ, HARNESS_PROJECT_LAYER_ROOT=str(root)))
    try:
        profile = strict_json(resolved.stdout)
        identity = {'projectId': profile['projectId']['value']}
        if resolved.returncode or profile['git']['value']['canonicalRemote'] != plan['repository']:
            reject('witness-project-mismatch')
    except (KeyError, TypeError, ValueError):
        reject('witness-project-mismatch')
    if identity.get('projectId') != plan['projectId']:
        reject('witness-project-mismatch')

    # ── Ревизии: HEAD = sourceHead = --head = executionCheckout.sha ──────────
    # ancestry BASE→HEAD не требуется и merge-base не подменяет base.
    if (plan['sourceHead'] != HEAD or plan['base'] != BASE
            or git(root, 'rev-parse', 'HEAD') != HEAD
            or git(root, 'rev-parse', 'refs/remotes/origin/main') != BASE
            or plan['executionCheckout'] != {'kind': 'local-source-head', 'sha': HEAD}):
        reject('witness-revision-mismatch')
    git(root, 'cat-file', '-e', BASE + '^{commit}')

    # ── Пути: workflow — безопасный относительный путь под R; наружу — отказ ─
    if '..' in Path(WF).parts or WF != plan['workflow']:
        reject('witness-isolation-mismatch')
    wf = (root / WF).resolve()
    if not inside(root, wf):
        reject('witness-isolation-mismatch')
    for path in root.rglob('*'):
        if '.git' not in path.relative_to(root).parts and path.is_symlink() \
                and not inside(root, path.resolve()):
            reject('witness-isolation-mismatch')

    # ── Источник: байты workflow и структура YAML — до исполнения ───────────
    try:
        text = wf.read_text()
        if digest(wf.read_bytes()) != plan['workflowSha256']:
            reject('witness-source-mismatch')
        doc = yaml.load(text, Loader=yaml.BaseLoader)
        if not isinstance(doc, dict) or not isinstance(doc.get('jobs'), dict) or not doc['jobs']:
            reject('witness-source-mismatch')
        for job in doc['jobs'].values():
            if (not isinstance(job, dict) or not isinstance(job.get('steps', []), list)
                    or any(not isinstance(step, dict) for step in job.get('steps', []))):
                reject('witness-source-mismatch')
    except (OSError, yaml.YAMLError):
        reject('witness-source-mismatch')

    # ── Прежняя сверка объявленности: по ВСЕМУ workflow, включая станцию ─────
    if CONTRACT:
        declared = declared_names(CONTRACT)
        for kind, name in re.findall(r'\b(secrets|vars)\.([A-Z][A-Z0-9_]*)\b', text):
            if ('secret' if kind == 'secrets' else 'variable', name) not in declared:
                reject('sekrety-ne-perechisleny')

    # ── OUT: новый путь вне R, без симлинков и существующего назначения ─────
    out = Path(EVIDENCE).absolute()
    if (out.exists() or out.is_symlink() or '..' in out.parts
            or inside(root, out.resolve()) or any(x.is_symlink() for x in out.parents)):
        reject('witness-isolation-mismatch')
    sandbox = out / 'checkout'

    # ── Покрытие: множество и порядок run-индексов буквально равны источнику ─
    pending = []
    checkouts = {}
    if set(plan['jobs']) != set(doc['jobs']):
        reject('witness-coverage-mismatch')
    for name, job in doc['jobs'].items():
        steps = job.get('steps', [])
        source = {i: s for i, s in enumerate(steps) if 'run' in s}
        entries = plan['jobs'][name]
        if [s['index'] for s in entries] != list(source):
            reject('witness-coverage-mismatch')
        checkout = [s for s in steps
                    if str(s.get('uses', '')).startswith('actions/checkout@')
                    and not s.get('with', {}).get('repository')]
        ref = checkout[0].get('with', {}).get('ref') if checkout else None
        checkouts[name] = ('NOT_RUN:no-checkout' if not checkout else
                           'NOT_RUN:pr-default-merge' if ref is None else
                           'NOT_RUN:explicit-source-head'
                           if ref == '${{ github.event.pull_request.head.sha }}' else
                           'NOT_RUN:other-ref')
        for entry in entries:
            step = source[entry['index']]
            command = step['run']
            if not isinstance(command, str) or digest(command) != entry['runSha256']:
                reject('witness-source-mismatch')
            wd = '.'
            for node in (doc, job):
                wd = node.get('defaults', {}).get('run', {}).get('working-directory', wd)
            wd = step.get('working-directory', wd)
            if not isinstance(wd, str):
                reject('witness-isolation-mismatch')
            if wd == '${{ github.workspace }}':
                wd = '.'
            resolved_wd = (root / wd).resolve()
            if not inside(root, resolved_wd) or not resolved_wd.is_dir():
                reject('witness-isolation-mismatch')
            station = next((c['reason'] for c in canon['station'] if c['run'] == command), None)
            if entry['execution'] == 'station':
                if station != entry['stationReason']:
                    reject('witness-coverage-mismatch')
                pending.append((name, entry, command, None, None))
                continue
            shell = 'bash'
            for node in (doc, job):
                shell = node.get('defaults', {}).get('run', {}).get('shell', shell)
            if step.get('shell', shell) != 'bash':
                reject('witness-source-mismatch')
            # Канонический station-run не исполняется локально; произвольный
            # `${{…}}` — не выражение: отказ, а не перенос в станцию.
            if station or '${{' in command:
                reject('witness-coverage-mismatch')
            env = inherited_env(doc, job, step)
            bindings = entry['bindings']
            if set(bindings) - (set(env) | set(canon['ambient'])):
                reject('witness-plan-invalid')
            for key, value in env.items():
                if not isinstance(value, str):
                    reject('witness-source-mismatch')
                binding = bindings.get(key)
                if '${{' in value:
                    expected = canon['expressions'].get(value)
                    variable = re.fullmatch(r'\$\{\{ vars\.([A-Z][A-Z0-9_]*) \}\}', value)
                    if variable:
                        expected = 'repository-variable'
                    if (binding is None or binding['source'] != expected
                            or (variable and binding.get('name') != variable[1])):
                        reject('witness-prerequisite-mismatch')
                elif binding and binding['source'] != 'disposable-pg18':
                    reject('witness-prerequisite-mismatch')
            for key in canon['ambient']:
                if key in bindings and bindings[key] != {'source': canon['ambient'][key]}:
                    reject('witness-prerequisite-mismatch')
            pending.append((name, entry, command, env, resolved_wd.relative_to(root)))
    if not any(env is not None for _, _, _, env, _ in pending):
        reject('witness-coverage-mismatch')

    # ── Замкнутые env-источники: значение разрешается ОДИН раз и ДО команд; ──
    #    в argv, stdout/stderr, RESULT и evidence значения не попадают.
    values = {'base': BASE, 'head': HEAD,
              'repository': plan['repository'].removeprefix('https://github.com/').removesuffix('.git'),
              'workspace': str(sandbox), 'scratch': str(out / 'scratch'),
              'output': str(out / 'gha-output')}
    external = {}
    for _, entry, _, env, _ in pending:
        if env is None:
            continue
        for binding in entry['bindings'].values():
            key = (binding['source'], binding.get('name'))
            if key in external or key[0] in values:
                continue
            if key[0] == 'repository-variable':
                proc = call(['gh', 'variable', 'get', key[1], '-R', plan['repository']])
            elif key[0] == 'gh-read-auth':
                permissions = call(['gh', 'api', 'repos/' + values['repository'], '--jq', '.permissions'])
                try:
                    rights = strict_json(permissions.stdout)
                    if permissions.returncode or any(rights.get(k) for k in ('push', 'admin', 'maintain')):
                        reject('witness-prerequisite-mismatch')
                except ValueError:
                    reject('witness-prerequisite-mismatch')
                proc = call(['gh', 'auth', 'token'])
            else:
                # disposable-pg18: дескриптор НАСЛЕДУЕТСЯ от вызывающего, он не
                # приезжает в PLAN; libpq читает PG* из env, поэтому пароль не
                # становится значением argv.
                raw = os.environ.get(key[1], '')
                try:
                    db = strict_json(raw)
                    jsonschema.Draft202012Validator(
                        {'$defs': schema['$defs'], '$ref': '#/$defs/pgDescriptor'}).validate(db)
                    if db['ownerHead'] != HEAD or db['disposable'] is not True:
                        reject('witness-prerequisite-mismatch')
                    probe_env = dict(os.environ, **db['libpq'])
                    proc = call(['psql', '-XAtqc',
                                 "SELECT current_setting('server_version_num')::int / 10000"],
                                env=probe_env)
                    if proc.returncode or proc.stdout.strip() != b'18':
                        reject('witness-prerequisite-mismatch')
                    pg = db['libpq']
                    external[key] = 'postgresql://%s:%s@%s:%s/%s' % (
                        quote(pg['PGUSER'], safe=''), quote(pg['PGPASSWORD'], safe=''),
                        pg['PGHOST'], pg['PGPORT'], quote(pg['PGDATABASE'], safe=''))
                    continue
                except (KeyError, TypeError, ValueError, jsonschema.ValidationError):
                    reject('witness-prerequisite-mismatch')
            if proc.returncode or not proc.stdout.strip():
                reject('witness-prerequisite-mismatch')
            external[key] = proc.stdout.decode().strip()

    # ── Исполнение: внутренняя одноразовая копия со СВОИМ .git; R не меняется ─
    expected_obligations = obligations(doc)
    out.mkdir(parents=True)
    (out / 'scratch').mkdir()
    (out / 'gha-output').touch()
    shutil.copytree(root, sandbox, symlinks=True)
    results = []
    for number, (name, entry, command, env, wd) in enumerate(pending):
        result = {'job': name, 'index': entry['index'], 'runSha256': entry['runSha256'],
                  'status': 'not_run_station', 'rc': None, 'evidencePath': None}
        if env is not None:
            child_env = {key: os.environ[key] for key in ('PATH', 'HOME', 'LANG') if key in os.environ}
            child_env.update(env)
            for key, source in canon['ambient'].items():
                child_env[key] = values[source]
            for key, binding in entry['bindings'].items():
                source = binding['source']
                child_env[key] = (values[source] if source in values
                                  else external[(source, binding.get('name'))])
            proc = call(['bash', '-e', '-o', 'pipefail', '-c', command],
                        cwd=sandbox / wd, env=child_env)
            if proc.returncode:
                reject('witness-local-failure')
            if (digest((sandbox / WF).read_bytes()) != plan['workflowSha256']
                    or git(sandbox, 'rev-parse', 'HEAD') != HEAD):
                reject('witness-source-mismatch')
            evidence = 'step-%d.json' % number
            (out / evidence).write_text(json.dumps({'rc': proc.returncode,
                                                    'stdoutSha256': digest(proc.stdout),
                                                    'stderrSha256': digest(proc.stderr)}))
            result.update(status='executed', rc=0, evidencePath=evidence)
        results.append(result)

    result = {'schemaVersion': 1, 'kind': 'command-witness-result', 'projectId': plan['projectId'],
              'repository': plan['repository'], 'workflowSha256': plan['workflowSha256'],
              'base': BASE, 'sourceHead': HEAD, 'executionCheckout': plan['executionCheckout'],
              'ghaCheckout': checkouts, 'steps': results,
              'localExecuted': sum(s['status'] == 'executed' for s in results),
              'stationObligations': expected_obligations, 'notAuthority': canon['notAuthority']}
    jsonschema.Draft202012Validator(
        {'$defs': schema['$defs'], '$ref': '#/$defs/result'}).validate(result)
    (out / 'result.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    print('CIPREFLIGHT_WITNESS_OK')
    return 0


try:
    raise SystemExit(main())
except FileNotFoundError:
    reject('witness-tool-unavailable', 2)
PY
fi
exec python3 - "$R" "$WF" "$JOB" "$C" <<'PY'
import os
import re
import shutil
import subprocess
import sys
import tempfile

ROOT, WF, JOB, CONTRACT = sys.argv[1:5]
STUB_PREFIX = 'PREFLIGHT-STUB-'
# Точная форма выражения — единственное место подстановки; токен вида secrets.X
# встречается в любом поле файла и судится по объявленности.
EXPR_RE = re.compile(r'\$\{\{\s*(secrets|vars)\.([A-Z][A-Z0-9_]*)\s*\}\}')
TOKEN_RE = re.compile(r'\b(secrets|vars)\.([A-Z][A-Z0-9_]*)\b')
DECLARED_RE = re.compile(r'^- (secret|variable) ([A-Z][A-Z0-9_]*)$')
# v+1: точная форма ${{ github.workspace }} — единственное отображение на корень
# внутренней одноразовой копии (не на путь исходного R: шаг исполняется в копии).
WS_RE = re.compile(r'\$\{\{\s*github\.workspace\s*\}\}')
# Корень копии для подстановки workspace; до создания копии подстановки нет.
COPY_ROOT = None


def refuse(reason, detail=None, rc=1):
    sys.stderr.write('preflight ОТКАЗ: %s\n'
                     % (reason if detail is None else '%s: %s' % (reason, detail)))
    sys.exit(rc)


try:
    import yaml
except Exception:
    refuse('python-yaml-nedostupen', rc=2)


def node_dict(value):
    return value if isinstance(value, dict) else {}


def env_of(node):
    """env узла (workflow, джоба, шаг); не отображение — пусто."""
    return node_dict(node.get('env')) if isinstance(node, dict) else {}


def default_workdir(node, inherited):
    """defaults.run.working-directory узла; нет своего — наследуемое (старшинство)."""
    run = node_dict(node_dict(node).get('defaults')).get('run')
    value = node_dict(run).get('working-directory')
    return value if isinstance(value, str) and value else inherited


def first_expression(text):
    """Первое выражение ${{ … }} — СКАНЕРОМ, не regexp [^}]*: терминатор `}}`
    ищется ВНЕ кавычек, поэтому `}` внутри строкового аргумента функции
    (format('}', …)) выражение не рвёт; терминатора нет — выражения нет."""
    begin = text.find('${{')
    if begin < 0:
        return None
    index, quote, length = begin + 3, None, len(text)
    while index < length:
        char = text[index]
        if quote is None and (char == '"' or char == "'"):
            quote = char
        elif quote is not None and quote == char:
            quote = None
        elif quote is None and char == '}' and text.startswith('}}', index):
            return text[begin:index + 2]
        index += 1
    return None


def substitute(text):
    """Вычисляемый алфавит целиком: ${{ github.workspace }} — корень копии,
    ${{ secrets.X }}/${{ vars.X }} — непустые заглушки."""
    if COPY_ROOT is not None:
        text = WS_RE.sub(lambda m: COPY_ROOT, text)
    return EXPR_RE.sub(lambda m: STUB_PREFIX + m.group(2), text)


def refuse_expression(text):
    """Остаточное выражение вне вычисляемого алфавита на исполнительной
    поверхности — именованный отказ ДО исполнения шага (v+1): не молчаливый
    успех (значение ушло шагу литералом) и не bash-падение (bad substitution)."""
    rest = first_expression(substitute(text))
    if rest is not None:
        refuse('vyrazhenie-ne-podderzhano', rest)


def literal(value):
    """Значение env как есть; булево — в записи GitHub Actions."""
    if isinstance(value, bool):
        return 'true' if value else 'false'
    return '' if value is None else str(value)


def step_env(doc, job, step):
    """Окружение шага по старшинству: env workflow < env джобы < env шага."""
    chain = dict(os.environ)
    for node in (doc, job, step):
        for key, value in env_of(node).items():
            chain[str(key)] = substitute(literal(value))
    return chain


def declared_names(path):
    """Поле `ПРЕДПОСЫЛКИ:` контракта (маркер в первой колонке, тело до пустой строки).

    Имя secret/variable — [A-Z][A-Z0-9_]*, ровно алфавит гейта check_predposylki.sh
    и ровно алфавит ссылок TOKEN_RE: одна грамматика в трёх местах, а не две
    (правка поля не должна расходиться между гейтом и предполётом).
    """
    if not path or not os.path.isfile(path):
        sys.stderr.write('preflight ОТКАЗ: контракт не найден: %s\n' % path)
        sys.exit(2)
    names = {'secret': set(), 'variable': set()}
    inside = False
    with open(path, encoding='utf-8') as f:
        for line in f.read().splitlines():
            if line.startswith('ПРЕДПОСЫЛКИ:'):
                inside = True
                continue
            if not inside:
                continue
            if not line.strip():
                break
            match = DECLARED_RE.match(line)
            if match:
                names[match.group(1)].add(match.group(2))
    return names


workflow = os.path.join(ROOT, WF)
if not os.path.isfile(workflow):
    refuse('workflow-otsutstvuet', WF)
try:
    with open(workflow, encoding='utf-8') as f:
        text = f.read()
    doc = yaml.safe_load(text)
except Exception as e:
    refuse('yaml-nevaliden', str(e).replace('\n', ' ')[:200])
jobs = doc.get('jobs') if isinstance(doc, dict) else None
if not isinstance(jobs, dict) or not jobs:
    refuse('yaml-nevaliden', 'нет непустого отображения jobs')

if JOB:
    if JOB not in jobs:
        # Не домен проекта, а ошибка вызова: джобы с таким ключом в файле нет.
        sys.stderr.write('preflight ОТКАЗ: несуществующая джоба: %s\n' % JOB)
        sys.exit(2)
    selected = [JOB]
else:
    selected = list(jobs)

if CONTRACT:
    # (а) сверка объявленности ДО исполнения и до разбора каталогов — по всему
    # тексту файла, любой класс джобы (правило 7: сверх-приближение).
    declared = declared_names(CONTRACT)
    for kind, name in TOKEN_RE.findall(text):
        if name not in declared['secret' if kind == 'secrets' else 'variable']:
            refuse('sekrety-ne-perechisleny', name)

workdir_workflow = default_workdir(doc, '.')
parent = '/tmp/dev-harness-verify' if os.path.isdir('/tmp/dev-harness-verify') else None
scratch = tempfile.mkdtemp(prefix='ci122-preflight-', dir=parent)
copy = os.path.join(scratch, 'repo')
copy_real = os.path.realpath(copy)


def resolve_workdir(step_wd):
    """Каталог шага В одноразовой копии R: realpath + проверка «лежит под копией».

    os.path.join на абсолютном step_wd отбрасывает префикс копии (шаг исполнился бы
    в самом R и мутировал его), а `..` выводил за её корень. Канонизируем и
    спрашиваем: каталог существует и лежит под копией — иначе именованный отказ.
    v+1: побег из копии ЧЕРЕЗ отображённое выражение github.workspace — своя
    причина (working-directory-vne-kopii), буквальный путь наружу — прежняя
    (working-directory-otsutstvuet). Возвращает (каталог, причина).
    """
    resolved = os.path.realpath(os.path.join(copy, substitute(step_wd)))
    inside = resolved == copy_real or resolved.startswith(copy_real + os.sep)
    if not inside:
        if WS_RE.search(step_wd):
            return None, 'working-directory-vne-kopii'
        return None, 'working-directory-otsutstvuet'
    if not os.path.isdir(resolved):
        return None, 'working-directory-otsutstvuet'
    return resolved, None


try:
    # symlinks=True: симлинки переносятся симлинками (как делает checkout на GitHub),
    # и битый симлинк в R не роняет копирование трассировкой shutil.Error.
    shutil.copytree(ROOT, copy, ignore=shutil.ignore_patterns('.git'), symlinks=True)
    COPY_ROOT = copy
    local_count = 0
    station_names = []
    for name in selected:
        job = jobs[name]
        if not isinstance(job, dict):
            refuse('yaml-nevaliden', 'джоба %s — не отображение' % name)
        job_class = literal(env_of(job).get('PREFLIGHT_CLASS', 'local'))
        job_workdir = default_workdir(job, workdir_workflow)
        steps = job.get('steps') or []
        if not isinstance(steps, list):
            refuse('yaml-nevaliden', 'джоба %s: steps — не список' % name)
        runnable = []
        for step in steps:
            if not isinstance(step, dict):
                refuse('yaml-nevaliden', 'джоба %s: шаг — не отображение' % name)
            if 'run' not in step:
                continue          # uses:-шаги локально не исполняются
            if not isinstance(step['run'], str):
                refuse('yaml-nevaliden', 'джоба %s: run — не строка' % name)
            step_wd = step['working-directory'] \
                if isinstance(step.get('working-directory'), str) else job_workdir
            # v+1: исполнительная поверхность шага судится ДО исполнения —
            # остаточное выражение вне вычисляемого алфавита отказывает.
            # working-directory — у ВСЕХ джоб (дельта-205 сохраняет разбор
            # каталога), текст run и значения env цепочки — только у local
            # (станция локально не исполняется; класс прочитан ДО отказа).
            refuse_expression(step_wd)
            if job_class != 'station':
                refuse_expression(step['run'])
                for node in (doc, job, step):
                    for value in env_of(node).values():
                        refuse_expression(literal(value))
            step_dir, reason = resolve_workdir(step_wd)
            if reason is not None:
                # Отказ несёт ИСХОДНОЕ значение поля (до подстановки
                # github.workspace): иначе побег читается как путь копии.
                refuse(reason, step_wd)
            runnable.append((step, step_dir))
        if job_class == 'station':
            station_names.append(name)
            continue
        local_count += 1
        for step, step_dir in runnable:
            proc = subprocess.run(['bash', '-c', substitute(step['run'])],
                                  cwd=step_dir,
                                  env=step_env(doc, job, step),
                                  stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
            if proc.returncode != 0:
                key = step.get('name') if isinstance(step.get('name'), str) else 'step'
                # Хвост вывода шага — в отказ: именованная причина говорит ГДЕ,
                # а причина падения видна в том, что шаг напечатал (боль 995: CI
                # сначала отвечает «command not found», и это видно здесь).
                tail = proc.stdout.decode('utf-8', 'replace').strip()[-400:]
                tail = ' '.join(tail.split())
                refuse('shag-upal', '%s/%s (rc=%d)%s'
                       % (name, key, proc.returncode, ': ' + tail if tail else ''))
    for name in station_names:
        sys.stdout.write('STATION-JOB: %s\n' % name)
    sys.stdout.write('CIPREFLIGHT_OK jobs=%d station=%d\n'
                     % (local_count, len(station_names)))
finally:
    shutil.rmtree(scratch, ignore_errors=True)
sys.exit(0)
PY
