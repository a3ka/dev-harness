# Контракт 181 — ремонт дверей сдачи и done (REMONT-DVEREJ-SDACHI-DONE)

ПРОДУКТ: станция
КЛАСС ЗАДАЧИ: кодовый
КЛАСС РИСКА: рисковый — авторизация: расширяется атрибуция ролей и допуск судебного свидетельства; ошибочное исключение скрывает долг потребительской проверки. После реализации adversary → reviewer.
АРХИТЕКТУРА: не применимо — станционные Git-двери, продуктовая модель 188 не объявлена.
СДАЧА: fixtures/workshop_project/remont_dverej_181/SDACHA.md
КОНТЕКСТ: fixtures/workshop_project/remont_dverej_181/source.json — точные исходные frozen-объекты и ЗОНА-строки соседей; читать при сверке совместимости и пересечений.

## КОНТЕКСТ

R-0532, слово владельца через консультанта 04.12.2026 ~18:48Z, дословно: «разрешаю один носитель ремонта дверей сдачи и done: (1) karta_index в scripts/lib_karta_sdachi.sh — из двух блобов одного вызова учитывать поздний, когда оба коммита одного судьи, первая строка и OBJECT совпадают и поздний — потомок раннего, иначе прежний отказ; (2) разбор «вызов=SANKCIJA N» в done_contract.sh как вызов N; (3) атрибуция авторов с суффиксом роли (implementer-b) в check_consumers.sh — способ выбирает architect. v+1 существующего предмета или новый — по разделу «Существующее»; красные клетки, критик, freeze, implementer, ревьюер. Затем check_sdacha 179 и done 218/087 по их собственным условиям; новый отказ — доклад, не новый предмет».

R-0543, решение владельца по 218 (m3823), транскрипция из затравки: done 218 закрывается после этого ремонта по фактическому зелёному PR #1646. Не новое разрешение отключить проверки остальных предметов или переписать чей-либо вердикт.

Боль V-0116: check_sdacha 179 на cb61e2dd4 останавливается на двух blob одного вызова критика (5480c81d4 → 39d6308f5); done 218/087 отказывает VERDICT_ROUND_CONFLICT на SANKCIJA; чужая правка a8c116e9d с автором implementer-b не атрибутируется 218. Это предоставленные измерения станции, не повторно исполненные этой пачкой live done.

## Существующее

Проверено до кода на базе 3b86400f232c57892f9be537f1aef5d93ff28566: поиск contracts/, registry/plan.tsv, scripts/, fixtures/; git branch -a по номерам соседей и 179/218/087; gh pr list --repo a3ka/dev-harness --state all. Отдельного завершённого носителя всех ремонтов не найдено. Ранняя справка затравки отсутствует; она не источник. HANDOFF называет a84e8409e, фактическая база выше — истина дерево.

| Уже существует | Переиспользование и frozen-обязательство |
| --- | --- |
| scripts/lib_karta_sdachi.sh: karta_index, karta_tekst_bloha, karta_faza_puti | Единый индекс для check_sdacha/check_verdict_karta. 193/204: ключ предмет+фаза имени+вызов; reachable HEAD и стороны merge; свои последний FAIL/ссылки. 232: установочный реестр по исходному blob, без переписывания первой строки/OBJECT. |
| scripts/done_contract.sh: _select_round_verdict | 224/231: общий селектор review/adversary, committed config форм; номер/поколение, дубли/повтор полей/даты и поздний FAIL. Боль — token обрезается до первого пробела раньше числовой проверки. |
| scripts/check_consumers.sh: zone_covers, attributed_out; scripts/lib_zones.sh: zones_load | Один читатель зон; сейчас оба сравнения author литеральны. 195: приоритет своего покрытия, чужие путь+диапазон; 038/062/178: покоммитная тронутость, обязательная проба и census, дочитывание потока; 236: сначала окно полномочно принятой истории. |
| fixtures/workshop_project/done_round_compat_231/probe.py и svezhest_verdikta_done_224/probe.py | Переиспользуются построитель настоящих Git-миров, независимая installation с committed policy и полный CLI-оракул done (rc, трубы, annotated tag, HEAD). Не извлечение частного селектора. |
| fixtures/check_consumers/_toy.sh; karta_vyzova_204/probe.py | Прецеденты настоящих путей писателей/маппинга и карт 17 классов. Новая семья не меняет старые фикстуры. |
| frozen 193/3, 204/1, 232/1; 224/2, 231/1, 201/2, 223/1; 038/2, 062/1, 178/1, 195/1, 236/1 | Прочитаны git show frozen/contracts/N/vmax^{commit}:contracts/<file>; source.json сохраняет ref, commit, blob, sha256 и действительные ЗОНА-строки. Пересечения порождены из этого снимка, не из памяти о зонах. |

