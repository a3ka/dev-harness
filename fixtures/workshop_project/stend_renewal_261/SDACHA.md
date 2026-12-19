# СДАЧА 261 — STEND-RENEWAL, авторская пачка до реализации

Команды ниже — offline; никакой строки живой выкладки или чтения настоящего секрета. Полный каталог клеток/стабов выдаёт probe.py --catalog; числа не дублируются вручную. Сырые stdout/stderr/rc сохраняет verify.py в evidence.txt, а verify.py --sdacha — в evidence-sdacha.txt. Авторская модель — честный контроль чувствительности, не production и не PostgreSQL.

## Двери

- Model · bash fixtures/workshop_project/stend_renewal_261/red_stend_renewal_261.sh --model · 0 · 0
- Stabs · bash fixtures/workshop_project/stend_renewal_261/red_stend_renewal_261.sh --stabs · 0 · 0
- Catalog · bash fixtures/workshop_project/stend_renewal_261/red_stend_renewal_261.sh --catalog · 0 · 0
- Syntax · bash fixtures/workshop_project/stend_renewal_261/red_stend_renewal_261.sh --sintaksis · 0 · 0
- ProductionBefore · bash fixtures/workshop_project/stend_renewal_261/red_stend_renewal_261.sh --repo . · 1 · 1
- Parsing041 · bash fixtures/workshop_project/stend_renewal_261/parsing_hygiene.sh · 0 · 0
- Threat · bash scripts/check_threat_model.sh . contracts/261-stend-prodlenie-dopuskov.md · 0 · 0
- Wiring · bash scripts/check_provodka.sh --grammar . contracts/261-stend-prodlenie-dopuskov.md · 0 · 0
- Specification · bash scripts/check_spec_ready.sh . contracts/261-stend-prodlenie-dopuskov.md · 0 · 0

## Карта классов

- К-01 · чисто · вход: verify.py исполняет двери и сравнивает фактические rc, для production дополнительно проверяет точное множество клеток и отсутствие checker exceptions · - · -
- К-02 · чисто · вход: R-1168 — отдельная станционная задача; запрет рестартов и исключение живой выкладки сохранены буквально предметом и offline-границей батареи · - · -
- К-03 · чисто · вход: Существующее фиксирует product HEAD, service-lifecycle/main/database/server, API role-bootstrap непригоден из-за двух чужих членств, stage/agent overlay/install/schema переиспользуются · - · -
- К-04 · чисто · вход: правки только contracts261 и собственной fixture-семьи; production-зоны перечислены по существующему дереву, внешние product/build paths не являются зонами записи; origin census назван недоступным · - · -
- К-05 · чисто · вход: файловый prepare, настоящий stage/overlay_document с fake subprocess, runtime cjs в свежей Node VM с query/execve-наблюдателем; логи Pino структурные с датой старта · - · -
- К-06 · чисто · вход: отсутствие новой production поверхности SUBJECT_MISSING, отсутствие реального тика NOT_RUN; rc2 secret/log file отделён от rc1 format; никакого ложного живого PASS · - · -
- К-07 · чисто · вход: ожидаемые rc/строки/байты base, исходная команда и профиль роли заданы в памяти до subject; before-set проверяется отдельно от ненулевого rc · - · -
- К-08 · чисто · вход: STABS в probe.py связывает каждый дефект с различающим входом и честным соседом; полная честная модель исполняется перед адресными мутациями · - · -
- К-09 · чисто · вход: случайные LOGIN/UUID/секреты/пути с пробелами, JSON Schema и явная URL-грамматика; неизвестное поле/дубликаты/regex-ввод и CRLF имеют собственные отказы · - · -
- К-10 · чисто · вход: JSON Schema/PyYAML/ast/node --check/validate_std bash; сообщения API — JSONL, msg строгое поле, renewed непустой массив, не grep-подстрока · - · -
- К-11 · чисто · вход: собственный временный файловый мини-мир и Node VM; subject не управляет ожиданиями проверяющего; Git refs и живые теги не влияют на постоянную батарею · - · -
- К-12 · чисто · вход: DDL query trace сравнивается с канонической формой, SCRAM проверяется независимо Python hashlib/hmac; эта структурная проверка не объявлена настоящим PG18 audit · - · -
- К-13 · чисто · вход: случайный canary не появляется в Compose/argv/закрытых stdout/stderr/SQL; положительные process.env видимы только внутри захваченного инструмента; реальные secrets не читаются · - · -
- К-14 · чисто · вход: equivalent-json и пути с пробелами зелёные; tick-mixed допускает maintenance рядом с router; legacy bridge-disabled сохраняется; оригинальный stand-entry не теряется · - · -
- К-15 · чисто · вход: каталог и фактические результаты генерируются командами, не ручными счётными списками; no-origin gh failure записан как ограничение, не как пустой список PR · - · -
- К-16 · чисто · вход: повтор фиксирует байты/mtime/inode и нулевые DDL writes; все elevated-флаги и membership options проверяются отдельно; реальный PG audit и uid доступность — оператор после разрешения · - · -
- К-17 · н/п · вход: станционная обвязка вне архитектуры продукта; sourceCanon не объявлен, код/модель Complior-back не изменяются · - · -

## Предел свидетельства

Батарея не открывает Docker socket и не подключается к PG: Node VM получает fake fs/pg/process.execve; Python stage получает fake subprocess.run. Клиент pg настоящий только в поставляемом впоследствии production. Модельный query trace доказывает формирование минимального CREATE/GRANT и исполнение audit-предиката, но не поведение PostgreSQL. SCRAM verifier не plaintext-пароль в SQL; Python независимо проверяет стандартное формирование verifier, не криптостойкость.

Текущий product logger пишет renewed массивом, тик не немедленный: отдельный authorizer pool и human principal/admin-command нужны по прочитанному коду, а не являются новой выдуманной привилегией renewal-логина. Runtime наследует существующий stand-entry, иначе тихо пропадёт денежная политика257. Secret0600 должен быть читаем UID контейнера: этот стык нельзя доказать chmod параметром Docker secrets.mode, игнорируемым bind backend.

Вывод --repo до реализации должен быть красным по каждой новой клетке; единственный прежний зелёный контроль — bridge-disabled. ProductionBefore в этом листе ИСТОРИЧЕСКИЙ author-режим, после реализации оркестратор меняет ожидаемый rc на0 вместе с реальным замером, а не заставляет живой продукт оставаться красным. Ни этот лист, ни модель не означают critic accept/freeze/done или состоявшуюся выкладку.

## Рефлексия процесса для общего журнала на main

Ненумерованная запись для оркестратора, общий NABLIUDENIA_ARCHITECT.md из wip не менялся: задание сформулировало три обязательства через один renewal URL и «renewed ≥1», тогда как продукт читает scope через отдельный authorizer и пишет renewed массивом; без чтения реального продукта контракт был бы недостижим. Цена предотвращена до суда; класс конструкции межрепозиторного шва; закрыто изучением product HEAD и явной конфигурацией authorizer/человеческого контекста/структурного лога. Дополнительно новая isolated-копия без origin не позволяет выполнить PR/frozen census: отсутствие источника не принимается за отсутствие конкурентов; замыкает оркестратор перед freeze.
