# Контракт 244 — Ш-М1: модель не запирает старт

ПРОДУКТ: станция
КЛАСС ЗАДАЧИ: кодовый — контракт и красная батарея; architect не меняет production.
КЛАСС РИСКА: рисковый — безопасность: меняется основание допуска сессии и снимается прежняя блокирующая сверка; деньги не основание этого номера: назначения, тарифы, квоты и fallback не меняются.
АРХИТЕКТУРА: не применимо — запуск станционного инструмента, продуктовой операции модели 188 нет.
СДАЧА: fixtures/workshop_project/shm1_start_244/SDACHA.md
КОНТЕКСТ: fixtures/workshop_project/shm1_start_244/source.json — immutable base/commit/blob/sha256 соседей, census читателей трассы, каталог входов и привязки обманок.

## Предмет и граница

План Fable SH-M, только Ш-М1: PLAN-DELTA.md §«Новые шаги: смена моделей», строки 171–180, MODEL-SWITCH.md §1–§4.3 (архив консультанта /home/harness/consultant/archive-local-1117/fable-audit-out2-1121/). Очерёдность передана консультантом m4215: после done 243. Измеренная боль первоисточника: 20.11 20:35–21:48 моб без сессии после отказа трассы и трёх ранних выходов; модель и каталог моделей рассогласуются при независимых перезапусках. Это исходные свидетельства, не повторный замер автора.

Ровно четыре изменения: connect обновляет устаревшую трассу с записью; сверщик сообщает модель/дрейф каталога информационно и сравнивает политику с установкой сессии, вызывается launcher-ом; роль больше не требует rc0 против живой станции, указатель и его сторож/стартовые инструкции снимаются; циклы ожидают маркер после раннего отказа rc1, не расходуя crash/early-счёт.

ВНЕ: Ш-М2 (models-live.yml, set_model.sh, единый разбор реестра), Ш-М3 (прочие тексты ролей/«механика — не блок»), Ш-М4 (orch-peak и fallback). Второй PR Ш-М1 п.1 — отказ от сева trace.tsv и env-default make_task — НЕ здесь: прежний профильный default сохранён. Исторические frozen-тексты не правятся.

## Существующее

- scripts/connect_project.sh:101–102,250–272: модель из конфига установки, путь реестра только project_paths_resolve, отказ устаревшей трассы перед exec. Переиспользуются настоящий resolver, Git worktree и extract-pin 066; новый парсер путей не нужен.
- scripts/make_task.sh:669–690 читает профильный trace.tsv, проверяет наличие роли/allowed, но не равенство id реестру. scripts/models_actual.sh и .omp/extensions/session-trace.ts пишут фактический runtime/model-trace.tsv; workshop:240–297 готовит HARNESS_MODEL_TRACE/SEED, контракт 209 добавляет bootstrap остальных ролей. Это НЕ проектный trace.tsv. Они не понижаются и не переводятся на иной default в 244.
- Прямые production-читатели/писатели: connect_project, make_task, workshop, session-trace.ts; roles/orchestrator.md передаёт runtime-путь, .omp/agents/orchestrator.md — порождение. Полный поиск всех трёх токенов вне verdicts на закреплённой базе — source.json.trace_consumers: в нём также snapshots, stabs, исторические контракты/журналы и фикстуры 095/103/125/136/169/173/198/209/222/226/235. Их наличие не означает живой блокирующий читатель; исторические модели не выдаются за production и массово не переписываются.
- scripts/check_project_session.sh:174–330: готовая проверка изоляции дом/сев/agent.db/ne-sessii, политика/роли/правила/расширения и argv. Меняются источник ожидания и тяжесть двух сравнений; изоляция не снимается. --main-* сохраняет формат фактов, но launcher строит их из собственной установки/источника сева, не добывает PID станции.
- workshop:950–1056 генерирует prompt/роли и массивы политики; :1373–1375 передаёт exec. Вызов сверщика вставляется в этот настоящий путь, не только в --probe. fixtures/workshop_project/_mir_105.sh уже даёт реальный launcher со стаб-omp; переиспользован в батарее.
- ops/server/user/orch-loop:294–336: отдельная жёсткая дверь scope receipt, очистка потомков и счётчики; ORCH_RESTART_MARKER — канон 234. Меняется только классификация раннего rc1 ПОСЛЕ подтверждённого scope. Ошибка scope до запуска остаётся hard. install.sh доставляет tracked loop; отдельного daemon/service не вводится.
- Внешние /root/session-pointer.sh, /root/reseed-nudge.sh и /home/harness/consultant/{back,mob}-autostart.md принадлежат обвязке консультанта, не Git-дереву. ADR docs/owner/adr/2026-11-17-peresev-rolej-proektov.md уже описывает reseed. Этот контракт требует их вывода из стартового маршрута, не объявляет отсутствующие в дереве файлы исправленными.
- Поиск contracts/, registry/plan.tsv, scripts/, fixtures/ и wip: готовой реализации Ш-М1 нет; источник 136/125 решает прежнюю, противоположную тяжесть, потому переиспользуется механизм, не отказ. Открытые PR на момент проектирования: #1698 затравка 245, #1692 WT-071/058, #1588 140, #1583 118, #1582 122/233, #1557 233, #1528 168 — не конкурирующая реализация SH-M.

