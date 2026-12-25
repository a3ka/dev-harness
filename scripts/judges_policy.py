#!/usr/bin/env python3
# НЕ БАРЬЕР: модуль данных и учёта (контракт 229, Г-1…Г-9), а не дверь: право
# владения, атомарность и проверки OBJECT остаются в scripts/zamok_predmeta.sh,
# среда судьи — в scripts/pre_judge.sh; приёмка предмета — батарея
# fixtures/workshop_project/judges_policy_229/red_judges_policy_229.sh, а не этот
# модуль; коды возврата перечислены в докстринге ниже.
"""Политика судей: данные и учёт (контракт 229, Г-1…Г-9).

Модуль НЕ дверь: право владения, атомарность и проверки OBJECT остаются в
scripts/zamok_predmeta.sh. Здесь только источник чисел (config/judges-policy.json)
и учёт: разбор эффективного judges.policy, счёт технических исходов и
содержательных вызовов, предупреждение Г-4 и подготовка среды судьи (Г-1).

Правила файла:
  * значения политики живут ТОЛЬКО в конфиге; потребители чисел не дублируют;
  * известный неверный value — fail-closed (POLICY_INVALID) ДО любой записи;
  * отсутствие эффективного ключа — не ошибка (прежний режим, печать «legacy»);
  * предупреждение Г-4 — НЕ отказ: rc 0, запись JUDGES_POLICY_WARNING в тот же
    журнал и самостоятельная диагностика; запрос арбитра — не accept и не
    модельный вызов.
  * технический отказ Г-3 (229 v3) перед отказом сверяется с адресным
    техническим допуском: подтверждённая SANKCIJA kind=tekhnicheskij-dopusk
    снимает только этот отказ; расход права — обычный START судьи адреса.

Коды возврата: 0 — успех (значение/счёт/среда готовы),
                1 — именованный отказ (JUDGE_SETUP_INPUT, JUDGE_OBJECT_MISMATCH,
                    JUDGE_BRANCH_MISMATCH, JUDGE_SCRATCH_OUTSIDE, JUDGE_PROFILE,
                    POLICY_INVALID),
                2 — NOT_IMPLEMENTED (нет jsonschema) либо БЛОК-СРЕДЫ (непустой
                    rc hooks.judgeSetup).
"""
import sys

# Байткод в scripts/__pycache__/ НЕ пишем: импорт соседнего модуля judges_repair
# иначе оставляет .pyc, а область-скан verify_antiplacebo (scripts/ на любой
# глубине) считает каждый такой файл неклассифицированным — он не объявляет
# роль шапкой. Флаг действует на весь процесс, поэтому любой путь запуска
# (zamok_predmeta.sh, freeze_contract.sh, pre_judge.sh, profile_resolver.sh,
# make_task.sh) не оставляет байткода рядом с модулями.
sys.dont_write_bytecode = True

import argparse
import json
import os
from pathlib import Path
import re
import subprocess

try:
    from judges_repair import classify
except ModuleNotFoundError as error:
    if error.name != 'judges_repair':
        raise
    # Установка без helper 246 (частичная копия scripts/): прежний режим —
    # исключение не выдаётся и не удостоверяется, дверь работает как до 246.
    def classify(repo, role, obj, subject=None, repo_id=None, freeze_contract=None):
        return 'ordinary'

INSTALL = Path(__file__).resolve().parents[1]
ROLES = ('critic', 'adversary', 'reviewer', 'arbiter')
JUDGE_ROLES = ('critic', 'adversary', 'reviewer')


class SetupError(ValueError):
    """Именованный отказ подготовки среды судьи (rc 1, не POLICY_INVALID)."""


def load_config():
    return json.loads((INSTALL / 'config/judges-policy.json').read_bytes())


def validate(value):
    """Политика из профиля → проверенный объект.

    Строка 'station' раскрывается в юнит 'station' конфигурации установки;
    полный объект проверяется той же схемой. Неизвестное имя/поле/тип —
    POLICY_INVALID (fail-closed), а не молчаливое умолчание.
    """
    if isinstance(value, str):
        if value != 'station':
            raise ValueError('judges.policy: unknown unit: ' + value)
        value = load_config()['station']
    from jsonschema import Draft202012Validator
    Draft202012Validator(load_config()['schema']).validate(value)
    return value


