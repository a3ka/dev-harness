# Контракт 257 — STEND-AGENT: кандидат стенда → агент → LLM

ПРОДУКТ: станция
КЛАСС ЗАДАЧИ: смешанный — контракт и красная батарея одной пачкой; production после critic/freeze пишет implementer.
КЛАСС РИСКА: рисковый — секрет LLM, служебная авторизация агента, изоляция PG и внешний сетевой маршрут.
АРХИТЕКТУРА: нет компонента (станционная обвязка, не изменение ядра продукта).
СДАЧА: fixtures/workshop_project/stend_agent_257/SDACHA.md
КОНТЕКСТ: R-1008 открывает отдельный предмет, не v5 254; R-1007 — первый вход по паролю; R-1011 и R-0550 закрепляют EU OpenRouter/Mistral и существующий ключ. Исключение из R-0949/R-0962 касается только AGENT-HOST, включения owner-bindings бэка и STEND-AGENT; 267/268 остаются этапом 2. Основа c1ac6e6c84c056ccd82d92e6870e7a2c39bd1ad3; HANDOFF старее дерева, порядок задаёт kontrol.

## Существующее

- 254 v4 уже заморожен: blue/green, выбранная пара back/mob, private deploy.json, candidate Compose, adapter stage/ready, opt-in install/verify, пароль робота и отдельный preview. В этой основе ops/server/stend/compose/docker-compose.candidate.yml содержит pg/bootstrap/role-bootstrap/api/caddy, но не agent; adapter/deploy.schema.json запрещает неизвестные поля и не имеет agentConfigFile. config/deploy.json.example этой основы отстаёт от frozen И9–И12 254: это не основание ослаблять их. Замороженный текст и его батарея не меняются.
- ops/server/stend/stend_avto.py И7 и protocol.schema.json уже дают JSON stdin/stdout, закрытые фазовые причины, NEEDS_ENV, выбор пары и promotion. Их грамматику не расширяем: agentConfigFile — необязательное поле ТОЛЬКО deploy.json; adapter материализует профиль выбранного кандидата и вызывает новую CLI. Без поля действует прежний 254. Base Compose сохраняется; добавляется candidate-local overlay compose.agent.yml.
- install.sh stend-avto уже копирует всё дерево stend/ с sha256 источника/адресата, сохраняет owner-executable modes, verify-stend-avto проверяет байты и режимы, не enable/start. Новый agent/ автоматически попадает в этот инвентарь; второй установщик не нужен. Откат — повторная opt-in установка принятого прежнего снимка, не root-rollback и не автоматическое включение.
- Complior-agent cdd49c67c330450b82a977bed764842f452cd75d: README.md §§Конфигурация/HTTP, STRUCTURE.md, package.json, harness/config/{load,definitions}.js, worker/execution/{production-host,registry-engine}.js. Есть библиотечный startProductionWorker, configured startup через AGENT_CONFIG_FILE, env:NAME локаторы, Node24 ESM и pg@8.23.1/pg-boss@12.38.2/pg-workflows@0.19.0. Нет Dockerfile, start-скрипта, опубликованного daemon CLI/порта/health/self-check. Redis/NATS этим runtime не требуются. Полный deployment profile и хост даёт AGENT-HOST (владелец — сессия Complior-agent), не станционный выдуманный worker.
- worker/model/http-transport.js:30–44 принимает только HTTPS origin с корневым path; :120 добавляет /chat/completions. Поэтому существующий транспорт НЕ может получить /api/v1 как base. credentialRef разрешается серверным resolver, route provider/model проверяется до fetch, redirect:error, retries=0. AGENT-HOST должен либо принять полный согласованный endpoint, либо предъявить интерфейс root-path переходника стенда; до решения NEEDS_ENV, не подмена на глобальный OpenRouter. ag168/{README,requirements}.md подтверждают eu.openrouter.ai + mistralai/mistral-small-2603, strict EU/ZDR; ag170 просмотрен как смежная миграция, не daemon.
- Complior-back 617a0fe8ee44211fbd0b4767886c0fa7e2066521: docs/RUNBOOK.md §§Закрытый вход/Сервисный токен, server/lib/agent-credential.js, app/config/{server,database}.js, server/{agent-owners.js,agent-owner-bindings.json}. Сеть направлена agent→private API на том же API-хосте, а не несуществующий AGENT_URL в бэке. Исходный service secret только у агента; API получает SHA256 + AGENT_ENTRY_ENVIRONMENT/KEY_NOT_BEFORE_MS/KEY_EXPIRES_AT_MS, previous-slot при ротации целиком с ограниченным overlap. Под «одинаковый токен» здесь понимается тот же credential, проверяемый бэком ПО ХЭШУ; передача сырого токена процессу API противоречила бы уже существующему контракту 245 бэка.
- Из agent-owner-bindings.json: PENDING ровно pullWakeIntents, ackWakeIntent, claimActivation, acceptTransition, readCheckpoint, reconcileCommit, resolveClaim, readHistory; startModelAttempt/settleModelAttempt уже SUPPLIED. Это восемь оставшихся привязок из двух групп, НЕ восемь run-state операций. Их включение принадлежит сессии бэка по R-1008. Пулы AGENT_ENTRY_DATABASE_URL, SERVICE_RENEWAL_DATABASE_URL, SERVICE_AUTHORIZER_DATABASE_URL имеют разные узкие роли; техническая engine PG-роль агента не brokeros_agent_router и не доступ к app/auth/control.
- chat-m1 OpenAPI и app/api/conversation/{submit-harness-turn,list-harness-turns}.js уже задают conversation→202 receipt→GENERAL ANSWERED turn.answer; квитанция не ответ. listHarnessTurns в просмотренном дереве помечен internal, публикация маршрута — внешняя предпосылка бэка, а не обход SQL из стенда. Нужны scope, notice exposures, командная/idempotency identity и сильный If-Match, настоящий парольный вход; создание разговоров не отменяет продуктовые согласия/бюджеты.
- До проектирования просмотрены registry/plan.tsv, contracts/, scripts/, fixtures/, ops/server/, локальные тематические refs и открытые PR. Строки 257 в plan.tsv основы нет. Открытый #1786 — реализация 254, не агент; #1528 — извещение проектов. 109/stend_109 дают PG18 и NEEDS_ENV, не agent-host. Станционные spawn/land-agent механизмы управляют coding-агентами, не этим продуктовым агентом. 248/context.py переиспользуется для pinned census; validate_std.sh, JSON Schema и PyYAML — существующие инструменты, не второй парсер.
- f39a947e2:restore_privacy_cases.py из wip/254/architect-v4b прочитан через git show. Учитывается весь класс status/stdout/stderr/argv/TimeoutExpired/OSError/исключение и двойной отказ cleanup, не только его пример. Ожидания в памяти до субъекта; закрытый алфавит наружных строк вместо scrub произвольных исключений. Обещание здесь — реальные команды/HTTP/артефакты на внешнем шве и обязательный live; синтетика не доказывает настоящий PG grant или происхождение ответа модели. Frozen-пересечения генерирует context.py из закреплённых git objects.

