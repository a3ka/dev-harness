accept
OBJECT=2d16036523e967813b9b42b902f68c97c190288b
СУД: repo=dev-harness; предмет=271; фаза=контракт v1; роль=critic; вызов=2/2; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; сессия=Crit271b; SHA=2d16036523e967813b9b42b902f68c97c190288b; предыдущий=Crit271a FAIL (К-09, К-07, К-01); исключение=246

## Область и решение

Повтор по §246: проверены три доказанных блока Crit271a и адресный совет о вложенном version, дельта исправления и зависимый регресс. Неизменённые поверхности не пересуждались. Блокирующих нарушений в этой области не найдено.

К-09: `contracts/271-pin-pr-podgotovka.md:43` задаёт точное равенство литералов JSON-чисел, включая знак и экспоненту, без ограничения длины, и явно различает number и string. Это явное определение, а не молчаливый отказ от больших чисел. В независимом Git-мире со своими двумя коммитами `package/case.json` повторён исходный зонд Crit271a: `python3 tmp/critic271_number.py` rc0; непосредственный compare модели rc1:
```
INPUT 9007199254740992 9007199254740993
rc 1 stdout {"admission": "NOT_EVALUATED", "byteEqual": false, "changedFiles": ["package/case.json"], "ignoredFields": ["tooling/fixtures/private-ports/manifest.json#/version"], "kind": "pin-package-comparison/1", "semanticEqual": false} stderr ''
```
`reference.py` использует JsonNumber и parse_int/parse_float без арифметики; `probe.py` содержит литеральные пары и фиксирует ожидаемые rc/JSON до субъекта. Честный сосед с тем же числовым литералом и изменёнными внешними пробелами зелён. Исправление проверено соседними мутациями ниже.

К-07: `contracts/271-pin-pr-podgotovka.md:56` разделяет ДО и ПОСЛЕ и rc субъекта и батареи. Действительные результаты ДО в disposable клоне на OBJECT:
```
B --repo . --case revision-only: rc1
RED revision-only ["MISSING_PRODUCTION"] {"subject": "scripts/prepare_pin_pr_271.sh"}
CELLS 1 FAILURES 1
B --model --case revision-only: rc0
GREEN revision-only [] {"rc": 1, "stdout": "{\"admission\": \"NOT_EVALUATED\", \"byteEqual\": false, \"changedFiles\": [\"tooling/fixtures/private-ports/manifest.json\"], \"ignoredFields\": [\"tooling/fixtures/private-ports/manifest.json#/version\"], \"kind\": \"pin-package-comparison/1\", \"semanticEqual\": true}\n", "stderr": ""}
CELLS 1 FAILURES 0
```
ПОСЛЕ ещё не исполнялось: production не входит в OBJECT.

К-01: `contracts/271-pin-pr-podgotovka.md:62` и `context.py:90-115`: замена снимка на честный сосед удалением выбранного 186/3 выбирает существующий 186/2 и меняет полный результат census; перенос закреплённого 186/3 на существующий commit 186/2 краснит тот же require_snapshot. На настоящем локальном клоне добавляются собственный и чужой будущие refs; закреплённый результат сравнивается до и после. `bash fixtures/workshop_project/pin_pr_271/check_context.sh --future-refs` rc0, сырой вывод:
```
HONEST_NEIGHBOR frozen/contracts/186/2 1b515ada88cdc7330b5be4c2b6fdf49829e90156 7f115cea9099d2ee54aa03f43e556982265e91531a5f5d907f73f474d63e09c1
PINNED_SOURCE_CONTROL_RED CONTEXT_DRIFT
FUTURE_REFS_UNCHANGED
FROZEN_SOURCES 158 INTERSECTIONS 380 PINNED_TAGS 466
```
Отдельно в одноразовом клоне заменён объект закреплённого 186/3 на отсутствующие 40 нулей. `python3 tmp/critic271_infra.py` rc0 самого драйвера, наблюдённый rc двери 2:
```
fatal: ambiguous argument '0000000000000000000000000000000000000000^{commit}': unknown revision or path not in the working tree.
Use '--' to separate paths from revisions, like this:
'git <command> [<revision>...] -- [<file>...]'
NOT_IMPLEMENTED: Command '['git', '-C', '/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/t2c58c79f2/m/tmp/mut', 'rev-parse', '0000000000000000000000000000000000000000^{commit}']' returned non-zero exit status 128.
```
Совет прошлого суда закрыт: `probe.py` изменяет вложенное version внутри самого исключённого manifest и внутри массива, стаб recursive-version адресно красен, revision-only — честный зелёный сосед. Стабы привязаны к клеткам кодом LINKS, не прозой контракта (Н-39).

