# Контракт 262 v2 — проектный HANDOFF двери перезапуска

ПРОДУКТ: станция
КЛАСС ЗАДАЧИ: смешанный — контракт v2 и красный канон; production после freeze пишет implementer.
КЛАСС РИСКА: рисковый — безопасность жизненного цикла сессии: ошибочный корень направляет GC к worktree установки вместо проекта; прежний отказ по HEAD пока маскирует этот путь. Смерть живых агентов при неверном выборе сессии уже измерена frozen 080/088; обход их защиты недопустим.
АРХИТЕКТУРА: н/п — станционный Bash CLI, не продуктовая операция 188.
КОНТЕКСТ: 262/1 принят и закрыт; V2 не заморожен. Дефект того же обещания 262, измерение консультанта m5602 20.12.2026: back-2 и agent на harness-stable/40 возвращают rc2 «нет HANDOFF.md», хотя project_workflow разрешает .harness/HANDOFF.md; у agent файл на wip/136/demo, не main. База v2 — 579e9d78c1731eafaac649b711c361c32e4bdbcb. Исторический BASE станционной двери и красных миров v1 остаётся f4a59a861e8f0d40666475d27531f053fc967cae. sourceCanon не объявлен; порядок задаёт kontrol.
СДАЧА: fixtures/workshop_project/restart_project_262/SDACHA.md

## Предмет

Один результат: все проверки состояния репозитория в установленной scripts/orch_restart.sh судят явно выбранный репозиторий сессии, не установку инструмента. Установка и проверяемый Git-корень — разные сущности. Для станции без нового ENV или с пустым ENV сохраняются прежние rc, полные stdout/stderr и эффекты. Равенство HEAD локальному origin/main обязательно и для проекта; fetch не добавляется.

## Существующее

- scripts/orch_restart.sh v1 уже разделяет ROOT установки и REPO_ROOT данных. Неразрешённая часть того же маршрута: :327 проверяет корневой HANDOFF.md; :390/:421 читают его историю без ref. HEAD==origin/main и porcelain относятся к PRIMARY выбранного проекта и остаются там.
- scripts/next_id.sh:339 project_paths_resolve — единый библиотечный источник абсолютного ключа handoff; scripts/project_workflow.sh — его CLI-обёртка, scripts/make_task.sh:577/655 — существующий потребитель. Профиль workflowPaths.state задаёт каталог, НЕ ветку. Отсутствие профиля имеет документированный legacy-корень; отказ объявленного профиля нельзя перехватывать корневым fallback.
- Прочитаны harness.project.json и .harness/project-layer.json живого agent WT wip-136-demo и workflowPaths back-2: state=.harness, поля ветки состояния НЕТ. project_workflow JSON также не содержит BRANCH/WORKTREE. scripts/connect_project.sh:79–80 выдаёт пару пина 136; roles/orchestrator.md §Штатная запись состояния требует именно живую пару. Ветка берётся у вызывающей сессии из её пина, а не угадывается из имени каталога/проекта и не ищется по наличию файла.
- Реальные check_no_leak.sh --check и gc_agent_branches.sh --root уже применяются к REPO_ROOT. В обоих существующих worktree-гейтах refs/heads/wip/NNN/автор не мусор: wip/136/demo уже удовлетворяет правилу, отдельное исключение для agent не нужно. Неприземлённый state-tip GC сохраняет; замена GC и новое исключение для произвольных веток вне предмета.
- Frozen 072/080/088/234 сохраняют ноги, identity, транзакцию маркера/следа и подключение lib_session; v1-исторический BASE и снимок census закреплены в семье. Старые fixtures и CI не редактируются; --compat сравнивает старые rc/stdout/stderr побайтно в одном мире.
- Семья restart_project_262 уже несёт собственные Git-миры, реальный detector/GC и обёртки-свидетели argv, expected/fingerprints в памяти до субъекта, каталог и адресные мутации. V2 дополняет её профильными мирами с настоящим resolver 996, не новым parser профиля. Роль документируется в roles/orchestrator.md; .omp/agents/orchestrator.md — производная существующего генератора.

Обещание: HANDOFF выбранного проекта читается по единому разрешённому пути на явно названной ветке состояния, при неизменных HEAD/porcelain PRIMARY, identity/свежести и станционном режиме. Наблюдение: rc, полные выводы, маркер/след, argv настоящих зависимостей, сохранность state-WT и обеих сторон; ожидания фиксируются до субъекта. Статика связывает источник resolver; реальное исполнение проверяет чтение нужного ref. Замороженные обязательства v1 И1–И4 не ослабляются: v2 уточняет адрес HANDOFF, не смысл ног.

