# СДАЧА 257 — STEND-AGENT, до реализации

Предмет — дополнительный opt-in agent/LLM контур254, не новая версия254. Единственный источник чисел и связей мутаций — probe.py --catalog. Сырые stdout/stderr/rc авторских дверей генерирует verify.py в evidence.txt; листа — verify.py --sdacha в evidence-sdacha.txt. Они не означают critic accept/freeze/done или состоявшийся платный live.

## Двери

- Author-scoped-doors · fixtures/workshop_project/stend_agent_257/verify.py --b4 --before-i7 · 0 · 0
- LiveWithoutEnv · bash fixtures/workshop_project/stend_agent_257/red_stend_agent_257.sh --live · 2 · 2

## Карта классов

- К-01 · чисто · вход: verify.py проверяет rc всех дверей, точное множество RED SUBJECT_MISSING на новой production-поверхности, каждый NAMED_RED/HONEST_NEIGHBOR, а не произвольный ненулевой rc · - · -
- К-02 · чисто · вход: R-1008/R-1007/R-1011/R-0550, host и owner-bindings внешние предпосылки; hash-only API сохраняет уже существующий credential245 бэка · - · -
- К-03 · чисто · вход: контракт Существующее; adapter254, install/verify, context248, validate_std, JSON Schema/PyYAML переиспользуются; новый daemon в харнессе не создаётся · - · -
- К-04 · чисто · вход: context.py фиксирует высшие frozen git objects и генерирует пересечения; общие файлы только adapter/deploy schema/example/install/README и CI новой семьи · - · -
- К-05 · чисто · вход: CLI main исполняется с настоящими файловыми эффектами; подменены только процесс/HTTP и часы; bridge исполняет существующие stage/ready, live отдельно наблюдает настоящие IO · - · -
- К-06 · чисто · вход: нет реального config у --live → rc2 NOT_RUN NEEDS_ENV, отсутствие host/key не выдаётся за ответ; missing production → отдельная SUBJECT_MISSING краснота, не поимка мутации · - · -
- К-07 · чисто · вход: точные закрытые stdout/stderr, ожидаемые rc, identity своего ANSWERED turn, whitelist полей JSON Schema; 202 не ответ · - · -
- К-08 · чисто · вход: STABS в probe.py связывает адресное предъявление с клеткой/диагнозом и честным соседом; полная честная модель исполняется до мутаций · - · -
- К-09 · чисто · вход: случайные UUID/пароли/ключи/роли/пути с пробелами; конформность по JSON Schema, неконформные поля и неразрешённый endpoint отдельно от поведения · - · -
- К-10 · чисто · вход: JSON Schema/PyYAML/ast и validate_std bash; external Docker/HTTP ответы фиксированы как входы, не самописный dotenv интерпретатор · - · -
- К-11 · чисто · вход: ожидаемые байты base/protected и profile/turn identity снимаются в память до main; после команды проверяется эффект, не disk-оракул проверяемого · - · -
- К-12 · чисто · вход: schema-canon побайтный, стандартные валидаторы; грамматика профиля не regex-разбор JSON/YAML; synth host image не объявляется реальным образом · - · -
- К-13 · чисто · вход: все процессные фазы пересечены со status/timeout/OSError/произвольным исключением, HTTP malformed/network, private argv/stdout/stderr/cause и двойной cleanup; наружу только закрытая строка, секреты остаются в памяти · - · -
- К-14 · чисто · вход: пути с пробелами и независимые случайные значения остаются зелёными; byte-canon применяется только к schema, не к произвольной реализации; legacy disabled bridge остаётся прежним · - · -
- К-15 · чисто · вход: --catalog считает клетки/мутации из кода; verify.py структурно сравнивает полное множество строк и ожидаемые rc · - · -
- К-16 · чисто · вход: partial up и secondary cleanup сохраняют primary rc/причину; prepare/probe не меняют base/protected; реальный PG audit/repeat и старые254 гарантии остаются отдельной live/операторской приёмкой · - · -
- К-17 · н/п · вход: станционный compose вне модели продукта; sourceCanon не объявлен, код Complior-agent/Complior-back не меняется · - · -

## Граница доказательства

Публичный runtime-шов: ops/server/stend/agent/stend_agent.py main(argv), prepare|probe|live --config ABS_JSON. Поля и замкнутые алфавиты — profile.schema.json. Подменяются только внешние subprocess.run/urllib.request.urlopen и monotonic/sleep; loader/formatter/phase-функции субъекта не подменяются. Модель reference.py — контроль чувствительности измерителя, не канон переноса production. bridge_reference.py аналогично проверяет только оракул включения/распространения ошибок в stage/ready; production исполняет настоящий adapter254.

