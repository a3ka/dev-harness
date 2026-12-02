# СДАЧА 171 v2 — политика исторических карт

Обещание: committed-карта вне грамматики 193/204 пропускается целиком с адресным предупреждением; классы не угадываются. Действительный повтор по остальным картам и его арбитражное снятие сохраняются. Ошибки Git/профиля/state/ledger/арбитражной записи остаются rc 2. Основание: R-0480/V-0082, Н-1 reviewer 171, `verdicts/review/contracts-171-impl-v1.md`, разбор `/tmp/dev-harness-verify/consult171r-report.md`. Носитель TOP171' 814e38750c06035de5c7ca020b002066a4226e69. Production/грамматика/реестры/роли этой пачкой не меняются.

Швы прежние: helper CLI, pre_critic с state, prepare, настоящий --sudit, CLI табло. Настоящие Git/profile_resolver/karta_proverit; reference — исполняемая конструкция, не шаблон перезаписи production. Старые клетки и их ожидаемые результаты сохранены; параметр transform построителя применяется только к новым историческим мирам до единственного коммита вердикта.

Снятые результаты: --model rc 0, KLETKI=57 ZELENYE=57 KRASNYE=0; --stabs rc 0, STABS=27 BINDINGS=45 ZHIVYH=0. На текущем production --repo . rc 1, KLETKI=57 ZELENYE=51 KRASNYE=6: historical-empty, historical-missing-call, historical-extended-status, historical-phrase, historical-mixed, historical-mixed-receipt. Каждая красна своей RESULT_RC (KARTA_INVALID вместо согласованной политики); все прежние клетки зелёные. Новые infra-контроли/arbiter/валидная карта уже зелёные на production.

## Двери

- Model · bash fixtures/workshop_project/klass_nahodki_171/red_klass_nahodki_171.sh --model · 0 · 0
- Stabs · bash fixtures/workshop_project/klass_nahodki_171/red_klass_nahodki_171.sh --stabs · 0 · 0
- Catalog · bash fixtures/workshop_project/klass_nahodki_171/red_klass_nahodki_171.sh --catalog · 0 · 0
- Sintaksis · bash fixtures/workshop_project/klass_nahodki_171/red_klass_nahodki_171.sh --sintaksis · 0 · 0
- Red-before · bash fixtures/workshop_project/klass_nahodki_171/red_klass_nahodki_171.sh --repo . · 1 · 1
- Frozen-overlaps · fixtures/workshop_project/klass_nahodki_171/context.py · 0 · 0
- Spec-ready · bash scripts/check_spec_ready.sh . contracts/171-odin-klass-povtor-klassa-nahodki.md · 0 · 0
- Provodka-grammar · bash scripts/check_provodka.sh --grammar . contracts/171-odin-klass-povtor-klassa-nahodki.md · 0 · 0
- Precision · bash scripts/check_precision_gate.sh . contracts/171-odin-klass-povtor-klassa-nahodki.md · 0 · 0
- Consumers · bash scripts/check_consumers.sh . contracts/171-odin-klass-povtor-klassa-nahodki.md · 0 · 0
- Predposylki · bash scripts/check_predposylki.sh . contracts/171-odin-klass-povtor-klassa-nahodki.md · 0 · 0
- Pre-critic · bash scripts/pre_critic.sh --repo . contracts/171-odin-klass-povtor-klassa-nahodki.md · 0 · 0

## Карта классов