Обещание — смена модели не закрывает старт, а реальное нарушение изоляции/политики закрывает. Наблюдение — rc, именованные строки, argv стаб-лаунчера/omp, эффект trace и живость/повтор цикла после маркера. Статика доказывает только удаление нормы роли; не подменяет поведение запуска. Происхождение ожидания предъявляется отдельным входом: живая станция изменена, установка сессии прежняя.

## Frontier

Выбран перенос сверки в launcher и информационная тяжесть модели/байтов каталога: снимает измеренные простои без whitelist моделей и без разрешения ссылок на чужой state. Сохранить ворота и добавлять «объяснённые» классы указателю — отвергнуто: PID/реестр остаются четырьмя копиями истины. Удалить весь сверщик — отвергнуто: теряются ne-sessii, политика и изоляция. Файл живых назначений решает другую боль и остаётся Ш-М2.

## Совместимость и замена frozen-обязательств

Замены утверждены словом R-0749; строка РАЗРЕШИЛ — при freeze. Источник: слово владельца R-0749, V-0308, через консультанта 2026-12-07 ~20:55 UTC:

«да — для 244 (Ш-М1) утверждаю замены frozen-обязательств 136/2, 125/1, 085/3, 074/1 по таблице контракта: устаревшая трасса обновляется с записью; модель и байты models-db — информационно, сверка политики в launcher; ранний rc1 после receipt ждёт маркер без счёта нештатных; переснятие только tracked loop-пинов в том же PR; прочее не ослаблять; make_task/env-default и Ш-М2…М4 вне номера».

Маршрут — ADR docs/owner/adr/2026-11-21-plan-fable.md §2–3, прецедент contracts/242 §«Замена frozen-обязательств»; перечень переносится в PR. Полные commit/blob/sha256 — source.json.frozen.

| Прежнее обязательство | frozen-источник:строки | Замена | Подписывает |
| --- | --- | --- | --- |
| Подмена/несовпадение trace отвергается, повтор не переписывает trace | frozen/contracts/136/2:49–50,95,100; frozen/contracts/125/1:48 | И1: запись изменения и замена только trace, прежняя неизменность остальных объявлений | владелец |
| model и любые байты models-db дают РАСХОЖДЕНИЕ, stdout только расхождения; сравнение с основной живой сессией | frozen/contracts/125/1:42–44,119–123 | И2–И3: ИНФО двух сравнений, политика установки и launcher-потребитель; сев на момент старта и изоляция прежние | владелец |
| Каждый ранний rc≠0 попадает в общий счёт нештатных завершений | frozen/contracts/085/3:170–179,351–353 (И3 и сценарии л3/л4) | И4: ранний rc1 после receipt ожидает маркер без инкремента; прочие crash/early и scope hard прежние | владелец |
| Пины/снимки loop побайтно совпадают | frozen/contracts/085/3:164–169,204–207; frozen/contracts/074/1 пины ops | Переснятие только tracked loop в том же PR, остальные байты/предикаты не ослабляются | владелец |
| Все ветви шаринга продолжают rc0; R1/W8 — предупреждение, C2 — без базы, R0 — замещение пустого файла ссылкой | frozen/contracts/058/1:68–75,98–114 (И-1 R1/W8, C2 и Граница-5) | Только живой workshop до exec omp: fail-closed И2/И3 244 вместо безусловного допуска; W8/непустая копия agent.db блокирует, отсутствие обязательного сева даёт НЕЧЕМ-ПРОВЕРИТЬ; замещение пустого файла не разрешает обход отказа сверки | владелец, R-0827/V-0388 |

