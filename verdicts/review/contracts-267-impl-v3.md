accept
OBJECT=11ad3640309ddd988fb2d7cf9ec713c088d1eadd
КЛАСС=рисковый
СУД: repo=dev-harness; предмет=267; фаза=реализация (замороженный 267/1); роль=reviewer; вызов=3; сессия=Rev267c; модель-план=anthropic/claude-opus-5-5; модель-факт=anthropic/claude-opus-5-5; SHA=11ad3640309ddd988fb2d7cf9ec713c088d1eadd; предыдущий=Rev267b accept (исправление по С-4, О-3); исключение=246.

Это вызов 3, scoped на дельте obj7→obj8 по §246. Он проверяет исправление двух пунктов Rev267b: регресса С-4, предсказанного советом и пойманного CI носителя на клетке 234 `marker-restart`, и остатка О-3. Нового полного поиска нет. Прежние блоки, советы С-1, С-3, С-5, С-6 и остаток Adv267f не пересуживаю, они приняты по триажу. Находки (reslop) — `.review/2026-12-23-267.md`, status: ready. **Блоков нет.** С-4 и О-3 закрыты. Открыт один новый совет architect, С-7.

Копия: `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/t2423c38c9/m`. Она стояла на 724f96128 (detached). Сделал `git switch -C wip/267/reviewer 11ad36403…` и получил HEAD = OBJECT. Батареи шли в чистом клоне `<копия>/tmp/clean` (`git clone --local --no-hardlinks`, HEAD=OBJECT, `status` пуст). Мутации шли в одноразовом клоне `<копия>/tmp/mut`. Окружение: `nice -n 10`, `VALIDATE_STD_SHELLCHECK=…/validators/shellcheck/0.11.0/shellcheck`, у станционной оболочки `LANG=C.UTF-8 LC_ALL=C.UTF-8`. `git fetch --no-tags origin wip/267/adversary wip/267/reviewer` в копии → rc1 («Please make sure you have the correct access rights»). Читал локальный tracking-ref `refs/remotes/origin/wip/267/adversary` = 3509462ea (вердикт Adv267f, родитель — OBJECT).

## Карта классов

- С-4 (production, локаль ключа, Rev267b): закрыт — К-02, К-03.
- О-3 (батарея, граница окна по B, Rev267b): закрыт — К-04.
- С-1, С-3, С-5, С-6 (советы Rev267b): приняты триажем, не пересуживались — К-06.
- С-7 (совет architect, новый): открыт — К-05, `.review`.

## К-01. Область, авторство, атомарность — соответствует

obj8 не является потомком d417e2a58: obj7 перенесён на main 738e12368. `git range-diff 738e12368..11ad36403 <mb>..d417e2a58`: коммиты 1, 3–9 `=`. Коммит 2 (orchestrator, CI-шаг) отличается только регенерацией `ci.yml` (`!`, строки keys матрицы). Перенесённый obj7 — это dadb716e6. Поверх него ровно 3 коммита:
```
5c871134b A=architect<architect@dev-harness.local> C=architect<architect@dev-harness.local>  fixtures/workshop_project/incr_merge_base_267/{SDACHA.md,cases.py,evidence.json,probe.py,reference.py,verify.py}
cfcd1275a A=implementer<implementer@dev-harness.local> C=implementer<implementer@dev-harness.local>  scripts/run_ci_lane.sh | 28 +++++++++++++++++++++-------
11ad36403 A=architect<architect@dev-harness.local> C=architect<architect@dev-harness.local>  fixtures/workshop_project/incr_merge_base_267/{SDACHA.md,cases.py,evidence.json,probe.py,reference.py}
```
`git diff --stat dadb716e6 11ad36403` затрагивает 7 файлов: 6 в `fixtures/workshop_project/incr_merge_base_267/` и `scripts/run_ci_lane.sh`. Сверка с ЗОНА-строками frozen-блоба (`git show frozen/contracts/267/1^{commit}:contracts/267-incr-okno-merge-base.md`, строки 105–106): `fixtures/workshop_project/incr_merge_base_267/` — ЗОНА architect, `scripts/run_ci_lane.sh` — ЗОНА implementer (ПЕРЕСЕЧЕНИЕ 083, 087). `git diff --quiet frozen/contracts/267/1^{commit} 11ad36403 -- contracts/267-incr-okno-merge-base.md` → rc0. Контракт, `registry/`, `.github/workflows/ci.yml`, roles/ и AGENTS.md дельтой не тронуты. Implementer не правил проверки, architect не правил production. Каждый коммит атомарен и ссылается на 267 и свой пункт (О-3, С-4, клетки locale).

