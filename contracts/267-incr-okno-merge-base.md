# Контракт 267 — INCR-окно стороннего кеша от merge-base и именованный таймаут legkij

ПРОДУКТ: станция
КЛАСС ЗАДАЧИ: смешанный — контракт и красная батарея; production после freeze пишет implementer.
КЛАСС РИСКА: рисковый — безопасность: меняется граница доверия кешу уставного и зонного барьеров.
АРХИТЕКТУРА: н/п — станционные проверки истории, не новая операция продукта.
КОНТЕКСТ: R-1224 (В-0700, консультант m5630), дословно: «допускаю изменение нормы 083 (в′) новым контрактом через критика — при кеше, не являющемся предком HEAD, база окна = merge-base(кеш, HEAD), если он существует; нет общего предка — полный прогон, как сейчас; плюс таймаут шага legkij с громким именованным отказом. Контракт заводит станция после ленда 259.» Порядок: architect → красные тесты → pre_critic → critic → freeze → implementer.
КОНТЕКСТ: NABLIUDENIA.md Н-449 — сторонний кеш даёт полный charter; HANDOFF.md 20.12, PR #1830 — legkij до ~80 минут. Это прежние измерения, не новый замер этой пачки. BASE=a81157d24c8d29dd0d97f906972304926a6543f0; HANDOFF старее дерева, очередь задаёт kontrol.
СДАЧА: fixtures/workshop_project/incr_merge_base_267/SDACHA.md

ПРЕДПОСЫЛКИ:
- setting GitHub Actions включён; ubuntu-24.04, полная Git-история и теги, Bash, Python 3, GNU timeout, Node/npm.
- setting прежние github.token/permissions/Actions cache доступны; новых secrets, variables, environments и прав не требуется.

## Предмет

Максимально достижимое без изменения 218 сужение: в push/dispatch сторонний кеш даёт charter базу merge-base и независимые per-document диапазоны; зависший legkij-ключ заканчивается именованным rc124. Вердикт защиты не меняется. На событии pull_request charter уже судит отдельное PR-окно и игнорирует кеш; ускорение этого события новой cache-ветвью НЕ обещается. Вопрос о несовпадении исходной боли PR с этим механизмом вынесен в Frontier, не скрыт зелёной toy-приёмкой.

## Существующее

- 083/3 И6 задаёт общую грамматику scripts/lib_incr.sh; строки 174–178 всегда возвращают full при любом ненулевом --is-ancestor. Потребители — scripts/check_charter.sh, scripts/check_zones.sh, scripts/check_ids.sh, scripts/check_protected.sh. scripts/check_contract_frozen.sh не потребляет lib_incr: у него отдельное PR-окно 218. В PR_ACTIVE=1 библиотека уже игнорирует кеш и не продвигает его; это обязательство 218 неизменно.
- 113/1 И2–И3а задаёт first-parent M/D, per-document since и HEAD начала; d7/d8/d9 и гонка уже предъявляют смежные дефекты. Оракул --oracle и компаратор fixtures/ci_gen_083/diff_verdicts_083.sh сохраняются. Новая семья вызывает неизменённые корпуса 113 и настоящий закреплённый oracle, ожидаемые rc/FAIL/cache снимаются в память до субъекта.
- 207 оптимизирует зоны; 217 — пустое окно. Прежний доверенный кеш-предок сохраняется; ранний выход 217 НЕ применяется к новому случаю C впереди H (B=H) до per-document суда. 087/2 И2/И8/И9 задаёт ключи legkij, один run-шаг и замеры; scripts/run_ci_lane.sh:95–103 выполняет bash -c без таймера. registry/ci-steps.tsv:49–54 содержит лёгкие ключи; restore-keys ci-incr-<check>- восстанавливает в том числе другую линию.
- Поиск предшествующей пачки выполнен в contracts, registry/plan.tsv, scripts и fixtures; в этой пачке production не меняется. Удалённый PR-census предшествующей пачки не доказан («no git remotes found»); перед раздачей сверяет orchestrator. Номер 267 выдан id/CONTRACT/267 и учтён в registry/contracts.tsv/plan.tsv.
- Новый каталог повторяет интерфейс семей 264/265, census 235 закрепляет источники@sha256 и исходные ЗОНА-строки в context.json. Сверка читает commit:path, не будущие refs; executable канон — настоящие Git/Bash/timeout, не двойники.

