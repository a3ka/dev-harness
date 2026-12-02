# СДАЧА 238 — LAND-GENERATED, после реализации

B = bash fixtures/workshop_project/land_generated_238/red_land_generated_238.sh. Архитектор не меняет production, CI, роли, реестры либо общие журналы. --repo исполняет настоящий land_agent из названного дерева; модель и мутации — только одноразовые копии pinned-base d389b6eab445941c432e753652a4fac67b48fbe8. Ожидания HEAD/индекса/tracked-байтов и канонического результата находятся в памяти до субъекта. Git/lib_zones/генератор настоящие; инструментальная обёртка генератора передаёт настоящие --write/--check, инъецирует именованный отказ только на слитом входе и даёт commit-hook свидетельство порядка вычисления.

Для Syntax в независимом прогоне задан VALIDATE_STD_SHELLCHECK=/tmp/dev-harness-verify/sc/shellcheck-v0.11.0/shellcheck (настоящий shellcheck v0.11.0); на CI — стандартный bootstrap из существующей семьи 236. TMPDIR каждого Git-мира лежит рядом с его main, вне стерегомого дерева мира; все временные объекты внутри .lg-scratch своей копии и удаляются контекстным менеджером. Таблица ниже — исполняемые ожидания rc после реализации; check_sdacha --run сверяет фактические коды.

## Измерения

ДО реализации, база 9189f2a0d: B --repo . — rc 1, КЛЕТКИ 15 КРАСНЫХ 11 (исторический red-before; повторно не выдаётся за текущее состояние). ПОСЛЕ реализации, production 0fc7c44a79dc9f1da596c6525dabff621a9990e0: собственный B --repo . — rc 0, КЛЕТКИ 15 КРАСНЫХ 0, 8.40 с; B --model — rc 0, КЛЕТКИ 15 КРАСНЫХ 0, 10.28 с. B --stabs — rc 0, МУТАЦИИ 7 ЖИВЫХ 0, 34.01 с; каждый адресный вход и ordinary-контроль исполнен отдельно. B --catalog — rc 0, КЛЕТКИ 15 МУТАЦИИ 7 СВЯЗИ 11, 0.07 с; дополнительный AST-счёт проверяет декларацию LINKS независимо от исполнения мутантов. База модели неизменна после production.

B --sintaksis с shellcheck v0.11.0 — rc 0, 0.11 с. Исторический первый вызов без shellcheck дал честный rc 2 MISSING_SHELLCHECK; отсутствие инструмента не засчитано предметной краснотой.

Собственный python3 -B fixtures/workshop_project/land_generated_238/context.py — rc 0, ИСТОЧНИКИ 128 ДЕКЛАРАЦИИ 73, 0.74 с. Проверяется точное равенство объявленных множеств source.json и контракта, включая лишние строки; снимок не обновлялся.

Собственные двери ПОСЛЕ реализации: VALIDATE_STD_SHELLCHECK задан как выше; bash scripts/check_sdacha.sh . contracts/238-land-generated.md --run — rc 0, «СДАЧА: лист зелёный (двери=11 карта=17/17 дельта=0)», 91.38 с; bash scripts/pre_critic.sh --repo . contracts/238-land-generated.md — rc 0, «КРИТИК: дверь зелёная», 119.03 с; bash scripts/check_precision_gate.sh . contracts/238-land-generated.md — rc 0, «OK», 18.35 с; bash scripts/check_provodka.sh --grammar . contracts/238-land-generated.md — rc 0, 0.09 с. Все строки дверей листа исполнены, ожидаемые и фактические rc совпали; карта — 17/17. Source(done) без sourceCanon — именованный штатный пропуск, не содержательная сверка продуктовых источников. Production, CI и заморозка в этой пачке не менялись.

## Двери

- Syntax · bash fixtures/workshop_project/land_generated_238/red_land_generated_238.sh --sintaksis · 0 · 0
- Catalog · bash fixtures/workshop_project/land_generated_238/red_land_generated_238.sh --catalog · 0 · 0
- Model · bash fixtures/workshop_project/land_generated_238/red_land_generated_238.sh --model · 0 · 0
- Mutations · bash fixtures/workshop_project/land_generated_238/red_land_generated_238.sh --stabs · 0 · 0
- Repo · bash fixtures/workshop_project/land_generated_238/red_land_generated_238.sh --repo . · 0 · 0
- Context · fixtures/workshop_project/land_generated_238/context.py · 0 · 0
- Precision · bash scripts/check_precision_gate.sh . contracts/238-land-generated.md · 0 · 0
- Spec · bash scripts/check_spec_ready.sh . contracts/238-land-generated.md · 0 · 0
- Provodka · bash scripts/check_provodka.sh . contracts/238-land-generated.md · 0 · 0
- Source · bash scripts/check_project_sources.sh --repo . --contract contracts/238-land-generated.md --stage done · 0 · 0
- Precritic · bash scripts/pre_critic.sh --repo . contracts/238-land-generated.md · 0 · 0

