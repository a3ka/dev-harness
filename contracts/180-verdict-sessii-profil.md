# Контракт 180 — verdict_sessii читает каталог вердиктов профиля проекта

КЛАСС ЗАДАЧИ: кодовый — контракт и красная батарея одной пачкой; production меняет implementer после freeze.
КЛАСС РИСКА: обычный — учёт кругов судей; права/роли БД, авторизация продукта, деньги, ПД/health и юридически значимые действия не меняются. Класс утверждён V-0081/R-0479.
ПРОДУКТ: станция
АРХИТЕКТУРА: н/п — ремонт существующей станционной двери, продуктовая модель 188 не объявлена.
КОНТЕКСТ: слово владельца V-0081, R-0479 от 02.12.2026: предмет «дефект двери verdict_sessii» утверждён, класс обычный, красные тесты; architect — контракт/клетки, implementer — scripts/zamok_predmeta.sh и необходимые фикстуры. Источник боли — письмо inbox-agent-1802, разбор консультанта m3670, Н-548 в затравке c2478996f; полное входное задание zadanie-vsessii-arch-ready.md и Н-5XB nabl-new.md прочитаны. sourceCanon не объявлен.
КОНТЕКСТ: обещание — расположение доказанного вердикта определяется профилем владельца --repo, а не станционной константой. Наблюдение — настоящий --osvobodit, rc/stdout/stderr, append-only RELEASE и последующий --sudit того же OBJECT. Поведенческое доказательство; статический поиск сам по себе не доказывает классификацию или расход круга. Frozen 167/233/229, D9/D11/208 и прочие защиты сохраняются.
СДАЧА: fixtures/workshop_project/verdict_sessii_profil_180/SDACHA.md

## Боль и диагноз

По письму агента проекта корневой pathspec даёт 0 коммитов, профильный `.harness/verdicts/critic/` — 103; Critic153B/C получили obryv_bez_verdikta, хотя вердикт d27c724b опубликован. Это входные свидетельства, не повторно выполненный нами census истории проекта. Цена — оплаченный содержательный суд не расходует D11, допускается лишний повтор, доказанный БЛОК-СРЕДЫ не распознаётся. Ложный accept этим диагнозом не утверждается.

В базе c2478996f5c7210ba3307e5e31ee75dbdc288d7f scripts/zamok_predmeta.sh:1882,1903–1904 зашивает `verdicts/` ТРИЖДЫ: фильтр имени, diff-tree, log. Исправление только одного места сохраняет дефект. Битый профиль нельзя считать отсутствующим: это неизвестный каталог, а не доказанный обрыв.

## Существующее

- scripts/zamok_predmeta.sh:581–615 уже даёт profile_paths (через NEXT_ID_LIB/project_paths_resolve) и трёхзначный profil_sostoyanie: нет записи / файл / неудостоверенная запись. :618–641 использует их для workflowPaths.registry/contracts. Переиспользовать этот путь; второй резолвер не нужен.
- scripts/next_id.sh:339–495 — общий project_paths_resolve; :350–371 legacy при отсутствии файла, :391 настоящий profile_resolver, :427–478 проверка путей/выдача verdicts. Сам [ ! -f ] у legacy не различает каталог/висячую ссылку; поэтому сначала существующий profil_sostoyanie, как reestr_put. scripts/profile_resolver.sh:128–134,175–178 задаёт обязательные поля, слияние repo/defaults, проверку значений и слоя проекта. Каталог — данные workflowPaths.verdicts, не догадка по дереву.
- scripts/freeze_contract.sh:121–131 и scripts/done_contract.sh:447–480 читают профильные verdicts через общий project_paths_resolve. scripts/pre_critic.sh:199–234 профиль-осведомлён для registry (не отдельный читатель verdicts). scripts/pre_judge.sh:74–76 делегирует setup в judges_policy.py, но обычный verdict-путь проверяет как путь внутри --repo, без собственного workflowPaths.verdicts-фильтра; scripts/judge_gate.sh:37–38,56–72 принимает явный файл и пишет станционный registry/candidates.tsv, профильный каталог не резолвит. Не приписывать этим дверям несуществующий общий поиск вердиктов.
- scripts/zamok_predmeta.sh:1869–1906 уже проверяет автора Git-коммита, роль→каталог (critic-sol→critic, reviewer→review), первую строку, точную OBJECT и буквальные поля СУД. :1948–1982 синхронизирует refs и освобождает; :1263–1279 считает START/RELEASE, :1595–1602 ограничивает повтор того же OBJECT. Эти механизмы дорабатываются, не заменяются.
- 167 §Предмет п.2 ввёл доказанный коммит и незачёт обрыва; 233 И1–И4 сохранил старую форму и добавил `contracts-NNN-impl-v[0-9]*.md`; суффикс `-vyzovN` уже входит в прежний glob. config/done_forms.json:4–8 задаёт более широкий канон done, не является новым парсером verdict_sessii: 180 не расширяет и не ужесточает язык имён. 229 Г-2 добавил БЛОК-СРЕДЫ с СРЕДА-КОМАНДА/СРЕДА-RC, Г-3 — технические повторы; judges_policy.py:66–94 берёт политику, не каталог вердикта.
- fixtures/workshop_project/odin_agent_140/probe.py:109–129,206–216,257–273 уже строит настоящий Git-мир, журнал и START/holder; переиспользуется Mir из закреплённого снимка. Семьи obryv_167, zamok_impl_names_233, zamok_object_predok_208 и judges_policy_229 проверяют соседние обязательства, но не разрешённый проектный каталог с отдельными приманками и отказом профиля. Их носители не меняются.