Обещание: ограничить повторный суд без потери FAIL. Наблюдение: rc, множество самостоятельных FAIL-строк, база/число окна, байты кеша, отсутствие исполнения последующего ключа после таймаута. Статика census доказывает только зоны/происхождение, не поведение. Затронуты 083 И6(в′), 113 И3 и 087 runner; остальные frozen-обязательства сохраняются.

## Frontier и граница

B=merge-base(C,H) — кандидат базы, не свидетельство прежнего суда каждого сегодняшнего документа. Для charter-документа f со since=S: при S≤B и отсутствии судимых first-parent M/D f в S..B диапазон ОБЯЗАТЕЛЬНО B..H; иначе только этот документ сохраняет S..H. Законная правка A≤B НЕ переводит весь чек в full: A пересуживается в полном диапазоне, чистый D сужается. При ошибке чтения сертификата диапазон f остаётся полным с прежними fail-closed проверками. Production переиспользует индекс 113, не делает новый log на каждую пару.

Достижимость на реальной истории: `B --design` читает закреплённые commit-ID из design_sources.json, а не будущие refs. На BASE=a81157d24, B=3b8db9877551bca3bf9ad0134171a7208e04171b среди 208 документов с S≤B: 95 сужаемых, 113 сохраняют полный диапазон; ROADMAP имеет 27 судимых M/D в ustav/1..B. Сумма диапазонов 1302392 → 810762; одиночный log 1453410 байт занял 0.225 с в авторском замере. Это census диапазонов/индекса, НЕ живой вердикт и НЕ измерение ускорения всей джобы. Неизменённый d7 по-прежнему ловит V=B; законный AGENTS-префикс также не блокирует окно остальных документов.

Безусловное B..H отвергнуто (амнистирует V=B). Full всего charter при любом M/D отвергнут (выражается в «всегда full» на реальном ROADMAP). Новая граница меняет только НЕ-предка; доверие старому кешу-предку 083 прежнее. Обычный merge-base симметричен; направленность --is-ancestor сохраняется.

Для zones/ids/protected чужой кеш пока НЕ сертификат их отличающейся судимой области: здесь честный полный проход, rc и множество FAIL равны вызову без --incr. Новое безопасное сужение только charter — максимально достижимое разрешённое заданием исправительного круга; новые сертификаты остальных барьеров в предмет не добавляются.

Стоимость: registry/ci-zamery.tsv содержит charter=21с, zones=22с, ids=1с, protected=0с (20 замеров каждого); это исторические тёплые меры, не холодный PR. По коду charter уже O(коммиты+матчи), а не дорогой oracle; zones full повторяет исторические окна контрактов, 207 оптимизирует только incr. Из этих данных НЕ следует, какой ключ дал 25–80 минут. Для фактического pull_request charter до cache-ветви не доходит (218); остальные три новых безопасных сертификатов не имеют. Вопрос orchestrator/владельцу: нужен отдельный предмет PR/zones-профилирования или изменение 218? Без этого исходный PR-SLA не доказан; контракт его не объявляет выполненным.

Таймаут ставится в runner на исполняемый ключ вида legkij. Default 120 секунд живёт только в runner; CI_LEGKIJ_TIMEOUT_SECONDS — положительное целое, документированный runtime-шов лимита, в CI не задаётся. Значение взято как предохранитель, НЕ как измеренный холодный бюджет (его проверяет первый живой прогон). Неверное значение — rc1 LEGKIJ_TIMEOUT_CONFIG до запуска ключа; kill-after=2с ограничивает игнорирующих TERM потомков, включая нормализацию фактической эскалации в rc124. Обычный exit137 не выдаётся за эскалацию. Step-ключи прежние.

## Инварианты