## Предмет и интерфейс

Один результат: opt-in кандидат 254 с агентом и маршрутом EU OpenRouter отвечает на синтетическое сообщение парольного тестового аккаунта через Complior-back. Не создаём продуктовый daemon, новую авторизацию, engine или chat-owner в харнессе.

Публичная CLI: `python3 ops/server/stend/agent/stend_agent.py prepare|probe|live --config ABS_JSON`; импортируемый main(argv) — тот же путь исполнения. Канон профиля — profile.schema.json этой семьи; production agent/profile.schema.json побайтен ему. Все поля/закрытые алфавиты — там: JSON-объекты, additionalProperties=false, абсолютные пути без CR/LF/NUL, идентификаторы роли/схемы [a-z][a-z0-9_]*, команды — массивы argv, не shell-строки. Дубли ключей, хвост после JSON и неизвестные поля → rc1 FORMAT_CHANGED. Сравнение идентификаторов литеральное; данные не становятся разделителями/regex. Профиль хоста — доверенный операторский ввод, не удалённая команда пользователя.

prepare материализует candidateDir/composeFile/project/backendUrl из compose_values выбранной пары, не из предыдущего active; профиль агента/LLM приходит от оператора. Файлы кандидата: compose.agent.yml, service.env, engine.env, api-agent.env; каталог0700, файлы0600. CLI зовётся adapter.stage (prepare до допуска) и adapter.ready (probe до login/home/promotion) через subprocess с capture_output/конечным timeout; helper rc2 остаётся NeedsEnv, иной отказ — PhaseFailed. Вызов по JSON request reconcile остаётся прежним. Критерий текущего реального listTurns wire — после его публикации бэком; до этого live честно красен/NEEDS_ENV и не читает бизнес-таблицы напрямую.

