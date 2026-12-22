# Сдаточный лист 266

Предмет: R-1233/V-0705, конечный судейский квотный маршрут, не расширение advisor. Кандидат — architect-пачка относительно 9bef08aacee048d3cb3090ca7d82d0751c976545. Production, нормативная роль и CI ещё не изменяются; следующие исполнители указаны контрактом. `evidence.json` хранит полные stdout/stderr, argv и фактические rc последовательных nice-прогонов, включая неудачные исследовательские итерации. Последняя запись каждого имени — сдаваемый результат, не стирание истории.

## Двери

- model · bash fixtures/workshop_project/sudi_kvota_266/red_sudi_kvota_266.sh --model · 0 · 0
- stabs · bash fixtures/workshop_project/sudi_kvota_266/red_sudi_kvota_266.sh --stabs · 0 · 0
- catalog · bash fixtures/workshop_project/sudi_kvota_266/red_sudi_kvota_266.sh --catalog · 0 · 0
- syntax · bash fixtures/workshop_project/sudi_kvota_266/red_sudi_kvota_266.sh --sintaksis · 0 · 0
- context · bash fixtures/workshop_project/sudi_kvota_266/check_context.sh · 0 · 0
- future-tags · bash fixtures/workshop_project/sudi_kvota_266/check_context.sh --forward · 0 · 0
- spec · bash scripts/check_spec_ready.sh . contracts/266-sudi-kvota-imenovannyj-otkaz.md · 0 · 0
- grammar · bash scripts/check_provodka.sh --grammar . contracts/266-sudi-kvota-imenovannyj-otkaz.md · 0 · 0
- threat · bash scripts/check_threat_model.sh . contracts/266-sudi-kvota-imenovannyj-otkaz.md · 0 · 0
- precision · bash scripts/check_precision_gate.sh . contracts/266-sudi-kvota-imenovannyj-otkaz.md · 0 · 0

## Карта классов

- К-01 · чисто · вход: двери выше; форма pre_critic проверяется в чистом клоне по заданию, живой спавн critic ведёт orchestrator на доставленном кандидате · - · -
- К-02 · чисто · вход: R-1233/V-0705, задание 266, HANDOFF/NABLIUDENIA/ROADMAP; карта §Существующее и runtime-evidence.json; sourceCanon не объявлен · - · -
- К-03 · чисто · вход: pinned census context.json и контекстная дверь; исторические 104/2,129/2,166/2,215/2,222/1,229; future-tags не меняют результат · - · -
- К-04 · чисто · вход: зоны контракта; architect только контракт и собственная семья; production fallback-route.ts — implementer, роль/генерат/свой CI-шаг — orchestrator · - · -
- К-05 · чисто · вход: здоровая назначенная primary — completed; её 429 вне тира — failed без fallback; 429 маршрутной primary (не назначенной явно) — completed на здоровом fallback; BEFORE repo=1 отделён от AFTER repo=0; роль ожидания cognitive-only · - · -
- К-06 · чисто · вход: probe.py ловит отсутствие omp/свидетельства/таймаут как NOT_IMPLEMENTED rc2; пустой каталог запрещён; неполный честный контроль не засчитывает поимку стаба · - · -
- К-07 · чисто · вход: --model запускает реальный установленный omp и HTTP-provider на loopback, с отдельной Git-историей и пустым HOME; контроль устанавливает только шов в одноразовый проект · - · -
- К-08 · чисто · вход: cases.py STABS связывает удаление свойства с собственным наблюдаемым входом и честным соседом; tier-primary теряет только NAMED_REFUSAL на assigned-exhausted, assigned-other остаётся GREEN; полный --stabs rc0 · - · -
- К-09 · чисто · вход: пять судейских ролей; healthy/within-tier/exhausted/not-quota, parent sonnet/opus, срок known/unknown, autoFallback true/false/null, назначенная primary healthy/quota внутри и вне тира, thinking suffix и отдельные не-судьи · - · -
- К-10 · чисто · вход: полный нормализованный предметный результат — child status, фактические HTTP-модели и model_change, точный JSON-квиток, отсутствие yield/вердикта и неизменность источников; rc0 родителя не считается успехом ребёнка · - · -
- К-11 · чисто · вход: литеральные ожидания cases.py снимаются в память до вызова; независимый provider наблюдает транспорт; JSONL ребёнка — проверяемый результат, не источник ожиданий; source bytes — из BASE · - · -
- К-12 · чисто · вход: стандартные JSON/AST, существующий task-result адаптер 129, canonical validate_std bash, node --check; собственный новый формат и YAML-парсер не вводятся · - · -
- К-13 · н/п · фильтр секретов не вводится; провайдер и ключи синтетические, среда omp собрана заново без настоящих credentials · - · -
- К-14 · чисто · вход: для каждой мутации есть surviving HONEST_NEIGHBOR; 400 не квота, здоровый fallback не исчерпание, не-судья не новый отказ, known и unknown имеют разные точные значения · - · -
- К-15 · чисто · вход: --catalog выводит CELLS 38 STABS 11; verify.py независимо сверяет имена реально выполненных model/repo клеток с каталогом; контекст выводит число sources/intersections/tags и запрещает пустую выборку · - · -
- К-16 · чисто · вход: рисковый — допуск и независимость суда; §Модель угроз отделяет раннюю остановку от компрометации установки, честности провайдера и cognitive-only ожидания · - · -
- К-17 · н/п · станционный маршрут моделей, продуктовой операции и изменения архитектурной модели нет; прежняя model/session/OBJECT-дверь не ослабляется · - · -

