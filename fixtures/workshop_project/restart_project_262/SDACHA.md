# СДАЧА 262 v2 — профильный HANDOFF и state-ref

Шов: установленная scripts/orch_restart.sh --as с ORCH_REPO_ROOT PRIMARY и явным ORCH_STATE_BRANCH из живого пина caller. Путь даёт настоящий project_paths_resolve установки. Reference-накладка только в семье, production не написан. Миры имеют отдельные .git, настоящие resolver/detector/GC; ожидаемые rc/строки/argv/байты/refs удерживаются в памяти до субъекта. Вызов resolver засвидетельствован вставкой записи argv перед неизменным телом его функции, не подменой результата. Проверяется сохранность state-WT, его файлов и refs.

## Двери

- Model · bash fixtures/workshop_project/restart_project_262/red_restart_project_262.sh --model · 0 · 0
- Stabs · bash fixtures/workshop_project/restart_project_262/red_restart_project_262.sh --stabs · 0 · 0
- Repo-before-v2 · bash fixtures/workshop_project/restart_project_262/red_restart_project_262.sh --repo . · 1 · 1
- Catalog · bash fixtures/workshop_project/restart_project_262/red_restart_project_262.sh --catalog · 0 · 0
- Syntax · bash fixtures/workshop_project/restart_project_262/red_restart_project_262.sh --sintaksis · 0 · 0
- Context · bash fixtures/workshop_project/restart_project_262/check_context.sh · 0 · 0
- Compatibility-model · bash fixtures/workshop_project/restart_project_262/red_restart_project_262.sh --model --compat · 0 · 0
- Spec · bash scripts/check_spec_ready.sh . contracts/262-dver-perezapuska-proektov.md · 0 · 0
- Precision · bash scripts/check_precision_gate.sh . contracts/262-dver-perezapuska-proektov.md · 0 · 0
- Grammar · bash scripts/check_provodka.sh --grammar . contracts/262-dver-perezapuska-proektov.md · 0 · 0
- Full-provodka-before-v2 · bash scripts/check_provodka.sh . contracts/262-dver-perezapuska-proektov.md · 1 · 1
- Threat · bash scripts/check_threat_model.sh . contracts/262-dver-perezapuska-proektov.md · 0 · 0
- Ceilings · bash scripts/check_ceilings.sh . · 0 · 0
- Pre-critic · bash scripts/pre_critic.sh contracts/262-dver-perezapuska-proektov.md · 0 · 0

## Карта классов

- К-01 · чисто · вход: раздел Двери; заявленные rc проверяет check_sdacha --run, фактические команды/rc/полные stdout/stderr и OBJECT записывает verify.py в evidence.json/evidence.txt · - · -
- К-02 · чисто · вход: task-262-architect-v2.md; измеренный rc2 обоих проектов и отсутствие поля ветки в обоих настоящих профилях, §Существующее и Frontier контракта · - · -
- К-03 · чисто · вход: закреплённые frozen-источники context.json, v1-инварианты И1–И4 и прежние клетки/мутации не ослаблены; --model --compat остаётся байтовым сравнением старых четырёх команд, отдельный CI 234 не заменён · - · -
- К-04 · чисто · вход: architect только contracts/262 и restart_project_262; implementer дверь/роль/производная; orchestrator только собственный существующий CI-шаг, замер и генерация, пересечения из census 235 · - · -
- К-05 · чисто · вход: на production v1 --repo даёт rc1 только по новым профильным клеткам, --model rc0; после реализации --repo/full-provodka обязаны стать rc0 с after-evidence, а не сохранением before-ожиданий · - · -
- К-06 · чисто · вход: отсутствие BASE/инструмента или авария раннера даёт rc2 NOT_IMPLEMENTED; предметные rc2 отдельно требуют место отказа и неизменный след/маркер/данные · - · -
- К-07 · чисто · вход: неизменная реальная Bash-дверь исторического BASE с test-only маршрутизационной накладкой; профиль разрешает настоящий 996, detector/GC исполняются настоящими установленными инструментами · - · -
- К-08 · чисто · вход: код LINKS обеих частей семейства; каждый мутант исполняется на собственном различающем входе, честном контроле и честном соседе, весь честный каталог обязателен · - · -
- К-09 · чисто · вход: профильный main, custom state, отдельный wip-state без файла на main, root/no-profile и root/profile; отсутствие пути/ветки/ref/blob, invalid ref, foreign author/old date на state, main-decoy, PRIMARY ahead/dirty, station unset/empty при битом профиле · - · -
- К-10 · чисто · вход: точные rc/stdout/stderr, маркер/след, argv detector/GC и resolver, fingerprints установки/проекта/state-WT, сохранность state-WT и прежний GC мусора · - · -
- К-11 · чисто · вход: expected() и before fingerprints до execute, witness resolver пишет только аргумент до настоящего тела; чужой автор и старая дата различаются отдельными входами · - · -
- К-12 · чисто · вход: настоящий project_paths_resolve/profile_resolver, Git check-ref-format/plumbing, ast.parse, validate_std.sh с bash -n/pinned shellcheck; формат профиля не разбирается самописной проверкой · - · -
- К-13 · н/п · вход: новый канал вывода секретов не вводится, миры и значения синтетические; произвольный stderr same-uid кода не объявлен защищённым интерфейсом · - · -
- К-14 · чисто · вход: честный сосед каждой кодовой мутации, custom state и root-profile, станционные unset/empty с битым профилем; эквивалентные корни и env identity v1 остаются зелёными · - · -
- К-15 · чисто · вход: --catalog считает оба каталога, verify.py независимо literal_eval AST присваиваний в probe.py/handoff_v2.py и сверяет точные имена исполненных клеток и стабов · - · -
- К-16 · чисто · вход: рисковый lifecycle/GC; явный caller pin и session/marker предпосылки, Н-222 и гонки/120 с не объявлены исправленными; state wip/136/demo уже не мусор по существующему правилу · - · -
- К-17 · н/п · вход: станционный Bash CLI; продуктовая модель 188 не объявлена · - · -

