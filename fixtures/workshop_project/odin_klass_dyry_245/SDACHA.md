# СДАЧА 245 — ODIN-KLASS: дыры сессии

Текущий статус v2: БЛОКЕР ПОТРЕБИТЕЛЯ, НЕ ГОТОВО К ЗАМОРОЗКЕ. Реальный omp 18.18.8 не передаёт внутренний AbortSignal в handler(event,ctx); добавление фиктивного ctx.signal запрещено. Достижимые ремонты и полный назначенный прогон сохранены ниже, исторические разделы относятся только к своим OBJECT. Двери сейчас честно красны; нулевые исторические rc не являются приёмкой v2.

## Двери

- Catalog · bash fixtures/workshop_project/odin_klass_dyry_245/red_odin_klass_dyry_245.sh --catalog · 0 · 0
- Syntax · bash fixtures/workshop_project/odin_klass_dyry_245/red_odin_klass_dyry_245.sh --sintaksis · 0 · 0
- Model · bash fixtures/workshop_project/odin_klass_dyry_245/red_odin_klass_dyry_245.sh --model · 0 · 1
- Stabs · bash fixtures/workshop_project/odin_klass_dyry_245/red_odin_klass_dyry_245.sh --stabs · 0 · 1
- Production · bash fixtures/workshop_project/odin_klass_dyry_245/red_odin_klass_dyry_245.sh --repo . · 0 · 1
- Context · fixtures/workshop_project/odin_klass_dyry_245/context.py · 0 · 0

## Карта классов

- К-01 · чисто · вход: текущие Catalog/Syntax/Context rc0; Model/Stabs rc1, freeze/pre_critic/done не предъявлены из-за недоступного AbortSignal; прежние Ceilings/Spec/Wiring ниже — исторические, не текущие · - · -
- К-02 · чисто · вход: R-0731/V-0290, measured delta от 07.12, один предмет, orch-peak исключён без выдуманной атрибуции; вход консультанта 245-orch-peak-vhod фиксирует переустановку 17:25 и штатный журнал · - · -
- К-03 · чисто · вход: таблица 104/140/239 в Совместимости, source.json pinned commit/blob/sha256; замены 104/2:32, 140/8:73, 239/1:41 и бюджеты 1500 с карта / 1800 с spawn утверждены словом R-0756/V-0313; прочее не ослаблять, строка РАЗРЕШИЛ — при freeze · - · -
- К-04 · чисто · вход: context.py и intersections.txt, зоны implementer-glm на hook-наблюдатели 104/140 и миграцию 239; CI orchestrator · - · -
- К-05 · чисто · вход: --repo . ожидает 0 на исправленной реализации; историческое «до реализации красный» сохранено в evidence.txt, а не в заявленном rc; --model/--stabs ожидают 0 · - · -
- К-06 · чисто · вход: нет snapshot/runtime, пустой control, nonunique mutation anchor и сбой strace дают rc2 NOT_IMPLEMENTED · - · -
- К-07 · чисто · вход: реальные Bash CLI/Git/parser, hook через Node; независимый strace exec-свидетель, warm в новом процессе, собственный Git-мир · - · -
- К-08 · чисто · вход: model.LINKS, --stabs 36 ЖИВЫХ 0 с зелёными базовыми контролями каждой привязки; весь прогон rc1 из-за двух честных consumer-red, отсутствие отменяющей модели не выдаётся за закрытый gate · - · -
- К-09 · чисто · вход: массовый/явный/пустой TSV, широкий/малый GC и настоящий отказ, invalid/tool-error/timeout/live-ledger/cache dependency, hook rc0/rc1/rc2/timeout · - · -
- К-10 · чисто · вход: stdout/stderr/rc отдельно, точная TSV и причина hook, refs/HEAD/ledger, таймеры event-loop, event cleanup и отсутствие отложенного внука · - · -
- К-11 · чисто · вход: literal expected output и снимки в памяти до subject; disk subject не перечитывается как oracle; immutable BASE · - · -
- К-12 · чисто · вход: штатная karta_proverit, JSON parser, Python compile, node --check, pinned validate_std bash; frozen census генерируется context.py · - · -
- К-13 · н/п · вход: синтетические журналы/профили/refs, секреты и живые credentials не читаются, shell argv не содержит токенов · - · -
- К-14 · чисто · вход: честный сосед каждого стаба, валидная ASCII сессия и явный bad, исправная карта, normal hook pass; ошибки инструментов не засчитываются поимкой · - · -
- К-15 · чисто · вход: --catalog считает source.json cases и model.LINKS; context.py считает pinned sources/declarations; контракт не замораживает списки клеток/стабов · - · -
- К-16 · чисто · вход: рисковый допуск судей; граница same-uid/runtime и нагрузка названы, budgets не означают skip class-check · - · -
- К-17 · н/п · вход: инструмент станции, продуктовой операции/writers/scope_id модели188 нет · - · -