## Frontier и решение

1. Только заменить HANDOFF.md на .harness/HANDOFF.md — дёшево, но back-2 перестанет падать ценой новой догадки и сломанного workflowPaths.state с другим значением; agent всё ещё не имеет файла на main. Отвергнуто.
2. Искать файл среди веток/WT либо выводить wip/136/demo из projectId — у профиля нет такого поля, а совпадение файла не удостоверяет пин сессии. Появляется неявный выбор чужого checkpoint. Отвергнуто.
3. Выбрано: путь — только handoff результата project_paths_resolve(REPO_ROOT); ветка — явный ORCH_STATE_BRANCH, побайтно перенесённый caller из BRANCH живого project_workflow/pin-контекста. Для checkpoint на main caller передаёт main; для agent — wip/136/demo. Новый runtime-шов передаёт уже существующий пин, не вводит новое поле профиля и не меняет resolver. Необъявленная ветка профилированного проекта — честный rc2 до эффектов. Корневые toy-миры без harness.project.json и станция сохраняют прежний HEAD:HANDOFF.md. HEAD==origin/main и porcelain по-прежнему судят PRIMARY; только наличие и обе истории HANDOFF читают refs/heads/<ORCH_STATE_BRANCH>.

Граница станции (К-03): включать профиль при любом непустом ENV — измеренный rc2 вместо BASE rc0 на собственной установке с профилем, нарушает И4; исключать все корневые профили state="." — теряет профильные проекты и явный state-ref. Выбрано буквальное равенство канонических корней: собственная установка остаётся станцией независимо от профиля и ORCH_STATE_BRANCH; отличный корень с профилем — проект. Это исполняет прежнее обещание R-1215, не сужает v1.

## Инварианты

И1. CLI остаётся bash <установка>/scripts/orch_restart.sh [--as identity]. Непустой ORCH_REPO_ROOT задаёт проверяемый корень; он канонизируется физически один раз. Абсолютный существующий корень рабочего Git-репозитория допустим, включая симлинк на корень, завершающий /, пробелы, Unicode и shell-метасимволы как данные. Сравнение корней — буквальное после канонизации, не regex/glob. Относительный путь, отсутствующий путь, файл, не-Git каталог, bare и внутренний подкаталог вместо корня → rc2, stderr начинается NOT_IMPLEMENTED: ORCH_REPO_ROOT:, без fallback к установке/cwd и без маркера, GC или изменения следа. Рабочий репозиторий без HEAD/origin/main/HANDOFF.md получает прежний fail-closed rc2 с именованной причиной.

И2. Все repo-факты: sanity, HEAD, origin/main, porcelain, наличие/автор/committer-дата HANDOFF.md, список worktree и исключение собственного корня — из выбранного репозитория. Тот же абсолютный канонический корень передаётся check_no_leak.sh --check и gc_agent_branches.sh --root. Источник исполняемых check_no_leak.sh, gc_agent_branches.sh и lib_session.sh — только установка рядом с дверью; проектные одноимённые файлы не источник кода. Установка не проверяется как данные и не подвергается проектному GC. Состояние/refs/пользовательские файлы установки проектный вызов не меняет.

И3. Сохраняются порядок и смысл ног 072/080/088: identity, живые субагенты, HEAD==origin/main, чистый porcelain, свой свежий HANDOFF, зелёный детектор, GC и переснятие worktree. Проект впереди ИЛИ позади origin/main → rc1, ровно ОТКАЗ: HEAD расходится с origin/main и LF в stderr. Каждая другая отрицательная нога сохраняет прежнюю именованную причину/rc; на полном зелёном — rc0, ровно ПЕРЕЗАПУСК: маркер поставлен и LF в stdout, пустой stderr, маркер поставлен, след обновлён. Уже стоящий маркер, отказ записи и транзакция следа остаются по 072, швы маркера/следа — по 234.

И4. ORCH_REPO_ROOT unset или пуст → все станционные исходы, включая отказные, побайтно как BASE; явно заданный корень самой установки после физической канонизации эквивалентен прежнему вызову, в том числе через симлинк/завершающий /, при валидном или битом профиле установки и любом ORCH_STATE_BRANCH. Никакого неявного переключения по cwd, профилю или HOME. Identity не читается из .git/config; приоритет GIT_AUTHOR_NAME > GIT_COMMITTER_NAME > --as > именованный отказ сохраняется, в том числе с экспортированной безфайловой GIT_CONFIG_* формулой.

