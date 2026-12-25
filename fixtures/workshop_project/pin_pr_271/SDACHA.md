# СДАЧА 271 — подготовка PIN-PR без права допуска

Шов: новая scripts/prepare_pin_pr_271.sh (prepare/compare), настоящие Git и Node в отдельных disposable мирах. Reference — честный контроль, НЕ оракул: ожидания rc/JSON/lock/refs/index/config/файлов фиксирует probe.world в памяти до субъекта. LINKS — единственная привязка обманок к различающим входам. Никаких обращений к живым продуктам и сети в постоянной батарее.

## Двери

- Model · bash fixtures/workshop_project/pin_pr_271/red_pin_pr_271.sh --model · 0 · 0
- Stabs · bash fixtures/workshop_project/pin_pr_271/red_pin_pr_271.sh --stabs · 0 · 0
- Stage · bash fixtures/workshop_project/pin_pr_271/red_pin_pr_271.sh --repo . --stage-check · 0 · 0
- Catalog · bash fixtures/workshop_project/pin_pr_271/red_pin_pr_271.sh --catalog · 0 · 0
- Syntax · bash fixtures/workshop_project/pin_pr_271/red_pin_pr_271.sh --sintaksis · 0 · 0
- Parsing-hygiene · bash fixtures/workshop_project/pin_pr_271/parsing_hygiene.sh --model · 0 · 0
- Context · bash fixtures/workshop_project/pin_pr_271/check_context.sh · 0 · 0
- Future-refs · bash fixtures/workshop_project/pin_pr_271/check_context.sh --future-refs · 0 · 0
- Spec · bash scripts/check_spec_ready.sh . contracts/271-pin-pr-podgotovka.md · 0 · 0
- Grammar · bash scripts/check_provodka.sh --grammar . contracts/271-pin-pr-podgotovka.md · 0 · 0
- Threat · bash scripts/check_threat_model.sh . contracts/271-pin-pr-podgotovka.md · 0 · 0
- Precision · bash scripts/check_precision_gate.sh . contracts/271-pin-pr-podgotovka.md · 0 · 0
- Prerequisites · bash scripts/check_predposylki.sh . contracts/271-pin-pr-podgotovka.md · 0 · 0
- Ceilings · bash scripts/check_ceilings.sh . · 0 · 0

## Карта классов

- К-01 · чисто · вход: перечисленные двери, verify.py и evidence.json с фактическими rc; pre_critic запускает orchestrator на закоммиченном OBJECT · - · -
- К-02 · чисто · вход: R-1319/V-0785, исходное задание и §Существующее/Frontier; Совет 6 и продуктовый перепин не выполняются · - · -
- К-03 · чисто · вход: immutable census235 в context.json, старые 186/187/188/226/252/256/260 и официальные побайтные проверки не редактируются · - · -
- К-04 · чисто · вход: зоны нового wrapper/module, fixtures и CI, intersections.txt; нет записи в чужие продукты, роли, frozen-тексты и реестры · - · -
- К-05 · чисто · вход: §Приёмочный критерий, явные ДО rc1 и ПОСЛЕ rc0 для одного --repo; raw ДО сохраняет verify.py · - · -
- К-06 · чисто · вход: отсутствующие Git/Node/runtime и таймаут дают NOT_IMPLEMENTED rc2; известное отсутствие production на BASE отдельно даёт RED MISSING_PRODUCTION rc1 · - · -
- К-07 · чисто · вход: ДО --repo --case revision-only rc1 MISSING_PRODUCTION; модель и ПОСЛЕ production дают GREEN клетки rc0 при rc1 субъекта; Node используется для отдельного канона digest И2 · - · -
- К-08 · чисто · вход: LINKS, CONTROL/NAMED_RED/HONEST_NEIGHBOR; version-only не принимается побайтно, push меняет собственный bare-origin, no-op merge виден trace2 · - · -
- К-09 · чисто · вход: CASES различает большие целые, произвольную длину/экспоненты, -0/0, математически равные разные литералы и JSON-типы; тот же литерал с иными внешними пробелами остаётся GREEN · - · -
- К-10 · чисто · вход: полный JSON/rc/stderr, ожидаемый lock, все файлы/refs/HEAD/index/config и remote, настоящие cmd_name; не grep по маркеру успеха · - · -
- К-11 · чисто · вход: независимые expected JSON/lock/байты до субъекта в памяти, hand-worked canonical bytes для DIGEST, неизменяемые commit:path/sha256 источников · - · -
- К-12 · чисто · вход: Git plumbing/trace2, json.loads и структурное сравнение с каноном вместо ручного парсера JSON; стандартные validate_std.sh и node --check · - · -
- К-13 · н/п · вход: команда без secret/credentials, сети и токенов; stdout ограничен полным ожидаемым JSON, stderr точной причиной · - · -
- К-14 · чисто · вход: bytes-identical/json-equivalent/prepare-equivalent-lock/prepare-no-files, пробелы и квадратные скобки в корнях каждого мира · - · -
- К-15 · чисто · вход: verify.py считает литералы CASES/LINKS через AST отдельно от runtime каталога и сверяет census непустой выборки с итогом прогонов · - · -
- К-16 · чисто · вход: §Модель угроз, admission=NOT_EVALUATED, неизменённые официальные двери; hostile same-uid/PATH и доверенность метаданных подготовкой не доказываются · - · -
- К-17 · н/п · вход: станционная CLI, не новая операция продукта; нет изменения writers/isolationKeys/semanticInvariant модели · - · -

