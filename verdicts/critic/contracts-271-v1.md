FAIL
OBJECT=44ab2345cb7dbdc61670979e36e693f2b235d3b2
СУД: repo=dev-harness; предмет=271; фаза=контракт v1; роль=critic; вызов=1/2; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; сессия=Crit271a; SHA=44ab2345cb7dbdc61670979e36e693f2b235d3b2; предыдущий=-; исключение=нет

## Блоки

БЛОКИРУЕТ contracts/271-pin-pr-podgotovka.md:43 — обязательная модель сливает различные значения JSON-чисел в один смысловой результат. КЛАСС: К-09.
ОБЯЗАТЕЛЬСТВО: И4 — структурное сравнение JSON, единственное исключение — верхний version указанного файла; строка 49 включает произвольные значения. `B --model` обязана быть честной моделью.
СОСТОЯНИЕ: два существующих Git commit несут `package/case.json` с `{"value":9007199254740992}` и `{"value":9007199254740993}`. Это стандартный JSON, поле не исключено. `reference.py:94-95` передаёт числа через Node JSON.parse/JSON.stringify и теряет точность; эта операция относится к сравнению, а не только к отдельно требуемому Node-канону digest.
НАБЛЮДЕНИЕ: на неизменённой reference в одноразовом клоне ниже `byteEqual=false`, но `semanticEqual=true`; модель не исполняет И4, хотя батарея модели зелена. Закрывающее свойство: различение значений в заявленной области JSON и отдельный исполняемый контроль модели и реализации на таких значениях. Сужение входной области требует полномочного решения, не молчаливого отказа от инварианта.

БЛОКИРУЕТ contracts/271-pin-pr-podgotovka.md:56 — ПОСЛЕ-приёмка противоречит самой себе. КЛАСС: К-07.
ОБЯЗАТЕЛЬСТВО: строка 55 требует ПОСЛЕ `B --repo .` rc0 FAILURES 0, строка 58 — зелёную батарею для revision-only; строка 56 без ограничения ДО требует для того же `B --repo . --case revision-only` `RED revision-only`.
СОСТОЯНИЕ: добросовестная реализация выдаёт для операции compare rc1 при revision-only, а батарея оценивает это как успех клетки. См. фактический `--model`: `GREEN revision-only ... {"rc": 1, ...}` и `CELLS 37 FAILURES 0`.
НАБЛЮДЕНИЕ: один и тот же критерий одновременно требует GREEN и RED этой клетки после реализации; rc1 субъекта и RED батареи — разные вещи. Указать ДО-контекст красного запуска и отдельно rc1 субъекта/зелёную клетку ПОСЛЕ, сохранив полное побайтное сравнение.

БЛОКИРУЕТ contracts/271-pin-pr-podgotovka.md:62 — заявленный честный сосед внутри снимка не предъявлен, обязательное доказательство нормы 237 отсутствует. КЛАСС: К-01.
ОБЯЗАТЕЛЬСТВО: проверка будущих refs на настоящем Git и честный сосед внутри документированной границы, не отказ среды вместо предметной проверки.
СОСТОЯНИЕ: `context.py:73-93` добавляет будущие теги, затем заменяет один закреплённый объект на 40 нулей и ожидает `CalledProcessError`. Это отсутствующий Git-объект, а не честный сосед внутри снимка; иной проверки соседа там нет.
НАБЛЮДЕНИЕ: `--future-refs` печатает `fatal: ambiguous argument '0000000000000000000000000000000000000000^{commit}'` и затем `FUTURE_REFS_UNCHANGED PINNED_SOURCE_CONTROL_RED`, rc0. Предъявить настоящего корректного соседа внутри границы и его различимый предметный результат; сохранить отдельную проверку будущих тегов и rc2 для недоступного окружения.

## Остаток проверки

СОВЕТ contracts/271-pin-pr-podgotovka.md:43 — при `config/judges-policy.json` station.testFinding=residual адресовать architect и reviewer пробел батареи: мутация имеющейся операции `value.pop(IGNORE[1], None)` дополнительным рекурсивным удалением `version` внутри того же manifest оставляет полный `--model` зелёным (`CELLS 37 FAILURES 0`, rc0). Источник входа — прямо заявленное вложенное version И4; существующая клетка `nested-version` меняет верхнее поле ДРУГОГО файла (`probe.py`, OTHER), а не вложенное поле исключённого файла. Производственной реализации ещё нет, дефект честной production не утверждается. Ловец: architect, отдельная клетка с вложенным полем внутри manifest и честным соседом; reviewer проверяет её.

