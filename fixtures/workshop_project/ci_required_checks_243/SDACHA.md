# СДАЧА 243 — ci.requiredChecks

Production не меняется architect. Конструкция и тесты рекомендуемого варианта завершены; смысловая развилка полного старого all-success без объявленного итога названа в Совместимости, это не разрешение владельца. Проверки ниже — исполняемые требования; фактическое свидетельство с raw rc и полными трубами — evidence.txt, записанный acceptance.py.

## Двери

- Catalog · bash fixtures/workshop_project/ci_required_checks_243/red_ci_required_checks_243.sh --catalog · 0 · 0
- Syntax · bash fixtures/workshop_project/ci_required_checks_243/red_ci_required_checks_243.sh --sintaksis · 0 · 0
- Model · bash fixtures/workshop_project/ci_required_checks_243/red_ci_required_checks_243.sh --model · 0 · 0
- Stabs · bash fixtures/workshop_project/ci_required_checks_243/red_ci_required_checks_243.sh --stabs · 0 · 0
- Before · bash fixtures/workshop_project/ci_required_checks_243/red_ci_required_checks_243.sh --repo . · 1 · 1
- Context · fixtures/workshop_project/ci_required_checks_243/context.py · 0 · 0
- Measurement · fixtures/workshop_project/ci_required_checks_243/measure.py · 0 · 0
- Ceilings · bash scripts/check_ceilings.sh . · 0 · 0
- Spec · bash scripts/check_spec_ready.sh . contracts/243-sh5a-ci-required-checks.md · 0 · 0
- Wiring · bash scripts/check_provodka.sh . contracts/243-sh5a-ci-required-checks.md · 0 · 0
- Precision · bash scripts/check_precision_gate.sh . contracts/243-sh5a-ci-required-checks.md · 0 · 0

## Карта классов

- К-01 · чисто · вход: Catalog/Syntax/Context/Ceilings/Spec/Wiring/Precision и check_sdacha --run; pre_critic запускает только orchestrator · - · -
- К-02 · чисто · вход: R-0114 PLAN-DELTA 140–155, только requiredChecks; 087 конфликт не выдан за сохранённый, ТРЕБУЕТСЯ-РЕШЕНИЕ-ВЛАДЕЛЬЦА в Совместимости · - · -
- К-03 · чисто · вход: Существующее; реальные resolver/dokaz/227, токены уже реализованы, новый продуктовый runtime не выдуман · - · -
- К-04 · чисто · вход: context.py/source.json/intersections.txt, frozen commit/blob/sha256; миграция builders назначена implementer, CI назначен orchestrator · - · -
- К-05 · чисто · вход: --repo . ожидает 1 адресным RED; --model и --stabs ожидают 0; production без правки · - · -
- К-06 · чисто · вход: нет snapshot/runtime, timeout, неуникальный якорь, no-op мутация и пустой каталог дают NOT_IMPLEMENTED rc2; модель не объявляет runtime за предмет · - · -
- К-07 · чисто · вход: реальный bash CLI, Git-миры со своим .git/bare, curl stub единственного сетевого шва; --model выполняет future-tags и станционный канон до/после · - · -
- К-08 · чисто · вход: model.LINKS, --stabs; активный/неактивный итог и доказательство различаются адресными негативными входами с честными соседями · - · -
- К-09 · чисто · вход: push/pr, смена имени/repoId, ложный env, latest/foreign-sha/workflow, warning, тип/null/пустота и полный/усечённый API · - · -
- К-10 · чисто · вход: раздельные stdout/stderr/rc, HEAD/refs/индекс/файлы до/после, exact legacy station canonical output · - · -
- К-11 · чисто · вход: literal expected rc, profile in-memory до вызова, pinned installation BASE; источники не переснимаются при постоянной проверке · - · -
- К-12 · чисто · вход: JSON разбирается jq/Python, Python compile, validate_std bash; frozen/пересечения генерируются одним context.py, не ручной перечень · - · -
- К-13 · чисто · вход: clean_env удаляет реальные GH/GITHUB_TOKEN; API-журнал хранит только URL и булев признак синтетического mock-ci243, не секрет · - · -
- К-14 · чисто · вход: допустимые сложные ASCII-имена, отсутствие профиля/ключа, все success и честный сосед каждого стаба; отрицательный event/profile не расширяет разрешённый алфавит · - · -
- К-15 · чисто · вход: --catalog считает CASES/LINKS; context.py считает frozen/пересечения/потребителей, measure.py сверяет report227 независимым executable-token census · - · -
- К-16 · чисто · вход: Модель угроз; общий API/runtime/uid не объявлен доверенно защищённым, default semantics и owner-развилка открыто названы · - · -
- К-17 · н/п · станционный CI-профиль, продуктовая операция/схема/semanticInvariant модели 188 не объявлена · - · -

