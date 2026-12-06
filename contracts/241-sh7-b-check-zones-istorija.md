# Контракт 241 — SH-7 дверь B: историческая «вне зоны» в предупреждение

ПРОДУКТ: станция
КЛАСС ЗАДАЧИ: кодовый
КЛАСС РИСКА: обычный — не меняет авторизацию свежей работы, права продукта, деньги, ПД/health и юридические действия; понижается только повторный аудит принятой истории по R-0589. Один reviewer на итоговый OBJECT PR.
АРХИТЕКТУРА: не применимо — станционный аудит Git, продуктовая модель 188 не объявлена.
СДАЧА: fixtures/workshop_project/sh7_b_check_zones_241/SDACHA.md
КОНТЕКСТ: fixtures/workshop_project/sh7_b_check_zones_241/source.json — immutable frozen-источники соседей и их побайтные ЗОНА-строки для проверки совместимости.

## Предмет и основание

R-0589, V-0175, слово владельца 05.12.2026 дословно: «одобряю понижение дверей B и A (в порядке B → A, с удалением их старых батарей по одному PR на дверь); вариант C не трогаем — жёсткий кап кругов остаётся за владельцем».

Измерение станции, не повторный прогон автора: в 12.50 PR #1158 legkij/obshchij отказали «коммит вне зоны: orchestrator fd81f057 registry/contracts.tsv» из уже влитой истории; предмет 122 застрял. Одна историческая запись красит последующие окна. Предел Ш-7 по замеру 25.11: коды отказов замка 28→≤20, scripts 53 756→≤51 252 строк, fixtures 1 160 115→≤799 671. Этот предмет не добавляет кодов отказа замка и не расширяет другие двери.

Меняется только тяжесть результата «коммит вне зоны» для уже принятой истории check_zones.sh. Собственная свежая работа, check_staged.sh (дверь A), freeze_contract.sh (вариант C), семь отказов ядра О-1…О-7, устав и реестр заморозок сохраняются. По ADR docs/owner/adr/2026-11-21-plan-fable.md §2–3 production и замена старых клеток идут одним PR; frozen-тексты не правятся, перечень заменяемых строк переносится в описание PR. Наблюдение предупреждений — две недели; пропущенный реальный вред — основание владельцу вернуть отказ, не автоматическая амнистия.

## Существующее

| Уже существует | Переиспользование, граница доказательства |
| --- | --- |
| scripts/check_zones.sh bad(), zones_replay(), batched author/path streams | Один сбор решений и воспроизведение в full/--incr; меняется только тяжесть конкретного исторического решения, не источники путей, авторов и окон. |
| scripts/lib_zones.sh zones_load, delivery_main_cached, delivery_main_sha | Единственный читатель frozen-зон; существующее полномочие принятой истории — живой origin/main, не tracking-ref, время или местный HEAD. |
| scripts/check_staged.sh, mint 031; registry/owner-overrides.tsv и scripts/lib_owner.sh | Свежий staged-набор и mint-признание продолжают судиться прежними правилами. Owner-исключения не расширяются. |
| scripts/run_ci_lane.sh:94–107 и .github/workflows/ci.yml, шаг check:zones | Трубы CLI уже попадают в журнал GitHub Actions. Запись предупреждения — стандартная workflow-аннотация ::warning:: в stdout этого существующего шага, без нового журнала и формата учёта. |
| fixtures/check_zones/_repo.sh и семья remont_dverej_181 | Собственные настоящие Git-миры, именованные диагнозы, in-memory ожидания до субъекта, модель только в disposable installation; режимы и форма листа сдачи повторяют существующую семью. |
| source.json и context.py этой семьи | Снимок высших живых frozen при проектировании; постоянная проверка читает закреплённые commit/blob, не будущие refs установки как оракул. |

Уточнение разведки по дереву: check_zones.sh:1389–1391 — комментарий профильного пути и ветка mint-признания, не отдельная проверка своего свежего коммита. Сейчас весь диапазон отказывает одинаково; различение принятого и свежего вводится ниже через уже существующее полномочие 236. Без такого различения добавление разрешённого HEAD превращало бы свой предыдущий непринятый коммит в «историю».

