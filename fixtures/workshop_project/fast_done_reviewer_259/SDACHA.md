# СДАЧА 259 — committed reviewer accept

BASE=884dc49f00527c15e74b4eddf28ef9f6485a4ffa. Начальная копия detached на этой базе, без заявленной заданием заглушки; адрес доставки не редактировался. Production и уставные пути не изменялись.

Швы: bash scripts/done_contract.sh CARD REASON R и python3 scripts/lib_fast_track.py done --repo R --card CARD --reason REASON. Настоящие одноразовые Git-репозитории, origin/main и штатный CI gate. API — ровно внешний curl-shim из 258, не живой GitHub и не выдуманный второй механизм суда. Ожидания rc/вывода/refs/index/файлов фиксируются в памяти до субъекта; tag обязан быть annotated и на H. Полный путь сравнивается побайтно с BASE.

## Двери

- Model-1 · fixtures/workshop_project/fast_done_reviewer_259/verify.py --door model-1 · 0 · 0
- Model-2 · fixtures/workshop_project/fast_done_reviewer_259/verify.py --door model-2 · 0 · 0
- Repo-1 · fixtures/workshop_project/fast_done_reviewer_259/verify.py --before-implementation --door repo-1 · 0 · 0
- Repo-2 · fixtures/workshop_project/fast_done_reviewer_259/verify.py --before-implementation --door repo-2 · 0 · 0
- Catalog · bash fixtures/workshop_project/fast_done_reviewer_259/red_fast_done_reviewer_259.sh --catalog · 0 · 0
- Syntax · bash fixtures/workshop_project/fast_done_reviewer_259/red_fast_done_reviewer_259.sh --sintaksis · 0 · 0
- Installation · bash fixtures/workshop_project/fast_done_reviewer_259/red_fast_done_reviewer_259.sh --installation · 0 · 0
- Census · fixtures/workshop_project/fast_done_reviewer_259/context.py · 0 · 0
- Census-regression · fixtures/workshop_project/fast_done_reviewer_259/verify.py --door census-regression · 0 · 0
- Hygiene · bash fixtures/workshop_project/fast_done_reviewer_259/hygiene.sh · 0 · 0
- Spec · bash scripts/check_spec_ready.sh . contracts/259-fast-done-reviewer-verdikt.md · 0 · 0
- Grammar · bash scripts/check_provodka.sh --grammar . contracts/259-fast-done-reviewer-verdikt.md · 0 · 0
- Suite-258-1 · fixtures/workshop_project/fast_done_reviewer_259/verify.py --door suite-258-1 · 0 · 0
- Suite-258-2 · fixtures/workshop_project/fast_done_reviewer_259/verify.py --door suite-258-2 · 0 · 0
- Suite-258-3 · fixtures/workshop_project/fast_done_reviewer_259/verify.py --door suite-258-3 · 0 · 0
- Suite-258-4 · fixtures/workshop_project/fast_done_reviewer_259/verify.py --door suite-258-4 · 0 · 0
- Partitions · fixtures/workshop_project/fast_done_reviewer_259/verify.py --partitions · 0 · 0

Лист авторской формы ДО production: Repo-1/Repo-2 требуют ровно свою часть cases.BEFORE_CELLS и её зелёное дополнение; rc1 субъекта принимается recorder только после сверки множеств, наружный rc0. После реализации orchestrator заменяет --before-implementation на --after-implementation в обеих строках и обновляет канон shard_lines; запускает verify.py --b4 --after-implementation. Обычный verify.py без --b4/--before-implementation требует полного зелёного production и не определяет автоматически, что считать красным.

## Каталог и измеренный исход

CELLS 165 STABS 13. Census: `FROZEN 447 INTERSECTIONS 372 CELLS 165 STABS 13`; source@sha256 committed снимка 258: `5605a6fc0f20cef5416bf7a1d125a311fbd361f5b66f0989361a18dd07b8520b`. Токен двери: `CELLS 165 FAILURES 0`; `ZHIVYH 0`; каждая строка стабов — NAMED_RED True HONEST_NEIGHBOR True CONTROL True. Исторически на BASE 884dc49f было `CELLS 153 FAILURES 102` (102 новых красных, 51 зелёный контроль); после fix6 (носитель реализации v1 9a6b34dc6) ровно 8 новых красных — BEFORE_CELLS = повтор строки OBJECT с неконформным значением на обеих дверях, исторические BASE-красные не возвращаются. Авторская команда verify.py --b4 вернула rc0. Сырые команды/rc/stdout/stderr, ожидаемые и наблюдённые множества — evidence.json/evidence.txt, не переписанный вручную результат. Ниже замеры fix2 сохранены как история прежнего каталога 113/11, не текущие токены.

Перечень всех имён клеток, ожидаемых rc/причин и связей стабов печатает B --catalog; нормативный источник — cases.CASES, раздельные shell/lib клетки и full-path-unchanged. Модель не устанавливается в scripts и не исполняется вместо production в --repo. Независимый счёт — verify.py --counts: AST литерального каталога/связей против фактических множеств GREEN/RED и пойманных стабов.

Разбиение листа: 17 дверей вместо исходных 13; model+stabs 259 и repo 259 — по две части, model+stabs 258 — четыре. SHARDS и shard_lines в verify.py — единый манифест/генератор канонических строк. --partitions и --counts сверяют полные каталоги клеток И стабов с объединением частей через Counter (без потери/дубля), канон строк — побайтно с секцией «Двери». --partition-regression предъявляет потерю и дубль части каждой семьи и честную перестановку. Внутри части честный результат model служит тем же честным контролем stabs; каждый мутант и его сосед получают свежие отдельные миры. Общий только результат в памяти одного процесса, не Git/TMPDIR. Лимиты станции 300/900 не повышаются; отдельные полные --model и --stabs обеих семей сохраняются.