## К-02. С-4 закрыт: код production

`git diff dadb716e6 11ad36403 -- scripts/run_ci_lane.sh`:
- `:73-77` — `KEY_LOCALE=(env "LC_ALL=$LC_ALL")`, если `LC_ALL` задан (в том числе пустым), иначе `KEY_LOCALE=(env -u LC_ALL)`. Вычисляется один раз до цикла.
- `:115` — `timer=(env LC_ALL=C timeout --verbose --kill-after=2s "${limit}s")`: C получает только процесс таймера.
- `:167,170` — `… "${timer[@]}" "${KEY_LOCALE[@]}" bash -c "exec 2>&3; $cmd"`. Прежний префикс `LC_ALL=C` на всю команду снят в обеих ветвях case.

Цепочка `env LC_ALL=C timeout … env -u LC_ALL bash` работает через exec. У bash ключа PID тот же, что у дочернего процесса таймера, поэтому TERM и KILL адресуются прежнему процессу. Детектор истечения (`:184,192-193`) сравнивает префикс `^timeout: sending signal (TERM|KILL) to command `, без имени команды. Канал факта и fd-развод К-01 не менялись. shellcheck 0.11.0, `uniq -c` по тексту замечаний: dadb716e6 и OBJECT дают одно и то же `SC2034 LANE_WEIGHT` — без изменений.

Своя проба, синтетический registry с настоящим раннером OBJECT (`tmp/forge.sh`, `CI_LEGKIJ_TIMEOUT_SECONDS=5`):
```
=== stepenv
+ printf 'step LC_ALL=%s\n' "${LC_ALL-<unset>}"
step LC_ALL=C.UTF-8
замер: stepenv 0
rc=0
```
Тяжёлый `step` (`timer=()`) теперь видит локаль раннера. В obj7 он видел `C` (С-4 Rev267b, ветвь `*)`).

## К-03. Сырой вывод — своя мера, чистый клон OBJECT