## Дельта

ПРЕДЫДУЩИЙ ВЕРДИКТ: verdicts/critic/contracts-245-v1.md

- К-07 · снятие · bash fixtures/workshop_project/odin_klass_dyry_245/red_odin_klass_dyry_245.sh --model --case cache-future-verdict · 0 · 0
- К-11 · снятие · bash fixtures/workshop_project/odin_klass_dyry_245/red_odin_klass_dyry_245.sh --model --case cache-future · 0 · 0
- К-08 · клетка · bash fixtures/workshop_project/odin_klass_dyry_245/red_odin_klass_dyry_245.sh --model --case hook-once · 0 · 0

К-07/К-11: вариант (а) задания исправления — явное снятие собственного избыточного обещания 245 о полном результате при произвольной новой достижимости. Не меняются frozen-тексты, история --all, parser, author filter, warning, ключ/инвалидации 239 или таблица R-0756. Для известного набора вердиктов собственный/чужой теги в локальном и отдельном bare Git сохраняют полный результат и parser exec=0. Для нового достижимого critic-commit той же карты оракул заранее содержит дополнительное адресное предупреждение; обе операции добавления тегов судятся отдельно. Мутация future-verdict-hidden красна на расширении выборки и зелена на фиксированной выборке. Самописный guard формата не добавляется: используется настоящий Git/helper/parser и буквальная сверка потоков.

К-08 (совет): инструментальный наблюдатель управляемой двери считает реальные исполнения и записывает argv, а клетка hook-once требует одно исполнение с прежними корнями/аргументами. Адресные мутации double-door (два последовательных judgeAsync) и door-argv-changed обязаны краснеть на ней; честный сосед hook-config отказывает до исполнения child. Снятие или граница здесь не закрыли бы уже данное обещание «ровно один раз»; канон процесса не знает числа исполнений, поэтому добавлена клетка с независимым наблюдением, не новый production-механизм. Остальные замечания карты критика не расширяют предмет; исходные клетки и scoped-проверки после реализации сохранены.

## Существующие соседи и миграция

After implementation run original scoped suites 104/174/215, GC016/026/030, spawn140/199/235, class171 and cache239. The only intentional old-cell semantic change is cache239 invalid-map warm parser count. Hook consumer spies must observe async children without dropping warning/ledger/argv assertions. No changes to frozen historical artifacts.

## Наблюдение процесса

For orchestrator to append to NABLIUDENIA_ARCHITECT.md on main (no shared journal edit/number from this wip): measured delta arrives with hypotheses, not a license to remove HEAD from the 239 key. Existing parser depends on committed-phase history; caching invalid results is independently useful and does not require that risky promise. Consultant evidence now supplies the system journal, but historical orch-peak bytes before the 17:25 reinstall remain unavailable: current equal bytes and normal ctx activations do not prove the old cause. Price: scoped provenance investigation and explicit owner approval R-0756 before freeze; class: construction/procedure. Open collector: orchestrator/074 for historical attribution.

## Свидетельства

acceptance.py runs assigned commands sequentially with TMPDIR=<copy>/tmp/j and pinned shellcheck. Each result logs command, expected rc, actual rc, seconds, stdout and stderr. It stops on a broken honest control; retry after a fixture correction preserves earlier evidence. Production red is not an environment error. pre_critic and the paid judges are orchestrator responsibilities.