Команды листа запускаются по одной. Внутри тяжёлой части --jobs 2 делит координату ещё пополам через worker_shards: ровно два дочерних процесса, у каждого отдельные mkdtemp TMPDIR и HOME, без унаследованных GIT_*/GitHub credentials. Каждый процесс строит свои Git-миры и собственный cache мутантов; writable Git/TMPDIR между ними нет. stdout/stderr собираются родителем и печатаются в порядке координат, evidence пишет только родитель. --partitions проверяет также объединение внутренних частей, recorder сверяет фактические клетки и успешные предъявления с полными ожидаемыми множествами ДО субъекта. Потеря/дубль внутреннего worker проверяется --partition-regression.

Предъявления: пустые reviews и verdict-only потомок, две verdict-only записи, LF/CRLF, APPROVED без вердикта, FAIL/поздний FAIL/поздний accept/круг 10/дубли/конфликты, critic/adversary/чужой предмет, nonancestor/неизвестный/пустой/двойной OBJECT, повтор OBJECT с неконформным значением (invalid/пусто/проза/хвостовой пробел) и второй валидной строкой/CRLF-дублем, отдельные код/тест/карточка/иной путь/похожий префикс/rename в хвосте, dirty/untracked/work-symlink/Git-symlink, первая строка/проза/BOM/CR/пробелы/accept-with, два направления identity-конфликта, CHANGES_REQUESTED/COMMENTED/DISMISSED, API 5xx/невалидный JSON/неполнота/дубликаты, прежние PR/CI/scope/test/class-ноги, own/foreign будущие теги, корневая и проектная раскладки, исторические формы config/done_forms. Связи обманок — только stabs.LINKS.

## Карта классов

- К-01 · чисто · вход: verify.py — свежий системный TMPDIR перед каждой командой, полный транскрипт; окончательный pre_critic запускает orchestrator на committed кандидате · - · -
- К-02 · чисто · вход: R-1060 п.1, §Существующее, BASE/source@sha256 и исходные Git/API CLI; норму APPROVED не объявляем отсутствующей в ролях · - · -
- К-03 · чисто · вход: full-path-unchanged побайтно, ordinary/risky не получают fast, регрессы PR/CI/scope/test независимы от валидного accept · - · -
- К-04 · чисто · вход: context.py генерирует пересечения по историческим frozen tags; production/roles/registry вне изменения architect · - · -
- К-05 · чисто · вход: rc-команды контракта, verify.py --b4 --before-implementation; после реализации default либо --b4 --after-implementation требует все клетки зелёными · - · -
- К-06 · чисто · вход: unknown-object и reviews malformed/truncated/duplicate — rc2; swallow-unknown различим, авария инструмента не считается поимкой · - · -
- К-07 · чисто · вход: публичные done CLI в настоящем Git; модель повторно использует только неизменённые ноги 258, synthetic API не живое свидетельство · - · -
- К-08 · чисто · вход: stabs.LINKS даёт поимку своего дефекта и честного соседа; запись intermediate registry красит SIDE_EFFECT, не посторонний rc · - · -
- К-09 · чисто · вход: каждый хвост code/test/card/other/prefix/rename, тип носителя, грамматика решения, round 2/10 и формы r/plain/legacy предъявлены отдельно · - · -
- К-10 · чисто · вход: before-снимок в памяти, полный контроль файлов/index/HEAD/refs и annotated tag на H, точное множество 102 новых красных на BASE · - · -
- К-11 · чисто · вход: cases.py — литеральные ожидания до субъекта; фактический диск/вывод не определяет ожидаемый результат · - · -
- К-12 · чисто · вход: Git NUL/plumbing, config/done_forms.json, канонические нормативные замены генерируются, bash validate_std/shellcheck и hygiene 041 · - · -
- К-13 · чисто · вход: замкнутый whitelist наружного исхода ревью-ноги; только синтетические значения, Git/curl stderr не принимается · - · -
- К-14 · чисто · вход: LF/CRLF и verdict-only хвост зелены, API empty/5xx не требуют второго login, честный сосед каждой мутации остаётся зелёным · - · -
- К-15 · чисто · вход: --catalog считает живые имена, --counts независимо AST против результатов, нулевая выборка отказана · - · -
- К-16 · чисто · вход: безопасность done; Git identity не доказывает личность/смысл ревью, прежний check_sud_model и владелец остаются ловцами · - · -
- К-17 · н/п · вход: станционная дверь, не продуктовая операция/новый writer/isolationKey, sourceCanon станции не объявлен · - · -

## Миграция 258 — только замещаемая нога

probe.py: добавлен адаптер committed review после исходного мира, обновлён H всех API до субъекта; done-no-review/other-pr-review → нет своего reviewer, stale-review → OBJECT с кодовой дельтой, self-review → автор кода, dismissed → файловый FAIL, duplicate-review → rc2. Остальные входы/ожидания не менялись. Модель model.py заменяет ровно reviews-блок на общий фикстурный reference259. stabs.py не меняется: no-review/stale-review теперь проверяют новую ногу. test_requirement.py меняет только две устаревшие APPROVED-фразы целого нормативного сравнения, без изменения R-1018. reviewer_259.py — тонкий импорт адаптера, source.json пересчитан; этот лист — адресное дополнение. norms.json, замороженный контракт 258, исторические before_review/before_fences и все production-файлы не редактируются.

Каждому снятому approval-предъявлению дана эквивалентная проверка committed свидетельства: отсутствие, свежесть, независимость, отказ вместо разрешения, свой предмет/канал; дубликат и неполнота API остаются fail-closed. Право этой конкретной конверсии — R-1060 п.1; это не право ослаблять соседние ноги.

## ЧТО НЕ ДОКАЗАНО

Самоссылочный committed OBJECT=H не строится: это SHA-фиксированная точка. Равенство допускается отношением, живой честный пример имеет O<H с verdict-only хвостом; Git replace/фальшивый Git не используются. Содержание независимого суда/подлинность author, полнота protectedPaths и реальность сценария продукта — reviewer/владелец и прежняя materialization/check_sud_model. Транспорт 258 — curl shim, а не HTTP-сокет/настоящий GitHub. Net-diff не ловит изменение с полным откатом; ловец reviewer аудитом истории. Snapshot .git/objects не sandbox против произвольного вредоносного субъекта. Полный путь доказан неизменностью байтов и отказом не-быстрого, не повторным выполнением всех исторических done-тегов. Выпуск harness-stable проводит consultant.

