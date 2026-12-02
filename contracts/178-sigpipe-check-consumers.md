# Контракт 178 — стабильный census в check_consumers, SIGPIPE-класс

КЛАСС: КОДОВЫЙ — контракт и красная батарея; production меняет implementer после critic/freeze.
КЛАСС РИСКА: обычный — ремонт станционной проверки; прав/ролей БД, авторизации, денег, ПД и юридически значимых действий нет.
РАЗРЕШИЛ-ВЛАДЕЛЕЦ: contracts/178-sigpipe-check-consumers.md — R-0392, 2026-11-30 ~22:55 UTC: «да, открыть узкий предмет: починку нестабильной проверки check_consumers (census, SIGPIPE), вне очереди».

КОНТЕКСТ: `scripts/check_consumers.sh` — действующий CLI и единственный субъект ремонта.
КОНТЕКСТ: `fixtures/workshop_project/potreb_census_sigpipe_178/SDACHA.md` — наблюдения диагностики и исполненные rc.
КОНТЕКСТ: `fixtures/workshop_project/potreb_census_sigpipe_178/source.json` — снимок прочитанных frozen-зон, объекты и декларации пересечений.

## Существующее

Сверено на B=`d77bdea2e0ac2ed612d7e80da853e90624b768e1` (main, резерв id/CONTRACT/178). Каркас оркестратора заменён целиком, номер и слово владельца сохранены.

Дверь уже герметизирует Git/PATH, проверяет маппинг файл-на-пару, вычисляет покоммитное окно, исключает чужие ленды/owner и атрибутирует зоны через lib_zones (038/062/195). Пробы потребителей исполняются до census; отсутствие маппинга на frozen-теге означает первое создание регистратора. `fixtures/check_consumers/red_C5_zamer_mapping_net.sh` уже проверяет отказ без census. Нового парсера этих механизмов нет.

Обещание: совпадение census в любой позиции конформного тела больше не становится отсутствием из-за раннего закрытия reader; большой непустой ls-tree больше не отключает обязательность census. Наблюдение — rc настоящего CLI и дельта выполненных потребительских проб, не точный текст всего stdout. Frozen-обязательства сохраняются: грамматика 038 и C5, окно 062, зонная атрибуция 195; неизвестная граница окна остаётся именованным отказом.

Диагностика ДО проектирования реализации: на теле 1 056 857 байт, census в середине, исходная операция printf|grep дала PIPESTATUS `141 0` в 20/20 проб; ls-tree|grep-q большого настоящего дерева — `141 0` в 20/20. Полный CLI на первом входе дал rc1 в 20/20, выполнив 20/20 потребительских проб; большой ls-tree без census дал ошибочный rc0. Это два наблюдаемых проявления одного класса раннего закрытия трубы: ложный отказ и fail-open.

Связь с прежним Crit168b НЕ объявляется доказанной: переданный замер 33 026 байт относится к его кандидату; на B контракт 168 имеет 28 359 байт, 229 — 54 478. На их неизменённых телах исходная census-операция дала PIPESTATUS `0 1` в 20/20 у каждого (совпадения нет, SIGPIPE не наблюдался). Это не повтор ошибки судьи и не основание объявлять его окружение исправленным.

Замер зон читает высшие frozen-блобы по Git, а не текущую прозу: для scripts/check_consumers.sh найдены 038/062/094/195/236. Числа 116/140/234 из входного задания не подставляются вместо фактических ЗОНА-строк. Полный снимок, включая широкие зоны fixtures/ и CI, хранится в source.json; context.py проверяет объекты и полноту деклараций.

## Предмет и инварианты

Один результат: устранить SIGPIPE-инверсию двух census-предикатов в scripts/check_consumers.sh без изменения разрешённых/запрещённых входов.

1. При непустом старом маппинге и затронутом писателе валидная census-строка принимается в начале, середине и конце тела независимо от размера и планирования producer/reader. Отсутствующая или неконформная строка даёт rc1 «замер маппинга отсутствует».
2. Непустой вывод настоящего ls-tree старого маппинга не может стать пустым из-за grep -q/SIGPIPE; census на таком дереве обязателен. Пустое старое дерево регистратора сохраняет исключение, пустое окно сохраняет vacuous rc0.
3. Не отключать pipefail, не гасить ошибку целого конвейера через `|| true`, не трактовать 141 как успех глобально. Предпочтительны уже применяемые паттерны: вход grep без трубы либо reader, дочитывающий поток. Модель — различающий честный контроль, НЕ предписание побайтового переноса.
4. Маппинг, обязательность/исполнение ПОТРЕБИТЕЛЬ-проб, порядок диагностики, ограничения окна и атрибуция не меняются. Никаких новых лимитов размера, таймаутов, ретраев, общего ремонта /tmp или прочих grep-пайплайнов.

## Проверяемый шов и батарея

