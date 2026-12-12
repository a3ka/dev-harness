# Контракт 246 — бюджет кругов не останавливает починку

ПРОДУКТ: станция
КЛАСС ЗАДАЧИ: смешанный — норма и механизмы судебного учёта.
КЛАСС РИСКА: обычный — меняется классификация содержательных повторов, не права/роли БД, авторизация, деньги, ПД/health, согласия или юридические действия. Независимость, модельные полномочия, замки и обязательные подписи не ослабляются.
АРХИТЕКТУРА: не применимо — инструмент станции, не продуктовая операция 188.
СДАЧА: fixtures/workshop_project/bjudzhet_krugov_246/SDACHA.md
КОНТЕКСТ: fixtures/workshop_project/bjudzhet_krugov_246/source.json — immutable commit/blob/sha256 и владельцы frozen-зон.

## Предмет и основание

Слово владельца R-0833, kontrol 0ce2c935, 09.12.2026: «Все подобные баги должны быть пофикшины, раз они находятся неглядя на лимиты. Мы не можем выпустить продукт с такими багами, потому что закончились лимиты у адверсария или еще когото 🙂».

Повторная проверка исправления ДОКАЗАННОГО дефекта не расходует и не упирается в счёт кругов; тот же КЛАСС судьи проверяет новый OBJECT исправления. Новый полный поиск «посмотреть ещё» остаётся в прежнем бюджете; спорное/недоказанное — арбитру. Исчерпанный счёт сам по себе не является ни приёмкой, ни основанием оставить доказанный дефект, ни основанием будить владельца. Эта граница действует и после арбитража: его числовой кап не прекращает проверку ремонта доказанного блока.

Боль: NABLIUDENIA.md Н-171 фиксирует прежний стоп на четвёртом вызове с передачей остатка владельцу; Н-57 — ложную счётную эскалацию freeze. Свежие первоисточники: verdicts/arbitration/predmet-243-kap-adversary.md — конечная инженерная граница после двух FAIL adversary, третий вызов снят решением, а done всё равно ждал сверхкапного слова; verdicts/adversary/contracts-245-impl-v1-vyzov2.md — новый блок после исчерпания 2/2; смежный открытый суд реализации — verdicts/review/contracts-244-impl-v1-vyzov1.md. Новую общую Н-запись по R-0833 добавляет orchestrator в main, не эта ветка.

## Существующее

