# Контракт 252 — дверь L1: закоммиченный critic и независимые акторы — v2 (v+1)

ПРОДУКТ: станция
КЛАСС ЗАДАЧИ: кодовый — контракт и красная батарея; production меняет implementer после freeze.
КЛАСС РИСКА: рисковый — полномочия допуска слияния, авторизация/безопасность защищённого архитектурного репозитория.
АРХИТЕКТУРА: н/п — станционная дверь допуска, продуктовые операции 188 не меняются.
СДАЧА: fixtures/workshop_project/architecture_actors_252/SDACHA-v2.md
КОНТЕКСТ: R-1390 через консультанта m6035/m6051; адресная замена транспорта check в 252/1. Черновик хранится вне contracts/; замороженный contracts/252-architecture-actors.md эта авторская пачка не меняет. BASE v2 = 7f6602e10f2ee9fdf43dac06a939951fb7ebf23c; BASE авторской модели 252/1 = 1304c788278bb0efbb53eec3a9cfaaef6b9fdcbf. HANDOFF старее дерева; очередь задаёт kontrol.

## Существующее

- frozen/contracts/252/1:contracts/252-architecture-actors.md — действующие обязательства трёх акторов, committed evidence, строгой модели и L1. Текст v2 воспроизводит их ниже; единственная новая обязанность — файловый транспорт полного отчёта. 252/1 уже заменил GitHub-login/review транспорт 186; повторного решения об этих правах v2 не принимает.
- scripts/merge_architecture_pr.sh уже проверяет аргументы, COMPLIOR, critic, происхождение evidence, роли/трассы, весь CI и checkout head. В BASE v2 L1 вызывает npm run check с голым --report и разбирает check.stdout. Это не интерфейс настоящего checker. Исправляется существующая дверь, не создаётся другая.
- tooling/checks/cli.js архитектурного снимка 260d991f14ea963b5568259c9185d0a17e79f409 требует значение --report. package.json запускает node tooling/checks/cli.js check. parseArguments без значения даёт rc1 MISSING_OPTION_VALUE. checkCommand пишет полный report в файл и отдельный summary в stdout; npm добавляет баннер. Полный файл содержит baseline.status, baseline.findings и baseline.compatibility.metrics.incompatibleContracts; baselineStatus и верхний findings принадлежат summary. Полные SHA-256 исходников и минимальный снимок протокола закреплены report_probe.py:CLI_HASHES и report-source.json.
- В живом снимке вызов с файлом без доверенных --base-digest/--approval-trust даёт rc1, APPROVAL_RELEASE_UNTRUSTED и baseline NOT_EVALUATED. Это НЕ разрешение merge. 252 v2 не вводит доверие baseline/approval и сохраняет fail-closed rc0/2 политику. Живой контроль проверяет реальный транспорт при безопасном отказе; не выдаётся за доступность слияния #95.
- contracts/186-hranitel-arhitektury.md и architecture_steward_186/{door_probe.py,door_control.py,red_architecture_186.sh} дают прежние ограничения/матрицу. Игрушечный cli.js печатает summary и не судит реальный --report FILE; его транспорт мигрируется исполнителем без удаления отрицательных ветвей. architecture_actors_252/probe.py сохраняет прежний каталог; npm-адаптер теперь понимает оба протокола, но старые ожидания rc/reason/эффекта не меняются.
- contracts/260-dver-arhitektury-l2-vneshnij-objekt.md, scripts/architecture_l2.py, architecture_door_260/{real_checker.py,evidence.json,evidence.txt} уже реализуют отдельный L2-путь через защищённый акт, digest и опубликованный snapshot. Он не использует исправляемый stdout-L1-блок и не меняется. Строка 262 registry/plan.tsv относится к другому предмету. Найденный PR dev-harness #1815 — реализация 260; #1763 — прежняя поставка 252, закрыт. PR архитектуры #95, head 620f10c94c3fe441752f11090f2a30f633e1a66b, слит в 260d991f14ea963b5568259c9185d0a17e79f409, добавлял architecture CI-маркер; он не исправляет протокол checker в харнессе.
- Настоящие scripts/models_actual.sh --tsv --bind --session и scripts/check_sud_model.sh уже связывают суд с ролью/моделью/session/OBJECT. Резолвер scripts/roles.ts и установочный реестр переиспользуются; новых форматов трасс/списков моделей нет.