И1. Для читаемого C, не являющегося предком H, при существующем достижимом B charter выбирает базу B, никогда C. Per-document правило Frontier обязательно: изменение одного документа не расширяет остальные диапазоны. Случай H≤C, B=H судится тем же правилом, без ранней зелени 217. Zones/ids/protected на стороннем кеше — полный проход; предок-кеш у всех сохраняет прежнюю семантику.

И2. Нет общего предка, объект C отсутствует/недоступен — громкий полный проход с прежним вердиктом. Нет кеша — прежний полный проход и сеяние. Повреждённая строка — прежний именованный rc1, кеш не меняется. Грамматика из lib_incr не переписывается потребителями.

И3. На той же полной Git-истории новая сторонняя ветвь равна полному суду: rc и множество FAIL. Для charter — --oracle, неизменённые d7/d8/d9; S подменяется B только при S≤B и сертификате Frontier. Глобальное log B..H запрещено. First-parent M/D, добавления/черновики/разрешения/PR-окно прежние. Сужение наблюдается в самостоятельной ok-строке документа с настоящим since и числом коммитов, а не одним объявлением окна.

И4. Только rc0 атомарно записывает H, зафиксированный до чтения истории. Красный/таймаут не продвигает кеш; B и HEAD конца записывать вместо H нельзя. Маркер окна несёт настоящие B/H и N=rev-list --count B..H; full — именованную причину. Одновременные маркеры общего full и окна недопустимы; смешанные диапазоны charter видны per-document.

И5. Истечение лимита legkij-ключа, включая SIGKILL-эскалацию, даёт rc124 и самостоятельную stderr-строку `lane: LEGKIJ_TIMEOUT <key> (<seconds>s)`; поздние ключи не исполняются. Неверный лимит даёт rc1 `lane: LEGKIJ_TIMEOUT_CONFIG <key>` до исполнения ключа. Обычный ненулевой rc проксируется с прежним именем; быстрый честный ключ зелён, тяжёлый step не получает этот лимит. Оба пути runner (обычный и selftest с очищенным GITHUB_EVENT_NAME) ограничены.

И6. Старые батареи не ослабляются. После freeze architect обновляет ожидания чистой сторонней линии charter 083 на per-document окно B, сохраняя дифференциал и ветвь без общего предка; s7 113 и эквивалент 083 предъявляют новую границу доверия и направленность --is-ancestor. Полные проходы других потребителей не меняются. Переписанный эквивалент s7 исполняется уже в новой семье до критика. Конкретные связи обманок и входов — только исполняемая LINKS; контракт замораживает инварианты и rc-команды, не каталог стабов. d7/d8/d9 не переписываются.

Конформность: полная Git-история с действующими ustav/frozen и кешем грамматики 083; нарушение — конформный вход с красным вердиктом. Валидный контрпример = расхождение на таком входе и инвариантность к SHA/именам/значениям при сохранении отношений. Нет snapshot/рантайма/однозначного якоря/непустого каталога — rc2 NOT_IMPLEMENTED, не поимка и не зелень.

## Приёмочный критерий

B = bash fixtures/workshop_project/incr_merge_base_267/red_incr_merge_base_267.sh; команды по одной, nice -n 10, TMPDIR=$PWD/tmp/j, PYTHONDONTWRITEBYTECODE=1. Нужен валидатор shellcheck из ops/server/validators.tsv.