Не заменяются 136 И1–И4/И7–И8, 125 И2/И4–И6, 093 границы uid/scope/credentials и 997 receipt/singleton. Полный census пересечений ниже. Не меняются registry моделей, модели судей, HARNESS_MODEL_TRACE, запреты записи state/секретов и политика подтверждений.

Миграция старой приёмки одним носителем implementer: sessii_125 _gruppa_a.sh — факты установки, INFO вместо model/байтов models-db (включая составную причину), все негативы ссылок/не-sessii сохраняются; _gruppa_b.sh — факты HARNESS_TOOLS_ROOT при сверке. sessii_136 red/source/model/stabs — c6–c9 и e1 становятся обновлением с журналом, c10 остаётся честным повтором, s39–s41 заменяются адресными обманками без журнала/без перезаписи; непрофильный registry остаётся отрицательным соседом e1. Самодостаточные исторические модели 125/136 обновляются только для изменённых обязательств. Статические пины 074/085 требуют точечного пересъёма loop, не отключения контроля. Чужие причины и клетки за пределами этих обязательств не удаляются.

### v2 (В-1, R-0827)

Слово владельца 2026-12-09: «да В-1: подтверждаю замену 058/1 Границы-5 для настоящего launcher-а на fail-closed 244 И2/И3 (включая отсутствие обязательного сева и непустую копию agent.db), сохранив информационность модели/байтов обычного models.db; оформить адресной штатной правкой нормы, сверщик молча не смягчать.»

Замена адресована только допуску живой проектной ветви workshop → scripts/check_project_session.sh → exec omp. Сверщик rc1/rc2 означает отказ launcher-а rc1 без запуска сессии, не W8+rc0. Шаг подготовки R0 при существующем DEVDB может создать штатную ссылку ДО сверки; отказ сверки не служит разрешением повторно заменить пустой agent.db ссылкой или продолжить запуск.

Не заменяются 058 Граница-6 и И-6 (dev-режим без проекта), probe/пилот вне живого launcher-а, И-2 изоляция, И-3 идемпотентность и цель, И-4 транзитивность и И-5 экспорты/лок/промпт; запрет затирания непустой базы сохраняется. Меняется допуск, не миграция данных владельца.

Информационность id модели и БАЙТОВ обычного models.db сохранена: при наличии обязательных фактов и отсутствии иных нарушений — только ИНФО, rc0. Отсутствие models.db не является различием байтов: отсутствующий обязательный файл источника сева — И2 rc2 НЕЧЕМ-ПРОВЕРИТЬ osnovnaya-bez-models-db, отсутствующая проектная копия при наличии источника — И3 rc1 РАСХОЖДЕНИЕ models-db. Поэтому fresh и W8 без models.db не допускаются; информационность не отменяет обязательный сев.

Дано конформный запуск или нарушение изоляции/сева; когда `bash fixtures/workshop_project/shm1_start_244/red_shm1_start_244.sh --repo .`; тогда rc0 при соблюдении И2/И3, включая отказ launcher-а до exec при нарушении и зелёный dev-сосед. Дано адресные обманки допуска/замещения/предупреждения; когда та же команда с `--stabs` вместо `--repo .`; тогда rc0 ZHIVYH 0. Привязка входов к обманкам — кодовый каталог батареи, не frozen-перечень контракта.

## Инварианты