def policy(repo):
    """Эффективный judges.policy репозитория или None (прежний режим).

    Профиль читается существующим резолвером (не raw-чтением и не fallback на
    битый JSON). Отсутствие профиля или неудостоверенная запись профиля —
    эффективного ключа нет (прежний режим). Отказ резолвера с признаком
    POLICY_INVALID — известное неверное значение политики: fail-closed.
    Прочие отказы резолвера (нечитаемый профиль, отсутствующий слой проекта) —
    не ошибка политики: кап и пороги просто не действуют.
    """
    profile = repo / 'harness.project.json'
    if not profile.is_file():
        return None
    result = subprocess.run(['bash', str(INSTALL / 'scripts/profile_resolver.sh'),
                             '--repo', str(repo)], capture_output=True,
                            env={**os.environ, 'HARNESS_PROJECT_LAYER_ROOT':
                                 os.environ.get('HARNESS_PROJECT_LAYER_ROOT', str(repo))})
    if result.returncode:
        message = result.stderr.decode(errors='replace').strip()
        # Отказ резолвера про сам юнит judges.policy — известное неверное
        # значение политики: fail-closed. Прочие отказы резолвера (нечитаемый
        # профиль, отсутствующий слой проекта) — не ошибка политики: кап и
        # пороги просто не действуют.
        if 'judges.policy' in message:
            raise ValueError(message)
        return None
    merged = json.loads(result.stdout)
    value = merged.get('judges.policy', {}).get('value')
    return None if value is None else validate(value)


def rounds(ledger, repo_id, subject, role, obj):
    """Круги суда роли ROLE на предмете: START со своим состоянием.

    RELEASE (роли и OBJECT не несёт) закрывает ПОСЛЕДНИЙ открытый START своего
    holder в том же repoId/subjectId — соотнесение идёт ДО фильтра роли/OBJECT
    (иначе чужое освобождение закрыло бы чужой круг). Фильтр klass/роль/OBJECT
    — после соотнесения.
    """
    starts = []
    for row in (json.loads(line) for line in ledger.read_bytes().splitlines() if line):
        if row.get('repoId') != repo_id or row.get('subjectId') != subject:
            continue
        if row.get('t') == 'START':
            starts.append({**row, 'state': 'open'})
        elif row.get('t') == 'RELEASE':
            for start in reversed(starts):
                if start['holder'] == row.get('holder') and start['state'] == 'open':
                    start['state'] = row.get('prichina')
                    break
    return [s for s in starts if s.get('klass') == 'sudja' and
            s.get('rol') == role and (obj is None or s.get('object') == obj)]

def grant_record(pairs):
    """Строгий разбор JSON-объекта записи допуска: повтор ключа (в том
    числе равнозначный повтор t) — ошибка разбора, а не свёртывание
    последним значением; «ровно восемь структурных полей» тем самым
    проверяется по сырому тексту, без молчаливых дублей.
    """
    if len(pairs) != len(dict(pairs)):
        raise ValueError('duplicate grant key')
    return dict(pairs)

