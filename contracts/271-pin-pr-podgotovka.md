# Контракт 271 — подготовка PIN-PR и отдельный смысловой сигнал

ПРОДУКТ: станция
КЛАСС ЗАДАЧИ: кодовый — контракт и красная батарея; production пишет implementer после freeze.
КЛАСС РИСКА: рисковый — безопасность и целостность закрепления доверенной архитектурной модели, AGENTS.md §5.
АРХИТЕКТУРА: н/п — станционная подготовительная CLI, без новой продуктовой операции или допуска исполнения.
КОНТЕКСТ: F44-9; R-1319 / V-0785 / E8: «Разрешаю автоматизировать подготовку PIN-PR и отдельно сравнивать смысловое содержимое пакета с сохранением полной побайтной проверки официального пина.» BASE=3748a7d41ea7e52811505006455f18645ebff1a4. HANDOFF содержит более ранние main; существующее установлено по дереву BASE, не по его числам.
СДАЧА: fixtures/workshop_project/pin_pr_271/SDACHA.md

ПРЕДПОСЫЛКИ:
- setting Git, Bash, Python 3 с jsonschema и Node.js; pinned shellcheck 0.11.0 для validate_std.sh; локально доступны точные Git-объекты входных SHA.
- setting Корни архитектуры и продукта заданы явно; подготовка требует чистого продукта и новой одноразовой ветки. Сети, новых secrets, variables, environments и полномочий GitHub не требуется.

## Предмет

Новая scripts/prepare_pin_pr_271.sh имеет две независимые операции: детерминированно готовит ветку и незакоммиченный diff architecture.lock.json для заданного снимка; отдельно сравнивает пакет двух точных SHA, показывая одновременно полное побайтное равенство и дополнительное смысловое равенство. Это подготовка, НЕ допуск пина, НЕ создание или слияние PR. Существующие официальные побайтные проверки, включая ревизию/номер пакета, обязательны без изменений. Совет 6 Fable43 (удалить ревизию из закрепляемых байтов), продуктовые перепины и продуктовые seal/rebind/миграции — вне предмета.

## Существующее

- contracts/186-hranitel-arhitektury.md и scripts/check_architecture_pin.sh уже проверяют MERGED, двухродительский merge принятого head, workItem и lock из точного head продуктового PR; 188 требует связанные PR. Это двери допуска, не генератор lock и не побайтный компаратор пакета. 226 задаёт профиль hooks.archBrief; 252 проверяет committed critic/независимых акторов, 260 — защищённый акт L2 и внешний OBJECT. Их полномочия не передаются подготовительной команде.
- scripts/check_architecture_contract.sh, frozen 187/203/226/256 уже потребляют точный pin, snapshotDigest и approval-trust. Их нельзя подменять вычисленным новым digest или смысловым сигналом. push_product.sh и merge_architecture_pr.sh остаются прежними дверями; новые скрипты их не вызывают.
- fixtures/workshop_project/architecture_steward_186/pin_probe.py строит настоящие Git-миры проверки PR-head; это не шов генерации. Семья 270 даёт --repo/--model/--stabs/--catalog/--sintaksis и SDACHA; census235 повторно используется для immutable карты пересечений, parsing_hygiene_battery/lib.sh — для четырёх классов парсинга.
- Поиск выполнен в contracts/, scripts/, fixtures/, registry/plan.tsv, локальных wip refs и gh pr list --state all --search pin. Найденные PR 38/943/1780/1783/1830 относятся к прежним PIN/brief/census, не к автоматизации этой операции. На BASE новых scripts/prepare_pin_pr_271.sh и scripts/lib_pin_pr_271.py нет; существующего генератора не найдено.
- Публикация модели 87c53b7c6d811d67c5e838e55460a05619cf9484: tooling/integration/verify-pin.js проверяет номер snapshot, digest, полный SHA, forward/protected-main и формат workItem; governance/snapshot-candidate/manifest.json несёт snapshotNumber=34, status=APPROVED, approvalStatus=GRANTED и digest. private-ports/manifest.json — format, version=2.6.40, status, casesFile, casesSha256, operations/fingerprint. Исключать что-либо кроме его верхнего version из смыслового сигнала оснований нет.
- Опубликованные исходники Complior-mob/.harness/fixtures/mob_pin_sync_302/{reference,proverka}.cjs показывают продуктовые доставки, trust, seal/rebind и зависимые тесты. Универсальный генератор не вправе переписывать их по догадке; он готовит именно lock и перечисляет files для продуктового ревью. Текущий lock mob включает дополнительные path/files; произвольные extension-поля моделируются отдельным входом, не объявляются фактом продукта.

