#!/usr/bin/env bash
# НЕ БАРЬЕР: субъект (SUBJECT) батареи fixtures/workshop_project/architecture_steward_186/red_architecture_186.sh;
# её приёмка — красная проба на сам scripts/merge_architecture_pr.sh (клетки door *, режимы --repo/--stabs), не сам скрипт;
# контракт 186 §Проводка: guard=scripts/merge_architecture_pr.sh (проводка 038 видит подключение по реестру ci-steps).
#
# ДВЕРЬ СЛИЯНИЯ L1 в CompliorOS-architecture (контракт 186 §Предмет 4; контракт 252 — шаги 2–3).
# Запускает ТОЛЬКО станционный оркестратор (мейнтейнер L1 — не автор PR).
#
#   bash scripts/merge_architecture_pr.sh <корень-CompliorOS-architecture> <номер-PR> \
#     --evidence-ref <sha40> --verdict verdicts/critic/architecture-<PR>-<head>.md \
#     --author-session <id> --critic-session <id> --merger-session <id> [--level L2]
#
# Явный вход `--level L2` (контракт 260) — ЕДИНСТВЕННАЯ дополнительная
# конечная пара: она выбирает проверяемый путь (решение по акту владельца),
# НЕ объявляет измеренный уровень и НЕ является разрешением. Другие значения,
# повтор пары и перестановка — EVIDENCE_ARGUMENT_INVALID (rc 1) ДО сети.
# Без флага прежние отказы L2/L3 сохраняются: скрытого запасного пути нет.
#
# Порядок (каждый шаг — именованный отказ БЕЗ слияния):
#   0. грамматика вызова (номер PR, флаги по одному и в указанном порядке,
#      sha40, канонический путь вердикта, session-id) проверяется ДО любого
#      обращения к GitHub: неконформный аргумент — EVIDENCE_ARGUMENT_INVALID
#      (rc 1) независимо от живости gh и сети; отсутствие инструмента —
#      инфраструктурный сбой (rc 2), а не предметный отказ;
#   1. заголовок PR несёт РОВНО ОДИН COMPLIOR-<NNN>: грамматика регистрозависима,
#      `complior-186` и `COMPLIOR-186a` идентификатором работы не являются;
#   2. ТРИ РАЗНЫХ АКТОРА по реальной трассе: session-id автора ветки, session-id
#      критика и session-id сливающего оркестратора попарно различны. Акторы —
#      рабочие сессии станции (`models_actual.sh --tsv --bind --session`), а НЕ
#      логины GitHub: станция может иметь ОДИН аккаунт, и тогда «разные
#      GitHub-identity» недостижимо. Роль автора — architect либо
#      architecture-steward; роль критика — critic; роль сливающего —
#      orchestrator. Одинаковая модель у разных акторов разрешена (контракт
#      166); самосуд и авторское слияние — нет;
#   3. accept критика — ЗАКОММИЧЕН в харнессе на ТОЧНОМ head SHA PR: blob
#      `verdicts/critic/architecture-<PR>-<head>.md` читается из полного
#      `--evidence-ref`, который обязан быть предком И HEAD харнесса самой
#      двери, И его `refs/remotes/origin/main`. GitHub-review, файл рабочего
#      дерева и коммит в самом архитектурном PR источниками допуска НЕ являются.
#      Шапка вердикта каноническая: `accept`, `OBJECT=<head>`, `REPOSITORY=…`,
#      `PR=…`, `AUTHOR_SESSION=…`, строка `СУД: …` с закрытым набором полей.
#      Блоб вердикта каноничен: UTF-8 без NUL и без BOM; неканоничные байты —
#      CRITIC_VERDICT_INVALID (rc 1), а не traceback. Зарезервированная строка
#      `СУД:` в пояснении не повторяется — форма записи после двоеточия
#      (пробел или нет) на это правило не влияет.
#      Ожидаемая модель — НАЗНАЧЕНИЕ роли critic в реестре харнесса двери
#      (config/agent_models.json: roles.critic → тир → alias @семейство →
#      models), а не семейство GLM и не env-override; сравнение с ПОЛНОЙ
#      строкой назначенной модели — ЛИТЕРАЛЬНОЕ (байтовое): без strip/casefold/
#      NFKC, без bare-эквивалентности, без сравнения по семейству и без
#      fallback. Цепочка назначения завершается ТОЛЬКО полной строкой модели:
#      алиас-цикл и алиас-в-алиас — неразрешённое назначение. Неразрешённое
#      назначение → CRITIC_MODEL_UNRESOLVED (rc 1), слияния нет. Трасса критика
#      сверяется НАСТОЯЩИМ `check_sud_model.sh` (роль/сессия/объект/модель);
#   4. check-runs на head: ВСЕ страницы (`gh api --paginate`), все runs
#      completed+success, есть run `architecture`, и его app.slug=github-actions;
#   5. локальный checkout — ТО дерево, которое принято: `git rev-parse HEAD` обязан
#      совпасть с head SHA PR (иначе CHECKOUT_NOT_AT_PR_HEAD), а `git status --porcelain`
#      обязан быть пуст (иначе CHECKOUT_DIRTY). Сравнивается РАЗРЕШЁННЫЙ sha, а не
#      имя ветки: detached на head-коммите и иная ветка на том же sha — законны.
#      Проверка идёт ДО `npm run check`: иначе check классифицирует ЧУЖОЕ дерево
#      (main, подменённый baseline в рабочем дереве), а слит будет PR head.
#      Недоступность Git-метаданных (нет .git, мелкий клон) — rc 2 (нечем судить),
#      не слияние;
#   6. `npm run check -- --base governance/baseline/approved.json --report` в корне
#      проекта: baseline PASS (L1 выводится механически), защищённые секции не задеты.
#      Расхождение вне защищённых секций — L2: без записи владельца дверь отказывает
#      L2_OWNER_APPROVAL_REQUIRED; расхождение в защищённой секции — L3:
#      L3_OWNER_APPROVAL_REQUIRED. L3 эта дверь не сливает НИКОГДА: решение и
#      снимок публикует владелец, слияние ведёт его отдельный маршрут.
#      На ЯВНОМ входе `--level L2` решение по L2 принимает не эта проверка, а
#      scripts/architecture_l2.py: акт владельца на защищённом main архитектуры
#      (governance/decisions/architecture-merges.json по схеме
#      scripts/architecture_l2.schema.json) и опубликованный им owner-snapshot.
#      Без флага прежние L2/L3-отказы сохраняются;
#   7. `gh pr merge <номер> -R a3ka/CompliorOS-architecture --merge --match-head-commit <head>`
#      — ровно один вызов, и только после всех предыдущих проверок.
#
# Правила слияния самого репозитория (базовая ветка, режим коммита, «designated
# human maintainer») сверяются по его MIGRATION.md, а не угадываются здесь: дверь
# проверяет РЕШЕНИЕ о слиянии (accept на head, CI, baseline, авторство), а не
# настройки репозитория.
#
# Возвращает: 0 — PR слит; 1 — именованный отказ (причина в stdout, слияния нет);
#             2 — нечем проверить (сетевой/инфраструктурный сбой; красным не зачёт).
set -uo pipefail