Новый номер, а не v+1 одной двери: R-0532 объединяет боль разных frozen-цепочек в один носитель; ни 193, ни 224, ни 195 отдельно не владеет всеми результатами. Точечные разрешённые дельты: отказ любой пары разных blob (204, 232) заменяется исключением М1; грамматика вызова 224/231 расширяется Д1; буквальная атрибуция 195 расширяется А1. Остальное сохраняется. В батарее 204 клетки b1-dva-bloba-v-faze, g1-bez-versii-kak-v1 и f4-vedushchie-nuli переходят с безусловного отказа пары blob на М1: при равных авторе, первой строке и OBJECT и строгом потомке принимается поздний; отрицательный сосед по любому условию по-прежнему отказывает. Старые frozen-тексты, вердикты и батарея 204 не переписываются; её прежние ожидания этих клеток не являются регрессией 181.

Известные грабли: Н-39/А-38 — привязки обманок только кодом model.LINKS; Н-71 — зоны с живых frozen; Н-85 — записи абсолютными путями своей isolated-копии; 237 — постоянная батарея имеет собственный Git-мир, не future tags установки как оракул. Процессная рефлексия передаётся в SDACHA для записи оркестратором в main, не отдельным номером из wip.

## Frontier и выбор

1. Три независимых v+1 и временные локальные обходы. Отвергнуто: против слова «один носитель»; сохраняет простой 179/218/087 и требует повторных переносов чужих судебных артефактов.
2. Один новый предмет, изменение существующих точек решения. Выбрано: общий индекс уже централизован, done уже имеет общий селектор, зоны уже читаются один раз. Не нужны второй parser зон, новый реестр разрешений или переподписание вердиктов.

Для суффикса: заранее дописать каждый author в замороженные ЗОНА-строки — отвергнуто, потому что очередной implementer-c снова потребует owner-редактирования истории. Выбран локальный в check_consumers общий предикат равенства author зоне; глобальную семантику check_zones/check_staged он не меняет.

## Инварианты

М1. Внутри прежнего ключа (предмет, фаза из имени, номер вызова) один исходный blob дедуплицируется как прежде. Из двух разных blob допускается поздний, только если introducing-коммиты достижимы из HEAD, имеют буквально одинаковое имя автора Git (%an — станционная identity судьи), их первые строки побайтно равны (байты до первого LF, включая предшествующий CR), в каждом ровно одна самостоятельная OBJECT=<40 lowercase hex> и OBJECT равны, а один коммит — строгий потомок другого. Email, committer, даты, mtime, порядок перечисления и свободная проза фазы не заменяют эти условия. Копирование неизменённого blob merge-коммитом не является новой авторской редакцией. При отсутствии доказательства любого условия — прежний отказ «неоднозначный вызов N»; более двух разных blob не получают нового разрешения этим контрактом.