Обещание: механическая подготовка lock и информационный сигнал сокращают ручные повторения, не меняя официальных условий принятия. Наблюдение: полный JSON/rc, Git refs/HEAD/index/config и файлы продукта, неизменность архитектуры и bare-origin, реальные Git trace2 cmd_name. Frozen 186/187/188/226/252/256/260 и официальные продуктовые побайтные проверки неизменны. Карта источник@sha256 и зон ниже генерируется из immutable BASE; будущие теги не переопределяют оракул.

## Frontier

А. Выбрано: локальная CLI с явной одноразовой веткой, только lock; отдельная операция compare. Измеренная боль задания — ручные перепины снимков №26–№34 и F44 diff a9cb771e → 87c53b7c, где private-ports/manifest.json меняет только 2.6.39 → 2.6.40. Дополнительная конкретная ошибка входа: pin34-candidate.env предлагает COMPLIOR-MOB-300, но опубликованный verifier допускает один буквенный префикс и одно число; текущий lock использует COMPLIOR-300. Фиксированная CLI отделяет механическую подготовку от решений. Длительность и стоимость ручной работы в деньгах не измерены и не утверждаются.

Б. Реальный альтернативный путь: продуктовые адаптеры, генерирующие весь PIN-PR вместе с доставками, trust/seal/rebind и обновлением зависимых evidence. Он покрывает больше ручной работы, но требует разных договоров четырёх продуктов и предметов миграции; один lock-контракт не имеет данных для этой записи. Не выбран; полная продуктовая доставка по-прежнему проверяется прежними дверями.

## Интерфейс и инварианты

И1. `bash scripts/prepare_pin_pr_271.sh prepare ARCH SHA PRODUCT --branch pin/NAME --work-item PREFIX-N` читает Git-объекты SHA, не рабочее дерево архитектуры. SHA — полный строчный [0-9a-f]{40}, разрешимый commit. Ветку задаёт вызывающий; NAME начинается алфавитно-цифровым символом, далее [A-Za-z0-9._/-], и проходит git check-ref-format --branch. PREFIX-N имеет форму [A-Z][A-Z0-9]*-[1-9][0-9]*. Branch уже существует — PIN_BRANCH_EXISTS; dirty tracked/untracked — PIN_DIRTY; неконформный SHA — PIN_SHA; workItem — PIN_WORK_ITEM; branch — PIN_BRANCH. Ни одного изменения до завершения проверок входа.

И2. Исходный lock читается из HEAD продукта. Формат complioros-architecture-pin/1 и repository=a3ka/CompliorOS-architecture обязательны (PIN_LOCK), исходный commit — предок цели (PIN_FORWARD). Цель несёт governance/baseline/approved.json и governance/snapshot-candidate/manifest.json: status APPROVED, approvalStatus GRANTED, положительный целый snapshotNumber, digest канонического snapshot совпадает с manifest.digest; имеющийся snapshot.snapshot совпадает с номером (PIN_APPROVAL). Канон digest — существующий verify-pin.js: рекурсивно сортированные ключи, порядок массивов сохраняется, Node JSON.stringify UTF-8 и SHA-256; Python repr/pretty JSON не канон. Это согласованность метаданных подготовки, не независимое owner-одобрение и не официальная проверка.