## Процессное наблюдение для main-журнала

Без номера А: условие «committed OBJECT=H» и одновременно HEAD включает этот вердикт создаёт криптографическую самоссылку; слепая имитация через фальшивый Git дала бы ложный честный контроль. Цена — предотвращённый фиктивный позитив; источник — правило Git commit→tree→blob и фактический порядок reviewer commit после OBJECT. Класс конструкции; закрыто отношением O≤H/verdict-only и явной границей, согласование передано orchestrator. Общий NABLIUDENIA_ARCHITECT.md в wip не правится.

Первый модельный прогон выявил ошибки самой проверки: whitelist не включал прежний scope-отказ с относительным symlink-путём; r1 носитель объявлял конфликтующее поколение v1 при default_version=0; эталон direct-lib ошибочно делегировал обычный класс полному CLI. Исправлены причина и честные контроли, обязательства не ослаблялись; повторный --b4 подтвердил весь модельный каталог и адресные мутации. Цена/источник — первый model rc1, его сырой транскрипт сохранён в evidence.

Итоговая сдача: `verify.py --b4` rc0; `check_provodka.sh . contracts/259-fast-done-reviewer-verdikt.md` rc0; `check_sdacha.sh . contracts/259-fast-done-reviewer-verdikt.md --run` rc0, сырой итог `СДАЧА: лист зелёный (двери=13 карта=17/17 дельта=0)`. Прогоны 258 внутри сдаточного листа вызываются через существующий recorder verify.py, поэтому их полный stdout/stderr/rc остаётся в evidence, а перед каждым создаётся свежий TMPDIR. После реализации обязательна замена Repo-before на Repo-after и отдельный --after-implementation; до неё 72 красных не выдаются за зелёный production.

При конверсии 258 сначала выяснилось, что добавление accept к не-быстрым test-ordinary/test-risky меняло прежнюю именованную причину отказа, а отсутствие независимой ревью-предпосылки у quoted-class маскировало старую мутацию free-text-class новым отказом ревью-ноги. Исправлен мир: обычные/рисковые карточки сохраняют отсутствие review, quoted-class получает независимую предпосылку, чтобы дефект классификации оставался наблюдаем. Полярности клеток и связи stabs.py не менялись. Финальные сырые итоги: `CELLS 246 FAILURES 0`, `ZHIVYH 0`, оба rc0. Конверсионный раздел SDACHA 258 размещён до BEGIN I9 SUBMISSION, чтобы его сохранял существующий генератор submission().

Полный check_zones.sh не запускался; выполнена только сверка ЗОНА-строк. CI/уставные замены и pre_critic на итоговом кандидате проводит orchestrator. Источник проверки счёта: `AST_CELLS 113 RUN_GREEN 113 AST_STABS 11 RUN_CAUGHT 11`, rc0. Процессный журнал main в этой ветке не менялся.

## Дельта

- К-01 · канон/инструмент · fixtures/workshop_project/fast_done_reviewer_259/verify.py --partition-regression · 0 · 0
- К-08 · канон/инструмент · bash fixtures/workshop_project/fast_done_reviewer_259/red_fast_done_reviewer_259.sh --model --case shell/record-role-critic · 0 · 0
- К-02 · канон/инструмент · bash scripts/check_provodka.sh --grammar . contracts/259-fast-done-reviewer-verdikt.md · 0 · 0

## Замеры fix2 — история до окончательного кандидата

На базе 04568d5882608e41e87267ca4aeec2e668bde166 исходные 13 дверей замерены отдельно: model 180.152 с, stabs 64.191 с, repo-before 207.298 с, catalog 0.165 с, syntax 0.286 с, installation 0.157 с, census 4.516 с, census-regression 0.324 с, hygiene 5.954 с, spec 0.089 с, grammar 0.114 с, model-258 138.691 с, stabs-258 402.561 с. Uptime/load average в сырых строках evidence: 21.57/13.81/7.72 в начале → 13.66/11.92/11.17 перед листом; исходный лист rc1 за 601.753 с, таймаут 300 с stabs-258; конец 6.03/8.87/10.02. Риск >150 с: model, repo-before, stabs-258.

Первое разбиение (20 дверей, ещё отдельные model/stabs) дало все rc0, максимум отдельной двери 100.810 с, но лист 686.972 с при load average 3.20/5.38/7.46 → 4.98/5.34/6.28: недостаточный запас от бюджета 900. Поэтому окончательная форма объединяет model+stabs внутри частей и повторно использует уже измеренные честные результаты, а не повторяет те же проверки; различающая сила мутантов/соседей неизменна. Исторические записи evidence сохранены.

Второй последовательный вариант (17 объединённых дверей) дал rc0 всех команд и листа, но 643.462 с листа при load average 8.65/10.47/8.69 → 2.47/4.52/6.43; отдельная suite-258-3 заняла 162.653 с на load 11.42→13.27. Адресный профиль девяти фабрик мутантов — по 0.744–0.855 с, всего 7.13 с: гипотеза «дорогое клонирование — основная причина» отвергнута, перекройка групп мутаций не применялась. Для запаса по wall-clock использованы два полностью изолированных worker внутри каждой тяжёлой двери с детерминированным порядком вывода, без изменения набора предъявлений и лимитов.

## Окончательный замер fix2

Кодовый кандидат: 92c63aaab95316b4a32da0c6a3e38b1d762b4a50. Каждая строка ниже реально исполнена отдельным /usr/bin/time, новый TMPDIR, PYTHONDONTWRITEBYTECODE=1, заданный shellcheck, без GIT_* и без повышения SDACHA_TIMEOUT_SEK/SDACHA_BUDZHET_SEK. Сырые команды, uptime, stdout/stderr/rc и secs — записи fix2-final:* в evidence.json/evidence.txt; временные измерительные скрипты удалены.