Файлы и роли fixture выбираются заново, реальный Docker/PG/OpenRouter/пароли станции никогда не используются синтетикой. Модельный AGENT_CONFIG_FILE намеренно синтетический: корректный полный продуктовый профиль, reviewed accounting, host-daemon и pin image — внешняя поставка AGENT-HOST. root-path проблема существующего транспорта не скрыта заменой домена/региона: нужен prefix fix либо поставленный интерфейс адаптера, без него NEEDS_ENV.

Canned PG facts доказывают fail-closed доставку/проверку аудита на процессном шве, не настоящие grants и не идемпотентность миграции. Реальный host self-check обязан быть no-LLM и вызывать private API, чего shell marker сам по себе не доказывает. Ловец этих остатков — сессия агента/бэка и обязательная операторская приёмка настоящего PG/host до done. Нельзя объявить synth marker живым ответом.

--installation использует настоящие stend-avto/verify-stend-avto, одноразовые HOME/адресаты и блокирующий systemctl shim. Инвентарь байтов/owner modes держится в памяти, порча каждого agent-файла и mode проверяется отдельно; повторная установка принятого снимка — rollback, не включение юнита. Прежняя установка254 не переписывается моделью.

--live без config немедленно выдаёт rc2. С config берёт только явный отдельный stend-* candidate, запускает production prepare и live без fake-process/HTTP, наблюдатель делегирует настоящим subprocess/urlopen и держит JSON в памяти. rc0 требует реального create/submit/read своего GENERAL ANSWERED nonempty turn; строки main недостаточно. Внешние responses/argv/секреты измеритель не печатает. Подлинность модели/качество и длительная доступность провайдера остаются за консультантом/provider evidence.

Публикация listTurns в просмотренном бэке ещё internal: контракт257 не придумывает обходной SQL/API, не переключает owner-bindings и не объявляет живой чат доступным. Сессия бэка поставляет wire; реальные notice-exposures/scope/admission/лимиты — операторский вход. Парольный вход уже подготовленного робота не вызывает Brevo, но не снимает прежний seed/provider254.

## Поправка мока моста под И12-254

Мок Compose и отдельный email.env0600 получают один набор пяти ключей provider; llmEnvFile больше не выдаётся за файл почты. Оракул bridge.check не изменён. Адресные стабы bridge-* в --catalog/--stabs покрывают включение, отключение и проглатывание каждого отказа CLI с честными соседями.

evidence.txt и evidence-sdacha.txt сохраняют историческую авторскую сдачу до реализации. Актуальные сырые команды/stdout/stderr/rc после исправления мока — evidence-bridge.txt; общий счёт ниже включает новые стабы моста. verify.py без флагов по-прежнему предназначен для предмета до реализации, не для зелёной головы production.

Рефлексия для общего журнала на main без номера: мок IO, оставшийся на старом каноне окружения, обрывал все ветви моста раньше наблюдаемого CLI; цена — четыре ложных красных клетки. Закрыто совместимым входом И12-254 и адресными мутациями каждой ветви; существующий --stabs ранее не предъявлял мосту собственных мутантов. Production-гейт и критерии не ослаблены; живые Docker/PG/почта/LLM остаются вне этого синтетического доказательства.

## Авторские команды

Все тяжёлые команды последовательно, каждая с новым системным TMPDIR вне /home/harness и PYTHONDONTWRITEBYTECODE=1. VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck. verify.py делает это для каждой двери; --sdacha запускается отдельно, после основного evidence. Числа и rc берутся из его вывода, не из этого листа. Оркестратор запускает pre_critic на закоммиченном кандидате, независимые суды и дальнейший production/live остаются за ним.

## Рефлексия процесса

Для NABLIUDENIA_ARCHITECT.md на main (без номера и без записи общего журнала из wip): задание «одинаковый токен у бэка/агента» без чтения существующего245 привело бы к передаче сырого credential в API, хотя канон hash-only. Источник — RUNBOOK/agent-credential.js и app/config бэка; цена предотвращена сверкой до конструкции; класс — совместимость межрепозиторного интерфейса. Закрыто явной трактовкой одного credential через SHA256 и внешней поставкой AGENT-HOST; ловец reviewer и операторский audit245. Дополнительно поле HANDOFF старее рабочей базы; источником актуальности остаётся дерево, не число в handoff. Общие NABLIUDENIA-файлы этой пачкой не менялись.