## Инварианты

И1. В candidate Compose есть agent из поставленного AGENT-HOST image@sha256/command, без ports и host network; только candidate network. Healthcheck — поставленная healthCommand; api healthy и agent-bootstrap completed предшествуют worker. Профиль read-only, engine persistence — в собственном candidate PG volume 254, не volume старого F0. prepare/probe встроены в stage/ready при opt-in, без поля прежняя ветвь 254 неизменна. Проверка: B --model/--repo ., bridge-клетки; эффект Docker — B --live.

И2. При первом prepare оператор/стенд выпускает service credential canonical helper generateAgentSecret() бэка (32 случайных байта, base64url43), приватно сохраняет0600; повтор не меняет credential/engine password. Агент получает secret через свой server-only env resolver, API — только SHA256 и конечные сроки; OPENROUTER_API_KEY, пользовательский пароль и service credential различны. Probe без service credential обязан отказать; правильный проходит. Ротация — существующая процедура 245 бэка, не каждый reconcile. Проверка: B --model/--repo . и B --live; живой audit выданных credentials — оператор.

И3. Перед стартом agent идемпотентно создаются объявленные AGENT-HOST техническая engine-схема/роль и необходимые объекты в PG18 кандидата. Ни superuser/CREATEDB/CREATEROLE/BYPASSRLS, ни доступ app/auth/control, ни подмена отдельного private API пула. Bootstrap получает отдельный migrationEnvFile0600 и engineEnvFile; runtime только engine credentials. Узкая роль владеет своей схемой; audit проверяет её имя/схему/эффективные права, отказ блокирует up. Проверка: B --model/--repo .; настоящий PG audit и повтор на той же БД обязательны B --live/оператором до done, не доказаны canned-ответом.

И4. Существующий OPENROUTER_API_KEY оператор копирует без печати из /home/harness/.config/dev-harness/secrets.env в отдельный private llmEnvFile0600 агента, не читая его этой авторской пачкой. Значение не попадает в Git/argv/логи/probe/сводку и не копируется в candidate-generated файлы; Compose получает только env_file путь. Проверяется эффективное Compose-окружение до внешнего up; нет файла/ключа/неприватный файл → rc2 NEEDS_ENV. Профиль: OpenRouter, https://eu.openrouter.ai/api/v1/chat/completions, EU/ZDR, model параметр с default mistralai/mistral-small-2603, без fallback на иной регион/провайдера. R-1017 утверждает accounting-proposed.json (stand-chat-accounting/183-1, blob 745d1ab1): обязательная llmPolicy схемы профиля содержит version=1, scope=STEND-CHAT, inputTokens≤8192, outputTokens≤512, attemptUsd≤0.01, dailyUsd≤2 (все лимиты положительные JSON-числа, токены целые), syntheticOnly=true. Пропуск, строка вместо числа или превышение → rc1 FORMAT_CHANGED до процессов/HTTP в prepare/probe/live; значения не подставляются молча. AGENT_CONFIG_FILE содержит совпадающий standLlmPolicy; отсутствие/расхождение → rc2 NEEDS_ENV. Compose передаёт ту же политику в AGENT_STAND_LLM_POLICY_JSON; AGENT-HOST обязан применять её к фактическому запросу и резервированию попытки. live допускает ровно одну отправку синтетического turn, без повторного запуска попытки; потолок попытки $0.01 обязателен, дневной $2 дополнительно обеспечивается внешним жёстким лимитом оператора. Root-path B4 решает AGENT-HOST: native-prefix транспорт либо согласованный переходник в agent/ с точным /api/v1, TLS и неизменёнными body/Authorization; до поставки решения/профиля NEEDS_ENV. Проверка: B --model/--repo . проверяет конфигурацию, проводку и число submit, не биллинг провайдера; реальный egress/резервирование только B --live и consultant/operator.