И3. Создаётся и выбирается только новая ветка от исходного HEAD продукта; коммит не создаётся, index и config неизменны. В рабочем lock меняются только commit, snapshot, snapshotDigest, status=APPROVED, workItem; если files присутствует, его ТОТ ЖЕ набор ключей получает SHA-256 полных байтов соответствующих файлов цели. Отсутствующий files не добавляется; неизвестные поля, path и остальные данные сохраняются структурно. Никаких записей в другие рабочие файлы, старые ветки, архитектуру, remote, owner-решения/подписи; никаких push/fetch/pull/merge/commit/PR. Выход — один JSON-объект pin-pr-preparation/1 с branch/base/target, changedFiles=[architecture.lock.json], packageFiles=отсортированные исходные files-ключи, admission=NOT_EVALUATED, requiredChecks=[official-pin-bytes, check_architecture_pin.sh, push_product.sh]; rc0. Сериализация lock детерминирована, конкретные пробелы не являются допуском.

И4. `bash scripts/prepare_pin_pr_271.sh compare ARCH OLD_SHA NEW_SHA PACKAGE` читает полные множества tracked файлов Git-поддерева PACKAGE на обоих SHA (имена через NUL), режимы Git и байты. Непустой пакет обязателен на обеих сторонах (PIN_PACKAGE). byteEqual учитывает каждый путь, режим и ВСЕ байты, включая официальный version/номер; добавление, удаление, chmod и один пробел различимы. semanticEqual сравнивает JSON структурно: ключи без порядка, массивы с порядком, типы null/boolean/number/string/array/object различимы. Число сравнивается по ТОЧНОМУ литералу стандартной грамматики JSON, без преобразования в float/Node-number и без ограничения длины/диапазона: знак, цифры, дробная часть и запись экспоненты значимы; -0 ≠ 0, 1 ≠ 1.0 ≠ 1e0, 10e-1 ≠ 1e0, 1e0 ≠ 1E+0. Математическое равенство разных числовых записей не является равенством в этом определении; тот же литерал с иными внешними пробелами/порядком ключей равен. Прочие файлы сравниваются буквально. Единственное исключение — верхнее поле version ТОЧНО tooling/fixtures/private-ports/manifest.json; вложенное version, version другого файла, status, fingerprints, hashes и произвольные дополнительные поля не исключаются. Это закрытый список одной пары путь/JSON Pointer, без пользовательского --ignore и без рекурсивного удаления ключа. Канон digest И2 не меняется.