W = `bash fixtures/workshop_project/potreb_census_sigpipe_178/red_potreb_census_sigpipe_178.sh`.
Шов согласован заданием: настоящий `bash scripts/check_consumers.sh ROOT CONTRACT` в одноразовых Git-мирах. Копируется субъект выбранного --repo; соседние библиотеки и существующий C5 извлекаются из B. Ни fakegit/fakegrep, ни сеть в предметных клетках не используются. Модель и мутации строятся из неизменяемого Git-объекта B, поэтому реализованный production не подменит эталон после cutover.

Основной каталог: 11 клеток; large-start и large-middle выполняют по 20 вызовов на одном мире с задержками между вызовами 0/1/2 мс; остальные — по одному. В large-start census — буквально первая строка, ПОТРЕБИТЕЛЬ-проба идёт после тела. Оси: большое/малое тело, начало/середина/конец, census валиден/нет/неконформен, большое дерево маппинга, пустое окно, первичный регистратор, недоступная граница окна. Все ожидания сняты в память до вызова. Счётчик calls проверяется дельтой; формат всего сообщения не заморожен, для отказа сверяется именованная причина.

Демаркация: конформный вход — обычный Git-репозиторий с настоящими писателями-минимумами, три корректные TSV-пары с существующими путями, живой frozen-тег и отдельный коммит правки. Текстовые абзацы до/после census не ограничены размером; вложенные tracked-файлы в consumers.d не являются maxdepth-1 *.tsv и не меняют грамматику пар. Валидный контрпример должен сохранять эту грамматику и расходиться с инвариантом независимо от конкретных имён/чисел. Повреждённая ref — отдельная негативная клетка, не конформный положительный мир.

Связи мутаций, различающих входов и честных контролей находятся только в LINKS/probe.py. --stabs не читает живой production: адресные мутации, существующий C5 и две честные эквивалентные реализации (here-string и полное дочитывание) исполняются на одинаковых входах. Формат bash судит штатный pinned validate_std, Python — compile, не самописные предикаты.

## Приёмка

Все команды запускаются последовательно, TMPDIR — внутри собственной копии; env GIT_AUTHOR/COMMITTER_* сняты. Для синтаксиса установлен shellcheck по ops/server/validators.tsv через VALIDATE_STD_SHELLCHECK. Ошибка среды/неуникального якоря батареи → rc2 INFRASTRUCTURE, не красная клетка. Ненулевая выборка обязательна.

### До реализации (красное сейчас)

Дано B; `W --repo .` → rc1, 11 клеток, 3 красные: large-start, large-middle и tree-required. `W --diagnose` → rc0 означает воспроизведённые отказы исходного B, а не работоспособность production; сырой PIPESTATUS и частоты печатаются командой.

### После реализации и честный контроль

Дано C; `W --repo .` → rc0, 11 клеток, 0 красных; large-start и large-middle: все 20 rc0, calls_delta=20 у каждой. Дано авторская пачка; `W --model` → rc0 с теми же ожиданиями.

Дано авторская пачка; `W --stabs` → rc0: адресные дефекты различимы, честные контроли зелены; существующий C5 принимает честный субъект и отказывает субъекту без census. Набор и привязки — исполняемый каталог, не frozen-перечень будущих клеток.

Дано авторская пачка; `W --first-line` → rc0: настоящий `W --repo` на мутанте критика (полное чтение с пропуском первой строки) даёт rc1, красна ровно large-start; соседняя эквивалентная мутация различима на той же клетке, середина/конец зелены. Честные here-string/full-drain в --stabs принимают все три позиции.

Дано авторская пачка либо C; `W --catalog` → rc0, непустой каталог; `W --sintaksis` → rc0; `W --regression` → rc0: четыре положительных/отрицательных входа на полных текстах 168/229 с census в конце плюс прежний C5. На больших серединных входах стабильность судит основная клетка, а не этот регресс. `W --regression --model` → rc0 для честного контроля.

Дано кандидат; `fixtures/workshop_project/potreb_census_sigpipe_178/context.py` и та же команда `--live` → rc0; `bash scripts/check_precision_gate.sh . contracts/178-sigpipe-check-consumers.md`, `bash scripts/check_spec_ready.sh . contracts/178-sigpipe-check-consumers.md`, `bash scripts/check_provodka.sh . contracts/178-sigpipe-check-consumers.md` → rc0.

Дано кандидат; `bash scripts/pre_critic.sh --repo . contracts/178-sigpipe-check-consumers.md` и `bash scripts/check_sdacha.sh . contracts/178-sigpipe-check-consumers.md --run` → rc0; лист несёт фактические частоты стабильности ≥20.

Дано реализованный C; оркестратор подключает новый шаг CI с --catalog/--sintaksis/--repo/--model/--stabs и исполняет эти команды до ленда; registry/ci-zamery.tsv получает настоящий замер, gen_ci_steps.sh --write/--check → rc0. Чужие шаги не меняются. Проводку с --model вместо --repo после реализации не принимать.