М2. Поздний blob становится источником и раскрытия ссылок, и последнего FAIL: нельзя только погасить коллизию, оставив ранние блоки. Блоки позднего FAIL должны закрываться в дельте; пустая дельта и закрытие только раннего исчезнувшего блока отказывают по незакрытому позднему блоку. Исчезнувшие ранние блоки не создают ложного долга. Один blob/разные фазы/чужая тема и роль сохраняют прежнюю область. Читатель исторических исключений 232 применяется к выбранному исходному blob прежним способом, не ко всем картам и не по одному номеру.

М3. И5 frozen 204/1 сохраняется: два plumbing-обхода истории, выбор исторических имён фазы до дедупликации blob, без ls-tree по каждому коммиту. Первый git log --full-history -m --no-renames получает имена; --raw вместо голого --name-only несёт также blob, автора и родителей для М1 в том же обходе. Второй rev-list --objects --full-history ограничен выбранными путями. Это обогащение записей первого обхода, не отмена И5; чтение blob через cat-file и точечный merge-base --is-ancestor не обходят каждое дерево.

Д1. В самостоятельном поле вызов= строки СУД добавляется форма SANKCIJA N, где N — тот же канонический положительный ASCII номер до девяти цифр, что в прежней форме N. Это запись номера, не обход согласования имени, поколения, повторов или выбора свежего. Общий путь review/adversary; plain-форма и явная пара используют тот же числовой ключ. Прежние N и N/M и объясняющий хвост после номера остаются допустимыми. Отсутствующий/нулевой/с ведущим нулём/нечисловой номер и конфликт с явным именем сохраняют VERDICT_ROUND_CONFLICT. Формы имён, source config, даты и cap не меняются.

А1. Сначала буквально a==z. Дополнительное совпадение допустимо только когда имя ЗОНА z равно одной из базовых ролей architect, implementer, orchestrator, critic, adversary, reviewer, arbiter, consultant, а a имеет форму z-S; S соответствует ^[A-Za-z0-9][A-Za-z0-9._-]*$. Сравнение z с префиксом a литеральное; данные не становятся regex/glob. Зона implementer-b остаётся только точной identity, не зоной всех implementer. implementer-, implementerX-b и суффикс с / не получают расширенного совпадения. Точное прежнее равенство произвольных имён не запрещается.

А2. Одинаковый предикат применяется к своему покрытию и внешней атрибуции ПОСЛЕ единственного zones_load. Собственное покрытие приоритетно даже при чужой зоне того же пути; путь и ranges frozen/1..done/1 не меняются. Имя автора не даёт освобождения без покрывающего пути и диапазона. Не тронутый писатель сохраняет vacuous rc0; новая собственная правка требует настоящую ПОТРЕБИТЕЛЬ-пробу. Delivery-window 236 не пересчитывается другим механизмом.

Общий результат — разблокированы именно эти допускаемые входы; отрицательный сосед по каждой двери остаётся отказом. Никаких исключений по номерам 179/218/087, SHA боли, имени PR или флагов пропуска в production.

## Проверяемый шов и демаркация

Публичные команды check_sdacha.sh ROOT CONTRACT --run, check_verdict_karta.sh ROOT VERDICT, done_contract.sh CONTRACT REASON ROOT и check_consumers.sh ROOT CONTRACT, не извлечённые приватные функции. Конформные входы — настоящий Git DAG и HEAD-артефакты, прежняя грамматика карт/зон/форм policy с добавлениями М1/Д1/А1. Валидный контрпример: расхождение на таком входе, инвариантное к конкретным SHA/номерам проекта/пути scratch, а не отсутствие runtime.

Ожидания rc/полных stdout и stderr/HEAD/refs/index/файлов снимаются в память до вызова. Модель — только изменённые байты existing scripts в disposable installation; не поставляемая реализация. Фиксированный BASE контрольных носителей назван в probe.py; отсутствующий снимок, неоднозначный якорь, пустой каталог, timeout или runtime возвращают rc2 NOT_IMPLEMENTED. Набор входов и связи мутаций — код, не замороженный перечень клеток. Каждый запрет имеет честный сосед.