```
B --repo .        rc=0  CELLS 75 FAILURES 0; мой счёт: `^GREEN ` 75, `^RED ` 0, уникальных имён 75
B --repo . --case lane-key-locale-unset-preserved   rc=0  GREEN … "ordinary": … "stdout": "<unset>\nзамер: check:nonce 0\n…"; "family": … "stdout": "<unset>\nзамер: check:nonce-family-selftest 0\n…"
B --repo . --case lane-key-locale-set-preserved     rc=0  GREEN … "stdout": "C.UTF-8\nзамер: check:nonce 0\n…" (ordinary и family)
B --repo . --case lane-timer-still-english          rc=0  GREEN … "rc": 124 … "timeout: sending signal TERM to command 'env'\nlane: LEGKIJ_TIMEOUT check:nonce (1s)\n…"
B --repo . --case lane-success                      rc=0  GREEN
B --repo . --case timeout-kill                      rc=0  GREEN … TERM и KILL to command 'env', LEGKIJ_TIMEOUT check:nonce (1s)
B --repo . --case cert-boundary-event-after-B-narrows rc=0 GREEN … ROADMAP.md — уставной с 8997f94a… (since=B)
B --model         rc=0  CELLS 75 FAILURES 0; мой счёт `grep -c '^GREEN'` = 75
B --catalog       rc=0  CELLS 75 STABS 37 (76 строк = 75 имён + итог)
B --sintaksis     rc=0  SYNTAX
B --stabs (полный, один раз) rc=0  STABS 37 ZHIVYH 0
  STAB certificate-boundary-B-dropped CONTROL True NAMED_RED True HONEST_NEIGHBOR True REDS ('cert-boundary-event-after-B-narrows',) GREENS ('foreign-legal-prefix',)
  STAB lane-locale-c-all-keys CONTROL True NAMED_RED True HONEST_NEIGHBOR True REDS ('lane-key-locale-unset-preserved', 'lane-key-locale-set-preserved') GREENS ('lane-timer-still-english', 'lane-success')
check_context.sh  rc=0
nice -n 10 bash scripts/run_ci_lane.sh check:vynos-znachenij-234-family-selftest   rc=0
  OK marker-restart
  KLETKI 48 KRASNYH 0
  STABY 26 SVJAZI 32 ZHIVYH 0
  замер: check:vynos-znachenij-234-family-selftest 117
bash fixtures/_krasnye_083.sh   rc=0  083-батарея: ok=142 FAIL=0; 083-Г11-стабы: поймано=8 пропущено=0; Г11-fail-fast/fail-family-selftest и fail-real — rc 127, следующий ключ не исполнен
```
Ключ 234 идёт настоящим registry-рецептом, а `run_ci_lane.sh <ключ>` — та же форма, что `ci.yml:295`. Раннер ставит ключу локаль станции (`LC_ALL=C.UTF-8`), и `marker-restart` зелёная. Именно эту клетку CI носителя видел красной под `LC_ALL=C`. Строки `RED …` в выводе 234 — это stab-раздел (`--stabs`, «ZHIVYH 0»), а не клетки. Первый прогон 083 (rc0) я фильтровал `tail -n 8`, и итог `083-батарея` в окно не попал. Видны были только строки стабов Г11: каждая `FAIL Г11-…` — пойманный стаб, `083-Г11-стабы: поймано=8 пропущено=0`. Итоговую строку дал повторный прогон, она приведена выше.

## К-04. Неподгонка и красное — своя мера

**Клетки locale не читают исходник и ответы.** `probe.py:425-446` (`lane_locale`) строит окружение (`LANG=C.UTF-8`, `LC_ALL` снят или `C.UTF-8`), вызывает публичный `scripts/run_ci_lane.sh` с синтетическим legkij-ключом `printf '%s\n' "${LC_ALL-<unset>}"` в обеих ветвях case (`check:nonce`, `check:nonce-family-selftest`) и сравнивает самостоятельную строку stdout с литералом `cases.LOCALES` (`cases.py:82-83`: `<unset>`, `C.UTF-8`). Значение `C` для контроля запрещено (`LOCALE_CONTROL_MUST_DIFFER_FROM_C`), поэтому подмена на C не может совпасть с ожиданием. Файлы субъекта клетка не читает. Обе ветви исполняются, даже если первая уже красная.

**Красное до правки.** В `tmp/mut` (OBJECT) я положил production-раннер d417e2a58 (`git diff --quiet d417e2a58 dadb716e6 -- scripts/run_ci_lane.sh` → rc0, перенос его не менял) и запустил полный `B --repo .`:
```
before diffstat: 7 21 scripts/run_ci_lane.sh
before full rc=1 CELLS 75 FAILURES 2
before RED: lane-key-locale-unset-preserved lane-key-locale-set-preserved
before GREEN count: 73
RED lane-key-locale-unset-preserved {"reasons": ["KEY_LOCALE"], … "runner_lc_all": null, "expected": "<unset>", … "stdout": "C\nзамер: check:nonce 0\n…"
RED lane-key-locale-set-preserved {"reasons": ["KEY_LOCALE"], … "runner_lc_all": "C.UTF-8", "expected": "C.UTF-8", … "stdout": "C\nзамер: check:nonce 0\n…"
GREEN lane-timer-still-english {… "timeout: sending signal TERM to command 'bash'" …}
```
Красных ровно 2, обе — locale-клетки, сосед-таймер зелёный. После правки (К-03) все 75 зелёные.

