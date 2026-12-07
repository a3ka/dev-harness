# СДАЧА 244 — Ш-М1: модель не запирает старт

ПРЕДМЕТ: только Ш-М1 п.1–4 PLAN-DELTA / MODEL-SWITCH К-1, К-4, К-5; production не изменён. Рисковый класс по безопасности допуска, не по тарифам. Замены 136/2, 125/1, 085/3, 074/1 утверждены словом R-0749 (V-0308, через консультанта 2026-12-07 ~20:55 UTC), дословная цитата — §Совместимость контракта; строка РАЗРЕШИЛ — при freeze, owner-строка плана остаётся отдельной предпосылкой. Внешняя доставка не исполнена архитектором и не выдается за лабораторную зелень.

## Двери

- Catalog · bash fixtures/workshop_project/shm1_start_244/red_shm1_start_244.sh --catalog · 0 · 0
- Syntax · bash fixtures/workshop_project/shm1_start_244/red_shm1_start_244.sh --sintaksis · 0 · 0
- Model · bash fixtures/workshop_project/shm1_start_244/red_shm1_start_244.sh --model · 0 · 0
- Stabs · bash fixtures/workshop_project/shm1_start_244/red_shm1_start_244.sh --stabs · 0 · 0
- Context · fixtures/workshop_project/shm1_start_244/context.py · 0 · 0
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
- К-09 · чисто · вход: model/cache/both, установка≠станция и её отрицательные политика/роль/правила/расширение, cache-link/history-link, launcher rc1/2, crash/clean и marker · - · -
- К-10 · чисто · вход: rc/точные строки INFO/РАСХОЖДЕНИЕ, канонические байты trace, NUL-argv launcher, отсутствие omp при отказе, счёт запусков до/после marker · - · -
- К-11 · чисто · вход: ожидания в памяти до субъекта; immutable git archive base; future-trace-other/future-session-installation с новой собственной и чужой frozen-ссылкой установки · - · -
- К-12 · чисто · вход: gen-harness — канон prompt/правил/ролей, compile Python, bash -n, pinned validate_std bash; context.py генерирует source/intersections · - · -
- К-13 · чисто · вход: окружение GIT/HARNESS/ORCH/S136 очищено; synthetic-secret вне проекта/индекса, настоящие credentials не читаются · - · -
- К-14 · чисто · вход: HONEST_NEIGHBOR каждой обманки; старая станция не краснит pinned-политику, допустимая другая модель и байты каталога зелены · - · -
- К-15 · чисто · вход: --catalog и source.json cases/links, context.py frozen/intersections; числа выводит механизм, контракт не замораживает состав клеток · - · -
- К-16 · чисто · вход: рисковый класс; НЕ ЗАЩИЩАЕТ называет сознательную rc1-классификацию, квоты и доверенный runtime; adversary → reviewer после реализации · - · -
- К-17 · н/п · вход: код станции без продуктовой операции/схемы модели 188 · - · -

## Свидетельство и внешний маршрут

acceptance.py хранит COMMAND/RAW_RC/STDOUT/STDERR в evidence.txt; команды выполняются последовательно с TMPDIR=<копия>/tmp/j и pinned shellcheck. Полноценная production-реализация, заморозка и внешнее вмешательство в живые процессы не заявляются.

После done репо-части консультант через orchestrator приносит сырые команды/rc/время снятия /root/session-pointer.sh и обслуживающего сторожа из запуска, удаления ссылки session-check.json в активных заданиях, установки tracked loop и проверки обоих project-loop с маркером и другой моделью. Root-снимки выявили дополнительные входы boot-sessions.sh (N7/окно reseed) и sh1a-switch.sh (вызов указателя и JSON/r4), а также четыре имени указателя: back/back2/mob/agent. Их снятие и непустой census активных потребителей входят в deployment-раздел контракта; deployment.py сам по себе этих входов не покрывает. install.sh устанавливает loop в /home/harness/bin, не .local/bin; boot исполняет tracked путь в репо. Обязательны sha256 установленного и реально запускаемого loop против принятого репо и rc0 cmp/verify с верным HOME. Это часть реализации И5 до общего done, не пропущенная зелёная дверь черновика; архитектор к /root не имеет write-доступа. Файлы back/mob-loop и startup-task не были предоставлены в root-снимке и не объявлены проверенными. Регрессии 125/136/074/085/093/997 и их точечную миграцию проверяет implementer на финальном носителе.

