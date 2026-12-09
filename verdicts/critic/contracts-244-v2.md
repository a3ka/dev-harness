accept
OBJECT=e5b77b6de884cd0e2f183e8cf8976ff64272f099
СУД: repo=dev-harness; предмет=244; фаза=контракт v2; роль=critic; вызов=1/2; модель-план=config/agent_models.json (critic→apex-sol→@gpt-terra, autoFallback=false); сессия=Crit244v2; SHA=e5b77b6de884cd0e2f183e8cf8976ff64272f099; предыдущий=verdicts/critic/contracts-244-v1.md accept (Crit244a, OBJECT f7bfe761f497c894b144d55380614310b34dfd3a); исключение=нет

# Вердикт critic 244 v2 (адресная замена 058/1 Границы-5 для живого launcher-а, вызов 1/2, полный)

Предмет — contracts/244-shm1-model-ne-zapiraet-start.md v2 к frozen/contracts/244/1: текст контракта в коммите 30c07a5f1, клетки В-1 в e5b77b6de. Исполнение слова владельца R-0827/V-0388 по ESCALATE-вопросу В-1 Rev244 (противоречие 058/1 Границы-5 и 244 И2/И3). Блокирующих находок нет; порог §Быстрый-процесс §Порог не сработал ни на одном классе.

## Среда

Копия `/tmp/dev-harness-verify/dev-harness-worktrees/c907157c/Crit244v2` — `git clone` с собственным .git; `git remote -v` → origin `ssh://git@github.com/a3ka/dev-harness.git`; `git fetch origin wip/244/critic-v2`; `git switch -C wip/244/critic-v2 e5b77b6de…`; `git rev-parse origin/wip/244/critic-v2` = `git rev-parse HEAD` = OBJECT — совпали. Вердикт коммичу на `wip/244/critic-v2` (ветка задания). Расхождение грамматики: `pre_judge.sh setup/verdict` на этом OBJECT принимает только `wip/244/critic`, поэтому дверь прогнана на локальной ветке `wip/244/critic` ТОГО ЖЕ коммита e5b77b6de, затем HEAD возвращён на `wip/244/critic-v2`; рабочие байты вердикта при той же проверке не менялись (прецедент Crit245a, «особенность вызова, не дефект предмета»). `bash scripts/pre_judge.sh setup --repo "$PWD" --object e5b77b6de… --subject 244 --role critic` → rc 0 (OBJECT/JUDGE_SCRATCH/JUDGE_BRANCH). Официальные ворота pre_critic — оркестратора, не повторял. Прогоны последовательные; `env -i PATH HOME LANG=C.UTF-8` с HOME/TMPDIR в scratch `tmp/j` внутри копии (прецедент v1) и pinned shellcheck 0.11.0.

Строка СУД текущего вызова в HANDOFF предъявленного OBJECT и живого main не найдена (`grep -n 'Crit244v2|244/critic-v2|предмет=244'` — пусто); сверка и допись фактической сессией/трейсом — обязанность оркестратора до материализации вердикта (как в v1).

## Модельный след (полностью, снят ДО коммита вердикта)

`bash scripts/models_actual.sh --tsv --bind --session Crit244v2` → rc 0, три строки без сокращений:

```text
critic	openai-codex/gpt-6.1-terra	allowed	Crit244v2	e5b77b6de884cd0e2f183e8cf8976ff64272f099
critic	openai-codex/gpt-6.1-terra	allowed	Crit244v2	e5b77b6de884cd0e2f183e8cf8976ff64272f099
critic	zai/glm-5.3	denied	Crit244v2	e5b77b6de884cd0e2f183e8cf8976ff64272f099
```

Модель-факт `openai-codex/gpt-6.1-terra` — тир apex-sol (`@gpt-terra`, autoFallback=false); строка `zai/glm-5.3` помечена denied и не материализована. Автор OBJECT — architect, не этот судья; консультант/арбитр в этом вызове не участвовали.

## Проверенное (команда → rc)

