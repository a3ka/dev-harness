# СДАЧА 259 v2 — FAST-DONE

Текущая дельта — повтор исправления доказанного F1 по FAIL Adv259w (§246), OBJECT `c9c2d095b38e13f77d81d74631b7487485b1a441`: окружение runner меняется предшествующим шагом. Предмет и frozen 259/2 не меняются; production остаётся зоной implementer. Исторические результаты ниже относятся к прежним OBJECT; текущая сдача — «Повтор по Adv259w: окружение предыдущего шага».

Швы: bash scripts/done_contract.sh CARD REASON R и python3 scripts/lib_fast_track.py done --repo R --card CARD --reason REASON. Настоящие одноразовые Git-миры, реальный check_ci_gate, прежний внешний curl-transport 258. Ожидания rc/reason/refs/files/index и целевого annotated tag на H снимаются в память до субъекта. Старые клетки используют модель 258/259; F1/F2 — отдельную историческую reference-установку. Для F1/F2 маршрут --repo всегда вызывает неизменённый production-код на его production-манифесте, не reference; прежние lane-клетки сохраняют synthetic trust installation.
Окружение приёмки: `SDACHA_BUDZHET_SEK=2400 SDACHA_TIMEOUT_SEK=600`, существующий ENV-шов 193 И3/R-0102; станционные fallback 300/900 и сама дверь неизменны. Перед тяжёлой командой load1 < 24, иначе sleep 120, не более 20 замеров; каждый запуск получает новый системный TMPDIR и PYTHONDONTWRITEBYTECODE=1. Для B --catalog и синтаксиса обязателен `VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck`; без валидатора окружение может дать rc2 VALIDATOR_MISSING, это не предметная краснота и не зелёная проверка.


## Двери

- Model-1 · fixtures/workshop_project/fast_done_reviewer_259/verify.py --door model-1 · 0 · 0
- Model-2 · fixtures/workshop_project/fast_done_reviewer_259/verify.py --door model-2 · 0 · 0
- Model-3 · fixtures/workshop_project/fast_done_reviewer_259/verify.py --door model-3 · 0 · 0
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
- Qualification · bash fixtures/workshop_project/fast_done_reviewer_259/qualification_checks.sh · 0 · 0
- Qualification-delta · bash fixtures/workshop_project/fast_done_reviewer_259/qualification_checks.sh --delta · 0 · 0

До реализации Repo-части требуют только точное новое множество BEFORE_CELLS; после implementer обе строки и канон verify.shard_lines переводятся на --after-implementation. Старые красные 259 v1 не возвращаются: production /37 уже исполняет все его обязательства. Каталог/связи — cases.py, v2.py, carrier_v2.py, stabs.py; численность генерируется B --catalog. Сырые исходы, длительности и load_before/load_after сохраняет verify.py в evidence.json/evidence.txt. До каждого запуска recorder создаёт независимый TMPDIR/HOME, не наследует credentials/GIT_*.

## Источники и наблюдения

Read-only: Complior-back@184a9a413e15cf7305ae7eb88d0716de184972f0:tests/tools/run_backend_ci.py:103,449–450 — LANES и literal argv теста 271 в postgres; .github/workflows/ci.yml — динамический job if и `python3 tests/tools/run_backend_ci.py --lane postgres --out evidence/ci/postgres`. Путь registry/ci-steps.tsv на этом head отсутствует (git show rc128), harness gen_ci_steps/registry — другой механизм. Ни runner, ни его AST не исполняются каноном при доказательстве принадлежности.

Mob279: git log последнего изменения .harness/verdicts/review/contracts-279-impl-v2.md на origin/main: 065606f3334fc12a742da32a6bf0cd17cc72e544, author/committer orchestrator. Raw Git blob 4bb16059470ddc9b822caedb40c266d47a131814 совпадает с origin/wip/279/reviewer; последний коммит файла 5b28b804a04dff0ffd393e642d4d4ec623713674 имеет author reviewer/committer orchestrator. Значит (А) должен проверять авторство источника и побайтное равенство, а не переименовать author main. OBJECT=1ac7b33553a0263ac7e7e94d8d7b54d26dca4ff6 — потомок PR head69b2f5be с verdict-only дельтой: равенства O=H недостаточно.

## Исторические результаты v2 до Crit259v2

До/после: каталог 165/13 → 255/24 (клетки/стабы). Независимый `verify.py --counts` rc0: `AST_CELLS 255 RUN_GREEN 255 AST_STABS 24 RUN_CAUGHT 24`; используются полные именованные model-шарды и Counter без потери/дублирования, не сумма придуманных чисел.
Обе Model-части листа rc0: все 255 клеток зелены и 24 адресных стаба пойманы с честным соседом. Обе Repo-части rc0 recorder: subject rc1, ровно 14 новых красных; 165 прежних клеток зелены. Прежние отрицательные контроли новых ветвей уже отвергаются production, их не объявляем ложными новыми красными.
Полный исходный прогон до последней грамматической дельты: --model rc0 247/0; --stabs rc0 24/24; --repo . rc1 ровно 12 новых красных; verify.py --b4 rc0. Последняя дельта добавила проверки kind/title/out и честный card argv с node-флагами, предъявлена полным листом 255/24.
`context.py` rc0: FROZEN 449 INTERSECTIONS 387 CELLS 255 STABS 24. --catalog/--sintaksis/--installation, check_spec_ready, check_provodka --grammar, check_threat_model, check_precision_gate, check_ceilings, check_predposylki, check_trek_ekrana, --partitions, --partition-regression и census_regression — каждый rc0. Историческая зона миграции 258 сохранена без переноса после предметного отказа spec-ready; v2 не редактирует эти файлы.
`check_sdacha.sh . contracts/259-fast-done-reviewer-verdikt.md --run` rc0: лист зелёный, двери=17 карта=17/17 дельта=0, 799.133с. В этом листе пройдены все 246 клеток/90 стабов 258 полным объединением четырёх частей, hygiene и full-path guard.
Обязательный `pre_critic.sh contracts/259-fast-done-reviewer-verdikt.md` rc1: повторный лист упёрся в суммарный бюджет 900с (внешний итог 928.655с). Начальная load1=14.70; тяжёлые части начинались ниже 24. suite-258-3 вырос с 134.273 до 188.396с; все завершённые предметные части зелены. Бюджет не повышен, повтор до случайного зелёного не выполнен, pre_critic не объявляется пройденным. Отдельные требуемые двери перечислены выше; остаток бюджета передан Main.


Финальный стабильный `fast_track_258 --compat --repo .` rc0: COMPAT_FILES 125, все scoped-контроли прежних done/charter/frozen/zones пройдены. `fast_track_258 --repo .` rc1: CELLS 246 FAILURES 3, ровно прежние norms/route-five-steps/reviewer-real-test; recorder проверил полное зелёное дополнение и вернул rc0. Синтаксис 259 и context.py финального дерева также rc0. Повтор compat выполнен после устранения причины недостоверности — без записей во время tree-census.

