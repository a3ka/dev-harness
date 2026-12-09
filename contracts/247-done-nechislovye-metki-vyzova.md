# Контракт 247 — исторические нечисловые метки вызова двери done: адресный реестр blob→call

КЛАСС ЗАДАЧИ: смешанный-кодовый.
КЛАСС РИСКА: рисковый — ослабление финального гейта приёмки: запись реестра допускает к done-тегу носитель с нечисловой меткой вызова; ошибочная, расширённая или подменённая запись даёт ложный done (класс предлагает архитектор, подтверждает критик).
ПРОДУКТ: станция
АРХИТЕКТУРА: н/п — станционная дверь, продуктовая модель 188 не объявлена.
КОНТЕКСТ: консультант m4510 (предмет 231, Complior-back, чистый клон main 9424e8f5): `done_contract.sh` 231 отказывает `done: VERDICT_ROUND_CONFLICT: adversary: .harness/verdicts/adversary/contracts-231-impl-3.md` — принятые вердикты несут метки `вызов=узкий по R-0653 …`, `узкий №4 …`, `№9 (ОДИН узкий …)`, а токен после снятия `SANKCIJA ` обязан быть `^[1-9][0-9]*(/[1-9][0-9]*)?$` (scripts/done_contract.sh:220–234); судьи 231 accept, код в main, CI зелёный — тег не ставится только грамматикой. Решение консультанта: исторические вердикты НЕ удалять и не переименовывать; номер вызова даёт существующий механизм blob→call — registry/karta-exceptions.json (контракт 232). Записи для 9 blob предмета 231 доставляет Б1; эта пачка их НЕ выдумывает — клетки несут синтетические blob/вердикты. База 0217bfc6a1c922a98ae27b4216284aa7677f2f63; sourceCanon не объявлен; очередь исполнения — kontrol.
СДАЧА: fixtures/workshop_project/done_metki_247/SDACHA.md

## Существующее

- `registry/karta-exceptions.json` + `registry/karta-exceptions.schema.json` + `scripts/karta_registry.py` (232/R-0168) — механизм blob→call УЖЕ есть: ключ — полный lowercase Git blob исходных байтов (40 hex, без префиксов/регистрового приведения), путь в ключ не входит; запись несёт blob/call/map/reason/author/date/owner_ref; формат судит JSON Schema через validate_std json (189), дубли blob и повторы JSON-ключей — отказ; karta_registry подставляет адресный вызов в СУД носителя. ПЕРЕИСПОЛЬЗУЕТСЯ этот же реестр и этот же формат записи: done читает из записи ТОЛЬКО поля blob и call; map — груз карты 193, к done отношения не имеет, поэтому в схеме 247 поле map становится НЕобязательным (запись без map — исключение только для пути done; karta_registry.py пропускает такие записи при выборе карты — обязательства 232 сохраняются). Нового реестра/журнала не вводится.
- `scripts/done_contract.sh:124–322` `_select_round_verdict` — общий селектор носителей review/adversary: координата круга из имени — config/done_forms.json (231/R-0162; режимы explicit/legacy сверяют объявленный вызов с номером имени, строки 247–270); грамматика `вызов=` после снятия `SANKCIJA ` (181/Д1) — строки 220–234. Сверка объявленного вызова с именем НЕ ослабляется: запись 247 называет call, а равенство его номеру имени судит прежний код.
- Та же грамматика `вызов=` в дереве повторяется в `scripts/lib_karta_sdachi.sh:142` (`^вызов=([0-9]+)([^0-9].*)?$`) — путь карты сдачи критика, где нечисловую историческую метку уже подменяет karta_registry (232); путь done (review/adversary) — единственное место, где принятые метки 231 умирают. `scripts/judge_gate.sh` и `scripts/check_sud_model.sh` грамматику `вызов=` не разбирают (судят модель/трассу; сверено grep по scripts/).
- Дисциплина источника установки — та же, что config/done_forms.json в 231: корень `git -C "$SELF_DIR" rev-parse --show-toplevel`, чтение `git show <ref>:<path>`, полный разбор одного JSON-документа, JSON Schema через validate_std json с пинами установки. Для 247 ref — опубликованный origin/main (правило 8: истина в памяти проверяющего и закоммиченном опубликованном исходнике; запись реестра публикуется штатным review, автор проверяемого вердикта её себе не выписывает).
- Семьи `done_round_compat_231`/`svezhest_verdikta_done_224` — образец одноразовых Git-миров, установщика и оракула: переиспользуются конструктор мира 201 и дисциплина install; ожидания и blob-ключи записей снимаются в память ДО вызова субъекта.
- `scripts/lib_klass_nahodki.py` и `fixtures/workshop_project/klass_nahodki_171/` — зона чужого предмета 171 (ODIN-KLASS, UTF-8-хотфикс #1722): не меняются, только ссылка.
- Поиск wip/PR: своя ветка wip/247/architect-a; готового ремонта 247 в дереве нет (grep done_contract/karta-exceptions по scripts/, registry/, contracts/).

## Хотфикс и миграция

ХОТФИКС stable/16 2115ee8b22d3aed38f31e8a00d8133386e302771 — оформить

Хотфикс уже в harness-stable (ветка origin `owner/stable-16-done-call-blobs`, tip = названный sha): ветка «вызов)» `scripts/done_contract.sh` подставляет номер вызова из `config/done_call_blobs.tsv` по blob-sha носителя на HEAD; нет записи — прежний `VERDICT_ROUND_CONFLICT`. TSV несёт 7 записей adversary 231 impl-3…9; «9 blob» КОНТЕКСТА — все adversary-носители 231 impl-1…9, из списка Б1 (8 blob) impl-1 поля вызова не несёт и записи не требует, impl-2 числовой.