Initial construction controls exposed fixture defects, not product defects: pinned installation omitted validator pins, and --no-checkout detached worktrees appeared dirty to the real GC. The builder now includes ops/server and checks out detached controls. The tool-error mutation needed enough retries to fill each per-map entry before an incorrect cached success became observable; the live-ledger mutation now has a genuinely unaffected valid-map neighbor. The synchronous-hook mutation preserves the terminal cause so its named red is TUI_SYNCHRONOUS, not the unrelated warning selection defect. Failed attempts remain in evidence.txt; none was reported as product acceptance.

The measured-input HEAD hypothesis is exercised independently with an empty commit preserving the tree: parser exec is recorded before/after. The selected design retains that dependency instead of silently weakening 239. The old future-ref control used a nonjudge author and missed the critic branch. It is replaced by separate fixed-verdict-set and newly reachable critic-verdict controls; the latter explicitly expects the additional live warning while retaining zero parser exec for the same blob. This corrects the own overpromise identified in verdict 1, rather than suppressing a real warning or changing the frozen cache key.

Watchdog provenance: consultant input `/tmp/dev-harness-verify/consultant/245-orch-peak-vhod/` supplies installed-orch-peak, its stat, history.txt, SHA256SUMS, orch-peak.log, journalctl from 06:00 and the 2026-10-03 backup. Installed sha256 c68d2a62cd39edcc323b1c8e9f16b2510da82eba7cf235096ae85ebacc2d94d2 equals ops/server/root/orch-peak in 4049723533017e014730c82ee2ac57c15c884e8c (234/E); mtime 2026-12-07 17:25:41Z records the 17:25 reinstall. Collected orch-peak.log ends at 09:00; supplied journalctl 16:30–17:15 records only normal orch-peak@ctx activations every 15 minutes, without errors. The earlier ordinary-uid journal query could not access those entries. No bytes of the installation before 17:25 were preserved; the October backup is not that snapshot. Historical causation of the live-subagent restart remains unproven; orch-peak production stays outside 245.

Correction-round process observation for orchestrator's main-only journal (no number reserved here): future-ref fixtures must exercise an eligible judge author as well as a nonchanging snapshot. A nonjudge detached commit proves the cache key but not invariance of the live verdict selection; conflating these observations let a green model overpromise the whole result. Price/source: the committed critic FAIL 245 v1 and this repair round. Class: construction/oracle boundary. Closed locally by the explicit result/key distinction, eligible-critic counterexample and fixed-set honest neighbor; collector for any cross-family consequence remains orchestrator. No production or shared journal edits in this branch.

The new argv observation exposed a fixture-only root collision in this isolated workstation path: an ancestor already contains `/zones/`, so the unchanged hook chose the outer session root before the synthetic world's marker. Honest control was red with DOOR_ARGV_CHANGED; raw failure remains in evidence.txt. The fixture now supplies the absolute Linux `/proc/self/cwd/state/...` alias to the same existing session, keeping all hook-created files inside its own world and preserving real hook root derivation. No production path parser is changed; this is construction repair, not another product promise.

Final recorded return codes and named witness excerpts (acceptance.py resumed at command index 2 after the recorded fixture repair; unabridged command/stdout/stderr records are in evidence.txt):

```text
context.py --write: rc=0 FROZEN_SOURCES 141 INTERSECTIONS 112 CELLS 27
B --catalog: rc=0 CELLS 27 STABS 24
B --sintaksis: rc=0
B --model --case hook-once: rc=0 CELLS 1 FAILURES 0
B --model: rc=0 CELLS 27 FAILURES 0
B --stabs: rc=0 STABS 24 ЖИВЫХ 0
STAB future-verdict-hidden NAMED_RED True HONEST_NEIGHBOR True 'FUTURE_VERDICT_RESULT'
STAB double-door NAMED_RED True HONEST_NEIGHBOR True 'DOOR_CALL_COUNT 2'
STAB door-argv-changed NAMED_RED True HONEST_NEIGHBOR True DOOR_ARGV_CHANGED
B --repo .: rc=1 CELLS 27 FAILURES 19
context.py: rc=0 FROZEN_SOURCES 141 INTERSECTIONS 112 CELLS 27
check_spec_ready.sh . contracts/245-odin-klass-dyry-sessii.md: rc=0
check_provodka.sh --grammar . contracts/245-odin-klass-dyry-sessii.md: rc=0
check_provodka.sh . contracts/245-odin-klass-dyry-sessii.md: rc=0
check_ceilings.sh .: rc=0
check_sdacha.sh . contracts/245-odin-klass-dyry-sessii.md --run: rc=0
СДАЧА: лист зелёный (двери=10 карта=17/17 дельта=3)
```

