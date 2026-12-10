accept
OBJECT=238da2956f0fea7143e60cd20d4824936a9be5de
СУД: repo=dev-harness; предмет=245; фаза=реализация; роль=reviewer; вызов=1; сессия=Rev245c; модель-план=tier audit @opus (fallback @gpt-sol); модель-факт=anthropic/claude-opus-5-5; SHA=238da2956f0fea7143e60cd20d4824936a9be5de; контракт=frozen/contracts/245/2; предыдущий=verdicts/adversary/contracts-245-impl-v2-vyzov1.md (Adv245c accept); исключение=R-0828/V-0389

## Вердикт

accept. Против обязательств v2 (V2-а…V2-г, И4/И5) нарушения в production не найдено. Блокирующих находок нет, поэтому файла `.review/` нет. Остаток К-09 (батарея adversary) относится к тесту, а production-код честный: это СОВЕТ, ловец architect (judges.policy testFinding=residual). Он не блокирует.

## Проверенное (команда → rc, сырые строки)

Среда для всех прогонов: `env -i PATH="$PATH" HOME=<cwd>/tmp/h TMPDIR=<cwd>/tmp/t LANG=C.UTF-8 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck`, cwd = собственная копия, `B = bash fixtures/workshop_project/odin_klass_dyry_245/red_odin_klass_dyry_245.sh`. Установлены omp/18.18.8, node и strace.

1. ОБЛАСТЬ ПРАВКИ.
   - `git diff origin/main...238da2956 --stat` → `.omp/config.yml | 15 +`, `.omp/extensions/spawn-guard.ts | 22 +-` (2 files, +29/−8). Оба файла входят в `ЗОНА implementer-glm` (frozen/contracts/245/2:114).
   - `git diff origin/main...238da2956 -- contracts/245-odin-klass-dyry-sessii.md fixtures/workshop_project/odin_klass_dyry_245/ | wc -l` → `0`: контракт и батарея не менялись, подгонки проверки под код нет.
   - Коммиты: 5886b52fd (implementer, одна задача: V2-а + V2-г), e504bf7c7 и 238da2956 (merge оркестратора). Атомарно, со ссылкой на предмет.
2. V2-а / V2-б, значение и порядок. В конфиге `extensionHandlers.toolCallTimeoutMs: 1900000`. В коде `SPAWN_BUDGET_MS=1800000`, `SPAWN_KILL_GRACE_MS=1000`, `SPAWN_REAP_WAIT_MS=2000` (spawn-guard.ts:458–461). Считаю сам: 1800000+1000+2000=1803000 < 1900000, резерв 97000. Это совпадает с V2-а.
   - Своя мера: `omp config get extensionHandlers.toolCallTimeoutMs --json` в копии → rc0 `"value": 1900000, "type": "number"`.
   - Контроль: тот же вызов в каталоге, куда выгружен `git archive origin/main .omp/config.yml` → rc0 `"value": 30000`. Значит, значение даёт именно правка конфига, а не посторонний глобальный конфиг.
3. СЫРОЙ ВЫВОД, полный прогон один раз, без параллельных задач: `B --repo .` → `CELLS 37 FAILURES 0`, `RC_FULL=0`. Строки, к которым это относится:
   - `ok hook-bare-rc2`;
   - `ok config-timeout-above-budget` (value 1900000);
   - `OBSERVED hook-consumer-race {"consumerTimeoutMs": 5000, "decisionMs": 2011, "decidedBy": "hook", "decision": {"block": true, "reason": "NOT_IMPLEMENTED: ODIN_KLASS_SPAWN_TIMEOUT"}, … "liveAtDecision": [], "liveAfterDecision": [], "eventsAtDecision": [], … "events": []}`.
4. Режимы приёмки, каждый отдельным последовательным прогоном:
   - `B --model` → rc0, `CELLS 37 FAILURES 0`;
   - `B --stabs` → rc0, `STABS 38 ЖИВЫХ 0`. Среди них `hook-outlives-consumer` и `start-after-consumer-decision`: `NAMED_RED True HONEST_NEIGHBOR True CONSUMER_LATE_EFFECT …`;
   - `B --catalog` → rc0;
   - `B --sintaksis` → rc0.