usage() {
  printf 'использование: merge_architecture_pr.sh <корень-CompliorOS-architecture> <номер-PR> --evidence-ref <sha40> --verdict <путь> --author-session <id> --critic-session <id> --merger-session <id>\n' >&2
  exit 2
}

# Нулевой вызов — судить нечего (usage, rc 2). Любой другой неполный, лишний или
# переставленный набор аргументов — именованный отказ EVIDENCE_ARGUMENT_INVALID
# (rc 1, слияния нет): старый двухаргументный API удалён. 14 аргументов —
# канонический вызов плюс ЕДИНСТВЕННАЯ дополнительная конечная пара `--level L2`;
# сама пара разбирается и проверяется ниже, до сети.
[ "$#" -eq 0 ] && usage
[ "$#" -eq 12 ] || [ "$#" -eq 14 ] || { printf '%s\n' EVIDENCE_ARGUMENT_INVALID; exit 1; }
PROJECT="$1"
PR_NUMBER="$2"
# PR — положительное десятичное число (контракт 252 §Интерфейс и грамматика).
# Сверка идёт ДО обращения к GitHub: неконформный аргумент — именованный отказ
# rc 1, а не инфраструктурный сбой чужого инструмента.
[[ "$PR_NUMBER" =~ ^[1-9][0-9]*$ ]] || { printf '%s\n' EVIDENCE_ARGUMENT_INVALID; exit 1; }
ARCH_REPO="${ARCH_REPO:-a3ka/CompliorOS-architecture}"
# Реестр назначений — соседний с scripts/ каталог дерева харнесса САМОЙ двери;
# путь разрешается ОТ РЕАЛЬНОГО файла скрипта: симлинки раскрываются
# (readlink -f), поэтому запуск по симлинку из чужого дерева НЕ подменяет
# реестр каталогом ссылки (вердикт Adv186Impl Н-2). Ни cwd, ни каталог
# ссылки реестром не становятся.
SCRIPT_PATH="$(readlink -f -- "${BASH_SOURCE[0]}")" || {
  printf 'DOOR_INFRA_ERROR: путь файла скрипта не разрешён\n' >&2
  exit 2
}
SCRIPT_ROOT="$(cd -- "$(dirname -- "$SCRIPT_PATH")" && pwd -P)"
REGISTRY="$SCRIPT_ROOT/../config/agent_models.json"