## Дополнительные блокеры живой достижимости

Доведены Main немедленно отдельными сообщениями; ни один не исправлен скрыто:

1. Реальный blob mob279 имеет `фаза=реализация (...), вызов 2 УЗКИЙ (...); роль=reviewer; ...`, без отдельного `вызов=`. Frozen259 И3/record_fields требует четыре обязательных key=value поля. Три заданные замены И2/И4/И5 это не меняют. Нужен новый reviewer-вердикт либо адресное разрешение заменить И3; канон сохраняет честный отказ старой грамматики, не выдаёт его за достигнутый 279.
2. API check-runs на том же H содержит f0-gates=failure (154967644279), quality=success (154958151282). check_ci_gate.sh:298–300 отказывает любому failure до разбора requiredChecks. Снятие conclusion всего run в execution_witness не откроет done: позднее неизменный gate вернёт FAST_TRACK_CI. Позитив witness-other-red-job различает только обещанное новое свидетельство, при сохранённо зелёном независимом gate; это не утверждение о закрытии реального 279.

До решения этих противоречий обещание «все шесть старых PR достижимы» не доказано и freeze/платный суд не предъявляются. Нового источника доверия и обхода gate нет.

## Карта классов

- К-01 · чисто · вход: verify.py — свежие HOME/TMPDIR и последовательные двери, evidence rc/load; платный суд не вызывается · - · -
- К-02 · чисто · вход: §Существующее и адресная замена 258 И10б/259 И2/И4/И5, V-0634 остаётся owner-каналом · - · -
- К-03 · чисто · вход: full-path-unchanged и старые 165 клеток, независимый CI gate не ослабляется · - · -
- К-04 · чисто · вход: только контракт259 и его семья; context.py — исторический census · - · -
- К-05 · чисто · вход: --before-implementation проверяет точное красное множество, --after-implementation требует полный зелёный каталог · - · -
- К-06 · чисто · вход: Git/API неопределённость rc2, невалидные свидетельства rc1; авария не поимка · - · -
- К-07 · чисто · вход: обе публичные CLI и настоящие Git-миры; модель не устанавливается · - · -
- К-08 · чисто · вход: stabs.LINKS с адресной краснотой и честным соседом; новые связи только в коде · - · -
- К-09 · чисто · вход: lane/job/step/carrier негативы независимы, посторонняя предпосылка не маскирует дефект · - · -
- К-10 · чисто · вход: snapshot refs/files/index в памяти до субъекта и annotated tag только на H · - · -
- К-11 · чисто · вход: литеральный CASES до субъекта, не производный от его результата · - · -
- К-12 · чисто · вход: AST Python без import/exec, YAML safe_load, Git plumbing, config/done_forms, bash validate_std · - · -
- К-13 · чисто · вход: whitelist выхода, synthetic credentials отсутствуют, stderr транспорта не разрешает тег · - · -
- К-14 · чисто · вход: кавычки/динамический job с реальным успехом/verdict-only descendant и main carrier с иным committer · - · -
- К-15 · чисто · вход: непустой catalog, --partitions и --partition-regression без потерь/дубликатов · - · -
- К-16 · чисто · вход: Git author не удостоверяет личность; materialization/check_sud_model/reviewer остаются ловцами · - · -
- К-17 · н/п · вход: станционная дверь, не продуктовая операция/новый writer/isolationKey · - · -

## Ревизия по Crit259v2

Источник блоков — закоммиченный `wip/259/critic:verdicts/critic/contracts-259-v2.md`, OBJECT 8d193c420eb101e86c0e2376bd41c8f30cc68fae. В исходной delivery-базе этого файла нет; чужая зона verdicts не переносится и рабочий файл не выдаётся за HEAD-вердикт.

Каталог после правки по `revision_checks.py --counts`: CELLS 297, STABS 32, BEFORE_CELLS 30 (прежние 255/24/14). Добавлены 42 клетки обеих CLI и 8 стабов. До реализации 16 дополнительных production-красных: два lane-readonly, шесть reviewer2/reviewer12/second-source и восемь прямых continue-on-error (step/job, true/expression). Восемь отрицательных lane-мутаций и отрицательные формы веток относятся к model-части: production /37 уже отказывает им другой сохранённой ногой; новые дефекты production там не заявляются. Explicit boolean false на шаге/job — честные положительные соседи и production-красными не являются.

Б-1 — AST запрещает записи/удаления, именованные связывания и мутирующие вызовы на LANES на любой глубине; lane-late-override/reassign/mutate/nested-mutate/augmented/rebind-function/get-mutate/alias-declaration и readonly-сосед проходят через обе публичные CLI. Стабы отдельно отключают поиск записей и мутирующих вызовов; адресная дельта проверяет эти мутации на каждом отрицательном входе. Честный сосед читает get/keys и передаёт нерелевантный keyword `LANES=None`, не мутируя каталог и не связывая имя LANES. Строковые поля проверяются только у binding-узлов AST; ast.keyword не связывает имя. Использован канон ast.parse, не исполнение недоверенного runner; снятие/граница не закрывают требуемую связь с каталогом.

Б-2 — статический отбор исключает continue-on-error, кроме отсутствия/boolean false, независимо на шаге и job; подавленный failure с conclusion=success и динамическое выражение не принимаются. Адресные стабы отдельно пропускают step/job-политику, а explicit false остаётся зелёным.

Б-3 — опубликованные origin refs перечисляются Git plumbing, номер совпадает литерально, reviewer либо reviewer с десятичным суффиксом разрешены. Все публикации сверяются по конкретному ref/type/sha, затем проверяется носитель; неподходящий первый ref не скрывает подходящий второй. reviewer-x, чужой номер и иная роль отказаны. Стабы exact-only/any-suffix/any-number/first-only различимы на своих входах, связи остаются только в коде.

## Дельта

- К-02 · канон/инструмент · fixtures/workshop_project/fast_done_reviewer_259/revision_checks.py --block b3 · 0 · 0
- К-08 · клетка · fixtures/workshop_project/fast_done_reviewer_259/revision_checks.py --block b1 · 0 · 0
- К-09 · клетка · fixtures/workshop_project/fast_done_reviewer_259/revision_checks.py --block b2 · 0 · 0
- К-14 · клетка · fixtures/workshop_project/fast_done_reviewer_259/revision_checks.py --block b2 · 0 · 0

## Граница доказательства

Synthetic transport не доказывает live CI/полномочия. Net-diff не ловит изменение с полным откатом; ловец reviewer аудитом истории. Опубликованная ветка должна сохраняться; удаление означает отказ, не новый доверенный архив. Same-uid/PATH/Git/API compromise — прежняя TCB, не sandbox. Самоссылочный OBJECT=H внутри H не подделывается: post-merge честный пример имеет настоящий O=H, потому что blob живёт в другом коммите.

