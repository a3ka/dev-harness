# СДАЧА 261 — красный checkpoint по FAIL Adv261e, Б-1 (LF-хвост)

HEAD копии: 2a3a27cc85949bdca53635eb423b59c5a2a32a55. До работы в индекс по порядку применены доставленные 0001…0004 — цепочка OBJECT 0fe10f14b62da45b9689fb156ddecf2428ab050c. Базовый --repo . дал rc0 CELLS 266 FAILURES 0. Новая неиндексированная дельта — только эта fixture-семья; production, README, контракт, frozen261/2 и реестры этой пачкой не менялись. Текущие пять дверей записаны в evidence-v2-lf-cells.txt командой `nice -n 10 python3 -B fixtures/workshop_project/stend_renewal_261/verify.py --lf-cells`; OBJECT — HEAD, FIXTURE_BLOB — байты файлов после патчей и новой дельты до обновления этого листа. Все остальные evidence*.txt и разделы прежних исправлений ниже — исторические свидетельства, не проверки текущей дельты. Каталог генерируется probe.py --catalog и целиком записан в текущем evidence. Model — независимый контроль, не production и не PostgreSQL.

## Двери

- Model · bash fixtures/workshop_project/stend_renewal_261/red_stend_renewal_261.sh --model · 0 · 0
- Stabs · bash fixtures/workshop_project/stend_renewal_261/red_stend_renewal_261.sh --stabs · 0 · 0
- Catalog · bash fixtures/workshop_project/stend_renewal_261/red_stend_renewal_261.sh --catalog · 0 · 0
- Syntax · bash fixtures/workshop_project/stend_renewal_261/red_stend_renewal_261.sh --sintaksis · 0 · 0
- ProductionRedCheckpoint · bash fixtures/workshop_project/stend_renewal_261/red_stend_renewal_261.sh --repo . · 1 · 1

## Карта классов

- К-01 · чисто · вход: verify.py --lf-cells сравнивает фактические rc пяти адресных дверей и точное множество красных; BEFORE и регрессы254/257 остаются историческими свидетельствами, в этом повторе не запускались · - · -
- К-02 · чисто · вход: R-1168 — отдельная станционная задача; запрет рестартов и исключение живой выкладки сохранены буквально предметом и offline-границей батареи · - · -
- К-03 · чисто · вход: Существующее фиксирует product HEAD, service-lifecycle/main/database/server, API role-bootstrap непригоден из-за двух чужих членств, stage/agent overlay/install/schema переиспользуются · - · -
- К-04 · чисто · вход: R-1200 разрешает только переход bridge-мира257 и три пересечения CI в261 v2; production-база17223445f неизменна, frozen257/1 и261/1 не переписываются; мутации adapter/agent/schema исполняются в одноразовых копиях · - · -
- К-05 · чисто · вход: файловый prepare, настоящий stage/overlay_document с fake subprocess, runtime cjs в свежей Node VM с query/execve-наблюдателем; логи Pino структурные с датой старта · - · -
- К-06 · чисто · вход: отсутствие новой production поверхности SUBJECT_MISSING, отсутствие реального тика NOT_RUN; rc2 secret/log file отделён от rc1 format; никакого ложного живого PASS · - · -
- К-07 · чисто · вход: ожидаемые rc/строки/байты base, исходная команда и профиль роли заданы в памяти до subject; before-set проверяется отдельно от ненулевого rc · - · -
- К-08 · чисто · вход: STABS связывает дефект с различающим входом и честным соседом; bridge-стабы работают на мутированной production-копии без model и fallback; удалённый вызов раннего guard и ослабленный guard проверяются отдельно · - · -
- К-09 · чисто · вход: LINE_CASES независимо предъявляет каждому полю LF-хвост, CR-хвост, LF-голову, LF-середину и честное значение через prepare; прежние IDENTITY_CASES отдельно проходят prepare/bootstrap/api · - · -
- К-10 · чисто · вход: JSON Schema/PyYAML/ast/node --check/validate_std bash; сообщения API — JSONL, msg строгое поле, renewed непустой массив, не grep-подстрока · - · -
- К-11 · чисто · вход: собственный временный файловый мини-мир и Node VM; subject не управляет ожиданиями проверяющего; Git refs и живые теги не влияют на постоянную батарею · - · -
- К-12 · чисто · вход: DDL query trace сравнивается с канонической формой, SCRAM проверяется независимо Python hashlib/hmac; эта структурная проверка не объявлена настоящим PG18 audit · - · -
- К-13 · чисто · вход: случайный canary не появляется в Compose/argv/закрытых stdout/stderr/SQL; положительные process.env видимы только внутри захваченного инструмента; реальные secrets не читаются · - · -
- К-14 · чисто · вход: line-*-plain остаются PREPARED на честной модели и на каждом адресном $-стабе; прежние equivalent-json/tick-mixed и допустимые encoded URL остаются зелёными · - · -
- К-15 · чисто · вход: каталог и фактические результаты генерируются командами, не ручными счётными списками; no-origin gh failure записан как ограничение, не как пустой список PR · - · -
- К-16 · чисто · вход: повтор фиксирует байты/mtime/inode и нулевые DDL writes; все elevated-флаги и membership options проверяются отдельно; реальный PG audit и uid доступность — оператор после разрешения · - · -
- К-17 · н/п · вход: станционная обвязка вне архитектуры продукта; sourceCanon не объявлен, код/модель Complior-back не изменяются · - · -