- Дано чистый сторонний кеш с общей базой; когда `bash fixtures/workshop_project/incr_merge_base_267/red_incr_merge_base_267.sh --repo . --case foreign-clean`; ДО rc1 RED foreign-clean WINDOW, ПОСЛЕ rc0, SUBJECT rc0 и per-document since=B/сырой счётчик B..H. Полный суд с одним маркером окна красен.
- `bash fixtures/workshop_project/incr_merge_base_267/red_incr_merge_base_267.sh --repo . --case foreign-clean` → красная: RED foreign-clean
- Дано V=B либо кеш впереди H с V≤H; когда B --model, после реализации B --repo .; тогда SUBJECT rc1/FAIL как oracle, кеш неизменен, документ нарушения пересужен с S. Чистые документы сужены до B. Парный сценарий: нарушение после B — rc1; чистая история — rc0 и кеш=H.
- Дано законная правка AGENTS.md в S..B и чистый ROADMAP.md; когда B --model, после реализации B --repo .; тогда rc0 как oracle, AGENTS остаётся с S, ROADMAP с B и реальным уменьшенным счётчиком. Сосед с нарушением после B даёт rc1. B --design → rc0, непустые narrowable и retained_full на закреплённой реальной истории; census не подменяет поведенческий oracle.
- Дано V≤B стороннего кеша для каждого zones/ids/protected; когда B --model, после реализации B --repo .; тогда полный проход с rc1 и точным множеством FAIL полного чека. Парный чистый вход — полный rc0 и кеш=H. Библиотечная клетка не требует окна у этих потребителей.
- Дано нет общего предка/объекта/кеша, повреждение, предок и боковая заморозка; когда B --model, после реализации B --repo .; тогда каждый свой rc/FAIL/cache по И1–И4. Парный PR_ACTIVE=1 игнорирует даже повреждённый кеш, не печатает incr-маркер и не пишет его (218).
- Дано sleep при лимите 1с; когда B --model, после реализации B --repo .; тогда SUBJECT rc124 LEGKIJ_TIMEOUT, поздний ключ не исполнен. Игнорирующий TERM ключ добивается за лимит+2с (внешний предел пробы 6с). Лимиты 0/-1/abc дают rc1 LEGKIJ_TIMEOUT_CONFIG без запуска. Честные положительные лимиты, в том числе 3с для sleep2, зелены; обычный отказ проксируется с именем, step с задержкой зелён.
- Дано весь каталог; когда B --repo .; ДО rc1, красное множество ровно BEFORE_RED в cases.py; ПОСЛЕ rc0 FAILURES 0. B --repo . --before-implementation ДО rc0 только при полном равенстве множества; это историческая дверь автора, не done-проводка.
- Правило: B --model → rc0 FAILURES 0; B --stabs → rc0 ZHIVYH 0 с честным контролем/соседом каждого предъявления; B --catalog и B --sintaksis → каждая rc0.
- Правило формы: bash fixtures/workshop_project/incr_merge_base_267/check_context.sh; bash scripts/check_spec_ready.sh . contracts/267-incr-okno-merge-base.md; bash scripts/check_provodka.sh --grammar . contracts/267-incr-okno-merge-base.md; bash scripts/check_threat_model.sh . contracts/267-incr-okno-merge-base.md; bash scripts/check_precision_gate.sh . contracts/267-incr-okno-merge-base.md; bash scripts/check_ceilings.sh — каждая rc0.
- Правило сдачи: bash scripts/check_sdacha.sh . contracts/267-incr-okno-merge-base.md --run → rc0; сырые каналы/rc в evidence.json. pre_critic запускает orchestrator. До CI полный check_provodka ожидает неподключённый guard; до done обязателен rc0.
- Дано реализованный носитель с обновлённым s7/ожиданиями старой семьи; когда bash fixtures/_krasnye_083.sh; bash fixtures/_krasnye_113.sh; bash fixtures/_krasnye_087.sh; bash scripts/gen_ci_steps.sh --check; bash scripts/verify_ci_parity.sh; тогда каждая rc0. Исторические эталоны 083 снимает implementer ДО правок и сверяет прежним diff_verdicts_083 после; живой дорогой oracle не запускается авторской батареей.
- Дано CI; когда check:incr-merge-base-267-family-selftest исполняет B --repo ., --model, --stabs, --catalog, --sintaksis, --design и check_context.sh; тогда каждая rc0. Orchestrator вносит собственный step/замер, генерирует CI; прежние строки не редактирует.

## Модель угроз

ЗАЩИЩАЕТ:
- От пропуска судимого префикса при доверии стороннему кешу: безопасная база per-document, настоящий полный оракул до субъекта, отказная граница d7 и честные соседние окна.
- От ложного окна/счётчика и глобального отсечения: реальные Git-топологии и per-document диапазоны; кеш на красном не продвигается.
- От молчаливого зависания лёгкого ключа: реальное истечение таймера, именованный rc124, fail-fast без исполнения последующего ключа.

