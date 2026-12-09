# СДАЧА 245 v2 — порядок таймаутов потребителя

Основание: R-0828 / V-0389 и решение оркестратора task-245-v2-arch2.md. Предыдущий замер отсутствующего invocation AbortSignal используется как установленный факт, а не повторяется как блокер. И1–И5 и Frontier не меняются. Текущая авторская приёмка отделена от исторических прогонов в evidence.txt секцией `245 V2 BEFORE_IMPLEMENTATION`; последний такой раздел относится к этой пачке. Production и настройка живой станции не изменены.

## Двери

- Catalog · bash fixtures/workshop_project/odin_klass_dyry_245/red_odin_klass_dyry_245.sh --catalog · 0 · 0
- Syntax · bash fixtures/workshop_project/odin_klass_dyry_245/red_odin_klass_dyry_245.sh --sintaksis · 0 · 0
- Model · bash fixtures/workshop_project/odin_klass_dyry_245/red_odin_klass_dyry_245.sh --model · 0 · 0
- Stabs · bash fixtures/workshop_project/odin_klass_dyry_245/red_odin_klass_dyry_245.sh --stabs · 0 · 0
- ProductionBeforeV2 · bash fixtures/workshop_project/odin_klass_dyry_245/red_odin_klass_dyry_245.sh --repo . · 1 · 1
- Context · fixtures/workshop_project/odin_klass_dyry_245/context.py · 0 · 0
- Spec · bash scripts/check_spec_ready.sh . contracts/245-odin-klass-dyry-sessii.md · 0 · 0
- WiringGrammar · bash scripts/check_provodka.sh --grammar . contracts/245-odin-klass-dyry-sessii.md · 0 · 0

## Карта классов

- К-01 · чисто · вход: назначенный последовательный acceptance.py --before-v2; текущие rc и полные потоки в последней секции evidence.txt; это сдача красных тестов, не done production · - · -
- К-02 · чисто · вход: один отказ Rev245 Б-1, уточнённый порядок таймаутов по task-245-v2-arch2.md; О-1 и С-1 в ранее выданной раздаче · - · -
- К-03 · чисто · вход: И1–И5/Frontier сохранены; замены 104/140/239 по R-0756, v2 по R-0828/V-0389; другие frozen-тексты не правятся · - · -
- К-04 · чисто · вход: context.py --snapshot --write генерирует source.json/intersections.txt и строки контракта; оба направления вложенности, одинаковые роли, роли с дефисом, исключены verdict-каталоги · - · -
- К-05 · чисто · вход: до реализации ровно два RED: hook-bare-rc2 и config-timeout-above-budget; после реализации полная Production обязана стать rc0 · - · -
- К-06 · чисто · вход: нет snapshot/runtime, пустой control, nonunique mutation anchor и сбой strace дают rc2 NOT_IMPLEMENTED, не поимку стаба · - · -
- К-07 · чисто · вход: настоящие CLI/Git/parser/strace; настоящий hook и H/U из бинаря omp, без выдуманного ctx.signal · - · -
- К-08 · чисто · вход: model.LINKS; каждый стаб проверяется только на своей различающей клетке и зелёном соседе; красный базовый контроль не засчитывается · - · -
- К-09 · чисто · вход: прежние сценарии И1–И5; О-1 gc-empty-wide/hook-warning-only/kids-count/cache-error; v2 config-timeout-above-budget/hook-consumer-race/hook-bare-rc2 · - · -
- К-10 · чисто · вход: раздельные rc/stdout/stderr, точные причины, ledger/HEAD, event cleanup, живые pid и источник решения потребителя · - · -
- К-11 · чисто · вход: ожидаемые результаты в памяти до субъекта; ledger читается как наблюдение, не oracle; ожидание пустого ledger не выводится из диска субъекта · - · -
- К-12 · чисто · вход: штатный omp config get --json, настоящий parser, Python compile, node --check, pinned validate_std bash; census механический · - · -
- К-13 · н/п · вход: синтетические журналы/профили/refs, секреты и credentials не читаются · - · -
- К-14 · чисто · вход: честная модель, индивидуальный зелёный сосед каждого стаба и production hook-consumer-race с соблюдённым порядком · - · -
- К-15 · чисто · вход: каталог и census считают данные кода; контракт не фиксирует число клеток/стабов или привязки · - · -
- К-16 · чисто · вход: риск допуска судей; граница внешней отмены и нарушения порядка явно названа с ловцами config-timeout-above-budget/reviewer · - · -
- К-17 · н/п · вход: инструмент станции, продуктовой операции/writers/scope_id модели188 нет · - · -

## Дельта

ПРЕДЫДУЩИЙ ВЕРДИКТ: verdicts/critic/contracts-245-v1.md