## Наблюдение процесса

Для общего журнала main, без собственной А-нумерации в wip: часть Ш-М1 находится вне Git-дерева (/root указатель/сторож и задания консультанта), тогда как агенту разрешена запись только в своей копии. Цена — явная граница доставки и вопрос исполнителю до конструирования; закрытие — отдельное живое свидетельство консультанта до done, лаборатория его не заменяет. Предложение не является самостоятельным разрешением менять внешние файлы.

## Измеренные результаты конструкции

| Команда | raw rc | Сырой итог |
| --- | --- | --- |
| B --catalog | 0 | KLETKI 28 STABY 15 |
| B --sintaksis | 0 | Python compile, bash -n всех моделей/мутаций и validate_std bash |
| B --model | 0 | KLETKI 28 KRASNYH 0 |
| B --stabs | 0 | STABY 15 ZHIVYH 0; каждая NAMED_RED True HONEST_NEIGHBOR True |
| B --repo . | 1 | KLETKI 28 KRASNYH 15; адресные изменения К-1/К-4/К-5, без NOT_IMPLEMENTED |
| context.py | 0 | FROZEN_SOURCES 153 INTERSECTIONS 423 |

Полный сырой вывод — evidence.txt. Вторая мера jq по source.json: cases=28, stabs=15, frozen=153, trace_consumers=107; отдельный Python-каталог и генератор канона дают те же величины. Прежняя production-батарея остаётся красной до implementer, что является ожидаемым результатом этой пачки, не поломанной проверкой. Оба счётчика после маркера наблюдаются самим следующим процессом (2/2); ложная запись изменения при равной трассе имеет отдельное красное предъявление.

Форматный ремонт до сдачи: добавлены обязательный раздел «Незаполненные требования» и заголовок, завершающий секцию ПРОВОДКА; --grammar получает оба документированных аргумента. На перегруженном хосте полный В1-прогон однажды превысил жёсткие 60 с check_spec_ready. Причина устранена адресным --case trace-other только для дешёвой пробы В1; полные B --repo/--model/--stabs и все их инварианты остаются обязательными и не сужены. В стаб-паке неверное ожидание маркера на crash теперь наблюдается как предметный RED по живому состоянию, не как инфраструктурный timeout. Ошибки сборщика не засчитывались за смерть стаба.


Итог правки R-0749 на базе 979c60917: context.py --write → rc0, FROZEN_SOURCES 153 INTERSECTIONS 423; source.json и intersections.txt не зависят от изменённой прозы и сохраняют прежний immutable census. acceptance.py → rc0 за 187.17 с: все команды формы/модель/стабы rc0, production-before rc1 по предмету. Финальный check_sdacha --run с SDACHA_TIMEOUT_SEK=900 SDACHA_BUDZHET_SEK=3000 → rc0 за 163.54 с, «СДАЧА: лист зелёный (двери=10 карта=17/17 дельта=0)»; Precision включён в двери листа. Сырые stdout/stderr/rc — evidence.txt. Таблица замен соответствует четырём frozen-обязательствам слова R-0749; make_task/env-default и Ш-М2…М4 остаются вне номера, прочие обещания не ослаблены. Новая строка разрешения, production, freeze и внешние действия не выполнялись.

Наблюдение для общего журнала main (без А-номера/коммита журнала в wip): root-снимки нужны до фиксации deployment-приёмки — прежняя проба не видела повторный запуск сторожа из boot и JSON-ворота sh1a-switch, а также называла иной путь установки loop. Цена — неполное доказательство снятия указателя; закрыто уточнением внешней приёмки по предоставленным снимкам, живое свидетельство остаётся за консультантом.
