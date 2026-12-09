# Контракт 245 — ODIN-KLASS: дыры сессии станции

ПРОДУКТ: станция
КЛАСС ЗАДАЧИ: кодовый (контракт + красные тесты одной пачкой; production не правит architect)
КЛАСС РИСКА: рисковый — безопасность допуска судей: ошибочный пропуск class-check открывает обход замка; роли/полномочия и fail-closed меняются только в названной границе.
АРХИТЕКТУРА: не применимо — инструмент станции, продуктовой операции модели 188 нет.
СДАЧА: fixtures/workshop_project/odin_klass_dyry_245/SDACHA.md
КОНТЕКСТ: fixtures/workshop_project/odin_klass_dyry_245/source.json — закреплённые commit/blob/sha256 frozen-соседей и единый каталог предъявлений.

## Боль и рамка

Воля R-0731 / V-0290: один контракт 245 на ODIN-KLASS, без обхода двери (m4311 п.5). Затравка владельца на BASE=bb27b5ba29257e64f81af4cecdd2a4bc037c8148. Измерения входа — task-odin245-architect.md и task-245-delta.md оркестратора от 07.12: не-ASCII basename рушит всю bind-трассу; GC отдаёт SIGPIPE; spawn синхронно блокирует TUI на 3–12 минут при load 25–35, заканчивается 180-секундным timeout одной карты. Прогрев 1088/1226 с не помогает historical-invalid: эта ветвь не пишет кеш. Первая строка stderr — предупреждение, а терминальный отказ скрывается. Это данные владельца/оркестратора, не новый benchmark автора.

Предмет — изоляция плохого basename при массовой трассе, устранение раннего закрытия внутренних труб GC и неблокирующее ограниченное ожидание настоящего --sudit с честной причиной и кешированием исторически нештатной карты как нештатной. Production здесь остаётся красным до implementer-glm. Не включаются другие ошибки 104/140/171, новые роли, модели, пороги ctx и рефакторинг дверей.

## Существующее

- models_actual.sh — единый производитель TSV 095/104/174/215, HARNESS_SESSION_HOME и буквальный --session уже есть. Отказ явного неконформного ID до отбора сохраняется; только массовый --bind должен переживать чужой плохой basename. Второй парсер JSONL не нужен.
- gc_agent_branches.sh уже хранит OID до/после, грацию, expect-kept, TMP-РЕАП и защиту worktree. Два конвейера worktree list → awk заканчивают читателя на первом совпадении; при большом настоящем реестре producer получает SIGPIPE под pipefail. Исправление — дочитывать producer, не ставить общий trap/|| true и не переводить любой rc141 в успех. Внешний потребитель, закрывший собственную stderr-трубу, не входит в эту причину: его SIGPIPE не амнистируется.
- .omp/extensions/spawn-guard.ts вызывает --sudit через spawnSync без бюджета. Хук уже пинует установку, нормализует isolated, блокирует закрытые предметы 235 и сохраняет особый процесс 140. Тяжёлый процесс заменяется асинхронным ожиданием; прочие решения не дублируются в TypeScript. Ранние синхронные отказы алфавита/отсутствия ctx сохраняют прежний интерфейс; consumers, ожидающие Promise, используют await.
- lib_klass_nahodki.py: karta_cached хранит только rc0; check различает rc1+stdout+пустой stderr (историческая грамматика) и сбой инструмента, предупреждает и пропускает историческую карту целиком. 239 уже даёт внешний SQLite, целостность и контекстный ключ. Используется тот же KartaCache, а не новый resolver/парсер; negative envelope имеет отдельное пространство ключей и не маскируется rc0.
- 171, 193, 204, 232: committed-адрес, полная раскрытая карта и история фазы участвуют в вычислении. Ключ 239 с HEAD/историей/OBJECT сохраняется: гипотеза «убрать HEAD» отвергнута без доказательства независимости раскрытия. Смена роли сама не меняет ключ, но смена OBJECT обязана инвалидировать его.
- 016/140: замок/START и атомарность batch — последняя дверь, не optimistic allow до окончания вычисления. Подготовленный runtime/OBJECT 172 не является разрешением миновать class-check. Дверь вызывается без смены argv/корней и ровно один раз.
- Существующие миры klass_nahodki_171, kesh_karty_239 и hook-драйверы 104/140/235 переиспользуются. 239/probe.py предоставляет реальный Git-world, настоящий parser и внешний strace-свидетель exec; его историческое ожидание повторного разбора нештатной карты мигрирует вместе с И3. Spy spawnSync в 140 должен наблюдать и асинхронный child-process; это изменение наблюдателя, не ослабление проверки предупреждения/замка.
- Сверены registry/plan.tsv и scoped refs wip/245,wip/239: строки 244/245 в этой базе ещё нет; открытый PR #1699 несёт owner-строки плана, его ленд — предпосылка freeze, не незаметная правка architect. PR #1692 — WT-071-234. Они не реализуют эти изменения. 239 origin/wip/239/implementer=767d51607 — уже применённый прежний кеш, не альтернативная negative-cache реализация. Другой scoped ветки 245 нет. Полные адреса frozen — source.json; постоянная проверка не переснимает origin.

