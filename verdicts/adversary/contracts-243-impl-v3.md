accept
OBJECT=8f0582143061d4512c40d5ff52710f08323677ee
СУД: repo=dev-harness; предмет=243; фаза=реализация v1 (после арбитража); роль=adversary; вызов=3 (единственный дополнительный по слову владельца R-0707, санкция в учёте замка 12:34:28Z); модель-план=openai-codex/gpt-6.1-terra; сессия=Adversary243d; SHA=8f0582143061d4512c40d5ff52710f08323677ee; предыдущий=wip/243/adversary-b (FAIL, OBJECT e8417a247) → арбитраж wip/243/arbiter; исключение=нет

## Решение и предел

БЛОКОВ в дельте исполнения решения арбитра не найдено. `scripts/check_ci_gate.sh:259–264`: структурная проверка каждого workflow_run предшествует отбору по sha и workflow. Чужой неполный run больше не допускается, полные соседи по-прежнему допускаются. Это узкий повтор, не новый полный суд И1–И6. Прочитаны контракт, два прежних вердикта, арбитраж, reviewer, код, probe и model.LINKS. Политика `python3 -B scripts/judges_policy.py resolve --repo .` rc0: `adversaryCalls=2`, `onExhaustion=arbiter`, `testFinding=residual`; дополнительный вызов санкционирован указанным словом владельца. Свою авторскую работу не сужу.

## Реальный gate: контрпример и соседи

`python3 -B tmp/j/events.py` rc0: независимый Git-мир `probe.world`, настоящий gate на OBJECT, подставной API `probe.CURL`. Базовый run id=10, push, проверяемый sha, мобильный path; checks android-e2e success, ios-e2e skipped; карта push→android-e2e, pull_request→ios-e2e. Вторая запись id=11, pull_request, sha=`f`×40, без path; total_count=2. Сырой результат: `foreign-path-MISSING rc 1 stdout '' stderr 'ОТКАЗ: CI_REQUIRED_CHECKS_EVENT: запись workflow_run неполна: нужны целый id и строковые head_sha, path, event …'`. Честные `honest`, `foreign-complete`, `other-workflow`: rc0, stdout пуст, stderr `ok CI зелёный: обязательный итог «android-e2e» success…`.

На чужом и собственном sha по отдельности без path/id/event, path=42, id=true/строка/float, head_sha=42 — каждый rc1 `CI_REQUIRED_CHECKS_EVENT`, stdout пуст. Запись null/строка/массив — то же. Противоречащий дубль максимального id — rc1 `последний workflow_run неоднозначен по событию`; обратный порядок с меньшим id — rc0; пустой список и total_count≠длине — rc1 `CI_REQUIRED_CHECKS_EVENT`. При `head_sha=42` и не-объекте принадлежность sha невозможно установить; это отдельный malformed ответ, не «чужой sha».

## Мутации

`python3 -B tmp/j/mutations.py` rc0. Собственный одноразовый clone ssh://git@github.com/a3ka/dev-harness.git с собственным .git, HEAD=OBJECT; по одной мутации gate и восстановление в finally. Проверено 23 клетки, включая event и mobile-push, через тот же `probe.suite`, а не полная батарея; числа ниже — сырой вывод драйвера (`FAILURES` = несовпадения оракула):

| Мутация | CELLS/FAILURES; RED |
|---|---|
| ранний continue по чужому sha | 23/5; event-foreign-incomplete, event-foreign-no-id, event-foreign-no-event, event-foreign-path-nonstring, event-foreign-id-bool |
| только path | 23/4; event-no-sha, event-foreign-no-id, event-foreign-no-event, event-foreign-id-bool |
| только id | 23/6; event-no-path, event-no-sha, event-path-nonstring, event-foreign-incomplete, event-foreign-no-event, event-foreign-path-nonstring |
| только event | 23/7; event-no-path, event-no-sha, event-path-nonstring, event-foreign-incomplete, event-foreign-no-id, event-foreign-path-nonstring, event-foreign-id-bool |
| полнота после отбора | 23/9; event-no-path, event-no-sha, event-path-nonstring, все пять event-foreign-* негативных, event-run-null |
| `isinstance(id,int)` вместо `type(id) is int` | 23/1; event-foreign-id-bool |