## Потребители и census

check_consumers.sh сейчас не зарегистрирован как writer в consumers.d; его вызовы freeze/pre_critic/sdacha не переписываются. Строки ниже дают потребителям предметную пробу без запуска опасных станционных батарей. Саму freeze/done-команду в disposable-мире они не подменяют.

ПОТРЕБИТЕЛЬ scripts/freeze_contract.sh: bash fixtures/workshop_project/potreb_census_sigpipe_178/red_potreb_census_sigpipe_178.sh --regression
ПОТРЕБИТЕЛЬ scripts/pre_critic.sh: bash fixtures/workshop_project/potreb_census_sigpipe_178/red_potreb_census_sigpipe_178.sh --catalog
ПОТРЕБИТЕЛЬ scripts/check_sdacha.sh: bash fixtures/workshop_project/potreb_census_sigpipe_178/red_potreb_census_sigpipe_178.sh --catalog
замер: `cat scripts/consumers.d/*.tsv | wc -l` = 6 census scripts/consumers.d/*.tsv

## Зоны

ЗОНА architect: contracts/178-sigpipe-check-consumers.md fixtures/workshop_project/potreb_census_sigpipe_178/
ЗОНА implementer: scripts/check_consumers.sh fixtures/workshop_project/potreb_census_sigpipe_178/
ЗОНА critic: verdicts/critic/
ЗОНА reviewer: verdicts/review/
ЗОНА orchestrator: registry/ci-steps.tsv registry/ci-zamery.tsv .github/workflows/ci.yml

ПЕРЕСЕЧЕНИЕ architect: contracts/178-sigpipe-check-consumers.md — 993 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/potreb_census_sigpipe_178/ — 054 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/potreb_census_sigpipe_178/ — 055 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ implementer: fixtures/workshop_project/potreb_census_sigpipe_178/ — 105 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_consumers.sh — 038 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_consumers.sh — 062 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_consumers.sh — 094 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_consumers.sh — 195 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_consumers.sh — 236 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 002 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 003 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 004 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 005 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 006 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 007 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 008 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 011 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 015 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 016 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 020 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 021 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 027 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 036 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 038 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 039 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 040 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 043 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 045 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 057 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 058 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 059 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 060 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 062 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 063 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 070 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 071 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 072 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 078 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 083 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 084 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 087 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 090 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 092 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 093 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 094 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 095 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 099 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 100 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 109 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 110 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 112 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 114 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 996 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 083 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 084 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 087 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 090 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 092 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 093 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 094 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 095 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 103 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 110 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 112 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 113 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 114 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 994 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 996 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 997 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 998 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 114 только устранение SIGPIPE 178; чужие инварианты и CI-строки сохранены

## Модель угроз

ЗАЩИЩАЕТ:
- от SIGPIPE-ложного отсутствия при найденной census-строке и от выключения census большим ls-tree; реальные трубы и CLI, повторяемая предметная клетка;
- от лечения удалением обязательной проверки: отрицательные входы и прежний C5, честные эквиваленты остаются зелёными;
- от пусто-зелёной батареи и ложных счётчиков: фиксированный непустой каталог, rc и дельта потребительских вызовов до/после;
- от дрейфа модели после реализации: исходник B читается по полному Git SHA до запуска кандидата.

НЕ ЗАЩИЩАЕТ:
- от всех источников нестабильности прежнего Crit168b: исходный кандидат/окружение судьи не воспроизведены; ловец — оркестратор повторяет его дверь после реализации и отдельно маршрутизирует остаток;
- от гонок общих /tmp, сети/fetch и порчи окружения вне существующей герметизации; ловец — изолированный scratch и отдельная диагностика при новом наблюдении;
- от злонамеренного субъекта с тем же uid, читающего/переписывающего проверяющего; ловец — независимый critic/reviewer и pinned CI;
- от новых ошибок за пределами двух названных census-предикатов; ловец — прежние семьи 038/062/195 и reviewer. Дополнительный ремонт требует отдельного предмета.

## Проводка

ПРОВОДКА:
- guard=scripts/check_consumers.sh

ПРОВОДКА-ЭНФОРСМЕНТ: чистая починка существующего check_consumers; общая поведенческая норма не меняется. Роль закрытия и freeze уже вызывают дверь. Батарею подключает orchestrator в существующий CI через свои registry-строки; чужие consumers.d и роли read-only.
## Сдача


СДАЧА: fixtures/workshop_project/potreb_census_sigpipe_178/SDACHA.md

## Предпосылки

ПРЕДПОСЫЛКИ:
- setting новый шаг check:potreb-census-sigpipe-178-family-selftest в registry/ci-steps.tsv, его замер в registry/ci-zamery.tsv и генерация .github/workflows/ci.yml — orchestrator после реализации
- setting pinned shellcheck 0.11.0 по ops/server/validators.tsv для --sintaksis; иных secrets, variables, environments и settings нет

## Незаполненные требования:
нет