## Собственные мутации

Одноразовый `git clone --local --no-hardlinks "$PWD" "$PWD/tmp/mut"`; `nice -n 10 python3 tmp/critic271_mutations.py` rc0 драйвера. Каждая замена применена отдельно к существующей операции reference и восстановлена. Ниже полный stdout реально выполненных атак; RC — батареи:
```
MUTATION float CASE numeric-big-integer RC 1
RED numeric-big-integer ["result"] {"rc": 1, "stdout": "{\"admission\": \"NOT_EVALUATED\", \"byteEqual\": false, \"changedFiles\": [\"tooling/fixtures/private-ports/cases.json\"], \"ignoredFields\": [\"tooling/fixtures/private-ports/manifest.json#/version\"], \"kind\": \"pin-package-comparison/1\", \"semanticEqual\": true}\n", "stderr": ""}
CELLS 1 FAILURES 1
MUTATION recursive-version CASE manifest-nested-version RC 1
RED manifest-nested-version ["result"] {"rc": 1, "stdout": "{\"admission\": \"NOT_EVALUATED\", \"byteEqual\": false, \"changedFiles\": [\"tooling/fixtures/private-ports/manifest.json\"], \"ignoredFields\": [\"tooling/fixtures/private-ports/manifest.json#/version\"], \"kind\": \"pin-package-comparison/1\", \"semanticEqual\": true}\n", "stderr": ""}
CELLS 1 FAILURES 1
MUTATION negative-zero CASE numeric-negative-zero RC 1
RED numeric-negative-zero ["result"] {"rc": 1, "stdout": "{\"admission\": \"NOT_EVALUATED\", \"byteEqual\": false, \"changedFiles\": [\"tooling/fixtures/private-ports/cases.json\"], \"ignoredFields\": [\"tooling/fixtures/private-ports/manifest.json#/version\"], \"kind\": \"pin-package-comparison/1\", \"semanticEqual\": true}\n", "stderr": ""}
CELLS 1 FAILURES 1
MUTATION decimal CASE numeric-integer-decimal RC 1
RED numeric-integer-decimal ["result"] {"rc": 1, "stdout": "{\"admission\": \"NOT_EVALUATED\", \"byteEqual\": false, \"changedFiles\": [\"tooling/fixtures/private-ports/cases.json\"], \"ignoredFields\": [\"tooling/fixtures/private-ports/manifest.json#/version\"], \"kind\": \"pin-package-comparison/1\", \"semanticEqual\": true}\n", "stderr": ""}
CELLS 1 FAILURES 1
MUTATION any-version CASE payload-version RC 1
RED payload-version ["result"] {"rc": 1, "stdout": "{\"admission\": \"NOT_EVALUATED\", \"byteEqual\": false, \"changedFiles\": [\"tooling/fixtures/private-ports/cases.json\"], \"ignoredFields\": [\"tooling/fixtures/private-ports/manifest.json#/version\"], \"kind\": \"pin-package-comparison/1\", \"semanticEqual\": true}\n", "stderr": ""}
CELLS 1 FAILURES 1
MUTATION semantic-admits CASE revision-only RC 1
RED revision-only ["rc"] {"rc": 0, "stdout": "{\"admission\": \"NOT_EVALUATED\", \"byteEqual\": false, \"changedFiles\": [\"tooling/fixtures/private-ports/manifest.json\"], \"ignoredFields\": [\"tooling/fixtures/private-ports/manifest.json#/version\"], \"kind\": \"pin-package-comparison/1\", \"semanticEqual\": true}\n", "stderr": ""}
CELLS 1 FAILURES 1
```
Мутации соответственно: float вместо JsonNumber; рекурсивный pop version после существующего pop; нормализация -0 к 0; нормализация 1.0 к 1; снятие ограничения IGNORE по имени файла; rc0 при same. Все операции производились по одной в одноразовой копии модели.

## Двери и счёт