exec python3 - "$PROJECT" "$PR_NUMBER" "$ARCH_REPO" "$REGISTRY" "${@:3}" <<'PY'
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

project, number, repo, registry_path = sys.argv[1:5]
options = sys.argv[5:]
# Явный вход уровня (контракт 260): единственная дополнительная КОНЕЧНАЯ пара
# `--level L2`. Она выбирает проверяемый путь, а не объявляет измеренный
# уровень и не является разрешением. Иное значение, повтор пары и перестановка
# остаются прежним именованным отказом: разбор ниже отвергнет такой набор
# ДО любого обращения к GitHub.
level = 'L1'
if options[-2:] == ['--level', 'L2']:
    level = 'L2'
    options = options[:-2]

work_item_re = re.compile(r'\bCOMPLIOR-[0-9]+\b')
sha_re = re.compile(r'[0-9a-f]{40}\Z')
protected_sections = ('resources', 'authority', 'policies', 'repositoryLayout',
                      'systemModel', 'changeScenarios')


def refuse(reason):
    """Именованный отказ: слияния нет."""
    print(reason)
    raise SystemExit(1)


def broken(message):
    """Инфраструктурный сбой: красным не зачитывается (rc 2)."""
    print('DOOR_INFRA_ERROR: ' + message, file=sys.stderr)
    raise SystemExit(2)


def git_env():
    """Окружение для вызовов git.

    Переопределения пути репозитория извне (GIT_DIR/GIT_WORK_TREE/…) снимаются:
    иначе чужое окружение перенаправило бы чтение коммитов харнесса на чужой
    репозиторий — а доверенный origin/main здесь и есть разрешение допуска.
    Тот же приём, что в scripts/check_sud_model.sh.
    """
    env = dict(os.environ)
    for name in ('GIT_DIR', 'GIT_WORK_TREE', 'GIT_INDEX_FILE', 'GIT_OBJECT_DIRECTORY',
                 'GIT_ALTERNATE_OBJECT_DIRECTORIES', 'GIT_COMMON_DIR', 'GIT_CEILING_DIRECTORIES',
                 'GIT_TEMPLATE_DIR'):
        env.pop(name, None)
    return env


def call(argv, cwd):
    try:
        result = subprocess.run(argv, cwd=cwd, text=True, capture_output=True)
    except OSError:
        # Отсутствующий или неисполняемый инструмент — ИНФРАСТРУКТУРНЫЙ сбой
        # (rc 2, «нечем проверить»), а не предметный отказ двери: красным по
        # нему не зачитывается (вердикт Adv252Impl, БЛОК 3).
        broken('executable unavailable: ' + argv[0])
    except UnicodeDecodeError:
        broken('вывод не разобран как UTF-8: ' + ' '.join(argv))
    if result.returncode != 0:
        broken(' '.join(argv) + ': ' + (result.stderr.strip() or result.stdout.strip()))
    return result.stdout