| Потребитель | Что уже делает / что остановит | Доработать или сохранить |
| --- | --- | --- |
| roles/critic.md §Быстрый-процесс, §Остановка и §Второй FAIL | Общий critic-кап, санкция третьего вызова, один арбитраж и один узкий вызов; старые предметы отдельно | Ввести приоритетную границу доказанного ремонта без счётного стопа; прежние пределы только новому поиску. Повтор причины без разногласия не превращать автоматически в спор |
| roles/orchestrator.md §Бюджет кругов, §Исправительный вызов по твоей санкции, §Политика судей 229 | Счёт HANDOFF, санкция и обязательный arbiter при ARBITRATION_REQUIRED даже при согласии сторон | Классифицировать ремонт до применения счёта; фиксировать ссылку на блок в существующем СУД/задании. Не открывать новый полный поиск |
| roles/reviewer.md и roles/adversary.md | Отсылают к лимиту быстрого процесса, повтор по дельте; production-нарушение блокирует и при testFinding=residual | Повтор ремонта тем же классом вне счёта; независимость, риск-порядок и предметные доказательства сохранить |
| roles/arbiter.md §Когда тебя созывают и конечная граница | Исчерпанный бюджет ведёт к арбитру/владельцу; арбитр не разрешает новую подпись | Спор и недоказанность остаются арбитру; бесспорно доказанный ремонт не требует арбитража только ради номера вызова |
| roles/architect.md §Бюджет кругов суда | Копирует critic-остановку и санкцию третьего вызова | Явно применить ту же границу 246, не оставлять противоречивый безусловный стоп |
| scripts/judges_policy.py accounting, config/judges-policy.json | Эффективная политика через profile_resolver; Г-3 — технический отказ, Г-4 — предупреждение и JUDGES_POLICY_WARNING, rc0. Содержательные START/RELEASE считаются между OBJECT | Общая проверка происхождения ремонта; не считать такие вызовы содержательным поиском и не требовать арбитра. Мигрировать Г-4 нормы конфига и роли одновременно, только расширением — добавить одно предложение 246 о повторной проверке исправления доказанного дефекта, каждое прежнее предложение Г-4 остаётся побайтно в обоих носителях; числовые defaults/схему политики не повышать |
| scripts/zamok_predmeta.sh D11, Г-3/Г-4 | Тот же OBJECT уже судился → rc1 OBJECT_UZHE_SUZHEN; новый sha допускается, accounting ДО START; санкция технического допуска 229 не разрешает содержательный круг | D11 не ослаблять: ремонт требует нового sha. Вызов существующего accounting получает общую классификацию без второго журнала и второго писателя START. Г-3, mutex/atomic batch, START и риск-порядок сохраняются |
| scripts/freeze_contract.sh circles≥3 | Сжимает последовательность первой строки critic; при ≥3 требует закоммиченный титул арбитра с точным `(контракт NNN)` либо прежний owner-маршрут. Г-4 freeze — отдельное предупреждение | Не включать удостоверенные recheck-вердикты исправления реализации в кап. Если изменён сам текст замораживаемого контракта, событие продолжает считаться: на первой и второй заморозке кап и титул арбитра остаются прежними. Прочие freeze-двери неизменны, кроме одного именованного нового отказа: неконформный receipt-OBJECT в судимом вердикте — rc1 «ОТКАЗ: JUDGES_REPAIR_INVALID» до решения о теге, тег не создаётся |
| scripts/done_contract.sh | Числовая свежесть (поколение, вызов), конфликты СУД/имени, ancestry и обязательный accept reviewer/adversary на одном OBJECT; знаменатель не исполняет кап | Не править: большой номер вызова не является отказом; грамматику числового N не заменять словом «ремонт». Смена OBJECT не наследует accept |
| scripts/judge_gate.sh | Проверяет CI, фактическую модель и первую строку вердикта; пишет candidates.tsv | Не править: лимита кругов нет. Ни receipt, ни зелёный CI не заменяют accept |
| scripts/pre_judge.sh / scripts/pre_critic.sh / scripts/lib_klass_nahodki.py | Подготовка OBJECT и общий ODIN_KLASS по двум разным предметам scope, не числовой кап одного предмета | Не править и не обходить: повтор класса требует инженерного арбитража с ОДИН-КЛАСС, а не слова владельца из-за исчерпанного счёта. Среда/неизвестный scope остаются fail-closed |
| AGENTS.md §Арбитр — когда и зачем, правило 12, workflow 5–7 и фраза после 8 | Непосредственно запрещают дальнейшие круги без владельца | Только цель owner/consultant-коммита; точная предлагаемая замена в AGENTS_PROPOSAL.md. Architect и implementer устав не правят |
| fixtures/workshop_project/judges_policy_229/, odin_agent_140/, klass_nahodki_171/, fixtures/freeze_contract/ | Настоящие Git-миры, CLI-учёт и frozen-предшественники. 229 уже различает технический допуск и содержательный суд | Переиспользовать каркасы; постоянная батарея 246 закрепляет installation BASE и свой Git/origin. Прежние случаи без repair receipt сохраняют прежние результаты |

Обещание: механически отличить адресный recheck от нового поиска и не прекращать первый по числу. Наблюдение — rc, отдельные stdout/stderr, точный новый START, неизменность ledger при недопуске, frozen-теги при отказе. Происхождение — настоящие Git ancestry/author/blob/diff, не печать APPROVED. Конкретную инженерную достаточность доказательства оценивают судьи, не парсер.

## Граница и распознавание

Новый журнал не вводится. Предыдущий закоммиченный FAIL судьи в workflowPaths.verdicts своей роли содержит самостоятельный раздел `## БЛОК <id>` и одну каноническую строку `JUDGES_DEFECT <JSON>` в нём. JSON несёт id, непустой список точных путей исправления/регресса и evidence — команду воспроизведения с наблюдением либо адрес red-клетки. Существующие OBJECT= и СУД связывают проверенный sha, repo/предмет/роль. Старый вердикт без такой строки не переименовывается «доказанным» агентом: метаданные подтверждает судья тем же классом, либо спор снимает arbiter.