И5. Probe = health + отрицательный anonymous служебный контроль + один аутентифицированный no-LLM check AGENT-HOST, который действительно обращается к private бэку. Только health200, сообщение в логах или открытый порт не дают rc0. Probe не вызывает модель, не создаёт пользовательский turn. Проверка: B --model/--repo ., затем B --live на реальном host.

И6. Live = парольный sign-in тестового аккаунта254 → POST /v1/harness/conversations → POST turn с h317 scope/command/idempotency/CAS → ограниченное ожидание чтения turn. rc0 MEASURED: AI_REPLY только после своего GENERAL/ANSWERED turn с непустым (не whitespace) answer, теми же conversation/client-turn/operation и исходным text. 202/PENDING, чужой turn, пустой ответ, отказ LLM/сети/пароля → именованный rc1, отсутствие внешних предпосылок → rc2, не PASS. Никакого прямого OpenRouter запроса вместо бэка/подставного ответа. Проверка: B --model/--repo . и обязательный B --live --config ABS_JSON; живой измеритель наблюдает реальные HTTP/процессы, не только строку субъекта.

И7. Наружный stdout — ровно одна из строк AGENT: PREPARED, AGENT: READY, MEASURED: AI_REPLY, NEEDS_ENV: AGENT_ENV, RED: FORMAT_CHANGED|ENGINE_FAILED|AGENT_FAILED|HEALTH_FAILED|AUTH_FAILED|CHAT_FAILED|LLM_FAILED. stderr пуст. Ни внешние stdout/stderr/argv, ни repr/cause/traceback исключений, ни приватные пути/ключи/пароли/токены не выводятся. Cleanup после частичного prepare допускает только адресный stop своего agent; primary rc/причина сохраняются при secondary failure, а не подменяются. Никакого удаления active PG/upstream/checkpoint. Проверка: B --model/--repo . на всех исключительных процессных/HTTP швах и B --stabs; live-измеритель также выдаёт только закрытые отметки.

И8. Установка только opt-in install.sh stend-avto + verify-stend-avto, sha256 всего agent/ источника/адресата и mode, без enable/start. Порча любого нового installed-файла/режима отдельно краснит verify; reinstall принятого прежнего снимка восстанавливает его. README §Агент стенда: профиль/источники секретов/адресаты/ручное включение/выключение/логи/проверка/rollback. Проверка: B --installation после реализации; до реализации rc1 AGENT_INSTALL_SOURCE_MISSING.

И9. Frozen-контракт/батарея254, live stand-f0-*, 127.0.0.1:18080, stand-f0-tunnel, expo-qr-go не меняются/не вызываются. Общие файлы меняются только в явно объявленном пересечении ниже, прежние проверки254 остаются. Проверка: адреса/байты в B --repo . и B --installation; scoped 254 регресс после реализации на согласованной базе оркестратором. Юниты/внешняя станция не являются разрешённой зоной записи.

И10. Первому live нужен существующий подтверждённый тестовый аккаунт владельца, пароль/notice exposures/допуски/лимиты оператора; вход не запускает Brevo/OTP и не зависит от получения письма. Обязательства254 о provider-канале/посеве НЕ сняты: создание/подтверждение аккаунта — его предыдущий этап, не новый обход. Никаких реальных документов клиентов до PILOT-GATES. Проверка: B --model/--repo . наблюдает sign-in/email+password; live/консультант — тестовый аккаунт, не клиентский пилот.

## Приёмочный критерий