## Предел свидетельства

Батарея не открывает Docker socket и не подключается к PG: Node VM получает fake fs/pg/process.execve; Python stage получает fake subprocess.run. Клиент pg настоящий только в поставляемом впоследствии production. Модельный query trace доказывает формирование минимального CREATE/GRANT и исполнение audit-предиката, но не поведение PostgreSQL. SCRAM verifier не plaintext-пароль в SQL; Python независимо проверяет стандартное формирование verifier, не криптостойкость.

Текущий product logger пишет renewed массивом, тик не немедленный: отдельный authorizer pool и human principal/admin-command нужны по прочитанному коду, а не являются новой выдуманной привилегией renewal-логина. Runtime наследует существующий stand-entry, иначе тихо пропадёт денежная политика257. Secret0600 должен быть читаем UID контейнера: этот стык нельзя доказать chmod параметром Docker secrets.mode, игнорируемым bind backend.

Дверь ProductionRedCheckpoint намеренно ожидает rc1 и ровно шесть красных клеток текущей дельты: LF-хвост каждого из пяти полей и schema-canon SCHEMA_DRIFT. Это не accept, done или разрешение выкладки. Исполнитель копирует обновлённый канон в production-схему, после чего обычная Production-дверь снова обязана дать rc0. Исторический BEFORE ниже остаётся записью предыдущего авторского объекта. Ранее выполненные precision/threat/wiring/spec/ceilings и регрессы254/257 относятся к историческим evidence, в этой адресной пачке не запускались.

## Дельта по вердикту d4ae43dc3 (блоки 1 и 2)

| Блок | Способ | Доказательство |
|---|---|---|
| 1 / К-08 | клетка: только существующего контроля длины недостаточно | Удаление `members[0].rolname !== ROLE` красит role-wrong-membership (единственный brokeros_authorizer), а также соседние case/space/NUL/encoded member names; role-repeat остаётся зелёным. |
| 2 / К-09, К-14 | канон/инструмент: стандартные URL parser и однократное percent-декодирование | Raw-comparison стаб различается на обоих направлениях кодирования совпадающего LOGIN; разные decoded LOGIN проходят prepare/bootstrap/api. |

Адресные команды: `bash fixtures/workshop_project/stend_renewal_261/red_stend_renewal_261.sh --stabs` (каждый NAMED_RED/HONEST_NEIGHBOR, затем честный контроль), `--model`, `--catalog`; результаты каждой двери и полный каталог — evidence.txt. До исправления модели новая батарея дала CELLS 124 FAILURES 10: оба направления совпадающего encoded LOGIN на каждом шве и malformed percent в обоих runtime-путях. Это red-замер до добавления отдельной клетки role-create-encoded; не итоговый census.

### Сверка семейства идентичности до правки

| Поверхность | Форма и наблюдение |
|---|---|
| renewal/authorizer LOGIN в secret | reference.validate_secret и runtime.load валидируют один decoded username; прежнее сравнение сырья было дефектом. Теперь сравнивается decoded username, без case-fold/trim/повторного decode. |
| pg_roles existence/profile и CREATE/GRANT | bootstrap получает decoded renewal LOGIN, SQL параметры и quoted DDL должны нести это же имя. role-create-encoded и identity-bootstrap-different-encoded-renewal различают сырой LOGIN в этих местах. |
| pg_auth_members | Имя возвращённой PG-роли — готовая идентичность, сравнение строгое с brokeros_service_renewal; URL decode, смена регистра и trim здесь недопустимы. Чужой singleton, case/space/NUL/encoded соседи дают точно ROLE_NOT_MINIMAL без writes. |
| secret keys, principal/command, API ENV | Закрытые JSON поля, UUID/command грамматика прежние; execve несёт точные исходные URL и principalId/commandId из памяти checker, не заново собранный URL. Secret locator не является именем LOGIN. |
| пароль и host | Кодирование authorizer-пароля с percent/@/: не влияет на решение о LOGIN; renewal-пароль уже содержит encoded punctuation. Host остаётся литеральным pg по контракту: encoded host отказывает SECRET_FORMAT и с одинаковыми, и с разными LOGIN; честный сосед — pg. |

