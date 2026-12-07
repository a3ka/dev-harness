accept
OBJECT=f529ce924d94b76d30cf2f678ccaaf18facd9db7
СУД: репо=dev-harness; предмет=140; фаза=реализация v8; роль=reviewer; вызов=1/2; модель-план=anthropic/claude-opus-5-5; сессия=Rev140; SHA=f529ce924d94b76d30cf2f678ccaaf18facd9db7; предыдущий=wip/140/adversary-b (accept на OBJECT); исключение=нет

КЛАСС=КОДОВЫЙ (КЛАСС РИСКА: рисковый; frozen/contracts/140/8 → c1235af79345d0536b8b029e2554914d433dbdf1).
Копия суда: `/tmp/dev-harness-verify/dev-harness-worktrees/c907157c/Rev140`, ветка `wip/140/reviewer`; до суда `git rev-parse HEAD` = OBJECT, `origin/wip/140/architect-n` = OBJECT. Предыдущий судья: adversary `Adversary140`, ветка `origin/wip/140/adversary-b` (в задании названа `wip/140/adversary`), коммит `08d8eb8be`, `verdicts/adversary/contracts-140-impl-v8.md`, accept на OBJECT.

Итог: **БЛОКОВ нет. СОВЕТОВ 3 (С-1…С-3). ОСТАТКОВ 2 (Р-1 к architect, Р-2 к оркестратору/среде).** Находки идут ниже в формате reslop, отдельный файл `.review/` не заводится: по заданию в коммит идёт один вердикт.

## 1. Приёмка v8 на OBJECT: каждую команду прогнал я сам в копии

W = `bash fixtures/workshop_project/odin_agent_140/red_odin_agent_140.sh`.

| Команда | rc | Сырой итог |
|---|---|---|
| W --model | 0 | `MODEL_KLETKI 244 KRASNYH 0` |
| W --sintaksis | 0 | `SINTAKSIS FILES 117` |
| W | 0 | `KLETKI 245 KRASNYH 0`; `CLOSURE_CONTROL CELLS=3 COPIES=2 KRASNYH=0`; `CLOSURE_SVJAZI 6 ZHIVYH 0` |
| W --stabs | 0 | `MODEL_KLETKI 244 KRASNYH 0`; `SVJAZI 212`; `MODEL_ZHIVYH 0`; `SUBJEKT_TOZHDESTVO 148 POJMANO 0`; `SUBJEKT_SVJAZI 212` (304 с) |
| W --closure-stabs | 0 | `CLOSURE_CONTROL CELLS=3 COPIES=2 KRASNYH=0`; 6 строк `CLOSURE_STAB … KRASEN`; `CLOSURE_SVJAZI 6 ZHIVYH 0` |
| п.8 `env -i PATH=/usr/bin:/bin HOME=<копия>/tmp/j TMPDIR=<копия>/tmp/j W --model` | 0 | `MODEL_KLETKI 244 KRASNYH 0` |
| `python3 fixtures/workshop_project/odin_agent_140/object_140.py --prepare` | 0 | `PREPARE published ok` / `PREPARE leak ok` / `PREPARE unpublished ok` |
| S = `bash fixtures/workshop_project/odin_agent_140/stancija_odin_agent_140.sh` | 0 | `PROB VSEGO 45 KRASNYH 0` |
| F `--preflight --repo . --evidence <копия>/tmp/ev/xpreflight` | 0 | — |
| F `--model --repo . --evidence <копия>/tmp/ev/xmodel` | 0 | `F0_RESULTS CHECKS=33 BAD=0` |
| F `--stabs --repo . --evidence <копия>/tmp/ev/xstabs` | 0 | `F0_RESULTS CHECKS=58 BAD=0` |
| F `--repo . --evidence <копия>/tmp/ev/repo` | 0 | `F0_RESULTS CHECKS=33 BAD=0` |
| `bash fixtures/parsing_hygiene_battery/run_battery.sh zamok_predmeta` | 0 | `итог 4/4 классов закрыто` |
| `bash scripts/check_provodka.sh . contracts/140-odin-agent-na-predmet.md` | 0 | — |
| `bash scripts/check_provodka.sh --grammar . contracts/140-odin-agent-na-predmet.md` | 0 | — |
| `bash scripts/check_ceilings.sh .` | 0 | `потолки в порядке` |
| `bash scripts/check_sdacha.sh . contracts/140-odin-agent-na-predmet.md --run` | **1** | `ОТКАЗ: строка 243: таймаут 300 с команды: bash fixtures/workshop_project/odin_agent_140/red_odin_agent_140.sh --stabs` (С-1) |
| то же со швом 193: `SDACHA_TIMEOUT_SEK=900 SDACHA_BUDZHET_SEK=3000` | 0 | `СДАЧА: лист зелёный (двери=20 карта=17/17 дельта=6)` (581 с): кроме бюджета времени лист зелёный |
| `bash -n scripts/pre_judge.sh` | 0 | — |
| `bash scripts/run_ci_lane.sh check:pre_judge-172-family-selftest` | 0 | 5 STAB caught; `замер: … 5` |

