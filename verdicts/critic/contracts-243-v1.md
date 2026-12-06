accept
OBJECT=38558a844ce2d09d729a17c6ecb92de7e94bf9d4
СУД: repo=dev-harness; предмет=243; фаза=контракт v1; роль=critic; вызов=1; сессия=Critic243; модель-план=config/agent_models.json; SHA=38558a844ce2d09d729a17c6ecb92de7e94bf9d4

Модель-факт: openai-codex/gpt-6.1-terra; trace модели роли critic совпадает с config/agent_models.json (apex-sol → gpt-terra, autoFallback выключен). Автор OBJECT: architect. История доступных сессий: Architect243, Architect243b; ранее критик 243 не запускался. `judges.policy=station`: criticCalls=2, testFinding=residual. Запись запуска и её дополнение фактической сессией в текущем HANDOFF оркестратора — обязанность оркестратора; в HANDOFF предъявленного OBJECT строки 243 нет.

## Проверки

Корень судьи `/tmp/dev-harness-verify/dev-harness-worktrees/c907157c/Critic243`, ветка `wip/243/critic`. `git fetch origin wip/243/architect-b` и `git rev-parse origin/wip/243/architect-b` rc 0, OBJECT совпадает. `bash scripts/pre_judge.sh setup --repo "$PWD" --object 38558a844ce2d09d729a17c6ecb92de7e94bf9d4 --subject 243 --role critic` rc 0, scratch `tmp/j`.

- `SDACHA_TIMEOUT_SEK=900 SDACHA_BUDZHET_SEK=1800 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck bash scripts/check_sdacha.sh "$PWD" contracts/243-sh5a-ci-required-checks.md --run` rc 0: `СДАЧА: лист зелёный (двери=11 карта=17/17 дельта=0)`; расхождения с автором нет.
- В отдельном прогоне с `TMPDIR=$PWD/tmp/j` и указанным shellcheck B=`bash fixtures/workshop_project/ci_required_checks_243/red_ci_required_checks_243.sh`: `B --repo .` rc 1, `CELLS 46 FAILURES 29`, в том числе RED mobile-push, mobile-pr, default-skipped; `B --model` rc 0, `CELLS 46 FAILURES 0`; `B --stabs` rc 0, `STABS 20 FAILURES 0`, у каждого `NAMED_RED True HONEST_NEIGHBOR True`; `B --catalog` rc 0 `CELLS 46 STABS 20`; `B --sintaksis` rc 0.
- `bash scripts/check_precision_gate.sh "$PWD" contracts/243-sh5a-ci-required-checks.md` rc 0 (`precision-гейт 043: семья ci_gate — барьер правится этим же черновиком, задача (б) для неё пропущена (прецедент 036 В4-3)`; `OK`); `bash scripts/check_provodka.sh . contracts/243-sh5a-ci-required-checks.md` rc 0.
- `fixtures/workshop_project/ci_required_checks_243/measure.py` rc 0: `EXECUTABLE_LEGKIJ BEFORE 3 AFTER_MODEL 0`, `REPORT_LINES BEFORE 87 AFTER_MODEL 87`. После — disposable-модель, не production.
- `python3 -B fixtures/workshop_project/ci_required_checks_243/context.py` rc 0: `FROZEN_SOURCES 135 INTERSECTIONS 327 LEGKIJ_FILES 65`. `git grep -l legkij -- scripts fixtures contracts` rc 0; `git grep -n -e check_ci_gate.sh -e profile_resolver.sh -- contracts` rc 0; перечень фиксирует базу до добавления семьи 243. `git tag -l 'frozen/contracts/087/*'` rc 0: только /1, /2; `git show 'frozen/contracts/087/2^{commit}:contracts/087-ci-b-klassy-izmenenij-hesh-koda.md'` rc 0, И-6 сверен с §Совместимость.
- Источник R-0114: PLAN-DELTA.md:140–155, Ш-5 пп.1–2. V-0233 передано в задании: усиление отсутствующего station-itog и неизменный словарь 227 разрешены. Строки контракта, всё ещё называющие эти решения ожидаемыми, не отменяют уже полученного слова; редакционное уточнение необязательно.

## Атаки

Батарея автора адресно поймала свои 20 стабов, в том числе `default-legkij`, `skip-required`, `ignore-required`, `event-from-env`, `no-reuse-proof`, `empty-name`, `null-absent`. Их вывод — собственный прогон, не запись автора. Эксперименты ниже — копия с собственным `.git` под `tmp/j/mutation-clone`, не основной Git.