Для новых проверяющих предикатов: exact runtime rc/output — адресные identity-стабы; отсутствие эффектов до отказа — identity-effect-before-refusal; decoded имя SQL audit — audit-raw-login; нулевые writes повтора — identity-repeat-writes; точная причина/отсутствие ремонта membership — membership-wrong-reason/membership-repairs-rights. У каждого есть собственный честный сосед в --catalog. Форматные запреты спарены с разными encoded LOGIN и обычным корректным secret, а не только с ещё одним отказом. Никаких новых production-обязательств или зон сверх двух блоков не добавлено.

## Дельта по вердикту 3a379d324 (К-09 literal host)

Способ — канон/инструмент: сырая грамматика URL в renewal.schema.json `$defs.urlShape.pattern`, Python fullmatch и побайтовая Node-копия до urlsplit/WHATWG URL. --sintaksis судит паритет данных, не переизобретает URL parser. Существующие LOGIN/membership обязательства и клетки не ослаблены; production не менялся.

До правки выполнена компонентная проба обоих URL на prepare и bootstrap/api; ниже P означает Python prepare, N — оба Node runtime-шва. «0» — принятие с ожидаемым эффектом, F — rc1 SECRET_FORMAT без эффекта, R — прежний неверный rc1 RUNTIME_FAILED без эффекта. Полная red-предъявка новых отказов до правки — evidence-url-before.txt; это замер до добавления положительного UTF-8 соседа, не итоговый census.

| Компонент / вход | Кто и какая форма ДО | До: P / N | Контрактное решение / ПОСЛЕ |
|---|---|---|---|
| scheme postgres, postgresql | P: schema проверяет сырой prefix, urlsplit.scheme нормализован; N: WHATWG protocol нормализован | 0 / 0 | Оба литерала допустимы; raw-shape перед parser, postgresql — зелёный сосед |
| scheme POSTGRES | P: сырой schema prefix; N: нормализованный protocol | F / 0 | F на всех швах, только строчные scheme |
| username raw / percent / одинаковые decoded LOGIN | P: unquote; N: decodeURIComponent, один decode; прежние клетки | Совпадают | Разные decoded LOGIN по LOGIN-грамматике; без trim/case-fold/double decode |
| password корректный percent, encoded @/:/% | P: raw urlsplit.password + unquote; N: raw URL.password + decodeURIComponent renewal | 0 / 0 | Корректные percent-тройки и strict UTF-8 обоих userinfo; renewal сохраняет 32–128 printable ASCII, authorizer не получает это ограничение |
| password %ZZ / %FF | P: permissive unquote; N: strict decode только renewal | %ZZ renewal 0/F; authorizer 0/0; %FF renewal F/F, authorizer 0/0 | F везде; raw percent-канон + strict UTF-8; encoded ASCII и UTF-8 authorizer — честные соседи |
| host pg / PG | P: urlsplit.hostname понижает регистр; N: WHATWG opaque hostname сохраняет регистр | pg 0/0; PG 0/F | Только сырой pg; case-fold стаб отдельно для обоих URL и каждого шва |
| host IDN pɡ / pg. / [::1] / percent-host | P: hostname, N: hostname | F / F | Сырой host pg; эти прежние одинаковые отказы не раздуваются новыми клетками |
| userinfo-подмена @other@pg | P: последний @ отделяет authority; N: лишний @ канонизируется в password | 0 / 0 | F: ровно один сырой @, delimiter в userinfo только encoded; честный encoded @ остаётся зелёным |
| port отсутствует / :5432 | P: .port None/5432; N: .port ''/'5432' | 0 / 0 | Оба допустимы; raw authority, отсутствие порта — зелёный сосед |
| port пустой / :05432 | P: .port None/5432; N: .port ''/'5432' | 0 / 0 | F: только отсутствие порта либо точное :5432 |
| port :0 / :65536 / нецифровой | P: .port 0 либо ValueError; N: port 0 либо WHATWG TypeError | :0 F/F; остальные F/R | F до parser на всех швах; :0 уже совпадал, новые клетки только для сменившихся диагностик |
| path /stand, //stand, /Stand, /%73tand, /stand/, пустой | P: raw path; N: pathname (библиотечная нормализация возможна) | /stand 0/0, прочие F/F | Литеральная /[a-z][a-z0-9_]* и одна БД; raw-shape исключает нормализацию; новых одинаковых клеток нет |
| ?sslmode=require / #x | P: query/fragment; N: search/hash | F / F | Ни query, ни fragment; решение не менялось |
| пустые ? / # | P: query/fragment пусты; N: search/hash пусты | 0 / 0 | F: delimiter отсутствует, не только его содержимое |
| ведущий space/NUL, встроенный LF, завершающий CR | P: schema отказывает сырью; N: WHATWG удаляет управляющие/trim | F / 0 | F по raw-shape, без trim до проверки |
| TAB в host | P: urlsplit удаляет TAB; N: WHATWG удаляет TAB | 0 / 0 | F: сырые controls не входят в алфавит; тот же pg зелён |
| raw space в password | P: raw unquote; N: WHATWG кодирует space | renewal F/F, authorizer 0/0 | Raw F, encoded authorizer не сужен; renewal прежний ASCII-инвариант |

