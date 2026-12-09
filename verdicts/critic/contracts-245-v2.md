accept
OBJECT=24f0ac715699daceed396eac099624f9fefb06f6
СУД: repo=dev-harness; предмет=245; фаза=контракт v2; роль=critic; вызов=1/2; модель-план=openai-codex/gpt-6.1-terra; сессия=Crit245a; SHA=24f0ac715699daceed396eac099624f9fefb06f6; предыдущий=verdicts/critic/contracts-245-v1.md accept (Crit245b, OBJECT eb18fb430); исключение=нет

# Вердикт critic 245 v2 (порядок таймаутов настоящего потребителя, вызов 1/2, полный)

Копия: `/tmp/dev-harness-verify/dev-harness-worktrees/c907157c/Crit245a/m` — `git clone` с собственным
.git, origin = `ssh://git@github.com/a3ka/dev-harness.git`. `git remote -v` → origin; `git fetch origin
wip/245/critic-v2`; `git switch -C wip/245/critic-v2 24f0ac715699daceed396eac099624f9fefb06f6`;
`git rev-parse origin/wip/245/critic-v2` = `git rev-parse HEAD` = OBJECT — совпали. Вердикт коммичу
на `wip/245/critic-v2` (ветка задания). Расхождение грамматики: `pre_judge.sh setup/verdict` принимает
только `wip/245/critic`, поэтому обе формы прогнаны на локальной ветке `wip/245/critic` ТОГО ЖЕ OBJECT
(24f0ac715), затем HEAD возвращён на `wip/245/critic-v2`; рабочие байты вердикта не менялись. Это
особенность вызова, не дефект предмета.

`bash scripts/pre_judge.sh setup --repo "$PWD" --object 24f0ac715… --subject 245 --role critic` → rc 0
(OBJECT/JUDGE_SCRATCH/JUDGE_BRANCH). Официальные ворота `pre_critic.sh` — оркестратора, не повторял.
HOME/TMPDIR — отдельный scratch вне копии (`…/Crit245a/scratch`), прогоны последовательные,
`env -i PATH LANG=C.UTF-8 VALIDATE_STD_SHELLCHECK=…/shellcheck/0.11.0/shellcheck`.

## Что проверено (команда → rc)

- `B --catalog` → 0: `CELLS 37 STABS 38`, у каждой привязки NAMED_RED/HONEST_NEIGHBOR (своим прогоном).
- `B --sintaksis` → 0.
- `B --repo .` → 1: `CELLS 37 FAILURES 2`, адресный RED РОВНО `hook-bare-rc2`
  (`HOOK_REASON {'block': True, 'reason': 'использование:'}`) и `config-timeout-above-budget`
  (`CONSUMER_TIMEOUT_BELOW_BUDGET 30000` из распарсенного `omp config get … --json`); остальные 35
  клеток зелены, включая `hook-consumer-race` (сырой JSON ниже).
- `B --repo .` клетка hook-consumer-race (настоящий hook кандидата, H/U из установленного бинаря
  omp/18.18.8, дверь TERM-игнорирует и пишет START через 6500 мс, ODIN_KLASS_SPAWN_TIMEOUT_MS=1000,
  наблюдение до 7000 мс): `{"consumerTimeoutMs": 5000, "decisionMs": 2012, "decidedBy": "hook",
  "decision": {"block": true, "reason": "NOT_IMPLEMENTED: ODIN_KLASS_SPAWN_TIMEOUT"}, "atDecision": "",
  "afterDecision": "", "pidsAtDecision": ["2968378","2968379"], "liveAtDecision": [],
  "liveAfterDecision": [], "eventsAtDecision": [], "hookLateResult": {"block": true, "reason":
  "NOT_IMPLEMENTED: ODIN_KLASS_SPAWN_TIMEOUT"}, "exposed": false, "events": []}` → ok.
- `python3 -B …/context.py` → 0: `FROZEN_SOURCES 145 INTERSECTIONS 365 CELLS 37 MISSING 0` — census
  симметричен, заявленные числа автора совпали.
- `bash scripts/check_spec_ready.sh . contracts/245-…` → 0 (OK); `bash scripts/check_provodka.sh
  --grammar . contracts/245-…` → 0; `bash scripts/check_ceilings.sh .` → 0 («потолки в порядке»);
  `bash scripts/check_precision_gate.sh "$PWD" contracts/245-…` → 0 (OK) — v2 вводит новый путь зоны
  `.omp/config.yml` и семью case-файлов, гейт прогнан живой командой.