## Дельта

Crit271a, OBJECT=44ab2345cb7dbdc61670979e36e693f2b235d3b2: Б-1/К-09, Б-2/К-07, Б-3/К-01 и совет о вложенном version. Двери и обязательства сверх этих блоков не добавлены; Ceilings исполняет уже заданный командный пакет.

- К-09 · канон/инструмент · bash fixtures/workshop_project/pin_pr_271/red_pin_pr_271.sh --model · 0 · 0
- К-07 · снятие · bash fixtures/workshop_project/pin_pr_271/red_pin_pr_271.sh --model --case revision-only · 0 · 0
- К-01 · канон/инструмент · bash fixtures/workshop_project/pin_pr_271/check_context.sh --future-refs · 0 · 0
- К-08 · клетка · bash fixtures/workshop_project/pin_pr_271/red_pin_pr_271.sh --stabs · 0 · 0

Б-1: json.loads сохраняет числовые токены отдельным типом JsonNumber без арифметики и округления; И4 явно выбирает литеральное числовое равенство, стандартная грамматика/диапазон JSON не сужаются. Исходная клетка Crit271a и соседи больших/малых/произвольных экспонент, гигантского целого, -0 и альтернативной записи предъявлены через публичный compare; разные математически равные записи здесь НЕ равны. Новые float-numbers/node-numbers красны на адресном большом целом; честные эквиваленты — тот же литерал с пробелами и json-equivalent. Канон digest не менялся.

Б-2: снято только противоречивое безусловное обещание RED revision-only; ДО-контекст и rc субъекта/батареи разделены. correction-before.json сохраняет старую приёмку и её противоречие фактическому GREEN модели; evidence.json сохраняет ДО production rc1 и GREEN модели rc0 при rc1 compare. Остальные строки приёмки явно называют уровень rc.

Б-3: вместо несуществующего Git-объекта предъявлены доступные источники 186/3 и 186/2 из frozen-снимка. Удаление только выбранной версии 186/3 даёт честного соседа с источником 186/2 и иным содержимым результата; переназначение 186/3 на существующий commit 186/2 красно тем же структурным require_snapshot, что проверяет основной контекст (CONTEXT_DRIFT). Неизменённый снимок и будущие собственный/чужой теги зелены; недоступная среда по-прежнему rc2.

Совет: manifest-nested-version меняет вложенное поле и поле внутри вложенного массива ИМЕННО исходного manifest; recursive-version красен здесь, верхний version остаётся честным зелёным соседом revision-only. Прежняя клетка другого файла переименована в other-file-version. Новый проверяющий код — только адресная клетка; снятие/граница ослабили бы И4, канон/форматный валидатор не доказывают исключение только верхнего поля.