5. КРАСНОЕ предъявлено своей мерой. Во временной мутации копии выполнил `git checkout origin/main -- .omp/extensions/spawn-guard.ts .omp/config.yml`. Результаты на production до v2:
   - `B --repo . --case config-timeout-above-budget` → rc1 `RED config-timeout-above-budget CONSUMER_TIMEOUT_BELOW_BUDGET 30000`;
   - `B --repo . --case hook-bare-rc2` → rc1 `RED hook-bare-rc2 HOOK_REASON {'block': True, 'reason': 'использование:'}`;
   - честный сосед `--case hook-ok` → rc0.
   Дерево вернул командой `git checkout HEAD -- …`. После этого `git status --short` и `git diff HEAD --stat` пусты.
6. ПОДГОНКА (К-09). `grep использование|usage .omp/extensions/spawn-guard.ts` находит слово только в комментарии (строка 476). В коде правило общее: `terminalReason(stderr, status === 1)` (строка 553). Голую строку разрешено считать причиной только при rc1, литералов батареи в коде нет.
   - Независимая проба (не повтор мутации adversary). Скрипт `tmp/variant245.py` делает копию батареи с другим литералом двери и прогоняет её на production кандидата.
   - Голая строка rc2 `DOOR_BARE_RC2_REV245 x` → `--case hook-bare-rc2` rc0 `ok hook-bare-rc2`: ZAMOK_BROKEN выдаётся при любой голой строке, не только при литерале батареи.
   - Голая строка rc1 `DOOR_BARE_RC1_REV245 y` → rc1 `RED … {'block': True, 'reason': 'DOOR_BARE_RC1_REV245 y'}`: для rc1 голая причина 157 сохранена, и клетка различает эти два случая.
   - Временные каталоги проб удалены, дерево чистое.
7. Регрессия.
   - `bash fixtures/workshop_project/odin_agent_140/red_odin_agent_140.sh` → rc0 (`CLOSURE_SVJAZI 6 ZHIVYH 0`).
   - Через батарею 245 зелены отказы и пропуск хука: hook-ok (rc0 → пропуск), hook-warning, hook-warning-only, hook-map-timeout, hook-deadline, hook-config, hook-once.
   - Голая причина rc1 по 157 сохраняется (п.6).

## ОСТАТОК (контракт 192; сначала проверены строки, где ловец — reviewer)

- ОСТАТОК: НЕ ЗАЩИЩАЕТ v2 «откат настройки станции к 30000» — не укусил. Дифф ставит 1900000 (`.omp/config.yml`, блок `extensionHandlers`), распарсенное значение равно 1900000. Откат ловит клетка config-timeout-above-budget: при 30000 она красна (п.5).
- ОСТАТОК: НЕ ЗАЩИЩАЕТ v2 «внешняя отмена / SIGKILL потребителя / отказ ядра» — не укусил. Дифф не трогает канал отмены и не придумывает ctx.signal: в изменённых строках spawn-guard.ts нет ни signal, ни abort.
- ОСТАТОК: НЕ ЗАЩИЩАЕТ «подмена доверенного runtime/установки/кеша тем же uid» — не укусил. Пин установки, digest и кеш диффом не затронуты.
- ОСТАТОК: К-09 (Adv245c) — укусил как остаток теста. Причина: клетка hook-bare-rc2 предъявляет единственный литерал `использование:` (probe.py:459). Обманный код, исключающий ровно этот литерал, проходит батарею. Production-код честный (п.6). СОВЕТ, ловец architect: параметризовать клетку вторым произвольным голым литералом rc2 или случайной строкой. Свойства закрытия Б-1 (а)–(в) батарея покрывает: распарсенное значение (config-timeout-above-budget), решение хука до потребителя с KILL группы и отсутствие START, живых pid и event-file (hook-consumer-race плюс стабы hook-outlives-consumer, start-after-consumer-decision, consumer-timeout-low, у всех NAMED_RED). К-09 касается только V2-г и требования «произвольная голая строка».

## Советы (не блокируют)