И5. compare возвращает один JSON pin-package-comparison/1: byteEqual, semanticEqual, changedFiles (отсортированный список побайтных отличий), ignoredFields=[tooling/fixtures/private-ports/manifest.json#/version], admission=NOT_EVALUATED. rc0 ТОЛЬКО byteEqual=true; любое побайтное отличие даёт rc1, в том числе semanticEqual=true. Все сравнения read-only. Семантическое равенство НИКОГДА не разрешает официальный пин и не отменяет красную проверку пакета. Не добавляется ветка обхода в существующие двери.

И6. Структурный ввод — JSON стандартной грамматики, объект lock/manifest, files — объект путей и SHA-256. Повтор ключа/невалидный JSON/недоступный объект или требуемый файл — PIN_INPUT rc1 с пустым stdout и ровно строкой причины в stderr. Root-relative пути — Unicode без управляющих символов, обратного слеша, двоеточия, пустых сегментов, . и ..; абсолютные пути в PACKAGE/files запрещены (PIN_PATH). Корни ARCH/PRODUCT — отдельные явные корни Git; пробелы в абсолютных корнях передаются argv, не shell-строкой. Paths/branch/workItem сравниваются литерально, не regex из untrusted значения; поля хранятся JSON-объектами и argv-массивами, не строками с разделителем. Symlink lock запрещён. Отсутствие runtime/системный сбой — PIN_INFRA rc2, не зелень. Терминаторы SHA и workItem — конец всей строки; диагностик успеха кроме JSON нет.

Конформность: локальные Git-репозитории с доступными commit-объектами, описанной раскладкой snapshot и lock формата 1; произвольные значения, дополнительные JSON-поля и перестановки ключей сохраняют грамматику. Ошибочные входы И1/И2/И6 входят в область отказов. Валидный контрпример — расхождение на таком входе, инвариантное к SHA, именам, номерам и значениям при сохранении отношений. Батарея строит собственные .git и bare-origin; ожидания фиксируются в памяти до субъекта. Стабы и их адреса — исполняемый LINKS, не проза контракта.

## Приёмочный критерий

B = bash fixtures/workshop_project/pin_pr_271/red_pin_pr_271.sh. Команды из корня с PYTHONDONTWRITEBYTECODE=1 и pinned VALIDATE_STD_SHELLCHECK; pre_critic запускает orchestrator. Формат JSON-выхода задаёт result.schema.json; сравнение результата с ожидаемым каноном структурное.

- Дано отсутствие production на BASE; когда `bash fixtures/workshop_project/pin_pr_271/red_pin_pr_271.sh --repo .`; ДО rc1, все клетки RED ровно MISSING_PRODUCTION; ПОСЛЕ реализации та же команда rc0 FAILURES 0.
- Дано отсутствие production ДО реализации; когда `bash fixtures/workshop_project/pin_pr_271/red_pin_pr_271.sh --repo . --case revision-only` → красная: RED revision-only ["MISSING_PRODUCTION"], rc1 батареи. ПОСЛЕ реализации та же команда → GREEN revision-only, rc0 батареи; субъект compare при этом возвращает rc1, byteEqual=false, semanticEqual=true. rc1 субъекта не означает RED батареи; полное побайтное сравнение сохранено.
- Дано честный clean продукт и approved forward snapshot; когда B --model и ПОСЛЕ реализации B --repo .; тогда rc0 батареи: CLI rc0, новая ветка от прежнего HEAD, полный ожидаемый lock, перечисленные files, сохранённые index/config/остальные файлы и remote. Парные случаи dirty/branch/SHA/workItem/approval/digest/ordinal/foreign/path/missing/rollback отказывают rc1 субъекта своим диагнозом без эффекта, что означает GREEN клетки. Более поздний HEAD и грязь архитектуры не подменяют запрошенный SHA.
- Дано равный пакет, revision-only, значимое поле/вложенный version в самом manifest/другой файл, добавление/удаление/режим/порядок массива/JSON-тип, большие целые/экспоненты/-0/разные записи одного математического значения либо эквивалентный JSON по И4; когда B --model и ПОСЛЕ реализации B --repo .; тогда rc0 батареи: субъект различает байты и смысл согласно И4/И5; даже один revision/пробел даёт субъекту rc1 и GREEN клетки. Невалидный JSON, повтор ключа и отсутствующий пакет — именованные отказы субъекта; чтения неизменны.
- Правило: B --model → rc0 FAILURES 0; B --stabs → rc0 ZHIVYH 0 с CONTROL, NAMED_RED, HONEST_NEIGHBOR для каждого стаба.
- Правило: B --catalog → rc0, непустой каталог клеток/стабов; B --sintaksis → rc0, ast.parse, node --check, JSON Schema и validate_std.sh bash (bash -n и pinned shellcheck).
- Правило гигиены: bash fixtures/workshop_project/pin_pr_271/parsing_hygiene.sh --model → rc0, четыре класса общей parsing_hygiene_battery/lib.sh; после реализации та же команда --repo . → rc0.
- Правило формы: bash fixtures/workshop_project/pin_pr_271/check_context.sh → rc0; та же команда --future-refs → rc0, frozen-снимок не зависит от поздней собственной версии или чужого frozen-тега, честный сосед внутри снимка различим.
- Правило формы: bash scripts/check_spec_ready.sh . contracts/271-pin-pr-podgotovka.md → rc0; bash scripts/check_provodka.sh --grammar . contracts/271-pin-pr-podgotovka.md → rc0; bash scripts/check_threat_model.sh . contracts/271-pin-pr-podgotovka.md → rc0; bash scripts/check_precision_gate.sh . contracts/271-pin-pr-podgotovka.md → rc0; bash scripts/check_predposylki.sh . contracts/271-pin-pr-podgotovka.md → rc0.
- Правило сдачи: bash scripts/check_sdacha.sh . contracts/271-pin-pr-podgotovka.md --run → rc0; сырые stdout/stderr/rc — evidence.json. Авторская B --repo . --stage-check даёт rc0 только при полном ДО-красном наборе отсутствующего production либо полном зелёном существующем production; она не CI/done-обход. Основной --repo ПОСЛЕ обязан стать rc0.
- Правило CI: check:pin-pr-271-family-selftest вызывает B --repo ., --model, --stabs, --catalog, --sintaksis, check_context.sh и parsing_hygiene.sh --repo .; после проводки orchestrator gen_ci_steps.sh --check, verify_ci_parity.sh и полный check_provodka → rc0. Только собственный шаг/замер, чужие CI-строки неизменны.

## Модель угроз

ЗАЩИЩАЕТ:
- От подмены строгого сравнения смысловым: самостоятельный byteEqual, полный номер официального пакета в байтах и ненулевой rc при любом отличии, прежние двери не изменяются.
- От записи сверх подготовки: явная новая ветка, сохранение исходных refs/index/config/файлов и bare-origin, отсутствие публикации, коммитов и авторизации; наблюдение настоящим Git trace2.
- От плацебо приёмки: литеральный независимый оракул до субъекта, отдельные миры Git, собственные различающие входы обманок и честные эквивалентные соседи.

НЕ ЗАЩИЩАЕТ:
- От компрометации Git/Node/PATH, malicious процесса того же uid, удаления trace2 или конкурентного изменения репозитория; ловцы изоляция станции, штатные проверки и независимый reviewer.
- От ложного owner-одобрения в метаданных архитектуры, неопубликованной цели и неполной продуктовой доставки: prepare не даёт допуска; ловцы protected-main verifier, approval-trust, полная побайтная продуктовая проверка, check_architecture_pin и прежние PR-двери.
- От автоматического обновления продуктовых trust/seal/rebind/evidence и runtime-смысла изменения; ловцы отдельный продуктовый PIN-PR, critic/adversary/reviewer. Никакого утверждения эквивалентности поведения продукта сигнал compare не делает.

## Проводка

ПРОВОДКА:
- guard=scripts/prepare_pin_pr_271.sh

ПРОВОДКА-ЭНФОРСМЕНТ: новая локальная подготовительная команда и строго информационный компаратор, не новая роль или право. Батарея потребляется приёмкой и SDACHA; orchestrator подключает CI-шаг check:pin-pr-271-family-selftest до done. Открытие PR, официальная проверка и merge остаются только прежним маршрутом.

## Зоны и исполнители

ЗОНА architect: contracts/271-pin-pr-podgotovka.md fixtures/workshop_project/pin_pr_271/
ЗОНА implementer: scripts/prepare_pin_pr_271.sh scripts/lib_pin_pr_271.py
ЗОНА orchestrator: registry/ci-steps.tsv registry/ci-zamery.tsv .github/workflows/ci.yml
ЗОНА critic: verdicts/critic/
ЗОНА adversary: verdicts/adversary/
ЗОНА reviewer: verdicts/review/

Порядок: architect → critic → freeze → implementer (только два новых скрипта) → проводка CI orchestrator → adversary → reviewer → land/done. Производственная реализация, старые батареи и чужие репозитории architect не правит. Проводку с --repo . включают после реализации, не признают ДО-красное зелёным done.

<!-- BEGIN FROZEN CENSUS -->
ПЕРЕСЕЧЕНИЕ architect: contracts/271-pin-pr-podgotovka.md — 993 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/pin_pr_271/ — 054 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/pin_pr_271/ — 055 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/pin_pr_271/ — 105 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 002 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 003 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 004 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 005 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 006 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 007 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 008 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 011 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 015 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 016 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 020 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 021 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 027 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 036 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 038 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 039 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 040 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 043 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 045 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 057 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 058 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 059 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 060 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 062 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 063 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 070 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 071 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 072 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 078 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 083 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 084 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 087 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 090 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 092 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 093 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 094 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 095 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 099 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 100 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 109 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 110 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 112 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 114 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 140 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 141 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 142 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 145 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 146 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 147 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 148 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 149 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 153 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 154 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 157 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 158 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 159 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 163 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 166 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 167 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 168 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 169 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 170 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 171 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 172 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 173 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 174 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 175 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 177 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 178 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 181 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 182 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 184 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 185 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 186 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 187 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 188 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 189 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 190 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 191 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 192 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 193 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 195 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 196 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 197 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 198 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 199 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 200 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 201 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 203 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 204 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 205 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 206 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 207 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 208 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 209 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 210 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 211 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 212 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 217 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 218 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 219 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 221 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 222 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 223 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 224 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 226 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 227 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 228 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 229 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 231 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 232 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 233 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 234 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 235 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 236 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 238 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 239 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 241 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 242 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 243 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 244 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 245 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 246 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 247 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 248 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 249 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 250 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 251 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 252 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 254 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 255 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 256 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 257 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 258 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 259 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 260 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 261 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 262 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 263 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 264 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 265 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 266 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 267 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 268 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 270 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 994 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 995 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 996 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 997 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 998 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 083 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 084 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 087 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 090 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 092 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 093 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 094 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 095 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 103 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 110 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 112 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 113 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 114 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 140 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 141 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 142 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 143 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 145 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 146 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 147 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 148 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 149 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 153 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 154 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 157 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 158 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 159 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 163 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 166 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 167 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 168 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 169 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 170 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 171 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 172 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 173 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 174 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 175 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 177 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 178 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 181 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 182 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 184 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 185 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 186 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 187 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 188 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 189 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 190 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 191 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 192 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 193 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 195 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 196 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 197 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 198 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 199 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 200 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 201 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 203 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 204 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 205 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 206 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 207 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 208 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 209 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 210 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 211 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 212 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 217 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 218 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 219 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 221 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 222 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 223 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 224 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 226 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 227 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 228 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 229 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 231 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 232 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 233 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 234 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 235 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 236 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 238 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 239 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 241 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 242 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 243 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 244 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 245 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 246 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 247 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 248 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 249 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 250 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 251 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 252 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 254 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 255 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 256 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 257 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 258 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 259 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 260 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 261 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 262 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 263 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 264 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 265 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 266 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 267 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 268 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 270 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 994 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 995 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 996 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 997 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 998 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 114 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 140 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 141 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 142 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 143 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 145 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 146 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 147 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 148 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 149 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 153 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 154 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 157 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 158 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 159 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 163 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 166 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 167 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 168 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 169 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 170 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 171 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 172 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 173 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 174 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 175 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 177 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 178 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 181 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 182 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 184 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 185 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 186 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 187 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 188 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 189 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 190 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 191 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 192 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 193 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 195 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 196 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 197 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 198 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 199 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 200 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 201 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 203 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 204 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 205 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 206 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 207 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 208 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 209 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 210 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 211 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 212 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 217 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 218 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 219 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 221 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 222 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 223 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 224 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 226 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 227 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 228 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 229 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 231 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 232 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 233 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 234 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 235 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 236 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 238 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 239 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 241 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 242 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 243 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 244 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 245 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 246 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 247 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 248 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 249 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 250 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 251 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 252 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 254 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 255 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 256 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 257 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 258 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 259 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 260 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 261 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 262 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 263 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 264 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 265 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 266 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 267 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 268 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 270 только предмет 271; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 995 только предмет 271; остальные обязательства сохранены
<!-- END FROZEN CENSUS -->

## Незаполненные требования:
нет
