# СДАЧА 244 — Ш-М1: модель не запирает старт

ПРЕДМЕТ: конечный пакет арбитража 244 по R-0826/V-0388: граница разрешения — выбор ветви раннего rc1 после receipt/зачистки при отсутствии MARK/GO/STOP, не публикация журнала. Ремонт Б-1 сохранён. Изменена только семья батареи; production и frozen-контракт не изменены. Внешняя доставка остаётся отдельным обязательным свидетельством до done.

## Двери

Актуальные прогоны конечного пакета — Catalog/Syntax/Model/Stabs/Context и Production (таблица ниже); остальные значения дверей — история исходной сдачи, не новый прогон формы. Новый пакет обязан быть зелёным на нынешнем production; красными являются адресные мутанты.

- Catalog · bash fixtures/workshop_project/shm1_start_244/red_shm1_start_244.sh --catalog · 0 · 0
- Syntax · bash fixtures/workshop_project/shm1_start_244/red_shm1_start_244.sh --sintaksis · 0 · 0
- Model · bash fixtures/workshop_project/shm1_start_244/red_shm1_start_244.sh --model · 0 · 0
- Stabs · bash fixtures/workshop_project/shm1_start_244/red_shm1_start_244.sh --stabs · 0 · 0
- Context · fixtures/workshop_project/shm1_start_244/context.py · 0 · 0
- Production · bash fixtures/workshop_project/shm1_start_244/red_shm1_start_244.sh --repo . · 0 · 0
- Wiring · bash scripts/check_provodka.sh . contracts/244-shm1-model-ne-zapiraet-start.md · 0 · 0
- Grammar · bash scripts/check_provodka.sh --grammar . contracts/244-shm1-model-ne-zapiraet-start.md · 0 · 0
- Spec · bash scripts/check_spec_ready.sh . contracts/244-shm1-model-ne-zapiraet-start.md · 0 · 0
- Ceilings · bash scripts/check_ceilings.sh . · 0 · 0
- Precision · bash scripts/check_precision_gate.sh . contracts/244-shm1-model-ne-zapiraet-start.md · 0 · 0

## Карта классов

- К-01 · чисто · вход: Catalog/Syntax/Context/Wiring/Grammar/Spec/Ceilings; pre_critic запускает orchestrator · - · -
- К-02 · чисто · вход: PLAN-DELTA:171–180 и MODEL-SWITCH К-1/К-4/К-5, граница без Ш-М2…М4 и второго PR trace-default · - · -
- К-03 · чисто · вход: source.json.frozen и таблица замен 136/2, 125/1, 085/3, 074/1; frozen-тексты не изменены, замены утверждены R-0749, строка РАЗРЕШИЛ — при freeze · - · -
- К-04 · чисто · вход: context.py, intersections.txt, CI-зона orchestrator; внешняя доставка консультантом — отдельное обязательное свидетельство до done · - · -
- К-05 · чисто · вход: --repo . красен предметно до реализации, --model/--stabs зелены, после implementer --repo . обязан дать rc0 · - · -
- К-06 · чисто · вход: runtime/archive/якорь/timeout дают rc2 NOT_IMPLEMENTED; пропущенный secrets.env в первом мире исправлен до сдачи · - · -
- К-07 · чисто · вход: настоящие CLI connect/checker/workshop/loop; real Git и extract-pin, live loop ждёт marker; launch-integration вызывает настоящий checker, не только его двойник · - · -
- К-08 · чисто · вход: source.json.links и --stabs: NAMED_RED плюс HONEST_NEIGHBOR для каждой связи · - · -
- К-09 · чисто · вход: model/cache/both, установка≠станция и её отрицательные политика/роль/правила/расширение, cache-link/history-link, launcher rc1/2, crash/clean; ранний marker+rc1, STOP+rc1, stale-marker до старта loop, новый marker до/после публикации строки ожидания · - · -
- К-10 · чисто · вход: rc/точные строки INFO/РАСХОЖДЕНИЕ, канонические байты trace, NUL-argv launcher, отсутствие omp при отказе; три ранних запуска и снятый STOP; FIFO-фазы before/published/idle, ровно два запуска и сохранённые счётчики 2/2, второе ожидание без нового marker · - · -
- К-11 · чисто · вход: ожидания в памяти до субъекта; immutable git archive base; future-trace-other/future-session-installation с новой собственной и чужой frozen-ссылкой установки · - · -
- К-12 · чисто · вход: gen-harness — канон prompt/правил/ролей, compile Python, bash -n, pinned validate_std bash; context.py генерирует source/intersections · - · -
- К-13 · чисто · вход: окружение GIT/HARNESS/ORCH/S136 очищено; synthetic-secret вне проекта/индекса, настоящие credentials не читаются · - · -
- К-14 · чисто · вход: HONEST_NEIGHBOR каждой обманки; старая станция не краснит pinned-политику, допустимая другая модель и байты каталога зелены · - · -
- К-15 · чисто · вход: --catalog и source.json cases/links, context.py frozen/intersections; числа выводит механизм, контракт не замораживает состав клеток · - · -
- К-16 · чисто · вход: рисковый класс; НЕ ЗАЩИЩАЕТ называет сознательную rc1-классификацию, квоты и доверенный runtime; adversary → reviewer после реализации · - · -
- К-17 · н/п · вход: код станции без продуктовой операции/схемы модели 188 · - · -

