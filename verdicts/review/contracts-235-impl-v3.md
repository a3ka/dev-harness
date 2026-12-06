accept
OBJECT=c063af995d0ac9e9c9fa420e0c5eb8ff58aefe5c
СУД: repo=dev-harness; предмет=235; фаза=реализация; роль=reviewer; вызов=3; сессия=Rev235c; модель-план=config/agent_models.json; SHA=c063af995d0ac9e9c9fa420e0c5eb8ff58aefe5c

Scoped-исправительный вызов reviewer по реализации 235 ZAKRYT-SPAWN на новом OBJECT c063af995 (после Rev235b FAIL Б-1 на 863e606dd, `verdicts/review/contracts-235-impl-v2.md` на origin/wip/235/reviewer-b). Объём: дельта 863e606dd → c063af995 и закрытие Б-1; прочие пункты прежнего суда — по выводам Rev235a/Rev235b, они не опровергнуты. Б-1 закрыт: собственный мир (подмена `readlink` в PATH, отличный от паузы батареи) даёт на 863e606dd rc 0 / пусто, на OBJECT — полный PREDMET_ZAKRYT в четырёх раскладках; на 19 прочих состояниях листа поведение совпадает побайтно. Блоков нет. Один ОСТАТОК (О-1, к тесту, ловец architect): census `context.py` на текущем наборе тегов origin даёт rc 1 `frozen context drift` из-за frozen/contracts/175/3 — вне дельты, production не затрагивает, но последний шаг CI `check:zakryt-spawn-235-family-selftest` на этом наборе тегов покраснеет; data-only регенерация census (по образцу 863e606dd) — условие зелёного CI перед слиянием.

СВЕРКА-СТАНДАРТОВ: н/п — AGENTS.md dev-harness не объявляет документа архитектуры/стандарта кода (docs/ARCHITECTURE.md, docs/CODING-STANDARDS.md в дереве нет); дельта — одна строка shell и семейство фикстур.
СВЕРКА-АРХИТЕКТУРЫ: н/п — контракт 235 «АРХИТЕКТУРА: н/п» (строка 6); продуктовая модель 188 и sourceCanon не объявлены; размещение — прежний единственный читатель `scripts/lib_closed_subject.sh`, новых зависимостей, писателей, операций и bindings нет; долг не расширен (правка убирает второй запрос к ФС, ничего не добавляет).
ПРОВОДКА: guard=fixtures/workshop_project/zakryt_spawn_235/red_zakryt_spawn_235.sh — шаг CI `check:zakryt-spawn-235-family-selftest` (registry/ci-steps.tsv:356) прежний, дельта CI не трогает; новая клетка — барьер именно этого предмета (окно :240→:245 `predmet_zakryt`); ПРОВОДКА-ЭНФОРСМЕНТ (строка 410) — принято, как у Rev235a/b.
ОСТАТОК-КОНТРАКТА: строк `НЕ ЗАЩИЩАЕТ` с ловцом reviewer в контракте нет (строки 75–78: ловцы — изоляция/origin/CI/операторский install, owner-процедура и live-суд adversary, прежние семьи); проверять первым нечего.

## Объект, среда, копия