Обещание: повторный исторический выход из зоны не блокирует CI и остаётся видимым; наблюдение — rc, обе трубы, сохранность Git/файлов и эффект --incr. Затронутые frozen-обязательства и старые клетки перечислены ниже; остальные остаются действующими. Н-39: адресные связи обманок задаёт только model.LINKS, не текст контракта.

## Замена frozen-обязательств

Перечень для описания PR по ADR §2–3. Заменяется ТОЛЬКО обязательность отказа «коммит вне зоны» для принятой истории (И2); для свежего входа и всех иных причин прежнее обязательство сохраняется. Запрет редактирования старых клеток заменяется только для ветвей следующего раздела. Frozen-тексты не изменяются.

| Frozen-источник | Контракт:строки → И2 |
| --- | --- |
| frozen/contracts/003/6 | contracts/003-skills-metta-adaptacija.md:116-120,211-214 |
| frozen/contracts/012/3 | contracts/012-izoljacija-progonov.md:166-167 |
| frozen/contracts/013/3 | contracts/013-processnye-artefakty-i-schet-krugov.md:141-143,147-149,180-181 |
| frozen/contracts/021/2 | contracts/021-sud-okna-svoej-vetki.md:117-124 |
| frozen/contracts/023/1 | contracts/023-rezervacija-nomera-dver-po-tegu.md:244-248 |
| frozen/contracts/031/4 | contracts/031-strazh-semejstvo-mint-i-bazlajn.md:111-116,224-229 |
| frozen/contracts/036/4 | contracts/036-spec-tochnost-prefriz-gejt.md:288-289,302-307 |
| frozen/contracts/040/2 | contracts/040-batching-git-vyzovov.md:221-225,399 |
| frozen/contracts/047/2 | contracts/047-blizhnec-priznanija-chernovika-check-zones.md:92-95,100-102,177 |
| frozen/contracts/049/1 | contracts/049-dver-minta-zamena-na-frozen.md:61-71,78-79,169 |
| frozen/contracts/073/1 | contracts/073-get-zon-na-merge-head.md:71-77 |
| frozen/contracts/177/1 | contracts/177-zones-proektnyj-reestr.md:34 |

## Замена старых клеток

Проверка кода не подтвердила отдельной старой клетки с опубликованным нарушителем: _repo.sh не создаёт origin, а mint-toy публикует основание ДО нарушающего коммита. Эти входы остаются свежими по И1. Поэтому удалять смешанные семьи нельзя; implementer заменяет их прежнее безусловное предъявление разделяющей парой в том же PR:

| Путь:клетка | Замена и сохранённый сосед |
| --- | --- |
| fixtures/check_zones/case_kommit_vne_zony.sh:20–22 | Существующий outside-коммит до публикации остаётся rc1 с прежним диагнозом. Публикация этого же SHA в собственный bare origin/main даёт rc0 + предупреждение и workflow-запись; следующий непринятый outside-коммит снова rc1 и остаётся финальной красной ветвью case-раннера. |
| fixtures/check_zones/case_dver_minta_priznanie.sh:RED (64–83) | Честный GREEN mint остаётся rc0. Непринятая НЕ-mint дельта остаётся rc1; та же дельта после публикации в toy origin/main — rc0 + историческое предупреждение с прежней mint-причиной и workflow-записью. Следующая свежая НЕ-mint дельта — финальный rc1 без подавления через \|\| true; проверки контролей должны сравнивать реальные rc. |

Это замена клеток двери B; ни scripts/check_staged.sh, ни его семья не меняются. Остальные case_dver_minta_*, case_konec_diapazona_done, parsing_hygiene/check_zones, zony_merge_head/073, check_zones_incr_207 и owner_overrides_228 сохраняются: их отрицательные входы не опубликованы в origin/main либо имеют иную причину. Source 047/049, запрещавший любое редактирование старых клеток, заменён R-0589 только для названных ветвей. Ни один старый красный вход не объявляется историческим только по возрасту или месту внутри окна.

## Frontier и выбор

A. Предупреждать о принятой истории с записью в существующем журнале CI; свежую работу по-прежнему отвергать. Выбрано: устраняет повторное красное #1158 без реестра амнистированных SHA, нового парсера зон и смены staged-двери.

