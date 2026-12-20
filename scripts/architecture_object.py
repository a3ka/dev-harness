#!/usr/bin/env python3
# НЕ БАРЬЕР: адаптер внешнего архитектурного объекта (контракт 260), а не дверь:
# решения принимают штатные формы scripts/pre_judge.sh (setup 229, verdict) и
# настоящие models_actual/check_sud_model; приёмка предмета — батарея
# fixtures/workshop_project/architecture_door_260/red_architecture_260.sh,
# а не этот модуль; коды возврата перечислены в докстринге ниже.
"""Внешний архитектурный объект: преддверие и материализация (контракт 260).

ВХОД (вызывает scripts/pre_judge.sh в новых формах):
    bash scripts/pre_judge.sh architecture-prepare --repo H --project P \
         --repository OWNER/REPO --pr N --head SHA40
    bash scripts/pre_judge.sh architecture-verdict --repo H --project P \
         --repository OWNER/REPO --pr N --head SHA40 \
         --file H/verdicts/critic/architecture-N-SHA40.md --critic-session ID

H — собственная копия судьи/установка харнесса; P — собственная копия ВНЕШНЕГО
объекта (архитектурного PR) на wip/NNN/critic с эффективным профилем setup.
NNN берётся из единственного COMPLIOR-NNN заголовка PR, а не из номера PR.

ЧТО ДЕЛАЕТ
  * architecture-prepare: сверяет живой PR (headRefOid) и HEAD копии P с
    предъявленным head, зовёт ШТАТНЫЙ setup 229 в копии судьи и печатает
    координаты внешнего объекта: REPOSITORY=, PR=, OBJECT=, JUDGE_SCRATCH=,
    JUDGE_BRANCH=.
  * architecture-verdict: сверяет привязку вердикта (OBJECT/REPOSITORY/PR),
    зовёт ШТАТНЫЙ verdict в копии харнесса, затем настоящие models_actual
    --bind и check_sud_model — то же, что во внутренней двери.

КОДЫ: 0 — готово; 1 — именованный отказ (причина в stdout); 2 — нечем
проверить (DOOR_INFRA_ERROR в stderr), не разрешение.
"""
import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile


def git_env():
    """Окружение Git без чужих переопределений репозитория (гигиена Н-85)."""
    env = dict(os.environ)
    for name in ('GIT_DIR', 'GIT_WORK_TREE', 'GIT_INDEX_FILE', 'GIT_OBJECT_DIRECTORY',
                 'GIT_ALTERNATE_OBJECT_DIRECTORIES', 'GIT_COMMON_DIR', 'GIT_CEILING_DIRECTORIES',
                 'GIT_TEMPLATE_DIR'):
        env.pop(name, None)
    return env


def deny(code):
    """Именованный отказ внешней формы: причина в stdout."""
    print(code)
    raise SystemExit(1)


