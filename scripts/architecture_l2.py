#!/usr/bin/env python3
# НЕ БАРЬЕР: модуль решения по акту владельца (контракт 260), а не дверь: право
# владения и все решения по слиянию остаются в scripts/merge_architecture_pr.sh,
# грамматика акта — в config/architecture_l2.schema.json; приёмка предмета —
# батарея fixtures/workshop_project/architecture_door_260/red_architecture_260.sh,
# а не этот модуль; коды возврата перечислены в докстринге ниже.
"""Дверь L2 архитектурного слияния: явный вход по акту владельца (контракт 260).

ВХОД (вызывает scripts/merge_architecture_pr.sh при явном `--level L2`):
    python3 scripts/architecture_l2.py <корень-архитектуры> <номер-PR> <head-sha40> <owner/repo>

ЧТО ДЕЛАЕТ
  1. Акт владельца читается ТОЛЬКО regular blob 100644
     governance/decisions/architecture-merges.json на однократно зафиксированном
     refs/remotes/origin/main АРХИТЕКТУРЫ. Ни рабочее дерево, ни ветка PR, ни
     тело PR, ни чат источником не являются. Грамматика записи — JSON Schema
     2020-12 (config/architecture_l2.schema.json — от корня установки): это
     единственный источник грамматики, и она несёт побайтово схему фикстуры.
     Сама схема перед этим проверяется (метасхема 2020-12 + минимальная
     грамматика акта): повреждённая или бессодержательная схема — rc 2
     DOOR_INFRA_ERROR, ДО любого решения по акту.
  2. По точному repository/pr/head нужна РОВНО ОДНА запись. Её поля обязаны
     совпасть с живым состоянием: baseCommit — предок head И protected main;
     beforeDigest — канонический digest baseline из baseCommit (существующий
     release.js, не SHA-256 pretty JSON); afterDigest — digest снимка
     кандидата; deltaSha256 — SHA-256 сырых байтов дельты ВСЕГО дерева.
  3. Реальный L2-путь: approval-channel → check (доверенный before) → snapshot →
     сверка акта → check (ОПУБЛИКОВАННЫЙ владельцем owner-snapshot). Первый
     rc1 допустим только при измеренном minimumLevel=L2 и ошибках, целиком
     принадлежащих baseline.findings полного отчёта; посторонняя ошибка —
     отказ. Последний check обязан дать rc0, baselineStatus=PASS,
     requiredModelGate=PASS и пустой incompatibleContracts.

КОДЫ: 0 — путь открыт (дверь может слить); 1 — именованный отказ (причина в
stdout, слияния нет); 2 — нечем проверить (DOOR_INFRA_ERROR в stderr) — это не
разрешение и не поимка: красным по инфраструктуре не зачитывается.
"""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

from jsonschema import Draft202012Validator, SchemaError

SOURCE = 'governance/decisions/architecture-merges.json'
PROTECTED = 'refs/remotes/origin/main'
BASELINE = 'governance/baseline/approved.json'
# Грамматика акта лежит в config/ КОРНЯ УСТАНОВКИ (тот же корень, что и
# остальные пути харнесса): путь выводится от собственного положения модуля,
# а не от cwd и не из переменной окружения — иначе дверь читала бы грамматику
# из чужого каталога. Схема в scripts/ не лежит: area-scan verify_antiplacebo
# считает каждый файл scripts/ исполняемым скриптом с шапкой роли.
SCHEMA = Path(__file__).resolve().parents[1] / 'config/architecture_l2.schema.json'
# Защищённые секции модели: их изменение — уровень L3, а не L2.
PROTECTED_SECTIONS = ('resources', 'authority', 'policies', 'repositoryLayout',
                      'systemModel', 'changeScenarios')
# Поля привязки акта: они обязаны быть И объявлены, И обязательны в определении
# approval. Схема без них ничего не привязывает к PR — значит, это не грамматика
# акта, а пустая оболочка, и проверять по ней нечем.
ACT_BINDING_FIELDS = ('decision', 'repository', 'pr', 'head', 'baseCommit',
                       'beforeDigest', 'afterDigest', 'deltaSha256', 'snapshot')


def git_env():
    """Окружение Git без чужих переопределений репозитория (гигиена Н-85).

    Иначе GIT_DIR/GIT_WORK_TREE извне перенаправили бы чтение коммитов
    архитектуры на чужой репозиторий — а доверенный protected main здесь и
    есть носитель разрешения. Приём тот же, что в scripts/merge_architecture_pr.sh.
    """
    env = dict(os.environ)
    for name in ('GIT_DIR', 'GIT_WORK_TREE', 'GIT_INDEX_FILE', 'GIT_OBJECT_DIRECTORY',
                 'GIT_ALTERNATE_OBJECT_DIRECTORIES', 'GIT_COMMON_DIR', 'GIT_CEILING_DIRECTORIES',
                 'GIT_TEMPLATE_DIR'):
        env.pop(name, None)
    return env


