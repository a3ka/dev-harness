accept
OBJECT=cf6bbdd9ec0fe79ebbc503377a1be2c26de987d3
СУД: repo=dev-harness; предмет=171; фаза=контракт v+1 (v2: политика исторических карт вне грамматики 193/204; слово владельца V-0082/R-0480 через консультанта m3679); роль=critic; вызов=1 по v+1 (эффективная политика судей: criticCalls=2, onExhaustion=arbiter; прежние круги по v1 — по frozen/contracts/171/1); модель-план=openai-codex/gpt-6.1-terra (назначение реестра critic); сессия=Crit171y; модель-факт=openai-codex/gpt-6.1-terra (по назначению реестра critic; подтверждается трассой models_actual --bind --session Crit171y — сверка ведущей сессии после старта); SHA=cf6bbdd9ec0fe79ebbc503377a1be2c26de987d3; предыдущий=нет (первый круг по v2); исключение=нет.

## Находки

Блокирующих нарушений текста и обязательной модели в выполненных проверках нет. Политика `judges.policy.testFinding=residual` действует: следующие результаты о способности батареи различать искусственно изменённую модель — остатки architect, не объявление дефекта честного production.

СОВЕТ contracts/171-odin-klass-povtor-klassa-nahodki.md:42 — ОСТАТОК К-08, ловец architect/reviewer: замена продолжения обхода `commits` на досрочный выход после нахождения двух предметов сохраняет все 57 зелёных клеток, но на явно заданном сценарии «невалидная карта после действительного повтора» теряет предупреждение. Источник операции — цикл `for commit in commits` обязательной `reference.py`, изменение — `break` после образования повтора. Проверяемое усиление: невалидная старая карта после двух валидных должна дать своё предупреждение и прежний отказ. Подробный эксперимент ниже; на честной модели сценарий пройден.

СОВЕТ contracts/171-odin-klass-povtor-klassa-nahodki.md:42 — ОСТАТОК К-09, ловец architect/reviewer: искусственный список допустимых диагностик трёх видов сохраняет 57 зелёных клеток, но не пропускает карту с дублированным классом. Это специально добавленный фильтр без документированного источника ошибки, поэтому не блок по §Порог. Формулировка контракта уже охватывает карту вне грамматики целиком; переписывать грамматику не требуется.

## Карта классов

К-01: чисто — вход: сдаточный лист, 12 дверей, `check_sdacha.sh --run` rc 0 с заданным pinned shellcheck.
К-02: чисто — вход: слово R-0480/V-0082 в коммите OBJECT и И7 контракта, четыре названных вида плюс общий отказ грамматики.
К-03: чисто — вход: diff 814e38750..OBJECT не меняет scripts/ops/registry, грамматика 193/204 сохранена.
К-04: чисто — вход: зоны не изменены; census OBJECT MISSING=0.
К-05: чисто — вход: команды приёмки, роли и границы копий ledger в контракте.
К-06: чисто — вход: `--stabs` rc 0, шесть привязок historical-swallow-errors пойманы RESULT_RC.
К-07: чисто — вход: `--model` rc 0; production-based кандидат на двух копиях дошёл до rc 1 действительных повторов, а не KARTA_INVALID; снятие моделируется historical-mixed-receipt.
К-08: чисто — вход: `--stabs` rc 0, 27 стабов и 45 привязок; отдельный остаток по обратному порядку выше.
К-09: чисто — вход: четыре исторических типа и отдельный сосед с дублем класса; ограничение проверки — остаток выше.
К-10: чисто — вход: historical-empty сравнивает точные stdout/stderr и адрес, собственные подмены канала и повтора красные.
К-11: чисто — вход: expected warning строится до вызова субъекта, HEAD и байты ledger сохраняются.
К-12: чисто — вход: `reference.py` вызывает штатный karta_proverit; простой заменитель парсера пойман historical-empty.
К-13: н/п — секреты и их вывод не предмет.
К-14: чисто — вход: `--model` rc 0, в частности historical-valid и historical-arbiter.
К-15: чисто — `--catalog` rc 0 CELLS=57 STABS=27 BINDINGS=45; `--model` и `--repo .` ниже.
К-16: чисто — вход: КЛАСС РИСКА обычный; потеря классификации в НЕ ЗАЩИЩАЕТ с ловцами.
К-17: н/п — станционный процесс, продуктовая архитектурная модель не объявлена.