| Дверь | rc | secs |
|---|---:|---:|
| Model-1 | 0 | 30.755 |
| Model-2 | 0 | 30.402 |
| Repo-1 | 0 | 30.597 |
| Repo-2 | 0 | 29.670 |
| Catalog | 0 | 0.098 |
| Syntax | 0 | 0.180 |
| Installation | 0 | 0.097 |
| Census | 0 | 2.617 |
| Census-regression | 0 | 0.180 |
| Hygiene | 0 | 4.079 |
| Spec | 0 | 0.067 |
| Grammar | 0 | 0.090 |
| Suite-258-1 | 0 | 55.017 |
| Suite-258-2 | 0 | 48.833 |
| Suite-258-3 | 0 | 79.862 |
| Suite-258-4 | 0 | 56.342 |
| Partitions | 0 | 0.126 |

Сумма отдельных дверей: 369.012 с вместо исходных 1004.498 с; максимум 79.862 с, рискованных >150 с нет. Реальный `bash scripts/check_sdacha.sh . contracts/259-fast-done-reviewer-verdikt.md --run` без повышающих ENV: rc0, secs=379.167; `СДАЧА: лист зелёный (двери=17 карта=17/17 дельта=1)`. Uptime/load average перед листом 09:03:47: 4.19/4.40/5.20; после 09:10:06: 5.35/5.08/5.23. Это замер живой станции, не обещание времени при неограниченной будущей нагрузке. Сохранены 113 клеток/11 стабов 259 и 246 клеток/90 стабов 258; полный source-каталог сопоставляется с объединением внешних и внутренних частей. Контроли удаления/дублирования двери и worker дают именованный rc1 PARTITION_INCOMPLETE; перестановка дверей/worker остаётся зелёной.

Процессное наблюдение для main-журнала, без номера А: прежний verify.py принудительно ставил 1800/3500 для листа, тогда как pre_critic запускает его с реальными 300/900. Цена — локальный зелёный исход не доказывал проходимость потребителя; источник — код recorder и живые таймауты pre_critic из задания. Класс инструмента/сдачи; закрыто удалением повышающих ENV, отдельными замерами всех команд и живым листом на умолчаниях. Общий журнал в wip не редактировался.

Живой красный контроль fix2: временно удалена строка Suite-258-4 из реального SDACHA.md; `python3 -B fixtures/workshop_project/fast_done_reviewer_259/verify.py --partitions` завершился кодом 1 с `ValueError: PARTITION_INCOMPLETE: SDACHA`. Строка восстановлена до окончательных проверок; это отдельный реальный rc процесса, не только подпись RC=1 в self-test.

## Полная сдача fix2 на закоммиченном кандидате

После удаления временных скриптов и коммита листа выполнен весь набор задания. check_precision_gate: rc0, secs=16.063; check_spec_ready: rc0, secs=0.069; check_threat_model: rc0, secs=0.174; check_ceilings: rc0, secs=0.684; check_provodka --grammar: rc0, secs=0.092. verify.py --b4: rc0; полные отдельные model/stabs 259 дали `CELLS 113 FAILURES 0` (103.925 с) и `ZHIVYH 0` (32.580 с), production-before — ровно `CELLS 113 FAILURES 72` и точное множество BEFORE_CELLS (138.286 с, rc1 субъекта ожидаем). --counts: rc0, `AST_CELLS 113 RUN_GREEN 113 AST_STABS 11 RUN_CAUGHT 11`. Catalog/sintaksis/installation/context/hygiene/census_regression — каждый rc0; context: `FROZEN 447 INTERSECTIONS 372 CELLS 113 STABS 11`. Полные НЕразбитые model/stabs 258: rc0, `CELLS 246 FAILURES 0` (116.110 с), `ZHIVYH 0` (338.754 с). Последний полный stabs-258 остаётся длинным вне листа; лист покрывает тот же набор bounded-частями, не возвращает этот полный прогон в дверь с лимитом 300.

Финальный `bash scripts/pre_critic.sh contracts/259-fast-done-reviewer-verdikt.md`: rc0, secs=423.775, stdout `КРИТИК: дверь зелёная`, AUTHOR_FAILURES []; load average 6.308/7.645/6.685 → 17.660/10.491/7.926. Пройдены precision, spec-ready, Н-39, форма контекста/Существующее, предпосылки, трек, модель угроз, потолки, грамматика проводки, весь сдаточный лист. Предпосылки вывели `PREDPOSYLKI_OK secrets=0 variables=0 environments=0 settings=3`; проектные source/architecture-ноги не вооружены в станционном вызове. Других красных причин в этой полной цепочке не осталось. Сырые команды и исходы дописаны в evidence, прежние красные не переписаны. Последний коммит после этих проверок содержит только накопленный evidence и это резюме; кодовые файлы не менялись.

Не доказано сверх прежних границ: приёмка реализованного production 259 (он намеренно ещё красен ровно своим BEFORE_CELLS), живой GitHub/CI, смысл независимого reviewer accept, выпуск stable и верхняя граница времени при произвольно большей нагрузке. Production, уставные роли/AGENTS, CI/registry и текст контракта 258 этой правкой не изменялись.

## Исправление по первому вердикту критика — fix3

База исправления e1173ecd96eb35b5e483edb09639ec3628786ceb, ветка wip/259/fix3. Блок К-08 закрыт проверкой обязательных полей непосредственно в единственной committed строке СУД, а не каталогом review или текстом вне записи. Новые негативы отдельно предъявляют critic/adversary в поле роли, отсутствие, пустоту и повтор каждого обязательного поля, отсутствие всей записи. Их честные соседи: штатный reviewer и разрешённые записи N/M, SANKCIJA N, пояснение после вызова, перестановка полей, пояснение модель-факта. Прежние LF/CRLF и формы имён остаются в полном каталоге. Адресный foreign-record-role различим именно на committed чужой роли; его связь и положительный сосед находятся только в stabs.LINKS. Фабрика adapter.text общая для обеих семей и всех положительных миров, поля не исправляются точечно только для empty-reviews.