Сдаточный лист в собственной копии первым: `bash scripts/check_sdacha.sh . contracts/271-pin-pr-podgotovka.md --run` rc0, `СДАЧА: лист зелёный (двери=14 карта=17/17 дельта=4)`. Далее последовательный `nice -n 10 python3 -B fixtures/workshop_project/pin_pr_271/verify.py` в disposable клоне OBJECT, rc0: `--repo .` rc1 (независимая сверка всех 50 RED ровно MISSING_PRODUCTION), `--model`, `--stabs`, `--catalog`, `--sintaksis`, parsing_hygiene --model, check_context, check_context --future-refs — rc0; revision-only --repo rc1, --model rc0; check_ceilings, check_spec_ready, check_provodka --grammar, check_threat_model, check_precision_gate, check_predposylki и check_sdacha --run — rc0. `INDEPENDENT_CENSUS 50 9 True`. `--stabs`: `STABS 9 ZHIVYH 0`, все 9 CONTROL=0, NAMED_RED=True, HONEST_NEIGHBOR=True; в том числе float-numbers/numeric-big-integer/numeric-same-literal, node-numbers/numeric-big-integer/json-equivalent, recursive-version/manifest-nested-version/revision-only. Сырые stdout/stderr отдельных дверей сохранены драйвером во временной копии `tmp/mut/fixtures/workshop_project/pin_pr_271/evidence.json`; это не производственная реализация.

Независимый пересчёт живых frozen refs и frozen-блобов через census235: `nice -n 10 python3 -B tmp/critic271_census.py` rc0:
```
LIVE_REFS 466 PINNED 466 MISSING 0 EXTRA 0
RECALCULATED 158 INTERSECTIONS 380 RECORDS_MATCH True ROWS_MATCH True
EXTRA_REFS []
```
Зоны `contracts/271-pin-pr-podgotovka.md:88-93` охватывают контракт/батарею, два новых production-скрипта и CI-файлы. Census дельтой не менялся.

Среда: начальный detached HEAD 236f65e3d54e0de0cb8b8ff405f1977c2ee89e4d; первый setup rc1 `ОТКАЗ: JUDGE_OBJECT_MISMATCH: HEAD копии ≠ заданный OBJECT`. `git switch wip/271/critic`, повтор `bash scripts/pre_judge.sh setup --repo "$PWD" --object 2d16036523e967813b9b42b902f68c97c190288b --subject 271 --role critic` rc0, OBJECT и ветка совпали; это исправленная среда, не дефект предмета.

`bash scripts/models_actual.sh --tsv --bind --session Crit271b` rc0, полный вывод:
```
critic	openai-codex/gpt-6.1-terra	allowed	Crit271b	2d16036523e967813b9b42b902f68c97c190288b
critic	openai-codex/gpt-6.1-terra	allowed	Crit271b	2d16036523e967813b9b42b902f68c97c190288b
```

## Карта классов

К-01: чисто — `check_sdacha --run` rc0 и `check_context --future-refs` rc0, честный сосед и отказ отсутствующего объекта выше.
К-02: чисто — без изменений с вызова 1; вход Crit271a: задание R-1319/V-0785 и И4/И5.
К-03: чисто — без изменений с вызова 1; вход Crit271a: frozen census и прежние обязательства.
К-04: чисто — без изменений с вызова 1; вход Crit271a: зоны и пересчёт пересечений.
К-05: чисто — вход строки приёмки ДО/ПОСЛЕ и фактические rc revision-only выше.
К-06: чисто — вход недоступный объект, context rc2; MISSING_PRODUCTION rc1.
К-07: чисто — вход раздельные ДО/ПОСЛЕ и модель revision-only rc0 при rc1 субъекта.
К-08: чисто — `--stabs` rc0, 9/0; собственные мутации выше rc1 батареи.
К-09: чисто — независимый числовой зонд и число/соседи в probe.py, мутации выше.
К-10: чисто — без изменений с вызова 1; вход Crit271a: probe.py evaluate.
К-11: чисто — вход литеральные NUMBERS/CASES и world до вызова субъекта в probe.py.
К-12: чисто — без изменений с вызова 1; вход Crit271a: canonical.cjs и verify-pin.js.
К-13: н/п — без изменений с вызова 1; вход Crit271a: нет секретов.
К-14: чисто — `--stabs` rc0 и честные соседи numeric-same-literal, json-equivalent, revision-only.
К-15: чисто — `verify.py` rc0, `INDEPENDENT_CENSUS 50 9 True`, пересчёт frozen rc0.
К-16: чисто — без изменений с вызова 1; вход Crit271a: И5 и модель угроз.
К-17: н/п — без изменений с вызова 1; вход Crit271a: станционная CLI.
