# Контракт 254 v4 — STEND-AVTO: main → проверенный стенд F0

ПРОДУКТ: станция
КЛАСС ЗАДАЧИ: смешанный — обвязка и инвентарь; architect сдаёт контракт/красный канон, production после freeze пишет implementer.
КЛАСС РИСКА: рисковый — авторизация тестового входа, безопасность deployment credentials и изоляция БД.
АРХИТЕКТУРА: нет компонента (станционная обвязка вне продукта).
СДАЧА: fixtures/workshop_project/stend_avto_254/SDACHA.md
КОНТЕКСТ: R-0890 п.6, R-0893 п.13, R-0905 через консультанта. BASE=c73fb06979c6f2e8aeac0527998f06c8f14e983d; HANDOFF отражает более старый main. Дерево и kontrol задают состояние/порядок. R-0905 разрешает начать без 248/251/252, но не включать станционные юниты без приёмки.

## Существующее

- До кода просмотрены contracts/, registry/plan.tsv, scripts/, fixtures/, ops/server/, wip и открытые PR. 109/stend_109 дают PG18, bootstrap-before-API, NEEDS_ENV и различение живого факта/синтетики; не дают двухрепозиторного триггера/публикации. Реестр плана не содержит STEND-AVTO. PR dev-harness #1755/#1756/#1758/#1528 не реализуют стенд; открытого Complior-back PR с 261 нет.
- Complior-back 2578b1d8ebe8de25c2021cde2fdfa89b3be671c8 прочитан git show из /home/harness/projects/Complior-back: .harness/contracts/261-stend-avto.md, back_stand_auto_261/{reference.cjs,world.cjs,journey.cjs}. Переиспользуются timer + Git first-parent, candidate DB и release-порты. Продуктовый server/infrastructure/stand/ НЕ переносится: R-0893 требует ops/server. Reference 261 берёт первый pending; здесь одна сборка последней пары с полным журналом backlog. wire.mjs не доказательство входа.
- Живые build.sh/up.sh/docker-compose.yml/stand.sh прочитаны ТОЛЬКО как файлы в /home/harness/dev-harness-projects/complior-back-2/wt/wip-136-demo/tmp/stand-f0. build: fetch main → checkout SHA → npm ci --ignore-scripts → Dockerfile; up: PG18 → server/infrastructure/deployment/bootstrap.js → tests/tools/role-bootstrap.js → API → /health/ready. Есть mutable image complior-back:stand-f0, общий volume stand-f0_pgdata и API 127.0.0.1:18080. Повтор этих скриптов не blue/green; их не вызываем/не правим. Сетевых команд/пересборок/рестартов F0 не выполнялось.
- ops/server/install.sh уже имеет отдельные режимы установки, ENV-швы адресатов и sha256-перечитывание; README — единый инвентарь; validators.tsv закрепляет ВАЛИДАТОРЫ, не хеши устанавливаемых скриптов. Новых валидаторов не нужно. Frozen-обязательства сохраняются, чужие режимы не меняются. Пересечения подтверждены context.json через git show frozen commit:contract, не памятью.
- 248 даёт форму SDACHA/CLI батареи; 252 прочитан из wip/252/architect (на BASE его файла нет). validate_std.sh и parsing_hygiene_battery/lib.sh переиспользуются. А-59: TMPDIR с fallback; А-67/А-111/А-373: capture вместо раннего grep в pipeline; Н-217: сервис не source-ит пользовательский харнесс под root.
- architecture.lock.json бэка: snapshot21, commit 49ee040e4e148983e9a446a4c3110e2ac38389a6. Из /tmp/dev-harness-verify/kit21 через git show прочитаны reference/reuse-adoption-plan.md (blob e2f4594f673c76365e8e186ae3b289470651267e) и system/containers.js (blob b4b73f0c1d15f48df7099d80d0291e9dd4868bae). Модель описывает продуктовые api/migrator/mobile и environmentRegistry БД, не host-сборщик dev-harness. Это не новая операция контейнера и не L3. Reuse §1 разрешает ТЕКУЩИЙ auth adapter для синтетического MVP, §3 откладывает betterAuth() до новых auth-функций: ошибочное требование 261 о предварительном auth-cutover НЕ наследуется. Новую auth-реализацию не пишем.
- Моб main 68b68345ddc08b59ed372b778bf8d20ba382adb4: mobile/package.json имеет build=expo export --platform web, puppeteer-core; .maestro/cmp-mob-165-http-vkhod.yaml даёт A01→A02→A05 и f0-w01. Его wire-ветвь заканчивается недоступным профилем: не зелёный контроль главной. Используем настоящий web export против candidate API, не mock.
- Исправительный круг Crit254a/v1: существующий reference.py пишет фазовый attempt, adapter.py свидетельствует порядок/эффект; прежний source-failed ошибочно запрещал этот attempt. Прежний live.cjs доказывал только browser, не reconcile. promotion.cjs переиспользует этот browser и публичный шов И7, Docker inspect/PG18 pg_dump и inotifywait; измеряет два реальных reconcile на отдельном контуре. Обещание — сохранение прежнего результата при отказе и одна публикация точной пары после входа; наблюдение — до/после deployment/DB/preview/checkpoint/upstream, HTTP и порядок внешних файловых эффектов в памяти проверяющего. Frozen-пересечения/зоны ниже не расширяются.
- v3, R-0973: сверены contracts/, registry/plan.tsv (254 уже есть), scripts/, fixtures/, ветки 254 и открытые PR (поиск 254: пуст). И6/И7, red_stend_avto_254.sh и verify.py переиспользуются, production не правится этой пачкой. В ops/server/stend/compose/docker-compose.candidate.yml role-bootstrap исполняет tests/tools/role-bootstrap.js из ${IMAGE}, но Dockerfile/.dockerignore Complior-back f7bd0cc8f17da8575f76fd929dc9cda433986d02 оставляют только package/config/server/app и node_modules; WORKDIR=/app. tests/tools есть в Git, в COPY-наборе его нет. Новый статический барьер замыкания использует побайтный канон этих build-файлов; их смена даёт rc2 NOT_IMPLEMENTED до обновления канона. Прежняя синтетика не наблюдала этот стык; --live остаётся единственным доказательством внешнего эффекта.
- Продолжение v3: contracts/109-cmp-bck-004-stend-evidence.md и fixtures/workshop_project/stend_109/ уже задают PG18, migration-before-API и раздельные DDL/API роли; contracts/254-stend-avto.md v2 И1–И7, protocol.schema.json, probe.py, regressions.py, installation_cases.py и promotion.cjs сохраняются, И8 переиспользуется без дублирования. registry/plan.tsv содержит 109/235/254. contracts/235-zakryt-spawn.md и fixtures/workshop_project/zakryt_spawn_235/ — смежный станционный барьер, не deployer; его CI-пересечения сохраняются. Источник новых конфигурационных отказов — /tmp/dev-harness-verify/stend/spike/REPORT.md (01–13, F01–F07), не реализационный канон для копирования. Обещание И9–И12 — замкнутая конфигурация и настоящий посев/вход на отдельном кандидате; наблюдение статики — разобранные YAML/JSON/AST, перехваченные build/env-вызовы и callback реальной probe под Node. Посев, доставка письма, постоянство ссылки, PG/HTTP/UI и публикация требуют --live/оператора; прежние frozen И1–И8 не ослабляются.

