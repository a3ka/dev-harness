# Контракт 260 — дверь архитектуры: L2 по акту владельца и внешний OBJECT

ПРОДУКТ: станция
КЛАСС ЗАДАЧИ: смешанный — контракт и красная батарея; production после freeze пишет implementer.
КЛАСС РИСКА: рисковый — авторизация слияния в защищённый архитектурный репозиторий.
АРХИТЕКТУРА: н/п — станционная дверь, не новая операция продукта.
СДАЧА: fixtures/workshop_project/architecture_door_260/SDACHA.md
КОНТЕКСТ: R-1126 от 18.12.2026 разрешил #63 разово ручным маршрутом и выделил продолжение двери отдельным предметом; Н-ст-1812-1 в cb6cd5366:NABLIUDENIA.md фиксирует около часа ручной подготовки одного PR. BASE=5c92b8c3c8b17b3e1cf65ae7c085ee1a8e33a962; HANDOFF старее дерева. Порядок задаёт kontrol; 260 зарезервирован, строки плана пока нет.

v2: схема production переносится в config/architecture_l2.schema.json из-за area-scan verify_antiplacebo; лист авторских дверей не подменяет обязательную приёмку production после реализации.

## Существующее

- scripts/merge_architecture_pr.sh:300–453 уже читает critic blob из evidence-ref, предка HEAD и origin/main харнесса; проверяет три разных session-id, настоящие models_actual --bind/check_sud_model, точный head, все страницы check-runs, чистый checkout и match-head. Запись владельца сейчас НЕ читается: L2 и L3 безусловно отвергаются. Форма СУД ограничена L1 и нет/SANKCIJA.
- Frozen 252 §И1–И4 и architecture_actors_252/probe.py/build.LINKS защищают L1, происхождение evidence, строгую модель, все actor-пары, трассу, CI, checkout, baseline, L2/L3-отказы. Эта семья и её замороженные тексты не редактируются. Её fake-npm принимает только старый argv с голым --report: это НЕ доказательство работы реального checker.
- В архитектуре на #63 (0d6fb22a800d59b4b5b4d0c45ca62d3dd1cd6567) tooling/checks/cli.js требует ЗНАЧЕНИЕ --report и внешний --base-digest. baseline.js отказывает без обоих base/pin; snapshot сам печатает approval=NOT_GRANTED. approval-channel.js читает только защищённый origin/main, проверяет ancestry, mode, SHA-256 исходных документов, journal/releases через общий approvals.js. Канал снимков переиспользуется для check --approval-trust, но НЕ превращается в право слияния точного PR.
- ACCEPT-25/26 — L3-акты на sourceCommit/digest/modelDigest снимка; номер PR встречается в прозе, машинной пары PR/head + before/after + delta нет. governance/review/2026-12-18-186.md:197 явно называет цитату ПРИНЯТО L2 проектом текста. Ни этот файл, ни R-1118 в чате не являются защищённым машинным актом.
- pre_judge.sh prepare использует resolver zamok_predmeta --object/--snapshot и опубликованную wip-ветку в переданном --repo; передача чужого SHA как объекта ХАРНЕССА даёт OBJECT_NE_KANONICHEN. setup (229) уже умеет HEAD=OBJECT в собственной внешней копии судьи, но требует её профиль и judge-ветку. verdict уже проверяет границу файла в собственной копии харнесса. Новые внешние формы расширяют эту дверь, не вводят обычный task-спавн мимо неё.
- models_actual.sh берёт OBJECT из первой самостоятельной строки задания; check_sud_model уже сравнивает external SHA без требования наличия Git-объекта в харнессе. Формат TSV и резолвер моделей менять не нужно. spawn-guard требует isolated только рабочим; освобождение судьи сегодня признаёт contracts-NNN-… имена, поэтому architecture-PR-head надо провести через ТОТ ЖЕ учёт, а не терять как obryv.
- 186/188 уже требуют запись владельца для L2/L3 и critic на head; 172/140/229 дают преддверие, предметный замок и setup; 252 — носитель вердикта вне судимого PR. Новых ролей и отдельного журнала судов нет. Пины источников, frozen-пересечения и каталог генерирует context.py; постоянный оракул не зависит от будущих тегов установки.