- К-07 · снятие · bash fixtures/workshop_project/odin_klass_dyry_245/red_odin_klass_dyry_245.sh --model --case cache-future-verdict · 0 · 0
- К-11 · снятие · bash fixtures/workshop_project/odin_klass_dyry_245/red_odin_klass_dyry_245.sh --model --case cache-future · 0 · 0
- К-08 · клетка · bash fixtures/workshop_project/odin_klass_dyry_245/red_odin_klass_dyry_245.sh --model --case hook-once · 0 · 0

Прежняя дельта critic сохранена: произвольный новый достижимый critic-вердикт законно добавляет предупреждение без повторного parser exec; собственный/чужой frozen при прежней выборке не меняет результат. hook-once наблюдает ровно одно реальное исполнение с прежними argv/корнями. Подробные исторические измерения остаются в evidence.txt, а не выдаются за новый прогон.

## v2: конструкция и способ закрытия

Б-1 — канон/инструмент: штатный config задаёт 1900000 мс, распарсенное value проверяется реальным omp. Порядок: 1800000 + 1000 kill-grace + 2000 reap < 1900000, резерв 97000 мс. Прямой вызов handler больше не считается достаточным: hook-consumer-race исполняет H/U из установленного бинаря, consumer timeout 5000 мс, ODIN_KLASS_SPAWN_TIMEOUT_MS=1000, дверь пишет START через 6500 мс. Дверь и рабочий потомок игнорируют TERM, поэтому предъявляется KILL группы. Решение должно прийти от хука по бюджету, оба наблюдаемых pid мертвы уже при решении, ledger пуст и event-file удалён. Наблюдение продолжается до 7000 мс, за окном потенциального START. Отсутствующий процессный witness не считается пустой зеленью.

Адресные мутации и честные соседи — model.LINKS (код). hook-outlives-consumer поднимает фактический бюджет хука до 10000 мс при consumer=5000; start-after-consumer-decision оставляет процессы жить, отключая group kill. На обеих потребитель решает первым, живые pid существуют в момент отказа, затем появляется START; это различающие конформные предъявления CONSUMER_LATE_EFFECT. consumer-timeout-low отдельно возвращает распарсенное значение конфига к 30000. hook-ok остаётся зелёным соседом. Требование hook-abort-signal и его каталог удалены; модель не обещает несуществующий runtime API.

С-1 — клетка hook-bare-rc2 красна до implementer: голая usage-строка rc2 должна дать ZAMOK_BROKEN, а прежний rc1 DOOR_DENY_157 сохраняется. О-1 — адресные клетки: gc-exit-first красен на gc-empty-wide, hook-warning-ok на hook-warning-only, kids-lines на kids-count; cache-tool-failure даёт именованный RED cache-error, не traceback. Прежние стабы сохранены.

НЕ ЗАЩИЩАЕТ: при нарушении порядка таймаутов (например, rollback к 30000) эффекты двери остаются; ловцы — config-timeout-above-budget и reviewer. Внешняя отмена invocation не передаётся хукy в omp 18.18.8; ловцы — оператор/изоляция/reviewer. Это не отменяет обязательства И5 о собственном timeout хука.

## Сквозной перечень транспорта (С-4)

`scripts/models_actual.sh` на production b337578df; номера до v2, файл автором не изменяется:

| Строки | Данные / потребитель / граница |
| --- | --- |
| 142,249 | find→sort -z→cut -z→mapfile -d '': оба списка ПУТЕЙ NUL-терминированы |
| 128→144,251 | селектор printf '%s\\0'→оба mapfile -d '': ПУТИ |
| 126–127,185 | `${f##*/}` / `${...%.jsonl}`: basename без потери конечного LF; `.jsonl` сохранено особо; literal comparison |
| 207,214,228 | while/read: JSONL-квитки, model_change, id/target; НЕ пути |
| 165,209,211,216,217,226 | printf→grep/sed: текст заголовка/поля JSONL; НЕ пути |
| 234 | внешний TSV; НЕ внутренний транспорт пути |
| 85 | printf→sha256sum: байты канонического корня; НЕ список |
| 141,257,288,293–294 | TAB-константа и внешний человекочитаемый отчёт |
| 98,101,111,146,148,150,187,238,245,247,253,255 | диагностические printf; не внутренние разделители |
| 157,164,171,189,203,263,264 | grep/sed/jq/date получают `"$f"` непосредственно как argv |
| 244,246 | чтение установочных роли/конфига; путь фиксирован, не список JSONL |
| 266,271–273 | kids_dir quoted; find -print0→tr -cd '\\0'→wc -c считает файлы, grep читает роли рекурсивно |

## Воспроизведение и downstream