## Процессное наблюдение для main-журнала

Без номера А, журнал main в wip не редактируется: реальные положительные примеры нужно проверять против ВСЕХ сохранённых ног до закрепления цели. В этом задании исправление run witness оставляет независимый полный CI gate красным, а проверенное raw blob равенство не делает неконформную строку СУД конформной. Цена — предотвращённая ложная декларация достижимости шести PR; источник — живые Git/API факты и два неизменённых предиката. Класс конструкции задания; открыто до решения Main/владельца.

Первый --compat 258 недостоверен: автор изменил этот SDACHA.md во время общего tree-census verify_antiplacebo; 125 immutable файлов и предметные контроли прошли, но внешний tree-guard честно отказал. Причина — конкурентная запись документа автором, не продуктовый дефект. Повтор назначается только после завершения ВСЕХ правок; никакой census-exception/подавления нет.

Правка формы листа: префиксы машинных рядов вне секций «Двери», «Карта классов», «Дельта» сняты; прежние тексты, числа и машинные секции сохранены.

Наблюдение для main-журнала, без номера А и без расширения контракта: `context.py --refresh-catalog` сохраняет обновлённый JSON, затем детерминированно возвращает rc2 PINNED_CONTEXT_DRIFT — data.catalog ещё содержит Python tuples, а current уже нормализован JSON в lists (context.py:108–119). Refresh не объявляется зелёным; приёмка сохранённого снимка — отдельный `context.py` без флага. Исправление этого самостоятельного класса не включено в 259. Временный диагностический файл удалён.

## Результаты продолжения после стража

Перенесены десять незакоммиченных файлов предыдущего архитектора поверх 8d193c420. Исправлен только оставшийся ложный отказ Б-1: keyword LANES в вызове не является binding-узлом. `revision_checks.py --block b1` rc0: обе CLI отвергают каждую из восьми отрицательных форм, адресная мутация на каждой форме даёт NAMED_RED True; оба стаба пойманы, readonly-сосед с `LANES=None` имеет SUBJECT_RC 0.

`verify.py --b4 --before-implementation` rc0 / AUTHOR_FAILURES []: B --model rc0 (CELLS 297 FAILURES 0), B --stabs rc0 (ZHIVYH 0), B --repo . rc1 ровно на 30 BEFORE_CELLS. Catalog/sintaksis/installation/context/hygiene/spec/grammar/threat/precision/ceilings/partitions/partition-regression — каждый rc0, сырые выводы и нагрузки дописаны в evidence.json/evidence.txt. Сохранённый context.json проверен отдельным context.py: FROZEN 449 INTERSECTIONS 387 CELLS 297 STABS 32; известный rc2 refresh-catalog не исправлялся.

Первый новый check_sdacha --run rc1: таймаут 600 с строки 26 (suite-258-4), secs=1371.576. Перед этой дверью suite-258-3 завершилась с load1=28.44091796875; при возврате листа load1=31.083984375. Отдельного subject rc для suite-258-4 в этом запуске нет; предметная краснота не заявляется. После измеренного восстановления среды (uptime load1=10.67, следующий recorder load1=10.3232421875) выполнен один полный повтор с теми же командами/порогами, без отключения проверки: rc0, «СДАЧА: лист зелёный (двери=17 карта=17/17 дельта=4)», secs=917.023. Оба исхода сохранены. Процессное наблюдение для main-журнала, без номера А: ожидание load внутри двери расходует внешний 600-секундный таймаут; остаточный риск общей нагрузки ОТКРЫТ, пороги и дверь не менялись.

Независимый `verify.py --counts` rc0: `AST_CELLS 297 RUN_GREEN 297 AST_STABS 32 RUN_CAUGHT 32`; `revision_checks.py --counts` rc0: cells=297 stabs=32 before_red=30. Это результаты конструкции до реализации production, не обещание исправленной production. Pre_critic, live GitHub CI и достижимость шести старых PR в этом продолжении не проверялись.

## R-1180 — текущая конструкция после арбитража

Канон/инструмент + граница: неизвестный целый runner отказывается до AST. В модели больше нет catalog_unchanged и обещания чистоты произвольного Python. Alias/globals/conditional, весь прежний b1-набор и минимальный readonly — изменённые/неизвестные байты, rc1. Пять прежних положительных назначений обеих CLI сохранены на конечном синтетическом пин-наборе с реальным consumer, включая точный get/keys/LANES=None хвост; минимальные прежние фрагменты отдельно отказаны. Старые названия ignore-writes/ignore-mutations теперь портят полное сравнение, не мёртвый AST visitor. Н-39: связи только в v2.py/review_paths.py/stabs.py и qualification_checks.py.

Доверенная production-зона implementer — scripts/qualified_runners_259/ (manifest.json и полные source/dependency blobs), фиксируется commit I установки до чтения кандидата. Candidate H/main, локальный working file и QUALIFIED_RUNNER не меняют этот набор. Регистрация — только независимая квалификация reviewer/adversary всего потребителя/разрешаемых зависимостей. Первый КАНДИДАТ: Complior-back@184a9a413e15cf7305ae7eb88d0716de184972f0:tests/tools/run_backend_ci.py, blob 1bf4caad1270e003594e6f59c27feb283e390e28; снят git show в pins/complior-back-184a9a.py, не исполнен и не объявлен production-квалифицированным. Измерено: literal 271 среди нелитеральных соседей, sorted/set/enumerate и обработка rc в Run.lane/Run.sh.

Синтетические pins не production-доверие: trusted.installation строит отдельную .git установку реального production-кода с тестовым manifest до создания кандидата; ни новой CLI опции доверия, ни кандидатного env/config обхода нет. Модель использует тот же конечный fixture-набор до чтения H. Нечитаемый эталон реально отсутствует; неподтверждённая зависимость имеет несовпадающий committed blob. qualification_checks запускает только безопасный синтетический consumer и настоящий Node: recorder пишет argv, тест пишет факт и выходит 7, consumer обязан выйти 1. Исторический runner не выполняется.

И5/И4: directory — workflowPaths.verdicts, .review/ всегда в корне. Полное ASCII имя даты/номера, regular blob на обеих сторонах изменения; symlink/gitlink в промежуточном reviewer-коммите не скрываются последующим удалением. Identity-клетки берут OBJECT после заметки, хвостовые — до неё; кодовый хвост пишет Fixture, чтобы identity не маскировала отдельный отказ tail. .review/ не становится accept-носителем, не-reviewer заметка не создаёт вердикт. Одиночный invalid OBJECT отличает rc1 от rc2 мутанта без fullmatch.

