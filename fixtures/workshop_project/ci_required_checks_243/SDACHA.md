# СДАЧА 243 — ci.requiredChecks

Production не меняется architect. Конструкция и тесты рекомендуемого варианта завершены; смысловая развилка полного старого all-success без объявленного итога названа в Совместимости, это не разрешение владельца. Проверки ниже — исполняемые требования; фактическое свидетельство с raw rc и полными трубами — evidence.txt, записанный acceptance.py.

## Двери

- Catalog · bash fixtures/workshop_project/ci_required_checks_243/red_ci_required_checks_243.sh --catalog · 0 · 0
- Syntax · bash fixtures/workshop_project/ci_required_checks_243/red_ci_required_checks_243.sh --sintaksis · 0 · 0
- Model · bash fixtures/workshop_project/ci_required_checks_243/red_ci_required_checks_243.sh --model · 0 · 0
- Stabs · bash fixtures/workshop_project/ci_required_checks_243/red_ci_required_checks_243.sh --stabs · 0 · 0
- Before · bash fixtures/workshop_project/ci_required_checks_243/red_ci_required_checks_243.sh --repo . · 1 · 1
- Context · fixtures/workshop_project/ci_required_checks_243/context.py · 0 · 0
- Measurement · fixtures/workshop_project/ci_required_checks_243/measure.py · 0 · 0
- Ceilings · bash scripts/check_ceilings.sh . · 0 · 0
- Spec · bash scripts/check_spec_ready.sh . contracts/243-sh5a-ci-required-checks.md · 0 · 0
- Wiring · bash scripts/check_provodka.sh . contracts/243-sh5a-ci-required-checks.md · 0 · 0
- Precision · bash scripts/check_precision_gate.sh . contracts/243-sh5a-ci-required-checks.md · 0 · 0

## Карта классов

- К-01 · чисто · вход: Catalog/Syntax/Context/Ceilings/Spec/Wiring/Precision и check_sdacha --run; pre_critic запускает только orchestrator · - · -
- К-02 · чисто · вход: R-0114 PLAN-DELTA 140–155, только requiredChecks; 087 конфликт не выдан за сохранённый, ТРЕБУЕТСЯ-РЕШЕНИЕ-ВЛАДЕЛЬЦА в Совместимости · - · -
- К-03 · чисто · вход: Существующее; реальные resolver/dokaz/227, токены уже реализованы, новый продуктовый runtime не выдуман · - · -
- К-04 · чисто · вход: context.py/source.json/intersections.txt, frozen commit/blob/sha256; миграция builders назначена implementer, CI назначен orchestrator · - · -
- К-05 · чисто · вход: --repo . ожидает 1 адресным RED; --model и --stabs ожидают 0; production без правки · - · -
- К-06 · чисто · вход: нет snapshot/runtime, timeout, неуникальный якорь, no-op мутация и пустой каталог дают NOT_IMPLEMENTED rc2; модель не объявляет runtime за предмет · - · -
- К-07 · чисто · вход: реальный bash CLI, Git-миры со своим .git/bare, curl stub единственного сетевого шва; --model выполняет future-tags и станционный канон до/после · - · -
- К-08 · чисто · вход: model.LINKS, --stabs; активный/неактивный итог и доказательство различаются адресными негативными входами с честными соседями · - · -
- К-09 · чисто · вход: push/pr, смена имени/repoId, ложный env, latest/foreign-sha/workflow, warning, тип/null/пустота и полный/усечённый API · - · -
- К-10 · чисто · вход: раздельные stdout/stderr/rc, HEAD/refs/индекс/файлы до/после, exact legacy station canonical output · - · -
- К-11 · чисто · вход: literal expected rc, profile in-memory до вызова, pinned installation BASE; источники не переснимаются при постоянной проверке · - · -
- К-12 · чисто · вход: JSON разбирается jq/Python, Python compile, validate_std bash; frozen/пересечения генерируются одним context.py, не ручной перечень · - · -
- К-13 · чисто · вход: clean_env удаляет реальные GH/GITHUB_TOKEN; API-журнал хранит только URL и булев признак синтетического mock-ci243, не секрет · - · -
- К-14 · чисто · вход: допустимые сложные ASCII-имена, отсутствие профиля/ключа, все success и честный сосед каждого стаба; отрицательный event/profile не расширяет разрешённый алфавит · - · -
- К-15 · чисто · вход: --catalog считает CASES/LINKS; context.py считает frozen/пересечения/потребителей, measure.py сверяет report227 независимым executable-token census · - · -
- К-16 · чисто · вход: Модель угроз; общий API/runtime/uid не объявлен доверенно защищённым, default semantics и owner-развилка открыто названы · - · -
- К-17 · н/п · станционный CI-профиль, продуктовая операция/схема/semanticInvariant модели 188 не объявлена · - · -