- С-1 (implementer). В `.omp/extensions/spawn-guard.ts:493–494` правка удалила строку комментария `// START, ни живого внука после возврата). Результат rc 0 — пропуск; rc 1/2 —`. Комментарий перед judgeAsync теперь обрывается: «(ни отложенного // блок с терминальной причиной…». Поведение не затронуто, но документирующий текст искажён.
- С-2 (implementer/orchestrator). `ops/server/README.md:335–341` описывает бюджет хука 1800000 мс, но не говорит, что он зависит от `extensionHandlers.toolCallTimeoutMs ≥ 1900000` в проектном конфиге. Контракт v2 этого не требует, это совет для оператора станции.

## Паразитная сложность (050)

- `.omp/config.yml` `extensionHandlers.toolCallTimeoutMs`. (1) Требуется V2-а. (2) Состояние явное: конфиг виден через `omp config get`. (3) Правки одного свойства затрагивают 1 файл плюс константы spawn-guard; число файлов не выросло. (4) Одно скалярное значение. (5) Потребитель — клетка config-timeout-above-budget. Повтора логики нет. ESSENTIAL.
- `terminalReason(text, bareReason)`. (1) Требуется V2-г. (2) Состояние явное: аргумент. (3) 1 файл. (4) Один булев аргумент вместо отдельной функции, интерфейс минимален. (5) Потребитель — клетка hook-bare-rc2 и наследие 157. ESSENTIAL.

## Сверки

СВЕРКА-АРХИТЕКТУРЫ: не применимо. Контракт 245 говорит «АРХИТЕКТУРА: не применимо — инструмент станции, продуктовой операции модели 188 нет». Размещение (`.omp/`), зависимости и писатели не меняются, bindings.json не затронут, долг не расширен, diff модели — нет.
СВЕРКА-СТАНДАРТОВ: AGENTS.md не объявляет docs/ARCHITECTURE.md и docs/CODING-STANDARDS.md (grep пуст), сверять не с чем. Форма модуля сохранена: изменение локально в terminalReason/judgeAsync.
ПРОВОДКА: guard=scripts/zamok_predmeta.sh. Дверь вызывается через judgeAsync без смены argv и корней: hook-once и hook-ok зелены. ПРОВОДКА-ЭНФОРСМЕНТ обоснована: это ремонт существующего потребителя, новой поведенческой нормы роли нет.

## Непроверенное и БЛОК-СРЕДЫ

- `python3 -B fixtures/workshop_project/spawn_guard_157/probe.py` → rc1 `KLETKI subject 59 KRASNYH 56`, `--stabs` → rc2 `KLETKI model 59 KRASNYH 56`. Это БЛОК-СРЕДЫ, а не FAIL. Хук разрешает корень состояния как предка пути копии (`/home/harness/.local/state/dev-harness-sessions/c907157c/zamok`, см. `CASE … KRASNO`). Копия судьи лежит внутри дерева живой сессии, а probe ждёт корень в своём scratch. Контроль: на production до v2 (`git checkout origin/main -- …`) получается та же картина, rc1 `KLETKI subject 59 KRASNYH 56`. Дифф ни при чём. Посторонних event-файлов мои прогоны не оставили: единственный `.zamok140-event-3802270-…json` датирован 2026-12-05. Семью 157 оркестратору нужно прогнать в CI или в копии вне дерева сессий.
- Семью 235 (`zakryt_spawn_235`, около 1640 с по ci-steps) и семьи 104/174/215, 016/026/030, 171, 239 сам не перезапускал: дифф их файлов не трогает. Это обязанность CI.
- Реальное ожидание 1800 с, внешнюю отмену и другие платформенные пути конфигурации не проверял (часть из них явно вне обещания). Отдельной ts/lint-проверки в package.json нет, синтаксис проверяет `B --sintaksis` (node --check) → rc0.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Rev245c` → rc0, полный stdout:
```
reviewer	anthropic/claude-opus-5-5	allowed	Rev245c	238da2956f0fea7143e60cd20d4824936a9be5de
reviewer	anthropic/claude-opus-5-5	allowed	Rev245c	238da2956f0fea7143e60cd20d4824936a9be5de
```

## Чего недостаёт до done

Для reviewer — ничего. Оркестратору остаётся:
- прогнать CI-шаг `check:odin-klass-dyry-245-family-selftest` и семьи 157/235 на OBJECT, в среде, где корень состояния не совпадает с деревом живой сессии;
- записать станционный замер `--sudit`;
- передать architect СОВЕТ К-09, implementer — С-1 и С-2 (по желанию).