Консультант (m4540/m4543, R-0843) разрешил заменить форму реестром 232 при условии: записи 231 остаются в силе. ВЫБОР ИСТОЧНИКА: реализация 247 читает ОДИН реестр — `registry/karta-exceptions.json` опубликованного origin/main установки; `config/done_call_blobs.tsv` не читается никогда (два источника одновременно запрещены). Миграция — тем же PR реализации: 7 строк TSV переносятся в реестр записями без map (единственная дельта схемы 247), соответствие полей — blob→blob, call→call, основание→reason; чтение TSV из кода удаляется.

Регресс: клетка `hotfix-kept-adversary` — синтетический blob/вердикт в форме хотфикса (adversary impl-7, метка «узкий №7 …», запись без map, call=7 из имени) проходит честной моделью — rc 0, annotated done; на production без реализации эта клетка красная и названа в приёмочном критерии. Живые blob 231 в клетки не идут.

## Боль

Живой замер m4510 (пользовательский отказ — факт, не перепроверяется): предмет 231 (Complior-back, STEND-CHAT, этап 1 МВП) не получает тег done только из-за нечисловых меток вызова в ПРИНЯТЫХ исторических вердиктах; демо 17–19.12 держится за done 231. Удаление или переписывание вердиктов запрещено (судебные артефакты); переименование носителей меняет историю. Нужен адресный допуск по идентичности блоба — без расширения грамматики для новых вердиктов.

## Предмет

Один наблюдаемый результат: тот же публичный CLI `bash scripts/done_contract.sh <контракт> <причина> [корень]` принимает исторический носитель с нечисловой меткой `вызов=` тогда и только тогда, когда полный Git blob носителя на HEAD точно совпадает с полем blob записи опубликованного реестра 232, чей call равен номеру вызова в имени носителя; всё прочее поведение двери без изменений. Наблюдение: rc, раздельные трубы, annotated done-тег на исходном HEAD; при отказе тега нет и HEAD неизменен. Тип доказательства — поведенческий (полный CLI в одноразовых Git-мирах).

## Граница