## Карта классов

- К-01 · чисто · вход: исполняемые двери листа, ПРОВОДКА --grammar, текущая грамматика scripts/lib_karta_sdachi.sh через штатный check_sdacha · - · -
- К-02 · чисто · вход: R-0429/m3489, полный файл задания, один список с единственным ci.yml, без расширения на .omp или 167 · - · -
- К-03 · чисто · вход: 016/018/022/065/069/167/236 и snapshot; identity/frozen/sanctions, первый родитель main и отдельный push сохраняются · - · -
- К-04 · чисто · вход: OWN и 73 точные декларации source.json; architect только контракт и собственная семья, implementer только land_agent, CI только orchestrator · - · -
- К-05 · чисто · вход: B --repo/--model/--stabs/--catalog/--sintaksis; исторический red-before 15/11 отделён от текущего Repo 15/0 с целевым rc 0 · - · -
- К-06 · чисто · вход: MISSING_SHELLCHECK, MODEL_ANCHOR_CHANGED, SUBJECT_UNAVAILABLE дают rc 2, а не адресную красноту; генераторный отказ инъецируется только после реальной команды · - · -
- К-07 · чисто · вход: настоящая дверь pinned-base с локальной модельной ветвью; настоящий Git/lib_zones/генератор; --repo не подменяется моделью · - · -
- К-08 · чисто · вход: LINKS/CONTROLS в probe.py и B --stabs; каждый различающий вход проверяется отдельно, на каждом мутанте прежние контроли зелены · - · -
- К-09 · чисто · вход: generated-only/mixed/registry/manual/list/write/check/порядок commit и положительные ordinary/санкции/комментарий/будущие теги · - · -
- К-10 · чисто · вход: Git NUL plumbing, rc и прежняя причина, полный порядок родителей/identity, самостоятельный второй абзац TRACE, полные canonical bytes, снимок индекса/дерева · - · -
- К-11 · чисто · вход: files_before/index_before/tree_before/expected_ci до execute; source.json и BASE до кандидата, отдельный ожидаемый TRACE из одного примитива · - · -
- К-12 · чисто · вход: Git plumbing, настоящий gen_ci_steps --check, ast.parse/bash -n/shellcheck; YAML не разбирается самописными предикатами · - · -
- К-13 · н/п · credentials/секреты/сетевой протокол продукта не меняются; gh pr list честно недоступен без remote собственной копии, интегратор повторяет live-сверку · - · -
- К-14 · чисто · вход: ordinary clean merge/identity/sanctions/frozen на каждом мутанте; честный комментарий реестра не меняет generated-результат · - · -
- К-15 · чисто · вход: --catalog и AST 15/7/11; snapshot census 128/73, точная сверка деклараций context.py · - · -
- К-16 · чисто · вход: рисковый класс — безопасность main; named НЕ ЗАЩИЩАЕТ с ловцами, И5 ограничен ветвью конфликтной резолюции, прежний post-merge frozen не скрыт · - · -
- К-17 · н/п · станционный Git-процесс без объявленной модели 188; новых продуктовых writers/scope_id нет · - · -

## Заявка CI для orchestrator

После реализации оркестратор измеряет полный шаг и добавляет check:land-generated-238-family-selftest в registry/ci-steps.tsv и его фактический замер в registry/ci-zamery.tsv; вызывает gen_ci_steps --write/--check. Исполняемая команда шага: B --catalog && B --sintaksis && B --repo . && B --model && B --stabs (B раскрывается в полный bash-путь из шапки). Syntax требует настоящего shellcheck; bootstrap v0.11.0 по существующему шагу 236, не stub. Прежняя Red-before строка переведена в Repo с целевым rc 0 как батарейное обслуживание без смены обязательств 229. Чужие шаги не меняются; вес/замер не выдумывается до полного прогона реализованного subject.

## Рефлексия

Кандидат наблюдения для main-журнала, без номера/правки общего файла в wip: неполный reader-preview census может провоцировать ручное достраивание пересечений по памяти. Здесь такой набор вернула точная сверка; закрыто чтением JSON declarations целиком и равенством множеств (лишнее тоже отказ), не дополнительной прозой. Класс — конструкция авторского контроля, цена — один локальный отказ Context. Общий NABLIUDENIA_ARCHITECT.md вне зоны, запись разрешена только из main оркестратором.

Кандидат наблюдения текущей пачки, без номера/правки main-журнала: исполняемая дверь с историческим ожидаемым rc 1 после реализации становится ложнокрасной для check_sdacha/pre_critic. Закрыто разделением исторического red-before и текущей Repo-двери rc 0; инварианты, клетки и стабы не изменены. Класс — процедура перехода сдачи после реализации; цена — отдельная исправительная пачка листа.