И1. Трасса остаётся по эффективному workflowPaths.registry из единого resolver. Отсутствующая/пустая — сеется; существующая, отличная от вычисленной строки orchestrator<TAB>назначение<TAB>allowed, — событие «ИНФО trace-model: …» в stderr (журнал запуска) и полная перезапись одной канонической строкой до exec. Само расхождение больше не причина отказа; trassa-rashozhdenie удаляется из production. Равная трасса не печатает событие изменения. Нет конфига/jq — прежний trassa-net-konfiga; невозможность записи — именованный trace-write, не успешный старт с ложным файлом. Остальные объявления/пин/argv/секретные проверки прежние.

И2. CLI сверщика сохраняет четыре --main/--project файла фактов. HARNESS_TOOLS_ROOT из project-env — установка сессии. politica/agenty/pravila/rasshireniya сверяются именно с ней, не с живым cwd/ролью станции; канон prompt/правил — штатный gen-harness, не второй парсер markdown. Различие id model и только содержимого обычного models.db печатаются самостоятельными строками «ИНФО model»/«ИНФО models-db» в порядке прежнего POLYA и не влияют на rc. Конфигурационные и state-поля сверяются с источником сева запуска, а не с изменяемым процессом станции. Нет необходимых фактов/установки — rc2 НЕЧЕМ-ПРОВЕРИТЬ, не допуск.

И3. Ссылки/hardlinks models.db на станционный state, отсутствие файла, дом/профиль, config-yml, skill-descriptions-db, agent-db, ne-sessii, инструменты и подтверждения сохраняют прежнюю блокирующую семантику. Прочие действительные нарушения — РАСХОЖДЕНИЕ <поле>, rc1; одни INFO — rc0. workshop вызывает сверщик на фактах именно подготавливаемого argv/env до exec omp; rc1/2 не исполняют omp. Удаляется требование check_project_session в роли ведущего; успешный старт является достаточным фактом прохождения сверки, без чтения PID-указателя.

И4. После подтверждённого scope ранний rc1 (life<MIN_LIFE) — отказ старта: исходная причина остаётся в журнале, цикл сообщает ожидание и не запускает сессию вновь без маркера; crash/early-счётчики не увеличиваются. Маркер причинно разрешает следующий запуск, в том числе с другой моделью. rc0 без маркера — штатный выход; rc≠0,1 и прежние ранние маркеры остаются прежней защитой от петли. Receipt, MemoryMax, singleton, стоп-файл и зачистка потомков не обходятся. Проектные loop получают тот же переход в обвязке консультанта.

И5. Внешний указатель сверки и обслуживающий его сторож больше не запускаются и не являются предусловием первого спавна; строки back/mob-autostart снимаются. Доставка tracked loop через install.sh и внешние проектные циклы — обязательная часть done, исполнитель консультант через orchestrator. Проверка внешнего состояния оформляется отдельным фактическим свидетельством в SDACHA, не зеленью лаборатории.

## Шов и демаркация

Конформные факты — формат 125: argv по строке, env KEY=VALUE, абсолютные HOME/PWD/HARNESS_TOOLS_ROOT, корректная установка и отдельный проект. Модель — строковое id без перевода строки; сравнение литеральное, не regex из untrusted значения. Трасса — одна или несколько TSV-строк с устаревшим значением; это данные, не код. Структурные поля argv из существующего CLI, свободный чужой синтаксис не придумывается. Контрпример валиден при расхождении на таком входе и инвариантности к значениям id/пути/проекту. Не считается контрпримером требование отказа на разрешённый id.

В батарее installation извлекается git archive закреплённого base, миры имеют собственный .git; сеть не используется. Ожидания rc/полей/эффекта снимаются в память до субъекта. Модель патчит только disposable installation; production не трогается. Н-39: source.json.links — единственная привязка стабов к наблюдаемым ветвям; каждый стаб красен своим входом и сохраняет честного соседа. Runtime/снимок/timeout/неуникальный якорь — rc2 NOT_IMPLEMENTED, не предметная краснота и не смерть стаба. Постоянная сверка контекста не зависит от будущих frozen-refs установки.

## Приёмочный критерий

B = bash fixtures/workshop_project/shm1_start_244/red_shm1_start_244.sh; TMPDIR=<копия>/tmp/j. Ниже сценарии/rc, не утверждение ещё не выполненного production.