- Ключ — ТОЧНОЕ равенство полного 40-hex lowercase Git blob носителя на HEAD полю blob записи: без префиксов, подстрок и регистрового приведения. Путь в ключ не входит (тот же blob по другому пути законен — 232 И6), но носителями судятся только непосредственные HEAD-кандидаты данного NNN и роли (прежний селектор).
- Запись обязана назвать call, равный номеру вызова в имени носителя; сверку делает прежний код селектора (legacy/explicit против declared) — без ослабления. Формы, не объявляющие вызова в имени (plain), исключением не покрываются: нечисловая метка на plain-носителе отказывает прежним отказом независимо от записи.
- Запись не продлевает действия: другой blob того же текста, другой предмет, другой путь, новая нечисловая метка без записи, битый/неполный реестр, дубль blob, запись с call вне `^[1-9][0-9]*$` — прежний отказ `done: VERDICT_ROUND_CONFLICT: <роль>: <путь>` (fail-closed).
- Реестр читается из опубликованного origin/main УСТАНОВКИ (`git -C <корень установки> show origin/main:registry/karta-exceptions.json` и `.schema.json`, оба из ОДНОГО ref), не из рабочего дерева/индекса установки, не из HEAD/дерева/env проверяемого; нет origin/main — исключений нет. Числовые метки реестр не читают вовсе.
- Исторические вердикты не переписываются и не переименовываются: их blob-и в истории неизменны; правка production (`scripts/done_contract.sh`, схема, karta_registry.py) — implementer после заморозки.

## Инварианты

1. Грамматика `вызов=` не расширяется: числовая метка N либо N/M, с SANKCIJA-префиксом или без, проходит прежним путём БЕЗ чтения реестра (замер: клетки numeric-review/numeric-adversary зелёные при опубликованном реестре; rc 0, annotated done). Нечисловая метка без применимой записи — прежний отказ целой строкой `done: VERDICT_ROUND_CONFLICT: <роль>: <путь>`.
2. Исключение применяет ТОЛЬКО носитель, чья форма имени объявляет номер вызова (режимы explicit/legacy конфига форм 231), и ТОЛЬКО при точном равенстве blob. Подставляется ТОЛЬКО числовое значение поля call записи в токен метки; все прочие проверки селектора — сверка с именем, поколение фазы, повтор поля, дубли ключей круга, дата/порядок, выбор свежего, первая строка accept/FAIL, F/CID/OBJECT, same-OBJECT — неизменны.
3. Запись с call ≠ номеру имени (4 против impl-3), запись для blob другого пути (сам контракт предмета), запись для blob чужого предмета (носит contracts-778-*), plain-форма с записью — прежний отказ.
4. Источник реестра — origin/main установки: реестр/схема из ОДНОГО опубликованного ref; рабочее дерево установки с незакмиченной записью, HEAD проверяемого с самовылеченной записью, отсутствие origin/main — исключений нет, прежний отказ.
5. Реестр валидируется ЦЕЛИКОМ до любого использования: ровно один JSON-документ-объект (канон jq -s двери), повтор JSON-ключа — отказ, схема через validate_std json с пинами установки, дубли blob — реестр непригоден целиком. Поля записи вне blob/call дверь не читает; лишние ключи записи запрещены схемой.
6. Схема реестра: единственная дельта к канону 232 — поле map НЕобязательно; при наличии — прежние ровно 17 элементов К-01…К-17. Запись без map не является исключением карты: karta_registry.py пропускает её при выборе карты, обязательства 193/204/232 не меняются. Production-реестр с записью 178 (с map) проходит схему 247 (самоприменение, прогон в --sintaksis).
7. Запись не даёт числам иного смысла: call записи — та же запись номера вызова, что N в СУД или «SANKCIJA N» (181/Д1): подставленное значение проходит ТУ ЖЕ грамматику `[1-9][0-9]*(/[1-9][0-9]*)?` и пределы длины; обозначатель, поколение фазы и имя судятся прежними проверками без послаблений.
8. Правило 8: ожидания (rc, маркер, тег, HEAD) и blob-ключи записей снимаются в память ДО вызова субъекта; published-реестр живёт в origin/main Git-мира, управляемого батареей, а не в рабочем дереве проверки.

## Приёмочный критерий

B = `bash fixtures/workshop_project/done_metki_247/red_done_metki_247.sh`. Н-39 дословно: стабы к ветвям привязывает architect по коду, НЕ проза контракта; контракт несёт инварианты + rc-команды. Единый реестр связей — build.py MUTATIONS → source.json/stabs.tsv; каждая связь исполняется самостоятельно.