## Предмет и решение

Один результат: после новых first-parent origin/main бэка или моба автоматически собранная последняя пара SHA доступна по согласованному preview ТОЛЬКО после настоящего входа и видимой главной. Наблюдаются rc, внешние release-вызовы, deployment+DB, checkpoint, журнал и приватная сводка; статика установки не доказывает HTTP/UI.

Выбран blue/green: самостоятельный successor F0 со своим стабильным upstream (не занятый 18080), candidate Compose project/network/volume/портом и стандартным reverse proxy Caddy. Старый F0:18080 и stand-f0-tunnel нетронуты до отдельного согласованного окна. expo-qr-go остаётся у консультанта. Используем готовые Docker Compose, Git, flock/systemd/Caddy вместо своих движков. При провале candidate удаляется адресно, предыдущие image/DB/config остаются. Откат тега при общей мутированной DB не принимается.

## Инварианты

И1. Timer опрашивает refs/heads/main обоих GitHub repo не реже раза в 60 секунд и после старта. Источник — fetch origin main и first-parent диапазон от принятой пары до fetched main, не HEAD checkout/feature refs/теги. Несколько изменений → одна сборка последней пары, каждое изменение каждого repo отдельно в append-only journal.jsonl (back затем mob, хронологически внутри repo). Side-parent коммиты отдельно не журналируются. Без целей SKIP rc0 без build/публикации/изменения прежнего результата; повтор идемпотентен. Неизвестный либо не first-parent checkpoint → RED: SOURCE_FAILED rc1 без deployment-эффекта. Начальная принятая пара — операторская проверенная запись, не угадывание HEAD.

И2. Один межпроцессный kernel flock на stateDir охватывает fetch→проверки→promotion→checkpoint. Занято → BUSY rc0 без чужих записей; падение владельца не оставляет вечный замок. Timer и ручной reconcile используют один путь.