## Дельта

- К-08 · клетка · bash fixtures/workshop_project/sudi_kvota_266/red_sudi_kvota_266.sh --model --case adversary/assigned-exhausted · 0 · 0
- К-09 · клетка · bash fixtures/workshop_project/sudi_kvota_266/red_sudi_kvota_266.sh --model --case adversary/assigned-outside-quota · 0 · 0
- К-05 · канон/инструмент · bash fixtures/workshop_project/sudi_kvota_266/red_sudi_kvota_266.sh --model --case adversary/assigned-other · 0 · 0

## Исправление Crit266b

Блок К-08/К-09 закрывается клеткой исчерпания явно назначенной одобренной glm и адресной мутацией tier-primary; одобрение HOME следует assigned. Полный --stabs: CONTROL True, NAMED_RED True, HONEST_NEIGHBOR True; отдельный --repo одноразового клона с честным production даёт rc0, с tier-primary — rc1, единственная RED assigned-exhausted с причиной NAMED_REFUSAL. Честная соседняя запись assigned-other сохраняет GREEN. Ожидания — литералы, проверяющие предикаты не добавлялись.

С-1: тип retryAfterMs назван JSON-строкой. С-2/С-3: границы короткого 429 и неопределимой роли/config внесены в НЕ ЗАЩИЩАЕТ с reviewer-ловцом без смены поведения. С-4 воспроизведён на реальном omp 18.18.8: assigned=opus, quota только opus → failed, trace/model_change только opus, квитка нет; этот исход записан в контракте и отдельной клетке.

## Исправление Crit266c

К-05: условия текста согласованы с уже существующими измеренными исходами. Здоровая явно назначенная primary, в том числе вне тира, даёт completed; 429 назначенной primary вне тира при здоровом fallback даёт failed без его вызова и без квитка; completed через fallback при 429 обещан для маршрутной primary, не назначенной явно. Полный --model включает обе назначенные формы и обычную within-tier; инварианты и разрешённый риск прежние.

Остаток 400→429 закрывается одной клеткой validation-then-quota и одним стабом no-status в cases.py. На честном omp: completed, terra→glm→sonnet, квитка нет; 400 не учитывается как квотное исчерпание, поэтому запрет И2 после исчерпания по 429 к этому входу не применяется. Проверяется уже заявленное И1/И4, не новый маршрут; no-status удаляет только проверку 429, не подменяет production. Полный --stabs дал rc0, STABS 11 ZHIVYH 0: у no-status RED с CHILD_RC/TRANSPORT_TRACE/MODEL_CHANGE_TRACE/NAMED_REFUSAL, честный сосед not-quota GREEN. Новых предикатов проверяющего кода нет.

## BEFORE и AFTER не смешиваются