1. Самостоятельная порча: `model.honest` на закреплённой базе; в существующей операции отбора workflow-runs перед `max(id)` добавлен `and r.get("conclusion") == "success"`. Вход — объявленный И3 повторный запуск того же sha/workflow: id 9 push/success, id 10 pull_request/failure; требуемые check-runs pull_request success и неактивный push skipped. Команды: `python3 -B "$PWD/tmp/j/prepare_mutation.py"`, `python3 -B "$PWD/tmp/j/attack243.py"`, `B --repo "$PWD/tmp/j/mutation-clone"`. Вывод (предметные строки; русские байты stderr сокращены):

```
MUTATION: discard non-success workflow runs before max(id)
FUTURE_TAGS world=own_git baseline= 0 b'' b'  ok   CI ...' after= 0 b'' b'  ok   CI ...'
LATEST_FAILED honest= 0 b'' b'  ok   CI ...' mutant= 1 b'' b'... CI_REQUIRED_CHECKS_REQUIRED: android-e2e ...'
CELLS 46 FAILURES 0
MUTATION_BATTERY_RC=0
```

На входе без порчи честный вывод и эффект до/после локальных аннотированных frozen/contracts/243/2 и frozen/contracts/998/1 совпали: rc 0, пустой stdout и побайтно одинаковый stderr. Это настоящий Git-мир с собственным bare origin; теги добавлялись в refs рабочего мира, не на живой origin. Отдельная атака на изменение refs bare origin и равную creatordate не выполнялась.

СОВЕТ contracts/243-sh5a-ci-required-checks.md:39 — тестовый остаток К-08/К-09: батарея зелёная на описанной порче выбора первого успешного вместо максимального id независимо от conclusion. Честная модель зелёная на этом входе, порча дала rc 1 и неверное требуемое имя; ловец — architect, проверка честности реализации — reviewer. Это не доказанный дефект production (реализации 243 ещё нет); по station/testFinding=residual не блокирует accept. Свойство усиления: различать последнюю запись с любым conclusion и более старую успешную, сохранив честного соседа.

2. Самостоятельная отдельная порча имён проекта: на честной модели вычисление `required = checks[event] if checks is not None else None` заменено литералами `android-e2e` для push и `ios-e2e` иначе. `python3 -B "$PWD/tmp/j/hardcode_mutation.py"; B --repo "$PWD/tmp/j/mutation-clone"`: сырой итог `MUTATION: hardcoded mobile event names`, `ok mobile-push`, `ok mobile-pr`, `RED mobile-other-values expected=0 rc=1 EFFECT=True`, `CELLS 46 FAILURES 9`, `HARDCODE_RC=1`. Поймана вариацией имени и станционным входом.

## Карта классов

К-01: чисто — check_sdacha --run rc 0; precision rc 0; проводка rc 0.
К-02: чисто — PLAN-DELTA 140–155 и V-0233 из задания, §Совместимость 243.
К-03: чисто — frozen 087/2 И-6 и 227/2, R-0114/V-0233; сохранённое и разрешённые изменения названы.
К-04: чисто — context.py rc 0, 135 pinned источников и 327 пересечений; зоны contract:88–93.
К-05: чисто — команды в §Приёмочный критерий, B и сдаточный лист выполнены.
К-06: чисто — probe.py: конструктор, отсутствующий snapshot, timeout и ошибочные якоря обрабатываются как NOT_IMPLEMENTED rc 2.
К-07: чисто — B --model rc 0; настоящие CLI, Git и resolver, заменён только сетевой curl.
К-08: чисто — B --stabs rc 0; тестовый остаток latest-failed назван выше и передан architect.
К-09: чисто — B --model rc 0; тестовый остаток latest-failed назван выше и передан architect.
К-10: чисто — probe.py execute: rc, раздельные трубы, проверка Git/файлов до/после и legacy станционных случаев.
К-11: чисто — probe.py: закреплённый BASE и ожидаемый rc до вызова субъекта; future-tags собственный Git выше.
К-12: чисто — resolver использует jq, API JSON Python; validate_std через B --sintaksis rc 0.
К-13: чисто — probe.py clean_env удаляет токены, CURL пишет URL и булев маркер синтетической авторизации.
К-14: чисто — B --model rc 0: mobile-other-values, profile-valid, default-no-profile и соседи стабов.
К-15: чисто — B --catalog rc 0; context.py rc 0; measure.py rc 0, числа приведены выше.
К-16: чисто — контракт:3–5 и 106–115, риск CI и граница доверия; 087/2 и R-0114/V-0233.
К-17: н/п — станционная CI-конфигурация, не операция продуктовой модели 188.

Не проверено: работа новой production-реализации и scoped-регресс соседей после неё (реализации ещё нет); реальный GitHub не используется по контракту. Локальные теги проверены, удалённый future-tag и сосед с равной creatordate отдельно не проверены.