## Воспроизведение

verify.sh последовательно сохраняет реальные stdout/stderr/rc; записи version=2 несут object и sha256 production-двери, а исторические записи v1 не переписываются. Команды запускаются с nice -n 10, TMPDIR=/tmp/dev-harness-verify/arch262v2-tmp, PYTHONDONTWRITEBYTECODE=1 и pinned VALIDATE_STD_SHELLCHECK. check_sdacha --run не включён в собственные двери; SDACHA_OKRUG существующего механизма разрывает рекурсию pre_critic. Тяжёлые команды идут по одной, общий лист исполняется только при load1 <24. Числа и rc ниже — наблюдённые, не требование frozen-контракта.

## Фактическое предъявление v2

Production OBJECT=579e9d78c1731eafaac649b711c361c32e4bdbcb. Каталог: CELLS 67 STABS 27 (до: 50/16). --model: rc0, CELLS 67 FAILURES 0. --stabs: rc0, STABS 27 ZHIVYH 0, все NAMED_RED/CONTROL/HONEST_NEIGHBOR True. --repo .: rc1, CELLS 67 FAILURES 15: 50 прежних клеток v1 и 2 новые станционные зелены; все 15 профильных красны. Независимые AST-множества и строки evidence совпали. --catalog/--sintaksis: rc0. --model --compat: rc0, четыре BYTE_EQUAL True. Spec/precision/grammar/threat/ceilings: rc0. Context: rc0, FROZEN_SOURCES 169 INTERSECTIONS 436. Общий check_sdacha --run: rc0 за 418.791 с при стартовом load1=10.60 (<24), stdout «СДАЧА: лист зелёный (двери=14 карта=17/17 дельта=0)», stderr пуст; pre_critic исполнен внутри этого листа, отдельно не заявляется. Полные исходные строки — evidence.json/evidence.txt.

## Остатки и зависимости

Same-uid субъект не удостоверяется конечной батареей; caller сам переносит BRANCH из своей живой пин-пары в ORCH_STATE_BRANCH, принадлежность сессии проверяют роль/reviewer. Resolver не объявляет ветку: выдуманного stateBranch в JSON нет. Произвольные state-ветки вне main/wip/NNN/автор и гонки — границы контракта, не новые GC-исключения. Остатки v1 (compat не включает отдельную батарею 234; submodule-мутация) этой пачкой не расширяются и не объявляются закрытыми.

Текст контракта не закоммичен — ждёт строки владельца: файл msg-262-v2-commit.txt отсутствует. context/intersections/эта SDACHA и новые form-evidence зависимы от незакоммиченного текста v2. Отдельно check_staged с env identity architect отказал из-за уже существующих user.name/user.email в shared .git/config; хук/config не обходились, коммит по && не выполнялся. Дословный отказ и фактические sha/пути передаются Main, а не называются зеленью.

Полный bash scripts/check_zones.sh запущен с TMPDIR под /tmp/dev-harness-verify и nice -n 10; остановлен deadline инструмента через 1200 с: «Command timed out after 1200 seconds». Итогового rc/счётчика проверенных зон нет, зелень не заявляется. Это не scoped-доказательство новых коммитов: новых коммитов нет из-за check_staged. Повторять полный исторический обход для подтверждения не стали; незавершённый исторический census передан Main.

## Наблюдение процесса для main-журнала

Без номера А, только для переноса в main: полный startup fetch frozen-тегов в isolated-копии отказал would clobber existing tag, хотя HEAD и полученный origin/main совпадают; форсировать теги не стал. Далее check_staged запретил уже существующую shared-config identity, несмотря на явные architect env. Цена — невозможность штатного commit этой пачки; источник — сырые rc1 стартового fetch и check_staged; класс процедуры/среды — задания требуют commit, но изолированная копия должна входить без запрещённой shared identity. ОТКРЫТО: штатное устранение среды ведущей сессией; общий NABLIUDENIA_ARCHITECT.md в wip не правится.