НЕ ЗАЩИЩАЕТ:
- От злонамеренного валидного кеша-предка, никогда не проверенного: прежняя доверенная граница 083; ловец reviewer и оператор CI.
- От компрометации same-uid, Git/PATH/установки и одновременной лжи субъекта с оракулом: закреплённый oracle и независимые судьи, ловец reviewer.
- От недоступности actions/cache, полной/неполной истории и гонки живого HEAD сверх И4: прежние 083/113/218; ловец следующий прогон и исторический дифференциал. Реальная задержка всех шагов джобы остаётся живой мерой 087, не выводится из toy-таймера.
- От задержки pull_request в 25–80 минут: новая cache-ветвь не исполняется у PR-charter (218), а новые сертификаты zones/ids/protected не выдумываются; ловец orchestrator — отдельное решение по вопросу Frontier и живой per-key CI-замер до заявления об ускорении PR.

## Проводка и раздача

ПРОВОДКА:
- guard=fixtures/workshop_project/incr_merge_base_267/red_incr_merge_base_267.sh

ПРОВОДКА-ЭНФОРСМЕНТ: изменение существующей cache-ветви и runner; новых норм ролей нет. До CI потребитель — приёмка, это черновик, не разрешение done.

## Зоны

ЗОНА architect: contracts/267-incr-okno-merge-base.md fixtures/workshop_project/incr_merge_base_267/ fixtures/ci_gen_083/red_ci_a_083.sh fixtures/charter_fast_113/
ЗОНА implementer: scripts/lib_incr.sh scripts/check_charter.sh scripts/check_zones.sh scripts/check_ids.sh scripts/check_protected.sh scripts/run_ci_lane.sh
ЗОНА orchestrator: registry/ci-steps.tsv registry/ci-zamery.tsv .github/workflows/ci.yml
ЗОНА critic: verdicts/critic/
ЗОНА adversary: verdicts/adversary/
ЗОНА reviewer: verdicts/review/

Сейчас architect пишет только контракт и новый каталог. Старые семьи — отдельная author-пачка после freeze; production — implementer после freeze, затем CI orchestrator → adversary → reviewer → main/done. Замороженные тексты 083/113 не редактируются этой пачкой: их изменение требует owner-строки; R-1224 позволяет новый контракт через critic, но не даёт архитектору права написать эту строку. Ссылка R-1224 обязательна в коммите изменения поведения 083. Файлы старых стабов не являются уставными документами, правятся своим architect в зоне; инварианты сохраняются.