И5. Выбор репозитория не переопределяет сессию/маркер. В проектном вызове вызывающая сессия передаёт собственные ORCH_SESS_DIR (либо ORCH_SESS_GLOB), ORCH_RESTART_MARKER и ORCH_SESSION_START существующими швами; их семантика/умолчания и passwd-подключение 088 не меняются. Отсутствие свежих журналов НЕ выводится из наличия проектного профиля. Свежий субагент выбранной сессии по-прежнему даёт rc1 без маркера.

И6. Батарея строит отдельные .git установки/проекта с управляемыми refs/remotes/origin/main, без сети и живого origin установки. Ожидаемые rc, вывод/argv, исходные bytes/refs — память до субъекта. Исторический BASE закреплён полным commit; поздняя собственная и чужая frozen-версия не меняют результат. Недоступность BASE/инструмента или авария раннера → rc2 NOT_IMPLEMENTED, не поимка. Конформный контрпример: отношения Git/сессии и документированные пути/швы соблюдены, значения путей/авторов/SHA переименуемы без смены свойства, а результат расходится с инвариантом. Новые парсеры профилей/форматов не вводятся.

И7. Только при непустом ORCH_REPO_ROOT, каноническом REPO_ROOT, отличном от канонического ROOT установки, и объявленном harness.project.json абсолютный handoff получается установленной project_paths_resolve, импортированной из установленной scripts/next_id.sh, как в make_task. Resolver вызывается ровно один раз с каноническим REPO_ROOT в санитизации после identity/наличия HEAD и origin/main, до ног живых субагентов, HEAD/porcelain и HANDOFF. Собственный jq-разбор workflowPaths/state, поиск .harness/HANDOFF.md или обход веток запрещены. Путь переводится в repo-relative pathspec буквальным снятием канонического REPO_ROOT, не исходного ENV; Git вызывается с -- перед этим путём. Ошибка resolver или отсутствие разрешённого handoff → rc2 NOT_IMPLEMENTED с местом project_paths_resolve и harness.project.json/handoff, без fallback на корневой файл. Успешный профиль без workflowPaths целиком использует корневую раскладку, которую возвращает сам resolver 996, но сохраняет явную ветку проекта.

И8. Для профилированного проекта (отличного от установки по И7) ORCH_STATE_BRANCH обязателен: это существующая локальная ветка main либо штатная state-ветка пина 136 вида wip/NNN/автор. Значение проверяется настоящим git check-ref-format для refs/heads/<значение>, ref — настоящим Git; наличие и чтения используют полное refs/heads/<значение>, не сырой rev-expression. Отсутствующее или пустое объявление → rc2 NOT_IMPLEMENTED: ORCH_STATE_BRANCH: не объявлена ветка состояния; отсутствующий/невалидный ref → rc2 NOT_IMPLEMENTED с ORCH_STATE_BRANCH и названным ref. Remote refs, SHA, rev-expression и поиск по имени файла не заменяют объявление. Источник значения — живая BRANCH-пара caller, не поля, которых нет в профиле.

И9. Для проекта с профилем наличие regular Git blob HANDOFF (mode 100644/100755, не symlink/tree) и обе проверки (в1)/(в2) читаются на одном refs/heads/<ORCH_STATE_BRANCH> по одному разрешённому pathspec: git log -1 --format=%an <ref> -- <handoff> и git log -1 --format=%ct <ref> -- <handoff>. Автор и дата относятся к последнему коммиту HANDOFF, не к tip ветки с изменением другого файла. Файл на main или в FS при отсутствии regular blob на объявленном ref не удовлетворяет наличию. Отсутствующий regular blob → rc2 NOT_IMPLEMENTED: handoff: нет <ref>:<path>. Чужой автор → прежний rc1 «HANDOFF.md изменён не этой сессией»; committer-дата не позже следа → прежний rc1 «HANDOFF.md изменён до стартового следа сессии». PRIMARY HEAD==origin/main, его porcelain, detector/GC и швы сессии остаются как И1–И5; state-WT не подменяет PRIMARY и не обязан иметь HEAD==origin/main.