B. Закрепить базовый коммит либо вести реестр признанных коммитов. Отвергнуто: очередная старая запись снова потребует учётного изменения, а предел окна способен спрятать иной отказ; это не устранение измеренного класса боли.

C. Ослабить все «вне зоны», оставив только pre-commit. Отвергнуто: теряется независимая проверка свежего коммита при импорте и CI. Простое «c != HEAD» имеет тот же дефект на собственной многокоммитной пачке.

Полнота frozen-реестра: выбран путь Б — будущие теги только installation не влияют на прежний мир; появление тегов на его origin без локальной доставки сохраняет прежний rc1 missing-remote. Путь А (fetch --tags перед судом) не выбран: он меняет refs/снимок судимого мира и потребовал бы другого оракула; 241 не меняет существующую дверь полноты.

## Инварианты

И1. Свежим считается каждый коммит действующего окна, для которого НЕ доказана достижимость из живого refs/heads/main на origin судимого репозитория. Свежесть не зависит от того, является ли коммит HEAD. Вне зоны — прежний rc1 и дословный прежний FAIL-диагноз с автором, SHA, путём и причиной. Непубликовавшийся origin, недоступный remote, отсутствующий локально объект или ошибка ancestry не дают исторического освобождения; прежнее поведение сохраняется, а не новый отказ пустого окна.

И2. Исторический коммит — достижимый из удостоверенного origin/main; основание снимается штатным delivery_main_cached один раз на корень. Если решение по нему — именно «коммит вне зоны», оно больше не увеличивает fails. В stderr самостоятельная строка начинается «ПРЕДУПРЕЖДЕНИЕ: КОММИТ_ВНЕ_ЗОНЫ_В_ИСТОРИИ », содержит прежний предметный диагноз и пояснение «соответствие исторического коммита зоне не является условием допуска; свежие коммиты проверяются прежним отказом». Та же запись передаётся стандартной workflow-командой ::warning:: в stdout существующего CI-шага check:zones; %, CR и LF экранируются по грамматике GitHub workflow commands. Без оставшихся отказов rc0. Предупреждение без записи не удовлетворяет результату.

И3. Смешанное окно сохраняет исторические предупреждения, но любой свежий выход вне зоны оставляет rc1. Нельзя вернуть rc0 до чтения зон/авторов/путей или выдавать освобождение всему окну. Окно без свежих проверяемых коммитов сохраняет прежнюю диагностику/сводку и прежние правила пустоты: законное пустое окно rc0 с прежним отчётом; shallow/недоступный реестр заморозок — прежний rc1 с причиной «реестр заморозок». --incr использует прежний кеш и продвигает его только при rc0.

И4. Не меняются грамматика/union frozen-зон, окна frozen..done, полнота batched-потоков, СПАСЕНО, процессные исключения, owner-overrides, mint-признание 031, проверка устава и О-1…О-7. Исторический отказ mint-признания остаётся вычисленным и названным, но его результат «коммит вне зоны» получает только тяжесть И2; свежий mint-отказ остаётся rc1. Иные причины не превращаются в предупреждения. Нет новых исключений по номерам, SHA боли, PR или identity. Проверяющий не меняет HEAD, refs, индекс и файлы субъекта; его прежний scratch и --incr-кеш не считаются продуктовой записью.

И5. Production и старые клетки этой двери заменяет implementer одним носителем; не удаляет целые смешанные семьи с проверками свежего, mint, устава и иных отказов. Orchestrator сохраняет check:zones, добавляет selftest новой семьи и замер своей строкой CI. Никаких правок frozen-текстов, двери A и капа C.

## Проверяемый шов и демаркация

Публичный bash scripts/check_zones.sh [--incr CACHE] ROOT, cwd=ROOT, и существующий журнал CI; не извлечение внутренних функций. Входы — настоящий Git DAG, annotated frozen-теги, штатная грамматика зон, собственный bare origin с управляемым main; путь/автор/номер и SHA не являются подсказкой ответа. Контрпример валиден при расхождении на таком входе, инвариантном к этим значениям; отсутствие runtime/закреплённого снимка — NOT_IMPLEMENTED rc2, не предметная краснота.