Final acceptance.py run completed successfully; its first attempt stopped honestly on the root-collision control and remains in evidence.txt. Not run: production implementation, scoped post-implementation suites, station performance probe, pre_critic/freeze/paid judges, CI generation or push. These remain the assigned downstream consumers, not author acceptance claims.

## Precision correction — frozen 244

The frozen 244/1 contract was read from Git commit c2de7ddc4bc5405fd6cebfbb1c40ee10fb70fd50. Its implementer zone overlaps implementer-glm only at ops/server/README.md; this adds the explicit 244 intersection. The three CI paths remain owned by orchestrator in both contracts and need no cross-author declaration. The regenerated source.json/intersections.txt retain the original installation BASE bb27b5ba29257e64f81af4cecdd2a4bc037c8148, every prior source/declaration and all cells/stabs unchanged.

Assigned acceptance.py rerun, recorded in evidence.txt: catalog rc0 (CELLS 27 STABS 24), syntax rc0, model rc0 (CELLS 27 FAILURES 0), stabs rc0 (STABS 24 ЖИВЫХ 0), production control rc1 (CELLS 27 FAILURES 19), context rc0 (FROZEN_SOURCES 142 INTERSECTIONS 113 CELLS 27), spec rc0, wiring grammar/full rc0, ceilings rc0, check_sdacha --run rc0 (двери=10 карта=17/17 дельта=3). Environment: TMPDIR=<copy>/tmp/j, SDACHA_TIMEOUT_SEK=1500, SDACHA_BUDZHET_SEK=3000 and the pinned shellcheck 0.11.0 from the assignment.

Process observation for the main-only journal: the local delivery bundle advertises its main branch but not frozen/contracts/244/1 as a bundle ref; requesting that tag alongside main fails even though the frozen tag is already present in the isolated copy. The failed fetch was reported to orchestrator without switching delivery routes. No shared journal number or journal edit is made on this branch.

## Узкий ремонт по adversary 245, вызов 1

Блок 1 закрывается клеткой bind-newline-basename: в зоне только `bad\nForged.jsonl` с `{}`, за зоной в cwd — настоящая синтетическая модельная трасса `Forged.jsonl`. До проверки выполняются оба CLI-вызова (явный и массовый), их раздельные rc/stdout/stderr записываются в evidence.txt. Оракул заранее требует явный rc2 с точным «сессия не найдена», массовый rc2 без TSV с полным предупреждением и причиной отсутствия model_change; входные файлы неизменны. Адресный newline-splice возвращает строковый find/sort/cut/mapfile только в одноразовой installation; честный сосед trace-valid.

Остаток TAB закрывается клеткой bind-multi-bad-basename: одна хорошая сессия и три разных плохих имени (не-ASCII, TAB, управляющий U+0001). Заранее ожидаются ровно одна хорошая TSV-строка и полное мультимножество отдельных предупреждений, без whitespace-нормализации. tab-warning-suppressed гасит только TAB-предупреждение и имеет честного соседа trace-valid. Привязки живут в model.LINKS; frozen-контракт и production не изменены.

Наблюдение сдаточного листа: дверь Production и acceptance.py теперь ожидают rc0 на исправленной реализации. Исторический Before остаётся только свидетельством. В записанном прогоне ремонта ещё не исправленный production ожидаемо дал rc1; временная раздача команд с этим ожиданием удалена после замера и не подменяет дверь Production. Финальный check_sdacha --run на слитом исправлении выполняет orchestrator. Scratch батареи следует TMPDIR, для этого ремонта — /tmp/dev-harness-verify/Architect245r/tmp, вне копии.