- `env -i … SDACHA_TIMEOUT_SEK=1500 SDACHA_BUDZHET_SEK=3000 bash scripts/check_sdacha.sh "$PWD" contracts/244-shm1-model-ne-zapiraet-start.md --run` → rc 0, итог `СДАЧА: лист зелёный (двери=11 карта=17/17 дельта=0)`: все 11 дверей листа (Catalog, Syntax, Model, Stabs, Context, Production, Wiring, Grammar, Spec, Ceilings, Precision) перезапущены и зелёны, фактические rc совпали с заявленными. В их числе: Model 45 клеток KRASNYH 0, Stabs 23 ZHIVYH 0, Production `--repo .` 45 KRASNYH 0 (клетки не краснеют на нынешнем production), Context FROZEN_SOURCES 153 INTERSECTIONS 423 MISSING 0.
- Точечность дельты: `git diff frozen/contracts/244/1 e5b77b6de -- contracts/244-shm1-model-ne-zapiraet-start.md` → 15 вставок / 1 удаление: строка таблицы замен (:49, «Только живой workshop до exec omp: fail-closed И2/И3 244…»), раздел `### v2 (В-1, R-0827)`, bullet «НЕ ЗАЩИЩАЕТ» про восстановление/слияние непустой agent.db с ловцами, переписанная строка ПЕРЕСЕЧЕНИЕ 058. Инварианты И1–И5, приёмочный критерий, зоны, проводка и миграция не тронуты; расширения обязательств нет — только сужение допуска 058 по слову владельца.
- Сохранённое названо поимённо и сверено с живым `git show frozen/contracts/058/1:contracts/058-sharing-agentdb-dev-zona.md` rc 0: Граница-5 :68–75, И-1 таблица ветвей :93–116 (C2/R0/R1 и «Все ветви продолжают запуск (rc 0); W8 — предупреждение» :114–115), Граница-6 :75, И-2…И-6 :118–139 — ссылка контракта «058/1:68–75,98–114» бьётся в эти строки. ИНФОРМАТИВНОСТЬ id модели и байтов обычного models.db сохранена: v2-текст §v2 и зелёные session-model/cache/both; отсутствие sources различено по И2/И3 (fresh/W8 без models.db — НЕЧЕМ-ПРОВЕРИТЬ osnovnaya-bez-models-db, клетки launch-fresh-no-models и launch-w8-no-models), отсутствующая проектная копия — session-models-missing → РАСХОЖДЕНИЕ models-db rc1.
- Слово владельца побайтно: python-сверка — слово R-0827 («да В-1: … сверщик молча не смягчать.») содержится ДОСЛОВНО в теле коммита 30c07a5f1 (строка `РАЗРЕШИЛ-ВЛАДЕЛЕЦ: contracts/244-shm1-model-ne-zapiraet-start.md v2 — <слово> (R-0827, V-0388: слово владельца 2026-12-09)`) и в разделе v2 контракта; `bash scripts/check_charter.sh .` → rc 0, включая «contracts/244-… изменён с разрешения владельца: … в 30c07a5f». 30c07a5f1 — единственный коммит текста контракта после frozen v1 и он не трогает других contracts/plans-файлов.
- Каталог и счёт чисел из вывода: `jq '{cases,stabs,frozen,trace_consumers}' source.json` → rc 0, cases=45 stabs=23 frozen=153 trace_consumers=107; `wc -l intersections.txt` → 423; `B --catalog` своим прогоном → rc 0 `KLETKI 45 STABY 23` + граница + 45 имён клеток.
- Привязка стабов к ветвям КОДОВАЯ (Н-39): probe.py `--stabs` читает DOC['links'] и гоняет каждую обманку по её клеткам с честным соседом; контракт прозу привязок не несёт («Привязка входов к обманкам — кодовый каталог батареи»). Четыре обманки В-1 привязаны в source.json: `launch-w8-continues` → RED launch-w8, launch-w8-no-models / GREEN launch-integration; `launch-empty-relinked` → RED launch-empty-refusal / GREEN launch-r0; `checker-warning-only` → RED session-dom, session-agent-db, session-models-missing, launch-w8 / GREEN launch-integration; `checker-missing-warning` → RED session-sev-missing, launch-sev-missing, launch-fresh-no-models, launch-w8-no-models, launch-fresh-no-agentdb, launch-empty-refusal / GREEN launch-integration. Все убиты (Stabs rc 0, ZHIVYH 0); честный R0 и dev-сосед (launch-r0, launch-dev: без аргумента проекта сверщик не зовётся, AGENTDB/W8 не печатается, omp запускается) зелены — 058 Граница-6/И-6 не затронуты.
- Предыдущие клетки R-0826 целы в той же батарее: loop-marker-in-window и loop-marker-after-publication в каталоге; `rm-after-log` → RED loop-marker-after-publication / GREEN loop-refusal; `publication-only` → RED loop-marker-in-window / GREEN loop-marker-after-publication — обе убиты в прогоне Stabs.
- `bash scripts/check_precision_gate.sh . contracts/244-shm1-model-ne-zapiraet-start.md` → rc 0 `OK` (живой прогон нормы 043).