Обещание: механически разрешённый L2 доходит до одного head-pinned merge; чужое разрешение, неподтверждённый суд или красный CI не доходят. Наблюдение — rc, точная строка причины, вызовы CLI и Git-эффекты. Из frozen 252 адресно заменяются только безусловный L2-отказ на НОВОМ явном входе и язык фазы/исключения. Остальные обязательства сохраняются.

## Основание и frontier

1. Оставить ручной R-маршрут — сохраняет измеренную Н-ст-1812-1 цену и обход подготовки; отвергнут.
2. Расширить существующие двери и читать отдельный защищённый акт с точной привязкой — ВЫБРАН. Сохраняет независимый суд и frozen L1, убирает ручную транспортировку решения.
3. Считать снимочное ACCEPT-26 или цитату в PR достаточным L2-разрешением — отвергнут: они не разрешают точную новую пару/дельту и позволяют повторное использование старого решения.

Один результат, без MVP и последующей обязательной доделки: акт → внешний суд → проверка CI/одобренного baseline → merge. Публикация новых продуктовых пинов не входит.

## Интерфейс и источник

L1 CLI 252 остаётся без изменений. L2 — тот же CLI с единственной дополнительной конечной парой `--level L2`. Флаг выбирает проверяемый путь, НЕ объявляет измеренный уровень и НЕ является разрешением. Другие значения/дубли/перестановка — EVIDENCE_ARGUMENT_INVALID, rc1 до сети. Без нового флага старые L2/L3-отказы 252 сохраняются; это не скрытый fallback.

Акт читается только regular blob 100644 `governance/decisions/architecture-merges.json` на однократно зафиксированном refs/remotes/origin/main АРХИТЕКТУРЫ. Файл по схеме fixtures/workshop_project/architecture_door_260/approval.schema.json; production несёт её побайтово как config/architecture_l2.schema.json. Прежний scripts/architecture_l2.schema.json implementer удаляет при переносе, без дублирования схемы. JSON Schema 2020-12 — единственный источник грамматики. Поля записи: decision, repository, pr, head, baseCommit, beforeDigest, afterDigest, deltaSha256, snapshot. По точному repository/pr/head нужна ровно одна запись. R-номер — ссылка на owner-публикацию, НЕ разрешение произвольному писателю. Источник обслуживает только owner-канал защищённой ветки; кандидат не задаёт путь/ref/ключ доверия.

baseCommit — предок head и закреплённого protected main. beforeDigest — канонический digest baseline из baseCommit, вычисленный существующим release.js; afterDigest — digest snapshot кандидата, также каноническим инструментом, не SHA-256 pretty JSON. deltaSha256 — SHA-256 сырых байтов `git diff --binary --full-index --no-ext-diff --no-renames baseCommit head --` всего дерева, не только module.js. snapshot — regular защищённый blob governance/decisions/L2-R-NNNN.json на том же protected commit. Он опубликован владельцем ДО merge и его канонический digest равен afterDigest. В нём нет самоссылки на commit собственного акта. Дельта, head или digest поменялись — требуется новая точная запись.

Реальный L2-путь: approval-channel --out TMP → cli.js check --base доверенный-before --base-digest beforeDigest --approval-trust TMP --report FILE → cli.js snapshot --out FILE → сверка акта → cli.js check --base ОПУБЛИКОВАННЫЙ-owner-snapshot --base-digest afterDigest --approval-trust TMP --report FILE. Первый rc1 допустим только при измеренном minimumLevel=L2 и ошибках, целиком принадлежащих baseline.findings полного отчёта. Любая посторонняя ошибка остаётся отказом. Последний check обязан иметь rc0, baselineStatus=PASS, requiredModelGate=PASS и пустой incompatibleContracts. Самогенерированный candidate snapshot baseline-разрешением не становится; baseline PASS не заменяется фразой accept.

Внешний шов существующего pre_judge:

```text
bash scripts/pre_judge.sh architecture-prepare --repo H --project P --repository OWNER/REPO --pr N --head SHA40
bash scripts/pre_judge.sh architecture-verdict --repo H --project P --repository OWNER/REPO --pr N --head SHA40 --file H/verdicts/critic/architecture-N-SHA40.md --critic-session ID
```