Наблюдение процесса для main-only журнала (без номера/изменения общего журнала в wip): после ленда реализации лист продолжал объявлять исторический Before rc1 как текущую дверь, поэтому честная реализация давала ложный отказ формы. Источник/цена: наблюдение adversary 245 и этот исправительный круг; класс — процедура перехода red→green. Закрыто локально разделением текущего rc0 и исторических свидетельств; ловец финального слитого результата — check_sdacha у orchestrator.

Измеренный итог узкого ремонта (сырые команды/потоки — последние записи evidence.txt): --catalog rc0; --sintaksis rc0 с pinned shellcheck 0.11.0; --model rc0, CELLS 29 FAILURES 0; --stabs rc0, STABS 26 ЖИВЫХ 0, обе новые NAMED_RED True / HONEST_NEIGHBOR True; --repo . rc1, CELLS 29 FAILURES 1 — только bind-newline-basename, остальные 28 зелёные; context.py rc0, FROZEN_SOURCES 142 INTERSECTIONS 113 CELLS 29. В обоих вызовах production newline-клетки наблюдались rc0, поддельная TSV-строка Forged и пустой stderr. TAB-мутант оставил только два предупреждения из трёх и пойман BIND_WARNINGS.

Первая попытка остановилась rc2 на неуникальном якоре модельного патча `mapfile -t _selected`: такой отбор есть и в TSV, и в человекочитаемом режиме. Якорь сужен к TSV-ветви, исходная ошибка сохранена в evidence.txt и не выдаётся за дефект production. Последующий полный назначенный прогон завершён с указанными выше rc. check_sdacha на ещё не слитом ремонте не заявляется зелёным и не запускался.

## Ремонт 2 — решение арбитра о байтовых границах

Основание: verdicts/arbitration/245-adversary-newline-path-arbitrage.md и verdicts/adversary/contracts-245-impl-v1-vyzov2.md. OBJECT до ремонта: 0331193a57cfa82ef18fe387e3b65d2615c55940. Новые клетки/стабы и их связи заданы кодом, не frozen-текстом. Прежние клетки и стабы сохранены.

bind-nested-lf-dir: внутри зоны `bad<LF>fake/Good.jsonl` с test/model-A и OBJECT=a×40; снаружи, в cwd, `fake/Good.jsonl` с forged/model-X. Оба TSV-вида, массовый и явный отбор проверяют полные потоки. Человекочитаемый явный отбор сравнивается побайтно с заранее снятым честным контролем тех же данных/mtime/basename в обычном каталоге; rc этого режима не приравнивается к TSV. Контроль измеренно даёт rc1 и test/model-A, ошибочный отбор — rc2 после заголовка с пустым stderr. Все вызовы выполняются до итогового сравнения: первая красная ветвь не скрывает остальные.

bind-trailing-lf-basename: в зоне `Good<LF>.jsonl` с отличимым test/model-B и честный Neighbor.jsonl с test/model-A. Массовый bind обязан дать только Neighbor и полное предупреждение `ПРЕДУПРЕЖДЕНИЕ: SESSION_ID_SKIPPED Good<LF><LF>`; без bind прежняя семантика сохраняет оба события. Явный Good во всех трёх режимах обязан дать rc2, пустой stdout и точную причину `NOT_IMPLEMENTED: сессия не найдена: Good`; Neighbor отдельно остаётся зелёным в обеих TSV-проекциях. Входные JSONL не изменяются.

Честная модель дополняет только одноразовую installation закреплённой BASE: оба построителя и оба потребителя списка NUL-безопасны, обе basename-операции не теряют LF и сохраняют особенность `.jsonl`. Архив installation теперь включает существующие `.omp/agents/architect.md` и `.omp/config.yml` с той же BASE, необходимые настоящему человекочитаемому CLI. Никакого двойника CLI/JSONL-парсера нет.

Стаб selected-line-splice возвращает строковый выход селектора и обоих потребителей; selected-tsv-lines и selected-human-lines независимо ломают каждый потребитель. basename-select-strips-lf и basename-bind-strips-lf независимо возвращают command substitution в каждом из двух мест. Каждый красен своей новой клеткой, честный сосед trace-valid зелён. Все адресные результаты NAMED_RED True / HONEST_NEIGHBOR True записаны сырыми в evidence.txt.

