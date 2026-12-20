# Контракт 261 v2 — STEND-RENEWAL: постоянное автопродление допусков стенда

ПРОДУКТ: станция
КЛАСС ЗАДАЧИ: смешанный — контракт и красная батарея одной пачкой; production после critic/freeze пишет implementer.
КЛАСС РИСКА: рисковый — права/роли БД, служебная авторизация, безопасность секрета подключения.
АРХИТЕКТУРА: нет компонента (станционная обвязка, ядро продукта не меняется).
СДАЧА: fixtures/workshop_project/stend_renewal_261/SDACHA.md
КОНТЕКСТ: R-1168 через консультанта m5474: «Постоянный фикс автопродления допусков стенда — отдельной задачей. Владелец сборки стенда — станция (stend/build/4a858d46…, compose.candidate.yml / compose.agent.yml).» Основа дерева f697dc9fa48c3a51b24dc87e966e08bde8bd9429; HANDOFF старее дерева. Номер 261 уже зарезервирован, новый номер не выдаётся.
V2 не заморожен. R-1200: добавлены только три пересечения CI с 235; остальные обязательства v1 неизменны.

## Существующее

Обещание: установить в поставляемой станционной сборке штатный почасовой lifecycle190, а не второй продляющий таймер. Наблюдение: файлы и команды выбранного кандидата, профиль LOGIN-роли, передача секрета из файла непосредственно процессу API, структурная запись тика с непустым renewed. Синтетика не доказывает настоящий PG grant или состоявшийся тик стенда.