Обещание и тип доказательства: реальные CLI дают rc/раздельные трубы, настоящий hook оставляет event-loop живым до завершения дочерней двери; strace подтверждает отсутствие повторного parser exec, а не текст HIT. Ожидания и снимки ledger/HEAD хранятся в памяти проверяющего до субъекта. Модель патчит только одноразовую installation закреплённой базы, не scripts/ кандидата.

## Frontier и выбор

1. Массовый bind: не расширять TSV-алфавит и не переименовывать журналы; адресно предупреждать и продолжать. Явный --session bad остаётся rc2: оператор потребовал конкретную недопустимую идентичность, тихо выбирать другую нельзя.
2. GC: дочитать оба внутренних Git-потока. Общий SIGPIPE trap либо гашение pipefail отвергнуты: они теряют настоящие ошибки и эффекты close-out.
3. Spawn: асинхронный child, ограниченное общее ожидание, kill всей группы при timeout; результат дождаться прежде допуска task. Вынести class-check после START или вернуть optimistic pass нельзя. Выбран общий предел 1800 с и бюджет одной карты 1500 с: покрывает предъявленный холодный прогрев 1226 с, но не обещает успех при произвольной нагрузке. Увеличение timeout без async оставляет исходную блокировку TUI.
4. Negative cache только для удостоверенного historical-invalid; сохраняются rc1, причина и предупреждение при каждом использовании. Не кешировать allow/deny, ledger, ошибки/таймауты. Это устраняет доказанный MISS без рискованной смены HEAD-зависимостей.

## Инварианты

И1. models_actual.sh --tsv --bind без --session: каждый basename вне `[A-Za-z0-9._-]+` пропускается со строкой stderr `ПРЕДУПРЕЖДЕНИЕ: SESSION_ID_SKIPPED <basename>`; остальные строки побайтно прежние, rc0 при наличии строки модели. Не осталось строк — rc2 NOT_IMPLEMENTED, не пустой успех. Явный --session вне алфавита — прежний именованный rc2 без TSV. Журналы не изменяются; без --bind прежняя семантика, привязка OBJECT и квитки 215 сохраняются.

И2. GC дочитывает внутренние Git producer-потоки даже после первого найденного worktree; объём реестра не меняет классификацию/rc. Все прежние эффекты удаления/сохранения веток, OID, грации, worktree и TMP-РЕАП сохранены. Настоящий expect-kept отказ остаётся rc1 с причиной. Нет глобального подавления SIGPIPE/ошибок.

И3. При OBJECT кешируется полный результат штатного парсера двух различных видов: успешная карта rc0 и historical-invalid (ровно rc1, непустой stdout, пустой stderr). Второй вид восстанавливается именно как rc1, а check заново печатает прежнее адресное предупреждение и пропускает целую карту. Новый процесс/роль на том же контексте не запускает parser. Ключ, целостность, внешний S и инвалидации 239 сохранены; повреждённая запись требует холодного расчёта или именованного rc2, не разрешения. Без OBJECT прежний некешируемый путь. Сбой инструмента и timeout не кешируются; ledger, scope, арбитраж и итог класса вычисляются заново.

И4. Путь --sudit в hook не блокирует event-loop на время дочерней двери: пока она ожидает, таймеры продолжают исполняться. До завершения нет допуска task. rc0 → прежний пропуск; rc1/rc2 → block с первой самостоятельной терминальной строкой stderr (`ОТКАЗ: ` либо `NOT_IMPLEMENTED: `), не с предшествующим предупреждением. Если терминальной строки нет/процесс не исполнился/получен сигнал — именованный fail-closed. Предыдущие слои 104/140/199/235 и передача isolated/argv/корней не меняются.