B = `bash fixtures/workshop_project/stend_agent_257/red_stend_agent_257.sh`. Синтетика заменяет только subprocess.run/urllib.request.urlopen и часы ожидания; CLI main и создание файлов остаются настоящими. Bridge исполняет stage/ready существующего adapter на операторском профиле и наблюдает helper-вызовы. Ожидания rc/закрытого stdout/артефактов/идентичностей хранятся в памяти до субъекта. Грамматика входов — canonical JSON Schema; конформный контрпример = расхождение на таком входе, инвариантное к случайным значениям путей/ключей/UUID/ролей. Неконформные входы имеют отдельный FORMAT_CHANGED контроль. Привязки контрпримеров живут только в коде/--catalog; контракт не замораживает перечень клеток или мутаций.

- Дано новая production-поверхность отсутствует; когда B --repo .; тогда rc1, все объявленные клетки RED SUBJECT_MISSING. После реализации та же команда → rc0 FAILURES 0, включая schema canon и stage/ready; отсутствие библиотеки/инструмента не считается поимкой поведенческого дефекта.
- `bash fixtures/workshop_project/stend_agent_257/red_stend_agent_257.sh --repo . --case prepare` → красная: SUBJECT_MISSING
- Дано честный контроль; когда B --model; тогда rc0 FAILURES 0, включая положительные соседние записи и отдельные отказы. Дано адресные мутации; когда B --stabs; тогда rc0, каждый NAMED_RED True HONEST_NEIGHBOR True и ZHIVYH 0.
- Дано канон семьи; когда B --catalog и B --sintaksis; тогда каждый rc0. Форматы судят JSON Schema/PyYAML/ast и validate_std bash, не самодельный парсер.
- Дано production+одноразовые адресаты; когда B --installation; тогда rc0 после реализации и rc1 до неё. После повреждения каждого installed agent-файла/режима verify даёт rc1, после rollback/reinstall rc0; protected units побайтно прежние.
- Дано нет config; когда B --live; тогда rc2 и ровно NOT_RUN: NEEDS_ENV: AGENT_ENV. Дано отдельный candidate, настоящий host/PG/ключ/тестовый аккаунт/бэк; когда B --live --config ABS_JSON; тогда rc0 MEASURED: AI_REPLY только при независимом наблюдении prepare→service-probe→пароль→conversation→своего ANSWERED turn. Отказ → rc1 закрытой причины; неоплаченный/несостоявшийся прогон не выдаётся за измеренный. Повтор на той же БД и audit прав/credentials оператор предъявляет до enable/done.
- Правило: `python3 -B fixtures/workshop_project/stend_agent_257/context.py`; `bash scripts/check_spec_ready.sh . contracts/257-stend-agent.md`; `bash scripts/check_provodka.sh --grammar . contracts/257-stend-agent.md`; `bash scripts/check_threat_model.sh . contracts/257-stend-agent.md`; `bash scripts/check_precision_gate.sh . contracts/257-stend-agent.md`; `bash scripts/check_sdacha.sh . contracts/257-stend-agent.md --run` — каждый rc0; штатный verify.py сохраняет stdout/stderr/rc и точное множество красных клеток, evidence вручную не пишется.
- CI после реализации, orchestrator: step check:stend-agent-257-family-selftest — B --repo ., B --stabs, B --catalog, B --sintaksis, B --installation, context.py, каждый rc0. Обязательная --live приёмка отдельного стенда — до включения/done, не платная CI-синтетика.

## Зоны и порядок

ЗОНА architect: contracts/257-stend-agent.md fixtures/workshop_project/stend_agent_257/
ЗОНА implementer: ops/server/stend/agent/ ops/server/stend/adapter/stend_adapter.py ops/server/stend/adapter/deploy.schema.json ops/server/stend/config/deploy.json.example ops/server/install.sh ops/server/README.md
ЗОНА orchestrator: registry/ci-steps.tsv registry/ci-zamery.tsv .github/workflows/ci.yml
ЗОНА critic: verdicts/critic/
ЗОНА adversary: verdicts/adversary/
ЗОНА reviewer: verdicts/review/

Пересечение с 254: минимально adapter stage/ready, необязательный deploy.agentConfigFile, его example, инвентарь install/README и CI-строки новой семьи. Base Compose/protocol.schema.json/stend_avto.py/юниты/старые фикстуры254 не меняются. Строки старых предметов/режимов сохраняются. Новая логика и возможный root-path adapter локализованы в agent/, не дублируют deployment engine254.