Блок К-02 закрыт прямым guard=scripts/lib_fast_track.py: действующий --grammar принимает Python-цель (ограничение — один токен, не расширение .sh). Обоснование и ловец названы в ПРОВОДКА-ЭНФОРСМЕНТ; публичный done_contract.sh неизменен. Нормативные role-каналы сохранены. Прямое подключение цели в реестре CI перед done остаётся зоной orchestrator, не скрывается транзитивным вызовом публичной двери.

До правки на этой базе воспроизведено: honest rc0 tag_rc0; foreign_role rc0 tag_rc0; missing_role rc0 tag_rc0. Новая клетка shell/record-role-critic до правки эталона: rc1 проверки, RED RC,REASON,TAG_BEFORE_DENIAL SUBJECT_RC 0. После правки тот же адресный приём: honest rc0, v1, tag_rc0; foreign_role и missing_role rc1, FAST_TRACK_REVIEW carrier, tag_rc128 (тега нет). Сырой после-исход добавлен в evidence; прежние записи не переписываются.

Процессное наблюдение для main-журнала, без номера А: канальная --grammar проверяет форму одного токена и не доказывает прямое подключение Python-проверки; транзитивный вызов из shell-обвязки не эквивалентен видимому для check_provodka guard. Источник — действующий check_provodka.sh и блок К-02; закрыто прямым полем и явной обязанностью CI-подключения orchestrator до done. Общий журнал main в wip не редактируется.

### Замер fix3 на кодовом кандидате

Кандидат 4c73d90d1ce24ef6a8b1d77672ac655569c11777. Все строки ниже исполнены последовательно через /usr/bin/time -p, с новым системным mkdtemp TMPDIR, PYTHONDONTWRITEBYTECODE=1, заданным pinned shellcheck, без GIT_* и без повышения бюджетов. Сырые stdout/stderr/rc/secs/load_average сохранены добавлением строк fix3:* в evidence.json/evidence.txt.

| Дверь | rc | secs |
|---|---:|---:|
| Model-1 | 0 | 36.377 |
| Model-2 | 0 | 35.991 |
| Repo-1 | 0 | 38.878 |
| Repo-2 | 0 | 38.097 |
| Catalog | 0 | 0.094 |
| Syntax | 0 | 0.173 |
| Installation | 0 | 0.095 |
| Census | 0 | 2.580 |
| Census-regression | 0 | 0.178 |
| Hygiene | 0 | 3.627 |
| Spec | 0 | 0.075 |
| Grammar | 0 | 0.092 |
| Suite-258-1 | 0 | 47.895 |
| Suite-258-2 | 0 | 43.545 |
| Suite-258-3 | 0 | 75.557 |
| Suite-258-4 | 0 | 48.769 |
| Partitions | 0 | 0.133 |

Максимум двери 75.557 с. Отдельный живой check_sdacha --run: rc0, 374.611 с, `СДАЧА: лист зелёный (двери=17 карта=17/17 дельта=3)`; load average 2.682/2.390/1.921 → 2.528/2.564/2.164. Лимиты 300/900 не повышались. Нагрузка замера оказалась ниже 4–7; верхняя граница времени при большей нагрузке не доказана этим прогоном.

Полный verify.py --b4: rc0, 301.717 с; отдельно его model rc0 (116.675 с, CELLS 153 FAILURES 0), stabs rc0 (29.447 с, ZHIVYH 0), production-before rc1 (155.421 с, CELLS 153 FAILURES 102), AUTHOR_FAILURES []. Независимый --counts: rc0, `AST_CELLS 153 RUN_GREEN 153 AST_STABS 12 RUN_CAUGHT 12`; --partitions и --partition-regression rc0. Бюджет листа относится к разбитым Repo-1/Repo-2, не к полному внешнему b4.

check_precision_gate, check_spec_ready, check_threat_model, check_ceilings, check_provodka --grammar, catalog, sintaksis, installation, context, hygiene и census_regression — каждый rc0. Прежняя семья 258 целиком: --model rc0, CELLS 246 FAILURES 0 (90.690 с); --stabs rc0, ZHIVYH 0 (278.157 с). Набор 246/90 и исторические предъявления не сокращались. Пересчёт context: FROZEN 447 INTERSECTIONS 372 CELLS 153 STABS 12.

### Финальная дверь fix3

После удаления одноразовых attack/measurement-скриптов на committed кандидате 988a9ac6042b075176dd8cf7cbdacb0fb432f446 исполнен `bash scripts/pre_critic.sh contracts/259-fast-done-reviewer-verdikt.md`: rc0, secs=394.533, stdout `КРИТИК: дверь зелёная`, AUTHOR_FAILURES []; /usr/bin/time real 394.59, load average 0.914/1.684/1.922 → 3.290/2.837/2.359. Полный сдаточный лист прошёл повторно внутри штатного pre_critic, бюджеты не повышались. Последующий коммит несёт только добавленный evidence и это резюме, не меняет кодовый кандидат.

В этой зоне не доказаны и не выдаются за выполненные: будущая production-реализация (сейчас её точный before-каталог красен), прямой CI/registry-вызов нового guard (orchestrator) и две уставные замены owner-канала до done, живой GitHub/CI, подлинность/содержание reviewer, время при нагрузке 4–7. Текущие registry/ci-steps.tsv/hooks/workflows не содержат lib_fast_track.py прямым токеном; запрос подключения передан Main, чужая зона не редактировалась. Блок К-02 исправляет цель поля и явно называет эту необходимую проводку, а не утверждает её выполненной формальной зеленью --grammar.

## fix4 — восстановление различимости скрытого класса 258 на production 259

База 45f8855850fe3efb2309af56cb516e716439771b, ветка wip/259/fix4, кодовый кандидат 983220bf98938d4dc532cc2d8862bce5485afd47. Точный базовый commit уже находился в object DB изолированной копии: выполнен checkout по SHA без fetch/смены origin. Адрес доставки не редактировался. Единственная кодовая правка — review-предпосылка миров `done-fence-*` в probe.py 258; ordinary/risky по-прежнему без review. Контракты, production, CELLS/LINKS, ожидания и причины отказов не менялись.