И5. Бюджет одной карты — 1500 с вместо 180; timeout — rc2 с ODIN_KLASS_UNAVAILABLE KARTA_TIMEOUT, не historical-invalid. Общий бюджет ожидания --sudit hook — 1800000 мс, после него block с `NOT_IMPLEMENTED: ODIN_KLASS_SPAWN_TIMEOUT`; дочерняя группа TERM→KILL, ни отложенного START, ни живого внука после возврата, event-file убран при всех исходах. Шов ODIN_KLASS_SPAWN_TIMEOUT_MS только снижает бюджет: десятичное целое 100…1800000; неконформное значение — fail-closed ODIN_KLASS_TIMEOUT_CONFIG, не бесконечность/пропуск. Production-скрипты не импортируют Python с созданием __pycache__; нормальный CLI и документированный прогрев запускаются python3 -B. Обещание не включает завершение тяжёлой проверки под любой нагрузкой: исчерпание бюджета всегда честно закрывает допуск.

## v2 — порядок таймаутов настоящего потребителя

Слово владельца R-0828 / V-0389 от 2026-12-09: «Для 245 разрешаю вариант А: поднять extensionHandlers.toolCallTimeoutMs станции выше бюджета двери (1800000 мс + kill-grace) штатным путём конфига, 245 v2 под свойства закрытия Б-1 (а)–(в) из Rev245, и один дополнительный adversary на допустимой модели тира. Смены моделей не разрешаю.» И1–И5, Frontier и остальные frozen-обязательства сохраняются.

§Существующее v2: production уже реализует async judgeAsync, общий бюджет 1800000 мс, SPAWN_KILL_GRACE_MS=1000 и SPAWN_REAP_WAIT_MS=2000. Шов ODIN_KLASS_SPAWN_TIMEOUT_MS только снижает бюджет по И5. Проектный `.omp/config.yml` уже задаёт штатный `bash.patterns`, проверяемый распарсенным omp. Reviewer Rev245 доказал, что реальный omp 18.18.8 ограничивает tool_call значением 30000 мс и не останавливает необслуживаемый child; предыдущая consumer-race проба подтверждает отсутствие invocation AbortSignal в ctx. Источники: verdicts/review/contracts-245-impl-v1-vyzov1.md, .review/2026-12-09-2451.md и evidence.txt; сведения о транспортировке путей — verdicts/arbitration/245-adversary-newline-path-arbitrage.md и сквозной перечень в SDACHA.md. Владельцы `.omp/config.yml` и production-путей по последним frozen-блобам перечислены механически в source.json/intersections.txt (включая совпадающие роли и оба направления вложенности); другие frozen-тексты не изменяются.

V2-а. Штатный проектный конфиг устанавливает `extensionHandlers.toolCallTimeoutMs: 1900000`. Это больше 1800000 + 1000 TERM→KILL + 2000 reap; остаётся 97000 мс резерва. Настройка не меняет модель/тир, argv двери или бюджет карты. Дано установка проекта и чистый HOME; когда `omp config get extensionHandlers.toolCallTimeoutMs --json`; тогда rc0 и числовое value не меньше 1900000. Дано значение 30000; когда B --repo . --case config-timeout-above-budget; тогда rc1 CONSUMER_TIMEOUT_BELOW_BUDGET. После реализации та же команда → rc0.

V2-б. Порядок таймаутов: бюджет хука + kill-grace < toolCallTimeoutMs потребителя (на станции также учтён reap и резерв V2-а). Хук завершает дверь собственным бюджетом и TERM→KILL группы ДО таймаута потребителя. Решение приходит от хука: block с `NOT_IMPLEMENTED: ODIN_KLASS_SPAWN_TIMEOUT`, не общий timeout потребителя. На момент решения и после него нет START/ledger-эффекта, живого потомка или event-file. Optimistic allow и перенос class-check после START запрещены; канал отмены omp не переизобретается.