И10. При unset/empty ORCH_REPO_ROOT или равенстве канонических корней проекта и установки новая профильная ветвь не исполняется даже с профилем/ORCH_STATE_BRANCH в окружении. Для явного проекта без harness.project.json действует прежняя корневая раскладка v1; корневой HANDOFF не fallback при ошибке объявленного профиля. Станционные stdout/stderr/rc/эффекты побайтно прежние по И4. Все прежние клетки и мутации v1 сохраняются; новые профильные исходы проверяются отдельными конформными мирами. Форматы судят настоящий resolver и Git, не их двойники.

## Приёмочный критерий

B = bash fixtures/workshop_project/restart_project_262/red_restart_project_262.sh; все команды из корня копии. Конформные пути корней — POSIX UTF-8 без NUL/CR/LF/TAB/вертикальной черты, как у прежнего списка worktree; корень Git, а не произвольный подкаталог. Это граница входа, не новая нормализация данных.

- Дано production v1, где новый профильный путь ещё не разрешается; когда команда ниже; тогда rc1 RED profile-main, фактический rc2 «нет HANDOFF.md» вместо ожидаемого rc0. После реализации та же команда → rc0 GREEN, маркер/след и адреса зависимостей проверены.
- `bash fixtures/workshop_project/restart_project_262/red_restart_project_262.sh --repo . --case profile-main` → красная: RED profile-main
- Дано полный каталог реальной двери; когда B --repo .; ДО v2 rc1, RED только среди новых профильных клеток, все прежние клетки v1 зелены; ПОСЛЕ rc0 FAILURES 0. Отрицательные пары identity/свежести на state-ref, отсутствующего объявления/ref/blob, HEAD/porcelain PRIMARY и положительные соседи исполняются отдельно. Неподходящий rc2 не заменяет требуемый rc1/rc0.
- Дано reference-накладка на настоящую дверь BASE; когда B --model; тогда rc0 FAILURES 0. Когда B --stabs; тогда rc0 ZHIVYH 0, для каждой адресной мутации NAMED_RED True, CONTROL True, HONEST_NEIGHBOR True. Нулевая выборка/сбой инструмента — не зелень. Связи мутаций задаёт только код семьи.
- Правило каталога/формы: B --catalog и B --sintaksis, bash fixtures/workshop_project/restart_project_262/check_context.sh → rc0. Python судится ast.parse без pycache, Bash — bash -n и pinned shellcheck через validate_std.sh; контекст/пересечения — существующий census 235 по закреплённым frozen-источникам.
- Дано исторические клетки двери; когда B --model --compat; тогда rc0 BYTE_EQUAL True каждой старой батареи. После реализации B --repo . --compat → тот же rc0, прежние rc и полные выводы до/после совпадают; старые клетки не редактируются. Полные прежние семейства остаются потребителями существующего CI 072/080/088/234, CI-проводка здесь не меняется.
- Дано кандидат контракта; когда bash scripts/check_spec_ready.sh . contracts/262-dver-perezapuska-proektov.md, bash scripts/check_precision_gate.sh . contracts/262-dver-perezapuska-proektov.md, bash scripts/check_threat_model.sh . contracts/262-dver-perezapuska-proektov.md, bash scripts/check_ceilings.sh ., bash scripts/check_provodka.sh --grammar . contracts/262-dver-perezapuska-proektov.md и bash scripts/check_sdacha.sh . contracts/262-dver-perezapuska-proektov.md --run; тогда каждый rc0. Полный check_provodka до реализации role-нормы ожидаемо rc1, после реализации rc0; это не grammar-only подмена done.

## Проводка и исполнение

ПРОВОДКА:
- role=roles/orchestrator.md «Проектный HANDOFF перезапуска (262 v2): при ORCH_REPO_ROOT проекта, канонически отличного от установки, с harness.project.json передай ORCH_STATE_BRANCH из BRANCH своей живой пин-пары; путь HANDOFF разрешает установленная project_paths_resolve, обе проверки его коммита читают этот ref, HEAD/porcelain остаются проверками PRIMARY. Для checkpoint на main передай main; при отсутствии пути или ветки остановись по NOT_IMPLEMENTED, не ищи корневой файл или чужую ветку. Корневые проекты без профиля и станция (unset/empty либо канонический корень установки) сохраняют прежний режим.»

ПРОВОДКА-ЭНФОРСМЕНТ: существующая дверь получает профильный путь и явный ref; инструкция caller доходит role-каналом. Норма выше — новая самостоятельная строка в разделе автоперезапуска roles/orchestrator.md, не замена прежних строк 072/262 v1. Семья уже подключена к CI; orchestrator изменяет только свою строку check:restart-project-262-family-selftest и её замер/генерацию, применяя существующую карантинную фазу 237 к красной --repo-ноге до реализации и возвращая её до done. Остальные строки/семейства неизменны.