- `bash fixtures/workshop_project/shm1_start_244/red_shm1_start_244.sh --repo . --case trace-other` → красная: RED

Дано прежнее production; когда B --repo .; тогда rc1 с адресным RED К-1 устаревшей трассы, К-5 model/cache/установки, К-4 ожидания отказа и отсутствия launcher-preflight/старой роли, без NOT_IMPLEMENTED. Дано честный контроль; когда B --model; тогда rc0 KRASNYH 0: запуск с чужой трассой, перепись и журнал, INFO модели/каталога, независимость от станции, hard-соседи изоляции, отказ до omp и переход цикла по маркеру. Дано обманки; когда B --stabs; тогда rc0 ZHIVYH 0, каждый NAMED_RED/HONEST_NEIGHBOR истинен. Дано более поздняя собственная версия и чужой frozen-тег installation при неизменном мире; когда B --model; тогда тот же результат. Дано реализованный носитель; когда B --repo .; тогда rc0 KRASNYH 0.

Форма: B --catalog и B --sintaksis → rc0; каталог непуст и уникален, Python compile, bash -n и pinned validate_std bash. python3 -B fixtures/workshop_project/shm1_start_244/context.py → rc0: immutable blob/sha и канон пересечений. bash scripts/check_ceilings.sh .; bash scripts/check_spec_ready.sh . contracts/244-shm1-model-ne-zapiraet-start.md; bash scripts/check_provodka.sh --grammar . contracts/244-shm1-model-ne-zapiraet-start.md; bash scripts/check_provodka.sh . contracts/244-shm1-model-ne-zapiraet-start.md; bash scripts/check_sdacha.sh . contracts/244-shm1-model-ne-zapiraet-start.md --run → каждый rc0 на черновике. На done повторяются ПРОВОДКА и source-gate проекта при наличии harness.project.json. pre_critic запускает orchestrator.

После реализации: scoped 125/136, ops 074/085/093/997 — rc0 с точечной миграцией заменённых обещаний, без ослабления остатка. Orchestrator подключает CI check:shm1-start-244-family-selftest (B --repo ., --stabs, --catalog, --sintaksis и context.py, все rc0), замер и gen_ci_steps --write/--check. Нельзя подключать красное прежнее production до реализации.
Порождение роли мигрирует тем же носителем: `npm run gen:harness` обновляет .omp/agents/orchestrator.md из roles/orchestrator.md, штатный check:gen остаётся зелёным. Ручная правка порождённого файла вместо генерации не является миграцией.

### Внешняя доставка и приёмка И5

Исполнитель — консультант/root через orchestrator после done репо-части; общий done 244 требует отдельного живого свидетельства, а не модельной зелени. Входы только для чтения: `/tmp/dev-harness-verify/consultant/244-root-vhod/SHA256SUMS` и четыре root-скрипта рядом. Их sha256: session-pointer.sh `92b152ce77c4605cdffcb4c47b7f14616f24985eb6f3c1636c504166fb3c0a0b`, boot-sessions.sh `e7bae786d94da6a66017b9d457240a85ace40b93591ea2a7a159624ca3d0ff4f`, reseed-nudge.sh `eb262862149e64c3856226dd267d2efe9c851b915082a7b6239d86c347f5da6d`, sh1a-switch.sh `d9207f9a2480dc5a288680802372ddd1b8e0af521350646f5d1fa79ac30dd780`. Это снимок ДО доставки, не хеши будущего исправления и не доказательство живого состояния.

Сверка входов выявляет обязательных потребителей снятия: `/root/boot-sessions.sh` (systemd dev-harness-sessions.service) запускает reseed-nudge как N7/окно reseed; `/root/reseed-nudge.sh` вызывает session-pointer; `/root/sh1a-switch.sh` вызывает его и читает `<name>-session-check.json` как r4. Консультант снимает запуск сторожа из boot и живой tmux, удаляет указатель/сторож из стартового маршрута; sh1a-switch больше не вызывает указатель и не требует JSON/r4, сохраняя проверки HARNESS_TOOLS_ROOT, --config и отсутствия станционных путей. Указатель по умолчанию пишет JSON для back, back2, mob, agent (не только back/mob); census стартовых заданий и прочих внешних вызывающих охватывает все четыре имени. Удаляются требования указателя в `/home/harness/consultant/{back,mob}-autostart.md` и в остальных найденных активных заданиях. Исторический архив и не относящиеся к указателю проверки не ослабляются.