Счёт проверил своей мерой: python-разбор полного вывода W --stabs плюс `source.json`. Совпало всё: 212 уникальных строк `STAB … KRASEN`, 212 уникальных `SUBJEKT STAB … KRASEN`, множество пар (стаб, вход) из вывода равно `source.json:.subjekt_stab_vhod` (212 пар). Различных живых входов 148, это и есть `TOZHDESTVO 148`. Строк `ZHIV:` или `KRASNO` в выводе нет. Слой субъекта: `SUBJEKT CASE … ok` = 244. Таблицы `stab_vhod` и `subjekt_stab_vhod` несут по 116 стабов. В `source.json` добавлен один ключ `subjekt_stab_vhod`, прежние ключи байт-в-байт равны `8d040eb75`. Все 121 пин `nositeli` сходятся с sha256 файлов. SHA256 модели = `c85d40bdacde424718b7a9b676ed115e8dfb04c05e1fce6668c7ed1a729b9860`, это совпадает с листом сдачи. `git diff 8d040eb75 OBJECT -- …/model …/stabs …/materialy …/process_ekrany_140.py` пуст.

## 2. Область правки и авторство

- `git diff --name-only 023eff3da OBJECT` даёт 9 файлов. Восемь лежат в `fixtures/workshop_project/odin_agent_140/` (closure_235.py, matrix_nedostupnosti_140.py, object_140.py, osi.md, probe.py, reestr_140.py, sdacha_140_r0191.md, source.json): это ЗОНА architect, `process_ekrany_140.py` среди них нет. Девятый, `scripts/pre_judge.sh`, входит в ЗОНУ implementer frozen 140/8. Выхода за зоны нет.
- Коммиты `023eff3da..OBJECT`: `8d040eb75` implementer/implementer (author=committer), `18fd4b1fc` architect/architect, `f529ce924` architect/architect. Каждый коммит атомарен и ссылается на «140:».
- Контракт: `git diff frozen/contracts/140/8 OBJECT -- contracts/140-odin-agent-na-predmet.md` пуст, `git diff 023eff3da OBJECT -- contracts/` пуст. Оговорка: полный `git diff frozen/contracts/140/8 OBJECT -- contracts/` НЕ пуст (26 чужих контрактов, +4809/−157). Это движение main после freeze, к 140 оно не относится и в эту пачку не входит.
- Production за пределами одной строки `pre_judge.sh:477` не менялся: `git diff --stat 023eff3da OBJECT` других путей вне fixtures не показывает.
- Нормативные документы (roles/, AGENTS.md, contracts/) не тронуты.

## 3. Атака на ослабление: дифф `8d040eb75..OBJECT` в семье 140

### 3.1 Причинность выбранных живых мутаций (мой одноразовый `tmp/j/stab_probe.py`, тот же монтаж, что `sloj_subjekta`)

Для каждой пары собраны: тождественная копия на том же входе, `bash -n` мутанта, число изменённых строк и проблемы клетки на мутанте.