Обещание: заменить только транспорт L1 check, не расширив ни одного права merge. Наблюдение: argv настоящего npm/cli.js, private-file lifecycle, точные rc/причины и Git-эффекты двери. Frozen 252/1 И1–И5 и 186 checkout/CI/baseline сохраняются; 260 L2 и внешние суды не меняются. Транспорт full-report требует читать его настоящие поля, а не переименованный stdout-summary.

## Frontier и выбор

1. **Приватный временный файл — выбран.** TemporaryDirectory/mktemp-каталог 0700 вне checkout, заранее созданный regular report 0600; npm --report FILE; проверка типа/идентичности, одно чтение, finally-cleanup. Закрывает измеренный MISSING_OPTION_VALUE, баннер npm и различие full report/summary без новых прав.
2. **Извлекать JSON из stdout или вызвать node напрямую.** Баннер можно обойти, но summary не равен файлу, contract-readiness/compatibility имеют другую структуру; bare --report по-прежнему неверен. Прямой node ещё и обходит package.json. Отвергнуто как второй протокол вместо штатного интерфейса.

Боль: после добавления architecture-job для #95 дверь всё равно вызывает несовместимый checker; понадобился отдельный маршрут решения R-1390 и повторная подготовка предмета. Длительность ручного обхода #95 не измерена и числом здесь не объявляется. Измеренный час ручной подготовки #63 в 260 не переносится на #95.

## Интерфейс и грамматика

Канонический L1 CLI сохраняется:

```text
bash scripts/merge_architecture_pr.sh PROJECT PR --evidence-ref SHA40 --verdict PATH --author-session AUTHOR --critic-session CRITIC --merger-session MERGER
```

Флаги по одному в этом порядке; старый двухаргументный API не возвращается. PROJECT — существующий checkout архитектуры; PR — положительное десятичное число; SHA40 — [0-9a-f]{40}, не symbolic/abbreviated ref. PATH — ровно verdicts/critic/architecture-<PR>-<headRefOid>.md, закрытый алфавит [a-z0-9./-], без .., абсолютных путей или symlink. Session — непустой [A-Za-z0-9._-]+, сравнение буквальное. Повтор/пропуск/лишний флаг или неконформный аргумент → EVIDENCE_ARGUMENT_INVALID, rc1 до внешних вызовов. ARCH_REPO/default и буквальная связь REPOSITORY прежние. Явный L2 --level L2/его СУД-расширение остаются ровно по 260, не становятся новым разрешением v2.

Evidence-ref существует и является предком И HEAD харнесса самой двери, И refs/remotes/origin/main этой установки. Корень — realpath файла двери, не cwd/симлинк-каталог. Origin/main — доверенная установка; дверь не fetch-ит неизвестный origin и не читает другой checkout. Только regular blob 100644 через git show SHA40:PATH. Рабочий файл не замещает blob; accept не обязан лежать в tip. Грязь архитектурного checkout, напротив, запрещена.

Каноническая шапка LF/UTF8, позиции фиксированы:

```text
accept
OBJECT=<headRefOid>
REPOSITORY=a3ka/CompliorOS-architecture
PR=<PR>
AUTHOR_SESSION=<AUTHOR>
СУД: repo=a3ka/CompliorOS-architecture; предмет=COMPLIOR-<NNN>; фаза=L1; роль=critic; вызов=<round>/<limit>; модель-план=<MODEL>; предыдущий=нет; исключение=нет; сессия=<CRITIC>; модель-факт=<MODEL>; SHA=<headRefOid>

```

После пустой строки — произвольная проза без повторных самостоятельных строк OBJECT=/REPOSITORY=/PR=/AUTHOR_SESSION=/СУД:. BOM в начале, NUL, невалидный UTF8 и повтор зарезервированной строки недопустимы. СУД содержит ровно эти имена, каждое один раз; порядок свободен, после ; допустим SPACE/TAB. ; и LF не входят в значения. Пробелы внутри/вокруг значения модели не нормализуются. MODEL — полная строка назначения critic, алфавит [A-Za-z0-9._/@:-]+. repo/предмет/session/SHA совпадают буквально; round/limit — положительные десятичные. предыдущий — нет либо verdicts/critic/[A-Za-z0-9._-]+.md; исключение — нет либо SANKCIJA-[A-Za-z0-9._-]+, плюс адресное R-[0-9]{4} расширение 260. FAIL/ESCALATE/иной первый токен не accept.