`--repo .` ДО реализации вернул 1, CELLS 38 FAILURES 12; это отдельный красный результат в evidence.json, а не зелёная дверь листа. Исходный production у пяти судейских ролей выходит за разрешённый маршрут и не оставляет именованного отказа; явно назначенная glm завершается failed без квитка. Имена всех фактически красных клеток сохраняет независимый разбор вывода verify.py. ПОСЛЕ реализации та же команда обязана вернуть 0. `--model` доказывает достижимость, но не подменяет production.

Канонический отказ — failed(exit1) ребёнка плюс собственный JSONL customType=fallback-route-266 и точная data {reason,tier,role,retryAfterMs}. Родитель может доставить failed task-result с rc0. Сырой текст provider error не обещает содержать новый reason. Квиток не заменяет вердикт, model/session/OBJECT и materialization.

Станционные регрессы 129 и 215 здесь НЕ запускались: production не менялся. Контракт требует оба настоящих прогона после реализации до land и предъявления судьям. Полный check_provodka проверяется после доставки нормы/guard, здесь обязательна его grammar-дверь. CI-проводка принадлежит orchestrator; формы check_sdacha и pre_critic запускаются по заданию на чистом одноразовом клоне, сырые результаты — evidence.json.

## Зависимость вычисления и граница контроля

runtime-evidence.json фиксирует настоящий бинарь omp, его sha256, версию и embedded-source: session_init.chain не содержит sonnet; native retryFallbackChainKeys объединяет pinned chain с владельцем текущей glm, у task-glm следующий sonnet. Проверка не матчится на эти минифицированные имена: наблюдает реальный эффект в транспорте и JSONL. Ожидания — память родительского проверяющего, а не заново прочитанная конфигурация испытуемого.

Ссылки источников census закреплены peeled commit, helpers 129/235 — BASE. Forward-проба создаёт отдельный Git-мир: собственный более поздний 266/99 и чужой 777/99 не меняют старый ответ. Пустое множество источников — отказ, не зелень. Равенство структурное и литеральное; повторные подряд HTTP одной модели допускаются в заданном ограничении native SDK, не скрывают переход на чужую модель.

## Рефлексия конструкции — для orchestrator, без записи А-NNN в wip

Наблюдались три ошибки именно тестового мира/API, а не основание подгонять production. Native @default наследует действительного parent: исправлен вход orchestrator/healthy на parent=sonnet, не ожидаемый продуктовый результат. Явная per-call модель требует операторского разрешения в HOME отдельно от проектного конфига: честный мир выдаёт его через операторские task.perCallModel и modelRoles. Изменение event.message.errorMessage не переписывает родительский task-result: выбран наблюдаемый собственный JSONL-квиток, не обещание недостижимого stdout.

Дополнительно targeted adversary/effort-exhausted на настоящем omp показал resolvedModel с :high при message.model без суффикса: ошибочный учёт строки метаданных пропускал исчерпание (rc1), а чтение реального model fact через ctx.models.current/resolve сохранило точную terra→glm и именованный exit1 (rc0). Адресный metadata-primary возвращает ошибку, честный healthy остаётся зелёным. Это тот же обещанный selector-класс, не расширение frozen-инвариантов.

Цена исправительных прогонов и их сырые неудачные результаты сохранены в evidence.json; неудачные проверки не названы дефектом продукта. Нумеруемый общий журнал роли изменять в wip запрещено; наблюдение доставляется этим листом и итоговым JSON, без коллизии общего номера.

Предыдущий исправительный круг сохранил исходные 35 и добавил две клетки: тогда было 37. Текущий scoped-остаток добавляет ровно одну клетку и один стаб: каталог даёт 38/11, независимый census полного --model — 38. Старое покрытие не удалялось ради числа. Context snapshot не меняется: источники, зоны и исторические pins прежние; произвольные счётчики батареи в исторический оракул не добавляются.

Наблюдение текущего круга: зелёные поведенческие клетки и форма не доказывают непротиворечивость прозы контракта. Цена — блок К-05 Crit266c; класс — конструкция. Закрыто явным разделением назначенной и маршрутной primary и ручной сверкой одинаковых входов по всем инвариантам/строкам приёмки; механического доказательства непротиворечивости нет, остаток cognitive-only, ловец critic/reviewer.