| Стаб → вход | Что меняет мутант | Тождеств. | `bash -n` | Мутант (клетка) |
|---|---|---|---|---|
| s15-bez-pauzy → w10-pauza | `na_pauze` заменена на `return 1` (6 строк двери) | `[]` | 0 | rc 0≠1, нет PAUZA_VLADELTSA, учёт не пуст |
| s18-gruppa-vsegda-harness → w19-gruppa-iz-pina | `gruppa_iz_pina` → `printf harness` (10 строк) | `[]` | 0 | нет START с `group: mob` |
| s99-pauza-r → n08-pause-directory | общий `list_sheet` без `[ -r ]` (lib_closed_subject.sh) | `[]` | 0 | нет строки PROFIL_NEDOSTUPEN; в stderr `read error: Is a directory` |
| s106-pauza-m2-dangling-kak-pauza → n06 | `list_sheet`: `[ -e "$l" ] \|\| return 0` (1 строка) | `[]` | 0 | rc 0≠1, нет PROFIL_NEDOSTUPEN, 2 строки учёта |
| s100-pauza-L → n01-registry-dangling | `list_sheet` без проверки `-L` родителя | `[]` | 0 | closure-оракул: rc 0, пустой stderr, START, состояние изменено |
| s110 → **n08** (живая связь) | `otp PROFIL_NEDOSTUPEN` → `continue` | `[]` | 0 | rc 0≠1, нет PROFIL_NEDOSTUPEN, START |
| s110 → n21 (историческая связь, на живой двери) | то же | `[]` | 0 | **`[]` = мутант жив**: closure раньше отдаёт `REESTR_ZAKRYTIJ_NEDOSTUPEN: 140` |
| s101 → **n07** (живая) | чтение паузы через `-r`+grep, недоступность = `continue` | `[]` | 0 | rc 0≠1, нет PROFIL_NEDOSTUPEN, START |
| s101 → n01 (историческая) | то же | `[]` | 0 | **`[]`**: closure раньше |
| s112 → **n06** (живая) | `otp PROFIL_NEDOSTUPEN` → `:` | `[]` | 0 | rc 0≠1, нет PROFIL_NEDOSTUPEN, 2 строки учёта |
| s112 → n21 (историческая) | то же | `[]` | 0 | **`[]`**: closure раньше |
| s91 → r14-profile-broken-pauza | старая `na_pauze`: ошибка профиля = нет паузы | `[]` | 0 | rc 0≠1, нет отказа профиля/паузы, состояние изменено |

Вывод: каждая из пяти перепривязок SUBJECT_BINDINGS вынужденная. На живой двери прежний вход отсекается closure-допуском 235 ещё до чтения паузы, и стаб там жив (замерено на s101, s110, s112). Новый вход тот же класс «лист паузы недоступен» при читаемом реестре закрытия, и он доходит до дефектной ветви. Каждая клетка мутанта краснеет из-за самого дефекта (fail-open rc 0 + START либо подмена причины), а не из-за поломки синтаксиса или среды. Ни одна мутация не удалена, связей по-прежнему 212, историческая `stab_vhod` модели не менялась. Связей «красна по любому поводу» среди проверенных нет.

Живые мутации `list_sheet` применяются к общему соседу `scripts/lib_closed_subject.sh`. Его загружают и замок, и closure-дверь, поэтому часть мутантов (s100 на n01) ловит closure-путь того же читателя. Это настоящий дефект поставленного кода (И2 235: читатель один), а не посторонний отказ.

### 3.2 Миры и оракулы

- prepare (`object_140.py`). Мир копирует `config/subject-groups.json`. Прежний `ledger == b''` заменён строже: успех обязан дать ровно `[RUNTIME_PREPARE_071]` (любая лишняя строка START/EXTRA ломает равенство списка), leak и unpublished требуют побайтно неизменного учёта, `rev-parse br == tip` теперь входит в `ok`. Ослабления нет: START по-прежнему запрещён, отказы сохраняются.
- n01/n10/n21 на живом слое: `sloj_subjekta(kejsy(closure=True), …)`. Это тот же closure-оракул 235, что в plain: точная строка `ОТКАЗ: REESTR_ZAKRYTIJ_NEDOSTUPEN: 140`, пустой stdout, без START. `--closure-stabs` показывает, что усечённый отказ и старый порядок он ловит (6/6).
- r14 (`reestr_140.py`, closure=True). Профиль портится PATH-обёрткой `bash` только после rc 0 настоящего `check_closed_subject.sh`. Оракул прежний (rc 1; PROFIL_NEDOSTUPEN или PAUZA_VLADELTSA; состояние неизменно). Без срабатывания обёртки s91 остался бы жив, а W --stabs даёт 0 живых, значит обёртка срабатывает (см. С-2).