H — собственная копия судьи/установка харнесса; P — собственная копия внешнего объекта на wip/NNN/critic с эффективным профилем setup. NNN получается из единственного COMPLIOR-NNN заголовка PR, не из номера PR. Привязка суда — repository/pr/head; подготовка сверяет живой PR и HEAD P, выдаёт REPOSITORY/PR/OBJECT и запускает штатный setup 229. Материализация использует штатный verdict и настоящий models_actual --bind/check_sud_model. Обычные prepare/setup/verdict/archive сохраняются. Helper — внутренняя реализация pre_judge, не альтернативная публичная дверь.

Спавн проходит прежний spawn-guard → zamok --sudit: для явно предъявленного внешнего triple общий resolver проверяет тот же PR/head и внешнее дерево вместо поиска SHA в харнессе; только этот адресный D9-случай заменяется. Замок, closure, риск/порядок, модели, счёт START/RELEASE и источник владельца workflow остаются прежними; в START сохраняется внешний OBJECT и координаты repository/pr, не SHA носителя вердикта. Committed architecture-N-head с автором critic и теми же роль/session/OBJECT признаётся прежним verifier освобождения. СУД исключение R-NNNN — только транспорт разового слова, НЕ способ снять отказ замка или owner-проверку. Никакого PROCESS-подобного bypass нового типа.

## Инварианты

И1. L2 сливается только с точной защищённой записью и опубликованным snapshot по §Источник. Нет файла → L2_OWNER_APPROVAL_REQUIRED; нет единственной совпавшей записи или неверная связь → L2_OWNER_APPROVAL_BINDING_MISMATCH; неконформная запись → L2_OWNER_APPROVAL_INVALID. Каждый rc1 без merge. Запись в самом PR/его checkout/body/чате не открывает дверь; L3 остаётся L3_OWNER_APPROVAL_REQUIRED, в том числе с L2-актом.

И2. Внешний объект проходит преддверие, штатный setup, обычный предметный спавн и материализацию без обхода. Наличие external SHA в Git харнесса не требуется и не доказывает repo/PR. Неверный PR/head/checkout → EXTERNAL_OBJECT_MISMATCH; несвязанная модель/сессия/OBJECT → прежний trace-отказ. Форма 252 расширяется ровно до фаза=L1|L2 и исключение=нет|SANKCIJA-[A-Za-z0-9._-]+|R-[0-9]{4}; фаза совпадает с проверенным путём и измеренным уровнем. L2-фаза не открывает L1-путь. Прочие поля/позиции/повторы/UTF-8/режим blob не расширяются.

И3. Неизменённая architecture_actors_252 остаётся зелёной на production 260. Расширение находится на явном L2-входе; прежние L1 и L2/L3-без-разрешения сохраняют исходные исходы. Ни тестовый fake-npm, ни выбор существующего L1-пути не объявляются проверкой реального L2 checker.

И4. Три попарно различных актора, critic accept на точном head, строгая полная назначенная модель, происхождение evidence, все страницы check-runs, architecture/github-actions, чистый checkout head, финальный baseline PASS и ровно один --match-head-commit не ослабляются. Отказ не меняет refs/индекс/файлы архитектуры и доказательств. Нечем проверить → rc2 DOOR_INFRA_ERROR, не разрешение и не поимка стаба.

И5. Любой красный/неоконченный check-run на head, включая integrity/FILES.sha256, запрещает merge даже при owner-акте и critic accept. Прочитана только первая страница или взят другой head — не доказательство зелёного CI. Изначальный #63 с красным FILES.sha256 не может быть слит этим контрактом.

И6. Батарея строит собственные Git-миры и контролируемый protected main; expected rc/reason/head/снимки живут в памяти ДО субъекта. Пин BASE отсутствует → rc2 NOT_IMPLEMENTED. Честная модель, мутации и production проходят один публичный CLI. Контрпример конформен документированной грамматике и инвариантен к замене значений при сохранении отношений; ошибка инструмента не предметная краснота. Будущая своя версия/чужой frozen не меняют результат.

## Приёмочный критерий

B = `bash fixtures/workshop_project/architecture_door_260/red_architecture_260.sh`. Каталог, адресные мутации и честные соседи — в исполняемом коде, не frozen-перечень примеров. Тяжёлые команды идут соло при load1<24 и диске<85%; scratch под собственным TMPDIR удаляется в finally.