Честный сосед mobile-push не краснеет ни в одном варианте. Три адресных стаба модели `skip-foreign-validation`, `validate-run-path-only`, `validate-run-id-only` имеют соответственно `NAMED_RED True HONEST_NEIGHBOR True`; привязки — `model.LINKS`, не проза контракта (Н-39). Проверка нейтрализации отдельных полей показывает, какие именно ветви защищены, а не только общий отказ. `python3 -B tmp/j/refusal.py` rc0: gate `exit 1`, `exit 127`, несуществующая команда в PATH — каждый пойман всеми тремя клетками mobile-push, event-foreign-incomplete, event-foreign-sha; для exit 1 негативная клетка отвергает пустой stderr; отсутствующий инструмент возвращает 127. Пустой ввод отдельно выше; неверный источник по sha/workflow — полные соседи и scoped event-клетки. Константная подмена имени не входит в эту дельту; battery stab `first-event` пойман с честным соседом.

## Регресс

B=`bash fixtures/workshop_project/ci_required_checks_243/red_ci_required_checks_243.sh`, TMPDIR=<копия>/tmp/j; регрессы последовательно. Сырые итоговые строки:

| Команда | rc | Вывод |
|---|---:|---|
| B --repo . | 0 | CELLS 62 FAILURES 0 |
| B --model | 0 | CELLS 62 FAILURES 0 |
| B --stabs | 0 | CELLS 62 FAILURES 0; STABS 32 FAILURES 0; все 32 NAMED_RED True HONEST_NEIGHBOR True |
| B --catalog | 0 | CELLS 62 STABS 32 |
| VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck B --sintaksis | 0 | пусто |
| bash scripts/verify_antiplacebo.sh --scope check_ci_gate | 0 | барьеров: 1 · фикстур: 8 · предъявлено красным повторным прогоном: 8 |
| bash fixtures/freeze_contract/red_b13_token.sh | 0 | cases=54 observations=54 failures=0 |
| bash fixtures/_krasnye_098.sh | 0 | ИТОГ стаб-пак 098: rc=0; ИТОГ 098: rc=0 |
| env TMPDIR=<копия>/tmp/j/t087 bash fixtures/_krasnye_087.sh | 0 | ИТОГ 087: клеток ok=110 КРАСНО=0; стаб-пак: поймано 31/31 (subject) |

Последние четыре — в отдельном одноразовом clone reg на OBJECT; TMPDIR 087 вне дерева reg. Ни production, ни проверка в коммит не входят.

Модель-факт `openai-codex/gpt-6.1-terra`: `bash scripts/models_actual.sh --tsv --bind --session Adversary243d` rc0, две строки `adversary openai-codex/gpt-6.1-terra allowed Adversary243d 8f0582143061d4512c40d5ff52710f08323677ee`; `bash scripts/check_sud_model.sh --verdict adversary --trace <копия>/tmp/j/trace.tsv --object 8f0582143061d4512c40d5ff52710f08323677ee --session Adversary243d --assigned-model openai-codex/gpt-6.1-terra` rc0: `СУДЬЯ СВОЕЙ МОДЕЛИ: вердикт adversary материализуется`.

## Остатки и непроверенное

В frozen `НЕ ЗАЩИЩАЕТ` строк с ловцом adversary нет; обязательных строк `ОСТАТОК: К-NN` с этим ловцом нет. Принятые reviewer Р1–Р3 не переоткрывались. Новых блоков, советов или остатков нет. sourceCanon в предмете не заявлен. Не проверены живой GitHub и права API, реальная частота неполных ответов, все комбинации полей; архитектурные заглушки 188 неприменимы к этому предмету (контракт: станционная конфигурация без операции модели 188). Конкретные искусственные отказы и мутации не доказывают отсутствие иных ошибок.

Среда: по ошибке создан дополнительный неиспользованный clone `/tmp/dev-harness-verify/dev-harness-verify-nonexistent` вне разрешённого подкаталога сессии, но внутри /tmp/dev-harness-verify; он не участвовал в суде. Не удалён: удаление вне разрешённой копии запрещено. Передать оркестратору для уборки.