### 3.3 Ожидания критерия не ослаблены

Контракт 140 frozen, дифф пуст. Числа SVJAZI 212, POJMANO 0 и SUBJEKT_SVJAZI 212 сохранены (рост 196→212 восстанавливает 18 потерянных связей, это не новые обязательства). Набор кейсов `kejsy` и модель не менялись. «18 мигрированных» пересчитал по коду: `subject_mutations` 10, s15 и s18 2, `SUBJECT_BINDINGS` 5, s91/r14 1, итого 18.

## 4. Мутации production (одноразовые клоны `tmp/j/mutclone`, `tmp/j/mutclone2` на OBJECT, после каждой `git checkout -- .`, `CLONE_CLEAN True`)

Мутации свои, адверсарские (mutex, дубль, пустой items, ранний дубль-START, `otp`) не повторяю.

| # | Мутация | Где | Краснеет | НЕ краснеет |
|---|---|---|---|---|
| M1 | `session_exit` с `.data.kind=="signal"` считается сдачей | zamok_predmeta.sh:605 | W rc 1: `w24-session-exit-signal-ne-sdacha` (rc 0≠1, нет RABOCHIJ_ZHIV, START 2≠1); KLETKI 245 KRASNYH 1 | прочие 244 |
| M2 | вызов closure-двери из замка выброшен (`_closed_out=''`) | zamok_predmeta.sh:1408 | W rc 1: n01, n10, n21 (нет точного `REESTR_ZAKRYTIJ_NEDOSTUPEN`, вместо него PROFIL_NEDOSTUPEN); KRASNYH 3 | остальные; батарея 235 `--repo .`: честная `CELLS=376 KRASNYE=0` rc 0, мутант rc 1 `CELLS=376 KRASNYE=100` (напр. `sudit-station-architect-closed` rc 0 `PUSCHEM Agent235 repo/118`; `sudit-station-arbiter-closed` rc 0 `PROPUST`). Closure-семантику (PREDMET_ZAKRYT всех ролей, включая arbiter) ловит батарея 235, в W 140 видны только три клетки недоступного реестра |
| M3 | повтор той же роли на том же OBJECT допускается без SANKCIJA при `krugov_suda==1` | zamok_predmeta.sh:1596-1597 | W rc 1: p22-povtornyj-sud, q10-povtor-roli, s06-object-uzhe-suzhen (rc 0, нет OBJECT_UZHE_SUZHEN, учёт изменён); KRASNYH 3 | — |
| M4 | страж: `isolated === 'true'` (строка) нормализуется в true | spawn-guard.ts:228 | S rc 1: `p10-int-propusk-posle-yield-string`, `p15-int-rabochij-string` (got=pass вместо block NE_IZOLIROVAN) | p15 false/missing/number/object |
| M5 | страж: rc 2 двери → пропуск | spawn-guard.ts:590 | S rc 1: `p13-int-fail-closed` (got=pass вместо «сломан») | — |
| M6b | START пишется по каждому item внутри цикла решения; финальный цикл пропускает уже записанные (без дублей) | zamok_predmeta.sh:1806/1840-1848 | — | **W rc 0, `KLETKI 245 KRASNYH 0`**; S: rc 0 `PROB VSEGO 45 KRASNYH 0` (p07-int-paket-atomarnyj OK); W --stabs: rc 1, но ни одна клетка не красна (`MODEL_KLETKI 244 KRASNYH 0`, все `SUBJEKT CASE … ok`). Красноту дают только `STAB_ZHIV: 13 (субъект)`, `SUBJEKT_SVJAZI 211`: якоря s22/s40–s44/s86 бьют в финальную запись START, которая у мутанта мёртвая (s22: «не нашло ровно одно вхождение»). Это побочный эффект переноса текста, а не поимка отката. Шаг CI гоняет W без флага, а он зелёный |

