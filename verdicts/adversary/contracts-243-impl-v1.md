FAIL
OBJECT=0b9c2f74bd58bf9fe4beca969ba7aff004dd0729
СУД: repo=dev-harness; предмет=243; фаза=реализация v1; роль=adversary; вызов=1; модель-план=openai-codex/gpt-6.1-terra; сессия=Adversary243; SHA=0b9c2f74bd58bf9fe4beca969ba7aff004dd0729; предыдущий=critic accept verdicts/critic/contracts-243-v1.md ef3fe81ef; исключение=нет

Модель-факт `openai-codex/gpt-6.1-terra`: `models_actual.sh --tsv --bind --session Adversary243` rc 0; `check_sud_model.sh --verdict adversary --trace tmp/j/trace.tsv --object 0b9c2f74bd58bf9fe4beca969ba7aff004dd0729 --session Adversary243 --assigned-model openai-codex/gpt-6.1-terra` rc 0. Автор OBJECT — не adversary. `judges.policy=station`, testFinding=residual.

## БЛОК — неполная запись API даёт ложный допуск

БЛОКИРУЕТ `scripts/check_ci_gate.sh:249` и контракт `contracts/243-sh5a-ci-required-checks.md:39,108,112`. Класс причины: silent-drop неполной структурной записи до выбора максимального run id.

ОБЯЗАТЕЛЬСТВО: И3 и модель угроз требуют именованного отказа при неполном/malformed ответе, а не выбора другого события. Доступный вход — неполный ответ actions/runs с реальным sha, total_count=2, двумя записями: id=10, path=.github/workflows/mobile.yml, event=push; id=11, тот же sha, event=pull_request, но отсутствует path. Карта: push→android-e2e, pull_request→ios-e2e. Check-runs: android-e2e success, ios-e2e skipped, оба completed. Поле path нужно для выбора, поэтому определить применимость нового прогона невозможно.

НАБЛЮДЕНИЕ: собственная команда `python3 -B tmp/j/incomplete.py` на OBJECT, настоящий gate в собственном Git-мире, подставной API: `rc=0`, stdout пуст, stderr `ok CI зелёный: обязательный итог «android-e2e» success, пропущены итоги других событий`. Новый неполный объект отфильтрован `r.get("path") == workflow`, после чего выбран старый push и skipped ios сочтён неактивным. Честный сосед полного push ответа — `python3 -B tmp/j/attack.py`, `honest rc 0`; `bad-id rc 1`. Свойство закрытия: неполные структурные записи не должны позволять выбирать старое событие, при сохранении точного отбора чужих полных записей. Это production-дефект, не только слабость батареи, и не подмена доверенного API: неполнота API прямо внутри защищаемой границы.

Воспроизведение независимо от временного файла: использовать `probe.world` и `probe.CURL` из `fixtures/workshop_project/ci_required_checks_243/probe.py` для обычного мобильного мира; в его CI243_RESPONSE дописать к исходному id=10 push запись с тем же sha, id=11, event=pull_request, status=completed, conclusion=success и без path, `total_count=2`; исходные check-runs не менять; вызвать `bash scripts/check_ci_gate.sh <world> <sha>` с `PATH=<поддельный curl>:$PATH` и `HARNESS_PROJECT_LAYER_ROOT=<world>`. Наблюдается указанный rc0 вместо И3 rc1.

## Таблица мутаций

Каждая отдельно в одноразовом клоне с собственным `.git`; затем возвращено исходное содержимое. Команда драйвера `python3 -B tmp/j/mutations.py` rc 0; он вызывает `B --repo <mutation-clone>` на каждую замену. Здесь B — `bash fixtures/workshop_project/ci_required_checks_243/red_ci_required_checks_243.sh`. Названы наблюдавшиеся красные клетки и общий результат; исходные честные клетки B — 46/0.

| Порча | B rc; CELLS/FAILURES | Пример обнаружения |
|---|---|---|
| игнорировать ключ | 1; 46/7 | required-skipped, required-missing |
| default требует legkij | 1; 46/3 | default-success, default-skipped |
| любой skipped без доказательства | 1; 46/4 | station-no-proof, station-api-proof |
| событие из GITHUB_EVENT_NAME | 1; 46/4 | mobile-pr, event-latest |
| не требовать выбранный итог | 1; 46/4 | required-missing, station-full-missing |
| отключить ci_klass dokaz | 1; 46/4 | station-no-proof; station-reuse ловит и отличие труб |
| зашить android/ios имена | 1; 46/9 | mobile-other-values |
| битый профиль → exit 0 в gate | 0; 46/0 | НЕ поймана |
| min id вместо max | 1; 46/1 | event-latest |
| подстрока вместо точного имени | 1; 46/1 | required-prefix |
| выбирать только success до max id | 0; 46/0 | НЕ поймана |