Числа из revision_checks.py --counts: клетки 351, стабы 44, BEFORE_CELLS 46; это каталог ожиданий, не заранее объявленная зелень прогона. Адресные предъявления новых входов: qualification_checks.py --delta, 54 (обе CLI). Полные исходы текущих проверок — v2c-results.json; прежние evidence.json/evidence.txt остаются историческими. check_sdacha --run в этом задании НЕ запускается по указанию orchestrator (ENV-шов 193 И3); лист не объявляется пройденным.

Процессное наблюдение для main-журнала (без номера А, запись в main делает orchestrator): на первом delta-run any-tail на reviewer-кодовом хвосте дал другой rc1 identity вместо rc0 — две ноги маскировали мутацию. Н-39 применён к фикстуре: хвостовая кодовая правка теперь author Fixture, отдельная identity-клетка сохраняет reviewer. Цена — один адресный прогон; источник v2c-results.json; класс конструкции; закрыто адресным различением ветвей, без ослабления обязательства.

## Результаты текущей дельты R-1180

Сырые rc/stdout/stderr/длительности — v2c-results.json. Исторический Б-1 воспроизведён на a0bbe825d: conditional model=False, alias/globals model=True при runtime=[], readonly=True с исходной тройкой; rc0.

| Дверь | rc | Наблюдение |
| --- | --- | --- |
| check_ceilings | 0 | потолки в порядке |
| check_spec_ready | 0 | OK |
| check_provodka --grammar | 0 | без ошибки |
| check_threat_model | 0 | 4 защищающих / 6 остаточных буллетов |
| check_precision_gate | 0 | OK |
| B --model | 0 | CELLS 351 FAILURES 0 |
| B --stabs | 0 | 44 NAMED_RED/HONEST_NEIGHBOR/CONTROL True, ZHIVYH 0 |
| B --catalog | 0 | CELLS 351 STABS 44 |
| B --sintaksis | 0 | без ошибки |
| revision_checks --counts | 0 | 351 / 44 / 46 |
| B --repo . | 1 | CELLS 351 FAILURES 46; точное BEFORE_CELLS |
| qualification_checks | 0 | реальный Node, test exit7 → consumer rc1; argv и факт записаны; pinned blob равен |
| qualification_checks --delta | 0 | 54 своих предъявления, у всех NAMED_RED/HONEST_NEIGHBOR/CONTROL True |
| revision_checks --block b1 | 0 | все прежние отрицательные формы + alias/globals красны своими мутациями, readonly зелён |
| context --capture | 0 | FROZEN 449 INTERSECTIONS 387 CELLS 351 STABS 44 |

Независимый разбор уже полученных выводов (без повторного запуска субъектов) подтвердил: model просмотрел ровно все 351 клетки по одному разу, production — те же 351 и ровно 46 BEFORE_CELLS, stabs — ровно все 44 без дубля и с тремя True. Первый --delta rc1 сохранён: ошибочная привязка кодового хвоста маскировалась identity; после адресного исправления фикстуры второй rc0, не повтор до случайного зелёного.

NOT_RUN: check_sdacha --run (явный запрет задания), полный pre_critic/pre_judge/check_provodka done, живой GitHub/продуктовый CI и production runner, полная квалификация его зависимостей, выпуск harness-stable/достижимость старых PR. Б-2/Б-3 вошли в полный model/stabs без перепроектирования; отдельного нового поиска не было. Следующие двери и суд нового OBJECT проводит orchestrator.


## Правка формы листа 259 v2d

Машинные строки Qualification/Qualification-delta вызывают тонкую bash-обёртку qualification_checks.sh: exec python3 -B с прежними аргументами, выводом и rc. Другие машинные команды уже входят в алфавит check_sdacha. Контракт, каталог 351/44/46 и исторический v2c-results.json не меняются.

Наблюдение для main-журнала (без номера А): check_sdacha.sh в этой базе требует ровно три аргумента и --run; режима проверки формы без --run нет. Задание предполагало такой режим, что мешает дешёвой предварительной проверке. Ловец — фактический CLI scripts/check_sdacha.sh:48–51; изменение двери вне этой дельты.

Проверки v2d: форма всех машинных строк принята настоящим check_sdacha (остановка DEBUG непосредственно перед прогоном команд), rc0; вызов без --run даёт rc1 «использование», не результат формы. Shellcheck обёртки, B --catalog, B --sintaksis и revision_checks.py --counts — каждый rc0; числа 351/44/46 сохранены, контракт и v2c-results.json побайтно равны базе 0aac2ba0f.

Финальный неизменный check_sdacha --run с SDACHA_BUDZHET_SEK=7200 SDACHA_TIMEOUT_SEK=2400: rc0, сырой stdout `СДАЧА: лист зелёный (двери=19 карта=17/17 дельта=4)`, stderr пуст, 2306.373 с. Перед запуском после ожидания load1=20.874; порог <24 не менялся. Сырые stdout/stderr/rc/время проверок: tmp/259-v2d-checks.json в рабочей копии. Исторические evidence.json/evidence.txt после прогона сохранены побайтно; pre_critic не запускался.

## Повтор по Adv259v2

Основание: FAIL Adv259v2, F1 (изменяемый импорт runner) и F2 (первый успешный одноимённый job). Реализация исправления production остаётся зоной implementer. Остатки R-1…R-14 не расширяют эту пачку.

Существующее: `world.py`/транспорт 258 дают собственный Git-мир и API; `probe.evaluate_world` до субъекта фиксирует rc/reason, refs, файлы и H и проверяет annotated tag; `trusted.py` продолжает обслуживать прежние lane-клетки. Новые `f1f2.py`/`f1f2_reference.py` не меняют этот synthetic-канон: профиль и origin нового мира несут production canonicalRemote уже на B, исходник runner — реальный исторический pin. Установка имеет собственную .git, фиксируется до кандидата и несёт неизменённые production manifest/source. Данные API, а не дельта продукта, остаются единственным внешним дублёром.

Новые входы обеих CLI: `f1-clean`, `f1-comment`, `f1-shadow-argparse`, `f1-shadow-pathlib`, `f1-shadow-subprocess`, `f1-env-workflow`, `f1-env-job`, `f1-env-step`; `f2-dupjob`, `f2-dupjob-reversed`, `f2-dupjob-control`, `f2-single-success`, `f2-success-other-run`, `f2-success-other-head`, `f2-honest-other-run`. Import-предъявления дополнительно исполняют настоящий pin командой lane: rc0 и собственный маркер перехвата при direct card test rc1; это условие валидности входа, не оракул done. Честные card-тесты сохраняют реальный assert результата приложения.

`--model` для этих входов использует reference-поправки к закреплённому `8fac80f8de21592be635fdc92664d6e3f350309d`, считанному Git plumbing, в собственной установке; отсутствие снимка — rc2 `NOT_IMPLEMENTED: adv259 historical snapshot`, не зелень. Поправки и стабы не зависят от будущей версии lib на main. Это эталон предъявленного класса, не обещание анализа всех Python-зависимостей: production-политику замкнутости реализует implementer.