Коммит нового OBJECT несёт одну самостоятельную каноническую строку `JUDGES_REPAIR <JSON>`: repoId, subjectId, role, verdictCommit, verdictPath, blockId. Формы определены repair.schema.json (потребитель — config/judges-repair.schema.json); канонизация json.dumps(sort_keys=True,separators=(',',':'),ensure_ascii=False), полная строка. Schema стандартным JSON Schema, не вторым самописным парсером JSON. Алфавиты закрыты схемой; компоненты . и .. запрещены; значения не склеиваются с разделителями shell/TSV; сравнения литеральные.

Общий helper проверяет профиль существующим resolver; адрес, автора предыдущего verdictCommit (буквальное имя класса роли), наличие указанного пути именно в изменениях этого commit, первую строку FAIL, уникальный OBJECT и СУД, точный id и evidence своего раздела. Проверенный OBJECT — предок verdictCommit, verdictCommit — строгий предок нового OBJECT. Между verdictCommit и OBJECT нет более нового вердикта того же класса по этому предмету. Непустой Git diff verdictCommit..OBJECT целиком ограничен путями блока; его семантическую адресность и воспроизведение проверяет тот же класс судьи. Это не допуск нового фичевого diff под ремонтной вывеской.

Явная неконформная repair-строка → самостоятельный helper-CLI rc1 `ОТКАЗ: JUDGES_REPAIR_INVALID <причина>`; accounting возвращает rc0 с единственным статусом `JUDGES_REPAIR_INVALID …`, и дверь даёт именованный отказ до START без записи. Подстрока/цитата не является строкой допуска и оставляет прежний режим. Нет receipt — прежний режим. На неизменном sha D11 продолжает отказывать. Число фактических вызовов в СУД растёт для аудита; исключается расход бюджета, не история.

## Инварианты

И1. Удостоверенный recheck critic/adversary/reviewer на новом OBJECT проходит accounting spawn/freeze с rc0, без ARBITRATION_REQUIRED и без записи предупреждения, при любом числе уже состоявшихся содержательных вызовов. Его завершённый START/RELEASE не расходует бюджет будущего обычного поиска; история не стирается. Допуск замка пишет ровно один обычный START с фактическим новым OBJECT.

И2. Новый поиск, отсутствие доказанной связи и спор не получают исключения. Прежняя Г-4 семантика 229 сохранена дословно: миграция Г-4 добавляет только предложение 246, каждое прежнее предложение Г-4 остаётся побайтно в config/judges-policy.json и roles/orchestrator.md; превышение содержательного предела — rc0 WARNING ARBITRATION_REQUIRED плюс запись, НЕ новый машинный отказ spawn. Организационно такой новый поиск не запускается за пределом без прежнего решения; спорное/недоказанное идёт арбитру. Явная подделка свидетельства — именованный rc1 до START без изменения ledger. Чисто технические retries/гранты 229, D11 same-OBJECT, независимость, ODIN_KLASS и порядок adversary→reviewer неизменны.

И3. Freeze исключает из счётного капа только вердикты, чей OBJECT удостоверяет исправление и чей diff не меняет целевой текст замораживаемого контракта. Обычная история accept/FAIL и исправление самого текста контракта продолжают требовать точный предметный титул арбитража при прежнем пороге, включая первую/вторую заморозку. Тег при отказе не создаётся. Неконформный receipt-OBJECT в судимом вердикте — rc1 «ОТКАЗ: JUDGES_REPAIR_INVALID» до подсчёта кругов, без записи тега. Поля версии, owner/v+1, immutable frozen-текст и обязательный accept не заменяются repair-меткой.

И4. Во всех перечисленных ролях действует приоритетная норма 246: ни содержательный кап, ни счёт санкций/арбитражей не останавливают бесспорно доказанный ремонт. Старые остановки остаются для нового поиска. Каноническая строка роли — build.py:NORM; Г-4 конфига и orchestrator мигрируют вместе расширением, не вычитанием: целевой текст Г-4 в обоих носителях равен build.py:G4_NEW — прежний текст 229 побайтно плюс одно предложение 246. AGENTS.md принимает только отдельный полномочный owner/consultant-коммит; его черновик не выдаётся за действующую проводку.

И5. Батарея судит настоящие CLI и собственный Git-мир с bare origin; BASE installation закреплена. Более поздние свои/чужие frozen-теги в этом мире не меняют результат и эффект прежнего входа. Ожидания rc/вывода/эффекта хранятся в памяти до субъекта. Пустая выборка, отсутствующий snapshot, crash субъекта и поломка каркаса — rc2 NOT_IMPLEMENTED, не поимка предметного стаба. Каждый стаб предъявлен своей различающей клетке с честным соседом; связи находятся в коде, не в этом контракте.