И3. build → stage → ready → login → home → promote. Backend — Dockerfile выбранного SHA с существующими bootstrap/role-bootstrap; mobile web export — выбранного mob SHA с EXPO_PUBLIC_API_MODE=http и candidate API URL. Никаких latest/произвольного checkout после выбора. До ready/login/home активные upstream/DB неизменны и доступны. Провал → RED: BUILD_FAILED|STAGE_FAILED|READY_FAILED|LOGIN_FAILED|HOME_FAILED|PROMOTE_FAILED rc1; active/checkpoint/preview не продвигаются, следующий tick повторяет цель. Безусловная гарантия сохранения прежних active/upstream/checkpoint/preview распространяется на отказы фаз и одиночный отказ записи после promote при доступной компенсации (откат/компенсационный promote прежней пары успешен). Двойной отказ — после успешного promote отказ записи публикации и последующий отказ компенсационного promote прежней пары — исключение с остаточным риском К-16 (см. «НЕ ЗАЩИЩАЕТ»): обязательны честная диагностика RED: PROMOTE_FAILED rc1 и приватный attempt.json; сохранение прежних active/upstream, доступность после discard и автоматическое восстановление следующим tick не гарантируются, требуется операторское восстановление до возобновления публикаций. Остальные И3/И5, одиночные отказы с доступной компенсацией, запрет преждевременной публикации, отдельная БД и фазовые отказы не ослабляются. NEEDS_ENV → UNMEASURABLE: NEEDS_ENV rc2, не успех/пойманный дефект. stdout subprocess не становится публичным отчётом.

И4. Вход: браузер нового mobile export, реальный candidate API/PG18, тестовый аккаунт из приватного ENV. A01→A02→A05: неверный пароль не открывает главную, верный даёт backend session и видимый f0-w01; fresh anonymous browser главную не получает. Storage очищен между контролями; наблюдаются запросы именно candidate API, screenshot+SHA/URL/время+rc. /health/ready и GET /v1/session по отдельности не заменяют этот путь. Нет окружения/аккаунта/Chromium → rc2 NEEDS_ENV; сломанный вход/главная → rc1. Никаких SQL-вставок sessions, adapter.api, wire.mjs, mocked auth или новой самописной auth-ветви.

И5. Единственное место выдачи владельцу — stateDir/preview.json (0600, stateDir0700): version=1, back,mob (SHA40), builtAt (UTC ISO8601), previewUrl,apiUrl,login={email,credentialRef}. credentialRef — ссылка на согласованный приватный ENV/хранилище, не пароль. Атомарное обновление ТОЛЬКО после проверок/promotion. При валидном config каждый RED/NEEDS_ENV, включая SOURCE_FAILED, обязательно отдельно записывает приватный attempt.json={target,at,rc,reason} с закрытой причиной; preview остаётся побайтно прежним. SOURCE_FAILED не меняет checkpoint, preview, deployment, БД, журнал и публикации: обязательный attempt — единственное исключение, не deployment-эффект. Неконформный config отвергается до доверия stateDir. Ни пароль, ни bearer, ни DB/Git secret не попадают в дерево/argv/вывод/status. Данные синтетические.

И6. Runtime/юниты/compose/proxy/probe/config schema — ops/server/stend/; точка входа ops/server/user/stend-avto. Только opt-in install.sh stend-avto с sha256 источника/адресата и verify-stend-avto, без автоматического enable/start. README: файлы/назначения/адресаты/логи/вкл/выкл/rollback/приватная сводка. stand-f0-tunnel/expo-qr-go не устанавливаются, не редактируются, не останавливаются; старые режимы и validators.tsv сохраняются. Синтаксис — validate_std bash, systemd-analyze verify; Compose — docker compose config.

И7. Публичный шов fixture: `bash ops/server/user/stend-avto reconcile --config ABS_JSON`; config/response грамматика — protocol.schema.json этой семьи, production schema — побайтная копия канона, не второй словарь. Config: version,stateDir,back,mob,adapter,previewUrl,apiUrl,email,credentialRef,secretFile. back/mob — operator-owned checkout; adapter — доверенный executable, JSON stdin {version,operation,target:{back,mob}}, response целиком {version,ok,reason,candidate}. Закрытые operation/reason — схема. Неизвестное/лишние поля/двойной ключ/мусор после JSON → RED: FORMAT_CHANGED rc1. Пути абсолютные, значения без CR/LF/NUL; строки сравниваются литерально, структурный JSON исключает коллизию разделителя. Производственный adapter — настоящий Compose/browser/proxy; fixture adapter только граница внешнего эффекта, не доказательство входа.