def deny(reason):
    """Именованный отказ двери: причина в stdout, слияния нет."""
    print(reason)
    raise SystemExit(1)


def run(argv, project, accepted=(0,)):
    """Запуск инструмента в корне архитектуры.

    Недоступность инструмента (нет node/git, нет обращения) — инфраструктурный
    сбой (rc 2), а не предметный отказ: «нечем проверить» красным не зачёт.
    """
    try:
        p = subprocess.run(list(map(str, argv)), cwd=project, capture_output=True, env=git_env())
    except OSError as error:
        print('DOOR_INFRA_ERROR: L2 tool unavailable: ' + str(error), file=sys.stderr)
        raise SystemExit(2)
    if p.returncode not in accepted:
        print('DOOR_INFRA_ERROR: L2 tool unavailable: ' + ' '.join(map(str, argv)), file=sys.stderr)
        raise SystemExit(2)
    return p


def trusted_blob(project, ref, path):
    """Байты regular blob 100644 по указанному ref — и ничего кроме.

    Отсутствующий путь, каталог, симлинк или иной режим — актовой записи нет:
    L2_OWNER_APPROVAL_REQUIRED (не «нулевая запись» и не «иной отказ»).
    """
    entry = run(['git', 'ls-tree', ref, '--', path], project).stdout.split()
    if not entry or entry[0] != b'100644':
        deny('L2_OWNER_APPROVAL_REQUIRED')
    return run(['git', 'show', ref + ':' + path], project).stdout


def infra_error(reason):
    """Нечем проверить: DOOR_INFRA_ERROR в stderr, код 2, без traceback.

    Красным по инфраструктуре это не зачитывается: ни разрешения, ни поимки.
    """
    print('DOOR_INFRA_ERROR: ' + reason, file=sys.stderr)
    raise SystemExit(2)


def require_act_grammar(schema):
    """Минимальная грамматика акта: конверт и поля привязки.

    Это не второй экземпляр грамматики (её задаёт сама схема), а структурный
    минимум, по которому видно, что схема вообще описывает акт владельца:
    конверт format/approvals и привязка к PR в определении approval. Схема без
    этого — пустая оболочка, и «проверять» по ней нечего.
    """
    if not isinstance(schema, dict) or schema.get('type') != 'object':
        raise ValueError('нет конверта акта: ожидается объект с type=object')
    required = schema.get('required')
    if not isinstance(required, list) or not {'format', 'approvals'} <= set(required):
        raise ValueError('нет обязательных полей конверта акта: format, approvals')
    properties = schema.get('properties')
    if not isinstance(properties, dict) or not {'format', 'approvals'} <= set(properties):
        raise ValueError('нет свойств конверта акта: format, approvals')
    approvals = properties.get('approvals')
    if not isinstance(approvals, dict) or approvals.get('type') != 'array':
        raise ValueError('approvals не объявлен массивом')
    if approvals.get('items') != {'$ref': '#/$defs/approval'}:
        raise ValueError('approvals не ссылается на определение $defs/approval')
    defs = schema.get('$defs')
    approval = defs.get('approval') if isinstance(defs, dict) else None
    if not isinstance(approval, dict) or approval.get('type') != 'object':
        raise ValueError('нет определения approval как объекта')
    approval_required = approval.get('required')
    if not isinstance(approval_required, list) or not set(ACT_BINDING_FIELDS) <= set(approval_required):
        raise ValueError('в approval нет обязательных полей привязки')
    approval_properties = approval.get('properties')
    if not isinstance(approval_properties, dict) or not set(ACT_BINDING_FIELDS) <= set(approval_properties):
        raise ValueError('в approval нет полей привязки')


def load_schema():
    """Грамматика акта — из config/ корня установки, единственный источник.

    Схема — часть установки харнесса, а не данные владельца: недоступна или
    нечитаема она, то «нечем проверить» (rc 2 DOOR_INFRA_ERROR), а не отказ
    по акту. Именованный отказ по акту остаётся только там, где виноват акт.

    Но наличие файла схемы — ещё не грамматика акта. Принимается только схема,
    которая (1) валидна по метасхеме JSON Schema 2020-12, (2) имеет корень —
    объект, и (3) несёт минимальную грамматику акта. Повреждённая или
    бессодержательная схема — тот же rc 2: дверь, «проверившая» запись по
    грамматике, которой нет, ничего не проверила.
    """
    try:
        schema = json.loads(SCHEMA.read_text())
    except (OSError, ValueError) as error:
        infra_error('схема акта недоступна: ' + str(error))
    try:
        Draft202012Validator.check_schema(schema)
        require_act_grammar(schema)
    except (SchemaError, ValueError, TypeError) as error:
        infra_error('схема акта непригодна: ' + str(error))
    return schema