def call(argv, cwd, accepted=(0,)):
    """Запуск инструмента; неожиданный код — инфраструктурный сбой (rc 2)."""
    try:
        p = subprocess.run(list(map(str, argv)), cwd=cwd, text=True, capture_output=True, env=git_env())
    except OSError as error:
        print('DOOR_INFRA_ERROR: external object tool: ' + str(error), file=sys.stderr)
        raise SystemExit(2)
    if p.returncode not in accepted:
        print('DOOR_INFRA_ERROR: external object tool: ' + ' '.join(map(str, argv)), file=sys.stderr)
        raise SystemExit(2)
    return p


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('mode', choices=['architecture-prepare', 'architecture-verdict'])
    ap.add_argument('--repo', required=True, type=Path)
    ap.add_argument('--project', required=True, type=Path)
    ap.add_argument('--repository', required=True)
    ap.add_argument('--pr', required=True)
    ap.add_argument('--head', required=True)
    ap.add_argument('--file', type=Path)
    ap.add_argument('--critic-session')
    a = ap.parse_args()
    # Грамматика внешней формы — закрытый алфавит: репозиторий, номер PR и head.
    if (not re.fullmatch(r'[A-Za-z0-9._-]+/[A-Za-z0-9._-]+', a.repository)
            or not re.fullmatch(r'[1-9][0-9]*', a.pr) or not re.fullmatch(r'[0-9a-f]{40}', a.head)):
        deny('EXTERNAL_OBJECT_ARGUMENT_INVALID')
    answer = call(['gh', 'pr', 'view', a.pr, '-R', a.repository,
                   '--json', 'title,headRefOid'], a.project).stdout
    try:
        pr = json.loads(answer)
    except ValueError:
        # Ответ инструмента не разобран — «нечем проверить» (rc 2), а не
        # предметный отказ: предметного решения здесь ещё нет.
        print('DOOR_INFRA_ERROR: external object tool: ответ gh не разобран как JSON',
              file=sys.stderr)
        raise SystemExit(2)
    if pr.get('headRefOid') != a.head:
        deny('EXTERNAL_OBJECT_MISMATCH')
    work = re.findall(r'\bCOMPLIOR-([0-9]{3})\b', pr.get('title', ''))
    if len(work) != 1:
        deny('NO_COMPLIOR_ID')
    actual = call(['git', 'rev-parse', 'HEAD'], a.project).stdout.strip()
    if actual != a.head:
        deny('EXTERNAL_OBJECT_MISMATCH')
    scripts = Path(__file__).resolve().parent
    if a.mode == 'architecture-prepare':
        # setup — штатный вход 229 против СОБСТВЕННОЙ копии судьи:
        # HEAD=OBJECT, ветка wip/NNN/роль, JUDGE_SCRATCH=<копия>/tmp/j.
        ready = call(['bash', scripts / 'pre_judge.sh', 'setup', '--repo', a.project,
                      '--object', a.head, '--subject', work[0], '--role', 'critic'], a.repo, (0, 1, 2))
        if ready.returncode:
            print(ready.stdout, end='')
            print(ready.stderr, end='', file=sys.stderr)
            return ready.returncode
        print('REPOSITORY=' + a.repository)
        print('PR=' + a.pr)
        print(ready.stdout, end='')
        return 0
    if not a.file or not a.critic_session:
        deny('EXTERNAL_OBJECT_ARGUMENT_INVALID')
    try:
        lines = a.file.read_text().split('\n')
    except OSError:
        # Носитель вердикта не читается — привязать его нечем: тот же отказ
        # привязки, а не трассировка стека.
        deny('VERDICT_BINDING_MISMATCH')
    if (len(lines) < 7 or lines[1:4] != ['OBJECT=' + a.head,
            'REPOSITORY=' + a.repository, 'PR=' + a.pr]):
        deny('VERDICT_BINDING_MISMATCH')
    branch = call(['bash', scripts / 'pre_judge.sh', 'verdict', '--repo', a.repo,
                   '--file', a.file], a.repo, (0, 1, 2))
    if branch.returncode:
        print(branch.stdout, end='')
        print(branch.stderr, end='', file=sys.stderr)
        return branch.returncode
    # Настоящая трасса судьи: models_actual --bind и штатный check_sud_model.
    # Второго формата трассы и второго резолвера моделей здесь нет.
    rows = call(['bash', scripts / 'models_actual.sh', '--tsv', '--bind',
                 '--session', a.critic_session], a.repo).stdout
    with tempfile.TemporaryDirectory(prefix='external-260-') as directory:
        trace = Path(directory) / 'trace.tsv'
        trace.write_text(rows)
        gate = call(['bash', scripts / 'check_sud_model.sh', '--verdict', 'critic', '--trace', trace,
                     '--object', a.head, '--session', a.critic_session, '--root', a.repo], a.repo, (0, 1, 2))
    if gate.returncode:
        deny('CRITIC_TRACE_REJECTED')
    print('EXTERNAL_VERDICT_READY')
    return 0


if __name__ == '__main__':
    sys.exit(main())