V2-в. Дано настоящий hook кандидата, H/U из установленного бинаря omp и дверь медленнее предела потребителя; бюджет параметризован штатным ODIN_KLASS_SPAWN_TIMEOUT_MS так, что бюджет + kill-grace + reap < предел потребителя. Когда B --repo . --case hook-consumer-race; тогда rc0 с решением хука по бюджету, без START и живых pid на момент решения и после окна отложенного эффекта. Та же команда уже зелена на production v1. Дано нарушенный порядок таймаутов; когда та же клетка проверяет такой носитель; тогда rc1 CONSUMER_LATE_EFFECT либо CONSUMER_TIMEOUT_ORDER. B --model и B --stabs → rc0 с зелёными честными контролями; привязки мутаций задаёт только код model.LINKS.

V2-г (С-1 Rev245). Голая строка без терминального префикса при rc2 не является причиной двери: результат ровно ZAMOK_BROKEN (`ОТКАЗ: страж замка сломан (fail-closed)`). Дано такая дверь; когда B --repo . --case hook-bare-rc2; тогда после реализации rc0; до реализации rc1 HOOK_REASON. Голая именованная причина rc1 по 157 сохраняется. О-1 закрывается адресными предъявлениями обоих GC-читателей, предупреждения без терминальной строки, LF в путях дочерних журналов и незакешируемого отказа инструмента; traceback не считается RED.

НЕ ЗАЩИЩАЕТ v2: при нарушенном порядке таймаутов (например, откате настройки станции к 30000) эффекты двери остаются; ловцы — config-timeout-above-budget и reviewer. omp 18.18.8 invocation signal не передаёт; внешняя отмена вызова, SIGKILL потребителя и отказ ядра не получают обещания отмены двери; ловцы — оператор/изоляция/reviewer.

## Совместимость и решения владельца

| Заменяемое обязательство | Frozen-источник | Замена | Подписывает |
| --- | --- | --- | --- |
| bind-строка вне алфавита рушит весь вывод | frozen/contracts/104/2:32, Решения п.2 | И1: массовый пропуск с предупреждением; явный --session сохраняет 174 | владелец, R-0756 |
| hook читает первую stderr-строку, rc2 всегда generic broken | frozen/contracts/140/8:73, Инварианты п.1 | И4–И5: await процесса и терминальная причина при сохранении fail-closed/порядка | владелец, R-0756 |
| historical-invalid не кешируется | frozen/contracts/239/1:41, И4 | И3: отдельный целостный negative-result с тем же rc/предупреждением | владелец, R-0756 |

«245: утверждаю замены frozen-обязательств 104/2:32, 140/8:73, 239/1:41 по таблице контракта и бюджеты 1500 с (карта) / 1800 с (spawn); прочее не ослаблять.»

Источник: слово владельца R-0756, V-0313, через консультанта 2026-12-07 ~22:15 UTC; kontrol 5f5eb2f.
Статус: замены утверждены словом R-0756; строка РАЗРЕШИЛ — при freeze.

Не меняются 104 алфавит/пин, 174 буквальный явный отбор, 215 fallback, 016/026/030 GC-классификация, 140 атомарность/START/особый процесс, 171 историческая политика и арбитраж, 193/204/232 раскрытие карт, 235 closure. 239/probe.py invalid-map мигрирует с прежнего ожидания cold к warm; остальные его инвалидации и негативные причины неизменны. Исторические frozen-тексты не правятся. Fail-closed и порядок решений сохранены; optimistic pass запрещён.

### Orch-peak: условная граница

Репо ops/server/root/orch-peak:310–319 уже имеет wait_live_agents с ORCH_HARD_GRACE=1800; ctx:386–391 вызывает его ДО wait_saved/маркера. Вход консультанта `/tmp/dev-harness-verify/consultant/245-orch-peak-vhod/` (history.txt, SHA256SUMS, installed-orch-peak и его stat) фиксирует установленный /usr/local/sbin/orch-peak с sha256 c68d2a62cd39edcc323b1c8e9f16b2510da82eba7cf235096ae85ebacc2d94d2 — те же байты, что ops/server/root/orch-peak в 4049723533017e014730c82ee2ac57c15c884e8c (234/E). mtime 2026-12-07 17:25:41Z: переустановлен в 17:25; 234/E меняет ORCH_MARK на ORCH_RESTART_MARKER, не удаляет ожидание. Сохранённый orch-peak.log заканчивается 07.12 09:00; переданный journalctl с 06:00 за окно 16:30–17:15 показывает только штатные срабатывания orch-peak@ctx каждые 15 минут, без ошибок. Байты установки ДО 17:25 не сохранились; бэкап 2026-10-03 не является снимком этого окна. Историческая причина рестарта живых субагентов не доказана: текущая установка и штатный журнал её не устанавливают. По условию R-0731 нет доказанного дефекта репо — orch-peak ВНЕ реализации 245; историческая атрибуция остаётся у оркестратора/074. Никаких новых ctx-порогов или механики рестарта здесь нет.