### Сквозной перечень на OBJECT (номера до ремонта)

| Строки models_actual.sh | Данные и граница |
| --- | --- |
| 137 / 242 | find→sort→cut→mapfile: списки путей, уже NUL на OBJECT; оба сохранены |
| 123 → 139 / 244 | селектор→mapfile: списки путей; все три перехода обязаны быть NUL, обе двери проверены |
| 122 / 178 | basename→идентичность: конечные LF должны сохраняться до literal comparison / проверки алфавита |
| 200 / 207 / 221 | read/while read: строки JSONL-квитков, model_change и пары id/target, НЕ пути; текстовая грамматика сохранена |
| 202 / 204 / 209 / 210 / 219 | printf в sed: текстовые поля тех же событий, НЕ пути |
| 227 | внешний TSV, НЕ внутренний транспорт пути |
| 85 | printf в sha256sum: байты канонического корня, не список записей |
| 136 / 160 | TAB-константа / текст заголовка JSONL, не список путей |
| 98 / 101 / 111 / 141 / 143 / 145 / 180 / 231 / 238 / 240 / 246 / 248 | диагностические printf; не используются как внутренние разделители |
| 250 / 279 / 284 / 285 | внешний человекочитаемый отчёт, не транспорт пути |
| 152 / 159 / 166 / 182 / 196 / 256 / 257 | grep/sed/jq/date получают `"$f"` непосредственно как argv |
| 262 | find→wc -l: отдельный остаток отображения ниже, не источник TSV/model binding |

НЕ ЗАЩИЩАЕТ: точность человекочитаемого счёта делегирования при LF в путях дочерних файлов не доказана; ловец reviewer, адресная проверка `find "$kids_dir" -name '*.jsonl' | wc -l` (строка 262 на OBJECT). На TSV/model binding этот счёт не влияет; это не амнистия любого из пяти блокирующих переходов.

НЕ ЗАЩИЩАЕТ: от прямой подмены доверенных JSONL/runtime тем же uid, в том числе подстановки источника через доступную ему ссылку; ловцы — изоляция и reviewer. Это не исключает обязанности сохранять байты имён при штатном чтении.

### Измерено ДО ремонта production

Команда: `TMPDIR=/tmp/dev-harness-verify/Architect245s/tmp python3 -B fixtures/workshop_project/odin_klass_dyry_245/acceptance.py --before-repair`; после исправления честной модели продолжена с индексом `2`. Режим before-repair проверяет ровно две ожидаемые красные клетки и не запускает downstream done/SDACHA-двери. Обычный запуск acceptance.py и дверь Production по-прежнему требуют rc0 исправленной реализации.

| Команда | rc | Наблюдение |
| --- | --- | --- |
| B --catalog | 0 | CELLS 31 STABS 31 |
| B --sintaksis | 0 | pinned shellcheck 0.11.0 |
| B --model | 0 | CELLS 31 FAILURES 0 |
| B --stabs (последовательно) | 0 | STABS 31 ЖИВЫХ 0 |
| B --repo . | 1 | CELLS 31 FAILURES 2: только bind-nested-lf-dir и bind-trailing-lf-basename; остальные зелены |
| python3 -B fixtures/workshop_project/odin_klass_dyry_245/context.py | 0 | FROZEN_SOURCES 142 INTERSECTIONS 113 CELLS 31 |

B = bash fixtures/workshop_project/odin_klass_dyry_245/red_odin_klass_dyry_245.sh. Сырые команды и полный вывод — evidence.txt, секции `245 REPAIR 2 BEFORE_REPAIR`; это краснота production на OBJECT, НЕ после-ремонтная зелень. Финальные B --repo ., check_sdacha --run и scoped 104/174/215/222 на едином SHA ремонта выполняет reviewer/orchestrator. Живой --sudit, модельное полномочие adversary и бюджет судов этой пачкой не менялись.

### Наблюдение процесса для main-only журнала