def gh_json(args):
    raw = call(['gh'] + args, project)
    try:
        return json.loads(raw)
    except ValueError:
        broken('gh ' + ' '.join(args) + ': вывод не разобран как JSON')


def gh_pages(args):
    """Страницы ответа `gh api --paginate`: поток JSON-документов одного вывода.

    GitHub отдаёт check-runs постранично, каждая страница — свой JSON-документ,
    поэтому вывод разбирается потоком документов, а не одним json.loads: иначе
    вторая страница (с красным run) осталась бы невидимой.
    """
    raw = call(['gh'] + args, project)
    decoder = json.JSONDecoder()
    pages = []
    index = 0
    while index < len(raw):
        while index < len(raw) and raw[index].isspace():
            index += 1
        if index >= len(raw):
            break
        try:
            page, index = decoder.raw_decode(raw, index)
        except ValueError:
            broken('gh ' + ' '.join(args) + ': вывод не разобран как JSON')
        pages.append(page)
    return pages


def app_slug(run):
    app = run.get('app')
    return app.get('slug') if isinstance(app, dict) else None


def assigned_critic_model():
    """Модель назначения роли critic из реестра харнесса двери (контракт 186 v+1).

    Цепочка: roles["critic"] → имя тира → tiers[тир].model (алиас @семейство) →
    models[семейство] → полная строка модели. Любой неразрешённый шаг — None:
    неразрешённое назначение, а не тихий fallback.
    """
    try:
        with open(registry_path, encoding='utf-8') as handle:
            registry = json.load(handle)
    except (OSError, ValueError):
        return None
    if not isinstance(registry, dict):
        return None
    roles = registry.get('roles')
    tiers = registry.get('tiers')
    name = roles.get('critic') if isinstance(roles, dict) else None
    tier = tiers.get(name) if isinstance(tiers, dict) and isinstance(name, str) else None
    alias = tier.get('model') if isinstance(tier, dict) else None
    models = registry.get('models')
    model = (models.get(alias[1:])
             if isinstance(models, dict) and isinstance(alias, str) and alias.startswith('@')
             else None)
    # Пустая строка модели — неразрешённое назначение; непустая сохраняется
    # БАЙТ В БАЙТ (сравнение ниже — без нормализации).
    if not isinstance(model, str) or not model.strip():
        return None
    # Н-3 (вердикт Adv186Impl): цепочка назначения завершается ТОЛЬКО полной
    # строкой модели. Алиас-цикл (`models.glm='@glm'`) и алиас-в-алиас
    # (`models.glm='@gpt-sol'`) — неразрешимое назначение, а не модель:
    # CRITIC_MODEL_UNRESOLVED rc 1, слияния нет. Алиасность ЧУЖОЙ семьи
    # назначение critic не ломает.
    if model.strip().startswith('@'):
        return None
    return model


# Ожидаемая модель судьи — НАЗНАЧЕНИЕ роли critic в реестре харнесса двери.
# Неразрешённое назначение (нет файла, не разобран JSON, нет roles.critic/тира/
# алиаса, пустая строка модели) — именованный отказ rc 1, НЕ fallback на GLM.
critic_model = assigned_critic_model()
if critic_model is None:
    refuse('CRITIC_MODEL_UNRESOLVED')

# ── Шаги 2–3 (контракт 252): три разных актора и закоммиченный critic accept ──
# Грамматика вызова проверяется ДО любого обращения к GitHub: неконформный
# аргумент — именованный отказ rc 1, а не инфраструктурный сбой чужого
# инструмента (вердикт Adv252Impl, БЛОК 3). Проверка не зависит ни от живости
# gh, ни от состояния сети.
# Канонический вызов: флаги по одному, в указанном порядке. Повтор, пропуск,
# лишний флаг и неконформное значение — именованный отказ без слияния.
keys = ('--evidence-ref', '--verdict', '--author-session', '--critic-session', '--merger-session')
if len(options) != 10 or tuple(options[::2]) != keys:
    refuse('EVIDENCE_ARGUMENT_INVALID')
