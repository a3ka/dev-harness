# СДАЧА 253 — ключ кеша карты

Швы: настоящий CLI lib_klass_nahodki.py, вызываемый им API karta_cached, и настоящий zamok_predmeta.sh --sudit. Cold всегда запускает установленный karta171, strace снаружи считает реальные exec; новый OBJECT не замещается историческим OBJECT вердикта. Корпус реальных blob читается с pinned BASE, все независимые full-channel ожидания снимаются в память до кандидата. Собственный Git/state, никаких live refs установки как постоянного оракула.

Существующий индекс ссылок зависит не только от достижимости выбранного ранее blob: новая неоднозначность и поздняя коррекция могут изменить выбор при прежней достижимости. Поэтому модель использует неизменяемый ключ прямой карты и контекстный сертификат ссылочной карты (raw log с introducing provenance, путь/фаза, текущий critic-tree). Состав включает validator wrapper/pins. Это сознательно консервативная конструкция, а не утверждение независимости всех раскрытых карт от HEAD.

## Двери

- Model · bash fixtures/workshop_project/karta_kesh_253/red_karta_kesh_253.sh --model · 0 · 0
- Stabs · bash fixtures/workshop_project/karta_kesh_253/red_karta_kesh_253.sh --stabs · 0 · 0
- Repo-before · bash fixtures/workshop_project/karta_kesh_253/red_karta_kesh_253.sh --repo . · 1 · 1
- Catalog · bash fixtures/workshop_project/karta_kesh_253/red_karta_kesh_253.sh --catalog · 0 · 0
- Syntax · bash fixtures/workshop_project/karta_kesh_253/red_karta_kesh_253.sh --sintaksis · 0 · 0
- Census · fixtures/workshop_project/karta_kesh_253/context.py · 0 · 0
- Spec · bash scripts/check_spec_ready.sh . contracts/253-karta-kesh-kljuch.md · 0 · 0
- Provodka-grammar · bash scripts/check_provodka.sh --grammar . contracts/253-karta-kesh-kljuch.md · 0 · 0

## Карта классов

- К-01 · чисто · вход: verify.py — последовательные env-i команды и сырые rc/каналы в evidence-core и evidence-forms; freeze/done не объявляются · - · -
- К-02 · чисто · вход: task-253-architect, И1–И6, source.json; боль 10+ минут не выдана за новый benchmark · - · -
- К-03 · чисто · вход: адресная замена 239 И2/245 И3/251 И3 запрошена открытым форком, старые несовместимые ожидания перечислены к миграции; слова владельца нет · - · -
- К-04 · чисто · вход: pinned context.json и context.py, явное незамороженное пересечение 251; production/старые семьи автором не меняются · - · -
- К-05 · чисто · вход: каждый инвариант имеет исполняемый сценарий; before rc1 не выдан за after rc0 · - · -
- К-06 · чисто · вход: snapshot/runtime/traceback/ошибка построителя/CLI rc2 → NOT_IMPLEMENTED rc2, не поимка; profile-world имеет настоящий workflow · - · -
- К-07 · чисто · вход: настоящий parser/registry/CLI/--sudit, pinned Git installation, без подмены карты; snapshot индекса read-only во время concurrency · - · -
- К-08 · чисто · вход: build.LINKS, полный честный контроль перед стабами, NAMED_RED по точной причине и честный сосед по имени клетки · - · -
- К-09 · чисто · вход: direct/reference, новая достижимость в обе стороны, correction/ambiguity/phase, positive/negative, новые blob/состав, legacy/corruption/concurrent writers · - · -
- К-10 · чисто · вход: полные rc/stdout/stderr, независимые корпусные ожидания и внешний strace, сохранность HEAD/индекса/карты/ledger · - · -
- К-11 · чисто · вход: truth корпуса на pinned canonical получена до candidate; SHA256 source и frozen census проверяются из committed объектов, не из файлов кандидата · - · -
- К-12 · чисто · вход: карта судится штатным bash-парсером, JSON Schema штатным validate_std, SQLite транзакцией/контрольной суммой; собственного парсера карты/YAML/JSON Schema нет · - · -
- К-13 · н/п · вход: синтетические профиль/ledger/refs, без сети и секретов · - · -
- К-14 · чисто · вход: для инвалидации состава — эквивалентные комментарий/JSON whitespace, честный warm сосед; для ссылочного отказа — достижимый источник; для corruption — целая запись · - · -
- К-15 · чисто · вход: --catalog считает кодовые клетки/стабы, context.py независимо сверяет stabs.tsv/manifest и непустую frozen-выборку; реальный корпус уникален по OID · - · -
- К-16 · чисто · вход: не обещается ускорение cat-file/произвольный wall-clock или аутентичность против того же uid; остатки и ловцы названы в модели угроз · - · -
- К-17 · н/п · вход: продуктовая модель/операции/writers 188 не объявлены, инструмент станции · - · -

## Воспроизведение