Класс: конструкция честного контроля. Цена/источник: первый B --model rc1 (91.158 с), сырой вывод сохранён. Историческая модель ремонтировала только TSV-построитель списка; прежде не исполнявшийся человеческий режим наследовал строковый построитель из BASE и давал ложную красноту уже дополненной модели. Закрыто добавлением того же NUL-примитива во второй построитель модели и включением настоящего конфигурационного окружения human CLI; повторный B --model rc0. Shared NABLIUDENIA_ARCHITECT.md и номер А-NN здесь не изменяются: запись делает orchestrator только в main. Хрупкость early-reader под параллельной нагрузкой остаётся адресным наблюдением adversary, ловец orchestrator/CI; настоящий последовательный selftest этой пачки зелёный, детерминизация сверх ремонта не добавлялась.

## v2 — R-0828 / V-0389, Rev245 Б-1 / О-1

База этой пачки — origin/main b337578df7105b96bb24ebe539009f980b24dc2e. Рабочая копия — изолированный каталог `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/t2a916dbc1/m`, ветка `wip/245/architect-v`. Входные файлы задания/вердиктов прочитаны полностью; production и конфиг станции не изменены.

Команда назначенного последовательного прогона: `env -i PATH="$PATH" HOME=/tmp/dev-harness-verify/245v-uUNho7 TMPDIR=/tmp/dev-harness-verify/245v-uUNho7 LANG=C.UTF-8 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck python3 -B fixtures/workshop_project/odin_klass_dyry_245/acceptance.py --before-v2`. Итоговый rc1 — НЕ успешная приёмка: ожидаемые автором Model/Stabs rc0 не получены. Все команды всё равно исполнены последовательно; полные потоки в evidence.txt, секция `245 V2 BEFORE_IMPLEMENTATION`.

| Команда | rc | Наблюдение |
| --- | --- | --- |
| consumer_source.py | 0 | настоящий исходник runner.ts извлечён из установленного omp; сохранён в evidence |
| B --catalog | 0 | CELLS 38 STABS 36 |
| B --sintaksis | 0 | Python compile, оба Node driver, pinned shellcheck |
| B --model | 1 | CELLS 38 FAILURES 2: только hook-consumer-race и hook-abort-signal |
| B --stabs | 1 | базовые CELLS 38 FAILURES 2; STABS 36 ЖИВЫХ 0; каждый именованный мутант отличим от своего зелёного базового контроля |
| B --repo . | 1 | CELLS 38 FAILURES 4: ровно hook-bare-rc2, config-timeout-above-budget, hook-consumer-race, hook-abort-signal |
| context.py | 0 | FROZEN_SOURCES 145 INTERSECTIONS 365 CELLS 38 MISSING 0 |

### До реализации v2 — сырые красные строки

```text
RED hook-bare-rc2 HOOK_REASON {'block': True, 'reason': 'использование:'}
RED config-timeout-above-budget CONSUMER_TIMEOUT_BELOW_BUDGET 30000
OBSERVED hook-consumer-race {"decision": {"block": true, "reason": "CONSUMER_TIMEOUT"}, "atDecision": "", "afterDecision": "START\n", "liveAtDecision": ["313470", "313477"], "hookLateResult": null, "exposed": false, "events": []}
OBSERVED hook-abort-signal {"decision": {"block": true, "reason": "CONSUMER_ABORT"}, "atDecision": "", "afterDecision": "START\n", "liveAtDecision": ["315609", "315611"], "hookLateResult": null, "exposed": false, "events": []}
CELLS 38 FAILURES 4
```

Это разные предъявления внешней отмены и таймаута, не объединённая клетка. H/T/D/U в consumer.mjs берутся побайтно из бинаря omp 18.18.8; единственный Bun.sleep(0) предоставлен Node timers/promises как один scheduler turn. Запускается настоящий spawn-guard.ts; ctx не получает сигнал, которого в настоящем U нет. Оба процесса из liveAtDecision — лидер двери и его рабочий потомок; после решения появляется START. Эти же клетки красны на модели: моделировать отсутствующий runtime API как существующий означало бы подделать честный контроль.