evidence_ref, verdict, author_session, critic_session, merger_session = options[1::2]
if not sha_re.fullmatch(evidence_ref):
    refuse('EVIDENCE_ARGUMENT_INVALID')
# Путь вердикта — ровно `verdicts/critic/architecture-<PR>-<head>.md`: закрытый
# алфавит имени, никакого произвольного пути, `..`, абсолютного пути или symlink.
if not re.fullmatch(r'verdicts/critic/architecture-[1-9][0-9]*-[0-9a-f]{40}\.md', verdict):
    refuse('EVIDENCE_ARGUMENT_INVALID')
if any(not re.fullmatch(r'[A-Za-z0-9._-]+', s)
       for s in (author_session, critic_session, merger_session)):
    refuse('EVIDENCE_ARGUMENT_INVALID')
# Корень харнесса — realpath файла двери, не cwd и не каталог симлинка.
harness = Path(registry_path).resolve().parent.parent

pr = gh_json(['pr', 'view', number, '-R', repo,
              '--json', 'title,author,headRefOid,baseRefName'])
if not isinstance(pr, dict):
    broken('gh pr view: ответ не разобран как объект')
title = pr.get('title') or ''
sha = pr.get('headRefOid') or ''
author = ((pr.get('author') or {}).get('login')) or ''
if len(work_item_re.findall(title)) != 1:
    refuse('NO_COMPLIOR_ID')
if not sha_re.fullmatch(sha):
    refuse('HEAD_SHA_INVALID')
if not author:
    broken('в PR нет автора — слияние невозможно судить')


def git_evidence(*args):
    p = subprocess.run(['git', '-C', str(harness), *args],
                       capture_output=True, env=git_env())
    if p.returncode:
        refuse('NO_COMMITTED_CRITIC_VERDICT')
    # Канонический вердикт — UTF-8. Неразбираемые байты — именованный отказ
    # CRITIC_VERDICT_INVALID (rc 1), а НЕ traceback (вердикт Adv252Impl,
    # БЛОК 2): байты читаются как есть и разбираются строго.
    try:
        return p.stdout.decode('utf-8')
    except UnicodeDecodeError:
        refuse('CRITIC_VERDICT_INVALID')


# Доверенный --evidence-ref: предок И HEAD харнесса, И его origin/main. Дверь не
# fetch-ит неизвестный origin и не читает альтернативный checkout — за доверенный
# origin/main отвечает уже разрешённая установка станции.
admitted = all(subprocess.run(['git', '-C', str(harness), 'merge-base', '--is-ancestor',
                               evidence_ref, ref], capture_output=True, env=git_env()).returncode == 0
               for ref in ('HEAD', 'refs/remotes/origin/main'))
if not admitted:
    refuse('EVIDENCE_REF_NOT_AUTHORIZED')
raw = git_evidence('show', evidence_ref + ':' + verdict)
# Симлинк-блоб вердиктом не является, даже если его цель в checkout валидна.
entry = git_evidence('ls-tree', evidence_ref, '--', verdict).split()
if not entry or entry[0] != '100644':
    refuse('NO_COMMITTED_CRITIC_VERDICT')
# Канонический blob: без NUL внутри и без BOM в начале. BOM — валидный UTF-8,
# поэтому его снимать нельзя: это иная запись, а не форма записи.
if '\x00' in raw or raw.startswith('\ufeff'):
    refuse('CRITIC_VERDICT_INVALID')
lines = raw.split('\n')
if len(lines) < 7 or lines[6] != '':
    refuse('CRITIC_VERDICT_INVALID')
if lines[0] != 'accept':
    refuse('NO_CRITIC_ACCEPT_ON_HEAD')
if not lines[1].startswith('OBJECT='):
    refuse('CRITIC_VERDICT_INVALID')
evidence_object = lines[1][7:]
if evidence_object != sha:
    refuse('VERDICT_OBJECT_MISMATCH')
if lines[2:5] != ['REPOSITORY=' + repo, 'PR=' + number, 'AUTHOR_SESSION=' + author_session]:
    refuse('VERDICT_BINDING_MISMATCH')
if verdict != 'verdicts/critic/architecture-' + number + '-' + sha + '.md':
    refuse('VERDICT_BINDING_MISMATCH')
