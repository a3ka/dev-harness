# Контракт 177 — режим проекта читает решения владельца установки

КЛАСС ЗАДАЧИ: кодовый — контракт и красные тесты; production после заморозки.
КЛАСС РИСКА: рисковый — безопасность/авторизация: check_zones судит права авторов коммитов; ложное исключение амнистирует чужую запись. Порядок adversary → reviewer.
ПРОДУКТ: станция
АРХИТЕКТУРА: н/п — продуктовой модели 188 нет.
КОНТЕКСТ: R-0330, m3131: вариант (а), в режиме проекта читать также registry/owner-overrides.tsv dev-harness; вариант переноса в .harness/registry проекта снят. План Сѡ1 — consultant/inbox-STANCIJA-1155-228-chinka-plan.txt. Новый номер уже зарезервирован механизмом на базе 51c1c391861e40c05653ea29f2043ef62fdffe0b; frozen-текст 228 не меняется.
КОНТЕКСТ: обещание — станционные разрешения check_zones действуют в своём проекте; наблюдение — rc настоящих API/CLI и точные пары FAIL. И1…И7 228, области/авторы, окна 031/083/207/217/218/992 и профильные пути 996 сохраняются. SourceCanon станции не объявлен.
СДАЧА: fixtures/workshop_project/zony_proektnyj_reestr_177/SDACHA.md

## Существующее