База контрольной installation — 56ba5572b6c842c3639d3873e9daf884d474ca21; прежний CLI даёт канон неизменяемой части труб. До кандидата проверка сохраняет в памяти полный старый результат, ожидаемую дельту И2, HEAD/refs/индекс/файлы и ожидаемый --incr-эффект. Только check_zones кандидата подставляется в эту installation; библиотеки закреплены, Git-миры имеют собственные origin. Контрольная модель не поставляется в scripts/. Будущие собственные/чужие frozen-теги только installation не меняют результат прежнего мира; честный свежий сосед остаётся отказом. Если те же будущие теги опубликованы на origin мира и отсутствуют локально, снимок его дерева/refs/индекса сохраняется, но реестр неполон: вместо прежней исторической зелени требуется существующий rc1 «реестр заморозок … missing-remote» с полными прежними трубами, без предупреждения И2. Это fail-closed И3, не обещание неизменности результата при изменённом origin.

## Приёмочный критерий

B = bash fixtures/workshop_project/sh7_b_check_zones_241/red_sh7_b_241.sh. Это сценарии, не утверждение исполненной зелени.

Дано production до 241; когда B --repo .; тогда rc1 с адресными RED исторических входов, а не runtime. Дано честный контроль; когда B --model; тогда rc0, KRASNYH 0: принятая история даёт предупреждение и запись, свежий вне зоны — прежний rc1, честный внутри зоны — rc0, пустое окно — прежний rc0, недоступный реестр — прежний rc1. Дано обманные стабы; когда B --stabs; тогда rc0, ZHIVYH 0, каждый красен своей связанной клеткой и сохраняет честного соседа.

Дано полный реестр и затем будущие собственный/чужой frozen-теги на bare origin без изменения локального снимка; когда B --origin-transition; тогда rc0: честная историческая модель FIRST 0 SECOND 1, свежий сосед FIRST 1 SECOND 1, оба SECOND имеют прежний missing-remote и неизменный Git/файловый эффект. B --model также исполняет эти входы; игнорирование неполноты и возврат rc0 после её диагноза различаются командами B --stabs.

- `bash fixtures/workshop_project/sh7_b_check_zones_241/red_sh7_b_241.sh --repo .` → красная: RED

Дано реализованный носитель; когда B --repo .; тогда rc0, KRASNYH 0. Правила формы: B --catalog и B --sintaksis → rc0; непустой уникальный каталог, compile Python без pycache и настоящий validate_std bash. Правило контекста: python3 -B fixtures/workshop_project/sh7_b_check_zones_241/context.py → rc0, источники и канон ПЕРЕСЕЧЕНИЕ совпадают. Генератор --snapshot/--write — авторский этап, не CI-освобождение live precision.

Правила сдачи: bash scripts/check_ceilings.sh .; bash scripts/check_spec_ready.sh . contracts/241-sh7-b-check-zones-istorija.md; bash scripts/check_provodka.sh . contracts/241-sh7-b-check-zones-istorija.md; bash scripts/check_precision_gate.sh . contracts/241-sh7-b-check-zones-istorija.md; bash scripts/check_sdacha.sh . contracts/241-sh7-b-check-zones-istorija.md --run → каждый rc0. pre_critic запускает только orchestrator.

Правило CI после реализации: check:sh7-b-zones-241-family-selftest исполняет B --repo ., B --stabs, B --catalog, B --sintaksis и context.py; все rc0. gen_ci_steps.sh --write и --check, check:zones и замер — orchestrator. После двух недель предупреждений orchestrator предъявляет владельцу записи реального вреда либо отсутствие зафиксированного вреда; это cognitive-only эксплуатационная оценка с ловцом reviewer, не обещание доказать отсутствие вреда тестом.

## Зоны и проводка

ЗОНА architect: contracts/241-sh7-b-check-zones-istorija.md fixtures/workshop_project/sh7_b_check_zones_241/
ЗОНА implementer: scripts/check_zones.sh fixtures/check_zones/case_kommit_vne_zony.sh fixtures/check_zones/case_dver_minta_priznanie.sh
ЗОНА orchestrator: registry/ci-steps.tsv registry/ci-zamery.tsv .github/workflows/ci.yml
ЗОНА critic: verdicts/critic/
ЗОНА reviewer: verdicts/review/