## Совместимость и исполнители

R-0833 заменяет только счётный стоп для доказанного ремонта: прежние 192/229 и Н-171 не легализуют остановку такого ремонта. Все соседние обязательства сохраняются, кроме прямо названной границы. Frozen-блобы не правятся. Технический допуск 229 v3 не становится содержательным, 208/D11 не становится повтором того же sha; 171 ODIN_KLASS не маскируется счётной квотой. Нельзя считать старые Г-4-warning клетки с немаркированным входом устаревшими.

Последовательность: architect сдаёт контракт/красную батарею/черновик устава → orchestrator проводит суд контракта и получает owner-строку устава через consultant → freeze → implementer внедряет общий helper/учёт/нормы и совместимость прежних клеток → orchestrator подключает CI и переснимает лист на слитом кандидате → положенные по классу судьи → done. Сборка честной модели не является реализацией production. Оркестратор проверяет pre_critic, исходные scoped 013/140/167/171/208/224/229/231 и живой путь prepare→START; автор данной пачки не вызывает платных судей.

## Приёмочный критерий

B = bash fixtures/workshop_project/bjudzhet_krugov_246/red_bjudzhet_krugov_246.sh.

Дано закреплённая честная модель; когда B --model; тогда rc0 CELLS с FAILURES 0. Дано адресные мутации; когда B --stabs; тогда rc0 ЖИВЫХ 0, каждое предъявление NAMED_RED true и HONEST_NEIGHBOR true. Дано исходный production; когда B --repo .; тогда rc1 RED ровно новой границы, старые Г-4/D11/арбитражные соседи зелены. Дано реализованный носитель; когда та же B --repo .; тогда rc0 FAILURES 0.

- `bash fixtures/workshop_project/bjudzhet_krugov_246/red_bjudzhet_krugov_246.sh --repo . --case account-critic-repair` → красная: RED

Правила формы: B --catalog и B --sintaksis → rc0; python3 -B fixtures/workshop_project/bjudzhet_krugov_246/context.py → rc0, MISSING 0; bash scripts/check_spec_ready.sh . contracts/246-bjudzhet-krugov-ne-ostanavlivaet-pochinku.md → rc0; bash scripts/check_provodka.sh --grammar . contracts/246-bjudzhet-krugov-ne-ostanavlivaet-pochinku.md → rc0; bash scripts/check_sdacha.sh . contracts/246-bjudzhet-krugov-ne-ostanavlivaet-pochinku.md --run → rc0. До реализации лист именует исторический красный запуск отдельно; после реализации текущая Production-дверь требует rc0. Сырой вывод/rc/среда в evidence.txt.

Правило done: bash scripts/check_provodka.sh . contracts/246-bjudzhet-krugov-ne-ostanavlivaet-pochinku.md → rc0 только после реальных role/charter-коммитов; черновик AGENTS_PROPOSAL.md этой двери не заменяет. CI-step check:bjudzhet-krugov-246-family-selftest вызывает B --repo ., --stabs, --catalog, --sintaksis и context.py, каждый rc0; gen_ci_steps --write/--check и замер — orchestrator. До реализации красный production в CI не подключается.