## Frontier и выбор

1. **Выбран:** разрешать workflowPaths.verdicts существующим profile_paths/project_paths_resolve для --repo, без профиля — прежний verdicts. Один каталог применяется к имени, diff-tree и log. Закрывает измеренную осечку и не создаёт второго источника пути; ошибка профиля явно rc 2.
2. Любой путь `*/verdicts/<роль>/…` отвергнут: корневая или соседняя приманка стала бы доказательством при другом профиле, расходовала чужой круг. Боль ложного обрыва не разрешает расширить источник доверия.
3. Отдельная квитанция вердикта сессии отвергнута: новый писатель/артефакт вместо уже существующего Git-доказательства; миграция не нужна для исправления каталогов.

Предпосылки выбора решены словом владельца и кодом: новый каталог задаётся профилем, существующая аутентичность неизменна. Новых вопросов политики/повторов этим контрактом не решаем.

## Предмет и инварианты

И1. Единственный источник каталога verdict_sessii — эффективный workflowPaths.verdicts владельца --repo, разрешённый существующим резолвером (repo-слой либо defaults слоя проекта). Без записи профиля — ровно прежний корневой verdicts. Не навязывать `.harness/verdicts`: допустим иной разрешённый путь. HARNESS_PROJECT_LAYER_ROOT и правила резолвера сохраняются.

И2. Только непосредственный каталог роли внутри разрешённого каталога. Путь компонентно точен и чувствителен к регистру; корневой verdicts при проектном профиле, `.harness/verdicts-x`, `x.harness/verdicts`, иной регистр и вложенный дополнительный каталог не источники. Роль critic-sol использует critic, reviewer — review, adversary — adversary. Существующие альтернативные glob имён v/impl-v и их суффиксы сохраняются без переименования файлов.

И3. При неизменных commit/author/роль/сессия/OBJECT/первой строке разрешённый accept или FAIL даёт verdikt_zakommiten; доказанный по 229 БЛОК-СРЕДЫ — внутренний rc 3 и RELEASE blok_sredy; отсутствие доказательства — obryv_bez_verdikta. Файл untracked/staged, чужой номер/автор/роль/сессия/OBJECT и неполный СРЕДА-* не становятся вердиктом. Команды текста вердикта не исполняются. Синхронизация refs до чтения сохраняется; коммит, первоначально доступный только на origin, учитывается после fetch.

И4. Битый, нечитаемый, неудостоверенный профиль или недоступный объявленный слой — rc 2 с самостоятельной диагностикой NOT_IMPLEMENTED. Нет тихого fallback на корневой verdicts, RELEASE или снятия занятия; ранее записанные байты учёта и holder сохраняются, мьютекс решения не остаётся. Внутренний rc 2 verdict_sessii не превращается в «нет коммита» в --osvobodit. Не изменяется политика отказа известного неверного judges.policy; здесь ошибки определения каталога.