- Дано модель; когда B --model; тогда rc0 FAILURES 0. Дано адресные мутации; когда B --stabs; тогда rc0, каждое NAMED_RED True и HONEST_NEIGHBOR True. Неверный rc/случайная ошибка не засчитываются.
- Дано BASE без production 260; когда B --repo .; тогда rc1 RED на объявленных новых входах: L2 получает EVIDENCE_ARGUMENT_INVALID rc1, R-исключение — CRITIC_VERDICT_INVALID rc1, внешние формы — первую строку stderr «использование:» и rc2 прежнего pre_judge. Это наблюдаемые старые отказы, не реализация новых инвариантов. После implementer эта же команда → rc0 FAILURES 0: целевые rc и точные предметные причины И1–И2 проверяются клетками по ожиданиям CELLS, а не заменяются наблюдаемой диагностикой BASE.
- `bash fixtures/workshop_project/architecture_door_260/red_architecture_260.sh --repo . --case l2-owner` → красная: RED
- Правило: B --catalog; B --sintaksis; `python3 -B fixtures/workshop_project/architecture_door_260/context.py`; `bash scripts/check_spec_ready.sh . contracts/260-dver-arhitektury-l2-vneshnij-objekt.md`; `bash scripts/check_provodka.sh --grammar . contracts/260-dver-arhitektury-l2-vneshnij-objekt.md`; `bash scripts/check_threat_model.sh . contracts/260-dver-arhitektury-l2-vneshnij-objekt.md`; `bash scripts/check_precision_gate.sh . contracts/260-dver-arhitektury-l2-vneshnij-objekt.md` — каждый rc0.
- Дано прежняя поставка; когда `bash fixtures/workshop_project/architecture_actors_252/red_actors_252.sh --repo .`; тогда rc0 FAILURES 0; та же команда после реализации 260 также rc0. Семья не мигрируется и не переписывается.
- Дано реальный checker #63 и его зависимости; когда `python3 -B fixtures/workshop_project/architecture_door_260/real_checker.py --repo /tmp/dev-harness-verify/orch/arch63/repo`; тогда rc0 только при воспроизведённых initial rc1/L2/moduleBoundaries, snapshot rc0 и final rc0/baseline PASS на внешне поданном контрольном snapshot. Это проверка API/достижимости checker, НЕ живой акт владельца и НЕ merge #63.
- Дано полный лист; когда `bash scripts/check_sdacha.sh . contracts/260-dver-arhitektury-l2-vneshnij-objekt.md --run`; тогда rc0. pre_critic запускает orchestrator на закоммиченном кандидате.
- Дано реализация; обычное admission-событие critic с external triple проходит настоящий zamok --sudit и пишет внешний OBJECT в START; тот же вход с чужим head отказывает до START; committed architecture-вердикт даёт RELEASE verdikt_zakommiten. Эту часть производственного маршрута независимо предъявляют adversary/reviewer на CLI двери и живой трассе, без настоящего task-спавна из авторской батареи. До done обязательны CI-step check:architecture-door-260-family-selftest (B --repo ., --model, --stabs, --catalog, --sintaksis, context.py), gen_ci_steps --check, полный check_provodka и оба accept на одном OBJECT. CI-проводка не подменяет живой ruleset.

## Модель угроз

ЗАЩИЩАЕТ:
- От повторного использования чужого/устаревшего разрешения, подмены его кандидатом и SHA-самоссылки: защищённый отдельный носитель, схема и полная привязка акта.
- От самосуда, подмены OBJECT/фазы/исключения и декларативной модели: штатные судейские двери, независимые акторы и реальная trace-проверка.
- От обхода baseline/красного CI: исходная L2-классификация, финальный PASS на опубликованном snapshot, все страницы CI и head-pinned merge.
- От пусто-зелёной батареи: непустой каталог, истинные Git-эффекты, адресная краснота, честные соседи и immutable BASE.

НЕ ЗАЩИЩАЕТ:
- От компрометации owner-канала protected main, подмены Git/PATH/gh/checker или same-uid вмешательства: TCB станции/правила GitHub; ловец владелец, CI и независимый reviewer. Имя автора Git не является криптографическим удостоверением владельца.
- От бессодержательного accept и семантической ошибки модели: critic, архитектурный обзор и владелец; synthetic GitHub не доказывает живой ruleset или полномочия оператора.
- От актуализации модели после head: match-head запрещает слияние сменившегося head; новый акт/суд — обычный повтор на новом объекте. Продуктовые pin/adoption и L3-публикация — отдельные существующие маршруты.