После доставки из репо принятого носителя: `sha256sum ops/server/user/orch-loop /home/harness/bin/orch-loop` и `cmp ops/server/user/orch-loop /home/harness/bin/orch-loop` → одинаковые sha256 и rc0; `python3 -B fixtures/workshop_project/shm1_start_244/deployment.py --installed-loop /home/harness/bin/orch-loop` → rc0, FAILURES 0 и непустой census процессов. Канонический install.sh доставляет в `$HOME/bin`, не `.local/bin`; при явном OPS_SERVER_BIN_DST консультант указывает фактический путь во всех командах. `bash ops/server/install.sh verify` → rc0 с HOME/адресатами той же установки (не root-default другого дома). boot-снимок запускает `/home/harness/dev-harness/ops/server/user/orch-loop` прямо из репо; консультант также фиксирует sha256 именно этого фактически исполняемого пути против принятого носителя. Проба deployment.py покрывает файлы/процессы и back/mob-задания, но не судит boot/sh1a и остальные задания.

Дополнительная приёмка потребителей консультантом: `test -s /root/boot-sessions.sh && test -s /root/sh1a-switch.sh && ! grep -nE 'session-pointer[.]sh|reseed-nudge[.]sh|session-check[.]json|session-pointer[.]log' /root/boot-sessions.sh /root/sh1a-switch.sh` → rc0; каждый найденный активный startup-task проверяется тем же отсутствием ссылок при непустом файле. Для меняемых root-скриптов — `bash -n <файл>` → rc0. Сырые census вызывающих/заданий и процессов, sha256 до/после и команды/rc/время входят в SDACHA; непрочитанный вход или неполный census не считается отсутствием потребителя.

Нет root/фактов → rc2 NOT_IMPLEMENTED; оставшийся файл/процесс/указатель в заданиях → rc1 с именем. Собственные живые пробы `/home/harness/back-loop.sh` и `/home/harness/mob-loop.sh`: ранний rc1 после receipt ждёт маркер без расхода счётчика; после маркера и смены модели — живой omp с новым --model. Снимки этих циклов и startup-task не предоставлены среди root-входов: их фактические команды/rc и время приносит консультант до общего done, они здесь не объявляются проверенными. К-4 исполняется существующим механизмом launcher/маркер, без ещё не существующего set_model.sh из К-3/Ш-М2.

## Зоны и проводка

ЗОНА architect: contracts/244-shm1-model-ne-zapiraet-start.md fixtures/workshop_project/shm1_start_244/
ЗОНА implementer: scripts/connect_project.sh scripts/check_project_session.sh workshop roles/orchestrator.md .omp/agents/orchestrator.md ops/server/user/orch-loop ops/server/README.md fixtures/workshop_project/sessii_125/ fixtures/workshop_project/sessii_136/ fixtures/ops_server/
ЗОНА orchestrator: registry/ci-steps.tsv registry/ci-zamery.tsv .github/workflows/ci.yml
ЗОНА critic: verdicts/critic/
ЗОНА adversary: verdicts/adversary/
ЗОНА reviewer: verdicts/review/

ПРОВОДКА:
- guard=fixtures/workshop_project/sessii_125/red_sessii_125.sh
- guard=fixtures/workshop_project/sessii_136/red_sessii_136.sh
- guard=fixtures/ops_server/red_cikl_perezapuska_085.sh
ПРОВОДКА-ЭНФОРСМЕНТ: перенос существующей сверки в launcher и точечная миграция уже подключённых семей 125/136/085, не новая обязанность роли. Блокирующая строка 125 удаляется по решению владельца. Существующие CI-потребители сохраняются; новая selftest-семья 244 добавляется orchestrator после реализации тем же PR, не имитируется до него. Реальный потребитель сверщика — workshop; инструкция эксплуатации обновляется в ops/server/README.md.

## Предпосылки