## Проверяемый шов и демаркация

Реальные CLI models_actual.sh и gc_agent_branches.sh; общий CLI lib_klass_nahodki.py с настоящими Git/парсером; настоящий register/tool_call spawn-guard.ts с управляемым ответом дочернего процесса. Последний шов доказывает обработку rc/причины и отзывчивость hook, НЕ честность class-check: её независимо доказывает реальный helper с committed FAIL/ledger. Искусственные задержки/ошибки — условия процесса, не двойник Git/грамматики. Для timeout парсера доступный KARTA_TIMEOUT уменьшается в одноразовом драйвере реального модуля; парсер остаётся настоящим.

Конформные события/START/профиль/карта — прежние 140/171; допустимые TSV-ID по И1. stdout/stderr не смешиваются. Shell-данные — аргументы, сравнения literal; новый парсер чужой карты не вводится. Контрпример валиден, если различает обещанный эффект на конформном входе и сохраняется при смене допустимых ID, OBJECT, repoId и scratch-путей. Нельзя считать найденным дефектом разрешённое значение или объявлять traceback поимкой стаба. Ожидание с диска субъекта после вызова не считывается. Установка и frozen-census закреплены BASE/commit/blob/sha256; refs origin установки не являются входом игрушечного Git-мира.

Граница будущих refs (явное исправление обещания 245 по verdicts/critic/contracts-245-v1.md, К-07/К-11): снимается обещание неизменности всего результата при ЛЮБОМ расширении живой выборки вердиктов. Ключ 239 включает идентичность R, OBJECT, HEAD, rev-list HEAD, путь/blob и состав вычисления; имена тегов и refs вне HEAD в ключ не входят. Но штатный history читает git log --all: тег на ранее недостижимый critic-commit добавляет живой вердикт. Это другой вход class-check, не порча кеша; его новое адресное предупреждение обязательно, подавлять его нельзя. При том же blob ключ и тёплое чтение парсера сохраняются, но совокупный stderr/решение могут законно измениться. Честная модель не меняет ни history, ни фильтр автора, ни warning.

В закреплённом мире с неизменной выборкой вердиктов более поздние собственный/чужой frozen-теги (локально и в отдельном bare origin мира) сохраняют rc, полные stdout/stderr, HEAD/ledger и нулевой повторный parser exec. Отдельно предъявляется расширение выборки: заранее существовавший недостижимый critic-commit с той же картой становится достижимым; ожидается прежнее плюс его точное предупреждение без повторного parser exec. Оба ожидания хранятся в памяти до холодного вызова; изменение HEAD при прежнем дереве остаётся отдельной обязательной холодной инвалидацией. Это граница собственного обещания 245, а не новая замена frozen-обязательства или расширение слова R-0756.

Н-39: привязки обманных стабов к различающей ветви и честному соседу живут в model.LINKS, не в контракте. Отсутствующий snapshot/runtime, неуникальная модельная замена, пустой каталог, сбой построителя/strace → rc2 NOT_IMPLEMENTED; это не предметная краснота.

## Приёмочный критерий

B — bash fixtures/workshop_project/odin_klass_dyry_245/red_odin_klass_dyry_245.sh; HOME и TMPDIR — отдельный scratch вне копии; прогоны — в env -i с PATH, LANG=C.UTF-8 и pinned VALIDATE_STD_SHELLCHECK.

Дано production до реализации v2; когда B --repo .; тогда rc1 с адресным RED ровно hook-bare-rc2 и config-timeout-above-budget; остальные клетки, включая hook-consumer-race, зелены. Дано честная модель на той же закреплённой installation; когда B --model; тогда rc0 FAILURES 0. Дано адресные обманные стабы; когда B --stabs; тогда rc0, ЖИВЫХ 0, у каждого NAMED_RED true и HONEST_NEIGHBOR true.