Порядок: architect → critic → freeze → поставка внешних интерфейсов AGENT-HOST/owner-bindings → implementer → CI orchestrator → adversary/reviewer → обязательная live приёмка/консультант → только операторская opt-in установка и включение. Контракт не является разрешением на enable.

<!-- BEGIN FROZEN CENSUS -->
ПЕРЕСЕЧЕНИЕ architect: contracts/257-stend-agent.md — 993 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/stend_agent_257/ — 054 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/stend_agent_257/ — 055 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/stend_agent_257/ — 105 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: ops/server/README.md — 074 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: ops/server/README.md — 081 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: ops/server/README.md — 085 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: ops/server/README.md — 093 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: ops/server/README.md — 175 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: ops/server/README.md — 186 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: ops/server/README.md — 189 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: ops/server/README.md — 196 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: ops/server/README.md — 199 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: ops/server/README.md — 234 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: ops/server/README.md — 244 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: ops/server/README.md — 245 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: ops/server/README.md — 254 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: ops/server/README.md — 997 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: ops/server/install.sh — 074 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: ops/server/install.sh — 081 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: ops/server/install.sh — 090 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: ops/server/install.sh — 093 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: ops/server/install.sh — 186 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: ops/server/install.sh — 189 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: ops/server/install.sh — 196 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: ops/server/install.sh — 254 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: ops/server/stend/adapter/deploy.schema.json — 254 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: ops/server/stend/adapter/stend_adapter.py — 254 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: ops/server/stend/agent/ — 254 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: ops/server/stend/config/deploy.json.example — 254 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 002 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 003 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 004 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 005 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 006 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 007 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 008 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 011 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 015 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 016 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 020 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 021 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 027 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 036 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 038 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 039 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 040 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 043 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 045 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 057 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 058 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 059 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 060 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 062 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 063 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 070 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 071 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 072 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 078 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 083 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 084 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 087 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 090 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 092 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 093 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 094 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 095 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 099 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 100 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 109 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 110 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 112 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 114 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 140 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 141 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 142 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 145 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 146 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 147 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 148 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 149 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 153 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 154 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 157 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 158 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 159 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 163 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 166 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 167 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 168 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 169 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 170 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 171 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 172 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 173 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 174 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 175 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 177 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 178 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 181 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 182 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 184 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 185 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 186 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 187 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 188 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 189 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 190 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 191 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 192 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 193 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 195 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 196 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 197 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 198 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 199 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 200 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 201 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 203 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 204 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 205 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 206 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 207 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 208 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 209 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 210 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 211 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 212 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 217 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 218 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 219 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 221 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 222 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 223 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 224 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 226 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 227 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 228 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 229 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 231 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 232 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 233 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 234 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 235 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 236 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 238 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 239 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 241 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 242 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 243 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 244 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 245 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 246 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 247 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 248 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 249 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 250 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 251 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 252 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 254 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 255 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 256 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 994 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 995 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 996 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 997 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 998 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 083 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 084 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 087 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 090 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 092 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 093 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 094 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 095 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 103 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 110 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 112 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 113 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 114 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 140 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 141 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 142 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 143 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 145 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 146 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 147 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 148 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 149 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 153 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 154 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 157 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 158 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 159 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 163 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 166 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 167 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 168 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 169 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 170 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 171 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 172 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 173 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 174 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 175 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 177 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 178 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 181 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 182 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 184 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 185 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 186 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 187 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 188 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 189 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 190 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 191 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 192 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 193 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 195 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 196 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 197 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 198 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 199 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 200 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 201 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 203 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 204 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 205 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 206 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 207 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 208 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 209 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 210 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 211 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 212 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 217 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 218 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 219 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 221 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 222 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 223 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 224 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 226 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 227 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 228 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 229 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 231 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 232 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 233 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 234 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 235 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 236 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 238 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 239 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 241 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 242 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 243 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 244 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 245 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 246 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 247 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 248 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 249 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 250 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 251 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 252 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 254 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 255 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 256 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 994 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 995 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 996 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 997 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 998 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 114 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 140 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 141 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 142 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 143 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 145 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 146 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 147 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 148 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 149 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 153 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 154 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 157 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 158 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 159 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 163 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 166 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 167 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 168 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 169 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 170 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 171 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 172 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 173 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 174 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 175 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 177 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 178 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 181 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 182 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 184 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 185 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 186 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 187 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 188 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 189 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 190 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 191 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 192 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 193 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 195 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 196 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 197 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 198 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 199 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 200 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 201 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 203 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 204 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 205 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 206 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 207 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 208 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 209 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 210 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 211 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 212 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 217 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 218 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 219 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 221 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 222 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 223 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 224 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 226 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 227 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 228 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 229 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 231 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 232 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 233 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 234 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 235 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 236 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 238 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 239 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 241 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 242 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 243 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 244 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 245 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 246 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 247 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 248 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 249 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 250 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 251 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 252 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 254 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 255 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 256 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 995 только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются
<!-- END FROZEN CENSUS -->

