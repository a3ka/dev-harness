FAIL
OBJECT=e8417a247966f2681e382b214dc96d53494ea873
СУД: repo=dev-harness; предмет=243; фаза=реализация v1 (ремонт после FAIL вызова 1); роль=adversary; вызов=2; модель-план=openai-codex/gpt-6.1-terra; сессия=Adversary243b; SHA=e8417a247966f2681e382b214dc96d53494ea873; предыдущий=wip/243/adversary 4558021b0 (FAIL, OBJECT 0b9c2f74b: БЛОК неполная запись workflow_run); исключение=нет

## БЛОК — неполная чужая запись пропускается до проверки структуры

БЛОКИРУЕТ `scripts/check_ci_gate.sh:257-258`; frozen `contracts/243-sh5a-ci-required-checks.md:39,108,112`. ПРОИСХОЖДЕНИЕ: дельта исправления. КЛАСС: К-09. Причина — ранний `continue` по чужому строковому head_sha до проверки остальных структурных полей ответа. Это не утверждение, что чужой run может победить в выборе max: он не может; нарушение — именно обещанный отказ на неполный API, а не доказанный неверный выбор события.

ОБЯЗАТЕЛЬСТВО: И3 требует именованный отказ на неполноту ответа, модель угроз прямо требует отказа на malformed/неполные структурные поля и защищает от принятия неполного API за зелёное. Тест `event-foreign-sha` явно задаёт сценарий чужого sha в ответе; §Проверяемый шов предусматривает именованный отказ на неконформном вводе. Честная полная чужая запись не должна заменять собственное событие.

СОСТОЯНИЕ: реальный gate, Git-мир `probe.world` и подставной API `probe.CURL`. `total_count=2`; первый run — проверяемый sha, id=10, push, path мобильного workflow; второй — id=11, pull_request, строковый чужой sha `f`×40, без path; check-runs android-e2e success, ios-e2e skipped; карта push→android-e2e, pull_request→ios-e2e. Это тот же шов ответа, что и у предыдущего блока, с новым ранним пропуском. В отличие от случая без path у проверяемого sha, чужой sha установлен: риска неверного выбора события этим входом не утверждаю.

НАБЛЮДЕНИЕ: `python3 -B tmp/j/events.py` rc0, среди строк: `foreign-incomplete rc 0 stdout '' stderr 'ok   CI зелёный: обязательный итог «android-e2e» success, пропущены итоги других событий (1 из 2), по 3024817fd683 (probe/ci)'`. Полностью записанный чужой sha и полный другой workflow дали rc0; сосед без path при своём sha дал rc1 `CI_REQUIRED_CHECKS_EVENT`. Для воспроизведения построить `world(base, 'mobile-push')`, установить в PATH `probe.CURL`, прочесть JSON из `CI243_RESPONSE`, добавить к `events.workflow_runs` копию исходного run с `id=11`, `event='pull_request'`, `head_sha='f'*40`, удалить `path`, выставить `events.total_count=2`, вызвать `bash scripts/check_ci_gate.sh ROOT SHA` с окружением `world`. Модель батареи `model.py:83` проверяет поля всех записей до фильтрации; production от неё отличается. Свойство закрытия: неполный ответ не должен допускаться, но полностью записанные чужой sha/workflow не меняют выбранного события.

Арбитр: повтор класса silent-drop неполной записи после FAIL вызова 1; вопрос — обязательный отказ И3 на неполную запись, заведомо исключённую по чужому sha, против предложенного реализацией сужения проверки к потенциально применимым записям. Арбитраж не заменяет авторское исправление и проверку.

## Закрытие предыдущего примера и соседи

На OBJECT в том же `events.py` честный mobile push rc0; пропуск path, head_sha, event или id, path=42, id=true/строка/float, head_sha=42 и записи null/строка/массив — каждый rc1 `CI_REQUIRED_CHECKS_EVENT`, stdout пуст. При одинаковом максимальном id с противоречащими push/pull_request — rc1 `последний workflow_run неоднозначен по событию`. Полная запись чужого sha и отдельного workflow — rc0. Исходный сценарий вызова 1 закрыт, но общее обязательство ответа остаётся нарушенным как выше.

## Мутации

