# СДАЧА 261 — STEND-RENEWAL, авторская пачка до реализации

Команды ниже — offline; никакой строки живой выкладки или чтения настоящего секрета. Полный каталог клеток/стабов выдаёт probe.py --catalog; числа не дублируются вручную. Текущие stdout/stderr/rc сохраняет verify.py в evidence.txt; evidence-sdacha.txt — исторический прогон исходного кандидата, check_sdacha --run в исправительном круге не запускается по заданию. Авторская модель — честный контроль чувствительности, не production и не PostgreSQL.

## Двери

- Model · bash fixtures/workshop_project/stend_renewal_261/red_stend_renewal_261.sh --model · 0 · 0
- Stabs · bash fixtures/workshop_project/stend_renewal_261/red_stend_renewal_261.sh --stabs · 0 · 0
- Catalog · bash fixtures/workshop_project/stend_renewal_261/red_stend_renewal_261.sh --catalog · 0 · 0
- Syntax · bash fixtures/workshop_project/stend_renewal_261/red_stend_renewal_261.sh --sintaksis · 0 · 0
- ProductionBefore · bash fixtures/workshop_project/stend_renewal_261/red_stend_renewal_261.sh --repo . · 1 · 1
- Precision · bash scripts/check_precision_gate.sh . contracts/261-stend-prodlenie-dopuskov.md · 0 · 0
- Threat · bash scripts/check_threat_model.sh . contracts/261-stend-prodlenie-dopuskov.md · 0 · 0
- Wiring · bash scripts/check_provodka.sh --grammar . contracts/261-stend-prodlenie-dopuskov.md · 0 · 0
- Specification · bash scripts/check_spec_ready.sh . contracts/261-stend-prodlenie-dopuskov.md · 0 · 0
- Ceilings · bash scripts/check_ceilings.sh . · 0 · 0

## Карта классов

- К-01 · чисто · вход: verify.py исполняет двери и сравнивает фактические rc, для production дополнительно проверяет точное множество клеток и отсутствие checker exceptions · - · -
- К-02 · чисто · вход: R-1168 — отдельная станционная задача; запрет рестартов и исключение живой выкладки сохранены буквально предметом и offline-границей батареи · - · -
- К-03 · чисто · вход: Существующее фиксирует product HEAD, service-lifecycle/main/database/server, API role-bootstrap непригоден из-за двух чужих членств, stage/agent overlay/install/schema переиспользуются · - · -
- К-04 · чисто · вход: правки только contracts261 и собственной fixture-семьи; production-зоны перечислены по существующему дереву, внешние product/build paths не являются зонами записи; origin census назван недоступным · - · -
- К-05 · чисто · вход: файловый prepare, настоящий stage/overlay_document с fake subprocess, runtime cjs в свежей Node VM с query/execve-наблюдателем; логи Pino структурные с датой старта · - · -
- К-06 · чисто · вход: отсутствие новой production поверхности SUBJECT_MISSING, отсутствие реального тика NOT_RUN; rc2 secret/log file отделён от rc1 format; никакого ложного живого PASS · - · -
- К-07 · чисто · вход: ожидаемые rc/строки/байты base, исходная команда и профиль роли заданы в памяти до subject; before-set проверяется отдельно от ненулевого rc · - · -
- К-08 · чисто · вход: STABS в probe.py связывает каждый дефект с различающим входом и честным соседом; мутации имени единственного членства и raw LOGIN краснеют до итогового полного честного контроля · - · -
- К-09 · чисто · вход: IDENTITY_CASES отдельно проходят prepare/bootstrap/api; raw и encoded совпадения, разные decoded LOGIN, пустое/percent-NUL/slash/double/uppercase/space/bad-percent в обоих URL; у каждого входа адресный стаб · - · -
- К-10 · чисто · вход: JSON Schema/PyYAML/ast/node --check/validate_std bash; сообщения API — JSONL, msg строгое поле, renewed непустой массив, не grep-подстрока · - · -
- К-11 · чисто · вход: собственный временный файловый мини-мир и Node VM; subject не управляет ожиданиями проверяющего; Git refs и живые теги не влияют на постоянную батарею · - · -
- К-12 · чисто · вход: DDL query trace сравнивается с канонической формой, SCRAM проверяется независимо Python hashlib/hmac; эта структурная проверка не объявлена настоящим PG18 audit · - · -
- К-13 · чисто · вход: случайный canary не появляется в Compose/argv/закрытых stdout/stderr/SQL; положительные process.env видимы только внутри захваченного инструмента; реальные secrets не читаются · - · -
- К-14 · чисто · вход: разные percent-encoded LOGIN и пароли остаются зелёными на всех швах, как equivalent-json/tick-mixed/legacy bridge-disabled; exact LOGIN в SQL audit и исходные URL/идентификаторы в execve сверяются в памяти · - · -
- К-15 · чисто · вход: каталог и фактические результаты генерируются командами, не ручными счётными списками; no-origin gh failure записан как ограничение, не как пустой список PR · - · -
- К-16 · чисто · вход: повтор фиксирует байты/mtime/inode и нулевые DDL writes; все elevated-флаги и membership options проверяются отдельно; реальный PG audit и uid доступность — оператор после разрешения · - · -
- К-17 · н/п · вход: станционная обвязка вне архитектуры продукта; sourceCanon не объявлен, код/модель Complior-back не изменяются · - · -