Сверены contracts/254-stend-avto.md, contracts/257-stend-agent.md, registry/plan.tsv, scripts/, fixtures/workshop_project/stend_agent_257/, ops/server/stend/** и ops/server/README.md. 254 даёт кандидатные project/network/volume и adapter.stage; 257 — opt-in agentConfigFile, compose.agent.yml, stand-entry.js и установку всего stend/ через существующий install/verify-stend-avto. Нового установщика, daemon или timer не нужно. Строки 261 в plan.tsv этой основы нет. Локальная копия инструментов не имеет origin: запрос gh pr list завершился «no git remotes found»; отсутствие параллельного PR этим НЕ установлено, внешний census — оркестратору перед freeze.

Физический buildDir задаёт приватный deploy-профиль; пример ops/server/stend/config/deploy.json.example указывает /home/harness/.local/state/dev-harness/stend/build. adapter.compose_values кладёт сборку в buildDir/candidate_identity(target), stage создаёт compose.candidate.yml; agent.prepare добавляет compose.agent.yml. Поэтому живой stend/build/4a858d46… — сгенерированный экземпляр, не исходник для ручной правки. Исходники поставки — ops/server/stend/adapter/stend_adapter.py, compose/docker-compose.candidate.yml, agent/stend_agent.py. Их установка существующая, байты и owner-mode сверяет verify-stend-avto.

Complior-back прочитан read-only из /home/harness/stend-src/Complior-back, HEAD 746ea4e6c15ed0332c3d21ca1f309cb93451bec9: app/application/session/service-lifecycle.js, server/main.js, app/config/{database,server}.js, migrations/008_service_authorization_lifecycle.sql и 023_service_agent_entry.sql, tests/tools/role-bootstrap.js, Dockerfile. Lifecycle перечисляет scope через ОТДЕЛЬНЫЙ brokeros_authorizer, продлевает через brokeros_service_renewal; rebind также идёт авторизатором с человеческим principal/admin command. Следовательно одного renewal URL недостаточно: нужен существующий отдельный SERVICE_AUTHORIZER_DATABASE_URL и согласованная пара SERVICE_LIFECYCLE_PRINCIPAL_ID/COMMAND_ID. UUID principal; command [A-Za-z0-9_.:-]{1,128}; оба или ни одного по продуктовому server.js. Здесь секретный профиль требует оба для настоящего rebind, но новых HUMAN/grants/authorizer-полномочий не создаёт.

server/main.js:2627–2647 ставит setInterval на час только при renewal pool; немедленного тика при старте НЕТ. Лог имеет msg ровно service lifecycle tick, поле renewed — МАССИВ {serviceRole,scopeId,untilAt}, не число. «renewed ≥ 1» означает непустой массив с продлённым brokeros_agent_router, а не сравнение массива с числом. Отозванное/истёкшее eligibility/identity/grant тик не воскрешает. tests/tools/role-bootstrap.js создаёт API LOGIN с brokeros_api И brokeros_provisioner: переиспользовать его для renewal-логина нельзя. Его отдельный сервис role-bootstrap и read-only tests/tools bind сохраняются.

Dockerfile имеет WORKDIR=/app, USER=node и CMD node server/main.js; нет станционных wrapper-файлов. 257 уже меняет эффективную команду API на node /stand/stand-entry.js, сохраняя денежную/stand-политику. Новый loader обязан обернуть ЭТУ команду, не заменить её вторым запуском main.js. Runtime и secret монтируются read-only; для host-файла0600 API/bootstrap исполняются под непривилегированным uid:gid владельца файла, а не рассчитывают на неработающее Compose secrets.mode при bind. Совпадение UID и доступность файлов — проверка установки оператором, не chmod0444 секрета.

Frozen-обязательства 254/257 сохраняются: прежняя ветвь без opt-in, bootstrap-before-api, env/provider и изоляция кандидата, все настройки agent/stand policy и закрытая диагностика. JSON Schema, PyYAML, существующие stage/overlay_document и runner SDACHA переиспользуются; временный stend-renew.timer консультанта не превращается в production-решение.

## Предмет и интерфейс

Один результат поставки: кандидатный API получает штатные lifecycle190 пулы через приватный файл; renewal LOGIN создан идемпотентно с единственным членством, а оператор умеет подтвердить успешный тик без открытия секрета. Выкладка на живой стенд НЕ входит в результат этой поставки и НЕ выполняется.

Публичный шов: python3 ops/server/stend/agent/renewal.py prepare --config ABS_JSON и observe --log-file ABS_JSONL --since-ms INTEGER. main(argv) — тот же путь. Канон config/secret — fixtures/workshop_project/stend_renewal_261/renewal.schema.json; production agent/renewal.schema.json побайтен канону. Поля config: version=1,candidateDir,composeFile,secretFile. Secret JSON0600 вне Git: renewalUrl,authorizerUrl,principalId,commandId; только перечисленные поля. URL postgres|postgresql, host литерально pg (percent-encoded host неконформен), порт отсутствует либо5432, одна БД /[a-z][a-z0-9_]*, непустые пароли, без query/fragment. Оба username однократно percent-декодируются: результат обязан соответствовать LOGIN [a-z][a-z0-9_]{0,62}; сравниваются разные ДЕКОДИРОВАННЫЕ LOGIN, без смены регистра, trim или повторного декодирования. Пустое имя, NUL, slash, остаточный percent от двойного/неверного кодирования, пробелы и верхний регистр дают SECRET_FORMAT. Кодирование пароля не участвует в сравнении LOGIN. Пароль НОВОГО renewal-логина — 32–128 printable ASCII байт0x21–0x7e с URL-encoding. Это не ограничение существующего authorizer-пароля. Пути абсолютные без CR/LF/NUL, значения сравниваются литерально; JSON-структура не переиспользует байт данных как разделитель. Дубликат ключа, мусор после JSON и неизвестное поле отвергаются до эффекта.

На prepare/bootstrap/api исходная строка URL сверяется с единым каноном $defs.urlShape.pattern ДО библиотечной нормализации; Node несёт побайтовую копию, --sintaksis сверяет её с каноном. Scheme — только строчные postgres/postgresql; authority содержит ровно один сырой @ и host pg; порт — отсутствует либо ровно :5432 (не пустой и не :05432); path — буквальная указанная БД, без percent/нормализации. Сырые пробелы/управляющие, query/fragment даже пустые, невалидные percent-тройки и невалидный UTF-8 после однократного декодирования userinfo → rc1 SECRET_FORMAT до эффектов. Замкнутый алфавит сырого userinfo — ASCII unreserved/sub-delims, percent-тройки; сырой colon допустим только в пароле, разделители кодируются. Не оговорённые прежде неоднозначные написания fail-closed; ловец B --model/--stabs на каждом шве, положительные эквиваленты — postgresql, отсутствующий порт, encoded userinfo. Декодированный authorizer-пароль не ограничивается ASCII/длиной нового renewal-пароля.

prepare только валидирует и создаёт приватные compose.renewal.yml + renewal-runtime.cjs в candidateDir, НЕ запускает Docker/PG и НЕ меняет base Compose. runtime имеет режимы bootstrap и api -- node ORIGINAL_SCRIPT [ARGS]; bootstrap работает только в кандидатном Compose после миграций/role-bootstrap, api читает secret внутри контейнера и execve исходной команды с точными четырьмя SERVICE_* переменными. В Compose/inspect остаются только secret locator и команды без значений. NODE24/Linux уже поставляются backend-образом; не добавляем shell/xtrace/cat в цепочку секрета.

Deploy-профиль получает необязательное renewalSecretFile (только путь, аналог emailEnvFile). adapter.stage до ПЕРВОГО up материализует renewal-план и добавляет --file compose.renewal.yml ко всем операциям этого кандидата; путь входит в ту же неизменную identity выбранной пары. Без renewalSecretFile прежняя254 ветвь неизменна. Для opt-in агентного контура наличие renewalSecretFile — предпосылка готовности, а не тихое отключение продления. Слой агента сохраняет secret/mount/depends_on/uid и оборачивает свой окончательный stand-entry; последующие ready/probe/up не теряют renewal-слой. Значение секрета не передаётся дочерним процессам станции через argv или ENV.

## Инварианты

И1. Renewal LOGIN — член РОВНО brokeros_service_renewal; LOGIN=true, superuser/CREATEDB/CREATEROLE/REPLICATION/BYPASSRLS/INHERIT=false; membership ADMIN=false, INHERIT=false, SET=true. Нет brokeros_api/authorizer/agent_router/provisioner и иных членств. Новая роль создаётся после миграций отдельным bootstrap, никогда продуктовым API-role-bootstrap. Существующая не соответствующая роль даёт ROLE_NOT_MINIMAL без «починки» чужих прав. Повтор с тем же конфигом не создаёт/ALTER/GRANT/REVOKE и не меняет пароль/права/файлы. Проверка: B --model, B --repo . и адресные role-клетки; настоящий PG audit — только последующая разрешённая операторская приёмка.

И2. Только secret-файл содержит новые URL/пароли. Compose secrets.file с read-only runtime и непривилегированным UID доставляет его API/bootstrap; runtime устанавливает SERVICE_RENEWAL_DATABASE_URL и ОТДЕЛЬНЫЙ SERVICE_AUTHORIZER_DATABASE_URL, идентификаторы principal/command, сохраняет остальные допустимые API ENV и исходную команду257; MIGRATION_DATABASE_URL в API не переносится. URL/пароль не в Git, Compose environment/env_file, docker inspect Config.Env, argv, сводке, stdout/stderr или SQL с plaintext-паролем. Создание роли передаёт PostgreSQL стандартный SCRAM-SHA-256 verifier, не открытый пароль; verifier не выводится станцией. Проверка: B --model, B --stabs; vm execve и записанные PG query — отдельные наблюдения, не печать окружения.

И3. Нет файла/неприватный файл → rc2 RENEWAL: SECRET_FILE. Неверный JSON/URL/идентификатор/поле → rc1 RENEWAL: SECRET_FORMAT; неверный config → CONFIG_FORMAT; неподдержанный base Compose → COMPOSE_FORMAT. До этих отказов нет каталогов/процессов/bootstrap/up. Наружный stdout — ровно одна строка RENEWAL: PREPARED|OBSERVED|SECRET_FILE|SECRET_FORMAT|CONFIG_FORMAT|COMPOSE_FORMAT|TICK_NOT_OBSERVED|LOG_FILE|INTERNAL_ERROR; runtime дополнительно BOOTSTRAPPED|ROLE_NOT_MINIMAL|RUNTIME_FAILED. stderr пуст. Произвольные исключения/SQL/query/connect детали не перепечатываются. Проверка: B --model/--stabs и отрицательные соседние входы.

И4. До первого API up включён renewal-bootstrap completed dependency; файл роли доступен из того же выбранного образа/read-only mount. Последующий compose.agent.yml не перетирает loader и сохраняет stand-entry/политику257. Старые F0, stand-f0-tunnel, expo-qr-go, активные volumes/сервисы, таймер консультанта не вызываются и не меняются. Проверка: B --repo . на реальных stage и overlay_document с подменой только внешнего subprocess; B --model — честный контроль оракула, не эмуляция Docker.

И5. observe читает сохранённые API JSONL только после явно заданного старта (time ≥ since-ms), msg равен service lifecycle tick; renewed — массив, содержащий хотя бы одну запись brokeros_agent_router с scopeId/untilAt. Пустой/старый/failed/подстрока/чужая роль/числовой счётчик → rc1 TICK_NOT_OBSERVED. Неструктурный шум не становится свидетельством; смешанный router+maintenance тик допустим. Отсутствие лога → rc2 LOG_FILE. Таймер не форсируется, нужен живой ещё eligible допуск, истекающий в ближайший час; ожидание первого штатного тика — до двух часов при подходящем входе. Проверка: B --model и B --repo .; после разрешённого старта observe на настоящем сохранённом логе — отдельное NOT_RUN до выкладки.

## Приёмочный критерий

B = bash fixtures/workshop_project/stend_renewal_261/red_stend_renewal_261.sh. Все прогоны — изолированный мини-мир: собственные файлы и случайные LOGIN/UUID/пароли, Node VM для fs/pg/execve, fake subprocess для stage. Нет обращения к Docker socket, PG, реальным secret/deploy.json или живому стенду. Ожидания rc/закрытых строк/команд/байтов base и состояния роли фиксированы в памяти до субъекта. Конформный контрпример = расхождение на объявленной грамматике, инвариантное к случайным значениям; неконформные входы имеют отдельные FORMAT-клетки. Связи стаб → различающий вход/честный сосед/диагноз живут только в коде/--catalog; контракт замораживает инварианты и rc-команды, не перечень клеток.

- `bash fixtures/workshop_project/stend_renewal_261/red_stend_renewal_261.sh --repo . --case prepare` → красная: SUBJECT_MISSING
- Дано текущая production без renewal; когда B --repo .; тогда rc1: новая поверхность SUBJECT_MISSING, bridge-enabled BRIDGE_RENEWAL_MISSING, bridge-agent-command AGENT_COMMAND_UNWRAPPED; legacy bridge-disabled зелён. После реализации та же команда → rc0 FAILURES 0.
- Дано честный контроль; когда B --model; тогда rc0 FAILURES 0. Дано адресные мутации; когда B --stabs; тогда rc0 ZHIVYH 0: у каждой NAMED_RED True и HONEST_NEIGHBOR True, неисправность среды не считается поимкой.
- Дано канон семьи; когда B --catalog и B --sintaksis; тогда каждый rc0. JSON Schema/PyYAML/ast/node --check, не самодельный разбор форматов. Bootstrap query-trace сравнивается с канонической формой DDL и независимым SCRAM-проверяющим, не выдаётся за PostgreSQL.
- Дано авторская пачка; когда bash scripts/check_threat_model.sh . contracts/261-stend-prodlenie-dopuskov.md; bash scripts/check_provodka.sh --grammar . contracts/261-stend-prodlenie-dopuskov.md; bash scripts/check_spec_ready.sh . contracts/261-stend-prodlenie-dopuskov.md; bash scripts/check_sdacha.sh . contracts/261-stend-prodlenie-dopuskov.md --run; тогда каждый rc0 либо документированная именованная причина среды, не выдуманная зелень. pre_critic запускает оркестратор на закоммиченном кандидате.
- После реализации: B --repo ., B --stabs, B --catalog, B --sintaksis → каждый rc0; install.sh stend-avto / verify-stend-avto в одноразовых адресатах сохраняют штатный инвентарь254/257. Оркестратор подключает новую семью check:stend-renewal-261-family-selftest в CI, не живой стенд.

## Зоны и порядок

ЗОНА architect: contracts/261-stend-prodlenie-dopuskov.md fixtures/workshop_project/stend_renewal_261/
ЗОНА implementer: ops/server/stend/agent/ ops/server/stend/adapter/stend_adapter.py ops/server/stend/adapter/deploy.schema.json ops/server/stend/config/deploy.json.example ops/server/README.md
ПЕРЕСЕЧЕНИЕ implementer: ops/server/README.md — 245 только описание настройки и наблюдения lifecycle190 стенда по 261; чужие разделы неизменны.
ЗОНА orchestrator: registry/ci-steps.tsv registry/ci-zamery.tsv .github/workflows/ci.yml
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 235 только сгенерированный шаг батареи check:stend-renewal-261-family-selftest; чужие шаги неизменны.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 235 только замер шага батареи check:stend-renewal-261-family-selftest; чужие шаги неизменны.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 235 только производная материализация генератором; чужие шаги неизменны.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 002 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 003 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 004 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 005 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 006 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 007 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 008 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 011 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 015 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 016 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 020 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 021 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 027 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 036 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 038 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 039 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 040 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 043 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 045 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 057 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 058 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 059 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 060 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 062 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 063 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 070 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 071 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 072 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 078 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 083 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 084 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 087 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 090 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 092 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 093 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 094 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 095 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 099 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 100 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 109 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 110 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 112 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 114 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 996 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 083 только сгенерированный шаг батареи check:stend-renewal-261-family-selftest; чужие шаги неизменны.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 084 только сгенерированный шаг батареи check:stend-renewal-261-family-selftest; чужие шаги неизменны.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 087 только сгенерированный шаг батареи check:stend-renewal-261-family-selftest; чужие шаги неизменны.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 090 только сгенерированный шаг батареи check:stend-renewal-261-family-selftest; чужие шаги неизменны.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 092 только сгенерированный шаг батареи check:stend-renewal-261-family-selftest; чужие шаги неизменны.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 093 только сгенерированный шаг батареи check:stend-renewal-261-family-selftest; чужие шаги неизменны.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 094 только сгенерированный шаг батареи check:stend-renewal-261-family-selftest; чужие шаги неизменны.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 095 только сгенерированный шаг батареи check:stend-renewal-261-family-selftest; чужие шаги неизменны.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 103 только сгенерированный шаг батареи check:stend-renewal-261-family-selftest; чужие шаги неизменны.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 110 только сгенерированный шаг батареи check:stend-renewal-261-family-selftest; чужие шаги неизменны.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 112 только сгенерированный шаг батареи check:stend-renewal-261-family-selftest; чужие шаги неизменны.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 113 только сгенерированный шаг батареи check:stend-renewal-261-family-selftest; чужие шаги неизменны.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 114 только сгенерированный шаг батареи check:stend-renewal-261-family-selftest; чужие шаги неизменны.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 994 только сгенерированный шаг батареи check:stend-renewal-261-family-selftest; чужие шаги неизменны.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 996 только сгенерированный шаг батареи check:stend-renewal-261-family-selftest; чужие шаги неизменны.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 997 только сгенерированный шаг батареи check:stend-renewal-261-family-selftest; чужие шаги неизменны.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 998 только сгенерированный шаг батареи check:stend-renewal-261-family-selftest; чужие шаги неизменны.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 114 только замер шага батареи check:stend-renewal-261-family-selftest; чужие шаги неизменны.
ЗОНА critic: verdicts/critic/
ЗОНА adversary: verdicts/adversary/
ЗОНА reviewer: verdicts/review/

Все существующие зоны проверены по дереву; новый runtime — внутри имеющегося agent/, новый канон — внутри этой fixture-семьи. install.sh/base Compose не требуют правки: первый уже копирует всё stend/, второй остаётся основой с отдельным renewal-слоем. Пересечение254/257 только указанные adapter/schema/example, agent/ и README, плюс CI новой семьи; чужие строки и обязательства сохраняются. Полный pinned frozen census и проверка параллельных PR — предусловие freeze оркестратором, не предположение об их отсутствии.

Порядок: architect → critic → freeze → implementer → CI orchestrator → adversary/reviewer → поставка файлов без запуска. Отдельно, ТОЛЬКО после нового слова владельца через консультанта: операторская выкладка/пересоздание API → реальный PG audit+повтор → observe настоящего тика → консультант снимает временный stend-renew.timer. Эта пачка и её тесты не рестартуют контейнеры, не меняют timer и не дают разрешения на выкладку.

## Живая выкладка: только по слову владельца

ЗАПРЕТ: пересоздание/restart/up/exec живого стенда не исполняется ни автором, ни implementer, ни синтетической батареей. Живая приёмка NOT_RUN; это не скрытый успех. При разрешённой выкладке оператор держит секрет вне репозитория и вывода, выбирает nonexpired eligible scope через штатные процедуры продукта, сохраняет API JSONL и время старта; вызывает observe на сохранённом логе. Успех требует реального router renewed, а не искусственной записи лога или возрождения истёкших допусков. Авторская проверка не читает значения реальных secret-файлов.

## Модель угроз

ЗАЩИЩАЕТ:
- от тихого отсутствия продления из-за ненастроенного пула и потери renewal-слоя при сборке выбранного кандидата: bridge измеряет первый up и окончательную команду257;
- от излишних полномочий нового LOGIN и изменения существующей роли повтором: явный профиль атрибутов/членства, отдельные отрицательные проверки и наблюдение SQL writes;
- от раскрытия URL/пароля в поставляемых файлах Compose, argv и диагностике станции: secret locator, загрузка только внутри процесса, SCRAM verifier и закрытый алфавит наружных строк;
- от ложного успешного тика по подстроке или устаревшему/пустому сообщению: точное поле msg, время старта и структура renewed с собственным serviceRole.

НЕ ЗАЩИЩАЕТ:
- от кражи секрета привилегированным host/container root, чтения /proc runtime ENV либо изменений операторского файла после prepare: владелец хранилища и операторский контроль доступа;
- от семантического дефекта продукта190, окончательного истечения identity/policy/grant и отсутствия человеческого авторизатора: ловец сессия бэка/консультант, без обхода fail-closed;
- от расхождения canned PG facts и настоящих прав или недоступности bind UID: ловец независимый reviewer по коду и операторский PG18 audit после отдельного разрешения выкладки;
- от отсутствия реального hourly tick без разрешённого старта и eligible scope: ловец оператор/консультант с настоящим JSONL, состояние NOT_RUN до слова владельца;
- от вывода секретов самим продуктом или привилегированной конфигурацией PostgreSQL вне новой обвязки: ловец reviewer и операторский аудит логирования при разрешённой выкладке.

ОСТАТОК: привилегированный доступ и изменения secret после prepare; К-13; reviewer и операторский контроль доступа.
ОСТАТОК: семантика продукта190 и окончательно истёкшие допуски; К-03; reviewer с сессией бэка/консультантом.
ОСТАТОК: настоящие PG-права и bind UID; К-12; reviewer и разрешённый операторский PG18 audit.
ОСТАТОК: настоящий hourly tick; К-06; reviewer по разрешённой операторской приёмке, до неё NOT_RUN.
ОСТАТОК: логирование секрета продуктом/PostgreSQL; К-13; reviewer и разрешённый операторский аудит.

ПРОВОДКА:
- role=roles/orchestrator.md «До done/тега прогони done_contract.sh; ручной git tag done/… — обход гейта.»
ПРОВОДКА-ЭНФОРСМЕНТ: новой общей поведенческой нормы нет; существующий role-канал закрытия потребляет приёмку. CI новой offline-семьи подключает оркестратор после реализации; живая выкладка не автоматизируется этой проводкой.

## Предпосылки

ПРЕДПОСЫЛКИ:
- setting Оператор станции: приватный JSON0600 вне Git с отдельными renewal/authorizer URL, согласованным HUMAN principal/admin-command и доступным uid:gid; существующий authorizer уже член ровно brokeros_authorizer. Авторская пачка файлы хранилища не открывает.
- setting Оркестратор: перед freeze сверяет origin/параллельные PR и pinned пересечения frozen254/257; изолированная авторская копия без origin не является свидетельством отсутствия конфликтов.
- setting Консультант/владелец: отдельное слово на пересоздание API, реальный PG18 audit и первый непустой штатный тик; до него выкладка и снятие временного timer запрещены.

## Незаполненные требования:
- Живая выкладка и наблюдение настоящего тика намеренно НЕ выполнены и НЕ входят в авторскую/реализационную поставку; только отдельным словом владельца через консультанта.
