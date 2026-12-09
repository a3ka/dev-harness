accept
OBJECT=0051cb4ccd9a215c1e6363bd6099e7ab85be5b0e
СУД: repo=dev-harness; предмет=229; фаза=контракт v3; роль=critic; вызов=2/2; сессия=Crit229c; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=0051cb4ccd9a215c1e6363bd6099e7ab85be5b0e; предыдущий=verdicts/critic/contracts-229-v3-vyzov1-fail.md; исключение=R-0780/V-0339

## Область и закрытие К-04

Повтор ограничен предыдущим блоком, двумя советами и последствиями дельты. `git diff 9ccb0e68a 0051cb4cc -- contracts/229-g1-g9-judges-policy.md` rc 0: 384 добавленные строки, из них 383 ПЕРЕСЕЧЕНИЕ и пустая строка; удалений нет, И-пункты допуска не изменены. Merge и все три показанных изменяющих текст коммита 2353e981a, 86c073ffd, 6bb1c2528 содержат РАЗРЕШИЛ-ВЛАДЕЛЕЦ для этого пути и v3. Фактическое слово владельца вне текста коммитов повторно не установлено.

Собственный независимый пересчёт `python3 -B tmp/j/census_critic.py`, rc 0: `TAGS 223 BLOBS 222 ZONES 25 PAIRS 549 DECL 549 MISSING 0 EXTRA_NONZONE 0`. Скрипт читает по git последний frozen/contracts/NNN/v каждого чужого номера, сопоставляет точные пути, оба направления вложенности и glob симметрично, роли с дефисом без исключения одинаковых ролей; verdict-каталоги исключены. Каждая из 549 пар есть в декларациях, отсутствующих путей зон нет. Новые строки ограничены «только добавление адресного допуска 229 v3 (если путь затрагивается); остальные обязательства сохранены». Это закрывает именно К-04, а не утверждает совместимость произвольной будущей реализации.

Соседняя мутация: собственный Git-клон, frozen 777/1 с `ЗОНА implementer-glm: fixtures/nested/file.py`, зона 229 того же implementer-glm — `fixtures/nested/`; удаление сравнения одинаковых ролей уже существует в `stabs/context-skips-same-role/context.py`. `python3 -B tmp/j/neighbor.py` rc 0:
```
honest rc 0 'FROZEN 1 BLOBS 1 OVERLAPS 1 MISSING 0\n' ''
mutant rc 0 'FROZEN 1 BLOBS 1 OVERLAPS 0 MISSING 0\n' ''
honest-missing rc 1 'FROZEN 1 BLOBS 1 OVERLAPS 1 MISSING 1\nMISSING implementer-glm fixtures/nested/ 777\n' ''
```
Первая попытка того же скрипта с номером 111 rc 1 из-за двух существующих путей 111 в клоне (`FROZEN_CONTRACT_AMBIGUOUS`); результат не засчитываю предметной краснотой. Для 777 эта ошибка устранена. Адресный стаб и существующая клетка `context-same-role` уже включены в батарею; сочетание с дефисом и вложенностью проверено отдельно выше.

## Советы предыдущего суда и границы

Вход: `grant_cells.py`, `source.json`, `context_cells.py`, `evidence.txt`. `future_door_control` запускает настоящую --sudit в отдельной копии одного мира до тегов; после тегов сверяет rc/stdout/stderr и суффикс START за исключением времени. Это закрывает совет о сравнении самой двери. `grant-extra-field` добавляет поле к корректному опубликованному допуску; стаб `grant-extra-field-accepted` удаляет сравнение `row != expected`, и по свидетельству автора пойман этой клеткой; `grant-owner-mismatch` отдельно связан с `grant-trust-ledger`. В `evidence.txt:438-449` сырой вывод автора с RED обоих и четырёх стабов census; это свидетельство автора, а не приписываемый себе прогон. Честный сосед — grant-interruption. Содержимое `grant_cells.py` в дельте — только добавления, исходный код модели judges_policy.py не изменён.

СОВЕТ contracts/229-g1-g9-judges-policy.md:93 — для future-refs явный адресный стаб именно ветви сравнения двери не предъявлен; анализ кода и честное сравнение не являются самостоятельным доказательством поимки каждого изменения поведения. Ловец reviewer; при testFinding=residual замечание к тесту не повышается до production FAIL.

## Фактический stab-прогон

`env -i PATH="$PATH" HOME=/tmp/dev-harness-verify/Crit229c/tmp TMPDIR=/tmp/dev-harness-verify/Crit229c/tmp LANG=C.UTF-8 bash fixtures/workshop_project/judges_policy_229/red_judges_policy_229.sh --stabs --case context-same-role` rc 0 (275.15 с). Выбранная честная клетка зелена; цикл стабов исполняет все их связи независимо от --case. Адресные результаты:
```
context-same-role ok
KLETKI 1 KRASNYH 0
STAB grant-trust-ledger grant-owner-mismatch RED RC 0!=1
STAB grant-extra-field-accepted grant-extra-field RED RC 0!=1
STAB context-skips-same-role context-same-role RED CONTEXT_COMPLETE b'FROZEN 1 BLOBS 1 OVERLAPS 0 MISSING 0\n'
STAB context-word-role-only context-hyphen-role RED CONTEXT_COMPLETE b'FROZEN 1 BLOBS 1 OVERLAPS 0 MISSING 0\n'
STAB context-one-way-parent context-own-parent RED CONTEXT_COMPLETE b'FROZEN 1 BLOBS 1 OVERLAPS 0 MISSING 0\n'
STAB context-no-foreign-parent context-foreign-parent RED CONTEXT_COMPLETE b'FROZEN 1 BLOBS 1 OVERLAPS 0 MISSING 0\n'
STABY 56 SVJAZI 77 ZHIVYH 0
```
Строки двух grant RED сокращены после rc; полный вывод дан фактическим прогоном. Полную честную модель в этом вызове не запускал.