**Мутации production, по одной, с восстановлением байтов** (`tmp/mutrun.sh`, `git checkout -- <файл>` и проверка `git diff --quiet` между мутациями; после всех мутаций `git status --short | wc -l` = 0):
```
m1 diffstat: 2 2 scripts/run_ci_lane.sh            # снят "${KEY_LOCALE[@]}" в обеих ветвях: C таймера течёт в ключ
m1 lane-key-locale-unset-preserved rc=1 :: RED "reasons": ["KEY_LOCALE"]
m1 lane-key-locale-set-preserved rc=1 :: RED "reasons": ["KEY_LOCALE"]
m1 lane-timer-still-english rc=0 :: GREEN "reasons": []
m1 lane-success rc=0 :: GREEN "reasons": []
m2 diffstat: 1 1 scripts/run_ci_lane.sh            # KEY_LOCALE=(env -u LC_ALL) → KEY_LOCALE=()
m2 lane-key-locale-unset-preserved rc=1 :: RED "reasons": ["KEY_LOCALE"]
m2 lane-key-locale-set-preserved rc=0 :: GREEN "reasons": []
m2 lane-timer-still-english rc=0 :: GREEN "reasons": []
m2 lane-success rc=0 :: GREEN "reasons": []
m3 diffstat: 1 1 scripts/run_ci_lane.sh            # timer=(env LC_ALL=C timeout → timer=(timeout
m3 lane-key-locale-unset-preserved rc=0 :: GREEN "reasons": []
m3 lane-key-locale-set-preserved rc=0 :: GREEN "reasons": []
m3 lane-timer-still-english rc=1 :: RED "reasons": ["TIMER_LANGUAGE"]
m3 lane-success rc=0 :: GREEN "reasons": []
m4 diffstat: 0 1 scripts/check_charter.sh          # О-3: снята строка :1468 [ "$__cert_b" -eq 0 ] && continue
m4 cert-boundary-event-after-B-narrows rc=1 :: RED "reasons": ["WINDOW"]
m4 foreign-legal-prefix rc=0 :: GREEN "reasons": []
m4 foreign-clean rc=0 :: GREEN "reasons": []
m4 d9-per-document rc=0 :: GREEN "reasons": []
```
Моя форма m1 отличается от формы Adv267f: я снимаю `KEY_LOCALE`, оставляя C у таймера, а Adv267f подставлял `env LC_ALL=C`. Каждую мутацию поймала её собственная клетка, честные соседи остались зелёными. m4 — это мутант `cert-no-B-bound` из О-3 вызова 2, который тогда красил 0 клеток. Теперь его ловит новая клетка, О-3 закрыт.

**Стабы по коду (Н-39).** `reference.py:183-185` (LINKS) привязывает `lane-locale-c-all-keys` к REDS `lane-key-locale-unset-preserved` и `lane-key-locale-set-preserved` с причиной KEY_LOCALE, а `lane-timer-still-english` и `lane-success` делает GREENS. `reference.py:251-255` (mutant) возвращает `LC_ALL=C "${prefix[@]}"` в обеих ветвях эталона и снимает `"${key_locale[@]}"` — это ровно ветвь, которую красят две locale-клетки. `certificate-boundary-B-dropped` (LINKS `reference.py:171-172`, mutant `:227-229`) снимает в эталоне проверку `cert_brc -ne 1` — модельный эквивалент production-строки `:1468`. Это подтверждено m4 на настоящем production. Эталон `reference.locale_only_timer` (`:93-107`) — независимый ремонт прежнего раннера. Его применяет `honest()` (`:155`), поэтому HONEST_CONTROL больше сам не распространяет C на ключ.

**Ожидания и порядок коммитов.** Коммит клеток (11ad36403) идёт после коммита реализации (cfcd1275a). Но ожидания `<unset>` и `C.UTF-8` — литералы свойства «ключ с локалью раннера», а не вывод правки. Красное на прежнем production я показал своей мерой выше. Единственная правка канона по выводу реализации — допуск `'env'` в строке таймера — разобрана в К-05 (С-7).