## Свидетельства и воспроизводимость

acceptance.py запускает команды последовательно с TMPDIR=<копия>/tmp/j и pinned shellcheck, записывает command/expected/raw rc/seconds/stdout/stderr в evidence.txt. Проверку самого check_sdacha он запускает последней, без рекурсии и без pre_critic. Модель/стабы лежат только в семье, не scripts/. ПОСЛЕ для отчёта 227 — честная disposable-модель, production не выдаётся за реализованный.

## Наблюдение процесса

Для записи orchestrator в общий журнал main без А-нумерации в wip: инструкция потребовала одновременно абсолютного сохранения station verdict на всех прежних входах и обязательного event-итога. Старый all-success без legkij законно зелён по 087 И-6, новая обязательность должна его отказать; конфликт нужно назвать до исполнения, а не прикрывать зелёным набором с всегда присутствующим итогом. Цена — дополнительная сверка frozen087 и явный вопрос владельцу вместо скрытой смены смысла; источник — pinned gate, frozen087/2, Совместимость 243. Класс конструкции/раздачи; ОТКРЫТО до слова владельца.

Первый honest-control поймал дефекты только самой модели/проверки: traceback при отказе event и ошибочно латинское profile вместо канонического «профиль» предупреждения; исправлены именованный отказ и точный канон. Первый стаб-пак столкнулся с совпадением имени mutation и cell в scratch: мутации перенесены в отдельный подкаталог. Это не продуктовые находки и не основание ослаблять инварианты. Относительный write был отклонён Н-85, немедленно доложен orchestrator; продолжение тем же write с абсолютным адресом внутри своей изолированной копии, без смены маршрута.

## Фактический результат

| Команда | raw rc | Наблюдение |
| --- | --- | --- |
| B --catalog | 0 | CELLS 46 STABS 20 |
| B --sintaksis | 0 | Python compile и штатный validate_std bash |
| B --model | 0 | CELLS 46 FAILURES 0 |
| B --stabs | 0 | CELLS 46 FAILURES 0; STABS 20 FAILURES 0, все NAMED_RED/HONEST_NEIGHBOR true |
| B --repo . | 1 | CELLS 46 FAILURES 29, адресные RED прежнего production |
| context.py | 0 | FROZEN_SOURCES 135 INTERSECTIONS 327 LEGKIJ_FILES 65 |
| measure.py | 0 | Полный report227 87 строк/20 файлов → 87/20; исполняемые токены legkij 3 → 0 на disposable-модели |
| check_ceilings.sh | 0 | ceilings прошёл |
| check_spec_ready.sh . CONTRACT | 0 | форма и адресное красное предъявлены |
| check_provodka.sh . CONTRACT | 0 | проводка прошла |
| check_precision_gate.sh . CONTRACT | 0 | OK; семья ci_gate объявлена изменяемой |
| check_sdacha.sh . CONTRACT --run | 0 | двери=11 карта=17/17 дельта=0, 129.88 с |

B — red_ci_required_checks_243.sh этой семьи, CONTRACT — contracts/243-sh5a-ci-required-checks.md. Полные command/expected/raw rc/seconds/stdout/stderr — evidence.txt. pre_critic не запускался. Поздние возобновления acceptance.py сохраняют ранние неуспешные попытки, а не переписывают свидетельство задним числом.

Две дополнительные ошибки собственных ворот исправлены до сдачи: первоначальная measurement ошибочно ожидала уменьшения словаря 227, который не содержит legkij; полный include восстановлен добавлением pinned .omp/extensions/.githooks, а смысловая невозможность убывания оформлена решением владельцу, не подменой конфига. Проводка сначала отказала «строка вне грамматики: ПРЕДПОСЫЛКИ:» — добавлена штатная граница раздела «Предпосылки», затем wiring/precision/sdacha rc0. Существующее обязательство не отключалось.

## Исправление по adversary 243, OBJECT 0b9c2f74b