Диагноз подтверждён кодом: прежний фильтр `model.card_class(...) or done-quoted-class` исключал скрытые fence-декларации; production-мутанты открывали fast, но упирались в отсутствующий committed review и сохраняли ожидаемый клеткой rc1. Теперь используется тот же attach258, который создаёт настоящий reviewer-коммит с verdict-only хвостом и обновляет H API до субъекта. Все ранее неразличимые мутации дают RC/TAG_BEFORE_DENIAL/REFS_CHANGED, а их честные соседи и контроли остаются зелёными.

Перед каждой командой создавался свежий системный TMPDIR, PYTHONDONTWRITEBYTECODE=1; shellcheck задан по pinned пути из задания. Полные сырые команды/rc/stdout/stderr — добавленные записи fix4:* в evidence.json/evidence.txt.

| Команда | rc | с | Наблюдение |
|---|---:|---:|---|
| 258 --stabs | 0 | 341.606 | ZHIVYH 0; каждая строка NAMED_RED/HONEST_NEIGHBOR/CONTROL True |
| 258 --model | 0 | 126.675 | CELLS 246 FAILURES 0 |
| 258 --catalog | 0 | 0.122 | CELLS 246 STABS 90 |
| 258 --sintaksis | 0 | 0.201 | без ошибок |
| 259 --repo . | 0 | 183.913 | CELLS 153 FAILURES 0 |
| 259 --model | 0 | 155.716 | CELLS 153 FAILURES 0 |
| 259 --stabs | 0 | 34.387 | ZHIVYH 0; каждая строка NAMED_RED/HONEST_NEIGHBOR/CONTROL True |
| 259 --catalog | 0 | 0.119 | CELLS 153 STABS 12 |
| 259 --installation | 0 | 0.111 | HISTORICAL_BASE RC 0 |
| 259 --sintaksis | 0 | 0.193 | без ошибок |
| context.py | 0 | 2.857 | FROZEN 447 INTERSECTIONS 372 CELLS 153 STABS 12 |
| hygiene.sh | 0 | 4.420 | 4/4 классов |
| production-мутация класса в одноразовой копии | 0 | 10.839 | позитивы красны, обычные/рисковые соседи зелены |
| verify.py --door suite-258-1 | 0 | 63.697 | AUTHOR_FAILURES [] |
| verify.py --door suite-258-2 | 0 | 54.214 | AUTHOR_FAILURES [] |
| verify.py --door suite-258-3 | 0 | 91.673 | AUTHOR_FAILURES [] |
| verify.py --door suite-258-4 | 0 | 62.248 | AUTHOR_FAILURES [] |
| verify.py --partitions | 0 | 0.152 | сохранены 246/90 и 153/12 |

Анти-подгонка: в одноразовом настоящем Git-клоне production-функция class_is_fast заменена на return False. На исходном production done-green и done-fence-closed дают честный rc0; на мутанте обе клетки краснеют с RC/TAG_EFFECT/REVIEW_NOT_QUERIED/CI_NOT_QUERIED и SUBJECT_RC 1. done-ordinary/done-risky/done-test-ordinary/done-test-risky остаются зелёными; отдельный ls-tree их миров подтверждает отсутствие reviewer. Одноразовый скрипт удалён до сдачи.

Проверяемые источники не меняют хешей: source.json 258 содержит inputs из probe.BASE и неизменённые CELLS/LINKS; context.py 259 берёт probe.py из закреплённого исторического BASE. Обновлять historical census под рабочую правку не требуется. Штатные четыре затронутые двери уложились в 300 с без повышения ENV; максимум внешнего recorder 91.673 с. Полный --stabs 258 дольше 300 с, но в листе 259 он уже разбит на четыре двери; сам лист целиком в fix4 не запускался.

Ошибка одноразового измерителя не скрыта: первый запуск verify.py --door suite-258-1 вернул rc1 после успешного тела батареи из-за отсутствующих load_before/load_after в новых записях fix4. Добавлены только эти поля со значением null там, где нагрузка не снималась; прежние записи/исходы не переписаны. После исправления измерителя штатные двери прошли rc0. Этот rc1 остаётся в evidence; он не является отказом production или основанием менять батарею.

Процессное наблюдение для main-журнала, без номера А: конверсия общей ревью-ноги, прикрепляющая accept только к честно распознанному fast-классу, уничтожает различимость мутаций самого распознавания. Источник — фильтр world() и production-мутации; цена — потеря адресной поимки скрытого класса. Класс конструкции; закрыто независимой committed review-предпосылкой скрытых fence-миров и живыми соседями без изменения оракула. Общий журнал main в wip не редактируется.

Не доказано в fix4: полный check_sdacha/pre_critic/check_provodka на финальном кандидате, реальный GitHub/CI, подлинность/содержание независимого суда, бюджет полного листа при произвольной нагрузке. Финальную общую проводку и суды выполняет orchestrator. Предмет этой правки не расширен.

## fix5 — собственные временные каталоги батареи

База e0727d40fa9f2041a4097193a86ab4d53990a605, ветка wip/259/fix5. Только fixture-гигиена: миры fast258 теперь контекстные; оба потребителя держат контекст до завершения субъекта и сверок. Воркеры и двери используют finally-уборку собственного TMPDIR вместо утечки в жёстко заданный /tmp. Общий примитив повторяет удаление после chmod u+w, предупреждает в stderr при неудаче, не подменяя rc. Дочерние процессы завершаются/дожидаются до уборки; SIGTERM разворачивает finally, KeyboardInterrupt/исключения тоже проходят через него. Кэш мутантов и вложенные клоны, созданные детьми внутри worker/verify TMPDIR, удаляются вместе с этим собственным корнем после завершения детей. census-регрессия использует тот же примитив.

Шов контроля — настоящая узкая клетка shell/empty-reviews, дополнительно её worker-разбиение и настоящая catalog-дверь через verify.run_door. hygiene.py снимает множество имён до субъекта в памяти, проверяет отсутствие новых worker259-/verify259-/fast258- только внутри уникального TMPDIR своего запуска и затем убирает этот корень. hygiene.sh сохраняет прежние четыре класса и добавляет temporary-cleanup. Адресный --mutation-regression выключает finally-удаление мира, не его Git/CLI/ожидания: честный (rc=0, new=0), мутант (rc=0, new=1); регресс-контроль rc1 на мутанте, обрамляющая проверка поимки rc0.