ПОТРЕБИТЕЛЬ fixtures/check_check_contract_ready/: bash fixtures/check_check_contract_ready/doc_048/probe_zhivoy_vyzov_048.sh
ПОТРЕБИТЕЛЬ fixtures/drill_contract_change/: bash scripts/verify_antiplacebo.sh --scope drill_contract_change
ПОТРЕБИТЕЛЬ scripts/spawn_agent.sh: bash scripts/verify_antiplacebo.sh --scope spawn_agent
замер: `cat scripts/consumers.d/*.tsv | wc -l` = 6 census scripts/consumers.d/*.tsv

## Зоны

ЗОНА architect: contracts/246-bjudzhet-krugov-ne-ostanavlivaet-pochinku.md fixtures/workshop_project/bjudzhet_krugov_246/
ЗОНА implementer: scripts/judges_policy.py scripts/judges_repair.py scripts/zamok_predmeta.sh scripts/freeze_contract.sh config/judges-policy.json config/judges-repair.schema.json roles/critic.md roles/orchestrator.md roles/reviewer.md roles/adversary.md roles/arbiter.md roles/architect.md
ЗОНА orchestrator: registry/ci-steps.tsv registry/ci-zamery.tsv .github/workflows/ci.yml
ЗОНА critic: verdicts/critic/
ЗОНА adversary: verdicts/adversary/
ЗОНА reviewer: verdicts/review/

ПРЕДПОСЫЛКИ:
- setting Git/bash/jq/Python3/jsonschema; pinned shellcheck 0.11.0. Новых GitHub secrets/variables/environments/settings нет; CI только существующим генератором.
- setting Уставная проводка — отдельный owner/consultant-коммит по R-0833 до done; architect/implementer AGENTS.md не меняют и строку разрешения не сочиняют.

ПРОВОДКА:
- guard=scripts/zamok_predmeta.sh
- role=roles/critic.md «Повторная проверка исправления доказанного дефекта не расходует и не ограничивается бюджетом кругов: тот же класс судьи проверяет новый OBJECT по закоммиченному блоку предыдущего вердикта, воспроизведению и адресной дельте. Это исключение из всех счётных остановок этой роли, включая санкции и предел арбитража; оно не открывает новый полный поиск. Новый поиск — по прежнему бюджету, спорное или недоказанное — арбитру; независимость, ODIN-KLASS и обязательный accept сохраняются. Исчерпание счёта само по себе не требует слова владельца и не разрешает оставить доказанный дефект.»
- role=roles/orchestrator.md «Повторная проверка исправления доказанного дефекта не расходует и не ограничивается бюджетом кругов: тот же класс судьи проверяет новый OBJECT по закоммиченному блоку предыдущего вердикта, воспроизведению и адресной дельте. Это исключение из всех счётных остановок этой роли, включая санкции и предел арбитража; оно не открывает новый полный поиск. Новый поиск — по прежнему бюджету, спорное или недоказанное — арбитру; независимость, ODIN-KLASS и обязательный accept сохраняются. Исчерпание счёта само по себе не требует слова владельца и не разрешает оставить доказанный дефект.»
- role=roles/reviewer.md «Повторная проверка исправления доказанного дефекта не расходует и не ограничивается бюджетом кругов: тот же класс судьи проверяет новый OBJECT по закоммиченному блоку предыдущего вердикта, воспроизведению и адресной дельте. Это исключение из всех счётных остановок этой роли, включая санкции и предел арбитража; оно не открывает новый полный поиск. Новый поиск — по прежнему бюджету, спорное или недоказанное — арбитру; независимость, ODIN-KLASS и обязательный accept сохраняются. Исчерпание счёта само по себе не требует слова владельца и не разрешает оставить доказанный дефект.»
- role=roles/adversary.md «Повторная проверка исправления доказанного дефекта не расходует и не ограничивается бюджетом кругов: тот же класс судьи проверяет новый OBJECT по закоммиченному блоку предыдущего вердикта, воспроизведению и адресной дельте. Это исключение из всех счётных остановок этой роли, включая санкции и предел арбитража; оно не открывает новый полный поиск. Новый поиск — по прежнему бюджету, спорное или недоказанное — арбитру; независимость, ODIN-KLASS и обязательный accept сохраняются. Исчерпание счёта само по себе не требует слова владельца и не разрешает оставить доказанный дефект.»
- role=roles/arbiter.md «Повторная проверка исправления доказанного дефекта не расходует и не ограничивается бюджетом кругов: тот же класс судьи проверяет новый OBJECT по закоммиченному блоку предыдущего вердикта, воспроизведению и адресной дельте. Это исключение из всех счётных остановок этой роли, включая санкции и предел арбитража; оно не открывает новый полный поиск. Новый поиск — по прежнему бюджету, спорное или недоказанное — арбитру; независимость, ODIN-KLASS и обязательный accept сохраняются. Исчерпание счёта само по себе не требует слова владельца и не разрешает оставить доказанный дефект.»
- role=roles/architect.md «Повторная проверка исправления доказанного дефекта не расходует и не ограничивается бюджетом кругов: тот же класс судьи проверяет новый OBJECT по закоммиченному блоку предыдущего вердикта, воспроизведению и адресной дельте. Это исключение из всех счётных остановок этой роли, включая санкции и предел арбитража; оно не открывает новый полный поиск. Новый поиск — по прежнему бюджету, спорное или недоказанное — арбитру; независимость, ODIN-KLASS и обязательный accept сохраняются. Исчерпание счёта само по себе не требует слова владельца и не разрешает оставить доказанный дефект.»
- charter=AGENTS.md §Арбитр — когда и зачем «Повторная проверка исправления доказанного дефекта не расходует и не ограничивается бюджетом кругов; её выполняет тот же класс судьи на новом OBJECT по конкретной закоммиченной находке, воспроизведению и адресной дельте.»

## Модель угроз

ЗАЩИЩАЕТ:
- От прекращения удостоверенной перепроверки ремонта только из-за исчерпанного числового бюджета, от расхода им бюджета поиска и от ложной счётной эскалации владельцу.
- От переноса исключения на чужой класс/предмет/репозиторий, неподтверждённый или несвязанный sha/diff и подстрочный декой.
- От удаления прежнего капа freeze для текста контракта, Г-4 истории обычных вызовов и D11 same-OBJECT.

НЕ ЗАЩИЩАЕТ:
- cognitive-only: истинность «доказанности» и семантическая адресность diff не выводятся из JSON evidence/списка путей; ловцы — тот же класс судьи, arbiter при споре и reviewer. Ложное свидетельство не легализует дефект.
- От подмены доверенного installation/ledger/авторства тем же uid: прежняя кооперативная модель 140/229; ловцы — изоляция, check_sud_model и reviewer.
- От инженерного запрета ODIN_KLASS, поломанной среды, отсутствующего обязательного accept или изменения frozen-обязательства без owner/v+1; ловцы — существующие двери и arbiter. Это не числовые остановки ремонта.

## Пересечения

Пин и симметричный census по latest frozen-блобам генерируются context.py; постоянный прогон не читает будущие tags как историческую истину. Все перечисления относятся только к И1–И5.

<!-- BEGIN FROZEN CENSUS -->
ПЕРЕСЕЧЕНИЕ architect: contracts/246-bjudzhet-krugov-ne-ostanavlivaet-pochinku.md — 993 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/bjudzhet_krugov_246/ — 054 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/bjudzhet_krugov_246/ — 055 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/bjudzhet_krugov_246/ — 105 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: config/judges-policy.json — 002 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: config/judges-policy.json — 003 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: config/judges-policy.json — 229 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: config/judges-repair.schema.json — 002 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: config/judges-repair.schema.json — 003 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/adversary.md — 005 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/adversary.md — 008 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/adversary.md — 011 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/adversary.md — 015 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/adversary.md — 166 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/adversary.md — 188 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/adversary.md — 192 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/adversary.md — 206 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/adversary.md — 229 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/arbiter.md — 002 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/arbiter.md — 005 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/arbiter.md — 008 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/arbiter.md — 011 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/arbiter.md — 015 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/arbiter.md — 166 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/arbiter.md — 188 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/arbiter.md — 192 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/arbiter.md — 222 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/architect.md — 002 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/architect.md — 003 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/architect.md — 005 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/architect.md — 008 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/architect.md — 010 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/architect.md — 011 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/architect.md — 012 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/architect.md — 015 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/architect.md — 016 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/architect.md — 037 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/architect.md — 038 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/architect.md — 041 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/architect.md — 050 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/architect.md — 066 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/architect.md — 188 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/architect.md — 192 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/architect.md — 229 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/architect.md — 237 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/critic.md — 005 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/critic.md — 008 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/critic.md — 011 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/critic.md — 015 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/critic.md — 036 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/critic.md — 041 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/critic.md — 043 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/critic.md — 166 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/critic.md — 188 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/critic.md — 192 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/critic.md — 206 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/critic.md — 222 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/critic.md — 229 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/critic.md — 237 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 005 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 008 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 010 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 011 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 012 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 015 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 026 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 027 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 028 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 029 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 031 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 037 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 038 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 050 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 061 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 068 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 069 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 072 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 074 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 094 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 095 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 099 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 100 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 104 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 124 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 166 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 167 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 169 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 171 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 172 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 182 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 186 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 188 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 192 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 199 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 215 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 222 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 229 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 237 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 244 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 998 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/reviewer.md — 005 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/reviewer.md — 008 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/reviewer.md — 011 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/reviewer.md — 015 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/reviewer.md — 027 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/reviewer.md — 038 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/reviewer.md — 050 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/reviewer.md — 166 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/reviewer.md — 188 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/reviewer.md — 192 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/reviewer.md — 206 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: roles/reviewer.md — 229 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: scripts/freeze_contract.sh — 013 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: scripts/freeze_contract.sh — 027 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: scripts/freeze_contract.sh — 036 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: scripts/freeze_contract.sh — 038 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: scripts/freeze_contract.sh — 043 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: scripts/freeze_contract.sh — 060 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: scripts/freeze_contract.sh — 078 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: scripts/freeze_contract.sh — 084 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: scripts/freeze_contract.sh — 122 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: scripts/freeze_contract.sh — 154 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: scripts/freeze_contract.sh — 187 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: scripts/freeze_contract.sh — 193 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: scripts/freeze_contract.sh — 226 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: scripts/freeze_contract.sh — 229 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: scripts/freeze_contract.sh — 992 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: scripts/freeze_contract.sh — 996 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: scripts/judges_policy.py — 229 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 140 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 154 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 167 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 171 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 180 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 199 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 208 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 211 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 229 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 233 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 234 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 235 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 239 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 002 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 003 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 004 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 005 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 006 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 007 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 008 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 011 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 015 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 016 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 020 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 021 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 027 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 036 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 038 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 039 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 040 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 043 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 045 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 057 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 058 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 059 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 060 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 062 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 063 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 070 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 071 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 072 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 078 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 083 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 084 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 087 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 090 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 092 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 093 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 094 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 095 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 099 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 100 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 109 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 110 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 112 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 114 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 140 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 141 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 142 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 145 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 146 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 147 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 148 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 149 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 153 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 154 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 157 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 158 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 159 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 163 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 166 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 167 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 168 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 169 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 170 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 171 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 172 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 173 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 174 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 175 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 177 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 178 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 181 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 182 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 184 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 185 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 186 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 187 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 188 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 189 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 190 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 191 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 192 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 193 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 195 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 196 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 197 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 198 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 199 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 200 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 201 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 203 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 204 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 205 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 206 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 207 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 208 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 209 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 210 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 211 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 212 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 217 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 218 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 219 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 221 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 222 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 223 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 224 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 226 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 227 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 228 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 229 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 231 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 232 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 233 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 234 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 235 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 236 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 238 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 239 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 241 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 242 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 243 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 244 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 245 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 994 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 995 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 996 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 997 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 998 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 083 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 084 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 087 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 090 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 092 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 093 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 094 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 095 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 103 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 110 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 112 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 113 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 114 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 140 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 141 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 142 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 143 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 145 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 146 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 147 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 148 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 149 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 153 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 154 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 157 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 158 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 159 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 163 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 166 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 167 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 168 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 169 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 170 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 171 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 172 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 173 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 174 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 175 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 177 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 178 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 181 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 182 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 184 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 185 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 186 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 187 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 188 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 189 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 190 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 191 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 192 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 193 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 195 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 196 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 197 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 198 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 199 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 200 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 201 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 203 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 204 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 205 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 206 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 207 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 208 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 209 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 210 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 211 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 212 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 217 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 218 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 219 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 221 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 222 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 223 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 224 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 226 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 227 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 228 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 229 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 231 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 232 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 233 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 234 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 235 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 236 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 238 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 239 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 241 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 242 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 243 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 244 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 245 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 994 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 995 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 996 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 997 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 998 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 114 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 140 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 141 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 142 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 143 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 145 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 146 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 147 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 148 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 149 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 153 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 154 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 157 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 158 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 159 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 163 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 166 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 167 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 168 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 169 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 170 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 171 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 172 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 173 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 174 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 175 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 177 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 178 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 181 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 182 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 184 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 185 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 186 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 187 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 188 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 189 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 190 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 191 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 192 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 193 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 195 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 196 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 197 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 198 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 199 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 200 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 201 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 203 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 204 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 205 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 206 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 207 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 208 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 209 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 210 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 211 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 212 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 217 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 218 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 219 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 221 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 222 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 223 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 224 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 226 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 227 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 228 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 229 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 231 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 232 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 233 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 234 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 235 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 236 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 238 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 239 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 241 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 242 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 243 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 244 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 245 только граница 246; прочее сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 995 только граница 246; прочее сохранено
<!-- END FROZEN CENSUS -->

## Незаполненные требования:
нет