ПРЕДПОСЫЛКИ:
- setting Linux bash/Git/Python3/node/jq, util-linux flock, pinned shellcheck 0.11.0, GitHub Actions для существующего selftest; новых secrets/variables/environments нет.
- setting Замены frozen утверждены R-0749; до freeze остаются строка РАЗРЕШИЛ и owner-строка плана/ROADMAP; architect их не пишет.
- setting Внешняя доставка и снятие указателя требуют полномочий консультанта/root и доступа к обоим проектным циклам; architect в изолированной копии их не имеет и не имитирует.

## Модель угроз

ЗАЩИЩАЕТ:
- От блокировки старта устаревшей модельной копией при сохранённых политике и изоляции state.
- От зависимости pinned-установки проекта от изменяемого PID/ролей/политики станции.
- От расходования защиты crash-loop именованным отказом до начала жизни сессии.

НЕ ЗАЩИЩАЕТ:
- От неверного выбора/недоступности/цены модели, исчерпания квоты и переполнения контекста; ловцы — оператор и следующие Ш-М2/М4.
- От rc1 после настоящего раннего падения без отличимого протокола отказа: по принятому Ш-М1 rc1<MIN_LIFE классифицируется как отказ; ловец — журнал и ручной маркер, не скрытый stdout-парсер.
- От умышленной подмены доверенных Git/node/установки и доказательства безопасности внешних daemon-ов; ловцы — изоляция/root-права, adversary/reviewer и живая доставка.
- От восстановления/слияния непустой локальной agent.db и доступности запуска при отсутствующем обязательном севе; ловцы — именованный отказ сверщика и оператор, восстанавливающий источник без обхода ворот.

## Пересечения