## Предел свидетельства

Батарея не открывает Docker socket и не подключается к PG: Node VM получает fake fs/pg/process.execve; Python stage получает fake subprocess.run. Клиент pg настоящий только в поставляемом впоследствии production. Модельный query trace доказывает формирование минимального CREATE/GRANT и исполнение audit-предиката, но не поведение PostgreSQL. SCRAM verifier не plaintext-пароль в SQL; Python независимо проверяет стандартное формирование verifier, не криптостойкость.

Текущий product logger пишет renewed массивом, тик не немедленный: отдельный authorizer pool и human principal/admin-command нужны по прочитанному коду, а не являются новой выдуманной привилегией renewal-логина. Runtime наследует существующий stand-entry, иначе тихо пропадёт денежная политика257. Secret0600 должен быть читаем UID контейнера: этот стык нельзя доказать chmod параметром Docker secrets.mode, игнорируемым bind backend.

Вывод --repo до реализации должен быть красным по каждой новой клетке; единственный прежний зелёный контроль — bridge-disabled. ProductionBefore в этом листе ИСТОРИЧЕСКИЙ author-режим, после реализации оркестратор меняет ожидаемый rc на0 вместе с реальным замером, а не заставляет живой продукт оставаться красным. Ни этот лист, ни модель не означают critic accept/freeze/done или состоявшуюся выкладку.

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

## Рефлексия процесса для общего журнала на main

Ненумерованная запись для оркестратора, общий NABLIUDENIA_ARCHITECT.md из wip не менялся: задание сформулировало три обязательства через один renewal URL и «renewed ≥1», тогда как продукт читает scope через отдельный authorizer и пишет renewed массивом; без чтения реального продукта контракт был бы недостижим. Цена предотвращена до суда; класс конструкции межрепозиторного шва; закрыто изучением product HEAD и явной конфигурацией authorizer/человеческого контекста/структурного лога. Дополнительно новая isolated-копия без origin не позволяет выполнить PR/frozen census: отсутствие источника не принимается за отсутствие конкурентов; замыкает оркестратор перед freeze.

Наблюдение исправительного круга для записи на main: ранний return RUNTIME_NOT_EXECUTED стирал уже накопленный адресный диагноз IDENTITY_RC_OR_OUTPUT; первый локальный stab-прогон показал три NAMED_RED False при корректной красноте входов. Цена — один локальный прогон, не круг суда; класс конструкции checker-диагностики. Закрыто сохранением накопленных ошибок при отсутствии execve; те же адресные API-стабы теперь NAMED_RED True с честным соседом. Общий журнал из wip не менялся.