def technical_grant(args, states):
    """Адресный технический допуск (229 v3) после технического предела Г-3.

    Читается запись SANKCIJA kind=tekhnicheskij-dopusk в прежнем учёте на
    буквальном адресе (repoId/subjectId/rol/object): JSON-объект ровно с
    полями t, kind, repoId, subjectId, rol, object, ownerDecision,
    authorization. authorization — commit-id разрешения в репозитории
    адреса, предок доверенного refs/remotes/origin/main; предковость и
    сообщение читаются без локальных подмен объектов (--no-replace-objects,
    grafts отключены), поэтому refs/replace не меняет ни того, ни другого.
    Полное сообщение делится только по байту LF: самостоятельных строк с
    префиксом JUDGES_TECHNICAL_GRANT требуется РОВНО одна, и она побайтово
    равна канону json.dumps(sort_keys=True, separators=(',',':')) по всем
    полям, кроме authorization; вторая строка допуска, хвостовой CR,
    вложенная цитата, подстрока и неопубликованный коммит права не дают,
    автор коммита слово владельца не удостоверяет. Строка записи из учёта
    разбирается строго (grant_record): повтор ключа JSON — не допуск.
    Право снимает
    только этот технический отказ и только пока на данном OBJECT нет
    содержательного RELEASE verdikt_zakommiten; расход — первый последующий
    START судьи данного адреса (независимо от holder/исхода/повторной
    записи); израсходованное право возвращает только допуск с НОВЫМ
    коммитом-разрешением, повтор строки того же коммита права не даёт
    (R-1411); сама проверка право не расходует, содержательный круг/D11/
    ARBITRATION_REQUIRED этим правом не разрешаются. Мьютекс от accounting
    до START держит дверь; новых журналов и писателя START нет.
    """
    if any(s['state'] == 'verdikt_zakommiten' for s in states):
        return False
    address = {'repoId': args.repo_id, 'subjectId': args.subject,
               'rol': args.role, 'object': args.object}
    granted = False
    spent = set()
    current = None
    for line in Path(args.ledger).read_bytes().split(b'\n'):
        if not line:
            continue
        try:
            row = json.loads(line, object_pairs_hook=grant_record)
        except ValueError:
            continue
        if not all(row.get(key) == value for key, value in address.items()):
            continue
        if granted and row.get('t') == 'START' and row.get('klass') == 'sudja':
            spent.add(current)
            granted = False
            continue
        if row.get('t') != 'SANKCIJA' or row.get('kind') != 'tekhnicheskij-dopusk':
            continue
        if granted:
            continue
        authorization = row.get('authorization')
        decision = row.get('ownerDecision')
        if not isinstance(authorization, str) or not re.fullmatch('[0-9a-f]{40}', authorization):
            continue
        if authorization in spent:
            continue
        if not isinstance(decision, str) or not re.fullmatch('R-[0-9]+/V-[0-9]+', decision):
            continue
        expected = dict({key: row.get(key) for key in address},
                        t='SANKCIJA', kind=row.get('kind'),
                        ownerDecision=decision, authorization=authorization)
        if row != expected:
            continue
        git = ['git', '--no-replace-objects', '-C', args.repo]
        git_env = {**os.environ, 'GIT_GRAFT_FILE': os.devnull}
        ancestor = subprocess.run(git + ['merge-base', '--is-ancestor', authorization,
                                         'refs/remotes/origin/main'], capture_output=True,
                                  env=git_env)
        if ancestor.returncode:
            continue
        message = subprocess.run(git + ['show', '-s', '--format=%B', authorization],
                                 capture_output=True, check=True, env=git_env).stdout
        payload = {key: value for key, value in expected.items() if key != 'authorization'}
        canonical = 'JUDGES_TECHNICAL_GRANT ' + json.dumps(payload, sort_keys=True, separators=(',', ':'))
        grant_lines = [line for line in message.split(b'\n')
                       if line.startswith(b'JUDGES_TECHNICAL_GRANT ')]
        if grant_lines == [canonical.encode()]:
            granted = True
            current = authorization
    return granted


def spent_by_repair(args, state):
    """Удостоверенный повтор исправления доказанного дефекта (246) в истории.

    Неудостоверенная строка допуска исключения не даёт: такой круг остаётся
    обычным и расходует бюджет (fail-closed, без второго журнала).
    """
    try:
        return classify(args.repo, args.role, state.get('object'), args.subject,
                        args.repo_id) == 'repair'
    except (ValueError, KeyError, OSError, subprocess.SubprocessError):
        return False