Предмет и frozen-контракт не меняются. Запуск `python3 -B fixtures/workshop_project/ci_required_checks_243/acceptance.py --corrections` дописывает в evidence.txt сырой вывод только восьми назначенных команд: catalog, sintaksis, model, stabs, repo, context, measure, ceilings; прежние свидетельства сохраняются. source.json остаётся историческим оракулом, живой census не переснимается.

| Блок | Способ | Класс шире примера и честный сосед |
| --- | --- | --- |
| Неполная workflow_run отбрасывается до выбора | клетка | event-no-path/no-sha/no-event/no-id/path-nonstring/id-noninteger: к полному push добавлена более новая неполная pull_request; каждый вход отдельно требует rc1 CI_REQUIRED_CHECKS_EVENT. Полный mobile-push и mobile-pr остаются зелёными. Модель судит типы всех записей до фильтрации sha/workflow. Каждый discard-run-* адресно выбрасывает запись с дефектным полем и обязан быть пойман своей клеткой. |
| Gate проглатывает отказ resolver | клетка | gate-profile-broken (не JSON) и gate-profile-incomplete (нет обязательного repoId) вызывают настоящий gate, требуют rc1 CI_REQUIRED_CHECKS_PROFILE и пустой журнал API. swallow-profile-error и swallow-incomplete-profile меняют отказ gate на exit 0; сосед mobile-push использует полный профиль. |
| Фильтр success до max id | клетка | event-latest-failure: id9 push/success, id10 pull_request/failure; checks android skipped / ios success. Требуется rc0 с выбранным ios, а success-before-max обязан отказать; сосед mobile-push без перезапуска остаётся зелёным. |

Причина выбора клеток: инварианты И2/И3 уже заморожены и не снимаются; граница «malformed можно молча отбросить» им противоречит; стандартный JSON-парсер судит синтаксис, но не эффект выбора события публичным gate.

Наблюдение процесса для main (без записи А-NNN в wip): базовая батарея может быть полностью зелёной при подтверждённом обходе через другой публичный CLI. Здесь существующие profile-* проверяли resolver, но не проксирование его отказа gate. Закрыто отдельными gate-profile-* с наблюдением отсутствия API; новый предмет вне задания не добавлен.

Первый честный контроль новой клетки event-latest-failure отвергнут самой проверкой: rc был 0, но исторический канон вывода модели не печатает имя выбранного итога. Удалено только лишнее требование к диагностике: при android skipped / ios success адресное rc0 различает события; отрицательная мутация success-before-max обязана сделать именно этот вход красным. Сырой неуспешный прогон сохранён в evidence.txt.

Первый прогон новых discard-run-* остановился с rc2 NOT_IMPLEMENTED: якорь `assert all(type(r) is dict` встретился и в разборе check_runs. Якорь уточнён до строки с полем path; отказ инфраструктуры не засчитан пойманным стабом, неуспешная попытка сохранена.

### Итог исправления

На неизменном OBJECT до расширения: B --repo . → rc0, `CELLS 46 FAILURES 0`. После расширения: rc1, `CELLS 55 FAILURES 3`; адресно красны только event-no-path, event-no-sha и event-path-nonstring. Остальные варианты неполноты уже именованно отказаны production, поэтому event-no-event/no-id/id-noninteger зелёные; требовать от них RED означало бы ложный диагноз. Все старые клетки, оба gate-profile-* и event-latest-failure зелёные.

Финальные rc: catalog=0 (`CELLS 55 STABS 29`), sintaksis=0 (pinned shellcheck), model=0 (`CELLS 55 FAILURES 0`), stabs=0 (`STABS 29 FAILURES 0`, у каждого NAMED_RED/HONEST_NEIGHBOR True), repo=1, context=0, measure=0, ceilings=0. Сырые трубы каждой команды и исходный baseline сохранены в evidence.txt. source.json/intersections.txt не менялись: это закреплённые источники, а не каталог новых клеток; каталог и связи этой семьи генерируются из CASES/model.LINKS командой --catalog, отдельных stabs.tsv/results*.json в исходной семье нет.

Спорным не осталось обязательство: неполный ответ обязан отказать. Уточнение ожидаемой картины красноты — production нарушает его на трёх новых входах, не на всех вариантах; исправление production оставлено implementer по заданию.

## Исполнение решения арбитра 243, OBJECT e8417a247966f2681e382b214dc96d53494ea873

Frozen и production не меняются. Тот же публичный CLI проверяет общий отказ на неполную страницу workflow_runs ДО отбора sha/workflow. Каждый дефект добавлен отдельной записью к полному push id10; check-runs android-e2e success / ios-e2e skipped. У записей id11/pull_request чужой head_sha=f×40, кроме null, у которого полей нет.