`verify.py` (5c871134b): дверь сдачи architect `production-before` (rc1, BEFORE_RED) заменена на `production-after` (rc0). CI-шаг `check:incr-merge-base-267-family-selftest` (`registry/ci-steps.tsv`) запускает `--repo . / --model / --stabs / --catalog / --sintaksis / --design / check_context.sh` и `verify.py` не исполняет. Историческая дверь `--before-implementation` с BEFORE_RED сохранена (`probe.py:622-624`). Барьер CI не ослаблен.

## К-05. Новый совет С-7 (architect, батарея; не блок)

`probe.py:384-388`: `lane-timer-still-english` требует строку целиком, вместе с именем команды, и принимает только `'bash'` или `'env'`. По SDACHA (§ «Дельта С-4»), `'env'` добавлен после первого прогона против реализации. Свойство клетки — английская ASCII-форма сообщения таймера, имя обёртки к нему не относится. Другая честная обёртка даст ложный RED, ложного GREEN нет. Более простая форма — `^timeout: sending signal TERM to command '[^']+'$`. Она проходит те же строки приёмки: m3 даёт `‘env’` в типографских кавычках и по-прежнему ловится. По testFinding=residual это не FAIL, а пункт в очередь architect.

## К-06. Прежние советы и остатки — не пересуживались

- С-1: fd 3 по-прежнему наследуется (`tmp/forge.sh`, ключ `fds`: `fd 3 -> pipe:[2630060615]`). Дельта развод каналов не меняла.
- С-3, С-5, С-6: файлы `lib_incr.sh` и `check_charter.sh` дельтой не тронуты (`git diff --stat dadb716e6 11ad36403`).
- Совет Adv267f (не-C локаль с переводом coreutils в CI) адресован architect. Батарея ловит m3 по кавычкам, перевода на станции нет (`locale -a` у Adv267f: C, C.utf8, POSIX, en_US.utf8).

## Остаток контракта (192): НЕ ЗАЩИЩАЕТ с ловцом reviewer

ОСТАТОК: К-01 (п.1 «злонамеренный валидный кеш-предок, ловец reviewer») — не укусил. Ветвь кеша-предка дельтой не тронута: `lib_incr.sh` и `check_charter.sh` вне `git diff dadb716e6 11ad36403`.
ОСТАТОК: К-02 (п.2 «компрометация same-uid, Git/PATH/установки…, ловец reviewer») — укусил в пределах остатка. Путь прежний, дельтой не расширен. Проба на OBJECT (`tmp/forge.sh`):
```
=== procforge
+ echo "timeout: sending signal TERM to command 'x'" >/proc/$PPID/fd/2; exit 124
timeout: sending signal TERM to command 'x'
lane: LEGKIJ_TIMEOUT procforge (5s)
замер: procforge 0
lane: отказ ключа procforge (rc=124)
rc=124
```
Новая цепочка `env … timeout … env … bash` оставляет родителем ключа `timeout`: `/proc/$PPID/fd/2` — по-прежнему файл таймера. Путь требует того же uid, модель угроз его исключает.
ОСТАТОК: К-05 (п.5 «неразумно большой допустимый операторский лимит; ловец reviewer») — не укусил. Разбор лимита (`:103-112`) дельтой не тронут, шов в CI не задан.

Строки 3, 4 и 6 НЕ ЗАЩИЩАЕТ адресованы следующему прогону, CI и orchestrator. В `НЕ ЗАЩИЩАЕТ` остатков с ловцом adversary нет (Adv267f).

## Строки норм

СВЕРКА-СТАНДАРТОВ: н/п — в AGENTS.md нет объявления `docs/ARCHITECTURE.md`/`docs/CODING-STANDARDS.md` (как в вызове 2). Внутреннее соглашение раннера соблюдено: И5 — факт истечения только из канала таймера, `run_ci_lane.sh:184,192-193` не менялись. 087 И-9 — строка замера после каждого ключа (`замер: …` в выводе 234 и проб).
СВЕРКА-АРХИТЕКТУРЫ: н/п — контракт «АРХИТЕКТУРА: н/п — станционные проверки истории», `tooling/checks/cli.js` в дереве нет. Размещение: правка в одном файле зоны implementer, новых писателей нет, `KEY_LOCALE` — переменная процесса раннера. Зависимостей и долга не добавлено, bindings/модель не тронуты, уровень diff модели — нет.
ПРОВОДКА (038): guard `fixtures/workshop_project/incr_merge_base_267/red_incr_merge_base_267.sh` — барьер именно этого предмета, подключён CI-шагом `check:incr-merge-base-267-family-selftest`. Новые клетки входят в его `--repo .` и `--stabs`.
FAST-TRACK R-1012/R-1018: н/п (рисковый класс). Мобильный экран: н/п. 996: sourceCanon не объявлен.