Все URL-клетки используют тот же публичный prepare/main либо bootstrap/api и существующие проверки точных rc/строк/нулевых эффектов, SQL LOGIN и точных исходных ENV. Новые предикаты субъекта — raw-shape и strict decode; их адресные мутации и честные эквиваленты заданы в probe.py и перечисляются --catalog. Для host это именно case-fold сырого authority перед shape-проверкой, не удаление всей валидации. Для остальных отрицательных URL-клеток отключение валидации различается по приёму, эффекту либо неверному RUNTIME_FAILED вместо SECRET_FORMAT; для положительных эквивалентов стаб отвергает только изменённое написание, сохраняя исходный pg/:5432 на том же шве. Каждый адресный стаб предъявляется ДО итогового честного контроля внутри --stabs.

Новый предикат проверяющего --sintaksis: изменение Node-копии грамматики при сохранённом каноне → rc1 URL_GRAMMAR_DRIFT; честное изменение только JSON whitespace → rc0. Адресное свидетельство — evidence-url-grammar.txt. Остальные проверяющие предикаты переиспользованы без смены обязательств. Двери и итоговый census — фактический evidence.txt; check_sdacha --run не выполняется по заданию (ENV-шов — оркестратору).

Исторический итог предыдущего исправления (не результат текущего OBJECT): --model rc0 CELLS 242 FAILURES 0; --stabs rc0 STABS 231 ZHIVYH 0, у каждого NAMED_RED/HONEST_NEIGHBOR True; --catalog подтверждает 242/231. Независимый подсчёт строк прежнего evidence даёт 242 CELL в model, 231 STAB в stabs, 117 новых URL-клеток. --repo . был rc1 CELLS 242 FAILURES 241, единственный зелёный — bridge-disabled. Остальные двери прежней таблицы выполнены с ожидаемыми rc; AUTHOR_CHECK_FAILURES 0. Ни check_sdacha --run, ни живые PG/Docker/стенд тогда не запускались.

## Рефлексия процесса для общего журнала на main

Ненумерованная запись для оркестратора, общий NABLIUDENIA_ARCHITECT.md из wip не менялся: задание сформулировало три обязательства через один renewal URL и «renewed ≥1», тогда как продукт читает scope через отдельный authorizer и пишет renewed массивом; без чтения реального продукта контракт был бы недостижим. Цена предотвращена до суда; класс конструкции межрепозиторного шва; закрыто изучением product HEAD и явной конфигурацией authorizer/человеческого контекста/структурного лога. Дополнительно новая isolated-копия без origin не позволяет выполнить PR/frozen census: отсутствие источника не принимается за отсутствие конкурентов; замыкает оркестратор перед freeze.

Наблюдение исправительного круга для записи на main: ранний return RUNTIME_NOT_EXECUTED стирал уже накопленный адресный диагноз IDENTITY_RC_OR_OUTPUT; первый локальный stab-прогон показал три NAMED_RED False при корректной красноте входов. Цена — один локальный прогон, не круг суда; класс конструкции checker-диагностики. Закрыто сохранением накопленных ошибок при отсутствии execve; те же адресные API-стабы теперь NAMED_RED True с честным соседом. Общий журнал из wip не менялся.