- Дано: честная модель (production на базе + механизм 247); когда `B --model`; тогда rc 0, KLETKI 23, KRASNYH 0. Положительные клетки hit-review/hit-adversary/hotfix-kept-adversary ставят единственный annotated done-тег на исходном HEAD с пустыми трубами; каждая отказная клетка — rc 1, целая строка `done: VERDICT_ROUND_CONFLICT: <роль>: <путь>`, тега нет, HEAD неизменен.
- Дано: обманные стабы; когда `B --stabs`; тогда rc 0, STABY 8 SVJAZI 9 ZHIVYH 0: каждый из перечисленных дефектов (нет подстановки, префикс blob, регистронезависимый sha со скинутой схемой, реестр из рабочего дерева установки, реестр из HEAD проверяемого, пропуск сверки call с именем, покрытие plain-формы, допуск дублей blob) предъявляется отдельным прогоном после полного честного контроля (привязки — в `stabs.tsv`/`probe.py`).
- Дано: production без реализации; когда `B --repo .`; тогда rc 1, KRASNYH 3, красными РОВНО hit-review, hit-adversary и hotfix-kept-adversary (последняя — регресс миграции хотфикса: нечисловая метка без механизма; прочие клетки зелёные: прежний отказ/прежнее принятие чисел). После реализации та же команда — rc 0, KRASNYH 0.
- Правило: `B --catalog` rc 0 (23 клетки, 8 стабов, 9 связей); `B --sintaksis` rc 0 (bash -n всех носителей, pinned shellcheck через validate_std, compile Python без кеша, самоприменение: production-реестр 232 проходит каноническую схему 247).
- Правило регресса: `bash fixtures/workshop_project/done_round_compat_231/red_done_round_compat_231.sh --repo .` — rc 0 (запускается на кандидате implementer/оркестратором после реализации; зелень старого production до неё новую дельту не доказывает).
- Правило потребителя: `bash scripts/check_spec_ready.sh . contracts/247-done-nechislovye-metki-vyzova.md` — rc 0.