ПЕРЕСЕЧЕНИЕ architect: contracts/244-shm1-model-ne-zapiraet-start.md — 993 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/shm1_start_244/ — 054 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/shm1_start_244/ — 055 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/shm1_start_244/ — 105 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 002 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 003 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 005 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 010 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 011 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 037 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 050 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 061 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 068 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 069 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 124 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 166 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 167 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 169 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 171 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 172 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 186 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 188 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 192 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 199 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 215 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 222 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 229 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 237 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 998 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: fixtures/ops_server/ — 074 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: fixtures/ops_server/ — 081 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: fixtures/ops_server/ — 085 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: fixtures/ops_server/ — 234 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: fixtures/ops_server/ — 997 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: fixtures/workshop_project/sessii_125/ — 054 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: fixtures/workshop_project/sessii_125/ — 055 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: fixtures/workshop_project/sessii_125/ — 105 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: fixtures/workshop_project/sessii_125/ — 125 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: fixtures/workshop_project/sessii_125/ — 136 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: fixtures/workshop_project/sessii_136/ — 054 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: fixtures/workshop_project/sessii_136/ — 055 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: fixtures/workshop_project/sessii_136/ — 105 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: fixtures/workshop_project/sessii_136/ — 136 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: fixtures/workshop_project/sessii_136/ — 166 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: ops/server/README.md — 074 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: ops/server/README.md — 081 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: ops/server/README.md — 085 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: ops/server/README.md — 093 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: ops/server/README.md — 175 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: ops/server/README.md — 186 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: ops/server/README.md — 189 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: ops/server/README.md — 196 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: ops/server/README.md — 199 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: ops/server/README.md — 234 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: ops/server/README.md — 997 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: ops/server/user/orch-loop — 074 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: ops/server/user/orch-loop — 085 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: ops/server/user/orch-loop — 093 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: ops/server/user/orch-loop — 234 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: ops/server/user/orch-loop — 997 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 005 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 008 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 010 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 011 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 012 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 015 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 026 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 027 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 028 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 029 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 031 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 037 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 038 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 050 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 061 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 068 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 069 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 072 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 074 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 094 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 095 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 099 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 100 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 104 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 124 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 166 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 167 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 169 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 171 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 172 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 182 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 186 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 188 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 192 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 199 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 215 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 222 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 229 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 237 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 998 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_project_session.sh — 125 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_project_session.sh — 198 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: scripts/connect_project.sh — 125 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: scripts/connect_project.sh — 136 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: scripts/connect_project.sh — 142 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: scripts/connect_project.sh — 184 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: scripts/connect_project.sh — 235 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: workshop — 002 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: workshop — 005 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: workshop — 010 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: workshop — 028 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: workshop — 030 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: workshop — 054 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: workshop — 055 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: workshop — 058 замена 058/1 И-1 R1/W8, C2 и Границы-5 только для живого launcher-а на fail-closed 244 И2/И3 (v2, R-0827); dev-режим/пилот и остальное 058 сохранены
ПЕРЕСЕЧЕНИЕ implementer: workshop — 060 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: workshop — 070 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: workshop — 105 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: workshop — 125 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: workshop — 198 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: workshop — 209 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: workshop — 996 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 002 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 003 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 004 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 005 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 006 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 007 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 008 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 011 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 015 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 016 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 020 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 021 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 027 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 036 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 038 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 039 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 040 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 043 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 045 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 057 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 058 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 059 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 060 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 062 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 063 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 070 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 071 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 072 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 078 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 083 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 084 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 087 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 090 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 092 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 093 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 094 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 095 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 099 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 100 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 109 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 110 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 112 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 114 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 140 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 141 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 142 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 145 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 146 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 147 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 148 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 149 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 153 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 154 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 157 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 158 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 159 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 163 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 166 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 167 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 168 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 169 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 170 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 171 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 172 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 173 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 174 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 175 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 177 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 178 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 181 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 182 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 184 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 185 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 186 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 187 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 188 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 189 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 190 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 191 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 192 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 193 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 195 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 196 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 197 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 198 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 199 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 200 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 201 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 203 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 204 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 205 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 206 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 207 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 208 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 209 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 210 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 211 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 212 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 217 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 218 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 219 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 221 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 222 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 223 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 224 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 226 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 227 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 228 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 229 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 231 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 232 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 233 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 234 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 235 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 236 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 238 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 239 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 241 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 242 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 243 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 994 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 995 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 996 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 997 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 998 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 083 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 084 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 087 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 090 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 092 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 093 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 094 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 095 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 103 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 110 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 112 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 113 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 114 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 140 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 141 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 142 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 143 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 145 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 146 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 147 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 148 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 149 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 153 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 154 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 157 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 158 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 159 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 163 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 166 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 167 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 168 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 169 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 170 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 171 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 172 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 173 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 174 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 175 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 177 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 178 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 181 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 182 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 184 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 185 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 186 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 187 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 188 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 189 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 190 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 191 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 192 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 193 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 195 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 196 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 197 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 198 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 199 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 200 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 201 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 203 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 204 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 205 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 206 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 207 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 208 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 209 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 210 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 211 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 212 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 217 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 218 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 219 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 221 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 222 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 223 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 224 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 226 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 227 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 228 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 229 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 231 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 232 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 233 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 234 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 235 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 236 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 238 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 239 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 241 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 242 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 243 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 994 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 995 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 996 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 997 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 998 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 114 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 140 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 141 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 142 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 143 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 145 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 146 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 147 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 148 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 149 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 153 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 154 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 157 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 158 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 159 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 163 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 166 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 167 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 168 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 169 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 170 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 171 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 172 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 173 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 174 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 175 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 177 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 178 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 181 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 182 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 184 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 185 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 186 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 187 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 188 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 189 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 190 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 191 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 192 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 193 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 195 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 196 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 197 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 198 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 199 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 200 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 201 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 203 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 204 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 205 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 206 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 207 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 208 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 209 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 210 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 211 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 212 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 217 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 218 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 219 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 221 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 222 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 223 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 224 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 226 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 227 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 228 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 229 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 231 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 232 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 233 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 234 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 235 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 236 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 238 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 239 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 241 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 242 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 243 Ш-М1 244 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 995 Ш-М1 244 (§Совместимость)

## Сдача

Контракт не замораживается architect-ом. SDACHA несёт К-01…К-17 и сырые результаты; доказательство production RED отделено от зелёной disposable-модели. Замены frozen утверждены R-0749; строка РАЗРЕШИЛ — при freeze. Внешнюю доставку выполняет консультант после done репо-части; общий done не объявляется исполненным по модельному прогону.

## Незаполненные требования:
нет