## Свидетельство и внешний маршрут

acceptance.py хранит COMMAND/RAW_RC/STDOUT/STDERR в evidence.txt; команды выполняются последовательно с TMPDIR вне копии и pinned shellcheck. `--repair` исполняет шесть адресных проверок и требует rc0 и зелень всего каталога на нынешнем production. Исторический `--before-repair` относится к исходному Б-1, не к конечному пакету. Без `--repair` сохранены прежние двери формы, доступны также `--form`/`--submission`. Полноценная внешняя доставка и вмешательство в живые процессы не заявляются.

После done репо-части консультант через orchestrator приносит сырые команды/rc/время снятия /root/session-pointer.sh и обслуживающего сторожа из запуска, удаления ссылки session-check.json в активных заданиях, установки tracked loop и проверки обоих project-loop с маркером и другой моделью. Root-снимки выявили дополнительные входы boot-sessions.sh (N7/окно reseed) и sh1a-switch.sh (вызов указателя и JSON/r4), а также четыре имени указателя: back/back2/mob/agent. Их снятие и непустой census активных потребителей входят в deployment-раздел контракта; deployment.py сам по себе этих входов не покрывает. install.sh устанавливает loop в /home/harness/bin, не .local/bin; boot исполняет tracked путь в репо. Обязательны sha256 установленного и реально запускаемого loop против принятого репо и rc0 cmp/verify с верным HOME. Это часть реализации И5 до общего done, не пропущенная зелёная дверь черновика; архитектор к /root не имеет write-доступа. Файлы back/mob-loop и startup-task не были предоставлены в root-снимке и не объявлены проверенными. Регрессии 125/136/074/085/093/997 и их точечную миграцию проверяет implementer на финальном носителе.

## Наблюдение процесса

Для общего журнала main, без собственной А-нумерации в wip: прежнее наблюдение — первый честный контроль Б-1 ошибочно пользовался ORCH_N внутри agent (номер loop не экспортирован); закрыто собственным журналом запусков агента. Конструктивный урок арбитража: публикация диагностической строки не является атомарным барьером файлового запроса. Теперь расписания закреплены явными FIFO-сигналами на настоящем loop/tee; интервалы не задаются sleep и прежний чужой отказ не воспроизводился ради подтверждения.

Наблюдение этой пачки для переноса в main-журнал: первоначальный mutant publication-only окрасил также своего честного after-publication соседа (первый сборщик: stabs rc1, ZHIVYH 1; честная модель rc0). Сосед теперь явно задаёт допустимому новому MARK mtime строго больше уже записанного LOG на один наносекундный шаг, если часы файловой системы дали равные значения; это устраняет неоднозначность входа mtime-мутанта, не меняет фазу постановки запроса и не вводит sleep. Сам факт равенства часов в первом прогоне не измерялся; установлен именно ложный красный сосед, не причина нестабильности 085.

## Исторические результаты ремонта Б-1

| Команда | raw rc | Сырой итог |
| --- | --- | --- |
| B --catalog | 0 | KLETKI 31 STABY 17 |
| B --sintaksis | 0 | Python compile, bash -n всех моделей/мутаций и validate_std bash |
| B --model | 0 | KLETKI 31 KRASNYH 0 |
| B --stabs | 0 | STABY 17 ZHIVYH 0; каждая NAMED_RED True HONEST_NEIGHBOR True |
| B --repo . (до production-ремонта) | 1 | KLETKI 31 KRASNYH 2; только loop-early-marker-rc1 и loop-stop-file-rc1 |
| context.py | 0 | FROZEN_SOURCES 153 INTERSECTIONS 423 |

Исторический сборщик: `TMPDIR=/tmp/dev-harness-verify/Architect244c/tmp VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck python3 -B fixtures/workshop_project/shm1_start_244/acceptance.py --repair --before-repair` → rc0, 140.36 с. Это не новый прогон. Нынешний evidence.txt содержит результаты конечного пакета; прежний канон `ab33301a0` и дефектный `1a59694e3` сохранены в нём перед командами. Счёт/предел совпадают с 085 (EARLY_MAX=3, л2); снятие STOP — 085 л5. Ожидания заданы каноном, не прочитаны с диска субъекта.

Вторая мера — `jq '{cases: (.cases | length), stabs: (.links | length), frozen: (.frozen | length), trace_consumers: (.trace_consumers | length)}' fixtures/workshop_project/shm1_start_244/source.json` → rc0, cases=31, stabs=17, frozen=153, trace_consumers=107. Immutable census и intersections.txt не переснимались.