## Доказательства

Среда: `pwd` = `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/t07b018d3d/m`. Изначально HEAD был detached `236f65e3d54e0de0cb8b8ff405f1977c2ee89e4d`; setup дал `ОТКАЗ: JUDGE_OBJECT_MISMATCH: HEAD копии ≠ заданный OBJECT`, rc1. `git switch wip/271/critic` и повтор setup: rc0, OBJECT совпал, JUDGE_BRANCH=wip/271/critic, JUDGE_SCRATCH внутри копии. Это исправленная среда, не дефект предмета.

`bash scripts/models_actual.sh --tsv --bind --session Crit271a` rc0, полный вывод:
```text
critic	openai-codex/gpt-6.1-terra	allowed	Crit271a	44ab2345cb7dbdc61670979e36e693f2b235d3b2
critic	openai-codex/gpt-6.1-terra	allowed	Crit271a	44ab2345cb7dbdc61670979e36e693f2b235d3b2
```

Сдаточный лист первым: `bash scripts/check_sdacha.sh . contracts/271-pin-pr-podgotovka.md --run` rc0, `СДАЧА: лист зелёный (двери=13 карта=17/17 дельта=0)`. Затем по одному с `nice -n 10`, TMPDIR=копия/tmp/j: `B --model` rc0 `CELLS 37 FAILURES 0`; `B --stabs` rc0 `STABS 6 ZHIVYH 0`, во всех шести строках CONTROL 0, NAMED_RED True и HONEST_NEIGHBOR True; `B --catalog` rc0 `CELLS 37 STABS 6`; `B --sintaksis` rc0 `SYNTAX_VALIDATED`; `B --repo .` rc1 `CELLS 37 FAILURES 37`, все 37 только MISSING_PRODUCTION; `B --repo . --case revision-only` rc1 `RED revision-only ["MISSING_PRODUCTION"]`, `CELLS 1 FAILURES 1`. parsing_hygiene --model rc0 4/4; check_context rc0 `FROZEN_SOURCES 158 INTERSECTIONS 380 PINNED_TAGS 466`; check_context --future-refs rc0 с указанной fatal-строкой и `FUTURE_REFS_UNCHANGED PINNED_SOURCE_CONTROL_RED`. check_spec_ready, check_provodka --grammar, check_threat_model, check_precision_gate, check_predposylki и check_ceilings — каждый rc0.

Пересчёт по `git for-each-ref refs/tags/frozen/contracts/` и frozen-блобам через census235: `LIVE_REFS 466 PINNED 466 MISSING 0 EXTRA 0`, `RECALCULATED 158 INTERSECTIONS 380 RECORDS_MATCH True ROWS_MATCH True`, `EXTRA_REFS []`, rc0. Проверка не доказывает заявленного честного соседа выше. На архитектурной справке `git diff a9cb771e 87c53b7c -- tooling/fixtures/private-ports/manifest.json` rc0: единственная правка `"version": "2.6.39"` → `"version": "2.6.40"`; manifest 87c53b7c имеет snapshotNumber 34, APPROVED, GRANTED. Сигнал не заменяет официальные двери по тексту И5.

### Числовой контрпример модели

Одноразовый клон `git clone --local --no-hardlinks "$PWD" "$PWD/tmp/mut"`; после возврата reference к байтам OBJECT создан отдельный Git-репозиторий: `git init -b main`, два последовательных коммита одного `package/case.json` со значениями ниже; вызван `python3 fixtures/workshop_project/pin_pr_271/reference.py compare <repo> <old-full-sha> <new-full-sha> package`. Сырой вывод зонда `python3 ../number_probe.py` из `tmp/mut`, rc0 самого зонда:
```text
INPUT old={"value":9007199254740992} new={"value":9007199254740993}
EXPECTED byteEqual=false semanticEqual=false rc=1
ACTUAL rc= 1 stdout= {"admission": "NOT_EVALUATED", "byteEqual": false, "changedFiles": ["package/case.json"], "ignoredFields": ["tooling/fixtures/private-ports/manifest.json#/version"], "kind": "pin-package-comparison/1", "semanticEqual": true} stderr= ''
```
Первый вызов зонда с ошибочным путём `python3 tmp/number_probe.py` дал rc2 `can't open file .../tmp/mut/tmp/number_probe.py`; исправленный путь и повтор на неизменённой модели дали вывод выше.

### Мутации в одноразовом клоне