ДО-выводы — correction-before.json; ПОСЛЕ и независимые числа CASES/LINKS — evidence.json. LINKS привязывает стабы по коду, текст контракта несёт только инварианты и rc-команды.

## Семантика Stage

Авторская Stage-дверь rc0 только при полном точном ДО-красном наборе из-за отсутствующего production либо при полном зелёном production. При наличии скрипта любой красный случай делает её rc1. Это не CI/done-обход: CI и ПОСЛЕ-приёмка используют обычный --repo . rc0. Сырые --repo . rc1 ДО и --model rc0 предъявляются отдельно в evidence.json; ни один отсутствующий исполняемый production не называется реализованным.

## Воспроизведение

python3 -B fixtures/workshop_project/pin_pr_271/verify.py — последовательный запуск назначенных команд, сохранение полного stdout/stderr/rc/cwd в evidence.json; runtime TMPDIR под собственной tmp/pin271, миры удаляются finally. Контекст не меняется от будущих refs. --future-refs проверяет реальный локальный clone и честный within-snapshot сосед. Доставка включает только контракт и собственную семью; production отсутствует намеренно до implementer.

## Рефлексия процесса для main-журнала

Без номера А и без записи общего журнала из wip: Architect271b снова получил detached HEAD при уже существующей назначенной ветке. git switch -c отказал; git switch выбрал существующую ветку. Цена: один отказ и дополнительный вызов. Источник: сырые выводы Architect271b. Класс: неоднозначная инструкция startup; ОТКРЫТО, повтор Architect271/270. Закрытие — однозначно сообщать detached/existing branch во входе; main может дописать журнал только своим main-коммитом.

## Исправление по Adv271a: К-01 и К-02

Контракт 271/1 и production не изменяются. К-03 остаётся у orchestrator.

К-01 — канон/инструмент и адресные клетки: настоящий canonical.cjs вычисляет digest в памяти до субъекта для индексных ключей, смеси со строками, границы 4294967294/4294967295, неиндексов 01/-1, вложенных объектов и объектов внутри массива. Object.fromEntries получает UTF-16-сортированный список, но JSON.stringify перечисляет индексные ключи первыми по числовому возрастанию; остальные — в отсортированном порядке. Полный ожидаемый lock проверяется, старый буквенный prepare остаётся честным соседом. utf16-digest и string-index-digest — отдельные исполняемые мутации только порядка ключей; числа и строки кодирует Node.

К-02 — клетки: post-checkout с rc0/rc1, core.hooksPath, core.fsmonitor, reference-transaction и post-index-change устанавливаются после создания чистого продукта. Любой вызов пишет hook-created.txt; успешная подготовка обязана оставить только изменённый lock, точный status, refs/HEAD/index/config и полный JSON. Наблюдатель и setup отключают hooks/fsmonitor в собственных вызовах Git, поэтому marker не создаётся измерением. Честный сосед — prepare без конфигурационных исполнителей.

Отдельный конформный отказ после создания ветки — lock 0444 при доступной для записи .git; способность процесса писать lock заранее проверяется и даёт NOT_IMPLEMENTED вместо ложной зелени. Ожидается PIN_INFRA rc2, пустой stdout и полное исходное состояние Git/refs/HEAD/index/config/файлов. Эталон откатывает ветку при ошибке; rollback-absent сохраняет ошибку и оставляет наблюдаемый остаток. hooks-enabled и fsmonitor-enabled запускают настоящий Git с соответствующей защитой снятой, не имитируют файл-маркер.

Новые предикаты: digest/rc/full-lock красит ошибочный порядок ключей; product-files/status — исполняемый хук; product-unchanged — отказ записи без rollback; infra-диагноз — реальная ошибка записи. Их честные эквиваленты: буквенные ключи, тот же чистый продукт без хука, отказ записи с rollback. Снятие/граница ослабили бы И1–И3; стандартный валидатор формата не доказывает отсутствие эффекта Git, поэтому здесь нужны поведенческие клетки.