## Дельта R-1017

Сгенерировано verify.py --sheet из cases.py/probe.py, не ручной перечень.

Всего клеток после И7: 231; стабов: 226. Добавлено бюджетных клеток: 90; стабов: 91. Неконформных вариантов политики: 27, каждый на prepare/probe/live. Полные имена, rc и адресные привязки — --catalog и evidence-i7.txt (прежние evidence.txt/evidence-b4.txt исторические).

Поля llmPolicy: version, scope, inputTokens, outputTokens, attemptUsd, dailyUsd, syntheticOnly. Честный верхний сосед 8192/512/0.01/2 и нижний 4096/256/0.005/1; standLlmPolicy профиля и AGENT_STAND_LLM_POLICY_JSON Compose совпадают с входом. Отказы до любого процесса/HTTP; live наблюдает одну отправку синтетического turn, не ledger OpenRouter. Внешний host резервирует не более $0.01 на попытку; оператор/консультант подтверждает жёсткий суточный лимит $2 scope STEND-CHAT/version 1 и по возможности лимит ключа. Без этих предпосылок live/enable запрещён. Приватность прежних клеток не ослаблена.

Дверь потолков включена в verify.py. Раздел незаполненных требований имеет только строки списка, без пустой строки после заголовка; раздел последний, следующего заголовка нет.

Рефлексия дельты для main без номера журнала: принятая авторская пачка не включала check_ceilings в scoped evidence; грамматика последнего раздела оказалась непроверенной. Закрыто добавлением штатной двери в verify.py, не изменением её грамматики.

## Дельта B4 — интерфейс для implementer257

Основа: 3cc28c71baa374e1a9277c75e756736d5a29bea8; контракт и production не изменены.
Дверь после реализации: `python3 -B fixtures/workshop_project/stend_agent_257/verify.py --b4`;
она требует repo rc0 и все текущие клетки GREEN, сохраняет evidence-b4-after.txt.
Историческая авторская дверь: та же команда с `--before-implementation`; только она требует
repo rc1, ровно 58 новых RED и PROXY_COMPONENT_MISSING для proxy, сохраняет evidence-b4.txt.
Режим выбирается аргументом, не наличием компонента. Прежние evidence остаются историческими;
обычный verify.py без флагов по-прежнему проверяет отсутствие всей production-поверхности.

Токены исторической двери B4: `CELLS 208 NEW 58 STABS 216`; `B4_AUTHOR_CHECK_FAILURES 0`.
Основа до реализации: 150 прежних клеток зелёные; все 58 новых красные (отсутствие proxy/проверок/проводки).
Эталон: `CELLS 208 FAILURES 0`; мутации: `STABS 216 ZHIVYH 0`,
каждая с `NAMED_RED True HONEST_NEIGHBOR True`.

### Существующее и четыре ловушки

1. `stend_agent.py:394–415` проверяет schema/private files/standLlmPolicy, но не литералы
   AGENT_CONFIG_FILE/AGENT_HOST_FILE; второй файл вообще не подаётся. Прежний cases.World
   содержит пустые синтетические values. Новые host-env-assignment/prompt/model/backend
   различают каждую неразворачиваемую заглушку, host-root-literals/secrets — честную поставку.
2. Schema разрешает http в backendUrl; main агента allowLoopback не предоставляет.
   Прежние клетки этого не проверяли. Новые host-backend-http/model-http требуют отказа
   операторской поставке до subprocess/HTTP, host-root-literals — HTTPS сосед.
3. routeMode уже имеет `root-adapter`: расширять алфавит схемы НЕ требуется.
   Production проверяет только native-prefix equality; root-adapter сейчас пропускает
   `/api/v1` и query в modelEndpoint. host-root-path/query/userinfo краснят это отдельно;
   proxy-* проверяют отсутствующий компонент реальными loopback HTTP/process.
4. Прежние budget-* уже проверяют llmPolicy.dailyUsd≤2/attemptUsd≤0.01 и доставку политики,
   не суточный ledger. README не обещает явно агентский daily enforcement, но и не называет
   его отсутствие. host-daily-documentation требует канонический отдельный раздел
   `### Суточный лимит AGENT-HOST` из host_cases.DAILY_TEXT; host-daily-claim различает
   ложное обещание. Канон генерируется из одного источника; других формулировок не угадываем.

### Компонент root-path

Файл: `ops/server/stend/agent/model_proxy.py`, только Python stdlib.