И5. После содержательного RELEASE круг того же repoId/subjectId/роли/OBJECT тратится и несогласованный повтор получает прежний OBJECT_UZHE_SUZHEN. После obryv/blok_sredy содержательный круг не тратится: следующий START возможен, но открытый повтор нельзя запускать повторно; технический кап 229 и адресная SANKCIJA 208 не меняются. Мьютексы, TTL, риск, START, изоляция, паузы, публикация и граница OBJECT вне этой узкой правки.

## Батарея и демаркация

W = `bash fixtures/workshop_project/verdict_sessii_profil_180/red_verdict_sessii_profil_180.sh`.

Шов — публичные --osvobodit и --sudit. Настоящие Mir/Git init/commit/bare-origin/fetch, настоящий профильный резолвер и JSONL START/RELEASE. Никаких двойников Git/резолвера, выдуманного результата ledger или модели вместо тестового мира. --model лишь строит честный контроль из закреплённого production c2478996f (sha256 двери в reference.py) с предметной дельтой внутри удаляемого scratch; это не реализация для переноса поверх новой production. Все зависимости контроля — git archive того же снимка, не будущие frozen/refs установки.

Миры создаются в собственной копии под семьёй и удаляются автоматически. Ожидаемые причины, rc и байты начального учёта/holder принадлежат памяти родителя до вызова; диск после вызова — actual. Стабы к ветвям привязывает architect по коду reference.py, НЕ проза контракта; --catalog печатает связи и честного соседа, --stabs предъявляет каждый вход отдельно, после полного честного контроля.

Конформность: CLI/START/holder/журнал по 140, читаемый настоящий Git с локальным bare-origin, пути профиля в грамматике существующего резолвера и непосредственные имена файлов прежних glob. Значения номера, holder, OBJECT и разрешённого каталога не являются оракулом. Есть отдельные отрицательные форматы/ошибки чтения профиля; проверка unreadable запускается настоящим непривилегированным uid, иначе rc 2, не фиктивная зелень. Валидный контрпример = расхождение на таком входе при инвариантности к значениям. Нет инструмента/снимка, неверный якорь, синтаксис, таймаут — именованный NOT_IMPLEMENTED rc 2, не поимка стаба.

## Приёмочный критерий

- Дано текущий production до 180; когда W --repo .; тогда rc 1 с именованными красными клетками проектного источника и его ошибок, legacy/отрицательные аутентичности не регрессируют. После реализации та же команда — rc 0, KRASNYE=0. Нет субъекта — SUBJECT_ABSENT rc 1.
- `bash fixtures/workshop_project/verdict_sessii_profil_180/red_verdict_sessii_profil_180.sh --repo . --case project-accept` → красная: expected=verdikt_zakommiten
- Дано закреплённый честный контроль; когда W --model; тогда rc 0, KRASNYE=0: accept/FAIL, БЛОК-СРЕДЫ и его неполные пары, оба семейства имён/-vyzov/critic-sol/прочие роли, отсутствие профиля, defaults и иной разрешённый каталог, недоступные профили, отдельные соседние пути и дальнейший повтор И5.
- Дано контроль и обманные двери; когда W --stabs; тогда rc 0, ZHIVYH=0: каждая LINK красна своим предъявлением, её честный сосед зелён. W --catalog — rc 0 с непустыми уникальными CELL/LINK; ошибка среды — rc 2, не красная связь.
- Правило синтаксиса; W --sintaksis → rc 0: Python ast.parse, настоящий bash -n контроля и pinned shellcheck/bash -n launcher через scripts/validate_std.sh. Синтаксически негодная мутация не засчитывается за предметный дефект.
- Правило формы до критика; bash scripts/check_spec_ready.sh . contracts/180-verdict-sessii-profil.md; bash scripts/check_provodka.sh --grammar . contracts/180-verdict-sessii-profil.md; bash scripts/check_consumers.sh . contracts/180-verdict-sessii-profil.md; bash scripts/check_sdacha.sh . contracts/180-verdict-sessii-profil.md --run; bash scripts/pre_critic.sh --repo . contracts/180-verdict-sessii-profil.md — каждый rc 0.
- Регресс после implementer, исполняет orchestrator: bash fixtures/workshop_project/zamok_impl_names_233/red_zamok_impl_names_233.sh --repo .; bash fixtures/workshop_project/obryv_167/red_obryv_167.sh --repo .; bash fixtures/workshop_project/zamok_object_predok_208/red_zamok_object_predok_208.sh --repo .; bash fixtures/workshop_project/judges_policy_229/red_judges_policy_229.sh --repo . — каждый rc 0. Чужие ожидания не ослабляются. После реализации и до done также полный check_provodka, rc 0.