`python3 ../nested_mutation.py` в `tmp/mut`: после существующего pop верхнего version добавлено рекурсивное удаление version из словарей/массивов только этого manifest. `bash fixtures/workshop_project/pin_pr_271/red_pin_pr_271.sh --model` rc0: все 37 `GREEN`, завершающая сырая строка `CELLS 37 FAILURES 0`; изменение входа не вносилось. Независимый честный полный контроль OBJECT также rc0 `CELLS 37 FAILURES 0`. Название клетки `nested-version` не доказывает вложенное JSON-поле: конкретный вывод указывает `changedFiles: ["tooling/fixtures/private-ports/nested/manifest.json"]`.

В том же клоне отдельные замены reference выполнялись по одной с восстановлением исходного файла после серии; команды — `bash fixtures/workshop_project/pin_pr_271/red_pin_pr_271.sh --model --case <клетка>`. Ниже сырые строки результатов и код каждой команды; тело JSON с динамическими SHA опущено, вывод rc и диагностика не изменены:
```text
ignore-any-version / payload-version: rc1
RED payload-version ["result"]
CELLS 1 FAILURES 1
semantic-admits / revision-only: rc1
RED revision-only ["rc"]
CELLS 1 FAILURES 1
no-forward / prepare-rollback: rc1
RED prepare-rollback ["rc", "diagnosis", "product-unchanged"]
CELLS 1 FAILURES 1
no-approval / prepare-unapproved: rc1
RED prepare-unapproved ["rc", "diagnosis", "product-unchanged"]
CELLS 1 FAILURES 1
no-digest / prepare-digest-mismatch: rc1
RED prepare-digest-mismatch ["rc", "diagnosis", "product-unchanged"]
CELLS 1 FAILURES 1
branch-exists / prepare-existing-branch: rc1
RED prepare-existing-branch ["diagnosis"]
CELLS 1 FAILURES 1
dirty-allowed / prepare-dirty-tracked: rc1
RED prepare-dirty-tracked ["rc", "diagnosis", "product-unchanged"]
CELLS 1 FAILURES 1
extra-file / prepare: rc1
RED prepare ["product-files"]
CELLS 1 FAILURES 1
commit / prepare: rc1
RED prepare ["forbidden-command", "branch"]
CELLS 1 FAILURES 1
push / prepare: rc1
RED prepare ["forbidden-command", "branch", "remote-refs"]
CELLS 1 FAILURES 1
```
Удаления предикатов — исходные проверки reference для forward, approvalStatus, digest, branch и dirty; прочие изменения — изменение условия игнорирования на любой JSON-объект, возврат 0 при same, запись EXTRA, настоящий `git commit --allow-empty` и настоящий `git push`. В случае branch-exists Git сам отказал с `PIN_INPUT`, поэтому клетка красна диагнозом, а не доказательством разрешения существующей ветки.

## Карта классов

К-01: блок — нет обязательного честного соседа снимка; вход context.py:73-93.
К-02: чисто — вход задание R-1319/V-0785, контракт И4/И5 и настоящий diff двух архитектурных SHA.
К-03: чисто — вход pinned census, 158 источников, 380 строк, пересчёт rc0.
К-04: чисто — вход зоны контракта и пересчёт 380 пересечений.
К-05: чисто — вход раздел приёмки, команды перечислены; противоречие результата отдельно К-07.
К-06: чисто — вход И6 и `--repo .` rc1 с MISSING_PRODUCTION; будущий отсутствующий объект рассматривается в К-01.
К-07: блок — взаимоисключающие красная и зелёная revision-only.
К-08: чисто — вход 6 адресных стабов rc0 и собственные мутации; рекурсивное исключение version — остаток теста по effective policy.
К-09: блок — потеря различия чисел в обязательной модели.
К-10: чисто — вход probe.py evaluate: JSON/rc, refs/index/config/files/remote/trace2; модельный дефект отдельно К-09.
К-11: чисто — вход probe.py world: литеральный DIGEST и ожидаемый результат до вызова субъекта.
К-12: чисто — вход canonical.cjs и опубликованный verify-pin.js: одинаковые sort/JSON.stringify/SHA для digest.
К-13: н/п — вход И3 и предпосылки: секретов, токенов, сетевых полномочий нет.
К-14: чисто — вход `json-equivalent` и `prepare-equivalent-lock`, --model rc0.
К-15: чисто — вход каталог 37/6, независимый AST-счёт verify.py/evidence и census 158/380/466.
К-16: чисто — вход И5, admission NOT_EVALUATED, риск и модель угроз; прежние двери не переданы CLI.
К-17: н/п — вход АРХИТЕКТУРА: станционная CLI, не новая операция продукта; модель архитектурного продукта не меняется.