## Зоны и исполнение

ЗОНА architect: contracts/262-dver-perezapuska-proektov.md fixtures/workshop_project/restart_project_262/
ЗОНА implementer: scripts/orch_restart.sh roles/orchestrator.md .omp/agents/orchestrator.md
ЗОНА orchestrator: registry/ci-steps.tsv registry/ci-zamery.tsv .github/workflows/ci.yml
ЗОНА critic: verdicts/critic/
ЗОНА adversary: verdicts/adversary/
ЗОНА reviewer: verdicts/review/

Порядок: architect контракт/модель/красные предъявления → critic → freeze оркестратором после owner-плана → implementer код и точная role-норма → adversary → reviewer → main/done → полномочная установка harness-stable. Architect не реализует production и не правит роли; установка, продуктовые репозитории, lib_session, detector, GC, ops, старые fixtures и CI вне зоны правки. Производные роли обновляются существующим генератором в интеграционной пачке, если он требует этого по изменению источника; самостоятельной второй нормы нет.

<!-- BEGIN FROZEN CENSUS -->
ПЕРЕСЕЧЕНИЕ architect: contracts/262-dver-perezapuska-proektov.md — 262 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ architect: contracts/262-dver-perezapuska-proektov.md — 993 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/restart_project_262/ — 054 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/restart_project_262/ — 055 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/restart_project_262/ — 105 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/restart_project_262/ — 262 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 002 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 003 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 005 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 010 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 011 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 037 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 050 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 061 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 068 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 069 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 124 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 166 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 167 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 169 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 171 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 172 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 186 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 188 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 192 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 199 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 215 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 222 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 229 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 237 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 244 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 252 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 262 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 998 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 005 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 008 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 010 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 011 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 012 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 015 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 026 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 027 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 028 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 029 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 031 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 037 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 038 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 050 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 061 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 068 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 069 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 072 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 074 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 094 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 095 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 099 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 100 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 104 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 124 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 166 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 167 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 169 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 171 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 172 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 182 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 186 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 188 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 192 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 199 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 215 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 222 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 229 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 237 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 244 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 246 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 252 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 258 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 262 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 998 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: scripts/orch_restart.sh — 072 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: scripts/orch_restart.sh — 080 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: scripts/orch_restart.sh — 088 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: scripts/orch_restart.sh — 234 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ implementer: scripts/orch_restart.sh — 262 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 002 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 003 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 004 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 005 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 006 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 007 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 008 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 011 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 015 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 016 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 020 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 021 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 027 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 036 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 038 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 039 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 040 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 043 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 045 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 057 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 058 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 059 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 060 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 062 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 063 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 070 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 071 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 072 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 078 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 083 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 084 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 087 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 090 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 092 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 093 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 094 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 095 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 099 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 100 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 109 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 110 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 112 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 114 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 140 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 141 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 142 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 145 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 146 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 147 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 148 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 149 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 153 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 154 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 157 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 158 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 159 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 163 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 166 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 167 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 168 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 169 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 170 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 171 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 172 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 173 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 174 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 175 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 177 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 178 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 181 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 182 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 184 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 185 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 186 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 187 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 188 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 189 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 190 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 191 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 192 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 193 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 195 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 196 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 197 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 198 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 199 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 200 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 201 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 203 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 204 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 205 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 206 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 207 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 208 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 209 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 210 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 211 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 212 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 217 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 218 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 219 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 221 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 222 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 223 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 224 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 226 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 227 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 228 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 229 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 231 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 232 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 233 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 234 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 235 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 236 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 238 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 239 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 241 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 242 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 243 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 244 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 245 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 246 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 247 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 248 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 249 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 250 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 251 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 252 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 254 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 255 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 256 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 257 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 258 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 259 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 260 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 261 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 994 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 995 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 996 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 997 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 998 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 083 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 084 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 087 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 090 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 092 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 093 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 094 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 095 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 103 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 110 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 112 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 113 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 114 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 140 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 141 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 142 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 143 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 145 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 146 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 147 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 148 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 149 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 153 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 154 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 157 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 158 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 159 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 163 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 166 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 167 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 168 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 169 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 170 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 171 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 172 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 173 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 174 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 175 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 177 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 178 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 181 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 182 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 184 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 185 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 186 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 187 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 188 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 189 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 190 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 191 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 192 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 193 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 195 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 196 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 197 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 198 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 199 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 200 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 201 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 203 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 204 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 205 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 206 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 207 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 208 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 209 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 210 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 211 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 212 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 217 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 218 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 219 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 221 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 222 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 223 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 224 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 226 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 227 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 228 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 229 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 231 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 232 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 233 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 234 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 235 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 236 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 238 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 239 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 241 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 242 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 243 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 244 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 245 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 246 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 247 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 248 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 249 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 250 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 251 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 252 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 254 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 255 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 256 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 257 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 258 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 259 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 260 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 261 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 994 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 995 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 996 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 997 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 998 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 114 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 140 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 141 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 142 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 143 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 145 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 146 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 147 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 148 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 149 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 153 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 154 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 157 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 158 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 159 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 163 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 166 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 167 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 168 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 169 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 170 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 171 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 172 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 173 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 174 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 175 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 177 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 178 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 181 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 182 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 184 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 185 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 186 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 187 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 188 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 189 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 190 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 191 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 192 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 193 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 195 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 196 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 197 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 198 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 199 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 200 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 201 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 203 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 204 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 205 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 206 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 207 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 208 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 209 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 210 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 211 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 212 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 217 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 218 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 219 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 221 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 222 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 223 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 224 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 226 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 227 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 228 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 229 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 231 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 232 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 233 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 234 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 235 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 236 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 238 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 239 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 241 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 242 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 243 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 244 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 245 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 246 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 247 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 248 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 249 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 250 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 251 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 252 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 254 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 255 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 256 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 257 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 258 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 259 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 260 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 261 только 262; старые нормы и станционные исходы неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 995 только 262; старые нормы и станционные исходы неизменны
<!-- END FROZEN CENSUS -->

