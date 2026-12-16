# СДАЧА 257 — STEND-AGENT, до реализации

Предмет — дополнительный opt-in agent/LLM контур254, не новая версия254. Единственный источник чисел и связей мутаций — probe.py --catalog. Сырые stdout/stderr/rc авторских дверей генерирует verify.py в evidence.txt; листа — verify.py --sdacha в evidence-sdacha.txt. Они не означают critic accept/freeze/done или состоявшийся платный live.

## Двери

- Author-scoped-doors · fixtures/workshop_project/stend_agent_257/verify.py --b4 · 0 · 0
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

Всего клеток: 208; стабов: 216. Добавлено бюджетных клеток: 90; стабов: 91. Неконформных вариантов политики: 27, каждый на prepare/probe/live. Полные имена, rc и адресные привязки — --catalog и evidence-b4.txt (прежнее evidence.txt историческое).

Поля llmPolicy: version, scope, inputTokens, outputTokens, attemptUsd, dailyUsd, syntheticOnly. Честный верхний сосед 8192/512/0.01/2 и нижний 4096/256/0.005/1; standLlmPolicy профиля и AGENT_STAND_LLM_POLICY_JSON Compose совпадают с входом. Отказы до любого процесса/HTTP; live наблюдает одну отправку синтетического turn, не ledger OpenRouter. Внешний host резервирует не более $0.01 на попытку; оператор/консультант подтверждает жёсткий суточный лимит $2 scope STEND-CHAT/version 1 и по возможности лимит ключа. Без этих предпосылок live/enable запрещён. Приватность прежних клеток не ослаблена.

Дверь потолков включена в verify.py. Раздел незаполненных требований имеет только строки списка, без пустой строки после заголовка; раздел последний, следующего заголовка нет.

Рефлексия дельты для main без номера журнала: принятая авторская пачка не включала check_ceilings в scoped evidence; грамматика последнего раздела оказалась непроверенной. Закрыто добавлением штатной двери в verify.py, не изменением её грамматики.

## Дельта B4 — интерфейс для implementer257

Основа: 3cc28c71baa374e1a9277c75e756736d5a29bea8; контракт и production не изменены.
Дверь после реализации: `python3 -B fixtures/workshop_project/stend_agent_257/verify.py --b4`;
она требует repo rc0 и все 208 клеток GREEN, сохраняет evidence-b4-after.txt.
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