И8. Замыкание образа: любой исполняемый путь сервиса кандидатного compose внутри ${IMAGE} либо входит в COPY-набор Dockerfile бэка с учётом .dockerignore, либо поступает read-only bind-монтированием из ${BACK_CHECKOUT} выбранного бэка. role-bootstrap получает ${BACK_CHECKOUT}/tests/tools:/app/tests/tools:ro (WORKDIR образа /app); adapter доставляет BACK_CHECKOUT из deploy.backCheckout через существующий compose_values/render, как IMAGE/API_PORT. Продуктовый Dockerfile не расширяется тестами. Статическое замыкание — необходимое условие, не доказательство запуска; --live остаётся единственным доказательством внешнего эффекта (R-0973).

И9. Замыкание окружения кандидата: внеобразные migrations/ и tests/tools читаются bootstrap/role-bootstrap/api только через read-only bind из ${BACK_CHECKOUT} выбранного SHA (tests/tools — И8). bootstrap и role-bootstrap получают MIGRATION_DATABASE_URL, ROLE_NAME и ROLE_PASSWORD; api — созданную узкую роль, не PG-superuser, и NODE_ENV=development|test для loopback/http. PG18 volume — /var/lib/postgresql. Web-export исполняется в mobileRoot (корень приложения выбранного моба), Metro cache частный для каждой сборки, не общий между кандидатами. Checkout — отдельные писаемые клоны стенда /home/harness/stend-src/…, не рабочие деревья оператора/продукта (build меняет checkout). API доверяет своему Caddy через явно заданный TRUSTED_PROXIES; конфигурационная клетка проверяет наличие, реальную принадлежность proxy/корректность адресов доказывает live.

И10. Посев робота: после stage/ready и до первого login adapter создаёт одну и ту же подтверждённую учётную запись из config.email на каждой свежей кандидатной БД публичным auth-путём sign-up → send-verification-email → verify-email. Код берётся из синтетического sink ВНУТРИ контейнера только на время посева. После возможного переключения на synthetic обязательна попытка возврата на provider на всех исключительных путях, включая частично успешное переключение; при работоспособном восстановлении provider проходит ready/reload до browser. Первичный отказ seed сохраняет тип/rc/причину и traceback; вторичный отказ восстановления отмечается закрытой диагностикой без секретных деталей и не подменяет первичный. Успех seed при отказе восстановления также не даёт успеха кандидата. После любого отказа seed/восстановления browser/promote не выполняются. Отдельная конечная граница И10 (R-1000): если после отказа seed сама исполняемая попытка восстановления отказала, успешность автоматического возврата provider при отказавшем внешнем механизме не гарантируется; требуется операторское восстановление до повторного допуска кандидата (К-16 seed, см. «НЕ ЗАЩИЩАЕТ»), не расширение исключения И3. Повтор на той же БД идемпотентен. Пароль читается только из secretFile (0600), не попадает в дерево/argv/вывод/журнал; preview.json содержит только login={email,credentialRef}. И4 сохраняется: никаких вставок sessions, mocked auth, новой auth-ветви; вход затем настоящий через браузер. Статическая клетка доказывает только достижимость литералов публичных маршрутов и лексический порядок вызова seed до browser, не факт посева/подтверждения/идемпотентности/восстановления канала.

И11. Same-origin и отдельная внешняя ссылка: export печёт origin превью кандидата; API идёт через его Caddy, не междоменным браузерным вызовом порта API (в продукте нет CORS). Probe наблюдает API как на origin порта API, так и на origin превью, но не чужом origin. ALLOWED_ORIGINS сохраняет операторские origin и включает origin кандидата и внешний origin согласованного previewUrl. Стенд имеет собственный tunnel/unit на свой preview, отдельный от stand-f0-tunnel/F0:18080; постоянная ссылка ведёт на последнюю проверенную версию через стабильный upstream, а не текущую непроверенную сборку. Именованный Cloudflare tunnel с приватным токеном и DNS-именем — предпосылка оператора/владельца; без неё NEEDS_ENV rc2, не выполненное обязательство. Quick tunnel со случайным адресом на каждый старт постоянством не считается. Статика origin не доказывает внешний доступ/туннель.

И12. Канал почты владельца: рабочий кандидат использует AUTH_EMAIL_CHANNEL=provider; владелец регистрируется своим email и получает код через настроенный Brevo. deploy.schema требует emailEnvFile — абсолютный путь к приватному файлу оператора (0600) с ключами из того же защищённого источника, что у текущего стенда. Compose получает этот файл вторым env_file после частного кандидатного окружения; adapter передаёт только путь, значения не копирует в дерево/argv/вывод/журнал. Отсутствие файла/ключей — NEEDS_ENV rc2. Статика доказывает схему/проводку/настройку канала, не отправку и получение письма.