def main():
    project, number, sha, repository = sys.argv[1:]
    try:
        # Грамматика акта проверяется ПЕРВОЙ: повреждённая или бессодержательная
        # схема — «нечем проверить» (rc 2), и до этого ни допуска, ни предметного
        # отказа по акту не происходит.
        schema = load_schema()
        # Зафиксированный носитель акта: protected main архитектуры.
        protected = run(['git', 'rev-parse', PROTECTED], project).stdout.decode().strip()
        source = json.loads(trusted_blob(project, protected, SOURCE))
        if next(Draft202012Validator(schema).iter_errors(source), None):
            deny('L2_OWNER_APPROVAL_INVALID')
        matches = [r for r in source['approvals'] if r['repository'] == repository
                   and r['pr'] == int(number) and r['head'] == sha]
        if len(matches) != 1:
            deny('L2_OWNER_APPROVAL_BINDING_MISMATCH')
        record = matches[0]
        base = record['baseCommit']
        for ref in (sha, protected):
            if run(['git', 'merge-base', '--is-ancestor', base, ref], project, (0, 1)).returncode:
                deny('L2_OWNER_APPROVAL_BINDING_MISMATCH')
        delta = run(['git', 'diff', '--binary', '--full-index', '--no-ext-diff',
                     '--no-renames', base, sha, '--'], project).stdout
        if hashlib.sha256(delta).hexdigest() != record['deltaSha256']:
            deny('L2_OWNER_APPROVAL_BINDING_MISMATCH')
        # Доверенный baseline — из baseCommit; опубликованный владельцем снимок —
        # из protected main. Ни то, ни другое не берётся из рабочего дерева.
        before = trusted_blob(project, base, BASELINE)
        approved = trusted_blob(project, protected, record['snapshot'])
        with tempfile.TemporaryDirectory(prefix='l2-260-') as directory:
            tmp = Path(directory)
            before_path, approved_path = tmp / 'before.json', tmp / 'approved.json'
            before_path.write_bytes(before)
            approved_path.write_bytes(approved)
            cli = ['node', 'tooling/checks/cli.js']
            trust = tmp / 'trust.json'
            run(['node', 'tooling/checks/approval-channel.js', '--out', str(trust)], project)
            digest_code = "require('./tooling/checks/release.js').digest(JSON.parse(require('node:fs').readFileSync(process.argv[1], 'utf8')))"
            before_digest = run(['node', '-p', digest_code, str(before_path)], project).stdout.decode().strip()
            if before_digest != record['beforeDigest']:
                deny('L2_OWNER_APPROVAL_BINDING_MISMATCH')

            def check(baseline, digest, report):
                p = run(cli + ['check', '--base', str(baseline), '--base-digest', digest,
                               '--approval-trust', str(trust), '--report', str(report)], project, (0, 1, 2))
                return p.returncode, json.loads(p.stdout)

            rc, initial = check(before_path, before_digest, tmp / 'initial-report.json')
            findings = initial.get('findings', [])
            level = (initial.get('changeClassification') or {}).get('minimumLevel')
            if level == 'L3' or any(f.get('section') in PROTECTED_SECTIONS for f in findings):
                deny('L3_OWNER_APPROVAL_REQUIRED')
            if level != 'L2':
                deny('BASELINE_LEVEL_MISMATCH')
            # Первый rc1 законен только когда ошибки целиком принадлежат
            # baseline.findings полного отчёта: посторонняя ошибка — отказ.
            report = json.loads((tmp / 'initial-report.json').read_text())
            baseline_findings = report.get('baseline', {}).get('findings', [])
            if (rc != 1 or not baseline_findings
                    or [f for f in findings if f.get('severity') == 'error']
                    != [f for f in baseline_findings if f.get('severity') == 'error']):
                deny('BASELINE_NOT_PASS')
            snapshot = tmp / 'candidate.json'
            info = json.loads(run(cli + ['snapshot', '--out', str(snapshot)], project).stdout)
            if info.get('digest') != record['afterDigest']:
                deny('L2_OWNER_APPROVAL_BINDING_MISMATCH')
            # Финальный check идёт по ОПУБЛИКОВАННОМУ владельцем снимку:
            # baseline ниже — не сгенерированный кандидат.
            rc, final = check(approved_path, record['afterDigest'], tmp / 'final-report.json')
            if (rc != 0 or final.get('baselineStatus') != 'PASS'
                    or final.get('requiredModelGate') != 'PASS'
                    or final.get('incompatibleContracts')):
                deny('BASELINE_NOT_PASS')
        return 0
    except (ValueError, KeyError, TypeError, UnicodeError):
        deny('L2_OWNER_APPROVAL_INVALID')


if __name__ == '__main__':
    sys.exit(main())