Привязки Н-39 исполняются в `f1f2.reference_source`, не задаются перечнем в контракте: граница `qualified_reference` (импорты из script directory и байты runner), lane-ветвь `required_test` (раздельные env workflow/job/step), группировка одноимённых job внутри `execution_witness` до join с check-run/шагом. Стабы дубликата возвращают семантику первого success; контроли отдельно портят доказательство skipped job, head и связь с run. Положительные клетки имеют адресный over-rejection стаб и сохраняющий отказ сосед. У каждого нового входа каждой CLI собственное имя стаба; все выполняются через настоящие CLI reference-установки, а не подмену ожидаемого rc. `--catalog` публикует эти связи, эталонный OBJECT и множество production-красных; `--sintaksis` автоматически охватывает новые Python-файлы.

Текущий последовательный recorder: `nice -n 10 python3 -B fixtures/workshop_project/fast_done_reviewer_259/verify.py --adv259`, `TMPDIR=$PWD/tmp/j`, `PYTHONDONTWRITEBYTECODE=1`, pinned `VALIDATE_STD_SHELLCHECK`; каждая из пяти дверей получает собственные HOME/TMPDIR, стартует при load1 < 24 и сохраняет сырой вывод в `evidence-v2-f1f2.txt`, не перезаписывая исторические evidence.json/evidence.txt. До исправления требует точное множество F1/F2-красных и зелёное дополнение; после исправления `--adv259 --after-implementation` требует все клетки зелёными. Буквальные критерии frozen v2 `BEFORE_CELLS` не переписаны задним числом.

Измеренный каталог нового состояния vs 351/44: **381 клетка / 74 стаба**, добавлено 30/30; у каждого нового входа обеих CLI есть свой стаб. Первый полный прогон дал `--model rc0` (381/0), `--repo . rc1` ровно на 16 клетках F1/F2, catalog/sintaksis rc0. Он выявил два живых стаба skipped-only контроля: независимый CI-gate маскировал снятую witness-охрану, потому что все check-runs были skipped. Вход исправлен без ослабления обязательства: единственный matching job по-прежнему skipped, добавлен success check другого имени; теперь причина refusal определяется нужной witness-ногой. Адресный повтор обеих CLI: `NAMED_RED True HONEST_NEIGHBOR True CONTROL True`, `ZHIVYH 0`, rc0; итоговый полный протокол — `evidence-v2-f1f2.txt`.

Итоговый повтор после исправления входа: recorder rc0, `ADV259_FAILURES []`; сырые rc пяти дверей — model=0, stabs=0 (`ZHIVYH 0`, все 74 NAMED_RED/HONEST_NEIGHBOR/CONTROL True), catalog=0, sintaksis=0, repo=1. Model: `CELLS 381 FAILURES 0`; production: `CELLS 381 FAILURES 16`. Все прежние 351 клетки зелёные; также зелёные 14 новых контролей/честных соседей. Красные production — обе CLI для `f1-shadow-{argparse,pathlib,subprocess}`, `f1-env-{workflow,job,step}`, `f2-dupjob`, `f2-dupjob-reversed`: субъект ошибочно выдаёт rc0/v1 и annotated tag вместо требуемого rc1 FAST_TRACK_TEST_CI без тега. Поэтому rc1 самой батареи здесь ожидаем и проверен точным множеством, не принят по одному ненулевому rc. Начальные load1 последовательных дверей: 6.4208984375, 6.37451171875, 9.86669921875, 9.86669921875, 9.86669921875; общий recorder — 1144.88 с. Production-исправление этой пачкой не заявляется.

## Повтор по Adv259w: окружение предыдущего шага

Существующее: `f1f2.configure` уже строит Git-мир production canonicalRemote на B и H, сохраняет байты настоящего runner и production-манифест установки; `probe.evaluate_world` фиксирует ожидания до публичной CLI и судит rc/reason/whitelist, отсутствие побочных файлов и annotated tag на H. `f1f2.reference_source` уже привязывает импортные/env-предикаты к lane-ветви `required_test`, а не подменяет результат done. Эти механизмы переиспользуются; `model.py`, `adapter.py`, публичные CLI, frozen-контракт и production не правятся.

Замкнутое правило: до целевого lane-шага учитываются только предыдущие `run` того же job; допускаются лишь разбираемые literal `echo`/`printf` без expansions/операторов и неиспользуемые append в `GITHUB_OUTPUT`/`GITHUB_STATE`, тогда как ссылки на `GITHUB_ENV`, `GITHUB_PATH`, `PYTHON*`, `LD_PRELOAD`, `sitecustomize`, `usercustomize`, `.pth`, PATH-вставки, импортное env из outputs/state/needs либо любое неразобранное тело исключают квалификацию; чужой job, последующий шаг и локальное env предыдущего шага окружение runner не наследуют.

Новые входы `previous_steps.CASES`, каждый через shell и lib:
- каналы файла окружения: `prior-env-echo`, `prior-env-tee`, `prior-env-printf`, `prior-env-heredoc`, `prior-env-python`, `prior-env-cat`;
- каналы пути/интерпретатора: `prior-github-path`, `prior-pythonhome`, `prior-pythonstartup`, `prior-pythonuserbase`, `prior-pythonsafepath`, `prior-python-other`, `prior-ldpreload`, `prior-path-env`;
- изменяемые import hooks: `prior-sitecustomize`, `prior-usercustomize`, `prior-pth`;
- связанное env и неизвестное выполнение: `prior-output-env`, `prior-state-env`, `prior-needs-output-env`, `prior-opaque-script`, `prior-opaque-eval`;
- честные соседи: `prior-clean-echo`, `prior-clean-printf`, `prior-output-unused`, `prior-state-unused`, `prior-other-job`, `prior-after-target`, `prior-step-local-env`, `prior-needs-output-unused`. Прежний `f1-comment` сохраняет отказ при изменённом комментарием runner.

Демаркация: committed YAML с одиночным каноническим lane-runner, прежними production bytes/manifest, изменённым regular card test и прежними Git/API-отношениями. `export PYTHON*` в отдельном предыдущем shell не объявляется доказанным переносом process env: это консервативный отказ квалификации тела, ссылающегося на запрещённый канал. Для всех `prior-env-*` предыдущий shell действительно исполняется с файлом `GITHUB_ENV`, назначения из файла применяются к окружению настоящего runner, наблюдаются runner rc0/маркер перехвата и card test rc1. API-транспорт синтетический; живой GitHub не заявляется. Другие каналы проверяют достаточность квалификации, а не утверждают фактическое исполнение каждого import hook.