# Зарезервированная строка `СУД:` повторяться в пояснении не может — ни с
# пробелом, ни без: грамматика зарезервированной строки не зависит от формы
# записи после двоеточия (вердикт Adv252Impl, БЛОК 1).
reserved = ('OBJECT=', 'REPOSITORY=', 'PR=', 'AUTHOR_SESSION=', 'СУД:')
if any(line.startswith(reserved) for line in lines[7:]):
    refuse('CRITIC_VERDICT_INVALID')
if not lines[5].startswith('СУД: '):
    refuse('CRITIC_VERDICT_INVALID')
# Разделитель `;` внутрь значения не входит. Имена полей — замкнутый набор;
# только горизонтальная подушка ПОСЛЕ разделителя — форма записи, не данные.
pairs = [part.lstrip(' \t').partition('=') for part in lines[5][5:].split(';')]
names = ('repo', 'предмет', 'фаза', 'роль', 'вызов', 'модель-план',
         'предыдущий', 'исключение', 'сессия', 'модель-факт', 'SHA')
if len(pairs) != len(names) or {p[0] for p in pairs} != set(names) or any(p[1] != '=' for p in pairs):
    refuse('CRITIC_VERDICT_INVALID')
fields = {name: value for name, _, value in pairs}
if (fields['repo'] != repo or fields['предмет'] != work_item_re.findall(title)[0]
        or fields['фаза'] != level or fields['роль'] != 'critic'
        or not re.fullmatch(r'[1-9][0-9]*/[1-9][0-9]*', fields['вызов'])
        or fields['сессия'] != critic_session or fields['SHA'] != sha
        or not re.fullmatch(r'(?:нет|verdicts/critic/[A-Za-z0-9._-]+\.md)', fields['предыдущий'])
        or not re.fullmatch(r'(?:нет|SANKCIJA-[A-Za-z0-9._-]+|R-[0-9]{4})', fields['исключение'])):
    refuse('CRITIC_VERDICT_INVALID')
if fields['модель-факт'] != critic_model:
    refuse('CRITIC_MODEL_MISMATCH')
if fields['модель-план'] != critic_model:
    refuse('CRITIC_MODEL_MISMATCH')
# Три разных актора: автор ветки, критик и сливающий оркестратор. Один
# GitHub-аккаунт на все три — законно; одна и та же сессия — самосуд или
# авторское слияние (контракт 252, инвариант И1).
if len({author_session, critic_session, merger_session}) != 3:
    refuse('ACTORS_NOT_INDEPENDENT')
# Настоящий адаптер трассы и настоящий гейт модели. Второго формата трассы и
# второго резолвера моделей здесь нет.
for session, roles in ((author_session, ('architect', 'architecture-steward')),
                       (critic_session, ('critic',)), (merger_session, ('orchestrator',))):
    result = subprocess.run(['bash', str(harness / 'scripts/models_actual.sh'),
                             '--tsv', '--bind', '--session', session],
                            capture_output=True, text=True, env=git_env())
    if result.returncode:
        broken('models_actual unavailable')
    rows = [tuple(line.split('\t')) for line in result.stdout.splitlines()]
    if not rows or any(len(row) != 5 for row in rows):
        broken('models_actual malformed')
    for row in rows:
        role = row[0]
        model = critic_model if session == critic_session else row[1]
        if role not in roles:
            refuse('ACTOR_TRACE_MISMATCH')
        # Объект суда у критика — точный head PR; у автора и мержера — штатный
        # sha40 либо «-»: их задание не обязано знать будущий head.
        expected_object = sha if session == critic_session else row[4]
        if expected_object != '-' and not sha_re.fullmatch(expected_object):
            refuse('ACTOR_TRACE_MISMATCH')
        if row != (role, model, 'allowed', session, expected_object):
            refuse('ACTOR_TRACE_MISMATCH')
    if session == critic_session:
        with tempfile.TemporaryDirectory(prefix='critic-252-', dir=os.environ.get('TMPDIR')) as directory:
            trace = Path(directory) / 'trace.tsv'
            trace.write_text(result.stdout)
            gate = subprocess.run(['bash', str(harness / 'scripts/check_sud_model.sh'),
                                   '--verdict', 'critic', '--trace', str(trace),
                                   '--object', sha, '--session', critic_session,
                                   '--root', str(harness)], capture_output=True, text=True)
        if gate.returncode == 2:
            broken('check_sud_model unavailable')
        if gate.returncode:
            refuse('CRITIC_TRACE_REJECTED')