К M6b. Прямой сценарий `tmp/j/rollback_scn.py`: пакет [свободный 141, занятый живым Arch142 предмет 142].
- Честная дверь: `rc=1 ОТКАЗ: RABOCHIJ_ZHIV: предмет 142 …`, `START before=1 after=1`.
- Мутант M6b: тот же rc и та же причина, но `START before=1 after=2 new=[('141','Arch141')]`.

Значит, дефект реален и нарушает И-3 («отказ одного элемента откатывает пакет без записей»), а batch-клетки W его не видят. Это и есть остаток адверсария, теперь замеренный. Production на OBJECT честен (честный прогон выше), поэтому по `judges.policy.testFinding=residual` это Р-1, не FAIL. Черновой M6 (без пропуска в финальном цикле) краснел b03/r12/r13/s08 только из-за потери START на ветках с `continue`, а не из-за отката. Как поимку я его не засчитываю.

## 5. Судейская цепочка

- Вердикт adversary v8 (`origin/wip/140/adversary-b:verdicts/adversary/contracts-140-impl-v8.md`): accept на OBJECT. Его числа приёмки совпали с моими (W/S/F/prepare/battery/provodka). Выборочно перепроверил s100→n01, s110→n08, s111-класс (s110/s112/s101 выше), s113-класс не повторял.
- Его остаток для architect (отказ последнего item после решения первого) я подтвердил мутацией M6b: батарея его не ловит. Оценка: ОСТАТОК с ловцом architect (Р-1), не БЛОК, потому что production честен. Замечу, что адверсарская формулировка «b03 ловит преждевременный START» верна только для дубль-START. START, перенесённый в цикл без дубля, b03 не ловит.
- `verdicts/review/contracts-140-impl-v10.md` не найден ни в одном ref origin (`git log --all` по пути пуст). На main последний review-вердикт 140 — v7 (`5822074ee`, OBJECT `55d47f66…`), его нумерацию остатков (НЗ-N = позиция строки НЕ ЗАЩИЩАЕТ) я сохраняю. `verdicts/adversary/contracts-140-impl-v7.md` на main и в ветках 140 отсутствует, не читал.

## 6. Строка pre_judge.sh:477

`merge --ff-only` получил `-c user.name=orchestrator -c user.email=orchestrator@dev-harness.local`. Свой замер (`tmp/j/ff_ident.sh`: пустой HOME, `GIT_CONFIG_GLOBAL=/dev/null`, `GIT_CONFIG_NOSYSTEM=1`):
- без identity ff даёт rc 0;
- с identity ff тоже rc 0, HEAD равен upstream, авторы коммитов `u/u` не изменились, новый коммит не появился;
- identity попадает только в reflog (`orchestrator <orchestrator@dev-harness.local> merge origin/main: Fast-forward`).

Поведенческого риска для 140 нет (ff не создаёт коммита). Необходимость строки (канарейка 016 И-5) судится в 016, здесь не предмет.

## Находки (reslop)

---
status: ready
---