## Приёмочный критерий

B = `bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh`. Синтетические мировые пробы без сети, со своей .git и управляемыми origin; ожидания rc/событий/preview/active/journal держатся в памяти до субъекта. TMPDIR=${TMPDIR:-/tmp/dev-harness-verify}. Конформный контрпример: собственные Git main histories, валидный протокол и инвариантность к значениям SHA/путей/аккаунта; распознавание конкретной фикстуры недопустимо. Связи стаб→различающий вход только в коде, не frozen-перечень.

- Дано честная модель; когда B --model; тогда rc0 FAILURES 0: оба источника, backlog, повтор/skip, каждый фазовый отказ, SOURCE_FAILED с обязательным attempt, NEEDS_ENV, неверный формат и два процесса различены реальным эффектом.
- Дано полный честный контроль и адресные мутации; когда B --stabs; тогда rc0 ZHIVYH 0: отсутствие attempt при SOURCE_FAILED и фазовых RED/NEEDS_ENV, запись checkpoint/preview при SOURCE_FAILED и остальные связанные входы красны своей причиной, честный сосед зелён. Оракул live-измерения отдельно различает отсутствие reconcile/счётчика/DB-свидетельства, изменение прежнего DB/deployment/preview, число/порядок публикаций и точную пару. Эти клетки не выдают синтетику за live; rc2 среды не засчитывается поимкой.
- Дано BASE без механизма; когда B --repo .; тогда rc1 RED: SUBJECT_MISSING. После реализации та же команда → rc0 FAILURES 0; B --catalog и B --sintaksis → rc0. Будущие собственный/чужой frozen-теги не меняют результат собственного Git-мира.
- `bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --repo . --case back` → красная: RED
- Правило: bash fixtures/workshop_project/stend_avto_254/hygiene.sh; bash scripts/check_spec_ready.sh . contracts/254-stend-avto.md; bash scripts/check_provodka.sh --grammar . contracts/254-stend-avto.md; bash scripts/check_sdacha.sh . contracts/254-stend-avto.md --run — каждый rc0. pre_critic запускает orchestrator на закоммиченном кандидате.
- После реализации B --installation → rc0: opt-in установка в одноразовые адресаты, verify-stend-avto зелён; порча каждого установленного файла отдельно → rc1; protected units неизменны. До реализации → rc1 RED, не имитация установки моделью.
- После реализации, только отдельный одноразовый candidate-контур: B --live --config ABS_JSON → rc0 MEASURED: PROMOTION_LOGIN_HOME только после двух реальных вызовов reconcile И7: отказ настоящего RED candidate и успех другой pending-пары. До/после отказа прежние deployment/БД/preview/checkpoint/upstream побайтно либо по стабильному fingerprint неизменны, HTTP доступен, публикаций 0. При успехе browser candidate доказывает неверный пароль/anonymous refusal и login→f0-w01 до promotion; upstream публикуется ровно один раз, preview.json обновляется ровно один раз после upstream и входа, HTTP/preview/checkpoint несут точную ожидаемую пару SHA. Счётчик — независимый inotifywait на окончательные upstream/preview пути, deployment — Docker inspect, DB — детерминированный pg_dump PG18; ожидаемое прежнее состояние хранится в памяти до reconcile. Отсутствие любой измерительной предпосылки → rc2 UNMEASURABLE: NEEDS_ENV: CANDIDATE_MEASUREMENT, нарушение эффекта → rc1 RED. Формат приватного операторского входа и подготовка контура — SDACHA.md §Живой шов. Живой F0 владельца этой командой не используется.
- CI после реализации, orchestrator: step check:stend-avto-254-family-selftest — B --repo ., B --stabs, B --catalog, B --sintaksis, B --installation и context.py; каждый rc0. --live — обязательная станционная приёмка до включения/done, не CI-синтетика.
- Правило И8: `python3 -B fixtures/workshop_project/stend_avto_254/image_closure.py --compose ops/server/stend/compose/docker-compose.candidate.yml --back-checkout "$BACK_CHECKOUT"` (BACK_CHECKOUT — checkout выбранного бэка с каноническими build-файлами) → rc0 IMAGE_CLOSURE 0 после исправления; отсутствие исполняемого файла в образе/монтировании, неверный источник либо writable mount → rc1 с именованной причиной. `B --model`, `B --stabs` и `B --repo .` включают замыкание и доставку checkout; после исправления каждый rc0. Смена канона/неподдержанная грамматика → rc2 NOT_IMPLEMENTED, не успех.
- Правило И9–И12 (конфигурационный шов): `python3 -B fixtures/workshop_project/stend_avto_254/environment_cases.py --repo .` → до реализации rc1 с именованными причинами; после реализации rc0. `python3 -B fixtures/workshop_project/stend_avto_254/environment_cases.py --selftest`, B --model и B --stabs → rc0; каждый адресный стаб красен своим входом, честный сосед/эквивалентная запись зелёные. Это не доказательство seed/браузера/почты/туннеля; --live остаётся единственным доказательством внешнего эффекта.
- Дано отдельный candidate с исправленным web session storage, приватным secretFile0600 и provider env0600; когда B --live --config ABS_JSON на свежей БД и затем на той же БД; тогда rc0 только после публичного подтверждения одной и той же учётки, browser login→f0-w01 и сохранения рабочего provider-канала (И4/И10). Неверный пароль/anonymous — отказ без главной; отказ посева/восстановления — без browser/promotion, с сохранением первичных типа/rc/причины (PhaseFailed LOGIN_FAILED → rc1 LOGIN_FAILED, NeedsEnv → rc2 NEEDS_ENV). При отказе самой попытки восстановления после отказа seed оператор восстанавливает provider до повторного допуска кандидата; успешность внешнего восстановления не гарантируется. Без измерительных предпосылок — rc2 NEEDS_ENV, не успех.
- Правило И10: `B --repo . --case robot-cleanup-needs-env`, `B --repo . --case robot-cleanup-phase-failed`, `B --repo . --case robot-cleanup-unexpected` и `B --repo . --case robot-cleanup-partial-switch` → каждый rc0 CELL <имя> GREEN: попытка synthetic→provider, ready/reload при успешном восстановлении, первичный тип/rc/причина/traceback и отсутствие browser после отказа. `B --repo . --case robot-cleanup-success-restore-failed`, `B --repo . --case robot-cleanup-needs-env-restore-failed` и `B --repo . --case robot-cleanup-phase-restore-failed` → каждый rc0 CELL <имя> GREEN: успех при отказе restore не выдаётся, двойной отказ сохраняет primary и закрыто отмечает secondary, browser не вызывается. Это наблюдение попытки и политики исключений на внешнем процессном шве, не свидетельство успешного восстановления отказавшего контейнера; операторская граница К-16 seed остаётся обязательной.
- Дано F01 без web-реализации expo-secure-store в мобе; когда B --live --config ABS_JSON на таком candidate; тогда честный rc1 HOME_FAILED (видимая f0-w01 недостижима), не PASS по одному backend sign-in200. Исправление моба — внешняя продуктовая предпосылка, вне 254; И4 не ослабляется.
- Дано собственный именованный туннель, DNS и provider credentials; когда оператор открывает постоянный previewUrl извне и регистрируется своим email; тогда последняя проверенная пара и письмо Brevo доступны, чужой origin получает отказ API403; без именованного туннеля/DNS/приватного файла — NEEDS_ENV rc2. cognitive-only: ручная внешняя приёмка с остаточным риском недоступности DNS/провайдера; ловец оператор/консультант до enable, не синтетическая зелень.