Б-1 → канон/инструмент и адресные клетки: честная модель ограничивает ожидание rc1 отсутствием MARK/GO/STOP, сохраняя прежний переход 085. Мутация refusal-priority возвращает дефектную очерёдность; source.json.links связывает её с ОБЕИМИ независимыми красными входами, а не только с первым. Для каждой красной ветви stabs проверяет свой результат; loop-refusal остаётся зелёным соседом.

Старая просьба о рестарте → адресная клетка loop-stale-marker: marker существует до запуска loop, честный startup-cleanup его снимает; после rc1 сессия ждёт, не перезапускается сама, затем новый marker разрешает новую модель без изменения счётчиков (2/2). Мутация stale-marker-permits убирает снятие MARK при старте и красна только на этой ветви; loop-refusal без старого marker остаётся зелёным. Каталог проверяется context.py против закреплённых CASES/LINKS; общий случай triples в links означает несколько обязательных красных входов и последнего зелёного соседа.

## Граница конечного пакета

НЕ ЗАЩИЩАЕТ: от принятия нового маркера между выбором ветви ожидания и публикацией её диагностической строки; журнал не является атомарным барьером разрешения. Маркер после проверки — намеренный запрос следующего запуска; ловцы соблюдения этой границы — адресная клетка 244 в CI и reviewer.

`loop-marker-in-window` ставит новый MARK по FIFO-сигналу before, когда ветвь уже выбрана, а строка ещё не передана настоящему tee. `loop-marker-after-publication` ставит его по сигналу published после завершения настоящего tee, пока шим ещё не вернул управление log. В обоих случаях разрешён ровно один следующий запуск с ORCH_EARLY/ORCH_CRASH=2/2; следующая rc1-сессия без нового MARK достигает блокирующего idle. STOP завершает это ожидание, не разрешая третий запуск. Проверяются точные сообщения обеих сессий и журнал запусков, ожидания сформированы до субъекта.

Связи — кодовый канон context.py/source.json: `rm-after-log` красен на after-publication, сосед loop-refusal зелён; `publication-only` с отсечением MARK по времени записи LOG красен на in-window, сосед after-publication зелён. Последний получает mtime строго новее LOG без ожидания часов; порядок before/published определяется только FIFO. Это обманные реализации, не предлагаемый production-ремонт. Старые loop-early-marker-rc1, loop-stop-file-rc1 и loop-stale-marker сохраняются.

085: причина красных л2/л9 у Adv244c при rc0 у других не установлена. Нагрузка не объявляется доказанной причиной; 085 в этой пачке не менялась и не перезапускалась для подтверждения прежнего отказа. Регресс и полный done/source/форма — у orchestrator на окончательном OBJECT.

## Измеренные результаты конечного пакета

Сборщик: `TMPDIR=/tmp/dev-harness-verify/Architect244m/tmp VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck python3 -B fixtures/workshop_project/shm1_start_244/acceptance.py --repair` → rc0. Команды выполнены последовательно; полный сырой вывод — evidence.txt. Сборщик плюс вторая мера jq заняли 130.98 с.

| Команда | raw rc | Сырой итог |
| --- | --- | --- |
| B --catalog | 0 | KLETKI 33 STABY 19 |
| B --sintaksis | 0 | stdout/stderr пусты; compile включая FIFO-шим, bash -n вариантов, validate_std bash |
| B --model | 0 | KLETKI 33 KRASNYH 0 |
| B --stabs | 0 | STABY 19 ZHIVYH 0 |
| B --repo . | 0 | KLETKI 33 KRASNYH 0 |
| python3 -B context.py | 0 | FROZEN_SOURCES 153 INTERSECTIONS 423 |

Адресные сырые строки:

```text
SCHEDULE loop-marker-in-window PHASES before 1,published 1,before 2,published 2,idle 2 CALLS 2 COUNTERS 2/2
SCHEDULE loop-marker-after-publication PHASES before 1,published 1,before 2,published 2,idle 2 CALLS 2 COUNTERS 2/2
STAB rm-after-log NAMED_RED True HONEST_NEIGHBOR True
STAB publication-only NAMED_RED True HONEST_NEIGHBOR True
```

Вторая мера: `jq '{cases: (.cases | length), stabs: (.links | length), frozen: (.frozen | length), trace_consumers: (.trace_consumers | length)}' fixtures/workshop_project/shm1_start_244/source.json` → rc0, cases=33, stabs=19, frozen=153, trace_consumers=107. Immutable census и intersections.txt не переснимались; `context.py --catalog-write` меняет только cases/links/boundary, затем проверяет прежний снимок, не переписывая frozen-контракт. Production/README/пин меняет следующий implementer; полный новый суд не заявляется.

После вывода границы также в `B --catalog` исполнен только этот адресный CLI повторно: rc0, KLETKI 33 STABY 19 и полная строка НЕ ЗАЩИЩАЕТ; сырой stdout/stderr дописан в evidence.txt отдельно, прежний результат сборщика не переписан.