- [ ] **С-1 (СОВЕТ, процесс/лист сдачи).** `check_sdacha --run` rc 1: `таймаут 300 с` на W --stabs (строка 243 листа). Причина не новая, лист сам пишет о ней с frozen 140/6 (§«Измерение кандидата 140/7»). W --stabs = 304 с у меня и 381 с у автора, то есть дольше дефолтного бюджета 300 с. П.9 критерия («до суда») на этой станции без шва 193 недостижим. Выход: оркестратору либо поднять `sdacha.timeoutSec` профилем, либо ускорить слой субъекта (architect). Со швом 193 (`SDACHA_TIMEOUT_SEK=900 SDACHA_BUDZHET_SEK=3000`) тот же лист даёт rc 0 `лист зелёный (двери=20 карта=17/17 дельта=6)`: красен только бюджет времени. Это не блок: пачка причину не вводила и не ослабляла.
- [ ] **С-2 (СОВЕТ, батарея, architect).** `reestr_140.broken_profile` (closure=True) временно мутирует общий `p.GIT_ENV['PATH']` (восстановление в `finally`) и пишет обёртку с жёстким `#!/usr/bin/bash` / `/usr/bin/bash`. На хосте без `/usr/bin/bash` r14 станет честно красной: громко, не молча. Стоит брать путь `p.BASH`.
- [ ] **С-3 (СОВЕТ, лист сдачи).** В §«Дельта Architect140n» сказано «`source.json` не регенерируется». Следующая дельта 140o его регенерирует (добавлен `subjekt_stab_vhod`). Обе записи хронологически верны, но читатель первой может принять её за итог. Прежние ключи действительно не изменены (проверено).
- [ ] **Р-1 (ОСТАТОК → architect, testFinding=residual).** Нет клетки «пакет: первый item решён, последний отказан В ЦИКЛЕ решения → ни одного START/занятия». Свидетель: мутант M6b зелёный в W (245/0), сценарий `rollback_scn.py` показывает лишний START 141 при rc 1. S на мутанте тоже зелёная (45/0, p07 OK). W --stabs красен только побочно (STAB_ZHIV якорей финального START), все клетки зелёные. Production на OBJECT честен. Ловец — architect: добавить клетку (вход: пакет [свободный, занятый живым рабочим]; ожидание: rc 1 RABOCHIJ_ZHIV, START не растёт, первый предмет свободен).
- [ ] **Р-2 (ОСТАТОК → оркестратор/среда; БЛОК-СРЕДЫ шага трассы, не суда).** `bash scripts/models_actual.sh --tsv --bind --session Rev140` rc 0, но выдаёт 4 строки: 2 × OBJECT и 2 × `e26f0c06312b3ecceb1e5c73f1893cd778ba20f1`. Вторая пара взята из ЧУЖОГО старого журнала с тем же именем `…/sessions/--home-harness-dev-harness--/2026-10-24T07-24-53-951Z_01a16ccc-593f-7765-9373-45ad50e6bba7/Rev140.jsonl` (mtime 2026-10-26). Штатный `check_sud_model.sh … --trace <копия>/tmp/j/trace.tsv` даёт rc 1 `ОТКАЗ: трасса не об объекте суда: e26f0c06…`. Диагностически, не как замену: те же аргументы на трассе из двух строк текущего OBJECT (`tmp/j/trace-own-object.tsv`) дают rc 0 `СУДЬЯ СВОЕЙ МОДЕЛИ: вердикт reviewer материализуется`. Коллизия имени сессии — дело маршрута оркестратора (переименование либо повтор шага трассы под уникальным именем). Суд это не отменяет: строки текущей сессии привязаны к OBJECT и модели плана.

## ОСТАТОК (НЕ ЗАЩИЩАЕТ с ловцом reviewer; К-NN в контракте нет, номер — позиция пункта в НЕ ЗАЩИЩАЕТ frozen 140/8, как в v7)

- ОСТАТОК: К-05 (НЗ-5, злонамеренный оркестратор без SUBJECT/pin; «ревьюер по журналу») — не укусил. Разбор SUBJECT/pin и алфавиты дифф не трогает: двери и стража в нём нет.
- ОСТАТОК: К-08 (НЗ-8, пронос isolated; «reviewer по источнику поля и порядку интеграции») — не укусил. `taskItems` (`spawn-guard.ts:216-231`, `isolated: o.isolated === true`) дифф не менял. Мутация M4 ловится S (p10/p15-string).
- ОСТАТОК: К-09 (НЗ-9, не sandbox; «adversary/reviewer фактического исполнения») — не укусил дифф, класс наблюдаем. Живая r14 сама пользуется тем, что дверь резолвит `bash` через PATH (`zamok_predmeta.sh:1408`; страж тоже вызывает `spawnSync('bash', …)`, `spawn-guard.ts:503,561`). Владелец PATH может подменить исход closure. Это prior-art в границе НЗ-9, пачкой не введено.
- ОСТАТОК: К-10 (НЗ-10, не криптоподпись; «reviewer опубликованного свидетельства») — не укусил. `origin/wip/140/architect-n` = OBJECT, авторы коммитов соответствуют зонам. PR/CI в этом суде не смотрелись (не предмет).