runs = []
for page in gh_pages(['api', '--paginate',
                      'repos/%s/commits/%s/check-runs' % (repo, sha)]):
    chunk = page.get('check_runs') if isinstance(page, dict) else page
    if isinstance(chunk, list):
        runs.extend(run for run in chunk if isinstance(run, dict))
if not runs:
    refuse('CI_NOT_GREEN_ON_HEAD')
if any(run.get('status') != 'completed' or run.get('conclusion') != 'success'
       for run in runs):
    refuse('CI_NOT_GREEN_ON_HEAD')
architecture = [run for run in runs if run.get('name') == 'architecture']
if not architecture:
    refuse('CI_NOT_GREEN_ON_HEAD')
if any(app_slug(run) != 'github-actions' for run in architecture):
    refuse('CI_NOT_GREEN_ON_HEAD')

# Б-1 (ревьюер 186 вызов 1): слияние судит ТО дерево, которое принято. Проверка
# checkout обязана предшествовать `npm run check`: иначе check классифицирует
# ЧУЖОЕ дерево (main, подменённый baseline в рабочем дереве), а слит будет PR
# head. Сравнивается РАЗРЕШЁННЫЙ sha, не имя ветки: detached на head-коммите и
# иная ветка на том же sha — законны. Отказ Git-метаданных (нет .git, мелкий
# клон) — rc 2 «нечем судить» (call() так и поступает), не слияние.
head = call(['git', 'rev-parse', 'HEAD'], project).strip()
if head != sha:
    refuse('CHECKOUT_NOT_AT_PR_HEAD')
if call(['git', 'status', '--porcelain'], project).strip():
    refuse('CHECKOUT_DIRTY')

if level == 'L2':
    # Явный L2-путь (контракт 260): решение принимает дверь по акту владельца
    # — scripts/architecture_l2.py. Причину отказа она печатает сама (stdout),
    # инфраструктурный сбой — в stderr; обе линии передаются вызывающему
    # ДО слияния, код возврата сохраняется: 1 — именованный отказ, 2 — нечем
    # проверить. Проверки выше (актор, вердикт на head, CI на head, checkout)
    # для этого пути остаются в силе.
    l2 = subprocess.run(['python3', str(harness / 'scripts/architecture_l2.py'),
                         project, number, sha, repo], capture_output=True, text=True)
    if l2.returncode:
        print(l2.stdout, end='')
        print(l2.stderr, end='', file=sys.stderr)
        raise SystemExit(l2.returncode)
else:
    check = subprocess.run(['npm', 'run', 'check', '--', '--base',
                             'governance/baseline/approved.json', '--report'],
                            cwd=project, text=True, capture_output=True)
    if check.returncode not in (0, 2):
        broken('npm run check: ' + (check.stderr.strip() or check.stdout.strip()))
    try:
        status = json.loads(check.stdout)
    except ValueError:
        broken('npm run check: вывод не разобран как JSON')
    findings = status.get('findings') or []
    mismatches = [finding.get('section') for finding in findings
                  if isinstance(finding, dict) and finding.get('code') == 'BASELINE_MISMATCH']
    if mismatches:
        if any(section in protected_sections for section in mismatches):
            refuse('L3_OWNER_APPROVAL_REQUIRED')
        refuse('L2_OWNER_APPROVAL_REQUIRED')
    if status.get('baselineStatus') != 'PASS':
        refuse('BASELINE_NOT_PASS')
    if (status.get('contractReadiness') or {}).get('incompatibleContracts'):
        refuse('BASELINE_NOT_PASS')

call(['gh', 'pr', 'merge', number, '-R', repo, '--merge', '--match-head-commit', sha],
     project)
print('СЛИТО: ' + repo + ' PR ' + number + ' head ' + sha)
PY