python3 -B fixtures/workshop_project/karta_kesh_253/verify.py --core — model/stabs/repo/catalog/syntax/census последовательно в чистом env-i эквиваленте. --forms — check_sdacha --run, полный check_fork_route, pre_critic, сухой done-проводка и source-gate. HOME/TMPDIR только внутри копии; LANG=C.UTF-8, GIT_CEILING_DIRECTORIES=<cwd>/tmp, pinned shellcheck, бюджеты 1800/2700. Сырые результаты не фильтруются: evidence-core.json/txt и evidence-forms.json/txt. Таблица дверей описывает проверяемые ожидания, фактические rc берутся только из этих протоколов.

## Предпосылки и handoff

Открытый форк 253 меняет frozen-обязательство: независимого consultant-свидетельства нельзя написать от architect, а молчание не разрешение. check_fork_route обязан именовать этот блокер до полномочного закрытия; автор не меняет класс на инженерный для получения ложного rc0. Слово владельца, строка плана и ленд 251 нужны до freeze/реализации. CI guard ещё не подключён, красная production до реализации в workflow не проводится; сухой done-проводка может быть красной, это не done.

Implementer удаляет старый ключ/устаревшие code paths в production, сохраняет API фактических потребителей, мигрирует противоречащие ожидания 239/245 (включая модели/стабы и доступ к таблицам кеша), повторяет семью 251 поверх её ленда. Orchestrator проводит собственную CI-строку/замер, adversary → reviewer и живую тёплую spawn-пробу. Автор production не реализует.

## Наблюдение процесса для main-журнала

Без А-номера: в задании требуется одновременно открытый owner-fork и rc0 check_fork_route при запрете ждать/получать ответы. Норма 029 требует независимое свидетельство consultant; авторская самоподпись была бы ложной. Цена — явная предпосылка перед платным судом, не попытки подгонять маршрут; источник task-253-architect и check_fork_route:388–409. Класс процедуры, ОТКРЫТО: orchestrator заказывает независимую классификацию в main. Общий NABLIUDENIA_ARCHITECT.md на wip не правится.

Внутренняя причина первого ложного результата: общий profile-world не материализовал объявленный ci.workflow, а snapshot использовал пишущий git write-tree в concurrent readers. Исправлено настоящим файлом workflow и read-only снимком байтов индекса до субъекта; concurrency по-прежнему проверяет четыре настоящих процесса и PRAGMA integrity_check. Spawn-world также требует установленный config/subject-groups.json; он закреплён вместе с BASE, не подменяет карту.

## Выполненные авторские прогоны

Все результаты ниже получены в последовательном чистом окружении verify.py. Core: rc0, UNEXPECTED 0; repaired forms: rc0, UNEXPECTED 0. Сырые каналы — evidence-core.json/txt и evidence-forms-repaired.json/txt; первые отказы формы сохранены отдельно в evidence-forms.json/txt, не затёрты выдуманным зелёным.

| Команда | Фактический rc | Наблюдение |
|---|---:|---|
| B --model | 0 | CELLS 27 FAILURES 0; корпус 12; четыре concurrent writers; spawn cold 2 / second 0 |
| B --stabs | 0 | STABS 10 ЖИВЫХ 0; каждый NAMED_RED True / HONEST_NEIGHBOR True |
| B --repo . | 1 | CELLS 27 FAILURES 9; warm-object, warm-head, path-alias, tool-validator, legacy239, parallel, corpus, spawn-warm, reference-warm |
| B --catalog | 0 | CELLS 27 STABS 10 |
| B --sintaksis | 0 | SYNTAX 0 |
| context.py | 0 | FROZEN 227 SOURCES 139 INTERSECTIONS 337 CORPUS 12 MISSING 0 EXTRA 0 |
| check_sdacha --run | 0 | лист зелёный, двери 8 / карта 17/17 / дельта 0 |
| pre_critic --repo <cwd> | 0 | КРИТИК: дверь зелёная |
| check_project_sources --repo <cwd> --contract <253> --stage done | 0 | пустые каналы, sourceCanon отсутствует |
| check_fork_route --root . | 1 | наследственный открытый 122-obekt-sborki-utro без независимого свидетельства; собственный 253 также требует полномочного consultant |
| полный check_provodka . <253> | 1 | guard ещё не подключён к hooks/workflows; предусмотренная CI-предпосылка orchestrator после реализации |

Production-before — ожидаемый предметный red, не ошибка среды; остальные 18 клеток production зелены, в том числе обе стороны достижимости, correction/ambiguity/phase, integrity и живые решения. Старый production на них уже корректно холодеет, его нельзя объявлять красным там, где он честен. Девять RED записаны по фактическому выводу, не по предполагаемому числу дефектов.

Сдача авторской конструкции завершена; freeze/done заблокированы названными полномочиями/CI, не скрыты. Полный fork-route rc0 из задания недостижим правкой только авторской зоны: существующий чужой 122 не менять, свидетельство чужой роли не фабриковать. Платный critic автором не вызывался; production/общие журналы не менялись.