def accounting(args):
    """Учётная точка: технические исходы (Г-3) и содержательный предел (Г-4).

    Печать на stdout — статус для двери:
      legacy               — эффективного judges.policy нет (прежний режим);
      ARBITRATION_REQUIRED / BUDGET_EXHAUSTED — технический предел исчерпан
        и адресный технический допуск (229 v3) не подтверждён;
      WARNING <диагностика> — содержательный предел превышен (предупреждение);
      repair               — удостоверенный повтор исправления доказанного дефекта
        (246): содержательный предел не применяется и не расходуется;
      JUDGES_REPAIR_INVALID <причина> — явная неконформная строка допуска 246:
        единственный статус без записи в учёт (дверь отказывает до START);
      retry                — пределы не тронуты.
    """
    # 246: классификация повтора исправления доказанного дефекта идёт ДО
    # политики; неконформная строка допуска — отказ без записи в журнал.
    try:
        repair_kind = classify(args.repo, args.role, args.object, args.subject, args.repo_id)
    except ValueError as error:
        print('JUDGES_REPAIR_INVALID ' + str(error))
        return 0
    value = policy(Path(args.repo))
    if value is None:
        print('legacy')
        return 0
    states = rounds(Path(args.ledger), args.repo_id, args.subject, args.role, args.object)
    interruptions = sum(s['state'] == 'obryv_bez_verdikta' for s in states)
    environment = sum(s['state'] == 'blok_sredy' for s in states)
    # Два повтора означают исходный запуск + два последующих; после третьего
    # такого исхода новый запуск просит арбитра. Независимые причины не
    # стирают счётчик друг друга.
    if args.phase == 'spawn' and (interruptions > value['interruptionRetries']
                                  or environment > value['environmentRetries']):
        # 229 v3: перед отказом — адресный технический допуск; подтверждённое
        # право снимает только этот отказ (далее обычный путь, включая
        # предупреждающий Г-4), неподтверждённое — прежний отказ без START.
        if not technical_grant(args, states):
            print('ARBITRATION_REQUIRED' if value['onExhaustion'] == 'arbiter'
                  else 'BUDGET_EXHAUSTED')
            return 0
    # Содержательный предел — по repoId/subjectId/роли, НЕ по сессии и НЕ по
    # OBJECT: смена OBJECT не обнуляет счёт. Открытый содержательный START на
    # точке заморозки (freeze) входит в факт. Завершённый удостоверенный повтор
    # исправления доказанного дефекта (246) в факт НЕ входит: история остаётся
    # в журнале, бюджет нового поиска он не расходует.
    phase = rounds(Path(args.ledger), args.repo_id, args.subject, args.role, None)

    def fact(rows):
        counted = sum(s['state'] == 'verdikt_zakommiten' for s in rows)
        if args.phase == 'freeze':
            counted += sum(s['state'] == 'open' for s in rows)
        return counted

    limit = value.get(args.role + 'Calls')
    over = limit is not None and repair_kind != 'repair'
    substantive = fact(phase)
    # Фильтр 246 только УМЕНЬШАЕТ факт, поэтому ниже предела он результата не
    # меняет: удостоверение истории запрашивается лишь при превышении.
    if over and substantive + (args.phase == 'spawn') > limit:
        phase = [s for s in phase if not spent_by_repair(args, s)]
        substantive = fact(phase)
    if over and substantive + (args.phase == 'spawn') > limit:
        action = 'ARBITRATION_REQUIRED'
        record = {'t': 'JUDGES_POLICY_WARNING', 'repoId': args.repo_id,
                  'subjectId': args.subject, 'rol': args.role, 'object': args.object,
                  'limit': limit, 'fact': substantive, 'phase': args.phase, 'action': action}
        with Path(args.ledger).open('a') as stream:
            stream.write(json.dumps(record, ensure_ascii=False, sort_keys=True) + '\n')
        message = (f'{action} repo={args.repo_id} subject={args.subject} role={args.role} '
                   f'object={args.object} limit={limit} fact={substantive} phase={args.phase}')
        print('ПРЕДУПРЕЖДЕНИЕ: ' + message, file=sys.stderr)
        print('WARNING ' + message)
    else:
        print('repair' if repair_kind == 'repair' else 'retry')
    return 0