Дополнительно `python3 -B tmp/j/failures.py`: отдельные подмены gate на `exit 127`, `exit 1`, несуществующий инструмент в PATH; у каждой B rc1, `CELLS 46 FAILURES 33` (включая mobile-push, mobile-pr, required-skipped), положительный контроль честного production B rc0. Пустой check-runs ловится `api-empty`, весь skipped — `default-all-skipped` (B baseline ok). Нейтрализация proof проверена отдельно выше.

ОСТАТОК К-08/К-09, ловец architect: зелёная мутация `битый профиль → exit 0`: `python3 -B tmp/j/green_deceptions.py` дала честный gate `rc 1 CI_REQUIRED_CHECKS_PROFILE`, мутант `rc 0` на том же битом профиле. Profile-клетки вызывают resolver напрямую, а не gate, поэтому не защищают передачу отказа. Это недостаток теста при честном production, не отдельный production-блок; проверить честность закрытия поручено reviewer.

ОСТАТОК К-08/К-09, ловец architect: фильтр success до max: тот же `green_deceptions.py` на id=9 push/success и id=10 pull_request/failure с зелёным ios даёт честный gate rc0 с ios, мутант rc1 с android; B 46/0. Следовательно известный остаток критика воспроизводим как дефект батареи, но **не** как дефект OBJECT: production не фильтрует conclusion до max. Reviewer проверяет честность.

ОСТАТОК К-04, ловец reviewer: в frozen §Совместимость не перечислены добавления `status=completed` в fixtures/freeze_contract/b13_token.py и fixtures/dokazatelstva_098/_mir.sh. `git diff ddccf1280063193feae3cd2741f3c77164f0ef86 OBJECT -- <оба пути>`: каждое — добавление поля, без изменения ожидаемых rc; 992 и 098 ниже зелёные. Нарушения силы негативных проверок по этой дельте не наблюдалось.

В `НЕ ЗАЩИЩАЕТ` frozen 243 нет строки с ловцом adversary (ловцы reviewer/изоляция/GitHub permissions и orchestrator); остатки К-NN с таким ловцом отсутствуют. `sourceCanon` в профиле станции не объявлен, проектная норма сравнения карты с объявленным каноном неприменима.

## Регресс и область

`B --repo .` rc0 `CELLS 46 FAILURES 0`; `B --model` rc0 `CELLS 46 FAILURES 0`; `B --stabs` rc0 `STABS 20 FAILURES 0`, все `NAMED_RED True HONEST_NEIGHBOR True`; `B --catalog` rc0 `CELLS 46 STABS 20`; `VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck B --sintaksis` rc0. `python3 -B .../context.py` rc0 `FROZEN_SOURCES 135 INTERSECTIONS 327 LEGKIJ_FILES 65`; `measure.py` rc0 `EXECUTABLE_LEGKIJ BEFORE 3 AFTER_MODEL 0`, `REPORT_LINES BEFORE 87 AFTER_MODEL 87`; отдельный вызов `measure.executable_count` для production gate rc0 `EXECUTABLE_LEGKIJ_PRODUCTION 0`.

При первом 087 с TMPDIR внутри собственного предмета rc1: `cp: cannot copy a directory ... into itself`, `ИТОГ 087 ... КРАСНО=1`; это неверная геометрия scratch, не дефект gate. На неизменном OBJECT в disposable clone с TMPDIR вне дерева субъекта — `env TMPDIR=<копия>/tmp/j/tmp-087 bash fixtures/_krasnye_087.sh` rc0, `ok=110 КРАСНО=0`, 31/31. Первое `verify_antiplacebo --scope check_ci_gate` на главной копии rc1 из-за параллельной записи в её scratch (`FAIL дерево изменилось вне $WORK`), восемь проверок по существу прошли; после изоляции на disposable clone rc0, 8/8. Последовательно там же: `bash fixtures/freeze_contract/red_b13_token.sh` rc0, cases=54 failures=0; `bash fixtures/_krasnye_098.sh` rc0, стаб-пак 21/21; `bash fixtures/parsing_hygiene_battery/run_battery.sh profile_resolver` и `... ci_klass` rc0, по 4/4.

`git diff --name-only ddccf1280063193feae3cd2741f3c77164f0ef86 OBJECT` rc0: 7 файлов: scripts/check_ci_gate.sh, scripts/profile_resolver.sh, harness.project.json, fixtures/ci_b_087/_toy.sh, fixtures/check_ci_gate/_repo.sh и два упомянутых мока. Других путей нет. Изменение кода и батареи в итоговый коммит не включено.

Не проверено: живой GitHub и права API (вне предмета); исчерпывающий перебор всех некорректных записей, реальная частота неполных ответов и отдельная атака на equal-id с противоречащими данными. Модель и оба зелёных тестовых обхода не являются доказательством ошибок production сверх названного БЛОКа.