<!-- BEGIN FROZEN CENSUS -->
ПЕРЕСЕЧЕНИЕ architect: contracts/267-incr-okno-merge-base.md — 993 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ architect: fixtures/charter_fast_113/ — 113 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ architect: fixtures/charter_fast_113/ — 217 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ architect: fixtures/ci_gen_083/red_ci_a_083.sh — 083 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/incr_merge_base_267/ — 054 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/incr_merge_base_267/ — 055 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/incr_merge_base_267/ — 105 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_charter.sh — 019 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_charter.sh — 022 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_charter.sh — 065 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_charter.sh — 083 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_charter.sh — 084 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_charter.sh — 086 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_charter.sh — 113 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_charter.sh — 210 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_charter.sh — 217 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_charter.sh — 218 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_charter.sh — 228 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_charter.sh — 236 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_charter.sh — 992 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_ids.sh — 083 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_protected.sh — 039 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_protected.sh — 040 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_protected.sh — 042 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_protected.sh — 046 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_protected.sh — 083 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_protected.sh — 228 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_zones.sh — 002 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_zones.sh — 003 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_zones.sh — 013 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_zones.sh — 016 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_zones.sh — 021 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_zones.sh — 023 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_zones.sh — 031 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_zones.sh — 040 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_zones.sh — 047 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_zones.sh — 049 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_zones.sh — 073 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_zones.sh — 083 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_zones.sh — 086 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_zones.sh — 177 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_zones.sh — 184 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_zones.sh — 207 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_zones.sh — 228 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_zones.sh — 236 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_zones.sh — 241 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_zones.sh — 996 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/lib_incr.sh — 083 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/lib_incr.sh — 217 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/lib_incr.sh — 218 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/run_ci_lane.sh — 083 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/run_ci_lane.sh — 087 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 002 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 003 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 004 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 005 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 006 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 007 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 008 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 011 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 015 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 016 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 020 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 021 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 027 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 036 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 038 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 039 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 040 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 043 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 045 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 057 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 058 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 059 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 060 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 062 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 063 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 070 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 071 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 072 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 078 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 083 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 084 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 087 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 090 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 092 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 093 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 094 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 095 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 099 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 100 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 109 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 110 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 112 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 114 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 140 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 141 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 142 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 145 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 146 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 147 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 148 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 149 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 153 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 154 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 157 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 158 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 159 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 163 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 166 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 167 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 168 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 169 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 170 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 171 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 172 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 173 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 174 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 175 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 177 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 178 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 181 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 182 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 184 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 185 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 186 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 187 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 188 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 189 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 190 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 191 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 192 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 193 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 195 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 196 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 197 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 198 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 199 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 200 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 201 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 203 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 204 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 205 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 206 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 207 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 208 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 209 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 210 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 211 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 212 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 217 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 218 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 219 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 221 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 222 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 223 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 224 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 226 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 227 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 228 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 229 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 231 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 232 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 233 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 234 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 235 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 236 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 238 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 239 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 241 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 242 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 243 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 244 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 245 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 246 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 247 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 248 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 249 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 250 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 251 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 252 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 254 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 255 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 256 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 257 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 258 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 259 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 260 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 261 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 262 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 263 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 264 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 265 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 994 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 995 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 996 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 997 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 998 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 083 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 084 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 087 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 090 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 092 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 093 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 094 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 095 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 103 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 110 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 112 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 113 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 114 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 140 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 141 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 142 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 143 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 145 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 146 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 147 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 148 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 149 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 153 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 154 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 157 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 158 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 159 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 163 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 166 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 167 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 168 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 169 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 170 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 171 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 172 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 173 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 174 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 175 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 177 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 178 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 181 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 182 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 184 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 185 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 186 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 187 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 188 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 189 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 190 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 191 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 192 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 193 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 195 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 196 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 197 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 198 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 199 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 200 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 201 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 203 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 204 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 205 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 206 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 207 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 208 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 209 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 210 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 211 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 212 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 217 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 218 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 219 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 221 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 222 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 223 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 224 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 226 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 227 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 228 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 229 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 231 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 232 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 233 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 234 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 235 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 236 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 238 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 239 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 241 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 242 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 243 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 244 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 245 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 246 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 247 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 248 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 249 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 250 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 251 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 252 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 254 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 255 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 256 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 257 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 258 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 259 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 260 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 261 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 262 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 263 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 264 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 265 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 994 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 995 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 996 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 997 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 998 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 114 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 140 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 141 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 142 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 143 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 145 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 146 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 147 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 148 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 149 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 153 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 154 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 157 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 158 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 159 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 163 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 166 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 167 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 168 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 169 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 170 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 171 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 172 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 173 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 174 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 175 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 177 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 178 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 181 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 182 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 184 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 185 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 186 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 187 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 188 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 189 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 190 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 191 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 192 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 193 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 195 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 196 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 197 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 198 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 199 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 200 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 201 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 203 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 204 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 205 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 206 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 207 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 208 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 209 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 210 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 211 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 212 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 217 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 218 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 219 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 221 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 222 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 223 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 224 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 226 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 227 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 228 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 229 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 231 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 232 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 233 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 234 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 235 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 236 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 238 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 239 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 241 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 242 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 243 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 244 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 245 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 246 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 247 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 248 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 249 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 250 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 251 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 252 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 254 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 255 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 256 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 257 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 258 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 259 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 260 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 261 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 262 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 263 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 264 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 265 только предмет 267; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 995 только предмет 267; остальные обязательства сохранены
<!-- END FROZEN CENSUS -->

## Незаполненные требования:
нет