Одноразовый отдельный clone с собственным `.git`, HEAD=OBJECT, по одной замене в `scripts/check_ci_gate.sh` и восстановлением содержимого в `finally`. Команда `python3 -B tmp/j/mutations.py` rc0; каждая строка таблицы — отдельный запуск `B --repo .adv243-scratch`, B=`bash fixtures/workshop_project/ci_required_checks_243/red_ci_required_checks_243.sh`. До порчи честный OBJECT `B --repo .` rc0, `CELLS 55 FAILURES 0`.

| Изменение | B rc и сырой итог | RED клетки |
|---|---|---|
| удалить новый цикл проверки целиком, прежний фильтр | 1; `CELLS 55 FAILURES 3` | event-no-path, event-no-sha, event-path-nonstring |
| проверять только path | 1; `CELLS 55 FAILURES 1` | event-no-sha |
| проверять только id | 1; `CELLS 55 FAILURES 3` | event-no-path, event-no-sha, event-path-nonstring |
| заменить отказ resolver на exit 0 | 1; `CELLS 55 FAILURES 2` | gate-profile-broken, gate-profile-incomplete |
| фильтровать conclusion=success до max | 1; `CELLS 55 FAILURES 1` | event-latest-failure |

При старом фильтре event-no-id/no-event/id-noninteger остались `ok`: старые последующие проверки дают rc1 с тем же `CI_REQUIRED_CHECKS_EVENT`, хотя текст причины отличается. `probe.execute` проверяет rc, непустой stderr, отсутствие traceback и имя отказа, не полный текст. Предыдущие остатки К-08/К-09 для профильного exit0 и фильтра success теперь пойманы адресно; модель `--stabs` также предъявила обоим зелёного соседа.

## Регресс и область

Команды последовательно: `B --repo .` rc0 `CELLS 55 FAILURES 0`; `B --model` rc0 `CELLS 55 FAILURES 0`; `B --stabs` rc0 `STABS 29 FAILURES 0`, у каждого `NAMED_RED True HONEST_NEIGHBOR True`; `B --catalog` rc0 `CELLS 55 STABS 29`; `VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck B --sintaksis` rc0; `python3 -B fixtures/workshop_project/ci_required_checks_243/context.py` rc0 `FROZEN_SOURCES 135 INTERSECTIONS 327 LEGKIJ_FILES 65`; `measure.py` rc0 `EXECUTABLE_LEGKIJ BEFORE 3 AFTER_MODEL 0`, `REPORT_LINES BEFORE 87 AFTER_MODEL 87`. Поиск `legkij` в production не нашёл строк.

В отдельном клоне с TMPDIR вне дерева клона: `bash scripts/verify_antiplacebo.sh --scope check_ci_gate` rc0, `барьеров: 1 · фикстур: 8 · предъявлено красным повторным прогоном: 8`; `bash fixtures/freeze_contract/red_b13_token.sh` rc0, `cases=54 observations=54 failures=0`; `bash fixtures/_krasnye_098.sh` rc0, `ИТОГ 098: rc=0` и `ИТОГ стаб-пак 098: rc=0`.

`git diff --name-only 0b9c2f74bd58bf9fe4beca969ba7aff004dd0729 OBJECT` rc0: `scripts/check_ci_gate.sh` и пять файлов `fixtures/workshop_project/ci_required_checks_243/`: SDACHA.md, acceptance.py, evidence.txt, model.py, probe.py. Предмет и батарея в коммит вердикта не входят. Frozen `НЕ ЗАЩИЩАЕТ` не содержит остатков с ловцом adversary; sourceCanon не объявлен. Прежний К-04 с ловцом reviewer вне повторного предмета.

Не проверено: живой GitHub/права API, фактическая частота повреждённых ответов, все комбинации некорректных полей, архитектурные предметы вне области; 087 указан отдельно после завершения прогона.

`env TMPDIR=<копия>/tmp/j/tmp-087 bash fixtures/_krasnye_087.sh` в отдельном клоне rc0: `ИТОГ 087: клеток ok=110 КРАСНО=0; стаб-пак: поймано 31/31 (subject)`.

Модель-факт `openai-codex/gpt-6.1-terra`: `models_actual.sh --tsv --bind --session Adversary243b` rc0; `check_sud_model.sh --verdict adversary --trace <копия>/tmp/j/trace.tsv --object e8417a247966f2681e382b214dc96d53494ea873 --session Adversary243b --assigned-model openai-codex/gpt-6.1-terra` rc0.