- К-01 · чисто · вход: двери выше; check_sdacha --run отдельно, SDACHA_OKRUG разрывает рекурсию; pinned VALIDATE_STD_SHELLCHECK передаётся средой · - · -
- К-02 · чисто · вход: R-0480/V-0082 и Н-1; четыре исторических типа, смешанный повтор, адрес предупреждения и приёмка обеих копий ledger в контракте · - · -
- К-03 · чисто · вход: единая грамматика 193/204 не меняется; 192/208/229 и инварианты v1 сохранены; context.py судит штатный zones_load · - · -
- К-04 · чисто · вход: только контракт и семья 171; старые зоны/каналы сохранены, пересечения дополнены по текущему frozen census без удаления прежних строк · - · -
- К-05 · чисто · вход: rc-команды контракта, после реализации helper всех ролей на обеих копиях; rc 1 требует arbiter, не critic; rollout не выдан за модель · - · -
- К-06 · чисто · вход: crash/timeout/носитель — Infrastructure; только адресная старая KARTA_INVALID в новых policy-клетках — RESULT_RC; новые ошибки Git/профиля/ledger/записи/state ожидают rc 2 · - · -
- К-07 · чисто · вход: --model и честный контроль --stabs зелёные; настоящие Git-коммиты и START, не двойник истории · - · -
- К-08 · чисто · вход: MUTATIONS в build.py, адресные связи проверяют собственную RESULT_RC либо RESULT_DIAG; все прежние привязки сохранены · - · -
- К-09 · чисто · вход: четыре типа невалидной карты, действительный повтор после неё, действительная запись арбитра, JSON/Schema записи, Git/profile/ledger/state и неизменный arbiter · - · -
- К-10 · чисто · вход: rc и полный stdout/stderr политики; точный JSON с SHA/path/reason; HEAD/ledger не меняются; предупреждение предшествует итоговому отказу · - · -
- К-11 · чисто · вход: ожидаемые reason — литералы, SHA/path исходного коммита и байты HEAD/ledger сняты до субъекта; его диск не оракул · - · -
- К-12 · чисто · вход: карта судится karta_proverit, не вторым парсером; JSON предупреждения — каноническая сериализация; запись — JSON Schema; AST/bash -n/shellcheck · - · -
- К-13 · н/п · секреты не предмет, новых credentials нет · - · -
- К-14 · чисто · вход: historical-valid/historical-arbiter и historical-mixed-receipt; прежние same-subject/clean/accept/receipt/nested-receipt и пороги сохраняют честные пары · - · -
- К-15 · чисто · вход: --catalog считает CASES/MUTATIONS; замеры модели/production/стабов приведены выше, независимая AST-мера в докладе · - · -
- К-16 · чисто · вход: обычный процессный риск; потеря классификации пропущенной карты явно ограничена с ловцами orchestrator/reviewer · - · -
- К-17 · н/п · станционный предмет без продуктовой архитектурной модели; единый helper остаётся общим · - · -

## Дельта

Открытого блока critic этой фазы нет: предыдущая фаза закрыта accept. Н-1 reviewer — основание нового v2 по слову владельца, не переоценка старого вердикта.

Канон/инструмент: существующая карта 193/204 и JSON-сериализация; не вводится новая грамматика. Новые клетки нужны, поскольку канон карты один не различает политику её потребителя. Снятие/граница вместо этих клеток изменили бы согласованное обязательство.

historical-empty — карта с `- К-…`, historical-missing-call — ссылка К-17 на отсутствующий вызов, historical-extended-status — «чисто по дельте», historical-phrase — фраза вместо статуса. В каждой карте есть текстовый К-06 блок; игнорирование должно быть полным, иначе получится ложный повтор с валидным 361. Ошибка в К-17 проверяет также отсутствие частичного учёта предыдущих строк. historical-mixed ставит невалидную карту перед двумя действительными FAIL в обходе истории; historical-mixed-receipt сохраняет снятие действительного повтора только настоящей записью arbiter.

historical-git-error удаляет настоящий объект Git, не подменяет инструмент. historical-profile-error и historical-ledger-error — невалидный JSON. historical-record-error и historical-record-schema-error — committed-записи arbiter с ошибкой JSON/Schema. historical-state-error — несуществующий state. historical-arbiter проходит без предупреждения даже при невалидной карте; historical-valid — валидная карта без изменения результата/вывода.

Адресные стабы (по коду MUTATIONS): historical-silent → historical-empty/RESULT_DIAG; historical-swallow-errors → все новые infra-ошибки/RESULT_RC; historical-guess-classes → все четыре типа/RESULT_RC; historical-stop-early → historical-mixed/RESULT_RC; historical-only-090 → empty/missing-call/phrase/RESULT_RC; historical-warning-no-path и historical-warning-no-commit → historical-empty/RESULT_DIAG. Для каждой связи та же клетка честной модели зелёная в обязательном контроле --stabs. Прежние связи, в том числе решение Arb171 по компоненту пути и регистру, не изменены.

Демаркация: история/START/пути/авторство — штатные. Невалидное содержимое карты является конформным входом именно политики v2, а не новой грамматикой карты. Контрпример обязан различаться по согласованному эффекту, не по значению subject/SHA; errors-клетки отдельно проверяют границу отказа среды. Скрытая ошибка самого построителя/краш не засчитывается поимкой.

## Наблюдение процесса

Без А-номера в wip: лист v1 зависел от подвижного frozen census и до-реализационного Red-before; Н-5 reviewer зафиксировал красные ряды после реализации. Здесь ожидание Red-before относится явно к TOP171' и v2, прежние пересечения не удалены, недостающие объявления дополнены по штатному census. Цена: локальный census rc 1 с MISSING=8; механизм не ослаблялся. Общий NABLIUDENIA_ARCHITECT.md из wip не правится; запись при необходимости — orchestrator в main.

## Границы

Двери запускаются по одной с VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck. Н-1 на копиях обеих станций воспроизведена production, rc 2; исправление production, приёмка кандидата на всех ролях/ledger обеих станций, живая установка station/mob/back/agent и новые CI-прогоны ещё не выполнены этой architect-пачкой. Точные команды и времена — в докладе с SHA. Scope копии отличается от scope живого ledger; никакой ротации/амнистии истории не производилось.