## Свидетельства и воспроизводимость

acceptance.py запускает команды последовательно с TMPDIR=<копия>/tmp/j и pinned shellcheck, записывает command/expected/raw rc/seconds/stdout/stderr в evidence.txt. Проверку самого check_sdacha он запускает последней, без рекурсии и без pre_critic. Модель/стабы лежат только в семье, не scripts/. ПОСЛЕ для отчёта 227 — честная disposable-модель, production не выдаётся за реализованный.

## Наблюдение процесса

Для записи orchestrator в общий журнал main без А-нумерации в wip: инструкция потребовала одновременно абсолютного сохранения station verdict на всех прежних входах и обязательного event-итога. Старый all-success без legkij законно зелён по 087 И-6, новая обязательность должна его отказать; конфликт нужно назвать до исполнения, а не прикрывать зелёным набором с всегда присутствующим итогом. Цена — дополнительная сверка frozen087 и явный вопрос владельцу вместо скрытой смены смысла; источник — pinned gate, frozen087/2, Совместимость 243. Класс конструкции/раздачи; ОТКРЫТО до слова владельца.

Первый honest-control поймал дефекты только самой модели/проверки: traceback при отказе event и ошибочно латинское profile вместо канонического «профиль» предупреждения; исправлены именованный отказ и точный канон. Первый стаб-пак столкнулся с совпадением имени mutation и cell в scratch: мутации перенесены в отдельный подкаталог. Это не продуктовые находки и не основание ослаблять инварианты. Относительный write был отклонён Н-85, немедленно доложен orchestrator; продолжение тем же write с абсолютным адресом внутри своей изолированной копии, без смены маршрута.

## Фактический результат

| Команда | raw rc | Наблюдение |
| --- | --- | --- |
| B --catalog | 0 | CELLS 46 STABS 20 |
| B --sintaksis | 0 | Python compile и штатный validate_std bash |
| B --model | 0 | CELLS 46 FAILURES 0 |
| B --stabs | 0 | CELLS 46 FAILURES 0; STABS 20 FAILURES 0, все NAMED_RED/HONEST_NEIGHBOR true |
| B --repo . | 1 | CELLS 46 FAILURES 29, адресные RED прежнего production |
| context.py | 0 | FROZEN_SOURCES 135 INTERSECTIONS 327 LEGKIJ_FILES 65 |
| measure.py | 0 | Полный report227 87 строк/20 файлов → 87/20; исполняемые токены legkij 3 → 0 на disposable-модели |
| check_ceilings.sh | 0 | ceilings прошёл |
| check_spec_ready.sh . CONTRACT | 0 | форма и адресное красное предъявлены |
| check_provodka.sh . CONTRACT | 0 | проводка прошла |
| check_precision_gate.sh . CONTRACT | 0 | OK; семья ci_gate объявлена изменяемой |
| check_sdacha.sh . CONTRACT --run | 0 | двери=11 карта=17/17 дельта=0, 129.88 с |

B — red_ci_required_checks_243.sh этой семьи, CONTRACT — contracts/243-sh5a-ci-required-checks.md. Полные command/expected/raw rc/seconds/stdout/stderr — evidence.txt. pre_critic не запускался. Поздние возобновления acceptance.py сохраняют ранние неуспешные попытки, а не переписывают свидетельство задним числом.

Две дополнительные ошибки собственных ворот исправлены до сдачи: первоначальная measurement ошибочно ожидала уменьшения словаря 227, который не содержит legkij; полный include восстановлен добавлением pinned .omp/extensions/.githooks, а смысловая невозможность убывания оформлена решением владельцу, не подменой конфига. Проводка сначала отказала «строка вне грамматики: ПРЕДПОСЫЛКИ:» — добавлена штатная граница раздела «Предпосылки», затем wiring/precision/sdacha rc0. Существующее обязательство не отключалось.