## Реальная production-батарея

`env -i PATH="$PATH" HOME=/tmp/dev-harness-verify/Crit229c/tmp TMPDIR=/tmp/dev-harness-verify/Crit229c/tmp LANG=C.UTF-8 python3 -B fixtures/workshop_project/judges_policy_229/production_red_v3.py` rc 0 (744.93 с): `KLETKI 162 KRASNYH 7`, `PRODUCTION_RC 1 NEW_RED 7`. Красны ровно grant-interruption, grant-environment, grant-stop, grant-second-use, grant-replayed-row, grant-future-refs, grant-content-repeat; остальные клетки зелёны. Это предреализационная краснота, не заявка на готовность production.

## Заморозка и 235

`fixtures/workshop_project/zakryt_spawn_235/context.py` читает высшие frozen-блобы; в `context.json` запись 229 сейчас ссылается на frozen/contracts/229/2, хэш и выдержки его текста; `intersections.txt` содержит производные строки. После публикации frozen/contracts/229/3 в том же PR потребуется обновить оба файла командой `python3 -B fixtures/workshop_project/zakryt_spawn_235/context.py --write` в мире с новым тегом и затем проверить обычным вызовом без --write. Сам блок исторического census в замороженном контракте 235 переписывать нельзя: context.py сверяет его с frozen/contracts/235/1. Текущий census 235 для v3 до появления тега не объявляется проверенным.

На OBJECT нет v3 accept-блоба: freeze_contract.sh читает именно `HEAD:verdicts/critic/contracts-229-v3.md`, первую строку и карту классов; этот коммит после приёмки оркестратором доставляет accept, а не сам тег. `check_zones.sh` до accept и разрешения использует зоны старшего frozen-блоба, при обоих условиях — HEAD v3; `check_contract_frozen.sh` сравнивает HEAD-блобы contracts/ и plans/ с высшими тегами и для предстоящего v3 требует accept, разрешение в каждом изменяющем коммите и совпадение локального refs/frozen-hold, либо предусмотренный CI-маршрут без hold. РАЗРЕШИЛ-ВЛАДЕЛЕЦ у показанных изменяющих текст коммитов и merge имеется; учёт вызовов 1/2 и 2/2 есть в HANDOFF и двух вердиктах, однако это когнитивное условие, а не утверждение, что freeze считает оплаченные вызовы. Недостаёт доставки этого accept на HEAD, самой заморозки/удержания и последующей публикации v3, обновления снимка 235 и остальных штатных ворот. Заморозку и CI здесь не запускал.

## Учёт и независимость

HANDOFF строка 2 содержит вызов 2/2, сессию Crit229c, OBJECT, предыдущий FAIL и исключение; Crit229b по записи оборван без вердикта. `git rev-parse origin/wip/229/obj-v3b` rc 0: OBJECT. `bash scripts/pre_judge.sh setup --repo "$PWD" --object 0051cb4ccd9a215c1e6363bd6099e7ab85be5b0e --subject 229 --role critic` rc 0. `bash scripts/models_actual.sh --tsv --bind --session Crit229c` rc 0, полный вывод:
```
critic	openai-codex/gpt-6.1-terra	allowed	Crit229c	0051cb4ccd9a215c1e6363bd6099e7ab85be5b0e
critic	openai-codex/gpt-6.1-terra	allowed	Crit229c	0051cb4ccd9a215c1e6363bd6099e7ab85be5b0e
```
Назначение critic в config: apex-sol → gpt-terra, autoFallback=false; `models_actual.sh --tsv --bind --session Architect229g` rc 0: две строки architect/openai-codex/gpt-6.1-sol/allowed/Architect229g/-. Автор и судья — разные сессии. Побайтность первого вердикта проверена `git hash-object` и `git rev-parse origin/wip/229/critic:verdicts/critic/contracts-229-v3.md`: оба 7025d8ec923167b68732b80fb084d62738d0fafb.

## Карта классов

К-01: чисто — без изменений с вызова 1; setup rc 0, официальные pre_critic/check_sdacha переданы заданием, повторно не запускались.
К-02: чисто — без изменений с вызова 1; owner-строки изменяющих коммитов и merge прочитаны.
К-03: чисто — без изменений с вызова 1; frozen 235 и 245 включены в независимый census.
К-04: чисто — независимый census 549/0, соседняя мутация и доказательства выше.
К-05: чисто — без изменений с вызова 1; И-текст контракта не изменён.
К-06: чисто — без изменений с вызова 1; ошибка среды первой попытки соседа не принята за предметную красноту.
К-07: чисто — без изменений с вызова 1; future-refs использует настоящую дверь в двух мирах.
К-08: чисто — четыре адресных census-стаба и грант-стабы в evidence автора, соседняя мутация выше.
К-09: чисто — без изменений с вызова 1; изменённые грант-клетки добавляют два входа.
К-10: чисто — grant_cells.py сравнивает полный результат двери и START, кроме времени.
К-11: чисто — до субъекта берётся история и изолированная копия мира, grant_cells.py.
К-12: чисто — без изменений с вызова 1; git и стандартная библиотека.
К-13: чисто — без изменений с вызова 1; граница защищённой публикации прежняя.
К-14: чисто — честная декларация и отказ при её удалении в context_cells.py и соседней мутации.
К-15: чисто — независимый census 549/0 и совпадающие множества деклараций; остальные числа — evidence автора.
К-16: чисто — без изменений с вызова 1; риск и модель угроз не менялись.
К-17: н/п — станционная политика, продуктовая архитектура не меняется.