Наблюдение текущего исправления для записи на main: библиотечный URL parser не является оракулом буквальных компонентов — Python hostname понижает регистр, Node нормализует port и управляющие, оба скрывают пустые query/fragment. Точечная правка сравнения host оставила бы этот же класс расхождений на других компонентах. Источник — К-09 и компонентная проба до правки; цена — один исправительный проход без нового платного суда; класс конструкции канона. Закрыто единым raw-shape перед parser, паритетом копии и адресными красными/честными соседями на трёх швах. Общий журнал из wip не менялся.

## Адресная дельта арбитража 58c30a0f4

| Блок | Способ | Проверяемый класс |
|---|---|---|
| Б2 | клетка | bridge-agent-requires-secret получает приватный валидный профиль и все его файлы из существующего мира257; отсутствует только renewalSecretFile. Отдельно проверяются NeedsEnv, отсутствие любых внешних операций и materialization до отказа. bridge-agent-with-secret использует тот же конструктор профиля с валидным secret и требует up, затем agent prepare с валидным кандидатным конфигом. Нечитаемый профиль сохранён отдельной bridge-agent-unread-profile. |
| Б3 / вход model | канон/инструмент | Ожидаемые поля API заданы до renewal.prepare/overlay_document; model получает отдельный необёрнутый stand-entry, а не результат production. Никакого распознавания уже имеющегося loader. Model deploy-schema получает исходную схему без нового свойства. |
| Б3 / Н-39 | клетка | Четыре прежних bridge-стаба перенесены на настоящие adapter.stage, agent.apply_renewal и deploy.schema.json. Новый agent-renewal-guard-call-lost удаляет вызов check_agent_renewal; прежний agent-no-renewal-prerequisite ослабляет само условие. Оба сохраняют честного соседа с agent+secret. Якорь обязан быть единственным, иначе rc2 без fallback. |
| §3/§4 композиция | канон/инструмент + клетка | Настоящий renewal.prepare создаёт полный compose.renewal.yml. Независимо сверяются один loader вокруг stand-entry, uid:gid, secret locator/mapping, read-only mount, bootstrap completed dependency, ENV/stand policy и порядок base → renewal → agent в config/up. Удаление каждого сохраняемого поля и renewal-файла — адресный production-стаб; bridge-disabled остаётся зелёным. |

Все прежние клетки и отрицательные входы сохранены; каталог и evidence дают текущие счётные значения. Честные эквиваленты equivalent-json, tick-mixed и encoded-URL соседи не изменены. Вновь проверяемые сохраняемые поля принимают как production, так и независимо построенный model-вариант; guard допускает профиль с корректным secret и legacy без agent opt-in. Свойства совместимости257 не ослаблены и её мир не мигрирован ночью.

Фактические двери и BEFORE — evidence-fix2-doors.txt, evidence-fix2-before-main.txt, evidence-fix2-before-impl.txt; точный регресс — evidence-fix2-regressions.txt; исполнение листа с SDACHA_BUDZHET_SEK=7200 и SDACHA_TIMEOUT_SEK=4200 — evidence-fix2-sdacha.txt. Запуск каждой тяжёлой команды требует load1 <24; NOT_RUN не считается зелёным. Исторические файлы evidence.txt/evidence-sdacha.txt неизменны.

Наблюдение процесса для записи оркестратором на main: модель, применённая после production-преобразования, может одновременно удвоить корректную обёртку и маскировать мутацию; prerequisite-клетка с посторонним unread-профилем даёт ложную зелень. Источник — арбитраж Б2/Б3, цена — адресный ремонт одного fixture-мира. Закрыто независимым входом модели, полноценным планом, production-мутациями и позитивным соседом с тем же конструктором профиля; общий журнал из wip не изменялся.

## Свидетельство v2: миграция 9bf36eacf, контракт 6ddee6e90

Фактическая цепочка доставки: 17223445f → 9bf36eacf (миграция257) → 6ddee6e90a3d30b86dde552bb7a3c966398cf4c5 (контракт261 v2). OBJECT 16bc662d0 в скопированных doors/regressions/census/environment — исторический объект предшественника до пересборки; сырые свидетельства не переименованы в результат нового объекта. Ссылки на d1169529d из пересобранной цепочки не требуются.

evidence-v2-doors.txt: production/model261 — CELLS 244 FAILURES 0; stabs261 — STABS 237 ZHIVYH 0; catalog/sintaksis/precision/threat/wiring/spec/ceilings — каждый rc0. evidence-v2-regressions.txt: legacy254 — CELLS 125 FAILURES 0; repo/model257 — CELLS 231 FAILURES 0; stabs257 — STABS 226 ZHIVYH 0. Все адресные NAMED_RED/HONEST_NEIGHBOR истинны.