## Модель угроз

ЗАЩИЩАЕТ:
- От проверки состояния/уборки не того Git-репозитория из-за места установки скрипта: все repo-факты и аргументы зависимостей идут в выбранный корень.
- От тихого fallback и ослабления HEAD/porcelain/HANDOFF/детектора/worktree при проектном режиме: именованные отказы до маркера, положительные соседи и адресные мутации.
- От выполнения проектного scripts/ вместо установленного инструмента: корень кода остаётся установочным.
- От регрессии станционной двери: unset/empty сохраняют прежние исходы, исторические клетки сравниваются побайтно.

НЕ ЗАЩИЩАЕТ:
- От ошибочно переданных самим вызывающим корня/сессии/маркерных путей или злонамеренного исполняемого субъекта same-uid: caller задаёт явную согласованную пару, роль и reviewer проверяют живой вызов. ORCH_REPO_ROOT не удостоверение владения сессией.
- От непиннованного старта Н-222, удаления/подделки следа, ручного touch и root-ветки orch-peak: прежние внешние двери/оператор; они не предмет 262.
- От старой невидимости субагента, молчащего дольше 120 с, и гонок Git/FS между проверками: границы 080/088, ловец оператор/reviewer, порог здесь не меняется.
- От отсутствия согласованных собственных session/marker/trace швов у проекта и отсутствия релиза harness-stable: вызывающая проектная сессия и consultant выпускают/применяют правильный вызов; станционные defaults не объявляются проектной изоляцией.
- От использования произвольной state-ветки вне штатной пары 136 (main либо wip/NNN/автор) и гонки смены ref после чтения: объявление caller и Git-мир фиксируются на время пробы; живой пин проверяют orchestrator/reviewer, конечные гонки остаются границей прежней двери.
- От удаления GC приземлённой state-ветки wip/NNN/автор и её worktree: достижимый из HEAD tip уже считается слитым по прежнему GC; сохранность неприземлённого checkpoint не обещает сохранность слитого, ловец reviewer/оператор.

## Предпосылки

ПРЕДПОСЫЛКИ:
- setting bash, git, Python 3, jq, GNU date и существующий pinned shellcheck; новых GitHub secrets/variables/environments/settings нет, сеть батарее не нужна.
- setting до живого проектного рестарта сессия уже имеет согласованные ORCH_SESS_DIR/ORCH_SESS_GLOB, ORCH_RESTART_MARKER и ORCH_SESSION_START своего loop; проверка и запуск loop — вне этой пачки, неверная пара не объявляется безопасной.
- setting исходный BASE и закреплённые frozen-коммиты доступны проверяющему; отсутствие — rc2 NOT_IMPLEMENTED. Установка harness-stable — отдельный полномочный релиз, эта копия её не правит.

## Незаполненные требования:
нет