## Зоны и порядок

ЗОНА architect: contracts/254-stend-avto.md fixtures/workshop_project/stend_avto_254/
ЗОНА implementer: ops/server/stend/ ops/server/user/stend-avto ops/server/install.sh ops/server/README.md
ЗОНА orchestrator: registry/ci-steps.tsv registry/ci-zamery.tsv .github/workflows/ci.yml
ЗОНА critic: verdicts/critic/
ЗОНА adversary: verdicts/adversary/
ЗОНА reviewer: verdicts/review/

Порядок: architect → critic → freeze → implementer → CI orchestrator → adversary/reviewer → candidate live-приёмка → согласование с консультантом → установка/включение оператором. Продуктовые репозитории, docs/owner, устав/план и живые юниты не меняются.

<!-- BEGIN FROZEN CENSUS -->
ПЕРЕСЕЧЕНИЕ architect: contracts/254-stend-avto.md — 993 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/stend_avto_254/ — 054 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/stend_avto_254/ — 055 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/stend_avto_254/ — 105 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: ops/server/README.md — 074 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: ops/server/README.md — 081 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: ops/server/README.md — 085 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: ops/server/README.md — 093 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: ops/server/README.md — 175 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: ops/server/README.md — 186 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: ops/server/README.md — 189 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: ops/server/README.md — 196 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: ops/server/README.md — 199 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: ops/server/README.md — 234 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: ops/server/README.md — 244 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: ops/server/README.md — 245 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: ops/server/README.md — 997 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: ops/server/install.sh — 074 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: ops/server/install.sh — 081 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: ops/server/install.sh — 090 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: ops/server/install.sh — 093 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: ops/server/install.sh — 186 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: ops/server/install.sh — 189 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: ops/server/install.sh — 196 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: ops/server/user/stend-avto — 074 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 002 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 003 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 004 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 005 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 006 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 007 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 008 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 011 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 015 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 016 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 020 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 021 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 027 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 036 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 038 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 039 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 040 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 043 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 045 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 057 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 058 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 059 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 060 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 062 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 063 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 070 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 071 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 072 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 078 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 083 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 084 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 087 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 090 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 092 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 093 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 094 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 095 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 099 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 100 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 109 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 110 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 112 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 114 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 140 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 141 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 142 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 145 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 146 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 147 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 148 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 149 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 153 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 154 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 157 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 158 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 159 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 163 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 166 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 167 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 168 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 169 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 170 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 171 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 172 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 173 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 174 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 175 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 177 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 178 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 181 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 182 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 184 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 185 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 186 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 187 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 188 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 189 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 190 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 191 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 192 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 193 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 195 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 196 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 197 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 198 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 199 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 200 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 201 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 203 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 204 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 205 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 206 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 207 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 208 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 209 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 210 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 211 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 212 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 217 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 218 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 219 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 221 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 222 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 223 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 224 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 226 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 227 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 228 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 229 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 231 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 232 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 233 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 234 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 235 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 236 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 238 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 239 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 241 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 242 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 243 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 244 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 245 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 246 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 248 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 249 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 250 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 994 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 995 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 996 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 997 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 998 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 083 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 084 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 087 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 090 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 092 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 093 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 094 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 095 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 103 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 110 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 112 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 113 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 114 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 140 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 141 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 142 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 143 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 145 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 146 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 147 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 148 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 149 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 153 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 154 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 157 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 158 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 159 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 163 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 166 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 167 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 168 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 169 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 170 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 171 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 172 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 173 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 174 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 175 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 177 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 178 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 181 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 182 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 184 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 185 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 186 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 187 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 188 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 189 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 190 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 191 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 192 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 193 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 195 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 196 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 197 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 198 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 199 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 200 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 201 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 203 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 204 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 205 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 206 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 207 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 208 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 209 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 210 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 211 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 212 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 217 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 218 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 219 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 221 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 222 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 223 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 224 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 226 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 227 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 228 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 229 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 231 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 232 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 233 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 234 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 235 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 236 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 238 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 239 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 241 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 242 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 243 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 244 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 245 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 246 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 248 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 249 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 250 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 994 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 995 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 996 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 997 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 998 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 114 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 140 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 141 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 142 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 143 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 145 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 146 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 147 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 148 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 149 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 153 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 154 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 157 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 158 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 159 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 163 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 166 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 167 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 168 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 169 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 170 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 171 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 172 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 173 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 174 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 175 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 177 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 178 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 181 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 182 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 184 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 185 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 186 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 187 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 188 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 189 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 190 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 191 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 192 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 193 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 195 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 196 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 197 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 198 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 199 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 200 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 201 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 203 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 204 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 205 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 206 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 207 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 208 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 209 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 210 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 211 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 212 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 217 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 218 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 219 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 221 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 222 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 223 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 224 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 226 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 227 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 228 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 229 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 231 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 232 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 233 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 234 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 235 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 236 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 238 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 239 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 241 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 242 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 243 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 244 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 245 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 246 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 248 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 249 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 250 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 995 только станционный STEND-AVTO 254; чужие строки и обязательства сохраняются
<!-- END FROZEN CENSUS -->