```
python3 model_proxy.py --listen 127.0.0.1:PORT --upstream-origin https://eu.openrouter.ai [--timeout-sec 30]
python3 model_proxy.py --upstream-origin https://eu.openrouter.ai --describe
```

`--listen` — только loopback IPv4; PORT=0 выбирает порт ОС. После bind stdout:
`MODEL_PROXY: READY <actual-port>` с flush. `--describe` не слушает и возвращает JSON
`{"timeoutSec":30}` из значения аргумента, используемого HTTP-клиентом; default≥30.
`--timeout-sec` положительный конечный float; явное .05 используется клеткой timeout→504.
Это декларативная проверка default плюс поведенческая проверка явного timeout, не 30-секундный замер.

Боевой upstream — https-origin без userinfo, пути кроме пустого/`/`, query и fragment.
При неконформном origin старт завершается rc≠0; stdout пуст, stderr ровно
`MODEL_PROXY: UPSTREAM_ORIGIN_INVALID`. Клетки вызывают настоящий старт, не только describe.
Только явный `--test-http-upstream` разрешает HTTP upstream с hostname `127.0.0.1`;
никакого внешнего сетевого запроса в клетках нет. Бой этот флаг не использует.

Единственный маршрут: POST `/chat/completions` → POST `/api/v1/chat/completions`.
Query, иной path (включая trailing slash) →404; иной метод на точном path →405.
Эти отказы не вызывают upstream. Тела и Authorization/Content-Type сохраняются;
не-UTF8, >1MiB, пустое и whitespace тела имеют собственные клетки.
Hop-by-hop и названные Connection поля не пересылаются в обоих направлениях;
Host/Content-Length формирует HTTP-клиент/сервер. Upstream 2xx/4xx/5xx и байты ответа
сохраняются; 301/302/303/307/308 →502 без запроса Location. Timeout →504.
Логи не содержат request/response body, Authorization или ключа, в том числе при отказе старта.
Имена и адресные привязки всех клеток/мутантов исполняются из --catalog, не заморожены в контракте.

### Операторская поставка двух файлов

В уже существующем приватном `profileFile` оператор рядом с revision/values/standLlmPolicy
передаёт `standHost` — объект манифеста AGENT_HOST_FILE из интерфейса агента:
assignmentRef, workflowId, historyPageLimit, prompt, promptFile, workerRole, roleRoutes, model.
Это метаданные операторской поставки, не новое поле верхнего profile.schema.json.
Для root-adapter отсутствие standHost → rc2 `NEEDS_ENV: AGENT_ENV` до внешних эффектов.
Стенд материализует standHost в candidateDir/host.json0600 и монтирует read-only в
`/run/agent/host.json`, environment.AGENT_HOST_FILE содержит этот путь.
Исходный операторский profileFile не изменяется и остаётся AGENT_CONFIG_FILE.

Литералы обязательны для assignmentRef, абсолютного promptFile, model.endpoint и
values.ports.backendEndpoint. Backend и model — корневые HTTPS origins;
model.endpoint совпадает с host.modelEndpoint. Никаких env:AGENT_* вместо этих данных.
Только runtime.engineConnectionRef, ports.serviceCredentialRef и model.credentialRef
остаются secret locators env:NAME; NAME=[A-Z_][A-Z0-9_]*. Эти три значения не раскрываются.
HOST_LITERAL_REQUIRED/HOST_TLS_REQUIRED/HOST_ENDPOINT_INVALID — диагнозы измерителя,
не расширение замороженного stdout CLI: отказ оператора остаётся rc2 NEEDS_ENV.
Прежний native-prefix контроль и все прежние клетки сохраняются; этот режим НЕ
является свидетельством совместимости текущего main агента с /api/v1.

### Граница доказательства B4

TLS завершается СНАРУЖИ компонента станционным reverse-proxy: valid cert, которому доверяет
Node24; modelEndpoint в манифесте — литерал HTTPS origin этого входа. PORT, DNS, cert/CA,
включение reverse-proxy и доступ от контейнера — поставка оператора. Компонент слушает loopback,
не выпускает сертификаты и не меняет доверие Node. Боевой urllib/http.client обязан использовать
обычную верификацию TLS upstream, не unverified SSL context.