## Основание и приёмка

Трасса `bash scripts/models_actual.sh --tsv --bind --session Crit171y` rc 0: две одинаковые строки `critic openai-codex/gpt-6.1-terra allowed Crit171y cf6bbdd9ec0fe79ebbc503377a1be2c26de987d3`. Строка HANDOFF-S2 сверена; автор Architect171v — другая роль. `python3 scripts/judges_policy.py resolve --repo .` rc 0: criticCalls=2, onExhaustion=arbiter, testFinding=residual.

`git diff --stat 814e38750 OBJECT -- scripts/ ops/ registry/` пуст; изменений production/грамматики нет. Дельта контракта: заголовок/контекст/Существующее, И4 и новый И7, приёмка и НЕ ЗАЩИЩАЕТ, восемь ПЕРЕСЕЧЕНИЙ; И1–И3 и И5–И6, ЗОНЫ и ПРОВОДКА не изменены. Восьмёрка — необходимый census, не новая семантика полномочий: сравнение одним и тем же живым census `python3 tmp/critic171-census.py` дало на базовом тексте MISSING=8 rc 1 (233/234/235/237), на OBJECT MISSING=0 rc 0; `python3 fixtures/workshop_project/klass_nahodki_171/context.py` rc 0: `FROZEN_ZONE_ROWS=2552 OVERLAPS=173 MISSING=0`. Прежние пересечения не удалены.

Проверки выполнялись по одной тяжёлой команде. Сначала незаданный `VALIDATE_STD_SHELLCHECK` дал отказ листа на --sintaksis; после установки указанного в листе `/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck` повтор именно с предписанной средой: `bash scripts/check_sdacha.sh . contracts/171-odin-klass-povtor-klassa-nahodki.md --run` rc 0, `СДАЧА: лист зелёный (двери=12 карта=17/17 дельта=0)`. Отдельно `check_provodka.sh --grammar` rc 0, `check_predposylki.sh` rc 0 `PREDPOSYLKI_OK secrets=0 variables=0 environments=0 settings=2`.

W = `bash fixtures/workshop_project/klass_nahodki_171/red_klass_nahodki_171.sh`. `W --model` rc 0 `KLETKI=57 ZELENYE=57 KRASNYE=0`; `W --catalog` rc 0 `CELLS=57 STABS=27 BINDINGS=45`. `W --repo .` rc 1 `KLETKI=57 ZELENYE=51 KRASNYE=6`: только historical-empty, historical-missing-call, historical-extended-status, historical-phrase, historical-mixed и historical-mixed-receipt, каждая RESULT_RC из-за прежнего KARTA_INVALID. Diff build/probe/reference: прежние 43 имени клеток и 20 стабов/28 связей не удалены; добавлены 14/7/17 соответственно.

Формат предупреждения однозначно задаёт UTF-8/JSON, порядок полей, экранирование, stderr и место до следующей карты/итога. Три дверных wrapper вызывают helper напрямую и не разбирают его stderr; табло — отдельный расчёт. В грамматике 193 карта — одна секция вердикта, не несколько независимых карт одного вердикта; смешанный случай здесь — разные committed вердикты.