- pwd копии: /tmp/dev-harness-verify/dev-harness-worktrees/c907157c/Rev235c (`git clone` основного чекаута с собственным .git; origin переназначен на ssh://git@github.com/a3ka/dev-harness.git). `git fetch origin wip/235/implementer-x wip/235/adversary-j wip/235/reviewer-a wip/235/reviewer-b` rc 0; `git rev-parse origin/wip/235/implementer-x` = c063af995d0ac9e9c9fa420e0c5eb8ff58aefe5c = OBJECT.
- Ветка: `git switch -C wip/235/reviewer-c c063af995…`; `TMPDIR=<копия>/tmp/j bash scripts/pre_judge.sh setup --repo <копия> --object c063af995… --subject 235 --role reviewer` → RC=1 `ОТКАЗ: JUDGE_BRANCH_MISMATCH: ветка wip/235/reviewer-c ≠ wip/235/reviewer`. По заданию setup/verdict/коммит выполнены на временной `wip/235/reviewer` (тот же HEAD = OBJECT): setup → RC=0, `JUDGE_SCRATCH=<копия>/tmp/j`, `JUDGE_BRANCH=wip/235/reviewer`; после коммита `wip/235/reviewer-c` переставлена на коммит вердикта. ОТМЕЧЕНО.
- Все батареи — последовательно, по одному, async с явным `echo RC=`; TMPDIR=<копия>/tmp/j. Живой `zamok_predmeta.sh --sudit` и живые done 179/218/087 не запускались. Скретч-пробы (`tmp/j/rev235c_world.py`, `tmp/j/shim_body.sh`, `tmp/j/mutate.py`) вне коммита.

## 1. Область правки (дельта 863e606dd..c063af995)

`git log --format='%h %an/%cn %s' 863e606dd..c063af995` (автор = коммиттер, e-mail `<роль>@dev-harness.local` у каждого):
```
c063af995 implementer/implementer 235: выбор ветви закрытия по снимку — окно гонки после сверки носителя (reviewer Б-1)
0f8ac9b64 architect/architect 235: уточнить поток вывода ceilings в свидетельстве Б-1
b2b0eb51b architect/architect 235: красная клетка окна после сверки носителя (reviewer Б-1)
```
`git show --stat` по каждому: c063af995 — только `scripts/lib_closed_subject.sh` (5+/1−); b2b0eb51b и 0f8ac9b64 — только `fixtures/workshop_project/zakryt_spawn_235/` (SDACHA.md, SDACHA_v2_B/reviewer_b1_z4/*, build.py, probe.py, source.json). Зоны живьём из `contracts/235-zakryt-spawn.md:82–83` (architect: контракт + fixtures/workshop_project/zakryt_spawn_235/; implementer: … scripts/lib_closed_subject.sh …) — каждый коммит в зоне автора. `git diff --stat 863e606dd c063af995 -- contracts/ verdicts/ registry/ .github/` — пусто; блоб контракта на OBJECT = на 863e606dd = a5fa3d52558138f0e85992c5ce3d3b4512781fd7 (= frozen-hold 235/2 по Rev235b). Норма не тронута. Атомарность: правка теста и правка production — отдельные коммиты разных авторов со ссылкой на Б-1.

Production-дельта (`diff -r` архивов `git archive 863e606dd scripts` и `git archive c063af995 scripts` — единственное отличие во всём scripts/):
```
241c241,245
<     if [ -e "$put" ] || [ -L "$put" ]; then
---
>     # [235-race-window] Ветвь выбирается по СНИМКУ, а не новым запросом к ФС: …
>     if [ "$LISTA_PRESENT" = 1 ]; then
```

## 2. Б-1 закрыт — собственный мир (своя мера, не пауза батареи)

Способ: подмена `readlink` в PATH (`tmp/j/shim_body.sh`, байт-прозрачная: не-носитель → `exec` настоящего readlink; для носителя вывод настоящего readlink буферизуется, затем на вызове RACE_AT=2 носитель изменяется, затем вывод отдаётся). Вызов 1 по пути носителя — `list_sheet` (:143), вызов 2 — ПОСЛЕДНИЙ член полной сверки носителя :240 (`-f`/`-r` уже истинны, вывод readlink вычислен ДО изменения) — изменение строго ПОСЛЕ полной сверки и ДО выбора ветви. Счётчик вызовов в каждом мире = 2 (`carrier_readlink_calls=2`). Дверь — `scripts/check_closed_subject.sh` деревьев `git archive` без правок; без профиля (станционная раскладка), кроме custom (профиль с workflowPaths.registry=workflow/reg).

`TMPDIR=<копия>/tmp/j python3 -B tmp/j/rev235c_world.py <копия>/tmp/j` → RC=0 (полный stdout — tmp/j/runs/world.stdout; base = 863e606dd, obj = OBJECT):
```
race-link-delete-after-carrier-check   | base: rc=0 out='' err='' | obj: rc=1 out='' err='ОТКАЗ: PREDMET_ZAKRYT: 118: closed-by-owner' | DIFF
race-file-delete-after-carrier-check   | base: rc=0 out='' err='' | obj: rc=1 out='' err='ОТКАЗ: PREDMET_ZAKRYT: 118: closed-by-owner' | DIFF
race-fallback-link-delete-after-check  | base: rc=0 out='' err='' | obj: rc=1 out='' err='ОТКАЗ: PREDMET_ZAKRYT: 118: closed-by-owner' | DIFF
race-custom-link-delete-after-check    | base: rc=0 out='' err='' | obj: rc=1 out='' err='ОТКАЗ: PREDMET_ZAKRYT: 118: closed-by-owner' | DIFF
race-link-todir-after-check            | base: rc=1 PREDMET_ZAKRYT | obj: rc=1 PREDMET_ZAKRYT | SAME
race-link-retarget-after-check         | base: rc=1 PREDMET_ZAKRYT | obj: rc=1 PREDMET_ZAKRYT | SAME
race-link-control-none                 | base: rc=1 PREDMET_ZAKRYT | obj: rc=1 PREDMET_ZAKRYT | SAME
race-link-norow-delete-after-check     | base: rc=0 '' ''          | obj: rc=0 '' ''          | SAME
station-file-row / station-link-row / custom-file-row / no-sheet-fallback-row            | обе: rc=1 PREDMET_ZAKRYT | SAME
station-file-norow / station-link-norow / custom-file-norow / no-sheet-no-fallback       | обе: rc=0 '' ''          | SAME
no-sheet-env-LISTA_PRESENT=1 (внешняя переменная)                                         | обе: rc=0 '' ''          | SAME
standard-norow-fallback-row(priority) (корневой лист без строки приоритетен)              | обе: rc=0 '' ''          | SAME
carrier-directory / carrier-dangling / carrier-escape / carrier-parent-link / carrier-unreadable | обе: rc=1 REESTR_ZAKRYTIJ_NEDOSTUPEN | SAME
```
Вывод: (а) ДО правки (863e606dd) удаление носителя после сверки — rc 0 пусто, т.е. Б-1 воспроизведён своей мерой, в том числе для ОБЫЧНОГО файла-листа, запасного пути и пользовательского workflowPaths.registry (у Rev235b последние были [INFERENCE]); (б) на OBJECT — вердикт снимка (rc 1 PREDMET_ZAKRYT с исходной причиной) во всех четырёх; (в) 19 прочих состояний — побайтно одинаковы (лист есть/нет, файл/ссылка/каталог/висячая/побег/родитель-ссылка/нечитаемый, запасной путь, приоритет корневого листа, LISTA_PRESENT=0); (г) внешняя `LISTA_PRESENT=1` в окружении не влияет — `list_sheet` обнуляет признак первой строкой (lib:137). Нового fail-open нет.

Чтение кода (ветвь LISTA_PRESENT=0, окно которой PATH-подменой не достижимо — в `list_sheet` после ветви «листа нет» внешних команд нет): прежний код при ПОЯВЛЕНИИ носителя в окне :list_sheet→:241 входил в ветвь и возвращал rc=1 снимка («не закрыт») либо 2 при порченых родителях; новый идёт по ветви «листа нет» (запасной путь при стандартном пути, иначе return 1). Оба — «не закрыт» по снимку удостоверенного отсутствия, т.е. принятый остаток Arb235a (носитель отсутствовал в момент чтения), не новое разрешение; при стандартном пути новый код дополнительно читает запасной лист — строже. [INFERENCE: по чтению кода lib:137–160, 225–268; не измерено].

## 3. Неподгонка (`git diff 863e606dd c063af995 -- fixtures/workshop_project/zakryt_spawn_235/`)

- probe.py: добавлены 2 клетки `race-link-admitted-{delete,closed-control}` (layout link, state по умолчанию closed); в `admission_race` новая ветвь только для `admitted`: якорь паузы `build.CARRIER_CHECK` (полная строка :240, кратность судит `build.replace`) вместо якоря после list_sheet; для `admitted-delete` допустимы ровно два ответа — полный PREDMET_ZAKRYT либо полный REESTR_ZAKRYTIJ_NEDOSTUPEN (оба rc 1 fail-closed, Arb235a). Для всех прежних клеток `admitted=False` ⇒ `expected`, якорь и `wants=(want,)` — прежние (сравнение `not in (want,)` ≡ прежнему `!= want`). Добавлен стаб `carrier-filesystem-query-restored → race-link-admitted-delete`. Ожиданий не смягчено, `|| true`/пропусков нет.
- build.py: +2 строки — reference-модель получает ту же замену условия (модель = production). source.json: base/status, каталог 374/74/74 → 376/75/75, блок `carrierAdmissionWindow`. Census context.json/intersections.txt дельтой не менялся.
- Один читатель: вызовы `predmet_zakryt` — только через `scripts/lib_closed_subject.sh`; второго источника закрытия дельта не вводит (production-дельта — одна строка внутри `predmet_zakryt`).
- Красное предъявлено: архитектор — `W --repo . --cell race-link-admitted-delete` на 863e606dd rc 1 (SDACHA.md, before-cell.stdout); я — своя мутация М6 ниже краснеет этой клеткой адресно, и мой мир даёт на 863e606dd rc 0.

## 4. Сырой вывод (свой; W = bash fixtures/workshop_project/zakryt_spawn_235/red_zakryt_spawn_235.sh; TMPDIR=<копия>/tmp/j)

- `W --repo .` → RC=0 SEC=593, `CELLS=376 KRASNYE=0`; `ADMISSION race-link-admitted-delete rc=1 stdout='' stderr='ОТКАЗ: PREDMET_ZAKRYT: 118: ЗАКРЫТ-НЕНУЖЕН: …'`, `CELL race-link-admitted-delete rc=0`; closed-control — то же. Своим подсчётом (`cut -d' ' -f1 | sort | uniq -c` по tmp/j/runs/repo.stdout): 376 CELL, 10 ADMISSION; `^CELL .* rc=0$` — 376; `KRASNO` — 0.
- `W --model` → RC=0 SEC=505, `CELLS=376 KRASNYE=0`; своим подсчётом 376 строк `CELL … rc=0`, 0 KRASNO.
- `W --catalog` → RC_CATALOG=0, `CELLS=376 MUTANTS=75 LINKS=75`; своим подсчётом 376 CELL, 75 LINK; строка 451 `LINK carrier-filesystem-query-restored race-link-admitted-delete`.
- `bash scripts/check_ceilings.sh .` → RC_CEIL=0, «потолки в порядке» (13 персон, 1 файл правил, 222 черновика).
- `python3 -B fixtures/workshop_project/zakryt_spawn_235/context.py` → RC_CONTEXT=1, `AssertionError: frozen context drift` (context.py:85). Своя диагностика (`context.census()` против сохранённого context.json): LIVE_ONLY `frozen/contracts/175/3 contracts/175-tablo-bez-demo.md c298accf…`, SAVED_ONLY `frozen/contracts/175/2 … f5adbbe4…`; записей 138 = 138, intersections.txt совпадает (362 = 362, `ROWS_EQUAL True`). Тег 175/3 есть на origin (`git ls-remote --tags origin 'frozen/contracts/175/*'` → 9e38f426…, ^{} 0698aa18…; tagger date 2026-12-05 16:05:25 UTC). Дельта census не трогала → ОСТАТОК О-1 (ниже).
- `W --stabs` (последним, один) → RC=0 SEC=626, начальный честный контроль `CELLS=376 KRASNYE=0`, итог `MUTANTS=75 LINKS=75 ZHIVYH=0`. Своим подсчётом по tmp/j/runs/stabs.stdout: 376 CELL, 75 LINK, 18 ADMISSION; 75 строк `LINK … rc=1`, 0 `STAB_ZHIV`. Адресный стаб: строка 468 — честный повтор `ADMISSION race-link-admitted-delete rc=1 … PREDMET_ZAKRYT …`, 469 — мутант `ADMISSION race-link-admitted-delete rc=0 stdout='' stderr=''`, 470 — `LINK carrier-filesystem-query-restored race-link-admitted-delete rc=1`.

## 5. Мутация (собственная, одноразовый клон tmp/j/mut6 с собственным .git)

М6 (не совпадает с М1–М5 Rev235a/b и с 75 LINK; стаб `carrier-filesystem-query-restored` восстанавливает `-e || -L`, М6 — конъюнкция снимка с `-e`): `scripts/lib_closed_subject.sh:245` `if [ "$LISTA_PRESENT" = 1 ]; then` → `if [ "$LISTA_PRESENT" = 1 ] && [ -e "$put" ]; then`; `bash -n` RC=0.
- Мой мир (`rev235c_world.py … obj=… mut6=…`): 4 race-delete мира — obj rc=1 PREDMET_ZAKRYT, mut6 `rc=0 out='' err=''` (DIFF); остальные 19 SAME.
- Батарея `W --repo tmp/j/mut6 --cell …`:
  - race-link-admitted-delete → RC=1, `ADMISSION … rc=0 stdout='' stderr=''`, `CELL race-link-admitted-delete KRASNO want one of=((1, '', 'ОТКАЗ: PREDMET_ZAKRYT: 118: …`, `CELLS=1 KRASNYE=1`;
  - честные соседи на мутанте зелёны: race-link-admitted-closed-control RC=0, race-link-delete RC=0, race-link-closed-control RC=0, race-link-open-control RC=0;
  - чистое дерево: `W --repo . --cell race-link-admitted-delete` RC=0.
  ПОЙМАНА адресно.

## 6. Паразитная сложность (контракт 050)

- Production `lib_closed_subject.sh:245` (замена условия + 4 строки комментария): (1) свойство закрытия Arb235a Решение 1 / И1–И2 — «после снятого снимка ответ — вердикт снимка либо 2»; (2) нового состояния нет — потребляется уже существующий явный признак LISTA_PRESENT из единственного чтения; (3) число совместно меняемых файлов не выросло (модель build.py несёт ту же замену — прежняя связка production/reference); (4) интерфейс двери и коды прежние, работы меньше (один запрос к ФС удалён) — модуль не мельчает; (5) потребитель — клетка race-link-admitted-delete и CI-шаг 356; грамматику не дублирует. ESSENTIAL.
- Семья клеток `race-link-admitted-*` + ветвь `admitted` в `admission_race` + стаб: (1) то же свойство, адресованное в окне :240→:245; (2) состояние — маркер observed/resume в tmp, явный в выводе ADMISSION; (3) +0 файлов к связке (probe.py/build.py/source.json уже менялись вместе); (4) интерфейс батареи прежний (те же режимы/--cell), +1 якорь — `build.CARRIER_CHECK`, уже существующая константа; (5) потребители — `W --repo/--model/--stabs/--catalog` в CI-шаге 356; второй синхронизатор не заведён (переиспользован `admission_race`). ESSENTIAL: прежний якорь (после list_sheet) окно не адресовал — доказано зелёным прежней батареи на дефектном 863e606dd у Rev235b.
- SDACHA_v2_B/reviewer_b1_z4/* — сырые выводы свидетельства по строке СДАЧА контракта (строка 9), тот же приём, что прежние разделы SDACHA_v2_B; совет не заводится.

## 7. Остатки и советы (не блок)

- ОСТАТОК О-1 (к тесту/свидетельству, judges.policy.testFinding=residual, ловец architect; очередь — оркестратор): census `fixtures/workshop_project/zakryt_spawn_235/context.json` устарел относительно опубликованного frozen/contracts/175/3 — `context.py` RC=1 `frozen context drift`. Дельта census не трогала; production не затрагивает; Architect235z4 в SDACHA.md:211 отчитался rc 0 (138/362) — в его копии, вероятно, не было тега 175/3 [INFERENCE: тег мог быть опубликован позже его прогона]. Последний член CI-шага `check:zakryt-spawn-235-family-selftest` (registry/ci-steps.tsv:356) — `python3 -B …/context.py`, поэтому при наличии тега 175/3 в CI шаг покраснеет. Условие слияния: data-only `context.py --write` architect'ом (ожидаемая разница — запись 175/2 → 175/3 в context.json; intersections.txt не меняется). Такая правка не меняет поведения, критерия и границы риска (доказательство — diff ограничен context.json); применимость этого accept к такому кандидату решает оркестратор по §«Последний судья».
- ОСТАТОК теста (Rev235a М4, не опровергаю): task-hook пропускает неконформный `SUBJECT=0118`; ловец architect.
- ОСТАТОК теста (Rev235b): снятие `[ ! -r "$put" ]` в :240 проходит адресные race-клетки; ловец architect.
- ОСТАТОК контракта (Arb235a, принят): носитель отсутствует в момент `[ -e "$f" ]` list_sheet — удостоверенное отсутствие; ловцы — owner-процедура закрытия и live-суд.
- СОВЕТ (среда, повтор Rev235b): `pre_judge.sh setup/verdict` принимают только `wip/NNN/reviewer`, задание выдаёт `wip/235/reviewer-c`; ловец — оркестратор.

## Модель/трасса

`bash scripts/models_actual.sh --tsv --bind --session Rev235c | tee <копия>/tmp/j/trace.tsv` → RC_TRACE=0:
```
reviewer	anthropic/claude-opus-5-5	allowed	Rev235c	c063af995d0ac9e9c9fa420e0c5eb8ff58aefe5c
reviewer	anthropic/claude-opus-5-5	allowed	Rev235c	c063af995d0ac9e9c9fa420e0c5eb8ff58aefe5c
```
`bash scripts/check_sud_model.sh --verdict reviewer --trace <копия>/tmp/j/trace.tsv --object c063af995d0ac9e9c9fa420e0c5eb8ff58aefe5c --session Rev235c --assigned-model anthropic/claude-opus-5-5` → RC_DOOR=0, «СУДЬЯ СВОЕЙ МОДЕЛИ: вердикт reviewer материализуется». denied-строк нет.

## Карта классов

К-01: ссылка — setup rc 0 (на wip/235/reviewer), catalog rc 0 (376/75/75); census context.py rc 1 из-за frozen/contracts/175/3 вне дельты — ОСТАТОК О-1, §7.
К-02: чисто — Б-1 закрыт: удаление носителя после полной сверки даёт PREDMET_ZAKRYT в четырёх раскладках (до правки rc 0 пусто); прочие 19 состояний без изменений.
К-03: чисто — контракт дельтой не тронут, блоб a5fa3d52… = на 863e606dd; verdicts/registry/.github не тронуты.
К-04: чисто — b2b0eb51b/0f8ac9b64 только fixtures/workshop_project/zakryt_spawn_235/ (architect), c063af995 только scripts/lib_closed_subject.sh (implementer); зоны из контракта строки 82–83.
К-05: чисто — счёт пересчитан своей мерой: 376 CELL / 0 KRASNO (repo, model), 376 CELL / 75 LINK (catalog), census 138 записей / 362 пересечения.
К-06: ссылка — W --sintaksis мной не гонялся; дельта — одна строка shell, свидетельство sintaksis Rev235a; правка клона М6 проверена bash -n.
К-07: чисто — W --repo . RC=0 376/0; W --model RC=0 376/0.
К-08: чисто — окно :240→:245 закрыто: выбор ветви по снимку LISTA_PRESENT, без второго запроса к ФС; клетка race-link-admitted-delete и свой мир подтверждают.
К-09: чисто — честные соседи зелены: closed-control, open-control, norow-delete (rc 0 пусто), todir/retarget после сверки (PREDMET_ZAKRYT).
К-10: чисто — rc/stdout/stderr полные: rc 1, stdout пуст, stderr ровно «ОТКАЗ: PREDMET_ZAKRYT: 118: <причина>»; rc 0 — оба потока пусты.
К-11: чисто — мутация и миры только в одноразовых каталогах tmp/j (клон mut6 с собственным .git); основной чекаут и живое состояние не тронуты.
К-12: ссылка — синтаксис по Rev235a и CI-шагу 356; bash -n клона М6 rc 0.
К-13: н/п — секретов дельта не касается.
К-14: чисто — ложного запрета нет: открытые/отсутствующие листы rc 0 пусто на обоих деревьях; внешняя LISTA_PRESENT=1 не создаёт запрета.
К-15: чисто — своя мутация М6 поймана адресно race-link-admitted-delete, соседи зелёны; стаб carrier-filesystem-query-restored пойман (LINK rc=1); W --stabs RC=0 75/75/ZHIVYH=0.
К-16: чисто — границы НЕ ЗАЩИЩАЕТ (строки 75–78) соблюдены; окно Б-1 — изменение после чтения до решения, под №2 не подпадает и теперь закрыто.
К-17: н/п — продуктовая архитектура 188 и sourceCanon не объявлены (контракт строка 6).