ПРОВОДКА:
- guard=fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh
ПРОВОДКА-ЭНФОРСМЕНТ: enforcement main→измеренный candidate→publication; новых общих норм роли нет. Runtime consumer — opt-in timer. CI-ключ/замер подключает orchestrator после реализации.

## Предпосылки включения

ПРЕДПОСЫЛКИ:
- setting Git/bash/Python3/jsonschema/flock, Node24/npm/Chromium/puppeteer-core из mobile, inotifywait, rootless Docker/Compose PG18 (pg_dump с --restrict-key), Caddy, systemd; pinned validators.tsv. Синтетическая батарея: Git/bash/Python3/jsonschema/PyYAML/Node/shellcheck, без Docker/сети.
- setting Отдельный stand account, read-only Git credential, checkout/state/build вне продуктовых checkout и старого F0; candidate DB/сеть/порты. Пароль только в приватном secretFile/ENV; synthetic inbox/провижининг — существующим bootstrap/публичным auth путём, не новым auth-кодом.
- setting Согласование с консультантом ДО ВКЛЮЧЕНИЯ: приватный previewUrl+credentialRef, маршрутизация нового preview и окно миграции; консультант сохраняет expo-qr-go. Контракт/accept не являются таким согласованием.
- setting До enable консультант и оператор согласуют обнаружение рассогласования (active/upstream ≠ checkpoint) и процедуру ручного восстановления (R-0924).
- setting Новых GitHub secrets/variables/environments/settings нет. Live требует согласованного browser и аккаунта; отсутствие — NEEDS_ENV, не PASS.
- setting F01: продуктовый mobile web session storage должен работать для browser login→f0-w01; до исправления --live честно RED HOME_FAILED. Отдельные писаемые клоны /home/harness/stend-src/Complior-back и Complior-mob (mobileRoot=…/mobile); чтение build-input bind — только ro.
- setting Одна согласованная robot email/credentialRef и secretFile0600 для всех свежих кандидатных БД; приватный emailEnvFile0600 с действующими Brevo credentials, AUTH_EMAIL_CHANNEL=provider вне краткого seed; без них NEEDS_ENV.
- setting Собственный именованный Cloudflare tunnel, приватный token-file и DNS-имя для постоянного внешнего preview, отдельный unit и стабильный front нового стенда; без них NEEDS_ENV. Quick tunnel не закрывает эту предпосылку; stand-f0-tunnel/F0:18080 не затрагиваются.