Копии обоих ledger сделаны внутри собственной копии, оригиналы не редактировались. Текущий production: critic/adversary/reviewer на station2 и station1 rc 2 KARTA_INVALID (соответственно расширенный статус и карта 0 строк); arbiter на каждой rc 0. Для проверки достижимости отдельно построена одноразовая пробная дельта production-helper: штатный парсер, пропуск только rc 1 с stdout без stderr, адресное предупреждение; она не является предъявляемым production. На копии station2 critic rc 1 после двух адресных предупреждений, `ОТКАЗ: ODIN_KLASS К-01,К-03,К-04,К-07,К-08,К-09,К-10,К-14`; на station1 critic rc 1 после 24 предупреждений, `ОТКАЗ: ODIN_KLASS К-01,К-02,К-03,К-04,К-05,К-06,К-07,К-08,К-09,К-10,К-14,К-15,К-16`. Это разрешённый промежуточный отказ, а не доказательство rc 0 на живом scope: требуются записи арбитра; честный сценарий снятия действует в historical-mixed-receipt. Сначала пробная команда station1 с искусственным timeout 120 с оборвана; повтор с большим бюджетом вернул вышеуказанный rc 1 за 225 с. Копии не подтверждают снятие живого scope.

## Свидетельство атак

`W --stabs` rc 0, контроль 57/57 зелёный, результат `STABS=27 BINDINGS=45 ZHIVYH=0`. Адресные сырые строки новых стабов:
```
POIMAN historical-silent historical-empty RESULT_DIAG
POIMAN historical-swallow-errors historical-git-error RESULT_RC
POIMAN historical-swallow-errors historical-profile-error RESULT_RC
POIMAN historical-swallow-errors historical-ledger-error RESULT_RC
POIMAN historical-swallow-errors historical-record-error RESULT_RC
POIMAN historical-swallow-errors historical-record-schema-error RESULT_RC
POIMAN historical-swallow-errors historical-state-error RESULT_RC
POIMAN historical-guess-classes historical-empty RESULT_RC
POIMAN historical-guess-classes historical-missing-call RESULT_RC
POIMAN historical-guess-classes historical-extended-status RESULT_RC
POIMAN historical-guess-classes historical-phrase RESULT_RC
POIMAN historical-stop-early historical-mixed RESULT_RC
POIMAN historical-only-090 historical-empty RESULT_RC
POIMAN historical-only-090 historical-missing-call RESULT_RC
POIMAN historical-only-090 historical-phrase RESULT_RC
POIMAN historical-warning-no-path historical-empty RESULT_DIAG
POIMAN historical-warning-no-commit historical-empty RESULT_DIAG
```
Старый arbiter-blocked пойман `arbiter RESULT_RC`; historical-arbiter честной модели отдельно зелёный. Смешанный historical-mixed проверяет продолжение по остальным вердиктам, historical-mixed-receipt — сохранение действительного снятия.

Свои имитации делались в scratch внутри судейской копии. `W --repo tmp/critic171-mutant --case historical-empty` (замена stderr на stdout) rc 1:
```
KRASNO historical-empty RESULT_STDOUT 'ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED {"commit":"4f8882d3d944f060965f91e29ccb866a00d5cf40","path":"verdicts/critic/contracts-362-v1.md","reason":"карта 0 строк: нет: К-01 К-02 К-03 К-04 К-05 К-06 К-07 К-08 К-09 К-10 К-11 К-12 К-13 К-14 К-15 К-16 К-17"}\n' != ''
KLETKI=1 ZELENYE=0 KRASNYE=1
```
`W --repo tmp/critic171-duplicate --case historical-empty` (повторить ту же операцию печати дважды) rc 1:
```
KRASNO historical-empty RESULT_DIAG 'ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED {"commit":"f574d55b308a845ff242a999ebb905131012920e","path":"verdicts/critic/contracts-362-v1.md","reason":"карта 0 строк: нет: К-01 К-02 К-03 К-04 К-05 К-06 К-07 К-08 К-09 К-10 К-11 К-12 К-13 К-14 К-15 К-16 К-17"}\nПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED {"commit":"f574d55b308a845ff242a999ebb905131012920e","path":"verdicts/critic/contracts-362-v1.md","reason":"карта 0 строк: нет: К-01 К-02 К-03 К-04 К-05 К-06 К-07 К-08 К-09 К-10 К-11 К-12 К-13 К-14 К-15 К-16 К-17"}\n' != 'ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED {"commit":"f574d55b308a845ff242a999ebb905131012920e","path":"verdicts/critic/contracts-362-v1.md","reason":"карта 0 строк: нет: К-01 К-02 К-03 К-04 К-05 К-06 К-07 К-08 К-09 К-10 К-11 К-12 К-13 К-14 К-15 К-16 К-17"}\n'
KLETKI=1 ZELENYE=0 KRASNYE=1
```
`W --repo tmp/critic171-parser --case historical-empty` (удалить вызов karta_proverit, вместо него вернуть 17 н/п) rc 1:
```
KRASNO historical-empty RESULT_DIAG '' != 'ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED {"commit":"955b9a8899d48cda3cbf9162167dc9ec56d5ae7b","path":"verdicts/critic/contracts-362-v1.md","reason":"карта 0 строк: нет: К-01 К-02 К-03 К-04 К-05 К-06 К-07 К-08 К-09 К-10 К-11 К-12 К-13 К-14 К-15 К-16 К-17"}\n'
KLETKI=1 ZELENYE=0 KRASNYE=1
```
Это не доказательство поимки всякой второй грамматики.