У trace — существующие пять TAB-полей models_actual --tsv --bind --session. Critic: каждая строка allowed, назначенная полная модель, object=headRefOid, затем настоящий check_sud_model --verdict critic --trace TSV --object HEAD --session CRITIC --root HARNESS. Автор — architect/architecture-steward, merger — orchestrator; object у них штатный SHA40 либо -, будущий head они знать не обязаны. Нет сессии/адаптера/рантайма или неразбор TSV → DOOR_INFRA_ERROR rc2, не разрешение. AUTHOR_SESSION в committed critic-блобе аттестует рабочую сессию автора; подлинность трасс/выбор merger-session — доверенная граница лаунчера, не криптографическое доказательство личности.

## Инварианты

И1. Один GitHub-аккаунт и одинаковые модели разных акторов разрешены (166), но три session-id попарно различны. Честный L1 с committed accept на head проходит. Чужой OBJECT → VERDICT_OBJECT_MISMATCH; FAIL/ESCALATE → NO_CRITIC_ACCEPT_ON_HEAD; одинаковые session → ACTORS_NOT_INDEPENDENT; подмена PR/repo/author → VERDICT_BINDING_MISMATCH; неконформный verdict → CRITIC_VERDICT_INVALID. Каждый rc1 без merge.

И2. Только blob из разрешённого evidence-ref. Нет файла/не в том дереве/не regular 100644 → NO_COMMITTED_CRITIC_VERDICT; недостижимый ref → EVIDENCE_REF_NOT_AUTHORIZED. Рабочие accept/FAIL не заменяют committed FAIL/accept. Вердикт в архитектурном PR не читается. Позднейший собственный коммит/чужой frozen не отменяет разрешённого предка.

И3. Модель-факт/план равны полному назначению critic байтово, без bare-эквивалентности, нормализации, family/fallback/env-override. Подмена → CRITIC_MODEL_MISMATCH; нет назначения → CRITIC_MODEL_UNRESOLVED. Неверный object/role/model/allowed → ACTOR_TRACE_MISMATCH; отказ настоящего model gate → CRITIC_TRACE_REJECTED. Назначение меняется реестром, не кодом двери.

И4. Один COMPLIOR, все страницы completed+success, architecture/github-actions, checkout ровно head и чист, baseline PASS, прежние L2/L3-отказы на L1 и ровно один gh pr merge --merge --match-head-commit head. Явный L2 и акт 260 неизменны. Ошибка до merge оставляет HEAD/refs/индекс/файлы архитектуры и evidence неизменными. Нет ручного fallback, GitHub-review или legacy API. Временный report всегда вне checkout.

И5. Батарея строит собственные Git-миры и управляемый origin/main, ожидания rc/reason/SHA/fingerprint в памяти ДО субъекта. Честная модель/production/мутации проходят один CLI. --model не подменяет production. Нет закреплённого BASE/обязательного live-снимка → rc2 NOT_IMPLEMENTED. Постоянная батарея не зависит от будущих live tags/origin установки. Конформность = документированные отношения полей/trace/PR/check-runs и report-протокол; контрпример инвариантен к замене значений при сохранении отношений. Мутации и честные соседи связаны только кодом, не перечнем контракта.

И6. L1 вызывает npm run check -- --base governance/baseline/approved.json --report FILE. FILE однократно создаётся самой дверью в приватном временном каталоге 0700 с правами 0600; после checker допускается тот же regular inode с одним hardlink, не symlink/directory/FIFO/подмена. Отчёт читается один раз как UTF8 JSON, не из stdout; stdout не является резервным источником даже при пустом/битом файле. Очистка каталога обязательна и при успехе, и при отказе. rc0 и rc2 checker сохраняют прежнюю классификацию; прочие rc и отсутствующий/пустой/неразборчивый/неконформный report → DOOR_INFRA_ERROR rc2 без merge. BASELINE_MISMATCH читается из baseline.findings; защищённая section → L3_OWNER_APPROVAL_REQUIRED, иная → L2_OWNER_APPROVAL_REQUIRED. baseline.status ≠ PASS либо непустой baseline.compatibility.metrics.incompatibleContracts (и прежнее contractReadiness.incompatibleContracts при его наличии) → BASELINE_NOT_PASS rc1. Никакого нового доверия baseline/checker или одобрения L2/L3 этот транспорт не создаёт.