## Зоны и исполнение

ЗОНА architect: contracts/260-dver-arhitektury-l2-vneshnij-objekt.md fixtures/workshop_project/architecture_door_260/
ЗОНА implementer: scripts/merge_architecture_pr.sh scripts/architecture_l2.py scripts/architecture_l2.schema.json config/architecture_l2.schema.json scripts/architecture_object.py scripts/pre_judge.sh scripts/zamok_predmeta.sh
ЗОНА orchestrator: registry/ci-steps.tsv registry/ci-zamery.tsv .github/workflows/ci.yml
ЗОНА critic: verdicts/critic/
ЗОНА adversary: verdicts/adversary/
ЗОНА reviewer: verdicts/review/

Порядок: architect → critic → owner-решение пересечений/план → freeze → implementer → CI orchestrator → adversary → reviewer → main/done. Source акта и owner-snapshot публикует owner-канал архитектуры отдельным защищённым коммитом; автор 260 туда не пишет. Production и старые семьи авторская пачка не меняет.

<!-- BEGIN FROZEN CENSUS -->
ПЕРЕСЕЧЕНИЕ architect: contracts/260-dver-arhitektury-l2-vneshnij-objekt.md — 993 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/architecture_door_260/ — 054 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/architecture_door_260/ — 055 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/architecture_door_260/ — 105 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: config/architecture_l2.schema.json — 002 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: config/architecture_l2.schema.json — 003 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/merge_architecture_pr.sh — 186 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/merge_architecture_pr.sh — 252 только явный L2 и внешняя фаза/исключение; прочие обязательства 252 сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/pre_judge.sh — 071 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/pre_judge.sh — 140 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/pre_judge.sh — 171 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/pre_judge.sh — 172 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/pre_judge.sh — 185 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/pre_judge.sh — 206 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/pre_judge.sh — 229 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/pre_judge.sh — 232 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/pre_judge.sh — 235 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 140 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 154 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 167 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 171 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 180 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 199 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 208 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 211 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 229 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 233 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 234 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 235 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 239 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 246 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 258 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 002 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 003 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 004 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 005 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 006 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 007 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 008 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 011 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 015 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 016 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 020 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 021 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 027 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 036 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 038 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 039 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 040 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 043 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 045 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 057 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 058 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 059 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 060 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 062 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 063 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 070 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 071 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 072 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 078 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 083 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 084 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 087 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 090 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 092 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 093 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 094 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 095 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 099 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 100 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 109 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 110 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 112 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 114 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 140 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 141 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 142 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 145 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 146 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 147 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 148 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 149 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 153 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 154 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 157 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 158 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 159 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 163 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 166 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 167 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 168 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 169 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 170 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 171 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 172 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 173 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 174 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 175 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 177 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 178 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 181 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 182 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 184 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 185 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 186 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 187 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 188 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 189 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 190 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 191 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 192 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 193 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 195 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 196 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 197 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 198 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 199 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 200 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 201 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 203 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 204 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 205 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 206 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 207 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 208 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 209 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 210 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 211 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 212 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 217 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 218 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 219 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 221 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 222 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 223 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 224 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 226 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 227 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 228 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 229 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 231 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 232 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 233 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 234 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 235 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 236 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 238 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 239 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 241 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 242 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 243 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 244 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 245 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 246 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 247 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 248 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 249 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 250 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 251 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 252 только явный L2 и внешняя фаза/исключение; прочие обязательства 252 сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 254 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 255 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 256 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 257 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 258 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 259 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 994 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 995 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 996 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 997 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 998 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 083 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 084 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 087 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 090 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 092 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 093 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 094 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 095 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 103 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 110 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 112 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 113 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 114 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 140 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 141 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 142 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 143 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 145 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 146 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 147 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 148 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 149 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 153 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 154 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 157 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 158 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 159 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 163 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 166 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 167 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 168 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 169 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 170 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 171 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 172 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 173 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 174 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 175 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 177 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 178 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 181 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 182 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 184 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 185 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 186 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 187 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 188 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 189 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 190 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 191 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 192 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 193 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 195 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 196 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 197 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 198 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 199 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 200 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 201 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 203 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 204 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 205 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 206 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 207 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 208 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 209 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 210 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 211 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 212 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 217 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 218 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 219 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 221 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 222 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 223 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 224 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 226 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 227 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 228 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 229 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 231 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 232 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 233 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 234 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 235 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 236 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 238 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 239 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 241 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 242 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 243 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 244 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 245 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 246 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 247 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 248 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 249 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 250 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 251 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 252 только явный L2 и внешняя фаза/исключение; прочие обязательства 252 сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 254 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 255 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 256 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 257 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 258 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 259 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 994 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 995 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 996 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 997 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 998 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 114 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 140 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 141 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 142 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 143 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 145 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 146 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 147 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 148 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 149 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 153 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 154 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 157 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 158 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 159 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 163 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 166 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 167 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 168 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 169 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 170 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 171 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 172 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 173 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 174 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 175 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 177 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 178 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 181 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 182 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 184 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 185 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 186 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 187 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 188 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 189 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 190 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 191 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 192 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 193 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 195 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 196 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 197 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 198 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 199 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 200 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 201 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 203 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 204 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 205 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 206 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 207 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 208 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 209 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 210 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 211 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 212 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 217 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 218 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 219 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 221 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 222 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 223 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 224 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 226 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 227 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 228 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 229 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 231 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 232 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 233 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 234 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 235 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 236 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 238 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 239 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 241 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 242 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 243 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 244 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 245 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 246 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 247 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 248 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 249 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 250 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 251 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 252 только явный L2 и внешняя фаза/исключение; прочие обязательства 252 сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 254 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 255 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 256 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 257 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 258 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 259 только предмет 260; остальные обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 995 только предмет 260; остальные обязательства сохраняются
<!-- END FROZEN CENSUS -->