ПРОВОДКА:
- guard=fixtures/workshop_project/stend_agent_257/red_stend_agent_257.sh
ПРОВОДКА-ЭНФОРСМЕНТ: enforcement opt-in candidate agent/LLM readiness и ответа через backend; новых общих норм роли нет. Runtime consumer — adapter254 stage/ready, CI-проводка семьи — orchestrator после реализации.

## Предпосылки / NEEDS_ENV

ПРЕДПОСЫЛКИ:
- setting AGENT-HOST, хозяин сессия Complior-agent (m4993): поставленные image@sha256, команда старта, порт, healthCommand, no-LLM checkCommand с настоящим private API обращением и закрытым отказом без credential, engine schema/role/bootstrapCommand; полный AGENT_CONFIG_FILE с reviewed prompt/accounting/finite limits/инструкциями/EU-ZDR профилем. Сейчас есть библиотека, не daemon; отсутствие интерфейса — NEEDS_ENV rc2.
- setting AGENT-HOST решает B4: поддержанный native-prefix endpoint либо root-path переходник. Для второго сессия агента передаёт точную root/TLS/CA/порт/env спецификацию; implementer257 ставит этот компонент в agent/ и предъявляет сохранение /api/v1/body/Authorization. Неопределённый либо непоставленный интерфейс — NEEDS_ENV rc2; HTTP на Docker hostname не выдаётся за разрешённый loopback127.
- setting Complior-back, хозяин сессия бэка: восемь оставшихся agent-owner-bindings → SUPPLIED, настоящий опубликованный chat-m1 create/submit/listTurns wire и приватные endpoints, service admission/сроки/узкие пулы/DDL/bootstrap, scope/notice exposures/бюджет тестового аккаунта. Изменения продукта не входят в257; отсутствие владельца/маршрута не заменяется фейком или SQL.
- setting Оператор станции: существующий OPENROUTER_API_KEY уже есть в приватном secrets.env; только оператор/установка копирует нужный ключ без stdout/xtrace в отдельный env0600 вне Git. Нового аккаунта/ключа не создаём; приватный источник эта пачка не открывает. service credential выпускается при первом подъёме canonical helper и доставляется по закрытому каналу; оператор задаёт конечные keyNotBeforeMs/keyExpiresAtMs и выполняет audit245 перед rollout.
- setting Оператор/AGENT-HOST/консультант, R-1017: политика llmPolicy version=1/scope=STEND-CHAT и совпадающий standLlmPolicy поставленного AGENT_CONFIG_FILE; host потребляет AGENT_STAND_LLM_POLICY_JSON и до модельного запроса обеспечивает 8192/512 токенов, не более $0.01 на попытку, syntheticOnly=true. До live обязателен подтверждённый операторский жёсткий суточный лимит $2 для этого scope/версии; при возможности лимит самого ключа OpenRouter не выше $2. Учет/резервирование стоимости — внешний accounting AGENT-HOST и оператор, не выдуманный API биллинга стенда; без поставки/подтверждения консультантом NEEDS_ENV, enable запрещён.
- setting Оператор/AGENT-HOST: migrationEnvFile0600, отдельные engine role/schema/password, собственный PG18 volume и полный профиль; никакой суперпользовательской runtime DATABASE_URL. Реальные audit привилегий и идемпотентный повтор обязательны до done.
- setting Оператор/консультант: пароль подтверждённого тестового аккаунта254, secretFile0600, действующие публичные согласия и лимиты; вход по паролю, Brevo не на критическом пути уже подготовленного аккаунта. Реальные документы клиентов блокируются PILOT-GATES.
- setting Среда как254: Python3/jsonschema/PyYAML/Git/bash/Node24/shellcheck для синтетики; Docker/Compose/PG18/Caddy/собственный туннель и DNS для отдельного live-кандидата. Существующие F0/stand-f0-tunnel/expo-qr-go не трогаем. Новых GitHub secrets/variables/environments/settings не нужно.