Паразитная сложность (050), новые и раздутые артефакты дельты:
- `KEY_LOCALE` (`run_ci_lane.sh:73-77,167,170`). (1) Свойство: таймер читается по-английски (И5), а ключ сохраняет прежние обязательства 083/087, которые нарушила локаль C (клетка 234). (2) Состояние явное, вычисляется один раз из `LC_ALL` раннера и видно в строке запуска. (3) Меняется один файл, число не выросло. (4) Нового интерфейса нет: ни флагов, ни новых env (читается только `LC_ALL`). (5) Потребители — клетки `lane-key-locale-*` и стаб `lane-locale-c-all-keys`. Проще нельзя: `timeout` передаёт своё окружение ребёнку, поэтому без восстановления локаль C течёт в ключ (m1). ESSENTIAL.
- Семья фикстур locale и O-3, одним артефактом: `cases.LOCALES`, `probe.lane_locale`, три новых параметра `probe.lane()`, `reference.locale_only_timer`, `probe.build_after_b`, LINKS ×2. (1) Свойства: С-4 (локаль ключа) и Frontier «ОБЯЗАТЕЛЬНО B..H». (2) Состояние — миры во временном каталоге батареи, явные. (3) Меняется один каталог. (4) У `lane()` интерфейс вырос на 3 необязательных параметра и ветвь по имени клетки (`:359`, `:384`) под 2 новые клетки. Это мелко, но локально. (5) Потребитель — CI-шаг 267. Грамматику production клетки не повторяют. ESSENTIAL. Совет по форме канона таймера — С-7.

## Модельный след

`bash scripts/models_actual.sh --session Rev267c --tsv --bind` → rc0:
```text
reviewer	anthropic/claude-opus-5-5	allowed	Rev267c	11ad3640309ddd988fb2d7cf9ec713c088d1eadd
reviewer	anthropic/claude-opus-5-5	allowed	Rev267c	11ad3640309ddd988fb2d7cf9ec713c088d1eadd
```

## NOT_RUN

- `RED_113_FULL=1` (полный 113) — запрещено заданием.
- Живой GitHub merge и живой CI на PR #1864 не проверял: в копии нет доступа к origin (fetch rc1).
- `zamok_predmeta.sh --sudit` — запрещено заданием.
- `check_sdacha.sh --run`, `--design`, `--before-implementation` — дверь автора и CI-режим вне дельты production, не запускал.
- Прочие ~170 CI-шагов под локалью раннера по отдельности не прогонял. Исполнен ключ 234, на котором CI поймал регресс.

## Вывод

accept: на достижимом состоянии OBJECT нет доказанного нарушения frozen 267/1 в дельте.
- **С-4 закрыт.** `LC_ALL=C` получает только таймер. Ключ и step сохраняют локаль раннера (заданную или снятую). Ключ 234 через раннер даёт rc0 и `OK marker-restart`. Прежний раннер красит ровно 2 locale-клетки. Три мутации production пойманы своими клетками, соседи зелёные.
- **О-3 закрыт.** Снятие production-строки `check_charter.sh:1468` красит `cert-boundary-event-after-B-narrows` (WINDOW), соседи зелёные.

Батарея 75/0, model 75/0, стабов 37 и ЖИВЫХ 0, catalog, sintaksis и 083 — rc0. Открытый совет С-7 (`.review/2026-12-23-267.md`, status: ready) раздаёт оркестратор по норме 050.