## Приёмочный критерий

B = bash fixtures/workshop_project/architecture_actors_252/red_actors_252.sh; R = bash fixtures/workshop_project/architecture_actors_252/red_report_252.sh. Команды идут последовательно с настоящими git/bash/python3/node/npm; TMPDIR — собственный scratch. Live-режим требует отдельную копию архитектурного снимка с npm ci, не изменяет исходный checkout и не делает сетевых merge.

- Дано честный контроль; когда R --model и B --model; тогда каждый rc0 FAILURES 0. Все старые клетки сохраняют точные причины/эффекты. Дано мутации; R --stabs и B --stabs → каждый rc0, ЖИВЫХ 0, каждое NAMED_RED/HONEST_NEIGHBOR истинно. Чужой сбой инструмента не считается поимкой.
- Дано BASE v2 до исправления; R --red-before → rc1 RED файлового транспорта; R --repo . до реализации → rc1 RED. После implementer R --repo . → rc0 FAILURES 0. Файловые отказы не заменяются наблюдаемой старой ошибкой, а проверяются по целевому оракулу.
- Дано BASE v2 до реализации; R --repo . --case report-no-stdout → rc1 RED. После implementer та же команда → rc0, CELL report-no-stdout OK (transport=true, file_lifecycle=true).
- Дано копия зафиксированного живого cli.js; R --model --case live-cli --live-repo P и R --stabs --live-repo P → каждый rc0: настоящий npm получает FILE, создаёт полный report и дверь безопасно отказывает при измеренном checker rc1. Это транспортное доказательство, НЕ успешный merge #95. При отсутствии P обычная батарея использует закреплённый минимальный снимок протокола из report-source.json; отсутствие явно запрошенного P — rc2, не тихий fallback.
- Правило: R --catalog; R --sintaksis; B --catalog; B --sintaksis; python3 -B fixtures/workshop_project/architecture_actors_252/report_context.py — каждый rc0. Пины и новый каталог сверяются независимо от будущих refs. Исторический red_actors_252_context.py продолжает судить census 252/1, не выдумывает новый live-оракул.
- Дано production после реализации; B --repo . и bash fixtures/workshop_project/architecture_steward_186/red_architecture_186.sh --repo . → каждый rc0. Мигрируется только транспорт их npm/cli.js-адаптеров, не удаляются ветви CI/checkout/actors/моделей/L2/L3. Явный L2 260 остаётся в собственной прежней батарее.
- Правило формы: bash scripts/check_spec_ready.sh . contracts/252-architecture-actors.md; bash scripts/check_provodka.sh --grammar . contracts/252-architecture-actors.md; bash scripts/check_threat_model.sh . contracts/252-architecture-actors.md; bash scripts/check_precision_gate.sh . contracts/252-architecture-actors.md; bash scripts/check_sdacha.sh . contracts/252-architecture-actors.md --run — каждый rc0. На авторском кандидате эти команды выполняются только в disposable Git-копии, куда черновик установлен под каноническим именем, не в frozen-файле рабочей ветки. pre_critic запускает orchestrator на закоммиченном кандидате.
- Дано реализация; orchestrator дополняет существующий check:architecture-actors-252-family-selftest файловыми --repo/--model/--stabs/--catalog/--sintaksis и report_context.py, сохраняет старые шаги/замеры; gen_ci_steps --write/--check, полный check_provodka и независимые accept adversary/reviewer на одном OBJECT → rc0 до done. Новых CI secrets/variables/environments нет. Права GitHub и первая штатная дверь внешнего PR проверяются станцией отдельно, не объявляются доказанными fake-gh.

## Зоны и исполнение