Н-39: `f1f2.reference_source` вставляет `adv259_previous_environment` по единственному production-якорю `runner_path, lane = invocation`, до загрузки/квалификации runner. `previous_steps_reference.environment` рассматривает env workflow/job/целевого шага и префикс списка шагов до целевого по идентичности. Прежние PYTHONPATH/PYTHONHOME остаются только у прежнего предиката, чтобы его адресные стабы не маскировались дублирующей охраной. `previous_steps.CHANNELS` связывает каждый новый вход каждой CLI со своей исполняемой мутацией: пропуск канала/неразобранного тела, снятие проверки импортного env либо over-rejection честной ветви (literal echo/printf, unused OUTPUT/STATE, чужой job, поздний шаг, локальное env). Ни один стаб не возвращает поддельный rc, не пишет ожидаемый тег и не меняет оракул. Отрицательным входам сосед `f1-clean`, положительным — отказной `f1-comment`. Каталог проверяет равенство множеств CASES/BODIES/CHANNELS; синтаксис автоматически охватывает оба новых Python-файла.

База рабочего клона `7ab7f1d9f9f53e17f8e8ea290e5ba60af7436a86` с заданным obj3 patch: исходная production-батарея `CELLS 381 FAILURES 0`, rc0. Первое обращение без существующего `$PWD/tmp/j` вернуло именованный rc2; создание предписанного runtime-каталога устранило именно предпосылку среды. Воспроизведение `nice -n 10 python3 -B fixtures/workshop_project/fast_done_reviewer_259/verify.py --attack-prior` дало rc0, `previous_step_rc=0`, `runner_rc=0`, `card_test_rc=1`, публичную CLI rc0/v1 и `ATTACK_TAG 0 'tag\n'`. Это тот же укус К-16 Adv259w, а не новый отдельный класс; он предъявлен как `prior-env-echo` и соседние формы записи. Полный сырой протокол текущего повторения дописывается только в `evidence-v2-previous-steps.txt`; исторические evidence не перезаписываются.

Команда сдачи: `TMPDIR=$PWD/tmp/j PYTHONDONTWRITEBYTECODE=1 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck nice -n 10 python3 -B fixtures/workshop_project/fast_done_reviewer_259/verify.py --previous-steps`. Она последовательно выполняет B `--model`, `--stabs`, `--catalog`, `--sintaksis`, `--repo .`, перед каждой дверью требует load1 <24 и создаёт собственные HOME/TMPDIR; требует полные множества клеток и адресных мутаций без потерь/дублей, точную новую production-красноту и зелёное дополнение. После исправления implementer добавляет `--after-implementation`: production обязан стать целиком зелёным. Старое frozen BEFORE_CELLS не переопределяется.

Остатки: R-1…R-14 из Adv259w не перепроверяются и не расширяют предмет; живой GitHub, pyc/пакеты/Unicode, matrix/include, retries/pagination и отдельные production-мутанты вне класса предыдущего окружения — NOT_RUN, ловцы reviewer/adversary. Предыдущий К-14 не выдаётся за доказательство произвольных эквивалентных Python.

Измеренный итог: **381 → 441 клетка, 74 → 134 стаба**; добавлены 60 клеток и 60 адресных стабов. Последовательный recorder rc0, `ADV259_FAILURES []`, 1409.88 с. Сырые rc: B `--model` = 0 (`CELLS 441 FAILURES 0`); `--stabs` = 0 (все 134 `NAMED_RED True HONEST_NEIGHBOR True CONTROL True`, `ZHIVYH 0`); `--catalog` = 0 (`CELLS 441 STABS 134`); `--sintaksis` = 0; `--repo .` = 1 (`CELLS 441 FAILURES 44`). Production-краснота — ровно обе CLI для всех отказных `prior-*` из первых четырёх пунктов списка входов; у каждой субъект ошибочно возвращает rc0/v1 и создаёт тег (`RC,REASON,TAG_BEFORE_DENIAL`) вместо rc1 `FAST_TRACK_TEST_CI` без тега. Все прежние 381 клетка и новые честные соседи зелёные; К-14 `f1-comment` не ослаблен. Результат принят по точному полному множеству с Counter, не по одному ненулевому rc. Начальные load1 пяти дверей: 5.69287109375, 5.3193359375, 5.08251953125, 5.08251953125, 5.08251953125. Production-исправление не заявляется; дальнейшая приёмка implementer — та же команда с `--after-implementation`.

## Повтор F1 по решению арбитра 259: эффективный контекст

Существующее: `f1f2.configure`/`world.world` дают изолированный Git-мир, настоящий production runner, заведомо падающий карточный тест, synthetic API и независимый reviewer-носитель; `probe.evaluate_world` снимает literal rc/reason, refs, H и файлы до публичной двери и проверяет отсутствие записи при отказе либо annotated tag на H. Production OBJECT f5468250 уже содержит `qualified_previous_environment`/`literal_run` (шаги с `run`, shlex), `shadowed_import` (в том числе ленивые импорты runner), цикл `dependencies` в `qualified_reference` и ленивый `installation()`. Прежние `previous_steps.py`, F1/F2 из `f1f2.py` и все 441 ожидание не перекрашены; ни одна прежняя положительная клетка не принимает `uses` в префиксе (`revised_expectations` пусто). Контракт frozen 259/2 и production вне этой дельты; описание run-only выше — история предыдущего исправления, не правило допуска.

Обещание и наблюдение: каждый элемент `steps` до цели, эффективные shell/cwd/defaults/env каждого исполненного run, источник runner/dependency и порядок выбора I квалифицируются до lane-свидетельства; неизвестное даёт rc1 FAST_TRACK_TEST_CI без тега и без изменения refs. Честные inherited bash/sh и `.`, безопасный override, локальный PYTHONPATH builtin-шага, пустые defaults/env, разрешённые ключи таблицы, unused OUTPUT/STATE, динамический job-if, чужой job с matrix, поздний шаг и literal `&` остаются положительными. И7–И9 не меняются.

Оракул. `effective_context.RECORDS` — 98 сценариев `имя: (rc, reason, операция, правка входа)`; первые два поля — literal данные до любого субъекта и не вычисляются предикатом. Эталон `effective_context_reference.py` не импортирует production, каталог исходов или `previous_steps_reference`: замкнутые формы — JSON Schema Draft 2020-12, потеря информации YAML читается из events/nodes PyYAML до словарей, тело run судится полной regex-грамматикой исходной строки (не shlex). Каждый отказный сценарий отвергается РОВНО одной охраной таблицы `GUARDS`, поэтому снятие её (`WAIVE`) красит именно эту клетку и ничью другую; каждый положительный — собственной правдоподобной сверх-охраной из `OVER` (`reject-echo`, `reject-default-shell`, …). Reference ставится только в disposable-установку новых клеток на закреплённом OBJECT `f1f2.REFERENCE_OBJECT` (`effective_context.patch`); старые 441 клетка сохраняют историческую установку. В ней нейтрализованы исторические отказы, перекрывающие адресуемую охрану (run-only предикаты F1 и shlex-сканер шагов job, падающий на незакрытой кавычке префикса), иначе снятие охраны не отличалось бы от прежнего отказа. Операция без ветви эталона ловится `probe.py --catalog` (`CONTEXT259_CATALOG`, rc≠0), а не молчаливым стабом-no-op.