- `bash fixtures/workshop_project/odin_klass_dyry_245/red_odin_klass_dyry_245.sh --repo . --case config-timeout-above-budget` → красная: RED

Дано реализованный носитель; когда B --repo .; тогда rc0: плохой массовый basename не роняет хорошую трассу, явный плохой/пустой отбор отказан, GC широкого реестра завершён без SIGPIPE и реальный expect-kept отказ сохранён, повторный historical-invalid не запускает parser при прежнем результате/предупреждении, изменение OBJECT/грамматики и повреждение кеша не амнистируются, ledger перечитывается, hook жив во время ожидания и возвращает точную терминальную причину/timeout без внука/event-leak. На одном task-событии дверь --sudit реально исполняется ровно один раз с прежними argv и корнями. Будущие теги при прежней выборке вердиктов не меняют полный результат/эффект; новый достижимый critic-вердикт получает собственное предупреждение, но прежний blob не разбирается повторно — граница определена в §Проверяемый шов.

Правила: B --catalog и B --sintaksis → rc0; python3 -B fixtures/workshop_project/odin_klass_dyry_245/context.py → rc0; bash scripts/check_spec_ready.sh . contracts/245-odin-klass-dyry-sessii.md → rc0; bash scripts/check_provodka.sh --grammar . contracts/245-odin-klass-dyry-sessii.md → rc0; bash scripts/check_sdacha.sh . contracts/245-odin-klass-dyry-sessii.md --run → rc0; bash scripts/check_ceilings.sh . → rc0. Сырые результаты — evidence.txt. pre_critic запускает только orchestrator.

После реализации неизменённые scoped семьи 104/174/215, 016/026/030 GC, 140/199/235 spawn, 171 class-check и 239 (с единственной миграцией invalid-map) → rc0. Реальный станционный замер --sudit при доступной нагрузке записывается оркестратором: rc/elapsed/терминальная причина; нельзя обещать зелень при исчерпанном бюджете. Прогрев — python3 -B, без записи в основной checkout.

CI-step check:odin-klass-dyry-245-family-selftest после реализации вызывает B --repo ., --stabs, --catalog, --sintaksis и context.py; каждый rc0. Шаг/замер/gen_ci_steps --write/--check — orchestrator; чужие строки не меняются, красный production до реализации в CI не подключается.

## Зоны

ЗОНА architect: contracts/245-odin-klass-dyry-sessii.md fixtures/workshop_project/odin_klass_dyry_245/
ЗОНА implementer-glm: scripts/models_actual.sh scripts/gc_agent_branches.sh scripts/lib_klass_nahodki.py .omp/extensions/spawn-guard.ts .omp/config.yml fixtures/zashchita_main_104/_mir.sh fixtures/workshop_project/odin_agent_140/stancija_odin_agent_140.sh fixtures/workshop_project/odin_agent_140/process_ekrany_140.py fixtures/workshop_project/kesh_karty_239/probe.py ops/server/README.md
ЗОНА orchestrator: registry/ci-steps.tsv registry/ci-zamery.tsv .github/workflows/ci.yml
ЗОНА critic: verdicts/critic/
ЗОНА adversary: verdicts/adversary/
ЗОНА reviewer: verdicts/review/

ПРОВОДКА:
- guard=scripts/zamok_predmeta.sh
ПРОВОДКА-ЭНФОРСМЕНТ: ремонт существующих исполняемых потребителей; новых поведенческих норм роли нет. Реальные callers сохранены; CI подключается тем же PR после реализации, docs ops/server/README описывает async/budget/прогрев -B.

## Предпосылки

ПРЕДПОСЫЛКИ:
- setting Linux, Git, bash, jq, Python3/jsonschema/tarfile filter, Node с TypeScript stripping и strace; pinned shellcheck из ops/server/validators.tsv. Новых секретов/variables/environments/settings GitHub нет.
- setting CI: только новая строка selftest и её измерение в существующем генераторе; harness.project.json не меняется.

## Модель угроз

ЗАЩИЩАЕТ:
- От потери всей массовой трассы из-за одной чужой непредставимой идентичности и от пустого зелёного результата.
- От SIGPIPE раннего внутреннего читателя GC без сокрытия предметных отказов.
- От повторного тяжёлого разбора уже удостоверенного historical-invalid, блокировки event-loop, подмены терминальной причины предупреждением и неограниченного ожидания/отложенного дочернего эффекта после timeout.
- От использования кеша как сохранённого допуска: живые ledger/scope/арбитраж и реальные class-check решения сохраняются.

