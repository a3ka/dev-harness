# Контракт 235 — ZAKRYT-SPAWN: закрытый номер не уходит в работу

КЛАСС ЗАДАЧИ: кодовый. ВЕРСИЯ: v2 к frozen/contracts/235/1. Номер — id/CONTRACT/235. Адресная дельта (Б): профиль/слой/конфиг судятся до closure-допуска; отказ до побочного эффекта и все прочие обязательства 235 сохраняются. Production после freeze делает implementer.
КЛАСС РИСКА: рисковый — авторизация доступа к работе и безопасность спавна: игнорирование закрытия возвращает запрещённый владельцем предмет. После реализации adversary → reviewer.
ПРОДУКТ: станция
АРХИТЕКТУРА: н/п — ремонт ядра станции; продуктовая модель 188 и sourceCanon не объявлены.
КОНТЕКСТ: слова владельца R-0248/R-0250 через консультанта m2937/m2938/m2940, 29.11; затравка 235 на базе 6c154ff6e2e3d26417a1911195afd04daa4070f9. Предмет 118 закрыт, но Architect118v4 отработал 9 минут; реестр теперь несёт ЗАКРЫТ-НЕНУЖЕН R-0247. «Во всех сессиях» включает станцию, бэк, моб и агент, не только make_task станции.
КОНТЕКСТ: обещание — любое адресованное закрытому номеру начало работы отказывает до побочного эффекта; наблюдение — реальный task-hook/CLI, полный отказ с причиной, неизменность дерева, refs, worktree, задания, манифеста и замка. Это поведенческое доказательство; происхождение решения из общего читателя отдельно задаётся механическим переносом существующих функций. Установка тега/живые четыре сессии — отдельная обязательная приёмка доставки, не доказательство синтетической батареи.
СДАЧА: fixtures/workshop_project/zakryt_spawn_235/SDACHA.md

## Существующее