def setup(args):
    """Г-1: среда судьи в ЕГО собственной копии.

    HEAD=OBJECT, ветка ровно wip/NNN/роль, JUDGE_SCRATCH=копия/tmp/j (короткий
    путь, ссылка наружу запрещена), hooks.judgeSetup исполняется argv-массивом
    с JUDGE_SCRATCH/HARNESS_HEAD/HARNESS_CONTRACT/HARNESS_STAGE=judgeSetup.
    Ненулевой hook — среда (rc 2, БЛОК-СРЕДЫ с командой/rc), не частичный
    готовый блок. Отсутствие эффективного judges.policy — не ошибка: пределы
    политики в силу не входят, среда готовится прежним порядком.
    """
    repo = Path(args.repo).resolve(strict=True)
    if not re.fullmatch(r'[0-9]{3}', args.subject) or not re.fullmatch(r'[0-9a-f]{40}', args.object):
        raise SetupError('JUDGE_SETUP_INPUT: предмет — три ASCII-цифры, OBJECT — 40 hex в нижнем регистре')
    if args.role not in ROLES:
        raise SetupError('JUDGE_SETUP_INPUT: роль вне алфавита (critic|adversary|reviewer|arbiter)')
    def git(*argv):
        return subprocess.run(['git', '-C', str(repo), *argv], check=True,
                              capture_output=True).stdout.decode().strip()
    if git('rev-parse', 'HEAD') != args.object:
        raise SetupError('JUDGE_OBJECT_MISMATCH: HEAD копии ≠ заданный OBJECT')
    try:
        branch = git('symbolic-ref', '--short', 'HEAD')
    except subprocess.CalledProcessError as error:
        raise SetupError('JUDGE_BRANCH_MISMATCH: ветка не отделена (detached HEAD)') from error
    if branch != f'wip/{args.subject}/{args.role}':
        raise SetupError(f'JUDGE_BRANCH_MISMATCH: ветка {branch} ≠ wip/{args.subject}/{args.role}')
    scratch = repo / 'tmp/j'
    if not scratch.resolve().is_relative_to(repo):
        raise SetupError('JUDGE_SCRATCH_OUTSIDE: JUDGE_SCRATCH обязан лежать внутри копии')
    scratch.mkdir(parents=True, exist_ok=True)
    merged_run = subprocess.run(['bash', str(INSTALL / 'scripts/profile_resolver.sh'),
                                '--repo', str(repo)], capture_output=True,
                               env={**os.environ, 'HARNESS_PROJECT_LAYER_ROOT': str(repo)})
    if merged_run.returncode:
        raise SetupError('JUDGE_PROFILE: профиль копии не прочитан — '
                         + merged_run.stderr.decode(errors='replace').strip())
    merged = json.loads(merged_run.stdout)
    hook = merged.get('hooks.judgeSetup', {}).get('value', [])
    env = {**os.environ, 'JUDGE_SCRATCH': str(scratch), 'HARNESS_HEAD': args.object,
           'HARNESS_CONTRACT': args.subject, 'HARNESS_STAGE': 'judgeSetup'}
    if hook:
        try:
            done = subprocess.run(hook, cwd=repo, env=env, capture_output=True)
        except OSError as error:
            hook_rc = 127 if isinstance(error, FileNotFoundError) else 126
            print(f'БЛОК-СРЕДЫ: hooks.judgeSetup rc={hook_rc}', file=sys.stderr)
            print(f'HOOK_COMMAND={json.dumps(hook)}: {error}', file=sys.stderr)
            return 2
        if done.returncode:
            sys.stderr.buffer.write(done.stderr)
            print(f'БЛОК-СРЕДЫ: hooks.judgeSetup rc={done.returncode}', file=sys.stderr)
            return 2
    print(f'OBJECT={args.object}\nJUDGE_SCRATCH={scratch}\nJUDGE_BRANCH=wip/{args.subject}/{args.role}')
    return 0


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('mode', choices=('validate', 'resolve', 'accounting', 'setup'))
    parser.add_argument('--repo')
    parser.add_argument('--ledger')
    parser.add_argument('--repo-id')
    parser.add_argument('--subject')
    parser.add_argument('--role')
    parser.add_argument('--object')
    parser.add_argument('--phase', choices=('spawn', 'freeze'), default='spawn')
    args = parser.parse_args()
    try:
        if args.mode == 'validate':
            print(json.dumps(validate(json.load(sys.stdin)), ensure_ascii=False))
        elif args.mode == 'resolve':
            print(json.dumps(policy(Path(args.repo)), ensure_ascii=False))
        elif args.mode == 'accounting':
            return accounting(args)
        else:
            return setup(args)
        return 0
    except SetupError as error:
        print('ОТКАЗ: ' + str(error), file=sys.stderr)
        return 1
    except (ValueError, OSError, subprocess.SubprocessError) as error:
        print('POLICY_INVALID: ' + str(error), file=sys.stderr)
        return 1
    except ImportError as error:
        print('NOT_IMPLEMENTED: ' + str(error), file=sys.stderr)
        return 2
    except Exception as error:
        # jsonschema.ValidationError намеренно не дублируется своим парсером.
        if error.__class__.__module__.startswith('jsonschema'):
            print('POLICY_INVALID: ' + str(error), file=sys.stderr)
            return 1
        raise


if __name__ == '__main__':
    raise SystemExit(main())