## Запрос строки плана

Owner-каналу через консультанта до freeze: `257\t3\tдо V-2\t254\t<owner-plan-commit>\tautonomy` (TAB вместо escape). Назначение: «STEND-AGENT: реальный Complior-agent в отдельном кандидате254 и EU OpenRouter/Mistral, password→chat→backend→agent→LLM; исключение R-1008, маршрут R-1011/R-0550; AGENT-HOST и включение owner-bindings — внешние предпосылки». registry/plan.tsv этой пачкой не меняется.

## Модель угроз

ЗАЩИЩАЕТ:
- Выдача health/receipt/чужого turn за ответ своего запроса: отдельный service-probe, identity-bound ANSWERED и наблюдение HTTP на обязательном live.
- Смешение секретов и полномочий: приватные env-файлы, backend hash-only, отдельные engine/private API роли и закрытый алфавит выводимых строк.
- Подмена первичного отказа диагностикой cleanup или внешних команд: полная матрица process/HTTP faults, сохранение rc/причины и запрет внешнего stderr/argv/исключений наружу.
- Изменение прежнего работающего F0/254: отдельный candidate overlay/PG, opt-in install и буквальное сравнение защищённых байтов/идентичностей на внешнем шве.

НЕ ЗАЩИЩАЕТ:
- Подлинность происхождения семантически правдоподобного ответа ИИ и качество модели: cognitive-only, ловец консультант и внешние provider/accounting свидетельства live; текст ответа сам по себе не криптографическое доказательство LLM.
- Доступность/цена/политика хранения OpenRouter, сети и туннеля во времени: cognitive-only, ловец оператор/консультант на --live; зелёная синтетика не обещает доступный провайдер.
- Фактическое списание OpenRouter и суммарный суточный расход параллельных/внешних клиентов ключа: синтетика проверяет обязательные числовые потолки, доставку политики и одну отправку turn, не финансовый ledger. Ловец consultant/operator — внешнее резервирование попытки ≤$0.01, жёсткий дневной лимит ≤$2 и по возможности лимит ключа до --live/enable.
- Компрометация доверенных host/root/PATH/профиля/image или валидности операторского согласования: cognitive-only, ловец reviewer/изоляция станции и консультант перед enable.
- Продуктовая корректность agent-host, business owners, auth/RLS, визуальная iPhone-точность чата и допуск клиентских документов: ловцы продуктовые контракты/PILOT-GATES; stand live не заменяет клиентский пилот.
- Синтетические canned PG-аудиты не доказывают реальные grants/идемпотентность, а API no-LLM marker не доказывает отсутствие скрытого egress в чужом daemon: ловец реальная host/PG приёмка сессии агента и оператор --live перед done.

## Незаполненные требования:
- Critic/freeze, production и CI-проводка идут после сдачи этой авторской пачки; не являются выполненными этой моделью.
- Внешние AGENT-HOST/B4/profile/engine и восемь owner-bindings/chat wire — поставка названных хозяев, до неё NEEDS_ENV, не временная заглушка продукта.
- Строка плана owner-каналом; настоящее live свидетельство и audit245/PG; независимые суды и согласование консультанта до enable/done.