| Блок | Способ | Адресные входы и честные соседи |
| --- | --- | --- |
| Ранний пропуск чужого sha до общей валидации | клетка | event-foreign-incomplete (без path), event-foreign-no-id, event-foreign-no-event, event-foreign-path-nonstring (42), event-foreign-id-bool (true): каждый требует rc1 CI_REQUIRED_CHECKS_EVENT. event-run-null отдельно требует того же отказа на не-объект. |
| Проверка лишь одного структурного поля | клетка | validate-run-path-only привязан к event-foreign-no-id, validate-run-id-only — к event-foreign-incomplete; skip-foreign-validation воспроизводит ранний пропуск существующего production и привязан к event-foreign-incomplete. Связи — только model.LINKS, каждый имеет адресный RED и честного соседа. |
| Сохранение разрешённых записей | честный контроль | event-foreign-sha сохраняется; event-foreign-workflow добавляет полный run другого workflow рядом с собственным и требует rc0. Существующий event-wrong-workflow остаётся негативным: в нём собственного подходящего run нет, поэтому превращать его в положительный нельзя. |

Причина выбора клеток — уже замороженное И3 и решение арбитра: ни снятие, ни граница не могут разрешить silent-drop неполного API; стандартный JSON-парсер не проверяет наличие и типы структурных полей. Модель PROFILE уже честно проверяла все записи и не переписана под новые ожидания. source.json/intersections.txt — исторические источники и не переснимаются с живых refs; каталог вычисляется --catalog из CASES/model.LINKS, stabs.tsv/results*.json в семье не существуют.

Назначенные проверки запускает существующий acceptance.py --corrections, сохраняя сырые трубы в evidence.txt. До изменения клеток первая попытка baseline вернула NOT_IMPLEMENTED rc2 из-за отсутствовавшего tmp/j; это ошибка подготовки scratch, не предметная краснота. После создания назначенного scratch выполняется обычный baseline.

Наблюдение процесса для записи orchestrator в main (без А-нумерации в wip): название клетки не заменяет сверку её входа. Упомянутый заданием «полный другой workflow» не был положительным соседом: event-wrong-workflow заменял единственный подходящий run, а не добавлял посторонний. Закрыто отдельным честным event-foreign-workflow, без ослабления прежнего отказа; цена — чтение построителя мира, источник probe.world, класс конструкции проверки.

### Фактический результат арбитражного исправления

До изменения клеток на OBJECT: B --repo . → rc0, `CELLS 55 FAILURES 0` (сырой вывод baseline дописан в evidence.txt отдельной записью). После: rc1, `CELLS 62 FAILURES 5`; RED только event-foreign-incomplete, event-foreign-no-id, event-foreign-no-event, event-foreign-path-nonstring, event-foreign-id-bool. У каждого expected=1, фактический rc=0, stdout пуст, EFFECT=True. Все прежние клетки, новый null и полный другой workflow зелёные; null уже именованно отказан production, требовать его RED было бы ложным диагнозом.

| Команда | raw rc | Сырой предметный итог |
| --- | --- | --- |
| B --catalog | 0 | CELLS 62 STABS 32 |
| B --sintaksis | 0 | stdout/stderr пусты; pinned shellcheck |
| B --model | 0 | CELLS 62 FAILURES 0 |
| B --stabs | 0 | STABS 32 FAILURES 0; все NAMED_RED True HONEST_NEIGHBOR True |
| B --repo . | 1 | CELLS 62 FAILURES 5, только перечисленные новые входы |
| context.py | 0 | FROZEN_SOURCES 135 INTERSECTIONS 327 LEGKIJ_FILES 65 |
| measure.py | 0 | EXECUTABLE_LEGKIJ BEFORE 3 AFTER_MODEL 0; REPORT_LINES BEFORE 87 AFTER_MODEL 87 |
| check_ceilings.sh . | 0 | потолки в порядке |

`python3 -B fixtures/workshop_project/ci_required_checks_243/acceptance.py --corrections` → rc0; полные трубы восьми команд — evidence.txt:917–1228. Спорных обязательств нет. Красный production оставлен implementer по решению арбитра; честный контроль — модель, не обещание исправленной реализации. Reviewer должен проверить красное→зелёное на итоговой production-дельте; нового adversary не требуется по решению арбитра.