НЕ ДОКАЗАНО: реальная Node TLS/CA-цепочка, доступ из Docker, сборка/health/bootstrap AGENT-HOST,
PG grants, подлинная сеть OpenRouter, суточный ledger, оплаченный ответ и production-переходник.
Только loopback upstream и настоящий локальный subprocess; host-клетки используют прежний
контролируемый Docker-шов. Ловец остатков — implementer, reviewer и обязательный operator --live.
Канонический раздел README проверяет только названную секцию, не смысл произвольной прозы всего файла.

Рефлексия для общего журнала на main без номера: проверка origin через describe могла бы доказать
только диагностическую ветвь, а не отказ настоящего старта. Закрыто отдельным запуском server CLI
на неконформных origins с конечным timeout; обманные принимающие origins стабы привязаны к нему.
При пакетной правке нового эталона были неверно выбраны номера вставок; синтаксическая диагностика
инструмента обнаружила ошибку до сдачи, блок восстановлен по свежему чтению. Общий журнал вне зоны.

Исправление полярности двери после реализации: исходный --b4 продолжал требовать отсутствия
компонента, хотя implementer предъявил все 208 GREEN. Закрыто явным историческим флагом,
приёмка по умолчанию требует реализованный предмет. Регрессия самой двери:
`python3 -B fixtures/workshop_project/stend_agent_257/test_verify_b4.py` — два состояния
предмета × два явных режима, плюс неполный/дублированный каталог и неизвестный цвет.
Это unit-проверка измерителя с canned stdout, не доказательство production.

## Дельта Ф-1 / И7 — передача implementer

Основа: 4d61e0b06784706f6a8dce8db8cbc8bac9fa351e, frozen 257/1 неизменён.
Существующее: `cases.World` задаёт внешний Docker/HTTP-мир; `probe.py` подключает клетки и
привязки; `reference.py` — только честный контроль, не production-решение.
Новый `cli_runner.py` запускает настоящий `runpy.run_path(..., run_name='__main__')`
в отдельном Python-процессе. Ожидаемые байты stdout/rc находятся в памяти родителя
`cli_cases.py` до запуска; stderr проверяется как байты, без перехвата adapter/измерителя live.
Наблюдатель подтверждает достижение HTTP/сигнального шва; честные prepare проверяют
файлы кандидата, честный live — отправку и чтение хода. Обычные исключения не перехватываются
оболочкой: traceback действительно виден в stderr процесса.

### Обязательство implementer (без предписания способа исправления)

Все перечисленные отказы формы HTTP и собственного service.env дают **ровно**
`RED: FORMAT_CHANGED\n`, rc1, stderr **0 байт**; никаких дополнительных строк.
Это уже существующий алфавит и generic-отказ main; signin/create/submit и пустое значение
service.env на основе уже дают именно эту строку. Новый CHAT_FAILED здесь не требуется.
Честные prepare/live сохраняют свои stdout/rc0. CLI и импортируемый main остаются одним
публичным путём. Production и контракт авторской пачкой не менялись.

| Клетки (полные имена с префиксом) | Вход шва | stdout / rc | На основе |
|---|---|---|---|
| i7-turns-array, i7-turns-null | listTurns: `[]`, `null` | RED: FORMAT_CHANGED / 1 | RED AttributeError |
| i7-turns-null-item, i7-turns-string-items | listTurns: `{"items":[null]}`, `{"items":"x"}` | RED: FORMAT_CHANGED / 1 | RED AttributeError |
| i7-turns-int-item, i7-turns-array-item | listTurns: `{"items":[1]}`, `{"items":[[]]}` | RED: FORMAT_CHANGED / 1 | RED AttributeError |
| i7-signin-null, i7-signin-array, i7-signin-string | sign-in: `null`, `[]`, `"x"` | RED: FORMAT_CHANGED / 1 | GREEN, уже закрыты |
| i7-create-null, i7-create-array | create-conversation: `null`, `[]` | RED: FORMAT_CHANGED / 1 | GREEN, уже закрыты |
| i7-submit-null, i7-submit-array | submit-turn: `null`, `[]` | RED: FORMAT_CHANGED / 1 | GREEN, уже закрыты |
| i7-service-empty, i7-service-no-equals | prepare: service.env пуст / `BROKEN` | RED: FORMAT_CHANGED / 1 | RED IndexError |
| i7-service-empty-value | prepare: service.env `KEY=\n` | RED: FORMAT_CHANGED / 1 | GREEN, уже закрыта |
| i7-live-honest | обычный live | MEASURED: AI_REPLY / 0 | GREEN |
| i7-prepare-honest, i7-service-honest | новый prepare / сохранённый честный credential | AGENT: PREPARED / 0 | GREEN |
| i7-live-systemexit, i7-prepare-systemexit | внешний процесс бросает SystemExit(73) | пусто / 73 | GREEN |
| i7-live-keyboardinterrupt, i7-prepare-keyboardinterrupt | внешний процесс бросает KeyboardInterrupt | пусто / 130 | GREEN |