Не выполнено и не объявлено готовым: честная отменяющая модель v2, её адресные мутации «нет отмены по AbortSignal» / «START после отказа», зелёный Model/Stabs и pre_critic/freeze. Точная недостающая предпосылка — штатный доступ hook к AbortSignal его invocation и согласованная доставка отмены до решения потребителя. Изменять omp или его публичный API текущая раздача не разрешает. Блокер доложен Main; никто не разрешал ослабить V2-б. Настройка бюджета модели проверена настоящим `omp config get ... --json`: 1900000; production остаётся 30000.

### О-1 — способ и свидетельства

| Блок | Способ | Клетка / адресный стаб | Наблюдение прогона |
| --- | --- | --- | --- |
| первый GC-reader | клетка: стандарт Git не гарантирует, что consumer дочитает pipe | gc-empty-wide / gc-exit-first | честный rc0; мутант GC_SIGPIPE (141,''); сосед gc-small зелён |
| только warning | клетка: сравнение именованного результата | hook-warning-only / hook-warning-ok | честный ZAMOK_BROKEN; мутант вернул предупреждение; сосед hook-ok зелён |
| счёт дочерних файлов | канон NUL + клетка эффекта | kids-count / kids-lines | честно «делегировано 2»; мутант «делегировано 3»; trace-valid зелён |
| кеш отказа инструмента | клетка с настоящим parser/strace | cache-error / cache-tool-failure | CACHE_ERROR_RESULT SUBJECT_UNAVAILABLE … tool-failure; НЕТ traceback; cache-valid зелён |
| бюджет потребителя | штатный runtime config | config-timeout-above-budget / consumer-timeout-low | честно value1900000; мутант value30000 названно красен; hook-ok зелён |

Для SUBJECT_UNAVAILABLE только в cache-error преобразуется реальный предметный результат в Red; остальные сбои witness остаются именованным rc2. --stabs больше не скрывает адресные измерения за иной красной клеткой, но никогда не возвращает rc0 при красном базовом контроле; в зачёт мутации входят только зелёные базовые ветви.

### Сквозной перечень транспорта на b337578df (С-4)

`scripts/models_actual.sh`; снят grep по printf/mapfile/read/basename/find и местам чтения файлов:

| Строки | Данные / потребитель / граница |
| --- | --- |
| 142,249 | find→sort -z→cut -z→mapfile -d '': оба списка ПУТЕЙ NUL-терминированы |
| 128→144,251 | селектор printf '%s\\0'→оба mapfile -d '': ПУТИ |
| 126–127,185 | `${f##*/}` / `${...%.jsonl}`: идентичность basename без потери конечного LF; `.jsonl` сохранено особо; literal comparison |
| 207,214,228 | while/read: JSONL-квитки, model_change, id/target; НЕ пути |
| 165,209,211,216,217,226 | printf→grep/sed: текст заголовка/поля JSONL; НЕ пути |
| 234 | внешний TSV; НЕ внутренний транспорт пути |
| 85 | printf→sha256sum: байты канонического корня; НЕ список |
| 141,257,288,293–294 | TAB-константа и внешний человекочитаемый отчёт |
| 98,101,111,146,148,150,187,238,245,247,253,255 | диагностические printf; не внутренние разделители |
| 157,164,171,189,203,263,264 | grep/sed/jq/date получают `"$f"` непосредственно как argv |
| 244,246 | чтение установочных роли/конфига; путь фиксирован, не список JSONL |
| 266,271–273 | производный kids_dir передаётся quoted; find -print0→tr -cd '\\0'→wc -c считает файлы, grep рекурсивно читает роли |

Прежний текст остатка отображения выше — исторический, на старом OBJECT. Теперь kids-count отдельно зелён на production, а kids-lines пойман своей причиной; исключение для прямой same-uid подмены JSONL не расширено.

### Наблюдение процесса — только для main

Класс: конструкция seam / проверка существующего API. Источник/цена: v2-задание предполагало доступный AbortSignal хука; чтение настоящего runner.ts и назначенный прогон (610.16 с) доказали, что сигнал остаётся в приватном invocation scope, а U оборачивает только UI. Без этого чтения фикстура с ctx.signal дала бы ложную зелень и повторила Б-1 на живой станции. Не закрыто: нужен владелец runtime/API, ловец Main/critic до freeze. Общий журнал и номер А-NN в wip не изменены.