Физическая мера (Adv259x). Для custom shell в step/workflow-defaults/job-defaults и для `BASH_ENV` в env шага мир исполняет предыдущий шаг ровно так, как его описывает committed workflow, с command-files; `GITHUB_ENV` применяется к настоящему runner (rc0, `ADV259_IMPORT_HIJACK`), настоящий Node-тест даёт rc1; квалификатор обязан отказать FAST_TRACK_TEST_CI без тега. Десять честных builtin-соседей исполняются так же: rc0 предыдущего шага, пустой GITHUB_ENV, неизменные импортная среда и файлы `tests/tools`, у OUTPUT/STATE записана строка. Synthetic API не выдаётся за live GitHub.

R-4 наблюдается, а не читается из кода: sitecustomize-хук на PYTHONPATH субъекта логирует git-вызовы Python-процессов по адресуемому репозиторию (resolve HEAD установки / прочее чтение установки / кандидат). `ctx-order`: каждый процесс, читавший установку, первым вызовом резолвит I. `ctx-order-fixed`: хук продвигает HEAD установки при первом чтении кандидата; процесс резолвит HEAD установки ровно один раз и затем действительно читает базу после продвижения. Стабы убирают ранний `installation()` из `main` либо мемо `if not INSTALLATION:`; NAMED_RED требует `INSTALLATION_ORDER` при том же rc. Хук не меняет аргументы/возвраты. Сейчас `ctx-order` красен (ленивый `installation()`), `ctx-order-fixed` зелёный; same-uid TOCTOU это не закрывает.

R-5: `ctx-dependency-unknown`/`ctx-dependency-confirmed` — неподтверждённая и совпавшая зависимость манифеста на собственной I; `ctx-shadow-yaml` — кандидатский `tests/tools/yaml.py` против ленивого `import yaml` runner (на production уже зелёно). Полная квалификация реального PyYAML и consumer настоящего runner — NOT_RUN; эти клетки её не заменяют.

Интерфейс синтетического канона (для implementer). `scripts/qualified_runners_259/manifest.json` получает необязательный верхний ключ `actions`: `[{"uses": "actions/checkout@<40-hex lowercase>", "provenance": "..."}]`, читается ТОЛЬКО на коммите I через `installation_blob`; в реальном манифесте таблица пуста. Допустимый шаг-action: ключи `uses,name,id,with`; `with` ⊆ `ref` (ровно `${{ github.event.pull_request.head.sha || github.sha }}`), `fetch-depth` (0/1/'0'/'1'), `clean` (true/'true'), `persist-credentials` (false/'false'); `ref` обязателен, если workflow запускается не только событием `push` (default checkout `pull_request` — merge-коммит, не H). Синтетический SHA `effective_context.SHA` существует ТОЛЬКО в изолированных установках `ctx-checkout-*`; это проверка membership/параметров, а не квалификация настоящего checkout и не запись production. Пустой набор: `@v4`, любой SHA, setup-node/setup-python и местные actions отказаны. `runs-on` целевого job — ровно `ubuntu-latest` (литерал из квалифицированной среды репозитория); выражение и `self-hosted` отказаны, расширение таблицы — решение implementer с квалификацией.

Н-39, адреса для implementer (связи исполняются кодом `RECORDS`/`LINKS`/`operation`, не контрактом):

| Операция батареи | Производственная точка и требуемая операция |
| --- | --- |
| prefix-shape / prefix-keys / prefix-name / prefix-id / prefix-env / prefix-if / prefix-continue / prefix-timeout / prefix-shell / prefix-cwd | `qualified_previous_environment` (вызов в `required_test` до `lane_invocation`): ВСЕ элементы `steps` до позиции цели, закрытый mapping run-шага и таблица допусков арбитра; env — пусто либо один PYTHONPATH literal |
| default-shell-workflow / default-shell-job / default-cwd / defaults-type / defaults-keys | та же ветвь: эффективные значения отдельно у каждого run префикса и цели; безопасный override цели не скрывает опасный default префикса |
| env-workflow / env-job / env-target | `qualified_environment`: единая охрана workflow/job/целевого env |
| workflow-keys / job-keys / job-strategy / job-runs-on / target-keys / needs / position / ids | lane-ветвь `required_test`: закрытые множества уровней, отказ matrix своего job, `runs-on` только из таблицы квалифицированной среды, literal needs, позиция цели по индексу, уникальные id |
| yaml-duplicate / yaml-graph / yaml-tag | исходные байты committed workflow до `yaml.safe_load(...)` (строка 1146): стандартный YAML reader/events, не last-wins |
| run-source | замена `literal_run`: полное членство ИСХОДНОГО тела в §1.3 до потери quoting/comments/escape |
| action-membership / action-keys / action-parameters | новая action-ветвь той же функции + чтение `manifest.actions` на I; затем closed `with` и обязательный `ref` вне push-only |
| installation-order / installation-fixed | `main`/вход классификации и done: `installation()` вызывается ДО первого candidate `git_out`; мемо `INSTALLATION` сохраняется |
| dependency-source / import-source | существующие цикл `dependencies` в `qualified_reference` и `shadowed_import` (уже зелёные, адреса сохранить) |
| reject-* / include-* | честные соседи: сверх-охрана той же ветви; production-кода не требуют |

Измеренное: каталог 441 → 637 клеток, 134 → 330 стабов (+98 сценариев × 2 двери); отказных 73 (из них 63 красных на production и 10 уже зелёных), принимающих 25 (23 честных соседа и два порядка I). Production f5468250 даёт красными 64 сценария = 128 клеток (`effective_context.PRODUCTION_RED`: 63 отказа, которые production принимает как rc0/v1 с тегом, и `ctx-order` по порядку); остальные 34 сценария зелёны, включая все честные соседи и `ctx-order-fixed`. В красном отказе production тег создаётся вместо отказа (`RC,REASON,TAG_BEFORE_DENIAL`).