НЕ ЗАЩИЩАЕТ:
- Подмена доверенного runtime, установки, JSONL или кеша тем же uid с пересчётом digest: прежняя граница 104/171/239; ловцы — изоляция и reviewer.
- Отказ памяти/ядра, произвольная нагрузка, недоступная установка и внешний читатель, намеренно закрывший stderr: именованный fail-closed где достижим; ловцы — оператор и мониторинг станции.
- Историческая точная атрибуция старой root-установки orch-peak: байты до переустановки 07.12 17:25 не сохранились, журнал 16:30–17:15 показывает только штатные срабатывания; причина рестарта живых субагентов не доказана; ловцы — 074/оркестратор. Изменять рабочую ctx-механику без доказательства запрещено.
- Другие frozen-двери, полная производительность CI, архитектура продукта и общий аудит станции — отдельные предметы по очереди.

## Пересечения

Все строки относятся только к И1–И5: новая семантика названа таблицей совместимости; остальное не ослабляется. Снимок и строки сгенерированы context.py, источник — immutable Git commit/blob/sha256, не будущие теги.

<!-- BEGIN FROZEN CENSUS -->
ПЕРЕСЕЧЕНИЕ architect: contracts/245-odin-klass-dyry-sessii.md — 993 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/odin_klass_dyry_245/ — 054 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/odin_klass_dyry_245/ — 055 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/odin_klass_dyry_245/ — 105 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer-glm: .omp/config.yml — 002 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer-glm: .omp/config.yml — 005 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer-glm: .omp/config.yml — 010 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer-glm: .omp/config.yml — 011 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer-glm: .omp/config.yml — 012 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer-glm: .omp/config.yml — 025 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer-glm: .omp/config.yml — 166 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer-glm: .omp/config.yml — 186 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer-glm: .omp/config.yml — 998 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer-glm: .omp/extensions/spawn-guard.ts — 011 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer-glm: .omp/extensions/spawn-guard.ts — 099 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer-glm: .omp/extensions/spawn-guard.ts — 104 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer-glm: .omp/extensions/spawn-guard.ts — 140 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer-glm: .omp/extensions/spawn-guard.ts — 157 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer-glm: .omp/extensions/spawn-guard.ts — 199 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer-glm: .omp/extensions/spawn-guard.ts — 234 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer-glm: .omp/extensions/spawn-guard.ts — 235 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer-glm: fixtures/workshop_project/kesh_karty_239/probe.py — 054 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer-glm: fixtures/workshop_project/kesh_karty_239/probe.py — 055 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer-glm: fixtures/workshop_project/kesh_karty_239/probe.py — 105 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer-glm: fixtures/workshop_project/kesh_karty_239/probe.py — 239 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer-glm: fixtures/workshop_project/odin_agent_140/process_ekrany_140.py — 054 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer-glm: fixtures/workshop_project/odin_agent_140/process_ekrany_140.py — 055 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer-glm: fixtures/workshop_project/odin_agent_140/process_ekrany_140.py — 105 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer-glm: fixtures/workshop_project/odin_agent_140/process_ekrany_140.py — 140 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer-glm: fixtures/workshop_project/odin_agent_140/process_ekrany_140.py — 229 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer-glm: fixtures/workshop_project/odin_agent_140/process_ekrany_140.py — 234 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer-glm: fixtures/workshop_project/odin_agent_140/stancija_odin_agent_140.sh — 054 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer-glm: fixtures/workshop_project/odin_agent_140/stancija_odin_agent_140.sh — 055 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer-glm: fixtures/workshop_project/odin_agent_140/stancija_odin_agent_140.sh — 105 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer-glm: fixtures/workshop_project/odin_agent_140/stancija_odin_agent_140.sh — 140 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer-glm: fixtures/workshop_project/odin_agent_140/stancija_odin_agent_140.sh — 229 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer-glm: fixtures/zashchita_main_104/_mir.sh — 104 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer-glm: fixtures/zashchita_main_104/_mir.sh — 222 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer-glm: ops/server/README.md — 074 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer-glm: ops/server/README.md — 081 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer-glm: ops/server/README.md — 085 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer-glm: ops/server/README.md — 093 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer-glm: ops/server/README.md — 175 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer-glm: ops/server/README.md — 186 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer-glm: ops/server/README.md — 189 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer-glm: ops/server/README.md — 196 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer-glm: ops/server/README.md — 199 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer-glm: ops/server/README.md — 234 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer-glm: ops/server/README.md — 244 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer-glm: ops/server/README.md — 997 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer-glm: scripts/gc_agent_branches.sh — 016 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer-glm: scripts/gc_agent_branches.sh — 026 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer-glm: scripts/gc_agent_branches.sh — 030 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer-glm: scripts/gc_agent_branches.sh — 072 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer-glm: scripts/lib_klass_nahodki.py — 171 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer-glm: scripts/lib_klass_nahodki.py — 239 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer-glm: scripts/models_actual.sh — 028 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer-glm: scripts/models_actual.sh — 095 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer-glm: scripts/models_actual.sh — 104 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer-glm: scripts/models_actual.sh — 174 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer-glm: scripts/models_actual.sh — 215 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 002 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 003 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 004 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 005 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 006 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 007 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 008 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 011 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 015 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 016 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 020 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 021 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 027 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 036 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 038 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 039 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 040 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 043 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 045 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 057 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 058 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 059 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 060 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 062 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 063 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 070 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 071 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 072 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 078 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 083 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 084 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 087 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 090 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 092 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 093 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 094 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 095 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 099 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 100 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 109 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 110 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 112 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 114 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 140 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 141 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 142 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 145 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 146 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 147 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 148 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 149 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 153 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 154 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 157 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 158 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 159 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 163 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 166 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 167 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 168 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 169 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 170 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 171 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 172 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 173 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 174 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 175 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 177 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 178 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 181 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 182 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 184 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 185 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 186 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 187 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 188 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 189 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 190 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 191 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 192 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 193 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 195 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 196 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 197 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 198 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 199 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 200 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 201 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 203 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 204 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 205 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 206 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 207 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 208 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 209 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 210 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 211 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 212 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 217 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 218 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 219 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 221 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 222 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 223 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 224 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 226 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 227 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 228 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 229 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 231 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 232 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 233 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 234 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 235 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 236 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 238 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 239 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 241 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 242 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 243 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 244 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 994 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 995 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 996 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 997 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 998 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 083 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 084 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 087 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 090 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 092 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 093 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 094 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 095 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 103 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 110 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 112 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 113 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 114 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 140 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 141 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 142 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 143 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 145 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 146 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 147 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 148 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 149 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 153 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 154 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 157 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 158 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 159 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 163 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 166 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 167 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 168 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 169 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 170 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 171 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 172 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 173 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 174 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 175 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 177 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 178 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 181 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 182 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 184 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 185 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 186 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 187 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 188 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 189 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 190 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 191 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 192 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 193 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 195 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 196 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 197 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 198 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 199 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 200 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 201 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 203 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 204 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 205 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 206 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 207 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 208 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 209 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 210 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 211 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 212 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 217 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 218 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 219 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 221 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 222 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 223 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 224 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 226 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 227 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 228 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 229 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 231 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 232 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 233 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 234 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 235 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 236 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 238 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 239 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 241 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 242 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 243 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 244 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 994 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 995 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 996 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 997 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 998 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 114 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 140 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 141 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 142 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 143 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 145 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 146 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 147 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 148 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 149 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 153 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 154 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 157 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 158 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 159 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 163 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 166 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 167 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 168 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 169 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 170 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 171 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 172 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 173 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 174 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 175 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 177 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 178 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 181 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 182 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 184 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 185 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 186 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 187 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 188 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 189 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 190 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 191 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 192 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 193 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 195 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 196 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 197 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 198 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 199 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 200 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 201 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 203 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 204 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 205 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 206 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 207 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 208 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 209 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 210 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 211 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 212 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 217 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 218 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 219 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 221 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 222 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 223 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 224 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 226 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 227 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 228 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 229 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 231 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 232 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 233 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 234 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 235 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 236 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 238 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 239 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 241 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 242 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 243 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 244 только И1–И5 и v2 245; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 995 только И1–И5 и v2 245; остальные обязательства сохранены
<!-- END FROZEN CENSUS -->

## Незаполненные требования:
нет