- `SDACHA_TIMEOUT_SEK=1700 SDACHA_BUDZHET_SEK=4800 bash scripts/check_sdacha.sh "$PWD"
  contracts/245-… --run` → rc 0: `СДАЧА: лист зелёный (двери=8 карта=17/17 дельта=3)` — перезапуск
  сдаточного листа автора; двери Model (`--model` rc 0, 37/0) и Stabs (`--stabs` rc 0, 38/ЖИВЫХ 0)
  подтверждены этой дверью против заявленных rc, включая NAMED_RED/HONEST_NEIGHBOR у
  `consumer-timeout-low`, `hook-outlives-consumer`, `start-after-consumer-decision`, `gc-exit-first`,
  `hook-warning-ok`, `kids-lines`, `cache-tool-failure`.
- `git diff frozen/contracts/245/1 24f0ac715 -- contracts/245-…`: удаления вне census — ТОЛЬКО блок
  приёмки (B-строка, перечень RED, именованная красная команда trace-mixed) и строка ЗОНА
  implementer-glm, каждая заменена уточнённым v2-эквивалентом; И1–И5, Frontier, «Совместимость»,
  Orch-peak, «Граница будущих refs», «Модель угроз» не тронуты. Прежние обязательства не ослаблены.
- `git log --format='%H%n%B' frozen/contracts/245/1..24f0ac715 -- contracts/245-…`: ровно два коммита
  (25126a5f2, 24f0ac715, автор architect), КАЖДЫЙ несёт `РАЗРЕШИЛ-ВЛАДЕЛЕЦ:` с дословным текстом
  R-0828/V-0389; оба касаются ТОЛЬКО contracts/245 + fixtures/workshop_project/odin_klass_dyry_245/
  (ЗОНА architect). Production-файлы автором не правились.
- Слово владельца R-0828/V-0389 в контракте (:50) дословно совпадает со словом в задании и в коммитах.
- Зоны/census по живым frozen-блобам: `.omp/config.yml` зонирован в frozen 002/010/166/998
  (проверено `git show frozen/contracts/<NNN>/1:contracts/<NNN>-…`); census v2 относит его 9
  пересечений (002,005,010,011,012,025,166,186,998) к ЗОНА implementer-glm контракта 245 (:114);
  `scripts/gen-harness.ts` перезаписывает только маркированные блоки modelRoles/fallbackChains —
  ручная секция extensionHandlers переживает регенерацию (К-07).

## Существо (по четырём вопросам задания)

1. **V2-а/б/в против свойств закрытия Б-1 (а)–(в) Rev245 и слова R-0828.**
   (а) contracts/245-…:54 — политика станции поднимает `extensionHandlers.toolCallTimeoutMs` до
   1900000 > 1800000+1000+2000 (резерв 97000) и ПРОВЕРЯЕТСЯ распарсенным значением штатного
   `omp config get --json` (живой прогон: production value 30000 → RED `CONSUMER_TIMEOUT_BELOW_BUDGET`),
   не текстом файла. Ровно свойство (а) Rev245, включая маршрут «владелец/architect» — зона
   implementer-glm дополнена `.omp/config.yml` (:114). Честная модель дописывает ту же секцию
   (model.py:133) — после implementer та же команда даёт rc0.
   (б) :56 — переформулировка ЧЕСТНАЯ и ровно по варианту А слова владельца: не «потребитель бросил,
   а эффектов нет», а «порядок бюджетов таков, что хук решает ДО потребителя» — собственный бюджет
   (И5, 1800000 мс, неизменён) + TERM→KILL группы + reap раньше toolCallTimeoutMs; решение от хука
   `NOT_IMPLEMENTED: ODIN_KLASS_SPAWN_TIMEOUT`, не общий timeout потребителя; START/ledger-эффекта,
   живого потомка и event-file нет на момент решения и после окна отложенного эффекта (наблюдение до
   7000 мс > 6500 мс потенциального START; hookLateResult — решение хука, группа мертва). Остаток
   «omp 18.18.8 не передаёт invocation AbortSignal» назван в НЕ ЗАЩИЩАЕТ v2 (:62) с ловцами
   (оператор/изоляция/reviewer); измерение Rev245 использовано как установленный факт, канал отмены
   не переизобретается (`exposed:false` в драйвере, фиктивного ctx.signal нет). Нарушенный порядок
   (откат к 30000) — вне обещания с ловцами config-timeout-above-budget и reviewer: граница по
   свойству, сужения обязательств нет.
   (в) :58 — клетка гонки исполняет НАСТОЯЩИЙ hook кандидата против H/U, извлечённых байт-в-байт из
   установленного бинаря omp (consumer_source.py по маркеру `Symbol("extensionHandlerTimeout")`),
   дверь медленнее предела потребителя, стабы нарушения порядка (hook-outlives-consumer — бюджет хука
   10000>5000; start-after-consumer-decision — отключён group kill) пойманы ТОЙ ЖЕ клеткой
   (`CONSUMER_LATE_EFFECT`: решение потребителя первым, живые pid при решении, START после решения —
   evidence.txt:6117,6119), честный сосед hook-ok зелен; `consumer-timeout-low` возвращает
   распарсенное значение к 30000 и красит config-клетку. Привязки — только model.LINKS (Н-39).
