# СДАЧА 271 — подготовка PIN-PR без права допуска

Шов: новая scripts/prepare_pin_pr_271.sh (prepare/compare), настоящие Git и Node в отдельных disposable мирах. Reference — честный контроль, НЕ оракул: ожидания rc/JSON/lock/refs/index/config/файлов фиксирует probe.world в памяти до субъекта. LINKS — единственная привязка обманок к различающим входам. Никаких обращений к живым продуктам и сети в постоянной батарее.

## Двери

- Model · bash fixtures/workshop_project/pin_pr_271/red_pin_pr_271.sh --model · 0 · 0
- Stabs · bash fixtures/workshop_project/pin_pr_271/red_pin_pr_271.sh --stabs · 0 · 0
- Stage · bash fixtures/workshop_project/pin_pr_271/red_pin_pr_271.sh --repo . --stage-check · 0 · 0
- Catalog · bash fixtures/workshop_project/pin_pr_271/red_pin_pr_271.sh --catalog · 0 · 0
- Syntax · bash fixtures/workshop_project/pin_pr_271/red_pin_pr_271.sh --sintaksis · 0 · 0
- Parsing-hygiene · bash fixtures/workshop_project/pin_pr_271/parsing_hygiene.sh --model · 0 · 0
- Context · bash fixtures/workshop_project/pin_pr_271/check_context.sh · 0 · 0
- Future-refs · bash fixtures/workshop_project/pin_pr_271/check_context.sh --future-refs · 0 · 0
- Spec · bash scripts/check_spec_ready.sh . contracts/271-pin-pr-podgotovka.md · 0 · 0
- Grammar · bash scripts/check_provodka.sh --grammar . contracts/271-pin-pr-podgotovka.md · 0 · 0
- Threat · bash scripts/check_threat_model.sh . contracts/271-pin-pr-podgotovka.md · 0 · 0
- Precision · bash scripts/check_precision_gate.sh . contracts/271-pin-pr-podgotovka.md · 0 · 0
- Prerequisites · bash scripts/check_predposylki.sh . contracts/271-pin-pr-podgotovka.md · 0 · 0

## Карта классов

- К-01 · чисто · вход: перечисленные двери, verify.py и evidence.json с фактическими rc; pre_critic запускает orchestrator на закоммиченном OBJECT · - · -
- К-02 · чисто · вход: R-1319/V-0785, исходное задание и §Существующее/Frontier; Совет 6 и продуктовый перепин не выполняются · - · -
- К-03 · чисто · вход: immutable census235 в context.json, старые 186/187/188/226/252/256/260 и официальные побайтные проверки не редактируются · - · -
- К-04 · чисто · вход: зоны нового wrapper/module, fixtures и CI, intersections.txt; нет записи в чужие продукты, роли, frozen-тексты и реестры · - · -
- К-05 · чисто · вход: §Приёмочный критерий, явные ДО rc1 и ПОСЛЕ rc0 для одного --repo; raw ДО сохраняет verify.py · - · -
- К-06 · чисто · вход: отсутствующие Git/Node/runtime и таймаут дают NOT_IMPLEMENTED rc2; известное отсутствие production на BASE отдельно даёт RED MISSING_PRODUCTION rc1 · - · -
- К-07 · чисто · вход: --model запускает тот же CLI, настоящий Git переключает ветку, Node даёт канон native JSON.stringify; нет mock допуска · - · -
- К-08 · чисто · вход: LINKS, CONTROL/NAMED_RED/HONEST_NEIGHBOR; version-only не принимается побайтно, push меняет собственный bare-origin, no-op merge виден trace2 · - · -
- К-09 · чисто · вход: каталог CASES, файлы с дополнительными полями/без files, JSON-типы, порядок массива, режим/пути, невалидные метаданные и pinned source не на HEAD · - · -
- К-10 · чисто · вход: полный JSON/rc/stderr, ожидаемый lock, все файлы/refs/HEAD/index/config и remote, настоящие cmd_name; не grep по маркеру успеха · - · -
- К-11 · чисто · вход: независимые expected JSON/lock/байты до субъекта в памяти, hand-worked canonical bytes для DIGEST, неизменяемые commit:path/sha256 источников · - · -
- К-12 · чисто · вход: Git plumbing/trace2, json.loads и структурное сравнение с каноном вместо ручного парсера JSON; стандартные validate_std.sh и node --check · - · -
- К-13 · н/п · вход: команда без secret/credentials, сети и токенов; stdout ограничен полным ожидаемым JSON, stderr точной причиной · - · -
- К-14 · чисто · вход: bytes-identical/json-equivalent/prepare-equivalent-lock/prepare-no-files, пробелы и квадратные скобки в корнях каждого мира · - · -
- К-15 · чисто · вход: verify.py считает литералы CASES/LINKS через AST отдельно от runtime каталога и сверяет census непустой выборки с итогом прогонов · - · -
- К-16 · чисто · вход: §Модель угроз, admission=NOT_EVALUATED, неизменённые официальные двери; hostile same-uid/PATH и доверенность метаданных подготовкой не доказываются · - · -
- К-17 · н/п · вход: станционная CLI, не новая операция продукта; нет изменения writers/isolationKeys/semanticInvariant модели · - · -

## Дельта

Первичная сдача, предыдущего вердикта нет.

## Семантика Stage

Авторская Stage-дверь rc0 только при полном точном ДО-красном наборе из-за отсутствующего production либо при полном зелёном production. При наличии скрипта любой красный случай делает её rc1. Это не CI/done-обход: CI и ПОСЛЕ-приёмка используют обычный --repo . rc0. Сырые --repo . rc1 ДО и --model rc0 предъявляются отдельно в evidence.json; ни один отсутствующий исполняемый production не называется реализованным.

## Воспроизведение

python3 -B fixtures/workshop_project/pin_pr_271/verify.py — последовательный запуск назначенных команд, сохранение полного stdout/stderr/rc/cwd в evidence.json; runtime TMPDIR под собственной tmp/pin271, миры удаляются finally. Контекст не меняется от будущих refs. --future-refs проверяет реальный локальный clone и честный within-snapshot сосед. Доставка включает только контракт и собственную семью; production отсутствует намеренно до implementer.

## Рефлексия процесса для main-журнала

Без номера А и без записи общего журнала из wip: startup снова доставил detached HEAD при уже существующей назначенной ветке. git switch -c отказал; git branch --list показал свободную назначенную ветку на том же BASE; git switch выбрал её без переноса чужих коммитов. Цена: один отказ и одно чтение identity. Источник: сырые выводы вызова Architect271. Класс: неоднозначная инструкция startup; ОТКРЫТО, повтор прецедента 270. Закрытие — однозначно сообщать detached/existing branch во входе; main может дописать журнал только своим main-коммитом.