## Самостоятельные атаки (одноразовый клон tmp/mut с собственным .git, удалён после)

Атака А (смягчение сверщика по одному полю): в honest() модели заменена существующая операция `ras.add("agent-db")` → `info.add("agent-db")` (обход именно agent-db-расхождения, не глобальный rc0). Сырой итог:

```text
OBSERVED session-agent-db rc 0 'ИНФО agent-db\n'
RED session-agent-db / KLETKI 1 KRASNYH 1 (rc=1)
RED launch-w8 / KLETKI 1 KRASNYH 1 (rc=1)
GREEN session-honest / KLETKI 1 KRASNYH 0 (rc=0)
GREEN launch-w8-no-models / KLETKI 1 KRASNYH 0 (rc=0)
```

Атака Б (селективный обход отказа launcher-а): в honest() строка `|| die 'session-check: отказ сверки с установкой'` заменена на продолжение только при rc2 сверщика. Сырой итог:

```text
RED launch-sev-missing / KLETKI 1 KRASNYH 1 (rc=1)
RED launch-empty-refusal / KLETKI 1 KRASNYH 1 (rc=1)
GREEN launch-w8 / KLETKI 1 KRASNYH 0 (rc=0; LAUNCH launch-w8 RC 1 OMP 0 CHECK 1 REASON РАСХОЖДЕНИЕ agent-db)
GREEN launch-r0 / KLETKI 1 KRASNYH 0 (rc=0; LAUNCH launch-r0 RC 0 OMP 1 CHECK 0)
```

Обе атаки пойманы названными клетками, честные соседи зелены, предикаты двусторонни — ложной достаточности нет.

## Замораживание v2: предпосылки и чего недостаёт

`bash scripts/check_contract_frozen.sh .` → rc 1 ровно с именованным выходом для 244: «изменён без новой заморозки … Выход: новый вердикт критика v2, freeze_contract.sh и строка РАЗРЕШИЛ-ВЛАДЕЛЕЦ: в изменяющем коммите» — до настоящего коммита это ожидаемое состояние (условие (а) ещё не выполнено). Исполнено уже: (б) РАЗРЕШИЛ-ВЛАДЕЛЕЦ в единственном коммите текста 30c07a5f1 (check_charter rc 0), дельта текста других contracts/plans не трогает; `bash scripts/check_charter.sh .` → rc 0. Недостаёт до заморозки: закоммиченный на предметной ветке accept-вердикт `verdicts/critic/contracts-244-v2.md` (настоящий коммит), публикация тега `bash scripts/freeze_contract.sh contracts/244-shm1-model-ne-zapiraet-start.md "<причина>"` оркестратором (кап кругов не срабатывает: событий первой строки по contracts-244-v*.md два — v1 accept и этот, меньше трёх; арбитраж не требуется), локальное удержание refs/frozen-hold/contracts/244/2 либо CI-консистентность дельты, done-строка реестра с РАЗРЕШИЛ-ВЛАДЕЛЕЦ (v>1) и внешняя доставка И5 — до общего done предмета.