## Приёмочный критерий

B = bash fixtures/workshop_project/remont_dverej_181/red_remont_181.sh. Дальнейшие строки — сценарии, не утверждение исполненной зелени.

Дано production до 181; когда B --repo .; тогда rc1 и адресные RED по каждой из трёх дверей (не runtime-ошибка). Дано честный исполняемый контроль; когда B --model; тогда rc0, KRASNYH 0, положительные входы дают rc0, отрицательные — ожидаемый rc1 с полными штатными трубами. Дано адресные обманки; когда B --stabs; тогда rc0, ZHIVYH 0, каждая связанная клетка красна своим наблюдаемым дефектом, сосед остаётся зелёным.

Дано реализованный носитель; когда B --repo .; тогда rc0, KRASNYH 0. Для проверки отдельно каждой двери команда поддерживает --door map|done|consumer. При отказах карты/consumers неизменны HEAD/refs/index/файлы; done создаёт только annotated done на исходном HEAD при успехе и не создаёт его при отказе. Свежий FAIL остаётся отказом обеих ролей.

- `bash fixtures/workshop_project/remont_dverej_181/red_remont_181.sh --repo . --door map` → красная: RED
- `bash fixtures/workshop_project/remont_dverej_181/red_remont_181.sh --repo . --door done` → красная: RED
- `bash fixtures/workshop_project/remont_dverej_181/red_remont_181.sh --repo . --door consumer` → красная: RED

Правило формы: B --catalog и B --sintaksis → rc0; непустой уникальный каталог, compile Python без pycache, bash -n/shellcheck через настоящий validate_std. Правило frozen-контекста: fixtures/workshop_project/remont_dverej_181/context.py → rc0, сохранённые source-объекты и побайтный канон ПЕРЕСЕЧЕНИЕ совпадают. --snapshot/--write — генерация автора до freeze, не CI-команда и не право будущего предмета обойти live precision.

Правило сдачи: bash scripts/check_ceilings.sh .; bash scripts/check_spec_ready.sh . contracts/181-remont-dverej-sdachi-done.md; bash scripts/check_provodka.sh . contracts/181-remont-dverej-sdachi-done.md; bash scripts/check_sdacha.sh . contracts/181-remont-dverej-sdachi-done.md --run; bash scripts/pre_critic.sh contracts/181-remont-dverej-sdachi-done.md → каждый rc0. Пин shellcheck передаётся VALIDATE_STD_SHELLCHECK; средовой отказ не засчитывается предметной краснотой.

Правило проводки после implementer: новый CI-step check:remont-dverej-181-family-selftest исполняет B --repo ., B --stabs, B --sintaksis и context.py; все rc0. Orchestrator вносит собственную строку/замер, генерирует workflow gen_ci_steps.sh --write и проверяет --check rc0. Прежние CI-шаги не удаляются.

## Закрытие живой боли после реализации

Один носитель проходит critic → freeze → implementer → CI → adversary → reviewer. После ленда orchestrator берёт существующий носитель 179 (cb61e2dd4 или его честного DAG-потомка без переподписи критика) и запускает исправленный check_sdacha.sh ROOT contracts/179-*.md --run с настоящим точным именем контракта; ожидается rc0 по собственному листу 179.

Затем штатный done_contract.sh на 218 и 087 с их точными текущими contracts-путями/причиной в соответствующих репозиториях: успех — штатный annotated done при выполнении ИХ собственных условий, а не tag из этой батареи. 218 закрывается по R-0543 на фактическом зелёном PR #1646; это решение сохраняется дословно в передаче orchestrator, не реализуется общей амнистией adversary/CI. Для 087 новый reviewer v2 этой пачкой не подменяется. Если своя дверь отказывает по иному основанию — записать точные команду/rc/причину и сообщить владельцу через orchestrator; автоматического нового предмета, нового суда или ослабления frozen-обязательства нет. Этот контракт не обещает готовности чужого суда.