2. **Прежние обязательства.** Дифф к frozen/1 — добавления v2-раздела (:48–62), уточнение приёмки
   (:95–103: RED до реализации ровно две клетки, именованная красная команда заменена на
   config-timeout-above-budget, HOME/TMPDIR вне копии, env -i), зона и census; И1–И5, Frontier и
   остальные frozen-обязательства сохранены (проверено списком удалений). С-1 Rev245 закрыт клеткой
   hook-bare-rc2 (голая строка при rc2 → ZAMOK_BROKEN; ныне RED `reason: 'использование:'` — ровно
   дефект Rev245; голая именованная причина rc1 по 157 сохранена отдельной ветвью). О-1 закрыт
   адресными клетками gc-empty-wide / hook-warning-only / kids-count / cache-error со стабами
   gc-exit-first / hook-warning-ok / kids-lines / cache-tool-failure (sdacha Stabs rc 0, ЖИВЫХ 0).
3. **Красные клетки.** `B --repo .` → rc 1, `CELLS 37 FAILURES 2`, RED ровно hook-bare-rc2 и
   config-timeout-above-budget — совпало с обещанием :99 и со сдаточным листом (дверь
   ProductionBeforeV2 заявлена rc 1, лист зелёный).
4. **Заморозка.** Есть: РАЗРЕШИЛ-ВЛАДЕЛЕЦ с текстом R-0828 в КАЖДОМ изменяющем контракт коммите;
   данный вердикт `accept` первой строкой в `verdicts/critic/contracts-245-v2.md`; census симметричен
   (145/365/MISSING 0); ПРОВОДКА и ЗОНЫ v2 для `.omp/config.yml` и производственных путей сверены по
   живым frozen-блобам, пересечения в census; precision-gate rc 0. Остаётся оркестратору: причина
   заморозки с строкой РАЗРЕШИЛ-ВЛАДЕЛЕЦ (R-0828) в REASON `freeze_contract.sh`; int-merge ветки v2
   обязан нести ту же строку (check_charter: evil merge без строки = «изменён без разрешения»);
   один дополнительный adversary на допустимой модели тира (R-0828, смены моделей не разрешены);
   после implementer — CI-шаг selftest и замер живого `--sudit` (контракт: orchestrator).

Счёт: judges.policy criticCalls=2, этот вызов 1/2 на кандидате v2; знаменатель — не кап. Независимость:
автор предмета architect, судья critic на openai-codex/gpt-6.1-terra по назначению
config/agent_models.json (roles.critic=apex-sol → @gpt-terra, autoFallback=false); собственную работу
не сужу. Строка СУД в живом HANDOFF из копии не наблюдалась (репо-HANDOFF её не содержит) — допись
фактическим следом за оркестратором, как в v1.

## Советы (не блокируют)

- СОВЕТ (оркестратору): грамматика `pre_judge.sh setup/verdict` не знает суффиксных судейских веток
  (`wip/245/critic-v2`); вызов исполнен по заданию через ту же ветку без суффикса на том же OBJECT —
  назвать маршрут в учёте, чтобы следующий v-вызов не открывался отказом ветки.
- СОВЕТ (architect): в trace-выводе `--catalog` строки NAMED_RED печатаются до прогона; сырые RED
  стабов остаются в evidence.txt — при следующей правке семьи продублировать сырые строки стабов
  порядка в SDACHA (сейчас они только в evidence).
- СОВЕТ: model trace содержит denied-событие zai/glm-5.3 (фолбэк тира отклонён, не использован) и два
  исторических события v1-сессии с тем же basename на fb44e01d — приведено полностью, приведение
  не фильтровалось.

## Непроверено

- Живой станционный `--sudit` под нагрузкой и полный omp-сеанс со спавном судьи: гонка клетки
  использует H/U из настоящего бинаря, но не весь живой omp — та же оговорка, что у Rev245;
  замер остается за оркестратором (контракт это заявляет).
- `--model`/`--stabs` соседних семей 104/174/215/222/171/239/235 — не гонял (scoped-повтор
  реализатора; Rev245 гонял `--repo .`; здесь достаточно дверей листа).