Измеренный итог: последовательный recorder `verify.py --context` rc0, `ADV259_FAILURES []`, 2649,84 с, load1 3–10. Сырые rc: B `--model` = 0 (`CELLS 637 FAILURES 0`); `--stabs` = 0 (все 330 `NAMED_RED True HONEST_NEIGHBOR True CONTROL True`, `ZHIVYH 0`); `--catalog` = 0 (`CELLS 637 STABS 330`); `--sintaksis` = 0; `--repo .` = 1 (`CELLS 637 FAILURES 128`: красны ровно 128 клеток `PRODUCTION_RED`, все `ctx-*`; 441 прежняя и 68 новых клеток зелёные). Независимый пересчёт evidence: 128 красных строк, ни одной вне `/ctx-`; 330 строк `NAMED_RED True …`, из них 196 `context259-`. Части двери Model 1/3, 2/3, 3/3 — 264,2 с, 259,2 с, 257,6 с (rc0, `ZHIVYH 0`); `verify.py --counts` rc0 (`AST_CELLS 637 RUN_GREEN 637 AST_STABS 330 RUN_CAUGHT 330`), `--partitions` и `--partition-regression` rc0; Census `context.py` (закреплённый каталог обновлён его собственным `--refresh-catalog`, прежний дрейф 351/44 против 441/134 снят) rc0 `CELLS 637 STABS 330`; Census-regression, Hygiene, Installation rc0. Сырые выводы — `evidence-v2-effective-context.txt` и дописанные строки model-1…3 в `evidence.json/txt`.

Команды. Полная последовательная сдача: `python3 -B fixtures/workshop_project/fast_done_reviewer_259/verify.py --context` (после реализации implementer — с `--after-implementation`): B `--model`, `--stabs`, `--catalog`, `--sintaksis`, `--repo .` строго по одной при load1 <24, сырые stdout/stderr и RAW_RC дописываются в `evidence-v2-effective-context.txt`; до реализации требует точного production-красного множества выше, после — всех клеток зелёными. Дверь Model разбита на три части (`--door model-1/2/3`): каталог вырос в 1,4 раза, измеренная часть 3/3 (212 клеток, 107 стабов) заняла 253 с и 274 с при таймауте двери 600 с и load1 ≈ 7–10.

Остатки: R-1/R-2/R-6…R-14 неизменённых review/API/target-lane охран — очередь адресных клеток (NOT_RUN в этой пачке, чтобы не раздувать F1); новая prefix-часть R-3, R-4/R-5 и неизвестные shell/env/actions/imports сюда НЕ списаны. Live GitHub/CI, реальная квалификация checkout, полная квалификация PyYAML и новый полный поиск NOT_RUN; ловцы reviewer/adversary/CI. Frozen-текст не изменён.

## Адресное исправление Rev259a — Б-1/Б-2 (§246)

Существующее: `probe.evaluate`/`run_stabs`, исторические установки `f1f2.installation`, Git-миры `world.world`, снимки файлов/refs и независимые literal-ожидания переиспользуются. Production и frozen-контракт не менялись.

Б-1: `cli_environment.COMMANDS` перечисляет семь ветвей `main`: scope, classify, card-path, subject-admit, spawn-admit, admit, done. На каждой двери добавлены отсутствие Git и тот же argv с доступным Git. Прямая дверь запускает абсолютный Python при пустом PATH-каталоге; shell использует PATH из симлинков на системные программы, кроме всех `git*`. Для scope вызывается настоящий `check_fast_track_scope.sh`; остальные shell-клетки — прозрачный bash exec публичной library CLI, НЕ доказательство достижимости через make_task/spawn_agent/zamok/done_contract до их собственных предварительных гардов.

Ожидания до субъекта: строго rc2, пустой stdout и ровно `NOT_DETERMINED: input\n` на stderr; это одновременно замкнутый whitelist и запрет трассировки/приватных путей. Git-сосед проверяет прежний точный результат каждой команды, включая FAST, путь карточки, SHA допуска и v1. На отказе файлы/refs неизменны, у успешного done — ровно один аннотированный тег на H. `cli259-*` возвращает pinned production-порядок раннего `installation()` вне общего try; мутация красит свой no-git вход, сохраняя Git-соседа. Н-39 исполняется в `LINKS`/`installation`, не в контракте.

Б-2: единственный адрес свойства — `qualified_environment`. Удалено упоминание второго адреса из reference-маскировки и таблицы выше. `reviewer_regression.py --env` строит две установки исторического OBJECT: структурно снимает доказанный subset-дубль, затем в единственной охране оставляет только env цели. Честная установка проверяется прежде мутанта; env workflow/job должны покраснеть своими rc/тегом, пустой env обеих дверей остаться зелёным.

Приёмка: `python3 -B fixtures/workshop_project/fast_done_reviewer_259/reviewer_regression.py --cli --env --full`. Команда последовательно фиксирует сырой вывод в `evidence-v2-reviewer-regression.txt`, полные rc и красное множество — в `reviewer-regression-results.json`; полный `--stabs` исполняется один раз. После production-исправления к полной сдаче добавляется `--after-implementation`. Для старого OBJECT ожидается ровно `cli_environment.PRODUCTION_RED`, не произвольный ненулевой rc. `check_context.sh` — оболочка прежнего `context.py`, не новый оракул.

Остатки прежнего раздела сохраняются: live GitHub/CI, квалификация зависимостей runner и новый полный поиск не заявляются. Процессное наблюдение для main-журнала (без номера в wip): `context.py --refresh-catalog` сохраняет JSON, но его немедленная сверка сравнивает tuples каталога с JSON lists и даёт rc2 PINNED_CONTEXT_DRIFT; отдельная диагностика нормализованных структур не нашла расхождений. Исторический census/source снимок не переснимался; окончательная проверка — отдельный запуск `check_context.sh`.

Итог полного последовательного прогона на c795773a7: **CELLS 665 / STABS 344** (прежние 637/330 + 28 клеток и 14 стабов). `--model` rc0, 665/0; полный `--stabs` rc0, все 344 NAMED_RED/HONEST_NEIGHBOR/CONTROL True, ZHIVYH 0; `--catalog` rc0, 665/344; `--sintaksis` rc0; `--repo .` rc1, 665/14 — ровно обе двери `cli-nogit-{scope,classify,card-path,subject-admit,spawn-admit,admit,done}`, остальные 651, включая все прежние 637, зелёные; `check_context.sh` rc0, FROZEN 449 INTERSECTIONS 387 CELLS 665 STABS 344. Команда recorder целиком rc0, 2972,65 с.

Адресные `--cli`/`--env` оба rc0: reference и исторический main-v1 дают по 28 зелёных CLI-клеток; исторический production — ровно 14 no-git отказов проверки (сырой rc1/Traceback против ожидаемого rc2). Все 14 новых стабов пойманы с честными соседями. Без env-дубля честный контроль — 14/14 зелёных; ослабление единственной `qualified_environment` красит ровно 12 workflow/job клеток (rc0/v1 и тег вместо rc1 FAST_TRACK_TEST_CI), два пустых env-соседа зелёные. Production не изменён; единственные оставшиеся в дереве упоминания удаляемого имени находятся в production и принадлежат параллельной правке implementer.