## Запрос строки плана

Владельцу-каналу через консультанта до freeze: `254\t3\tдо V-2\t-\t<owner-plan-commit>\tautonomy` (TAB вместо escape; commit задаёт владелец). Назначение: «STEND-AVTO: main бэка/моба → F0 + вход→главная; ops/server, полностью в соответствии с закреплённой архитектурой/reuse-adoption-plan; R-0905 меняет порядок R-0893 п.13». registry/plan.tsv и registry/mesto-legacy.tsv этой пачкой не меняются.

## Модель угроз

ЗАЩИЩАЕТ:
- Пропуск/дублирование main цели: настоящий first-parent Git, принятый checkpoint, append-only журнал, idempotency и межпроцессный замок.
- Выдача красного candidate/утрата работающей БД: отдельный release-контур и gate до promotion/публикации, без общей мигрируемой БД.
- Ложное утверждение о входе/утечка credentials: отдельное живое browser-доказательство и закрытый публичный вывод вместо scrub произвольных логов.

НЕ ЗАЩИЩАЕТ:
- Компрометация host/root/main/PATH/доверенного adapter — cognitive-only, ловцы изоляция станции/reviewer. Fixture не sandbox произвольного вредоносного кода.
- Корректность auth engine/доменных функций, визуальная точность всех экранов и клиентский пилот — прежние продуктовые контракты/reviewer, reuse §2. Вход→видимая главная остаётся обязательством И4.
- Доступность tunnel/Expo и подлинность согласования — cognitive-only, ловец консультант перед enable. Синтетический adapter доказывает порядок/effects, НЕ настоящий вход; ловец обязательная --live и reviewer до done.
- Сохранение прежних active/upstream и доступности после успешного promote при последующем отказе записи публикации и отказе компенсационного promote прежней пары; preview/checkpoint могут оставаться прежними при новом active/upstream, возможен discard уже опубликованного кандидата; автоматическое восстановление следующим tick не гарантируется, требуется операторское восстановление до возобновления публикаций; К-16; ловец=live/консультант.
- Автоматический возврат рабочего provider-канала после отказа seed, если исполняемая попытка восстановления сама отказала; кандидат не допускается к browser/promote, сохраняется первичный отказ и закрыто отмечается отказ восстановления, требуется операторское восстановление до повторного допуска; К-16 (seed); ловец=reviewer и оператор обязательной live-приёмки.

## Незаполненные требования:
- Строка плана 254 и слово владельца на неё до freeze: запрос приведён выше; слово R-0905 «начать сейчас» уже есть.
- Критик и заморозка контракта (freeze).
- Production-реализация ops/server/stend, ops/server/user/stend-avto, install.sh stend и README — implementer после freeze.
- CI-проводка шага — orchestrator после реализации.
- Настоящая candidate-приёмка отказа/успеха, неизменности прежних deployment/DB и browser login→главная; окно миграции, preview и credentialRef — согласование с консультантом до enable.
- Суды adversary и reviewer.