Сырые исходы добавлены записями fix5:* в evidence.json/evidence.txt. До исправления одна production-клетка: GLOBAL_BEFORE 15 / GLOBAL_AFTER 15; OWNED_BEFORE 0 / OWNED_AFTER 1 / NEW 1; du -sh свежего fast258-каталога — 572K; rc0, 1.774 с. Исходная регрессия rc1: HYGIENE_DIRS BEFORE 0 AFTER 1 NEW 1. После исправления тот же честный контроль rc0: BEFORE 0 AFTER 0 NEW 0; адресный мутант оставляет ровно один свой мир. Это собственный узкий замер, не повторная оценка ранее сообщённых консультантом гигабайтов.

Исторический source/census не перегенерируется под рабочие байты: context.py 259 читает источники из BASE, source.json 258 — inputs из своего BASE плюс неизменённые CELLS/LINKS. Frozen-контракт, production, роли, CI и registry не меняются.

Вне зоны оставлены самостоятельные утечки: fast_track_258/verify.py:75 (verify258-), lifecycle.py:97 (launch258-), fences.py:73 (кэш mutant258-), before_fences.py:27 (before258-), before_review.py:70 (review-before258-); все пути относительно fixtures/workshop_project/. Их собственная уборка — отдельный предмет, а не неявное расширение fix5. Запуск этих детей внутри собственного worker/verify-корня ограничивает время жизни вложенных каталогов, но их самостоятельные прямые запуски этим не исправлены.

Процессное наблюдение для main-журнала, без номера А: изоляция HOME/TMPDIR без finally ограничивала взаимное влияние, но не время жизни копий; повторные суды превращали безопасные одноразовые миры в накопление диска. Источник — adapter.run_workers/verify.main и узкое предъявление 0→1; класс конструкции; закрыто контекстным владением и поведенческим контролем. Общий журнал main в wip не редактируется.

### fix5: последовательная проверка

Перед каждой командой измеритель создавал новый системный mkdtemp TMPDIR, передавал его через env вместе с PYTHONDONTWRITEBYTECODE=1 и pinned VALIDATE_STD_SHELLCHECK; затем убирал только собственный корень. Тяжёлые команды не перекрывались. Для КАЖДОЙ строки ниже сырой итог каталогов: `OWNED_BEFORE 0 OWNED_AFTER 0 NEW 0` и `GLOBAL_BEFORE 15 GLOBAL_AFTER 15 NEW 0`; исходные 15 каталогов /tmp не удалялись. Полные команды/stdout/stderr/rc/secs — записи fix5:* evidence.

| Команда | rc | с | Наблюдение |
|---|---:|---:|---|
| 259 --repo . | 0 | 194.889 | CELLS 153 FAILURES 0 |
| 259 --model | 0 | 143.688 | CELLS 153 FAILURES 0 |
| 259 --stabs | 0 | 33.971 | ZHIVYH 0, все NAMED_RED/HONEST_NEIGHBOR/CONTROL True |
| 259 --catalog | 0 | 0.133 | CELLS 153 STABS 12 |
| 259 --sintaksis | 0 | 0.216 | синтаксис и pinned shellcheck |
| 259 --installation | 0 | 0.135 | HISTORICAL_BASE RC 0 |
| context.py | 0 | 2.981 | FROZEN 447 INTERSECTIONS 372 CELLS 153 STABS 12 |
| hygiene.sh (исправленный вход) | 0 | 6.579 | 5/5 классов |
| hygiene.py --mutation-regression | 0 | 2.373 | HONEST (0, 0), WITHOUT_FINALLY (0, 1) |
| 258 --model | 0 | 117.177 | CELLS 246 FAILURES 0 |
| 258 --stabs | 0 | 326.667 | ZHIVYH 0, все NAMED_RED/HONEST_NEIGHBOR/CONTROL True |
| verify.py --door suite-258-1 | 0 | 56.327 | AUTHOR_FAILURES []; тело двери 56.172 с |
| verify.py --door model-1 | 0 | 40.169 | AUTHOR_FAILURES []; тело двери 40.104 с |
| verify.py --partitions | 0 | 0.138 | model=153/2 repo=153/2 suite-258=246/4, STABS 12/90 |
| census_regression.py | 0 | 0.179 | собственный Git-мир удалён |
| адресные исключения/сигналы | 0 | 0.339 | SIGTERM rc143, KeyboardInterrupt rc-2, RuntimeError/ошибка построения; каталоги удалены |

Первый новый worker-вход гигиены был неконформным: 1/153 после удвоения даёт знаменатель 306 при каталоге 153. Сохранён исход fix5:hygiene rc1, 4/5, NOT_IMPLEMENTED: SHARD_COORDINATE. Исправлен только вход регрессии на 2/76 (две настоящие verdict-descendant клетки в разных воркерах); прежняя грамматика координат, четыре класса, каталог и проверки не ослаблялись. После правки входа 5/5.

Лимиты листа не повышались: обе требуемые тяжёлые двери меньше 300 с; полный прямой --stabs 258 занял 326.667 с, но не является отдельной дверью листа 259 (там сохранено разбиение на четыре). Полный check_sdacha/pre_critic/check_provodka и весь лист на финальном кандидате в fix5 не прогонялись; их выполняет orchestrator. Не доказаны SIGKILL/авария станции, успешная уборка при отказе прав/ФС (в этом случае предусмотрено предупреждение), живой GitHub/CI и исправление самостоятельных утечек вне зоны.

fix5: дополнительная адресная проба read-only дерева и отказа callback — rc0, 0.028 с, `READONLY_TREE REMOVED True`, `CLEANUP_FAILURE WARNING True SUBJECT_RC 7`; OWNED 0→0, GLOBAL 15→15. Уборка восстанавливает обход недоступного каталога после chmod, а не теряет его содержимое после повторного scandir/open. Ошибка самой уборки любого обычного exception-класса остаётся предупреждением и не подменяет исход субъекта.