ЗОНА architect: contracts/252-architecture-actors.md fixtures/workshop_project/architecture_actors_252/ forks/252-frozen186-actors.md
ЗОНА implementer: scripts/merge_architecture_pr.sh fixtures/workshop_project/architecture_steward_186/door_probe.py roles/orchestrator.md .omp/agents/orchestrator.md
ЗОНА orchestrator: registry/ci-steps.tsv registry/ci-zamery.tsv .github/workflows/ci.yml
ЗОНА critic: verdicts/critic/
ЗОНА adversary: verdicts/adversary/
ЗОНА reviewer: verdicts/review/

Зоны 252/1 не сужаются. В этой авторской пачке разрешены только fixtures/workshop_project/architecture_actors_252/**; frozen-текст, scripts/* и чужие семьи не меняются. Доставку v2 в contracts/ после отдельной строки владельца и commit делает orchestrator. Implementer меняет L1 report-блок и transport старого door_probe; уже выполненная миграция ролей/акторов повторно не проектируется. Порядок: architect → critic → санкционированный v+1/freeze → implementer → CI orchestrator → adversary → reviewer → land/done. 271 и 274 вне предмета.

<!-- BEGIN FROZEN CENSUS -->
ПЕРЕСЕЧЕНИЕ architect: contracts/252-architecture-actors.md — 993 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/architecture_actors_252/ — 054 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/architecture_actors_252/ — 055 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/architecture_actors_252/ — 105 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ architect: forks/252-frozen186-actors.md — 029 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 002 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 003 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 005 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 010 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 011 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 037 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 050 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 061 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 068 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 069 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 124 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 166 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 167 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 169 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 171 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 172 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 186 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 188 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 192 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 199 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 215 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 222 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 229 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 237 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 244 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 998 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: fixtures/workshop_project/architecture_steward_186/door_probe.py — 054 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: fixtures/workshop_project/architecture_steward_186/door_probe.py — 055 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: fixtures/workshop_project/architecture_steward_186/door_probe.py — 105 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: fixtures/workshop_project/architecture_steward_186/door_probe.py — 186 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 005 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 008 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 010 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 011 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 012 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 015 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 026 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 027 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 028 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 029 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 031 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 037 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 038 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 050 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 061 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 068 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 069 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 072 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 074 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 094 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 095 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 099 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 100 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 104 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 124 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 166 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 167 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 169 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 171 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 172 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 182 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 186 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 188 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 192 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 199 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 215 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 222 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 229 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 237 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 244 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 246 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 998 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/merge_architecture_pr.sh — 186 адресная замена только шагов 2–3 двери 186 по слову владельца; остальные ограничения сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 002 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 003 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 004 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 005 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 006 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 007 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 008 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 011 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 015 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 016 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 020 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 021 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 027 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 036 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 038 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 039 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 040 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 043 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 045 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 057 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 058 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 059 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 060 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 062 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 063 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 070 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 071 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 072 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 078 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 083 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 084 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 087 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 090 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 092 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 093 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 094 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 095 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 099 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 100 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 109 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 110 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 112 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 114 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 140 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 141 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 142 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 145 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 146 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 147 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 148 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 149 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 153 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 154 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 157 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 158 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 159 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 163 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 166 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 167 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 168 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 169 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 170 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 171 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 172 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 173 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 174 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 175 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 177 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 178 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 181 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 182 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 184 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 185 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 186 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 187 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 188 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 189 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 190 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 191 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 192 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 193 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 195 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 196 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 197 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 198 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 199 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 200 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 201 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 203 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 204 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 205 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 206 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 207 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 208 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 209 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 210 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 211 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 212 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 217 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 218 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 219 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 221 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 222 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 223 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 224 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 226 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 227 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 228 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 229 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 231 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 232 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 233 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 234 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 235 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 236 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 238 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 239 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 241 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 242 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 243 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 244 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 245 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 246 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 248 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 249 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 250 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 994 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 995 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 996 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 997 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 998 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 083 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 084 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 087 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 090 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 092 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 093 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 094 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 095 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 103 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 110 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 112 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 113 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 114 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 140 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 141 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 142 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 143 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 145 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 146 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 147 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 148 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 149 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 153 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 154 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 157 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 158 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 159 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 163 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 166 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 167 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 168 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 169 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 170 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 171 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 172 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 173 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 174 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 175 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 177 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 178 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 181 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 182 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 184 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 185 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 186 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 187 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 188 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 189 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 190 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 191 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 192 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 193 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 195 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 196 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 197 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 198 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 199 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 200 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 201 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 203 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 204 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 205 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 206 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 207 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 208 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 209 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 210 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 211 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 212 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 217 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 218 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 219 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 221 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 222 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 223 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 224 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 226 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 227 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 228 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 229 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 231 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 232 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 233 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 234 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 235 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 236 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 238 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 239 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 241 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 242 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 243 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 244 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 245 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 246 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 248 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 249 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 250 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 994 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 995 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 996 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 997 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 998 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 114 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 140 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 141 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 142 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 143 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 145 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 146 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 147 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 148 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 149 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 153 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 154 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 157 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 158 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 159 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 163 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 166 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 167 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 168 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 169 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 170 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 171 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 172 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 173 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 174 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 175 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 177 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 178 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 181 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 182 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 184 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 185 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 186 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 187 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 188 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 189 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 190 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 191 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 192 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 193 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 195 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 196 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 197 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 198 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 199 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 200 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 201 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 203 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 204 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 205 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 206 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 207 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 208 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 209 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 210 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 211 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 212 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 217 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 218 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 219 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 221 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 222 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 223 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 224 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 226 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 227 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 228 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 229 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 231 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 232 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 233 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 234 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 235 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 236 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 238 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 239 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 241 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 242 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 243 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 244 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 245 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 246 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 248 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 249 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 250 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 995 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
<!-- END FROZEN CENSUS -->

ПРОВОДКА:
- guard=scripts/merge_architecture_pr.sh
ПРОВОДКА-ЭНФОРСМЕНТ: enforcement прежних прав двери и отчёта baseline; файловая батарея дополняет существующий CI-шаг, новых прав merge/ролевых общих норм нет.

## Модель угроз

ЗАЩИЩАЕТ:
- От подмены verdict рабочим файлом/другой веткой/объектом: полный разрешённый evidence-ref, regular blob и независимая связь PR/head/repo/session; отрицательные миры наблюдают отсутствие эффекта.
- От самосуда и авторского merge на одном аккаунте: три session-id различны, роли доказаны настоящим адаптером и model gate; одинаковые модели разрешены.
- От stdout-плацебо checker: приватный одноразовый report-файл, идентичность inode/regular-type, очистка и классификация полного отчёта; баннер/чужой stdout не открывают дверь.
- От ослабления CI/checkout/L2/L3: прежние независимые клетки, полная пагинация и точный match-head сохраняются; файловая проблема не превращается в право merge.

НЕ ЗАЩИЩАЕТ:
- От компрометации доверенной станции/общего uid/рантайма/checker: protected origin/main, реестр, скрипты и подлинность трасс принадлежат TCB; ловец reviewer и станционный аудит START. Личный автор ветки и процесс merger криптографически не доказываются.
- От семантически ошибочного critic/checker и живых настроек GitHub: независимый суд, владелец, ruleset/MIGRATION.md и проектный CI остаются внешними ловцами; synthetic GitHub не доказывает права аккаунта.
- От отсутствия доверенных baseline-digest/approval-trust в живом архитектурном снимке: это иной класс отказа checker; ловец действующий маршрут 260/владелец. 252 v2 сохраняет отказ и не объявляет #95 повторно сливаемым.
- От произвольного программного нормализатора и всех будущих версий cli.js: пин источников, optional живой контроль и независимые critic/adversary/reviewer ловят выход за закреплённый протокол; конечная батарея не доказывает универсальную эквивалентность.

ПРЕДПОСЫЛКИ:
- setting Требуются git/bash/python3/node/npm/gh/jq и прежние права станции, доверенный origin/main харнесса, committed critic evidence и три доступные трассы. Для живой сверки — собственная копия архитектурного 260d991f14ea963b5568259c9185d0a17e79f409 с npm ci и Node >=24. Новых secrets/variables/environments нет; доверие baseline не генерируется этой пачкой.

## Незаполненные требования:
- Freeze, production, CI-проводка и суды реализации выполняются названными последующими ролями; эта пачка сдаёт черновик вне frozen-пути и воспроизводимую красную батарею. Новых проектных решений исполнителю не оставлено.