## Паразитная сложность (050): по новым и раздутым артефактам

- `matrix_nedostupnosti_140.SUBJECT_BINDINGS` + `source.json:.subjekt_stab_vhod` + проверка `ORACLE_TAMPERED` в `main`. (1) И-8: привязки задаются кодом и материализуются в source.json; живому слою нужны входы за closure-воротами. (2) Явная таблица в source.json, сверка с кодом до суда. (3) Вместе меняются matrix_nedostupnosti_140.py и source.json (генератор `--sgeneriruj-staby`), +1 таблица. (4) Интерфейс не растёт. (5) Потребитель — W --stabs в CI. Править историческую таблицу на месте нельзя: модель pre-235 на n01/n21 честна. **ESSENTIAL.**
- `matrix_nedostupnosti_140.subject_mutations` + `shared_z` (маркер `LISTA_PRESENT=1`). (1) И-8, адресные мутации владельца поведения. (2) Сосед восстанавливается перед каждым стабом, это видно в коде. (3) Мутации берутся из прежнего `mutacii()` фильтром имён, второй грамматики нет. **ESSENTIAL.**
- `reestr_140.dobavit(closure=…)` + PATH-обёртка. (1) r14 обязана дойти до читателя паузы за closure. (2) Временная мутация общего `GIT_ENV['PATH']`: побочный эффект, восстановлен в `finally`. (3) 1 файл. (4) Новый kwarg. (5) Потребитель W --stabs/plain. Более простой формы того же свойства не вижу: closure сам читает профиль, а сломанный заранее профиль отсекается раньше. **ESSENTIAL**, совет С-2.
- `object_140.prepare` (копия groups-конфига, ledger-оракул) — **ESSENTIAL** (GROUP_CONFIG_INVALID; 071 пишет RUNTIME_PREPARE_071).
- `probe.sloj_subjekta` (соседи closure, `copy2`) — **ESSENTIAL**: без них тождественная копия ловится (k03b07, лист сдачи).
- Ветви `m_bez_pauzy`/`m_gruppa_vsegda_harness` (живой якорь → `replace_function`, иначе прежний) — **ESSENTIAL**. Носители модели те же: пины 121/121 и `stabs/` без диффа.

СВЕРКА-АРХИТЕКТУРЫ: модели архитектуры 188 в станции нет (`tooling/checks/cli.js` нет, `bindings.json` в дереве нет), находка 188 не заводится. Размещение: 8 файлов в зоне architect + 1 строка в зоне implementer. Новых зависимостей нет: батарея лишь копирует существующих соседей `scripts/check_closed_subject.sh`, `lib_closed_subject.sh`, `next_id.sh`, `config/subject-groups.json`. Писатели production не добавлены, новые операции — только в тестовых мирах. Долг не расширен. Уровень diff модели — L0 (модель 140 не менялась).
СВЕРКА-СТАНДАРТОВ: н/п — `AGENTS.md` станции не объявляет документ архитектуры и стандарт кода (поиск `ARCHITECTURE|CODING-STANDARDS` в AGENTS.md пуст). Механические проверки (ceilings, provodka, battery) приведены выше.

## Не проверено

- Живой omp, реальная изоляция и пронос isolated (К-08). S — синтетический tool_call.
- shellcheck: в моём PATH его нет (`shellcheck: command not found`, rc 127). Адверсарий сообщал о 0.11.0 rc 0.
- Все 446 строк `source.json` и все 18 мигрированных связей на независимом свидетельстве: причинно проверил 12 пар (§3.1), остальные — через счёт и зелёную тождественную копию.
- Батарея 235 по существу (вне предмета), кроме M2-прогона выше. Канарейка 016 и необходимость identity в ff-sync. WT-071-234. Живой GitHub/CI.
- `normalizacija_140.py:66-70` (лист сдачи сам называет её неустановочный мир «не объявляется обеспеченным»). S зелёная (45/0), отдельно её не судил.
- `verdicts/review/contracts-140-impl-v10.md` и `verdicts/adversary/contracts-140-impl-v7.md` в доступных ref отсутствуют.