evidence-v2-census.txt: независимый подсчёт каталогов в одноразовой Git-копии на базе17223445f и кандидате подтверждает неизменные числа: 257 клетки231→231/стабы226→226; 261 клетки244→244/стабы237→237. Привязки стабов и отказ bridge-agent-requires-secret261 не менялись.

Полный census235 НЕ зелёный. В изолированной копии frozen/contracts/001/1 указывает непосредственно на commit9a821fb31b9205a5d58a78006dabbbad0e440576, тогда как snapshot и исходный репозиторий несут tag-object892b07e33bd38a628154047d906263f9c9ee1bbf: штатный context.py даёт rc1 SNAPSHOT_TAG_CHANGED frozen/contracts/001/1. В одноразовой копии после fetch настоящих тегов с /home/harness/dev-harness та же команда даёт rc1 NEW_INTERSECTION_MISSING frozen/contracts/261/1 registry/ci-steps.tsv: forward-проверка перебирает все поздние теги, не только высшие версии. Frozen261/1 не переписывается. Штатный verify со snapshot и только новым кандидатным261/2 даёт rc0 — это ограниченное доказательство трёх новых строк, НЕ accept полного census. Снятие карантина235 заблокировано до адресного решения оркестратора вне зоны этой пачки; freeze261/2 сам по себе старый тег не исключает.

Наблюдение процесса для записи на main: isolated-копия несёт peeled commit вместо annotated identity frozen001/1; pinned snapshot-гейт поэтому отказывает до предметной проверки. Отдельно all-version forward-census не может озелениться новой версией исправленного контракта, пока судит прежний несовместимый тег. Источник — реальные два census-отказа; цена — один disposable Git-замер. Граница явно доложена оркестратору, теги и семья235 этой пачкой не менялись; ОТКРЫТО вне зоны. Общий журнал из wip не изменён.

## Повтор на фактической базе 6ddee6e90

Шесть файлов перед копированием приняты по SHA256SUMS.txt из задания; все шесть проверок sha256sum --check дали OK. evidence-v2-sdacha.txt перезаписан реальным повтором на 6ddee6e90: check_sdacha --run rc0, двери=14, карта=17/17, дельта=0; сырой stdout/stderr и OBJECT записаны runner verify.py. Следующий последовательный verify.py остановил все десять независимых дверей до запуска: load1=31.25634765625 ≥24, NOT_RUN RESOURCE_PRECONDITION, AUTHOR_CHECK_FAILURES 10, rc1. Этот отказ сохранён отдельно в evidence-v2c-doors-not-run.txt; evidence-v2-doors.txt остаётся неизменным историческим свидетельством предшественника. Независимые повторные двери261 и регресс257 на этой копии пока NOT_RUN; зелёный check_sdacha не подменяет требуемые отдельные прогоны.

Наблюдение процесса для записи оркестратором на main: после разрешённого удаления local user.* сохранилась identity implementer из внешнего session .gitconfig; запрет обходить иной источник остановил коммит до решения оркестратора. После успешного последовательного check_sdacha нагрузка выросла выше установленной предпосылки runner; NOT_RUN сохранён отдельно, историческая зелень не выдана за новый прогон. Общий журнал из wip не изменён.

## Адресная дельта FAIL adversary 261 impl-v2

Основание: verdicts/adversary/contracts-261-impl-v2.md, OBJECT 21b836d61667bde032a08b48c1551a497d4be003. Обязательства И3/И5 не менялись; связь каждого живого стаба с различающим входом, честным соседом и диагнозом задаётся только STABS в probe.py и выводом --catalog.

| Блок | Способ | Наблюдение |
|---|---|---|
| 1 / И3 | клетка + порядок в эталоне | Отсутствие image даёт COMPOSE_FORMAT, но production оставляет candidateDir/runtime: compose-format-no-effects красна EFFECT_BEFORE_VALIDATION. Эталон извлекает image до создания каталога. Родственные отсутствующие api/migration, environment-список, строковая и не-node команда проверены отдельными зелёными отказами; для каждого входа есть собственный эффект-стаб и честный prepare. |
| 2 / И5 | канон/инструмент + клетка | Единственная строка с time=Infinity не является JSON-свидетельством: observe-nonjson-constant красна RC_OR_OUTPUT. Эталон использует json.loads с отказом для не-конечных чисел. Родственные NaN, -Infinity, boolean и строка уже отвергаются production; наследованное evidence-redcells-survey.txt сохраняет фактический OBJECT b53a5fa8d и не переименовано в новый прогон. |
| остатки 1–3 | клетки | Включительная граница time=since-ms, приватность режимов0640/0604 и пустой файл-лог имеют собственные входы; production зелён. Все адресные мутации пойманы с NAMED_RED True и HONEST_NEIGHBOR True. |