## Карта классов

К-01: чисто — check_sdacha --run rc 0 (двери=11 карта=17/17 дельта=0); pre_critic — оркестратор.
К-02: чисто — вход: слово R-0827 побайтно в 30c07a5f1 и §v2; дельта 15+/1− не расширяет предмет и границу.
К-03: чисто — вход: git show frozen/contracts/058/1 rc 0; таблица замен :49 и ПЕРЕСЕЧЕНИЕ 058; Граница-6/И-6, probe/пилот, И-2…И-5 названы и не заменяются.
К-04: чисто — вход: зоны контракта не изменены дельтой; context.py в дверях листа rc 0, census 153/423/MISSING 0; файлы батареи в ЗОНЕ architect.
К-05: чисто — вход: §v2 несёт команды с rc (B --repo . → rc0, --stabs → rc0 ZHIVYH 0); все 11 дверей листа rc 0.
К-06: чисто — вход: probe.py сохраняет NOT_IMPLEMENTED rc 2 (чтение ветки); отказ среды в прогонах не наблюдался.
К-07: чисто — вход: Production --repo . rc 0 против настоящего дерева копии; launch-* зовут настоящий check_project_session через обёртку-делегат.
К-08: чисто — вход: --stabs 23 ZHIVYH 0, каждая NAMED_RED/HONEST_NEIGHBOR; мои атаки А/Б пойманы названными клетками (сырой вывод выше).
К-09: чисто — вход: каталог 45 покрывает виды входов допуска — W8, fresh/W8 без models.db, C2 без agent.db, пустая база без DEVDB, честный R0, dev-без-сева, прежние launcher rc1/rc2, crash/clean, FIFO-расписания.
К-10: чисто — вход: launch.sh проверяет rc, точные строки причин, байты/тип DEST, счёт запусков omp, absence SHM_CHECK_CALL у dev; probe сверяет полный вывод.
К-11: чисто — вход: ожидания заданы в коде probe.py до субъекта; установка извлекается git archive закреплённого base d7dfd65fb, миры одноразовые.
К-12: чисто — вход: канон prompt/правил — штатный gen-harness.ts в honest(); --sintaksis rc 0 (compile, bash -n, pinned validate_std).
К-13: чисто — вход: env() чистит GIT_*/HARNESS_*/ORCH_*/S136_*/SHIM_*/METERING_*; synthetic-secret вне проекта; настоящие credentials не читаются.
К-14: чисто — вход: честные соседи session-honest, launch-integration, launch-r0, launch-w8(для Б) зелены в моих атаках; каждый запрещающий предикат двусторонен.
К-15: чисто — вход: jq 45/23/153/107, wc intersections 423, B --catalog 45/23, MISSING 0 — все числа из живого вывода.
К-16: чисто — вход: КЛАСС РИСКА «рисковый — безопасность» (:4) соответствует смене основания допуска; §v2 НЕ ЗАЩИЩАЕТ дополнен с ловцами; производная граница не смягчена («сверщик молча не смягчать»).
К-17: н/п — станционный инструмент без продуктовой операции или схемы модели 188 («АРХИТЕКТУРА: не применимо», контракт :5).

## Непроверено

- Соседи sessii_125/sessii_136 мной не перезапускались: свидетельство автора в evidence.txt (s125 «зелёных 71, красных 0», s136 «клеток 87, зелёных 87») принято выборочно; дельта v2 эти семьи не трогает.
- acceptance.py --v2 как единый драйвер не гонялся (его двери перезапущены дверями сдаточного листа; автор: rc 0, 6m9s).
- И5 внешняя доставка/root-снимки и живые проектные циклы — недостижимы в изолированной копии, отдельное свидетельство консультанта до общего done.
- Живой origin/main и станция не менялись; push не выполнялся; отражение счёта судей в HANDOFF — за оркестратором.

Блокирующих находок нет; советов, требующих ответа автора, нет.