## Зоны и проводка

ЗОНА architect: contracts/181-remont-dverej-sdachi-done.md fixtures/workshop_project/remont_dverej_181/
ЗОНА implementer: scripts/lib_karta_sdachi.sh scripts/done_contract.sh scripts/check_consumers.sh
ЗОНА orchestrator: registry/ci-steps.tsv registry/ci-zamery.tsv .github/workflows/ci.yml
ЗОНА critic: verdicts/critic/
ЗОНА adversary: verdicts/adversary/
ЗОНА reviewer: verdicts/review/

ПРОВОДКА:
- role=roles/orchestrator.md «До done/тега прогони done_contract.sh; ручной git tag done/… — обход гейта.»
- role=roles/orchestrator.md «Перед спавном критика вместе с `pre_critic` прогони `bash scripts/check_sdacha.sh <корень> <контракт> --run` (rc 0, иначе назад автору без суда); в задание повторного вызова вложи дельта-пакет — прошлый вердикт, дельта-лист, `git diff --stat`; исправительное задание автору давай тем же пакетом, без стартап-чтения; операция предмета `DRAFT` или без схемы в закреплённой модели — сначала `architecture-steward`, критик после сдвига пина; остаток, принятый арбитром, запиши строкой `ОСТАТОК: <предмет>; К-NN; <ловец>`.»

ПРОВОДКА-ЭНФОРСМЕНТ: ремонт существующих role-входов сдачи и done; общий lib вызывается их штатными CLI-потребителями. Реестр CI добавляет orchestrator, прямой вызов новых CLI в hooks не выдумывается. Новая поведенческая норма роли/устава не вводится.

## Потребители и предпосылки