замер: `ls -d fixtures/workshop_project/done_metki_247/stabs/* | wc -l` = 8 census fixtures/workshop_project/done_metki_247/stabs/*

Конформный вход — настоящий доступный Git с F/OBJECT/HEAD-блобами, прежним профилем 996 и published origin/main установки. Валидный контрпример инвариантен к значениям (номер предмета, SHA, текст метки) и расходится на конформном входе. Отсутствие инструмента/объекта или timeout не подменяет предметный отказ (rc 2 NOT_IMPLEMENTED). Живые blob-и 231 не перепечатываются синтезом: записи для них доставляет Б1 после заморозки, батареи их не предполагают.

## Модель угроз

ЗАЩИЩАЕТ:
- от расширения исключения на другой blob: точный полный ключ, буквальное сравнение, префикс/подстрока и регистронезависимый sha краснеют своими стабами на своих клетках;
- от самовыписки записи: источник — только опубликованный origin/main установки; рабочее дерево/индекс установки и HEAD проверяемого источником не являются (стабы worktree/subject краснеют);
- от конфигурационного fail-open: битый/неполный JSON, дубль blob, запись без call или с call вне `^[1-9][0-9]*$`, UPPERCASE-blob — реестр непригоден, прежний отказ; числовой путь реестр не читает;
- от ослабления сверки с именем и свежести: call записи судится прежними проверками declared/поколения/дублей; расхождение — прежний CONFLICT;
- от влияния на карту 193: запись без map картой не является; karta_registry её пропускает; production-реестр 178 остаётся валидным.
НЕ ЗАЩИЩАЕТ:
- от злонамеренного изменения опубликованного реестра полномочным писателем; ловцы — штатный review записи (232 И1), изоляция, обычный deployment;
- от согласованной лжи суда или удаления позднего вердикта из истории; ловцы — прежние pre_judge/замок/reviewer;
- от НОВЫХ нечисловых меток без записи: реестр не лечит автоматически, каждая запись — отдельное штатное решение по точному blob;
- от компрометации Git/PATH/установки; ловцы — изоляция, CI, независимые adversary/reviewer;
- от конкурентной замены носителя после выбора; ловцы — прежние F/CID/OBJECT и HEAD-проверки двери.
- от потери или порчи записей 231 при живой миграции (перенос строк TSV хотфикса в реестр) и от исторической ложности их call-номеров: клетка регресса несёт только синтетику в форме хотфикса; ловцы — штатный review миграционного PR, прогон done 231 станции, reviewer;

## Не защищает

Свежесть done, имена/грамматика СУД новых вердиктов, фазовая модель, достаточность доказательств судей — прежние предметы (224/231/213); конечная батарея не доказывает все значения: валидный контрпример = конформный Git-мир/реестр с инвариантностью к значениям и наблюдаемым расхождением; сломанный мир/инструмент — не дефект продукта. Историческая истинность call-записи (что метка «узкий №4» действительно была вызовом 4) судится штатным review записи и reviewer, не расширенным regex СУД.

## Зоны и проводка

ЗОНА architect: contracts/247-done-nechislovye-metki-vyzova.md fixtures/workshop_project/done_metki_247/
ЗОНА implementer: scripts/done_contract.sh registry/karta-exceptions.json registry/karta-exceptions.schema.json scripts/karta_registry.py
ЗОНА critic: verdicts/critic/
ЗОНА adversary: verdicts/adversary/
ЗОНА reviewer: verdicts/review/
ЗОНА orchestrator: registry/ci-steps.tsv registry/ci-zamery.tsv .github/workflows/ci.yml
<!-- BEGIN FROZEN CENSUS -->
ПЕРЕСЕЧЕНИЕ architect: contracts/247-done-nechislovye-metki-vyzova.md — 993 только 247; прежние семьи сохраняются
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/done_metki_247/ — 054 только своя семья 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/done_metki_247/ — 055 только своя семья 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/done_metki_247/ — 105 только своя семья 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ implementer: registry/karta-exceptions.json — 232 только записи 247 без map; формат 232 сохраняется
ПЕРЕСЕЧЕНИЕ implementer: registry/karta-exceptions.schema.json — 232 только необязательность map; канон 232 сохраняется
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 038 только реестр исторических нечисловых меток 247; прочие двери сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 094 только реестр исторических нечисловых меток 247; прочие двери сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 168 только реестр исторических нечисловых меток 247; прочие двери сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 181 только реестр исторических нечисловых меток 247; прочие двери сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 184 только реестр исторических нечисловых меток 247; прочие двери сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 187 только реестр исторических нечисловых меток 247; прочие двери сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 201 только реестр исторических нечисловых меток 247; прочие двери сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 223 только реестр исторических нечисловых меток 247; прочие двери сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 224 только реестр исторических нечисловых меток 247; прочие двери сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 226 только реестр исторических нечисловых меток 247; прочие двери сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 231 только реестр исторических нечисловых меток 247; прочие двери сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 236 только реестр исторических нечисловых меток 247; прочие двери сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 992 только реестр исторических нечисловых меток 247; прочие двери сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 996 только реестр исторических нечисловых меток 247; прочие двери сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/karta_registry.py — 232 только пропуск записей без map при выборе карты; обязательства 232 сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 002 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 003 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 004 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 005 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 006 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 007 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 008 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 011 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 015 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 016 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 020 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 021 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 027 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 036 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 038 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 039 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 040 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 043 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 045 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 057 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 058 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 059 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 060 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 062 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 063 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 070 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 071 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 072 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 078 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 083 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 084 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 087 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 090 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 092 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 093 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 094 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 095 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 099 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 100 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 109 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 110 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 112 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 114 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 140 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 141 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 142 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 145 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 146 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 147 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 148 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 149 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 153 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 154 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 157 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 158 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 159 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 163 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 166 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 167 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 168 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 169 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 170 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 171 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 172 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 173 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 174 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 175 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 177 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 178 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 181 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 182 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 184 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 185 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 186 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 187 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 188 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 189 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 190 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 191 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 192 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 193 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 195 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 196 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 197 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 198 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 199 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 200 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 201 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 203 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 204 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 205 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 206 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 207 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 208 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 209 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 210 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 211 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 212 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 217 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 218 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 219 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 221 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 222 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 223 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 224 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 226 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 227 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 228 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 229 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 231 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 232 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 233 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 234 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 235 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 236 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 238 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 239 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 241 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 242 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 243 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 244 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 245 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 994 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 995 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 996 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 997 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 998 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 083 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 084 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 087 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 090 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 092 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 093 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 094 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 095 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 103 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 110 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 112 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 113 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 114 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 140 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 141 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 142 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 143 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 145 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 146 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 147 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 148 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 149 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 153 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 154 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 157 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 158 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 159 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 163 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 166 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 167 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 168 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 169 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 170 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 171 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 172 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 173 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 174 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 175 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 177 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 178 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 181 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 182 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 184 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 185 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 186 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 187 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 188 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 189 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 190 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 191 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 192 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 193 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 195 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 196 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 197 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 198 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 199 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 200 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 201 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 203 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 204 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 205 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 206 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 207 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 208 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 209 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 210 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 211 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 212 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 217 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 218 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 219 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 221 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 222 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 223 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 224 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 226 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 227 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 228 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 229 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 231 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 232 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 233 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 234 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 235 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 236 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 238 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 239 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 241 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 242 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 243 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 244 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 245 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 994 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 995 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 996 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 997 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 998 только свой шаг 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 114 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 140 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 141 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 142 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 143 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 145 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 146 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 147 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 148 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 149 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 153 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 154 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 157 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 158 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 159 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 163 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 166 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 167 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 168 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 169 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 170 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 171 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 172 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 173 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 174 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 175 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 177 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 178 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 181 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 182 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 184 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 185 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 186 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 187 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 188 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 189 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 190 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 191 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 192 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 193 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 195 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 196 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 197 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 198 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 199 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 200 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 201 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 203 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 204 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 205 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 206 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 207 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 208 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 209 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 210 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 211 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 212 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 217 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 218 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 219 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 221 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 222 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 223 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 224 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 226 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 227 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 228 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 229 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 231 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 232 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 233 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 234 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 235 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 236 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 238 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 239 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 241 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 242 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 243 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 244 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 245 только свой замер 247; чужие строки сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 995 только свой замер 247; чужие строки сохраняются
<!-- END FROZEN CENSUS -->

ПРЕДПОСЫЛКИ:
- setting CI уже предоставляет bash, git, jq, date, python3 с jsonschema по пину 189 и pinned shellcheck; новых secrets, variables, environments и настроек репозитория нет.
- setting Установка двери — доступный Git-репозиторий с registry/karta-exceptions.json и .schema.json на опубликованном origin/main (для станции — после доставки записей Б1); до того исключений нет, дверь работает прежним отказом. Свою CI-проводку (шаг и замер батареи) подключает orchestrator после реализации.

ПРОВОДКА:
- guard=fixtures/workshop_project/done_metki_247/red_done_metki_247.sh

ПРОВОДКА-ЭНФОРСМЕНТ: чистый энфорсмент существующей нормы выбора свежего вердикта (поведенческие роли не меняются; новое поведение — адресный допуск по данным опубликованного реестра). Подключение guard в CI — orchestrator (gen_ci_steps.sh --write/--check rc 0); до подключения состояние черновика, зелёным done не объявляется.

## Порядок

Порядок: зелёные модель/стабы/каталог/синтаксис/двери формы → critic → freeze 247 → implementer одним срезом (done_contract.sh + необязательность map в схеме + пропуск mapless-записей в karta_registry.py + миграция 7 строк `config/done_call_blobs.tsv` в реестр с удалением чтения TSV — тем же PR) → записи 231 опубликованы в реестре origin/main этим PR через штатный review (список Б1) → CI orchestrator → adversary → reviewer → done 231. Ослабление касается грамматики, замороженной 224 (И4–5) и 231: по прецеденту 232 (адресный v+1 193 по слову владельца R-0168) полномочная строка и адресный черновик v+1 224 — решение оркестратора/критика ДО freeze 247; архитектор её не сочиняет.

## Незаполненные требования:
- до freeze: решение оркестратора о маршруте v+1 224 (прецедент 232/R-0168) и строка плана 247; записи 231 — миграцией 7 строк TSV хотфикса тем же PR реализации (список Б1 — 8 blob: impl-1 записи не требует); прогон done 231 станции — после публикации; production/CI — своими зонами после freeze, эта пачка их не объявляет готовыми.