- Допуск моделей прежних судей (вне этого суда).

## Карта классов

К-01: чисто — setup rc 0; check_sdacha --run rc 0 «лист зелёный (двери=8 карта=17/17 дельта=3)»; check_provodka --grammar rc 0; precision-gate rc 0; шапка СУД в вердикте
К-02: чисто — вход: слово R-0828/V-0389 дословно (:50, оба коммита), Rev245 Б-1 (а)–(в), task-245-v2-arch2; И1–И5/Frontier сохранены (список удалений диффа)
К-03: чисто — вход: дифф к frozen/contracts/245/1 — замены 104/140/239 прежние (R-0756), v2 только добавляет раздел; census «только И1–И5 и v2 245»
К-04: чисто — context.py rc 0 MISSING 0 (145/365/37); .omp/config.yml в ЗОНА implementer-glm (:114); коммиты предмета только contracts/245 + fixtures/odin_klass_dyry_245
К-05: чисто — каждый пункт приёмки — команда с rc: B --repo . rc 1 ровно два RED; --model rc 0; --stabs rc 0 (двери листа, sdacha rc 0)
К-06: чисто — вход: probe.py/consumer_source.py дают именованные rc2 NOT_IMPLEMENTED (OMP_RUNTIME_MISSING, OMP_CONSUMER_SOURCE_UNAVAILABLE, CONSUMER_DRIVER) — не предметная краснота
К-07: чисто — вход: настоящий omp/18.18.8 (config get --json; H/U по маркеру бинаря); gen-harness перезаписывает только маркированные блоки — extensionHandlers переживает регенерацию; honest-мир модели дописывает секцию
К-08: чисто — вход: model.LINKS 38 привязок; замена/удаление операции красит свою клетку (hook-outlives-consumer, start-after-consumer-decision, consumer-timeout-low, gc-exit-first, hook-warning-ok, kids-lines, cache-tool-failure — Stabs rc 0)
К-09: чисто — вход: каталог 37 клеток покрывает виды И1–И5 + v2 (hook-bare-rc2, config-timeout-above-budget, hook-consumer-race) + О-1 (gc-empty-wide, hook-warning-only, kids-count, cache-error)
К-10: чисто — вход: race-клетка судит полный JSON-выход (decidedBy, decision, atDecision/afterDecision, live pids, events, hookLateResult), не маркер и не ref
К-11: чисто — вход: ожидания в памяти до субъекта; H/U — из установленного бинаря omp, не код автора; ledger — наблюдение
К-12: чисто — вход: штатный omp config get --json, настоящий parser/кеш 239, механический census; самописного оракула формата нет
К-13: н/п — вход: секретов в предмете нет; журналы/профили синтетические, credentials не читаются
К-14: чисто — вход: честная модель rc 0 (дверь Model листа); hook-ok и hook-config-equivalent — зелёные соседи; эквивалентная запись '0002000' зелёная
К-15: чисто — вход: числа сверены живым прогоном: 37/38, 145/365/MISSING 0, value 30000, 1900000=1800000+1000+2000+97000, decisionMs 2012<5000, START-окно 6500<7000
К-16: чисто — вход: КЛАСС РИСКА рисковый (допуск судей) совпадает с предметом; НЕ ЗАЩИЩАЕТ v2 называет нарушенный порядок и внешнюю отмену с ловцами
К-17: н/п — вход: АРХИТЕКТУРА не применимо (инструмент станции), продуктовой операции/writers/scope_id модели 188 нет

## Модельный след (полностью, без правок)

`bash scripts/models_actual.sh --tsv --bind --session Crit245a` → rc 0:

```
critic	openai-codex/gpt-6.1-terra	allowed	Crit245a	24f0ac715699daceed396eac099624f9fefb06f6
critic	openai-codex/gpt-6.1-terra	allowed	Crit245a	24f0ac715699daceed396eac099624f9fefb06f6
critic	zai/glm-5.3	denied	Crit245a	24f0ac715699daceed396eac099624f9fefb06f6
critic	openai-codex/gpt-6.1-terra	allowed	Crit245a	fb44e01d9c3c1bf097e3302382797cc1210045cc
critic	openai-codex/gpt-6.1-terra	allowed	Crit245a	fb44e01d9c3c1bf097e3302382797cc1210045cc
```

Модель-факт = модель-план = openai-codex/gpt-6.1-terra (назначение roles.critic=apex-sol → @gpt-terra,
autoFallback=false; строка denied — отклонённый фолбэк-переход тира, суждения не вёл; две строки с
OBJECT fb44e01d — исторические события v1-сессии с тем же basename). Строк вне списка тира,
ведущих суждение, нет.