Авторский воспроизводитель: python3 -B fixtures/workshop_project/pin_pr_271/correction_checks.py --implementation-patch /tmp/dev-harness-verify/arch271/0271-impl.patch. Патч — явный вход одноразового воспроизведения прежнего OBJECT, не зависимость постоянной батареи. Он применяется только в disposable клоне. correction-checks.json и evidence.json сохраняют сырые rc/stdout/stderr, Node-канон, точный ДО-набор, адресные отказы прежнего production и независимую AST-сверку каталога. SDACHA запускается отдельно в новом локальном клоне закоммиченного кандидата без production.

Рефлексия Architect271c для main-журнала, без номера А: назначенная ветка снова уже существовала при detached HEAD; git switch -c отказал, git switch выбрал существующую ветку. Повтор предыдущего открытого наблюдения, новых норм не вводилось. Дважды ошибочная ручная привязка номеров при edit была сразу исправлена по диагностике инструмента до прогона; инструмент сохранил ошибочный текст, а не атомарно отказал. Цена — исправляющие вызовы; ловец — syntax-диагностика edit и назначенный --sintaksis.

Первый прогон correction-checks выявил дефект самой клетки fsmonitor: core.fsmonitor интерпретирует shell-команду, а необрамлённый путь содержал пробелы. Изменение index делало прежний production красным без выполнения файла, но адресный стаб оставался живым. Исправление — shlex.quote только для командного поля (hooksPath остаётся литеральным); второй прогон обязан красить именно эффект вызова. Первый сырой прогон сохраняется как previous_attempt в evidence. Это дефект конструкции клетки; ловец — адресный стаб с реальным Git.

Измеренный итог correction-checks: AST/runtime каталог — CELLS 62 STABS 14; без production — rc1, CELLS 62 FAILURES 62, каждая причина ровно MISSING_PRODUCTION; Impl271a — rc1, CELLS 62 FAILURES 12, красны ровно новые клетки из independent_census.new_cells; reference — rc0, CELLS 62 FAILURES 0; стабы — rc0, STABS 14 ZHIVYH 0. --catalog, --sintaksis, context, --future-refs, parsing --model/--repo и check_sdacha --run в новом чистом клоне — rc0. Сырые команды и выводы — correction-checks.json/evidence.json; context.json/intersections.txt намеренно неизменны: зона и frozen-источники не менялись.

## Исправление по Adv271b: длинный ключ и конфигурационные фильтры

Контракт 271/1 и production неизменны. Публичный шов и замороженные И1–И6 прежние. Новые клетки добавлены после prepare-write-failure-rollback; LINKS привязывает мутации по коду. Проверка no-traceback применяется к stderr каждого реально вызванного субъекта, включая допустимые JSON и именованные отказы; ни одна клетка не ожидает исключения.

К-01 — канон/инструмент: ключи длиной 4300, 4301, 5000 и 11 цифр соседствуют с индексами "2" и "10". Они не индексы массива; Node сначала перечисляет короткие индексы в числовом порядке, затем обычные ключи. Прежняя клетка index-boundaries уже покрывает 4294967294/4294967295 и не дублируется. Snapshot передаётся сырыми JSON-байтами, digest снимает настоящий canonical.cjs до субъекта. Полный ожидаемый lock фиксируется в памяти. Эталон канонизирует исходные байты, не пропускает их через ограниченный Python int или повторное JSON-кодирование Infinity.

Измеренный Node-канон для поля model.value: целое из 5000 единиц и 1e999999999999 дают {"model":{"value":null},"snapshot":34}, digest ab66c8081785202faee0a44a55e7eb035707dacdd23903073e0e74d48197adbf; 1e-999999999999 даёт {"model":{"value":0},"snapshot":34}, digest 48722bc73d596f544c8a639b84c20ff04e69d04fcbdae95563e97b1b8fb0b2a3. Это поведение JSON.parse/JSON.stringify настоящего Node, не ожидание traceback или отказа на допустимом числе. correction_checks.py проверяет литеральные канонические байты независимо от Python-эталона.