- scripts/lib_plan.sh:p84_closed_reason (:391 базы) уже извлекает второе TAB-поле причины; это соглашение вывода, а не безопасный спавн-барьер: ошибки чтения там свёрнуты в отсутствие. scripts/zamok_predmeta.sh:predmet_zakryt (:724) уже различает закрытие/отсутствие/неудостоверенность через list_sheet, reestr_put, profil_sostoyanie и profile_paths; :1297 использует его только для освобождения слотов. Эта готовая механика переиспользуется, второй TSV-парсер не заводится.
- reestr_put → project_paths_resolve из next_id.sh → profile_resolver.sh уже учитывает workflowPaths.registry и слой проекта. При отсутствии профиля стандартный registry/ допускает существующий fallback .harness/registry/; пользовательский workflowPaths запасным не заменяется. Существующий даже пустой стандартный файл приоритетен. Эта семантика сохраняется вместе с na_pauze; недоступный профиль не становится отсутствующим.
- scripts/make_task.sh создаёт контекст/манифест, scripts/spawn_agent.sh — ветку/worktree, scripts/pre_judge.sh prepare — runtime-checkout судьи. Один make_task не охватывает прямой task. Настоящий перехват — установленный .omp/extensions/spawn-guard.ts: tool_call('task'), flat/batch и вложенные вызовы; пин скриптов по расположению расширения, не HARNESS_TOOLS_ROOT/cwd продукта. Он вызывает zamok --sudit; arbiter сейчас проходит мимо классов замка (:1414–1418). PROCESS-EKRANY имеет отдельный аутентифицированный проход без общего замка. Оба пути требуют отдельного допуска закрытия ДО обхода замка.
- Найден ещё один обход общей spawn_agent: connect_project.sh порождает внешний $PSTATE/bin/subagent-pin.sh, напрямую выполняющий git worktree add. Проверяется до первого mkdir/worktree и до возврата уже существующего пина; повторное подключение обновляет старую копию helper ядра, не .harness/** продукта. Helper вызывает установочную дверь, не продуктовую копию проверки.
- workshop запускает корневые сессии и передаёт установочные расширения через абсолютные -e; запрещает снятие/подмену расширений. connect_project завершает работу exec workshop. Безномерный старт оркестратора не является спавном по закрытому номеру: дальнейшие task судит установленный hook. check_project_session.sh только сравнивает argv/env уже произведённых запусков (поле rasshireniya); это не дверь спавна и не место второго читателя. Доставка расширения сохраняется существующим механизмом workshop/125/157, проверяется его регрессом и живой приёмкой ниже.
- Переиспользуются автономный World из proektnaja_raskladka_161 для настоящего pack→spawn и опубликованный policy-blob семейства odin_agent_140 для честного PROCESS-EKRANY. Git init/commit/bare-origin/refs/worktree, Bash, Node и настоящий TS-hook — реальные. production/чужие батареи архитектор не меняет.
- Поиск contracts/, registry/plan.tsv, scripts/, fixtures/ не дал готового спавн-барьера закрытия: существующие читатели — план и счётчик слотов. git log --all -- contracts/235-… показывает только bootstrap defe01c6b; локальные wip/235 — носители затравки. gh pr list --repo a3ka/dev-harness --state open --limit 100 --json number,title,headRefName выполнен: среди показанных PR — 231/232/087, реализации 235 нет. У копии нет origin; внешние ветки, не представленные локальными refs/PR, отсутствующими не объявляются. Срез HANDOFF отстаёт от задания; база/дерево приоритетны.
- Сверка пересечений — context.py: для каждого наибольшего числового frozen читает git show frozen/contracts/<NNN>/<vmax>^{commit}:<путь из ls-tree>. context.json сохраняет commit, sha256, исходные ЗОНА и адресные выдержки; intersections.txt и блок ниже порождены из того же набора. Это свидетельство контекста, не оракул поведения проверяемого дерева.

## Предмет и инварианты

И1. Один результат: закрытый предмет не начинается ни одной ролью. До closure-допуска судятся профиль/слой/конфиг существующими проверками своей двери; их отказ сохраняет прежний текст и rc и не разрешает работу. Для адресованных ролей, обходящих последующий предметный замок, профильный preflight общей двери также обязателен: неудостоверенный профиль даёт rc 1, stdout пуст, stderr ровно `ОТКАЗ: PROFIL_NEDOSTUPEN: путь реестра паузы предмета <NNN> не удостоверен` плюс LF. Отсутствие профиля там, где прежний читатель допускает резервную раскладку, не является его повреждением. При валидном профиле общая read-only дверь `scripts/check_closed_subject.sh --repo <R> --subject <NNN>` возвращает rc 0 с пустыми stdout/stderr при прочитанном реестре без строки либо удостоверенном отсутствии; строка есть → rc 1, stdout пуст, stderr ровно `ОТКАЗ: PREDMET_ZAKRYT: <NNN>: <причина>` плюс LF; причина — второе TAB-поле первой подходящей строки, без усечения/пересказа; реестр не удостоверен → rc 1, stdout пуст, stderr ровно `ОТКАЗ: REESTR_ZAKRYTIJ_NEDOSTUPEN: <NNN>` плюс LF. У pre_judge допустима его прежняя двухстрочная форма; hook возвращает block с полной причиной. Неисполнимый инструмент/сломанная дверь — rc 2 либо fail-closed block, не пропуск.

И2. Один читатель. Существующие profile_paths/profil_sostoyanie/reestr_put/list_sheet/predmet_zakryt механически выносятся в scripts/lib_closed_subject.sh и импортируются замком и общей дверью. В том же чтении подходящей строки predmet_zakryt сохраняет причину для вызывающего; p84_closed_reason не используется как обход удостоверения и не копируется. Пауза и счёт слотов сохраняют прежние трёхзначные результаты. Безопасность пути и fallback — существующие правила; висячая ссылка, каталог, побег, нечитаемость, ссылка-родитель и битый профиль дают отказ. Обычный файл, в том числе пустой, внутренняя допустимая ссылка листа, последняя строка без LF и удостоверенное отсутствие различаются согласно прежнему читателю.

И3. Охват — архитектор, исполнитель и все судьи (architect, implementer, critic, adversary, reviewer, arbiter); назначенные рабочие специализации и любой иной установленный тип, несущий однозначный SUBJECT, не получают обхода. Существующий алфавит 104 судится первым. Hook проверяет каждый адресованный item всего batch ДО создания event/state и ДО специального PROCESS-EKRANY; отказ одного закрывает весь batch без частичного START. Прямой zamok --sudit проверяет до пропуска arbiter и до замков; прочие режимы освобождения/учёта/передачи не блокируются закрытием. Closure-слой не вводит arbiter в классы предметного замка и не пишет ему START.

И4. Порядок адресованного входа: алфавит/грамматика → read-only проверки профиля/слоя/конфига своей двери → общий closure-допуск → создание ветки/worktree/задания/пака/манифеста/мьютекса/занятия/START. В make_task прежняя проверка профиля и строгая workflowPaths исполняются до closure, трасса/пак/манифест — после; временный ci.workflow подчиняется прежней уборке и не даёт разрешения. В spawn_agent окончательный номер проверяется до ветки/worktree/пина; в pre_judge prepare — до runtime-worktree; subagent-pin — до mkdir/worktree и до возврата существующего пина. Hook проверяет весь batch до event/state и до PROCESS-EKRANY; zamok — до исключения arbiter. Общая дверь и reader живут только в ядре; свои сведения читаются из своего R существующим resolver, не из установки/чужого проекта.

И5. Нет bypass-флага, ENV-разрешения или строки задания, отменяющей закрытие. Общая РАЗРЕШИЛ-ВЛАДЕЛЕЦ-ЗАМОК, --force/--allow-closed в тексте, isolated и специальный процесс не отменяют закрытую строку. Вернуть предмет в работу — только удалить строку owner-коммитом, не сделать исключение в спавн-коде. Владелец реестра/профиль остаются прежними, новый журнал разрешений не вводится.

И6. И профильный, и closure-отказ сообщаются ДО создания worktree, ветки, задания/пака/манифеста, мьютекса, занятия и START/override. При нескольких дефектах профиль/слой/конфиг диагностируется первым; повреждённый профиль не трактуется как отсутствие closure-реестра и не разрешает работу. Запись отказа означает stderr/block, не новую запись ledger. Предыдущие байты/refs сохраняются; закрытый сосед batch не оставляет эффекта открытого. Открытые номера/удостоверенно отсутствующий реестр не обходят прежние проверки пакета, dual-control, изоляции, живости, OBJECT и порядка суда. Честный reviewer-open несёт завершённый adversary в журнале; старый порядок не отключается.

## Совместимость и frozen-граница

Читаются живые frozen, не текущие тексты: 016/4, 018/1, 023/1, 095/1, 104/2, 136/2, 140/6, 157/1, 161/1, 172/2, 199/1, 208/1, 211/1, 229/1, 996/2; полные адреса и выдержки — context.json.

016/023/095/161: Closure-отказы применяются при валидном профиле; прежние профильные отказы сохраняют свой диагноз до closure-допуска. Никакая ошибка профиля не разрешает начало работы. main, dual-control, MANIFEST, проектная идентичность и внешность state сохраняются. 136/125: helper ядра обновляется с сохранением существующих .harness/** и повторного worktree; стартовый MSG и границы argv не меняются. 157: station/project stateRoots и живые корни неизменны; 199 — реальное isolated; 172 — объект/снимок/материализация; 167/208/211/229 — прежние RELEASE, OBJECT, санкции, бюджет и порядок. Второй gate не становится поводом переписать эти механизмы.

Адресная оговорка 140/7 по 235 сохраняется: после алфавита 104 и профильного preflight closure-допуск обязателен до общего замка, пропуска arbiter и PROCESS-EKRANY. Вариант (Б) меняет 235/1, а не возвращает безусловные пропуски 140. Прежние бюджеты/RELEASE/OBJECT/изоляция/пауза/порядок суда не ослабляются. Несовпадение старой клетки по диагнозу недоступного РЕЕСТРА при валидном профиле не является основанием назвать его профильной ошибкой. Исполнение на общих файлах сериализует orchestrator.

## Батарея и демаркация

W = `bash fixtures/workshop_project/zakryt_spawn_235/red_zakryt_spawn_235.sh`.

Швы — реальная общая CLI, make_task/spawn_agent/pre_judge prepare, прямой --sudit, настоящий установленный task-hook Node и точный блок генерации subagent-pin из connect_project (не двойник генератора). Остальной connect/workshop проверяется неизменёнными интеграционными батареями и обязательной живой приёмкой; из теста блока не выводится факт установки ядра. --model строит reference-накладку на pinned Git-блобах базы в одноразовой копии; build.py не является патчем, который исполнитель обязан скопировать. Продуктовый --repo судит фактические файлы переданного дерева, не reference.

Конформный номер — [0-9]{3}; SUBJECT — ровно одна самостоятельная строка `^SUBJECT=[0-9]{3}$`; прямые номера argv — те же цифры. TASK flat/batch и роли — алфавит 104, поля isolated/OBJECT/PIN — прежний 140. TSV — LF-строки, первый TAB-столбец — литеральный номер, второй — причина без TAB/CR/LF; пустые и # строки не закрывают номер. Байты TAB/LF — разделители, не данные поля; совпадение префикса/номера в другом поле не закрывает. Прочий текст причины — данные, не regex/glob/команда. Профили/пути — прежняя грамматика resolver 996, второй формат не создаётся. Неконформная адресация сохраняет прежние отказы грамматики; отсутствие SUBJECT у не-предметной роли не переименовывает безномерное исследование в закрытый номер.

Валидный контрпример = инвариантность к значениям конформных полей и расхождение на конформном входе. Номер 118/причина взяты из реальной строки базы; альтернативный номер и reason-файлы миров не используются субъектом как оракул. Все ожидания и before-снимки фиксируются в памяти родителя ДО вызова, включают реальные файлы/refs/worktree/state. Пустой каталог — rc 2. Timeout, неприменимый якорь, синтаксическая ошибка/битый JSON или недоступный runtime — rc 2, не поимка предмета. --stabs сначала исполняет честный контроль, затем отдельно каждое адресное предъявление, проверяя синтаксис мутации. Никаких GIT_DIR/GIT_WORK_TREE на основной .git; disposable-миры имеют свои .git, удаляются после прогона.

Н-39 дословно: стабы к ветвям привязывает architect по коду, НЕ проза контракта; контракт несёт инварианты + rc-команды. Связи — mutations() в probe.py, --catalog/--stabs печатают каждую LINK отдельно. Числа — из вывода, не второй нормативный перечень.

## Приёмочный критерий

- Дано reference варианта (Б); когда W --model; тогда rc 0, KRASNYE=0: повреждённый профиль даёт полный профильный отказ без эффекта, валидный профиль с недоступным closure-листом — полный REESTR_ZAKRYTIJ_NEDOSTUPEN без эффекта; закрытая строка — полный PREDMET_ZAKRYT без эффекта. Для каждого такого отказа есть честный парный открытый/отсутствующий вход. Станция/проект/пользовательский registry, все роли, позиции batch, прямые двери и старый pin-helper сохраняются. В станционном и проектном мирах без harness.project.json отдельно предъявляются только резервный .harness/registry/closed-without-done.tsv (закрытый номер → полный PREDMET_ZAKRYT, открытый → rc 0), удостоверенное отсутствие обоих листов → rc 0 и приоритет существующего стандартного листа без закрытия (как с другой строкой, так и пустого) над резервным с закрытием → rc 0. Все эти проходы общей двери имеют пустые stdout/stderr. Парные открытые проходы и настоящий проектный pack→spawn подтверждают отсутствие ложного запрета; честный специальный процесс без замка проходит на открытом номере и отказывает на закрытом.
- Дано reference и машинные адресные мутации; когда W --stabs; тогда rc 0, ZHIVYH=0, каждая LINK предъявлена отдельно. Живое предъявление → rc 1 STAB_ZHIV; неисполнимый тест → rc 2. Когда W --catalog; тогда rc 0 с непустыми CELL/LINK и существующими концами каждой связи.
- Дано база 235/1 и новый oracle (Б); когда W --repo .; тогда профильные клетки различают старый и новый приоритет полным диагнозом, а не только ненулевым rc. Дано реализация (Б); та же команда → rc 0, KRASNYE=0. --cell использует тот же полный oracle, включая снимки до/после.
- Правило формата; W --sintaksis; python3 -B fixtures/workshop_project/zakryt_spawn_235/context.py; bash fixtures/parsing_hygiene_battery/run_battery.sh zamok_predmeta — каждый rc 0 до критика. Python разбирает ast.parse, shell — bash -n и pinned shellcheck стандартной validate_std; модель формата не судится самописным валидатором. Канонический профиль гигиены несёт self-application green существующего читателя; отрицательные/честные эквивалентные TSV/пути дополнительно предъявляются W.
- Правило формы; bash scripts/check_sdacha.sh . contracts/235-zakryt-spawn.md --run; bash scripts/pre_critic.sh --repo . contracts/235-zakryt-spawn.md — каждый rc 0 до платного суда. До CI проверяется check_provodka --grammar; полный check_provodka . contracts/235-zakryt-spawn.md обязан дать rc 0 после подключения, до done.
- Правило регресса после реализации (orchestrator/судьи): bash fixtures/_krasnye_104.sh; python3 -B fixtures/workshop_project/spawn_guard_157/probe.py; bash fixtures/workshop_project/proektnaja_raskladka_161/red_proektnaja_raskladka_161.sh --repo .; bash fixtures/context_pack_095/red_dver_spawn_manifest.sh; bash fixtures/workshop_project/sessii_136/red_sessii_136.sh; bash fixtures/parsing_hygiene_battery/run_battery.sh zamok_predmeta — каждый rc 0. Дополнительно исполняются CI-ключи context-pack-095, arch-door-profile-key-226, odin-agent-140 (plain), d52-bootstrap-sudej-211, project-paths-103 из registry/ci-steps.tsv. Ожидания корректируются только там, где меняется frozen-обязательство, не маскируя повреждённый профиль closure-диагнозом и не подменяя недоступный лист профильной ошибкой. Измерение старых неизменённых клеток и адресное решение по оставшимся конфликтам — обязательный вход до freeze, не декларация зелёного регресса.
- Правило CI: orchestrator добавляет check:zakryt-spawn-235-family-selftest и свой фактический замер, материализует gen_ci_steps.sh --write/--check, оба rc 0. Полный шаг после реализации — W --repo . && W --model && W --stabs && W --catalog; та же rc-команда исполняется на reference/oracle (Б), а не на прежней reference 235/1. До реализации selftest не выдаётся за product-green. Подключение CI остаётся зоной orchestrator.
- Правило доставки и done: после ленда станция немедленно получает новый механизм штатной установкой/перезапуском. Консультант/оператор включает 235 в ТОТ тег ядра, на который бэк/моб/агент перейдут после утверждения снимка 11 (Fable №18, слово R-0250); отдельного внепланового перехода продуктов ради 235 нет. Тег опубликован и установлен в /home/harness/harness-stable; установленный commit содержит реализацию, проверяется git rev-parse <тег>^{commit} и ancestry commit реализации. Неподнятые на этот тег проекты не считаются принявшими 235.
- Дано установленный тег и перезапущенная сессия; когда оператор в КАЖДОЙ из четырёх живых сессий при валидном профиле отправляет настоящий task с явной ролью и SUBJECT из СВОЕГО закрытого реестра; тогда block PREDMET_ZAKRYT с полным reason, ребёнок не создан, worktree/задача/манифест/замок не появились. На станции предъявляется 118, в бэке/мобе — по одной реально прочитанной строке своего файла; их количества из исходной сверки (8/14) не подменяют актуальное чтение. У агента удостоверенно отсутствующий реестр: оператор выбирает ОТКРЫТЫЙ номер с действующим заданием/пином и вызывает architect isolated:true, тогда ребёнок действительно запускается, без closure-отказа. Дополнительно повреждённый профиль в каждой применимой двери даёт профильный block/rc 1 без ребёнка/эффекта, включая arbiter/PROCESS-EKRANY. Orchestrator записывает в доклад done четыре строки с repo/роль/номер/тег@commit/сырой block или session-id прохода/отсутствие побочного эффекта. Это live-приёмка, не --model и не один общий запуск CLI за все сессии.

## Модель угроз

ЗАЩИЩАЕТ:
- От начала закрытого предмета через разные роли, прямой task, prep/pack/spawn, специальный процесс и проектный pin-helper: один closure-допуск до эффекта, без флага обхода.
- От чтения станционного списка вместо своего проектного и от трактовки недоступности как отсутствия: существующий profile resolver и трёхзначный читатель, положительные/отрицательные пары путей.
- От ложного запрета открытого номера или проекта без файла: честный проход, пустой лист, внутренний допустимый лист-ссылкой, буквальный первый столбец, окончательный pack→spawn.
- От плацебо теста: настоящий hook/CLI/Git, оракул в памяти до вызова, эффекты и полный отказ, отдельная связь каждого адресного предъявления.
НЕ ЗАЩИЩАЕТ:
- От компрометации доверенной установки, удаления owner-строки тем же uid или запуска произвольного omp без штатного launcher/расширений извне защищённого потока: периметр прежний; ловцы — изоляция, origin/CI и операторский install. Штатный workshop не получает новый разрешающий флаг.
- От гонки изменения реестра владельцем ПОСЛЕ решения допуска и до исполнения рантайма: допуск судит состояние чтения; ловцы — owner-процедура закрытия и live-суд независимого adversary. Не вводится транзакция Git-реестра с рантаймом.
- От иных дефектов замка/тегов/контекста и от подтверждения фактической загрузки ядра синтетическим тестом: прежние семьи и обязательная живая приёмка четырёх сессий; отдельный новый отказ не расширяет 235 молча.

## Зоны и порядок

ЗОНА architect: contracts/235-zakryt-spawn.md fixtures/workshop_project/zakryt_spawn_235/
ЗОНА implementer: scripts/check_closed_subject.sh scripts/lib_closed_subject.sh scripts/zamok_predmeta.sh scripts/make_task.sh scripts/spawn_agent.sh scripts/pre_judge.sh scripts/connect_project.sh .omp/extensions/spawn-guard.ts
ЗОНА critic: verdicts/critic/
ЗОНА adversary: verdicts/adversary/
ЗОНА reviewer: verdicts/review/
ЗОНА arbiter: verdicts/arbitration/
ЗОНА orchestrator: registry/ci-steps.tsv registry/ci-zamery.tsv .github/workflows/ci.yml

<!-- BEGIN FROZEN CENSUS -->
ПЕРЕСЕЧЕНИЕ architect: contracts/235-zakryt-spawn.md — 993 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/zakryt_spawn_235/ — 054 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/zakryt_spawn_235/ — 055 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/zakryt_spawn_235/ — 105 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: .omp/extensions/spawn-guard.ts — 011 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: .omp/extensions/spawn-guard.ts — 099 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: .omp/extensions/spawn-guard.ts — 104 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: .omp/extensions/spawn-guard.ts — 140 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: .omp/extensions/spawn-guard.ts — 157 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: .omp/extensions/spawn-guard.ts — 199 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/connect_project.sh — 125 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/connect_project.sh — 136 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/connect_project.sh — 142 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/connect_project.sh — 184 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/make_task.sh — 095 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/make_task.sh — 103 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/make_task.sh — 136 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/make_task.sh — 161 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/make_task.sh — 166 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/make_task.sh — 168 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/make_task.sh — 169 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/make_task.sh — 170 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/make_task.sh — 184 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/make_task.sh — 187 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/make_task.sh — 203 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/make_task.sh — 226 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/make_task.sh — 229 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/make_task.sh — 996 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/pre_judge.sh — 140 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/pre_judge.sh — 172 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/pre_judge.sh — 185 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/pre_judge.sh — 206 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/pre_judge.sh — 229 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/pre_judge.sh — 232 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/spawn_agent.sh — 016 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/spawn_agent.sh — 019 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/spawn_agent.sh — 023 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/spawn_agent.sh — 086 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/spawn_agent.sh — 095 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/spawn_agent.sh — 103 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/spawn_agent.sh — 161 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/spawn_agent.sh — 184 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/spawn_agent.sh — 199 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 140 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 154 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 167 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 199 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 208 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 211 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 229 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 002 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 003 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 004 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 005 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 006 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 007 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 008 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 011 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 015 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 016 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 020 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 021 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 027 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 036 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 038 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 039 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 040 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 043 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 045 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 057 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 058 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 059 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 060 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 062 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 063 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 070 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 071 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 072 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 078 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 083 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 084 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 087 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 090 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 092 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 093 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 094 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 095 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 099 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 100 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 109 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 110 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 112 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 114 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 140 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 141 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 142 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 145 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 146 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 147 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 148 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 149 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 153 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 154 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 157 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 158 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 159 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 163 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 166 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 167 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 168 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 169 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 170 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 172 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 173 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 174 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 175 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 182 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 184 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 185 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 186 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 187 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 188 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 189 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 190 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 191 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 192 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 193 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 195 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 196 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 197 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 198 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 199 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 200 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 201 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 203 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 204 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 205 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 206 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 207 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 208 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 209 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 210 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 211 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 212 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 217 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 218 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 219 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 221 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 222 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 223 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 224 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 226 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 227 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 228 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 229 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 232 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 994 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 995 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 996 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 997 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 998 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 083 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 084 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 087 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 090 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 092 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 093 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 094 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 095 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 103 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 110 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 112 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 113 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 114 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 140 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 141 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 142 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 143 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 145 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 146 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 147 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 148 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 149 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 153 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 154 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 157 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 158 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 159 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 163 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 166 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 167 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 168 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 169 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 170 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 172 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 173 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 174 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 175 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 182 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 184 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 185 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 186 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 187 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 188 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 189 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 190 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 191 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 192 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 193 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 195 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 196 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 197 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 198 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 199 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 200 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 201 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 203 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 204 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 205 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 206 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 207 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 208 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 209 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 210 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 211 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 212 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 217 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 218 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 219 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 221 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 222 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 223 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 224 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 226 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 227 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 228 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 229 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 232 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 994 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 995 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 996 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 997 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 998 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 114 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 140 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 141 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 142 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 143 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 145 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 146 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 147 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 148 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 149 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 153 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 154 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 157 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 158 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 159 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 163 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 166 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 167 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 168 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 169 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 170 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 172 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 173 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 174 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 175 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 182 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 184 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 185 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 186 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 187 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 188 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 189 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 190 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 191 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 192 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 193 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 195 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 196 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 197 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 198 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 199 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 200 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 201 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 203 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 204 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 205 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 206 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 207 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 208 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 209 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 210 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 211 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 212 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 217 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 218 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 219 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 221 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 222 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 223 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 224 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 226 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 227 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 228 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 229 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 232 только 235; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 995 только 235; остальное неизменно
<!-- END FROZEN CENSUS -->

Порядок: architect сдаёт контракт/reference/красные и зелёные формы → critic → полномочный v+1 140 → freeze 235 → implementer (один интеграционный владелец общих дверей, без параллельной правки этих же файлов 234) → CI/замер orchestrator → adversary → reviewer → штатная установка на станции → согласованный тег/переход проектов после снимка 11 → четыре живые пробы → done. CI и production не выдаются за выполненную часть этой архитекторской сдачи.

ПРЕДПОСЫЛКИ:
- setting до freeze/production — полномочное оформление названного v+1 140; чужой frozen-текст здесь не редактируется.
- setting Bash, Git, jq, Python 3, Node с нативным TypeScript, /proc для безопасного alias тестового session-path и нерутовый uid для настоящего отказа доступа; локальный bare-origin, без сети в батарее.
- setting pinned shellcheck v0.11.0 через VALIDATE_STD_SHELLCHECK, Python через VALIDATE_STD_PYTHON; новых GitHub secrets/variables/environments/settings нет.
- setting CI-проводка/замер своей семьи — orchestrator; публикация/установка тега ядра и живые пробы — станция/консультант, срок по R-0250, без отдельного перехода продуктов ради 235.

ПРОВОДКА-ЭНФОРСМЕНТ: закрытие владельцем уже хранится в его реестре; 235 исполняет этот запрет на входах ядра и не вводит новую поведенческую норму роли.
ПРОВОДКА:
- guard=fixtures/workshop_project/zakryt_spawn_235/red_zakryt_spawn_235.sh

## Незаполненные требования:
- До freeze требуется v+1 владельца 140 по разделу Совместимость. Это внешняя полномочная предпосылка, не право архитектора править frozen; поля и исполняемая конструкция 235 заполнены. Полная проводка и живые пробы — обязательные последующие шаги собственных исполнителей.