У всех строковых результатов обязательный один LF и пустой stderr.
Четыре сигнальных контроля — **не фазовый отказ** и не расширение алфавита И7:
они доказывают, что внешний BaseException не проглочен. Только внешняя оболочка измерителя
отмечает вышедший KeyboardInterrupt и переводит его в rc130 без собственного traceback;
SystemExit(73) остаётся настоящим кодом процесса. Успешный/закрытый ответ вместо сигнала красен.
`engine.env` повторный prepare не разбирает, `api-agent.env` безусловно перезаписывает
(service_credential/engine_credentials/api_agent_env основы); клетки нечитавшегося
файлового шва в Ф-1 не добавлены. Валидация всех сохранённых env — отдельный предмет.

### Полярность двери и свидетельство

Добавлено 23 клетки, из них **8** красных на основе Ф-1; 15 уже закрытых/честных/сигнальных
контролей зелёные. Требовать красноты всех новых клеток означало бы ложный диагноз Н-39.
208 прежних клеток не изменены и зелёные. Точное множество восьми и типы исключений
заданы `cli_cases.BEFORE_RED`; `--before-i7` проверяет каталог целиком, а не только rc1.

- Авторская форма: `python3 -B fixtures/workshop_project/stend_agent_257/verify.py --b4 --before-i7`
  → rc0, `CELLS 231 NEW 23 STABS 226`, `I7_EXPECTED_RED 8`, `B4_AUTHOR_CHECK_FAILURES 0`.
  Сырой вывод всех десяти дверей: `evidence-i7.txt`.
- После исправления: та же команда **без** `--before-i7` → ожидается rc0, repo `CELLS 231 FAILURES 0`.
  Этот режим по-прежнему требует зелёную production-поверхность, а не её отсутствия.
  На неисправленной основе он обязан отказать; проверка режимов — `test_verify_b4.py`.
- Модель: `CELLS 231 FAILURES 0`; мутации: `STABS 226 ZHIVYH 0`;
  все прежние и новые `NAMED_RED True HONEST_NEIGHBOR True`.
  Новые привязки в `cli_cases.STABS`: AttributeError-only ↔ service-empty;
  LookupError-only ↔ turns-array; repr ↔ turns-array; traceback ↔ service-empty;
  пустой stdout ↔ turns-array; rc0 ↔ service-empty; live-only ↔ service-empty;
  prepare-only ↔ turns-array; bare-except ↔ live-systemexit и prepare-keyboardinterrupt.
  Каждый сосед записан в коде/каталоге и прогнан тем же мутантом.

НЕ ДОКАЗАНО: исправленный production (будущий implementer), настоящий backend wire,
Docker/PG/AGENT-HOST/OpenRouter/секреты станции, оплаченный ответ и live. Канон
`RED: FORMAT_CHANGED` покрыт прежними соседями и не требует расширения алфавита/арбитража.

Рефлексия для общего журнала на main без номера: main(argv) под внешним capture не
доказывал отсутствие traceback на публичном __main__; валидный JSON неверной формы
отличается от не-JSON. Цена — пропуск восьми наблюдаемых Ф-1 входов при зелёных прежних
208 клетках. Закрыто отдельным процессом и адресными BaseException-контролями.
Общий журнал находится вне зоны wip и этой пачкой не изменён.

## Миграция совместного deploy-мира 261/257 — R-1200

Только bridge-enabled, bridge-needs-env и bridge-failed получают синтетический renewalSecretFile0600 текущего владельца процесса. Прежние ожидания helper prepare/probe, candidate identity, закрытой диагностики и передачи rc неизменны. Bridge-disabled не содержит ни agentConfigFile, ни renewalSecretFile. Отказ agentConfigFile без renewalSecretFile не удалён: обязательная клетка bridge-agent-requires-secret семьи261 и её честный сосед bridge-agent-with-secret.

Клетки и стабы не добавлены и не удалены; источник счёта — probe.py --catalog. Текущие прогоны полной семьи257 --repo/--model/--stabs и legacy254 записывает fixtures/workshop_project/stend_renewal_261/verify.py --regressions в evidence-v2-regressions.txt с фактическим OBJECT. Прежние evidence и frozen257/1 остаются историческими, live — NOT_RUN.