ПОТРЕБИТЕЛЬ roles/orchestrator.md: bash fixtures/workshop_project/verdict_sessii_profil_180/red_verdict_sessii_profil_180.sh --model --case project-round-spent
замер: `cat scripts/consumers.d/*.tsv | wc -l` = 6 census scripts/consumers.d/*.tsv

## Зоны и порядок

ЗОНА architect: contracts/180-verdict-sessii-profil.md fixtures/workshop_project/verdict_sessii_profil_180/
ЗОНА implementer: scripts/zamok_predmeta.sh
ЗОНА critic: verdicts/critic/
ЗОНА reviewer: verdicts/review/

ПЕРЕСЕЧЕНИЕ architect: contracts/180-verdict-sessii-profil.md — 993 только новый контракт станции
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/verdict_sessii_profil_180/ — 054 только новая семья
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/verdict_sessii_profil_180/ — 055 только новая семья
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 140 только разрешённый источник вердикта; владение/изоляция/TTL/атомарность прежние
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 152 только поиск вердикта, OOM/жизнь сессий прежние
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 154 мёртвый предшественник, заменён 229; census путей, не новая норма
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 167 профильный путь для прежнего доказательства коммита, не новое доказательство
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 171 классификация находок не меняется
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 199 только источник вердикта, isolated/привязка сдачи прежние
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 208 D9/предковость/публикация и санкция повтора прежние
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 211 риск/bootstrap прежние
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 229 сохраняются Г-2/Г-3/Г-4 и ошибка известной политики; каталог не читается из judges.policy
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 233 прежние альтернативные glob имён и аутентичность неизменны
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 234 источник конфигурации не переписывается, второй резолвер не вводится
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 235 закрытые предметы и допуск spawn не меняются

Перечень пересечений получен git grep по ЗОНА contracts/ базы; одноимённый production-файл orchestrator выдаёт последовательно, сохраняя уже принятые соседние дельты. Architect production не меняет; fixtures исполнителя при необходимости — только эта же семья по отдельной раздаче, не чужие батареи. Порядок: architect → двери → critic → freeze → implementer → W --repo/регресс → reviewer → done. Существующая роль orchestrator потребляет --osvobodit и rc-команды этой приёмки; новые реестры/CI-workflow/секреты/variables/environments контракт не вводит.

## Модель угроз

ЗАЩИЩАЕТ:
- От незачёта доказанного проектного вердикта и потери расхода D11 из-за станционного каталога: наблюдается настоящий RELEASE и последующий запрос START.
- От признания соседнего/корневого/неподлинного файла при разрешённом другом каталоге: точный источник плюс прежняя Git-аутентичность, отдельные негативные пары.
- От объявления ошибки профиля доказанным отсутствием вердикта: NOT_IMPLEMENTED без RELEASE/снятия занятия.

НЕ ЗАЩИЩАЕТ:
- От злонамеренного Git/PATH/общего uid, подделки Git-author или одновременной правки памяти проверки: прежний доверенный периметр; ловцы isolated, origin/CI и независимый reviewer.
- От иных дефектов истории merge/языка имён/разрешения OBJECT и содержательной оценки вердикта: отдельные предметы; ловцы 167/208/229/233 и reviewer. 180 не меняет object_kandidata/verdikt_put.
- От отсутствия фактической проектной истории в этой копии: числа письма не наш повторный замер; ловец orchestrator на rollout. Синтетический настоящий Git-мир не объявляется тем проектом.

ПРОВОДКА-ЭНФОРСМЕНТ: ремонт исполнения существующей нормы 167/229 на профильном пути, новой поведенческой нормы нет. Приёмочные команды потребляются orchestrator до reviewer/done; guard — настоящая дверь, не новая роль.
ПРОВОДКА:
- guard=scripts/zamok_predmeta.sh
- role=roles/orchestrator.md «БЛОК-СРЕДЫ и обрыв без закоммиченного вердикта освобождай штатным --osvobodit; круг содержательного суда не тратится, каждый фактический повтор пишет собственный START в тот же журнал, автоповторы ограничены judges.policy по repoId/subjectId/роль/OBJECT, не по имени сессии.»

## Незаполненные требования:
нет