ПОТРЕБИТЕЛЬ scripts/check_spec_ready.sh: bash scripts/check_spec_ready.sh . contracts/181-remont-dverej-sdachi-done.md
замер: `cat scripts/consumers.d/*.tsv | wc -l` = 6 census scripts/consumers.d/*.tsv

ПРЕДПОСЫЛКИ:
- setting Git с merge-base/ls-tree, bash, Python3, jq и стандартные утилиты присутствуют в station CI.
- setting VALIDATE_STD_SHELLCHECK указывает pinned shellcheck v0.11.0; validators.tsv и policy/schema входят в disposable installation.
- setting Для живого done доступны origin/API и реальные свидетельства соответствующего предмета; новых secrets, variables и environments этот ремонт не вводит.

## Модель угроз

ЗАЩИЩАЕТ:
- От ложного отказа допустимой авторской правки карты, неправильного выбора её раннего содержания и обхода коллизии несравнимых/чужих свидетельств.
- От потери номера санкционированного вызова и ложной внешней атрибуции через роль, путь или закрытый диапазон; собственная обязанность проверок сохраняется.

НЕ ЗАЩИЩАЕТ:
- Подделка identity/истории при общем uid, компрометация Git/origin/runtime; cognitive-only, ловцы — изоляция и независимые судьи.
- Содержательная честность вердикта и достаточность ПОТРЕБИТЕЛЬ-пробы; cognitive-only, ловцы — critic/adversary/reviewer, а не совпадение первой строки.
- Другие причины отказа done 218/087, новые разрешения капа/ретраев, кэш карты 239 и orchestration 240; ловец — отчёт orchestrator и адресное решение владельца.

## Пересечения

ПЕРЕСЕЧЕНИЕ architect: contracts/181-remont-dverej-sdachi-done.md — 993 ремонт 181
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/remont_dverej_181/ — 054 ремонт 181
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/remont_dverej_181/ — 055 ремонт 181
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/remont_dverej_181/ — 105 ремонт 181
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_consumers.sh — 038 ремонт 181
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_consumers.sh — 062 ремонт 181
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_consumers.sh — 094 ремонт 181
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_consumers.sh — 178 ремонт 181
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_consumers.sh — 195 ремонт 181
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_consumers.sh — 236 ремонт 181
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 038 ремонт 181
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 094 ремонт 181
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 168 ремонт 181
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 184 ремонт 181
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 187 ремонт 181
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 201 ремонт 181
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 223 ремонт 181
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 224 ремонт 181
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 226 ремонт 181
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 231 ремонт 181
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 236 ремонт 181
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 992 ремонт 181
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 996 ремонт 181
ПЕРЕСЕЧЕНИЕ implementer: scripts/lib_karta_sdachi.sh — 193 ремонт 181
ПЕРЕСЕЧЕНИЕ implementer: scripts/lib_karta_sdachi.sh — 204 ремонт 181
ПЕРЕСЕЧЕНИЕ implementer: scripts/lib_karta_sdachi.sh — 232 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 002 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 003 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 004 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 005 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 006 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 007 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 008 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 011 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 015 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 016 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 020 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 021 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 027 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 036 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 038 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 039 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 040 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 043 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 045 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 057 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 058 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 059 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 060 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 062 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 063 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 070 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 071 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 072 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 078 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 083 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 084 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 087 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 090 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 092 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 093 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 094 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 095 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 099 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 100 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 109 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 110 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 112 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 114 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 140 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 141 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 142 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 145 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 146 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 147 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 148 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 149 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 153 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 154 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 157 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 158 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 159 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 163 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 166 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 167 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 168 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 169 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 170 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 171 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 172 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 173 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 174 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 175 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 177 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 178 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 182 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 184 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 185 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 186 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 187 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 188 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 189 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 190 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 191 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 192 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 193 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 195 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 196 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 197 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 198 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 199 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 200 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 201 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 203 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 204 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 205 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 206 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 207 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 208 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 209 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 210 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 211 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 212 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 217 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 218 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 219 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 221 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 222 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 223 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 224 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 226 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 227 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 228 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 229 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 231 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 232 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 233 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 234 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 235 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 236 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 238 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 994 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 995 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 996 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 997 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 998 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 083 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 084 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 087 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 090 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 092 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 093 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 094 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 095 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 103 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 110 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 112 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 113 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 114 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 140 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 141 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 142 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 143 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 145 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 146 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 147 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 148 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 149 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 153 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 154 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 157 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 158 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 159 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 163 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 166 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 167 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 168 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 169 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 170 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 171 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 172 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 173 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 174 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 175 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 177 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 178 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 182 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 184 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 185 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 186 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 187 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 188 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 189 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 190 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 191 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 192 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 193 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 195 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 196 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 197 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 198 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 199 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 200 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 201 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 203 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 204 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 205 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 206 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 207 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 208 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 209 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 210 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 211 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 212 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 217 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 218 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 219 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 221 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 222 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 223 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 224 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 226 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 227 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 228 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 229 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 231 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 232 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 233 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 234 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 235 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 236 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 238 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 994 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 995 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 996 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 997 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 998 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 114 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 140 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 141 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 142 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 143 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 145 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 146 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 147 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 148 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 149 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 153 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 154 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 157 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 158 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 159 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 163 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 166 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 167 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 168 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 169 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 170 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 171 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 172 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 173 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 174 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 175 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 177 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 178 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 182 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 184 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 185 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 186 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 187 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 188 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 189 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 190 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 191 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 192 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 193 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 195 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 196 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 197 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 198 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 199 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 200 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 201 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 203 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 204 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 205 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 206 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 207 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 208 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 209 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 210 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 211 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 212 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 217 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 218 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 219 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 221 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 222 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 223 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 224 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 226 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 227 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 228 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 229 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 231 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 232 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 233 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 234 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 235 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 236 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 238 ремонт 181
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 995 ремонт 181

## Незаполненные требования:
нет