К-02 — клетки настоящего Git: committed .gitattributes, core.attributesFile и .git/info/attributes; clean плюс smudge, process, required=true и clean с rc1. Команды фильтров создают FILTER_EXECUTED; protocol-process немедленно отказывает после маркера, поэтому проверяется факт исполнения, а не правдоподобный двойник протокола. До субъекта у lock меняется только mtime на две секунды. Чистый контроль отключает известный fixture-драйвер evil через -c; он проверяет пустой status и отсутствие маркера. Наблюдатель после субъекта так же не исполняет фильтр, сверяет точный status, полный набор рабочих файлов, refs/HEAD/index/config и прежнее содержимое архитектуры/origin. Эталон отключает обнаруженные конфигурационные драйверы только argv-параметрами, не редактирует config. Реальные dirty tracked/untracked и продукт без фильтра — прежние честные соседи.

Исходник Impl271a+b проверен по всем вызовам Git: prepare использует check-ref-format, show-ref, status, rev-parse, cat-file, merge-base, symbolic-ref, switch -c и update-ref при откате; compare — rev-parse, ls-tree и cat-file. Вызовов diff/ls-files нет, show-представления с патчем нет, status --porcelain не запускает diff.external/textconv. Ветка создаётся от того же HEAD, не выполняется checkout другого дерева. Поэтому diff.external/textconv не добавлены как недостижимые по этому входу; это не обещание безопасности будущих дополнительных Git-команд.

Адресные стабы: unbounded-index-int реально вызывает int(key) без проверки длины и ловится no-traceback; all-digit-indices неверно перечисляет любой цифровой ключ как индекс; truncated-numeric-keys обрезает ключ перед кодированием; filters-enabled снимает изоляцию и запускает настоящий Git. Честные соседи включают длину 4300, короткие индексы и продукт без фильтра. Снятие/граница ослабили бы И1–И3/И6, форматный валидатор не доказывает отсутствие эффекта фильтра: новые предикаты — адресные поведенческие клетки.

Авторский воспроизводитель: python3 -B fixtures/workshop_project/pin_pr_271/correction_checks.py --implementation-patch /tmp/dev-harness-verify/arch271/0271-impl-ab.patch. Production применяется только в одноразовом клоне. Длины 4300/11 и гигантские положительная/отрицательная экспоненты — новые честные соседи и могут быть зелёными уже на Impl271a+b; воспроизводитель не требует ложной красноты соседей. Сырые rc и адресные красные сохраняются в correction-checks.json/evidence.json. SDACHA исполняется в другом новом клоне с полным авторским кандидатом без production. Frozen-контекст/пересечения не меняются.

Рефлексия Architect271e для main-журнала, без номера А: назначенная ветка снова существовала при detached HEAD; git switch -c отказал, существующая ветка выбрана через git switch. Во входе требование «красны ровно новые клетки» включает явно предписанные честные соседние входы, уже поддержанные Impl271a+b; ложные RED не введены, независимый census отдельно называет регрессии и честных новых соседей. Закрытие — различать регрессионные входы и соседей при постановке ожиданий, не менять frozen-обязательство.

Измеренный итог Adv271b-дельты: CELLS 76 STABS 18, добавлены 14 клеток и 4 стаба. Без production — rc1, CELLS 76 FAILURES 76, все ровно MISSING_PRODUCTION. Impl271a+b — rc1, CELLS 76 FAILURES 10: ключи 4301/5000, giant-integer и все семь filter-входов; остальные прежние клетки и четыре новых честных соседа зелены. giant-integer сейчас даёт PIN_INPUT; process и required-failure дают PIN_INFRA после исполнения фильтра, остальные filter-входы — ложный PIN_DIRTY; след FILTER_EXECUTED обнаруживает product-files. Reference — rc0, CELLS 76 FAILURES 0. Stabs — rc0, STABS 18 ZHIVYH 0, каждый CONTROL/NAMED_RED/HONEST_NEIGHBOR соблюдён. Catalog, syntax, context, future-refs, parsing --model/--repo и SDACHA в отдельном новом клоне — rc0. Независимый AST/runtime census matches=true; полные stdout/stderr/rc — correction-checks.json/evidence.json.