ДО: 244 клетки, 237 стабов (сырой census adversary и исторический evidence-v2-doors.txt). ПОСЛЕ: --catalog даёт 255 клеток и 248 стабов; --model — CELLS 255 FAILURES 0; --stabs — STABS 248 ZHIVYH 0 и честный контроль CELLS 255 FAILURES 0. --repo . — CELLS 255 FAILURES 2: только compose-format-no-effects и observe-nonjson-constant; PRODUCTION_EXACT_RED True. Остальные 253 зелёные, включая все прежние 244. Полный каталог и stdout/stderr/сырой rc каждой двери — evidence-v2-redcells.txt; AUTHOR_CHECK_FAILURES 0. Syntax rc0, все пять команд выполнены последовательно с nice -n10 и load1<24 на старте.

ОСТАТОК: условная нейтрализация `if not os.environ.get('PATH'): return` принята как остаток проверки, а не доказанный дефект production; отдельную клетку не добавляли, ловец reviewer. Истинный внешний отказ rc127, гонки, Docker, PG и живой стенд — NOT_RUN.

Наблюдение процесса для записи оркестратором на main: условие load1<24 должно откладывать тяжёлую дверь, а не завершать адресную приёмку NOT_RUN. Runner --redcells теперь ждёт снижения нагрузки и сохраняет RESOURCE_WAIT; в текущем прогоне это понадобилось перед catalog. Цена — ожидание без потерянной двери; класс процедуры запуска, закрыто в runner. Общий NABLIUDENIA_ARCHITECT.md из wip не изменялся.

## Адресная дельта FAIL Adv261d, круг 2

Основание: verdict adversary на OBJECT 813bd294627fba6d15bfdaf4f3d4f82d0175c778, блок К-10, родственные empty/null image и раздел мутаций проверки. Frozen261/2 неизменён. Публичный шов — тот же prepare/main, только синтетические файлы. Стаб, различающий вход, честный сосед и именованный диагноз связываются в STABS/--catalog, не в контракте или этой прозе.

| Блок | Способ | Свидетельство по классу |
|---|---|---|
| К-10 / И3 | клетка + атомарная материализация эталона | Существующий candidateDir с каталогом вместо второго выходного файла: COMPOSE_FORMAT без runtime и без изменения существующего содержимого. Отдельная клетка отказывает в записи второго файла через реальный os.open после полной предвалидации; эталон восстанавливает прежние bytes/mode/mtime/inode обоих файлов и mode/mtime каталога. Снимок всего исходного дерева, включая вложенные файлы и каталоги, остаётся в памяти до main. Исключения внешнего процесса не заменяют предметный диагноз. |
| Непригодные значения base Compose | клетка + явная валидация эталона | Image пустой/null/числовой, migration ENV пустой/null/список и нестроковый элемент команды отвергаются до эффектов. Четыре родственных дополнительных значения — три migration и один аргумент команды; api/migration image не добавлены, потому что prepare их не читает. Честный контроль сохраняет другой непустой image, migration URL и node-команду с дополнительными строковыми аргументами, включая пустой аргумент и пробел. |
| Мутации проверки Adv261d | клетки | Пустая команда получила свой зелёный отказ и точный ранний mkdir-мутант. Exclusive-time, group-mask и empty-log уже различимы имеющимися клетками; их живые стабы и честные соседи повторно выполнены. Ослабление валидации значений, частичная запись до отказа и пропуск отката имеют адресные стабы; честные эквиваленты остаются зелёными. |

ДО: 255 клеток / 248 стабов (доставленный OBJECT, базовый --repo rc0). ПОСЛЕ: --catalog rc0 CELLS 266 STABS 268; --model rc0 CELLS 266 FAILURES 0; --stabs rc0 STABS 268 ZHIVYH 0, каждый NAMED_RED True / HONEST_NEIGHBOR True, итоговый честный контроль CELLS 266 FAILURES 0; --sintaksis rc0. --repo . rc1 CELLS 266 FAILURES 9, ровно семь непригодных значений и две ветви отказа второго файла; PRODUCTION_EXACT_RED True. Остальные 257 клеток зелёные, включая все прежние 255. Имена красных клеток, полный каталог, сырые stdout/stderr/rc и load1 каждой последовательно запущенной nice -n10 двери — evidence-v2-redcells2.txt; AUTHOR_CHECK_FAILURES 0. Модель до её исправления на новом directory-входе дала rc1 CELL compose-format-overlay-is-directory RED EFFECT_BEFORE_VALIDATION.

