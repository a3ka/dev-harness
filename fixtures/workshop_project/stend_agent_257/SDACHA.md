# СДАЧА 257 — STEND-AGENT, до реализации

Предмет — дополнительный opt-in agent/LLM контур254, не новая версия254. Единственный источник чисел и связей мутаций — probe.py --catalog. Сырые stdout/stderr/rc авторских дверей генерирует verify.py в evidence.txt; листа — verify.py --sdacha в evidence-sdacha.txt. Они не означают critic accept/freeze/done или состоявшийся платный live.

## Двери

- Author-scoped-doors · fixtures/workshop_project/stend_agent_257/verify.py · 0 · 0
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

## Авторские команды

Все тяжёлые команды последовательно, каждая с новым системным TMPDIR вне /home/harness и PYTHONDONTWRITEBYTECODE=1. VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck. verify.py делает это для каждой двери; --sdacha запускается отдельно, после основного evidence. Числа и rc берутся из его вывода, не из этого листа. Оркестратор запускает pre_critic на закоммиченном кандидате, независимые суды и дальнейший production/live остаются за ним.

## Рефлексия процесса

Для NABLIUDENIA_ARCHITECT.md на main (без номера и без записи общего журнала из wip): задание «одинаковый токен у бэка/агента» без чтения существующего245 привело бы к передаче сырого credential в API, хотя канон hash-only. Источник — RUNBOOK/agent-credential.js и app/config бэка; цена предотвращена сверкой до конструкции; класс — совместимость межрепозиторного интерфейса. Закрыто явной трактовкой одного credential через SHA256 и внешней поставкой AGENT-HOST; ловец reviewer и операторский audit245. Дополнительно поле HANDOFF старее рабочей базы; источником актуальности остаётся дерево, не число в handoff. Общие NABLIUDENIA-файлы этой пачкой не менялись.

## Дельта R-1017

Сгенерировано verify.py --sheet из cases.py/probe.py, не ручной перечень.

Всего клеток: 150; стабов: 142. Добавлено бюджетных клеток: 90; стабов: 91. Неконформных вариантов политики: 27, каждый на prepare/probe/live. Полные имена, rc и адресные привязки — --catalog и evidence.txt.

Поля llmPolicy: version, scope, inputTokens, outputTokens, attemptUsd, dailyUsd, syntheticOnly. Честный верхний сосед 8192/512/0.01/2 и нижний 4096/256/0.005/1; standLlmPolicy профиля и AGENT_STAND_LLM_POLICY_JSON Compose совпадают с входом. Отказы до любого процесса/HTTP; live наблюдает одну отправку синтетического turn, не ledger OpenRouter. Внешний host резервирует не более $0.01 на попытку; оператор/консультант подтверждает жёсткий суточный лимит $2 scope STEND-CHAT/version 1 и по возможности лимит ключа. Без этих предпосылок live/enable запрещён. Приватность прежних клеток не ослаблена.

Дверь потолков включена в verify.py. Раздел незаполненных требований имеет только строки списка, без пустой строки после заголовка; раздел последний, следующего заголовка нет.

Рефлексия дельты для main без номера журнала: принятая авторская пачка не включала check_ceilings в scoped evidence; грамматика последнего раздела оказалась непроверенной. Закрыто добавлением штатной двери в verify.py, не изменением её грамматики.