fix5: сверка исторических байтов — rc0: `HISTORY JSON_RECORDS 313 PRESERVED 313`, `HISTORY JSON_PREFIX_BYTES_PRESERVED TEXT_PREFIX_PRESERVED SDACHA_PREFIX_PRESERVED`; новые записи имеют только префикс fix5:. В JSON меняется необходимый разделитель перед новыми элементами массива, старые записи и их сериализованный префикс сохраняются; evidence.txt и SDACHA.md сохраняют исходные файлы побайтными префиксами. Одноразовые измерители/пробы не включаются в коммиты.

## fix6 — красные клетки повтора строки OBJECT (блок adversary, вызов 1)

База 9a6b34dc6da2f824a1e4fae901b9b6b3174b62ec, ветка wip/259/fix6c. Только красный канон по блоку «повтор самостоятельной строки OBJECT пропускается»; production не тронут. Шесть новых случаев duplicate-object-{invalid,other,empty,prose,space,crlf} на обеих дверях: 153→165 клеток. Эталон review.py считает СТРОКИ ПОЛЯ (любая строка с префиксом OBJECT=), затем грамматику значения — модель не повторяет дефектный regex-счёт. BEFORE_RED замещён носителем реализации v1: ровно invalid/empty/prose/space × 2 двери = 8 красных; another-valid и CRLF-дубль отвергаются уже текущим production и остаются честными негативными контролями, исторические 102 BASE-красных не возвращаются. Каждой object-клетке назначен честный сосед одной строкой OBJECT (empty-reviews, для crlf-дубля — crlf) словарём cases.OBJECT_NEIGHBORS; сосед проверяется в основном цикле --model/--repo и печатается в каталоге (honest_neighbors).

Живой стаб regex-object-count (12→13): одноразовая установка — копия scripts+config+ops+registry с committed грамматикой, AST-замена только OBJECT-блока reviewer_accept на regex-счёт совпадений. Краснеет именованной клеткой shell/duplicate-object-invalid (rc0 v1 + тег на мутанте), сосед shell/empty-reviews зелёный; на честной реализации остаётся пойманным (ZHIVYH 0). Воспроизведение атаки (fix6:repro): добавление OBJECT=invalid в committed verdict-reviewer мира empty-reviews — обе публичные двери rc0 v1, аннотированный тег. Одноразовое доказательство (fix6:proof): честная запись-строками-поля в той же одноразовой копии зелёна на всех 16 object-клетках обеих дверей; откат на regex — NAMED_RED True на обеих дверях, сосед зелёный. Первый запуск измерителя (fix6:proof rc1) упёрся в done: DONE_FORMS_CONFIG — поверхность одноразовой установки не содержала schema/ops/registry; расширение поверхности есть правка измерителя, исход сохранён в evidence.

### fix6: последовательная проверка

Каждая команда: свежий системный mkdtemp TMPDIR, PYTHONDONTWRITEBYTECODE=1, load1<10 перед запуском, тяжёлые по одной; после каждой OWNED_REMAINING [] и GLOBAL_NEW [] (своих worker259-/verify259-/fast258-/mutant259-/fix6-259- следов нет). Полные транскрипты — записи fix6:* в evidence.json/evidence.txt.

| Команда | rc | с | Наблюдение |
|---|---:|---:|---|
| 259 --model | 0 | 144.291 | CELLS 165 FAILURES 0 |
| 259 --repo . | 1 | 194.328 | CELLS 165 FAILURES 8 — ровно BEFORE_CELLS |
| 259 --stabs | 0 | 43.024 | ZHIVYH 0, 13/13 NAMED_RED/HONEST_NEIGHBOR/CONTROL True |
| 259 --catalog | 0 | 0.157 | CELLS 165 STABS 13, before_red 8, honest_neighbors 14 |
| 259 --sintaksis | 0 | 0.297 | синтаксис и pinned shellcheck |
| 259 --installation | 0 | 0.168 | HISTORICAL_BASE RC 0 |
| context.py | 0 | 2.7 | FROZEN 447 INTERSECTIONS 372 CELLS 165 STABS 13 |
| hygiene.sh | 0 | 7.900 | 5/5 классов |
| verify.py --partitions | 0 | 0.176 | model=165/2 repo=165/2 suite-258=246/4, STABS 13/90 |
| verify.py --counts | 0 | 0.160 | AST_CELLS 165 RUN_GREEN 165 AST_STABS 13 RUN_CAUGHT 13 |
| verify.py --door repo-1 (before) | 0 | 49.536 | AUTHOR_FAILURES []; 6 красных своей половины |
| verify.py --door repo-2 (before) | 0 | 53.955 | AUTHOR_FAILURES []; 2 красных своей половины |
| verify.py --door model-1 | 0 | 55.953 | AUTHOR_FAILURES []; ZHIVYH 0, regex-object-count пойман в части |
| verify.py --door model-2 | 0 | 51.649 | AUTHOR_FAILURES []; ZHIVYH 0 |
| fix6:repro / fix6:proof / fix6:history | 0 | 2.703 / 35.244 / — | атака rc0+тег до правки; честная запись зелёна, откат красен; история сохранена |

census-каталог context.json обновлён флагом --refresh-catalog (только поле catalog; frozen-теги, source@sha256 и пересечения не перегенерировались). verify.py --counts читает записи fix6:* по базовному имени. Живые числа секции «Каталог и измеренный исход» обновлены (153→165, 12→13, предложение о 102 дополнено состоянием fix6); исторические секции fix2–fix5 сохранены побайтно (проверка fix6:history). Сопутствующее наблюдение adversary (словарь фаз, К-09) клеткой не покрыто — вне блока, ловец architect/reviewer по вердикту.

Не доказано в fix6: зелёный production после правки implementer (предмет следующей пачки; ожидание — те же 8 клеток зелёные, стабы ZHIVYH 0), полный check_sdacha/pre_critic/check_provodka на финальном кандидате, живой GitHub/CI. Одноразовый измеритель .fix6.py в коммиты не входит.