- scripts/lib_owner.sh:1–59 описывает неизменную грамматику шести TAB-полей, закрытые ключи, полный разбор до ответа и буквальное сравнение. :233–315 читает только ROOT/registry/owner-overrides.tsv и кеширует по ROOT; :323–378 — индексированный owner_override_has. Это готовый читатель, не строить второй TSV-парсер.
- scripts/check_zones.sh:254–277 подключает библиотеку и fail-closed stub; :402 валидирует источник до суда; :1436/:1648 передают настоящий путь/автора в mint/process; :1610 — отдельный skip-version. Меняется подключение проектного источника, не эти предметные разрешения.
- Профиль harness.project.json уже имеет repoId; настоящий Git читает неизменный профиль из commit:harness.project.json. В предоставленном клоне Complior-agent у всех семи исторических SHA поле repoId = Complior-agent. Поле записи TSV расширять не требуется: область проекта привязана к профилю внутри уже санкционированного полного SHA.
- fixtures/workshop_project/owner_overrides_228/ уже содержит API/CLI миры, полный разбор, actor/путь, историческую матрицу, self-amnesty и регресс. Её клетки не переписываются; новая семья использует тот же стиль настоящих Git-миров и адресных дельт reference. lib_zones.sh/zones_load — единственный читатель зон; reference.py --context вызывает его, а не второй парсер.
- Пробы Сѡ1 /tmp/dev-harness-verify/zones-probe.sh и zones-cmp.sh сравнивают установленную и stable-двери на живом клоне. Они подходят для итоговой приёмки orchestrator, но не для CI: зависят от внешнего GitHub/установок и перезаписывают общие пути. Новая батарея строит свои миры и поставляет исторические Git-объекты как данные.
- Живой поиск contracts/, registry/plan.tsv, scripts/, fixtures/ и wip refs нашёл 228 и его старые носители, но не готовое решение 177. На старте открыты носители 236 (#1520), 234 (#1519), 087 (#1518), 171 (#1515); новой production-реализации 177 среди них нет. Потребительские маппинги scripts/consumers.d/*.tsv несут шесть строк.
- Дерево уточняет исходное задание: высший локальный frozen 228 — **228/2**, commit f59eb0fb06ef9db67e16167963c65e5521bb850f, а не только 228/1. Оба текста остаются неизменны. reference.py --context читает высшие frozen-блобы через git show frozen/contracts/N/v^{commit}:contracts/… и сверяет весь непустой реестр; список пересечений ниже.

## Предмет и конструкция

Один результат: check_zones при суде профильного проекта использует объединение действительных разрешений из ROOT/registry/owner-overrides.tsv и registry/owner-overrides.tsv **установки, содержащей исполняемую библиотеку**, с привязкой станционной записи к проекту. Новых дверей, реестров и production-скриптов нет (Ш-7). Другие двери не получают проектный fallback.

Выбран repoId, а не абсолютный путь: клоны проекта должны сохранять разрешение. Седьмое TSV-поле/новый ключ отвергнуты: меняли бы замороженную грамматику 228 и требовали миграции данных. Безусловное объединение отвергнуто: трансплантированный SHA/путь мог бы амнистировать другой проект. Явная область = repoId из неизменяемого профиля санкционированного SHA, буквально равный текущему repoId. Никаких списков SHA/имён проектов в production.

## Инварианты

1. Новый opt-in API owner_override_project_init без аргументов после задания ROOT включает дополнительный источник только для check_zones. Дом установки определяется по самой scripts/lib_owner.sh, не cwd, env, origin или workflowPaths проекта. ROOT == дом установки и отсутствие проектного профиля сохраняют прежний локальный режим. Импорт библиотеки остаётся инертным; старые потребители API без opt-in не меняются.
2. Оба подключённых источника целиком валидируются прежним читателем ДО ответа. API: 0 — есть разрешение, 1 — нет, 2 — OWNER_OVERRIDES_INVALID. CLI check_zones переводит ошибку источника в rc 1 с этой самостоятельной диагностикой, как 228. Пустой/отсутствующий источник не разрешает ничего. Совпадение в одном не скрывает битый хвост другого. Дубликат внутри файла остаётся ошибкой; одинаковая запись в разных файлах не ошибка. Одна действительная запись достаточна, приоритет/пересечение разрешений не вводятся.
3. Дополнительный источник разрешает только check_zones/process и check_zones/mint и только при непустом строковом repoId текущего проекта, буквально равном строковому repoId из git show <полный SHA>:harness.project.json. Профиль SHA отсутствует/не читается/не несёт строкового repoId — запись НЕ применяется. Чужой проект, другой регистр, префикс, cwd и имя каталога не дают разрешения. Общий Git/PATH остаётся доверенным; имя repoId — проектная область, не удостоверение владельца.
4. После проектной привязки прежние ключ/SHA/путь/actor/срок 228 судятся без нормализации и расширения. Локальные разрешения не требуют нового исторического профиля; станционные skip-version/charter/protected не импортируются как разрешения проекта. .harness/registry/owner-overrides.tsv не становится источником этого исправления.
5. Кеши разобранных строк/индекса привязаны к обоим корням; проверка исторического repoId кешируется в памяти по SHA в пределах этого контекста. Повторный запрос не перечитывает файл и не запускает Git/jq заново для того же SHA. Никакого дискового индекса и дополнительных Git-команд для каждого пути.
6. Суд зон, mint-провенанс, frozen/PR/full/incr-окна, грамматика owner-санкции и защита самого carrier из 228 сохраняются. Нет разрешения по короткому SHA, только по имени проекта или на весь реестр. Новая owner-строка readiness остаётся отдельным решением владельца, не вставляется этой пачкой.

## Батарея и демаркация

W = `bash fixtures/workshop_project/zony_proektnyj_reestr_177/red_zony_proektnyj_reestr_177.sh`.
Швы: настоящий Bash API lib_owner.sh и настоящий CLI check_zones.sh; Git не подменяется. build.py — адресная reference-дельта на уже существующей базе; --repo копирует выбранный субъект без правок его production-файлов. Модель — свидетельство достижимости, не предписание откатить свежий production к старой базе.

Батарея сама создаёт синтетический проект, установку с отдельным реестром и собственные annotated frozen-теги. Ей не нужны будущие теги, Complior-agent/origin, текущая stable-установка или будущий owner-коммит. historical.json поставляет неизменные commit/root-tree/profile-blob объекты семи SHA 27d9ce14/3b2bcac6/49738b44/20a1ebb0/b8444543/b3455bae/91bd2fb0 и буквальные строки станционного реестра базы. Это адресный API-контроль исторической привязки, НЕ полный клон/исторический CLI: недостающие посторонние деревья не используются. Настоящий CLI судит синтетическую семикоммитную историю и аналог readiness.

Конформный вход — обычный Git/профиль 996 и TSV 228; форматные негативы должны отказать. Валидный контрпример инвариантен к значениям SHA/пути/имени проекта и расходится на конформном входе. Ожидания/байты реестров/HEAD снимаются в память ДО вызова; субъект не источник оракула. Структурные поля сравниваются в своих местах. Отказ среды, синтаксис/таймаут — NOT_IMPLEMENTED rc 2 батареи, не пойманный стаб. Связи стаб → клетка → точное утверждение задаёт MUTATIONS build.py, не frozen-проза; честный контроль обязателен перед предъявлением каждого мутанта.

## Приёмочный критерий

- До реализации W --repo . → rc 1 с именованными RESULT_RC/RESULT_DIAG; после реализации та же команда → rc 0, KRASNYE=0. Сырые числа/вывод до реализации — SDACHA, не новый порог.
- W --model → rc 0: станционные listed/unlisted, семь исторических SHA, чужой repoId/регистр и непрофилированный SHA, точные SHA/путь/actor, mint, оба источника/одна достаточная запись, локальный/станционный битый источник, station-CLI. Readiness-аналог без строки → ровно один отказ по этой паре; добавлена строка → rc 0, не за счёт отключения остальных нарушений.
- W --stabs → rc 0, ZHIVYH=0, каждая адресная мутация красит собственное утверждение. W --catalog → rc 0, непустые уникальные клетки/связи; W --sintaksis → rc 0: Python AST, bash -n и pinned shellcheck обёртки, bash -n материализованных reference-дверей.
- Форма: bash scripts/check_spec_ready.sh . contracts/177-zones-proektnyj-reestr.md; bash scripts/check_provodka.sh --grammar . contracts/177-zones-proektnyj-reestr.md; bash scripts/check_consumers.sh . contracts/177-zones-proektnyj-reestr.md; bash scripts/check_precision_gate.sh . contracts/177-zones-proektnyj-reestr.md; bash scripts/check_sdacha.sh . contracts/177-zones-proektnyj-reestr.md --run; SDACHA_OKRUG=1 bash scripts/pre_critic.sh --repo . contracts/177-zones-proektnyj-reestr.md; python3 fixtures/workshop_project/zony_proektnyj_reestr_177/reference.py --context → каждый rc 0 при доступном реестре.
- После cutover неизменные батареи owner_overrides_228, check_zones_incr_207, incr_pustoe_okno_217 и okno_frozen_v_pr_218 под fixtures/workshop_project/ через свои red_*.sh --repo . → rc 0; без переписывания чужих клеток. Нет широкого рефакторинга ради этого предмета.
- Orchestrator подключает selftest 177/замер в CI (--model/--stabs/--catalog/--sintaksis, после реализации также --repo .); bash scripts/gen_ci_steps.sh --check и bash scripts/check_provodka.sh . contracts/177-zones-proektnyj-reestr.md → rc 0 после подключения, до done. --grammar не выдаётся за выполненный done.
- Живая приёмка orchestrator до тега ядра 12: установленная кандидатная дверь на Complior-agent даёт результат ядра 11 — до отдельной owner-строки исключения 0e98f2f3 × .harness/fixtures/stend/readiness-149.md ровно один FAIL по этой паре, после неё 0 FAIL. Приложить HEAD проекта/установки, команды, rc и полные пары FAIL к review. Измерение владельца 342 FAIL → цель не подменяется локальными синтетическими числами.

## Модель угроз

ЗАЩИЩАЕТ:
- От регрессии чтения только ROOT: независимый реестр установки, реальный CLI семикоммитного мира и неизменные исторические объекты.
- От амнистии другого проекта/пути/автора тем же SHA: буквальная историческая repoId-привязка плюс прежние поля 228.
- От скрытой ошибки второго источника и неверного приоритета: полный разбор обоих и объединение действительных разрешений.

НЕ ЗАЩИЩАЕТ:
- От подделки Git/PATH/установки/процессной памяти или осознанного присвоения проектом чужого repoId при общем uid: прежняя доверенная среда/изоляция; ловцы profile 996, owner-процедура, adversary/reviewer. repoId не криптографическая аутентификация.
- От неверного содержания нового формально санкционированного решения: ловцы владелец и независимый суд; carrier 228 не ослабляется.
- От исторических станционных разрешений SHA без проектного профиля и от импорта остальных дверей/skip-version в проекты: разрешение не применяется; ловец отдельный адресный предмет при измеренной боли.
- От доказательства полного живого паритета агента только синтетикой: обязательный живой шаг orchestrator перед тегом ядра 12, ловец reviewer по evidence. Архитектор не выдаёт reference за rollout.

## Зоны и пересечения

ЗОНА architect: contracts/177-zones-proektnyj-reestr.md fixtures/workshop_project/zony_proektnyj_reestr_177/
ЗОНА implementer: scripts/lib_owner.sh scripts/check_zones.sh
ЗОНА orchestrator: registry/ci-steps.tsv registry/ci-zamery.tsv .github/workflows/ci.yml
ЗОНА critic: verdicts/critic/
ЗОНА adversary: verdicts/adversary/
ЗОНА reviewer: verdicts/review/

ПЕРЕСЕЧЕНИЕ architect: contracts/177-zones-proektnyj-reestr.md — 993 только новый предмет 177.
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/zony_proektnyj_reestr_177/ — 054 только новая семья 177.
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/zony_proektnyj_reestr_177/ — 055 только новая семья 177.
ПЕРЕСЕЧЕНИЕ implementer: scripts/lib_owner.sh — 228 только дополнительный источник 177; И1…И7 и прочие потребители прежние.
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_zones.sh — 002 только подключение источника 177.
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_zones.sh — 003 только подключение источника 177.
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_zones.sh — 031 mint-провенанс не меняется.
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_zones.sh — 047 только подключение источника 177.
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_zones.sh — 083 incr-кеш и грамматика не меняются.
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_zones.sh — 207 один суд окна не меняется.
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_zones.sh — 217 пустое окно не меняется.
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_zones.sh — 218 PR/frozen-окно не меняется.
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_zones.sh — 228 И1…И7 сохраняются, frozen-текст не правится.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 002 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 003 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 004 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 005 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 006 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 007 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 008 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 011 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 015 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 016 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 020 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 021 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 027 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 036 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 038 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 039 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 040 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 043 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 045 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 057 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 058 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 059 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 060 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 062 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 063 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 070 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 071 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 072 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 078 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 083 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 084 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 087 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 090 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 092 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 093 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 094 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 095 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 099 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 100 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 109 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 110 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 112 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 114 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 996 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 083 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 084 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 087 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 090 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 092 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 093 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 094 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 095 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 103 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 110 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 112 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 113 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 114 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 994 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 996 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 997 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 998 только шаг 177.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 114 только замер 177.

Одинаковые авторы сохраняют union своих прежних зон; перечисление выше включает точные коллизии разных авторов canonical zones_load и названные смежные frozen-обязательства. verdicts/* — только вердикт текущего предмета, не правка чужих решений.

РАБОТА РАЗДАЁТСЯ: implementer
Порядок: architect → critic → freeze → implementer → orchestrator (CI/живая приёмка) → adversary → reviewer → land/done. Architect не правит production/реестры/CI. Наблюдения А-NN записываются только в main, не в wip.

ПРЕДПОСЫЛКИ:
- setting Bash, Git с commit-tree/annotated tags, Python 3, jq и pinned shellcheck 0.11.0 через VALIDATE_STD_SHELLCHECK; scratch внутри собственной копии. Новых secrets/variables/environments/внешних сервисов нет.
- setting Полные frozen refs для формальных дверей/census; предметная батарея не зависит от их текущего/будущего состава. Живая приёмка агента и установка кандидата — orchestrator.

ПРОВОДКА:
- guard=fixtures/workshop_project/zony_proektnyj_reestr_177/red_zony_proektnyj_reestr_177.sh

ПРОВОДКА-ЭНФОРСМЕНТ: чистый энфорсмент существующей двери и R-0330, не новая поведенческая норма роли. Потребитель — CI selftest 177 и его --repo после реализации; полная проводка до done.
ПОТРЕБИТЕЛЬ scripts/check_spec_ready.sh: bash scripts/check_spec_ready.sh . contracts/177-zones-proektnyj-reestr.md
замер: `cat scripts/consumers.d/*.tsv | wc -l` = 6 census scripts/consumers.d/*.tsv

## Незаполненные требования:
нет