ОСТАТОК: условная PATH-нейтрализация без доказанного production-дефекта остаётся принятым остатком проверки с ловцом reviewer; новая клетка не добавлялась. Duplicate-ключи JSONL остаются остатком reviewer, не новым запретом формата. Реальные Docker/PG, bind UID, конкурентные изменения файлов, отказ самого отката и живой тик — не измерялись; операторская приёмка по-прежнему требует отдельного разрешения.

Наблюдение процесса для записи оркестратором на main: предвалидация структуры Compose не доказывает отсутствие эффектов при отказе записи второго выходного файла; более ранний checkpoint имел только отсутствующий candidateDir. Источник — Adv261d К-10; цена — один адресный ремонт fixture-мира. Закрыто существующим каталогом с вложенным содержимым, снимком в памяти, отдельным отказом записи через настоящий os.open и живой мутацией без отката. Общий NABLIUDENIA_ARCHITECT.md из wip не менялся.

## Адресная дельта FAIL Adv261e, Б-1

Основание: `/tmp/dev-harness-verify/v261c/contracts-261-impl-v2.md`, OBJECT 0fe10f14b62da45b9689fb156ddecf2428ab050c, Б-1. Обещание неизменно: неверный идентификатор или путь даёт SECRET_FORMAT/CONFIG_FORMAT rc1 до эффектов; честное значение — PREPARED. Frozen261/2 и его И3 не менялись.

§Существующее: reference.py загружает соседний renewal.schema.json; JSON Schema уже применяется на публичном шве prepare --config. `$defs.urlShape` уже использует абсолютный конец `(?![\s\S])`. World, проверка закрытых stdout/stderr и снимок candidateDir до subject переиспользованы; нового валидатора нет.

| Блок | Способ | Команда | rc |
|---|---|---|---|
| Б-1: канон и модель | канон/инструмент: абсолютный конец во всех прежних $-pattern, включая path/text и строковые поля secret; модель читает этот канон | B --model | 0 |
| Б-1: различающие LF-входы и соседи | клетки: пять полей независимо × LF-хвост/CR-хвост/LF-голова/LF-середина/plain; реальные newline-named compose/secret файлы исключают случайный отказ чтения вместо FORMAT | B --repo . | 1 |
| Б-1: возврат $ | адресная мутация той ветви схемы, которая валидирует поле; различающий LF-хвост и честный plain-сосед привязаны только кодом STABS | B --stabs | 0 |
| Каталог | данные батареи | B --catalog | 0 |
| Формат | JSON Schema, ast, node --check, validate_std bash | B --sintaksis | 0 |

Здесь B = `nice -n 10 bash fixtures/workshop_project/stend_renewal_261/red_stend_renewal_261.sh`. Сырой stdout/stderr/rc каждой двери и load1 — evidence-v2-lf-cells.txt. AUTHOR_CHECK_FAILURES 0; PRODUCTION_EXACT_RED True.

ДО: 266 клеток / 268 стабов. ПОСЛЕ: CELLS 291 STABS 273; модель CELLS 291 FAILURES 0; STABS 273 ZHIVYH 0, каждый новый NAMED_RED True / HONEST_NEIGHBOR True; production CELLS 291 FAILURES 6. Независимый подсчёт строк model/catalog в сохранённом evidence: 291/291, новых line-клеток 25, catalog-стабов 273, dollar-end-стабов 5, production RED-строк 6. По Н-39 возврат $ привязан только к LF-хвостам: CR-хвост и LF-голова/середина всё ещё отвергаются этим мутантом, поэтому требовать его красноты на контрольных входах было бы ложным диагнозом.

ОСТАТОК: Р-1…Р-7 Adv261e — только для сведения, вне этой адресной дельты; их исправление не заявлено. Production-схема намеренно не изменена: копирование канона — зона implementer. Docker/PG и живой стенд не запускались.

Рефлексия процесса для оркестратора: новых препятствий следующей пачке не обнаружено. Н-39 применён по коду: один общий path-pattern получает отдельное предъявление для каждого использующего его config-поля; контрольные CR/head/middle не объявлены различающими возврат $. Общий NABLIUDENIA_ARCHITECT.md из wip не менялся.