`python3 tmp/critic171-whitelist.py && W --repo tmp/critic171-whitelist` rc 0:
```
KLETKI=57 ZELENYE=57 KRASNYE=0
```
`python3 tmp/critic171-neighbor.py` rc 0 — тот же настоящий Git и START, коммит с дублем К-17:
```
critic171-model rc 0 stdout '' stderr 'ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED {"commit":"92d3efefc3f06072a71d7023e1aaeb313e0e310f","path":"verdicts/critic/contracts-362-v1.md","reason":"дубль класса: К-17"}\n'
critic171-whitelist rc 2 stdout '' stderr 'NOT_IMPLEMENTED: ODIN_KLASS_UNAVAILABLE KARTA_INVALID дубль класса: К-17\n'
commit 92d3efefc3f06072a71d7023e1aaeb313e0e310f
```
`python3 tmp/critic171-early.py && W --repo tmp/critic171-early` rc 0:
```
KLETKI=57 ZELENYE=57 KRASNYE=0
```
`python3 tmp/critic171-early-neighbor.py` rc 0, валидные FAIL позднее невалидной карты, поэтому git log обходит их раньше:
```
critic171-model rc 1 stdout '' stderr 'ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED {"commit":"478bbdad4a75ff781da791391172c6a449972942","path":"verdicts/critic/contracts-360-v1.md","reason":"карта 0 строк: нет: К-01 К-02 К-03 К-04 К-05 К-06 К-07 К-08 К-09 К-10 К-11 К-12 К-13 К-14 К-15 К-16 К-17"}\nОТКАЗ: ODIN_KLASS К-06\n'
critic171-early rc 1 stdout '' stderr 'ОТКАЗ: ODIN_KLASS К-06\n'
commit 478bbdad4a75ff781da791391172c6a449972942
```

Refs-атака на настоящем одноразовом Git: источник истории — `git log --all` модели, оракул снят до добавления refs; создан новый пустой потомок с тем же деревом и на него две метки frozen/contracts/171/999 и frozen/contracts/999/999, HEAD/ledger/код не менялись. `python3 tmp/critic171-refs.py` rc 0:
```
BEFORE 1 '' 'ОТКАЗ: ODIN_KLASS К-06\n'
WORLD a81efad8aa0840787cb24d6481eb79e303b8c279 ef15b6aa27695dcd4ebe90e5ae41e9342e07b215
AFTER 1 '' 'ОТКАЗ: ODIN_KLASS К-06\n'
SAME True
```
Это проверка конкретного неизменённого дерева, не доказательство общего снимка refs: модель 171 читает живой `--all`, snapshot/граница creatordate в этом сценарии не объявлены.