Назначенная команда: `env -i PATH="$PATH" HOME=/tmp/odin245w-7ZfXNL5x TMPDIR=/tmp/odin245w-7ZfXNL5x LANG=C.UTF-8 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck python3 -B fixtures/workshop_project/odin_klass_dyry_245/acceptance.py --before-v2`. Тяжёлые команды идут последовательно. Полные команды/rc/elapsed/stdout/stderr сохраняет evidence.txt. С-3: вывод `ok` не несёт конечных пробелов; старые конечные пробелы очищены при сохранении свидетельства.

После implementer ProductionBeforeV2 заменяется на Production с rc0; acceptance.py без --before-v2 требует rc0 production и исполняет downstream-двери. Вся семья, check_sdacha --run, pre_critic/freeze, scoped 104/174/215/222/GC/spawn/class/cache, CI и живой --sudit остаются потребителями оркестратора/reviewer, а не заявленной автором зеленью. Автор не правит production, не меняет модель/тир, не запускает платных судей и не делает push.

## Наблюдение процесса — только для main

Класс: конструкция seam и проверка существующего API. Источник: предыдущий замер architect-v и решение task-245-v2-arch2.md. Отсутствие invocation signal нельзя исправить фиктивным ctx.signal; для варианта А достаточен порядок собственных бюджетов с реальным потребителем. Закрыто локально переносом обещания с недоступной отмены на доступный bounded wait, без правки omp. Остаток произвольной внешней отмены явно назван; ловцы Main/critic/reviewer. Общий журнал и номера А-NN в wip не изменяются.

## Измеренный итог этой пачки

Копия: `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/t2b901872a/m`, ветка `wip/245/architect-ww`. Адрес WORKTREE из задания — адрес доставки, не место записи. Исходный HEAD оказался b337578df, вопреки описанию входа; доступный локальный commit 25126a5f2399128359b88ad66ce20b10ad06678d выбран основанием новой разрешённой локальной ветки. Production от этого не изменён.

Назначенный acceptance.py --before-v2 завершился rc0 за 962.28 с. Сырые потоки — evidence.txt: последняя секция `245 V2 BEFORE_IMPLEMENTATION`. Отдельный предварительный context.py --snapshot --write → rc0, FROZEN_SOURCES 145 INTERSECTIONS 365 CELLS 37 MISSING 0.

| Команда | rc | Наблюдение |
| --- | --- | --- |
| consumer_source.py | 0 | настоящий исходник H/U из бинаря omp |
| B --catalog | 0 | CELLS 37 STABS 38 |
| B --sintaksis | 0 | Python/Node/pinned shellcheck |
| B --model | 0 | CELLS 37 FAILURES 0 |
| B --stabs | 0 | CELLS 37 FAILURES 0; STABS 38 ЖИВЫХ 0 |
| B --repo . | 1 | CELLS 37 FAILURES 2: ровно hook-bare-rc2 и config-timeout-above-budget |
| context.py | 0 | FROZEN_SOURCES 145 INTERSECTIONS 365 CELLS 37 MISSING 0 |
| check_spec_ready.sh | 0 | OK |
| check_provodka.sh --grammar | 0 | stderr пуст |

```text
RED hook-bare-rc2 HOOK_REASON {'block': True, 'reason': 'использование:'}
RED config-timeout-above-budget CONSUMER_TIMEOUT_BELOW_BUDGET 30000
OBSERVED hook-consumer-race {"consumerTimeoutMs": 5000, "decisionMs": 2014, "decidedBy": "hook", "decision": {"block": true, "reason": "NOT_IMPLEMENTED: ODIN_KLASS_SPAWN_TIMEOUT"}, "atDecision": "", "afterDecision": "", "pidsAtDecision": ["1746022", "1746024"], "liveAtDecision": [], "liveAfterDecision": [], "eventsAtDecision": [], "hookLateResult": {"block": true, "reason": "NOT_IMPLEMENTED: ODIN_KLASS_SPAWN_TIMEOUT"}, "exposed": false, "events": []}
ok hook-consumer-race
CELLS 37 FAILURES 2
STABS 38 ЖИВЫХ 0
```

Для обоих новых race-стабов исход решения `consumer-timeout`, START после решения и живые pid при решении наблюдались прямо: hook-outlives-consumer — 5006 мс; start-after-consumer-decision — 5008 мс. У обоих NAMED_RED True HONEST_NEIGHBOR True и CONSUMER_LATE_EFFECT. Честная модель дала решение хука за 1115 мс; production — за 2014 мс, без эффекта/потомков. Разница соответствует существующему kill-grace; новый канал отмены не подменялся.

После измерения только уточнена приёмочная проза контракта: внешние HOME/TMPDIR и два ожидаемых RED вместо исторической красноты trace-mixed. Код клеток/модели/census не менялся. Финальные done/pre_critic/платные суды, live --sudit и CI не запускались.