ПРОВОДКА:
- guard=scripts/check_zones.sh

ПРОВОДКА-ЭНФОРСМЕНТ: меняется тяжесть результата существующего CI-входа check:zones, не поведенческая норма роли. Новая семья подключается orchestrator отдельным CI-step в том же PR.

## Предпосылки

ПРЕДПОСЫЛКИ:
- setting Git, bash, Python3 с tarfile extraction filter, jq и стандартные Linux-утилиты доступны в station CI.
- setting VALIDATE_STD_SHELLCHECK указывает pinned shellcheck v0.11.0 из ops/server/validators.tsv.
- setting Для признания истории доступен живой origin/main и его объект локально; при отсутствии оснований прежний суд сохраняется. Новых secrets, variables и environments нет.

## Модель угроз

ЗАЩИЩАЕТ:
- От повторного блокирования принятой истории выходом из зоны и от беззаписного либо скрывающего смысл предупреждения.
- От понижения свежей многокоммитной работы, локальной подделки tracking-ref, смешанного окна и превращения недоступного реестра в пусто-зелёное.

НЕ ЗАЩИЩАЕТ:
- Подмена identity/удостоверенного origin или Git/runtime при общем uid; cognitive-only, ловцы — изоляция, check_staged и reviewer по диффу.
- Содержательное соблюдение зоны уже принятой истории: сознательно понижено R-0589; ловцы — журнал предупреждений, reviewer и решение владельца по двухнедельному наблюдению.
- Иные исторические классы отказа, staged-страж ветки A, кап кругов C и эксплуатационное наличие доступа к GitHub; ловцы — их действующие двери и отчёт orchestrator.

## Пересечения