## ПРОВОДКА

ПРОВОДКА:
- guard=scripts/merge_architecture_pr.sh
- guard=scripts/pre_judge.sh
- guard=scripts/zamok_predmeta.sh

ПРОВОДКА-ЭНФОРСМЕНТ: расширяются существующие guard-двери и транспорт уже действующей нормы 186/188. Новая роль, новый судейский журнал и общий bypass не вводятся. До done orchestrator подключает собственную строку CI; grammar-only не выдаётся за полную проводку.

## Предпосылки и уставные запросы

ПРЕДПОСЫЛКИ:
- setting protected main архитектуры: owner-канал один публикует architecture-merges.json и L2-R-NNNN.json; хозяин владелец/консультант. Записей такого формата сейчас нет; их отсутствие — именованный отказ, не фиктивный пример допуска.
- setting локальный внешний judge clone: эффективный профиль для setup 229, собственная ветка critic, Node и зависимости реального checker; готовит orchestrator перед судом, не правит модель ради среды.

Уставный запрос owner-каналу: заменить в roles/architecture-steward.md §L2 фразу «L2 ты не сливаешь никогда — решение и снимок ведёт владелец» на «Автор L2 не сливает PR; владелец публикует точный акт и snapshot, станционный оркестратор сливает только через дверь 260 после внешнего critic accept и зелёного CI». В roles/orchestrator.md расширить адресную норму двери L1 до «L1/L2 через merge_architecture_pr.sh; L2 только по защищённому акту, внешний суд только через pre_judge architecture-prepare/architecture-verdict и обычный spawn-guard». В roles/critic.md адресно добавить внешний tuple и отдельный носитель вердикта в харнессе. Производные роли генерирует штатный генератор после owner-коммита. Текст — предложение, РАЗРЕШИЛ-ВЛАДЕЛЕЦ здесь не утверждается; AGENTS.md не меняется.

## Запрос строки плана

Owner-каналу: `260\t3\tдо V-2\t-\tcb6cd5366\tautonomy` (TAB вместо показанных escape): дверь L2 и внешнего архитектурного суда по R-1126, зависимость — действующие 252/186/172/229. registry/plan.tsv и ROADMAP в этой пачке не меняются; источник строки после owner-решения уточняет его писатель, не architect.

## Незаполненные требования:
- Решения owner по адресной замене frozen L2-обязательства и уставным текстам.
- Строка плана.
- Freeze.
- Production.
- Защищённая публикация конкретного акта.
- CI.
- Независимые суды реализации — названные последующие исполнители. Авторская модель не является разрешением живого #63.