ПЕРЕСЕЧЕНИЕ architect: contracts/241-sh7-b-check-zones-istorija.md — 993 дверь B 241
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/sh7_b_check_zones_241/ — 054 дверь B 241
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/sh7_b_check_zones_241/ — 055 дверь B 241
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/sh7_b_check_zones_241/ — 105 дверь B 241
ПЕРЕСЕЧЕНИЕ implementer: fixtures/check_zones/case_dver_minta_priznanie.sh — 002 дверь B 241
ПЕРЕСЕЧЕНИЕ implementer: fixtures/check_zones/case_dver_minta_priznanie.sh — 003 дверь B 241
ПЕРЕСЕЧЕНИЕ implementer: fixtures/check_zones/case_dver_minta_priznanie.sh — 011 дверь B 241
ПЕРЕСЕЧЕНИЕ implementer: fixtures/check_zones/case_dver_minta_priznanie.sh — 013 дверь B 241
ПЕРЕСЕЧЕНИЕ implementer: fixtures/check_zones/case_dver_minta_priznanie.sh — 021 дверь B 241
ПЕРЕСЕЧЕНИЕ implementer: fixtures/check_zones/case_dver_minta_priznanie.sh — 023 дверь B 241
ПЕРЕСЕЧЕНИЕ implementer: fixtures/check_zones/case_dver_minta_priznanie.sh — 031 дверь B 241
ПЕРЕСЕЧЕНИЕ implementer: fixtures/check_zones/case_dver_minta_priznanie.sh — 040 дверь B 241
ПЕРЕСЕЧЕНИЕ implementer: fixtures/check_zones/case_dver_minta_priznanie.sh — 047 дверь B 241
ПЕРЕСЕЧЕНИЕ implementer: fixtures/check_zones/case_kommit_vne_zony.sh — 002 дверь B 241
ПЕРЕСЕЧЕНИЕ implementer: fixtures/check_zones/case_kommit_vne_zony.sh — 003 дверь B 241
ПЕРЕСЕЧЕНИЕ implementer: fixtures/check_zones/case_kommit_vne_zony.sh — 011 дверь B 241
ПЕРЕСЕЧЕНИЕ implementer: fixtures/check_zones/case_kommit_vne_zony.sh — 013 дверь B 241
ПЕРЕСЕЧЕНИЕ implementer: fixtures/check_zones/case_kommit_vne_zony.sh — 021 дверь B 241
ПЕРЕСЕЧЕНИЕ implementer: fixtures/check_zones/case_kommit_vne_zony.sh — 023 дверь B 241
ПЕРЕСЕЧЕНИЕ implementer: fixtures/check_zones/case_kommit_vne_zony.sh — 040 дверь B 241
ПЕРЕСЕЧЕНИЕ implementer: fixtures/check_zones/case_kommit_vne_zony.sh — 047 дверь B 241
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_zones.sh — 002 дверь B 241
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_zones.sh — 003 дверь B 241
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_zones.sh — 013 дверь B 241
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_zones.sh — 016 дверь B 241
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_zones.sh — 021 дверь B 241
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_zones.sh — 023 дверь B 241
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_zones.sh — 031 дверь B 241
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_zones.sh — 040 дверь B 241
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_zones.sh — 047 дверь B 241
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_zones.sh — 049 дверь B 241
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_zones.sh — 073 дверь B 241
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_zones.sh — 083 дверь B 241
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_zones.sh — 086 дверь B 241
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_zones.sh — 177 дверь B 241
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_zones.sh — 184 дверь B 241
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_zones.sh — 207 дверь B 241
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_zones.sh — 228 дверь B 241
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_zones.sh — 236 дверь B 241
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_zones.sh — 996 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 002 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 003 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 004 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 005 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 006 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 007 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 008 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 011 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 015 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 016 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 020 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 021 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 027 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 036 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 038 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 039 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 040 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 043 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 045 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 057 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 058 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 059 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 060 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 062 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 063 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 070 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 071 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 072 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 078 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 083 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 084 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 087 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 090 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 092 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 093 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 094 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 095 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 099 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 100 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 109 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 110 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 112 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 114 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 140 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 141 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 142 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 145 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 146 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 147 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 148 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 149 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 153 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 154 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 157 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 158 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 159 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 163 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 166 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 167 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 168 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 169 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 170 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 171 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 172 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 173 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 174 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 175 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 177 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 178 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 181 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 182 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 184 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 185 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 186 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 187 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 188 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 189 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 190 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 191 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 192 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 193 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 195 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 196 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 197 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 198 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 199 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 200 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 201 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 203 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 204 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 205 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 206 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 207 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 208 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 209 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 210 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 211 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 212 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 217 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 218 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 219 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 221 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 222 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 223 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 224 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 226 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 227 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 228 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 229 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 231 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 232 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 233 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 234 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 235 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 236 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 238 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 239 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 994 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 995 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 996 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 997 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 998 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 083 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 084 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 087 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 090 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 092 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 093 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 094 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 095 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 103 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 110 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 112 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 113 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 114 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 140 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 141 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 142 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 143 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 145 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 146 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 147 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 148 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 149 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 153 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 154 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 157 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 158 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 159 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 163 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 166 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 167 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 168 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 169 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 170 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 171 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 172 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 173 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 174 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 175 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 177 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 178 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 181 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 182 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 184 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 185 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 186 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 187 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 188 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 189 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 190 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 191 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 192 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 193 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 195 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 196 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 197 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 198 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 199 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 200 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 201 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 203 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 204 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 205 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 206 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 207 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 208 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 209 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 210 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 211 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 212 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 217 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 218 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 219 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 221 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 222 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 223 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 224 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 226 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 227 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 228 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 229 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 231 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 232 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 233 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 234 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 235 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 236 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 238 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 239 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 994 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 995 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 996 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 997 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 998 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 114 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 140 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 141 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 142 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 143 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 145 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 146 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 147 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 148 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 149 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 153 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 154 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 157 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 158 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 159 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 163 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 166 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 167 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 168 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 169 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 170 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 171 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 172 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 173 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 174 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 175 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 177 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 178 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 181 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 182 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 184 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 185 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 186 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 187 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 188 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 189 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 190 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 191 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 192 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 193 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 195 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 196 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 197 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 198 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 199 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 200 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 201 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 203 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 204 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 205 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 206 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 207 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 208 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 209 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 210 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 211 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 212 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 217 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 218 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 219 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 221 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 222 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 223 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 224 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 226 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 227 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 228 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 229 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 231 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 232 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 233 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 234 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 235 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 236 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 238 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 239 дверь B 241
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 995 дверь B 241

## Незаполненные требования:
нет
