FAIL
OBJECT=42a53995cf7bc3350cf00238de4103af5fc4fcd9
СУД: репо=dev-harness; предмет=211; фаза=реализация R-0210 (PR #1462, head wip/211/orchestrator-z1 = OBJECT); роль=reviewer; вызов=1 (полный); сессия=Rev211z; модель-факт=anthropic/claude-opus-5-5 (метаданные станции, поле Model); автор Impl211z/Impl211z2 — implementer, Architect211z/z2/z3 — architect; предыдущие адверсарные: archive/211/adversary-v6-fail-a9aa9dbe4, -v7-fail-394663d16 (сбой сборки), -v8-fail-f8db4f6e1, -v9-fail-db9bf48f7

# Reviewer 211 / R-0210 — закрытый без done предмет не занимает слот группы, вызов 1

**БЛОКИРУЕТ: Б-1** — отказ `PROFIL_NEDOSTUPEN` реестра закрытия в `--sudit` оставляет мьютекс решения. После этого предмет заблокирован навсегда: `ZANYATO_RESHENIEM` при каждом следующем spawn, а `--osvobodit` его не снимает. Состояние достижимо без подмены PATH или установки. Класс — дефект production и модели плюс пробел батареи (К-08/К-09).

**СОВЕТ: 6** — файл `.review/2026-11-28-2111.md` (`status: ready`):

- С-1…С-4 (architect, К-08): четыре моих живых мутанта m1/m4/m6/m7. Для каждого есть различающий мир; на нём честная production права.
- С-5 (implementer): комментарий «ОДНО открытие (TOCTOU)» не равен коду.
- С-6 (норма 050): правило пути реестра живёт в двух разошедшихся копиях.

Перепроверил всё: область правки, сырой вывод, не переписаны ли проверки под код. Прогоны — в собственной копии на OBJECT с `TMPDIR=$PWD/tmp/scratch-rev211z`. shellcheck — пин 0.11.0.

## Область правки

Merge-base OBJECT с origin/main — `dc66ff6a3c81c6ec07a61455aa952d22c3e64217`. Нынешний origin/main `614ab81ef` ушёл вперёд, поэтому дифф `origin/main..OBJECT` содержит чужие коммиты main; судил дельту от merge-base. `git diff --name-status dc66ff6a3 HEAD`:

```
M scripts/zamok_predmeta.sh
M fixtures/workshop_project/d52_bootstrap_sudej_211/{SDACHA.md,model/zamok_predmeta.sh,probe211.py,source.json}
M 57 × fixtures/…/d52_bootstrap_sudej_211/stabs/st01…st69/zamok_predmeta.sh
A  9 × fixtures/…/d52_bootstrap_sudej_211/stabs/st70…st78/zamok_predmeta.sh
```

Коммит → автор → файлы (`git diff-tree -r`):

```
7773cf970 architect   (cn orchestrator) 211: cover group slots closed without done (R-0210)      → только fixtures 211 (64)
53e07558f implementer (cn orchestrator) R-0210 predmet_zakryt; PROFIL_NEDOSTUPEN             → только scripts/zamok_predmeta.sh
6f48035e5 architect   (cn orchestrator) 211: catch done-order mutation and linked registry parent → только fixtures 211 (66)
4121057d7 implementer                    211 (R-0210 Б-2) удостоверение родителей реестра      → только scripts/zamok_predmeta.sh
dd78dd50c orchestrator Merge main (167)  → `git show --cc` без разрешённых конфликтов; зоны 211 не трогает (дифф 4121057d7..dd78dd50c по зонам пуст)
42a53995c architect   (cn orchestrator) 211: distinguish every reachable registry parent chain    → только fixtures 211 (7)
```

- Зоны frozen 211/1 (`contracts/211-d52-bootstrap-sudej.md:84-89`) соблюдены: implementer — `scripts/zamok_predmeta.sh`, architect — `fixtures/workshop_project/d52_bootstrap_sudej_211/`.
- Контракт не менялся: `git diff --stat frozen/contracts/211/1 HEAD -- contracts/211-d52-bootstrap-sudej.md` пуст. Норм, ролей и вердиктов дифф не касается.
- Атомарность: пять коммитов работы — пять задач, у каждого ссылка на 211/R-0210.

## Проверки не переписаны под код

- Красные клетки `7773cf970` — предок реализации `53e07558f` (`merge-base --is-ancestor` rc 0).
- Implementer батарею не трогал: оба его коммита меняют один файл, `scripts/zamok_predmeta.sh`.
- Поздние коммиты architect (`6f48035e5`, `42a53995c`) чисто аддитивны. `git diff … -- probe211.py | grep '^-'` даёт четыре удалённые строки. Все они расширяют перечни имён стабов либо добавляют параметр `registry=` в `profil_proekta`; ни одно прежнее ожидание не ослаблено.
- Ожидания — литералы клеток, снимаются до вызова двери.
- Модель и production по `predmet_zakryt`/`zhivykh_v_gruppe`/`--uchet`/`--sudit` семантически совпадают: `diff` даёт только комментарии и форму `if`/`&&`. Поэтому дефект Б-1 одинаков в обеих, и `--model` его не различает.

## Регресс и сырой вывод

Каждая команда — один раз. `B=bash fixtures/workshop_project/d52_bootstrap_sudej_211/red_d52_bootstrap_sudej_211.sh`.

| Команда | rc | Вывод |
|---|---|---|
| `B --repo .` (OBJECT) | 0 | `SUBJEKT 211: KLETKI 80 KRASNYH 0` |
| `B --model` | 0 | `MODEL 211: KLETKI 80 KRASNYH 0` |
| `B --stabs` | 0 | `STABY 211: SVJAZI 98 ZHIVYH 0`; адресно st70→b60–b63, st71→b64–b66, st72→b69–b72, st73→b73, st74→b74, st75→b75–b77, st76→b76, st77→b80, st78→b78–b79, все RC 1 |
| `B --catalog` | 0 | `CATALOG 211: KLETKI 80 STABY 78 SVJAZI 98` |
| `B --sintaksis` | 0 | `SINTAKSIS OK` |
| `bash scripts/run_ci_lane.sh check:d52-bootstrap-sudej-211-family-selftest` | 0 | 80/0, 80/0, `SVJAZI 98 ZHIVYH 0`, `замер: … 75` |
| `B --repo <копия с дверью merge-base dc66ff6a3>` (sha256 `60056247…` = origin/main) | 1 | `SUBJEKT 211: KLETKI 80 KRASNYH 15`: b60–b63, b69–b72, b74–b80 |
| `run_ci_lane.sh check:odin-agent-140-family-selftest` | 0 | `MODEL_KLETKI 244 KRASNYH 0`, `замер 50` |
| `run_ci_lane.sh check:zamok-object-predok-208-family-selftest` | 0 | `MODEL 208 35/0`, `STABY 208: SVJAZI 73 ZHIVYH 0` |
| `run_ci_lane.sh check:obryv-167-family-selftest` | 0 | стабы пойманы, `bash -n` ok |
| shellcheck 0.11.0 OBJECT / база | — | 5 / 5, тот же набор: SC2015, SC1090, 3×SC2034 |
| `bash scripts/check_provodka.sh . contracts/211-d52-bootstrap-sudej.md` | 0 | — |

- На базе зелены b64–b68 и b73. Это негативы и граница done, они по замыслу зелены и без реализации. Красное предъявлено для всех позитивных и отказных клеток.
- Счёт своей мерой, другой командой: `source.json` даёт `kejsy` 80, `stab_vhod` 78 ключей и 98 связей; `ls -d stabs/*/` — 78. Совпадает с выводом движка.
- Полоса 207 (`zones`) не гонялась: дельта `check_zones` не касается, его правка пришла слиянием main.

Реальный реестр `registry/closed-without-done.tsv` (084 в нём, файл кончается LF):

- `--uchet` с пустыми состоянием и журналами: rc 0, `GRP harness 0 3 / mob 0 3 / back 0 3`. Это только контроль формата.
- Три START 081/082/084, `--repo .`:
  - OBJECT: rc 0, UCHET 081 done, 082 done, 084 net_fajla, `GRP harness 0 3`;
  - дверь базы: `GRP harness 1 3`.
  - Локальные `done/contracts/081/1` и `082/1` исключают 081 и 082 в обеих дверях. Слот 084 освобождает именно R-0210.

## Семантика (п.3 задания)

- Порядок в `zhivykh_v_gruppe` (`:1263-1272`): iskl → `predmet_done` → `na_pauze` → `predmet_zakryt`. Done идёт до чтения реестра (b73/st73).
- Три значения 0/1/2. Rc 2 даёт `return 2` счётчика.
  - `--uchet` считает все три группы ДО вывода (`:1896-1898`): stdout пуст, GRP и число не печатаются (b74–b79).
  - `--sudit`: rc 1 `ОТКАЗ: PROFIL_NEDOSTUPEN: путь реестра закрытия предмета 211 не удостоверен`, без START и занятия (b69–b72). Но мьютекс остаётся — Б-1.
- Цепочка родителей существующего листа: каждый компонент от `koren` — не ссылка, каталог, `-x`. Есть граница `case "$koren"/*`. b74–b80 различают положения ссылки.
- Путь `reestr_put` всегда лежит под `pwd -P` репозитория (`next_id.sh:445-458` отвергает `..`, абсолютные пути и выход за репо). Поэтому ветка `/) return 2` в цикле отсутствия недостижима, а цикл завершается на `koren`.

## Б-1 (БЛОК) — утечка мьютекса решения при отказе реестра закрытия

- ФРАГМЕНТ: `scripts/zamok_predmeta.sh:1728-1729` `zhivo="$(zhivykh_v_gruppe "$grp" "$sv")" || otp PROFIL_NEDOSTUPEN "…"`. Мьютексы пакета взяты раньше, на `:1476-1485`. Все остальные `otp` цикла решения предваряются `mutexi_snyat_vse` (`:1500, :1509, :1532, :1552, :1564, :1630, :1638, :1642, :1648, :1712`). Прецедент D63 (`:1458`) стоит ДО мьютексов. Модель `model/zamok_predmeta.sh` повторяет дефект.
- ИСТОЧНИК ВХОДА: мир клетки b69. Каталог вместо реестра; так же висячая ссылка или побег — b70/b71. Достижимо штатной файловой операцией, без подмены PATH, Git или установки.
- НАБЛЮДЕНИЕ (`tmp/scratch-rev211z/mutex_repro.py`, вывод одинаков на production и модели):

```
1) rc=1 stderr='ОТКАЗ: PROFIL_NEDOSTUPEN: путь реестра закрытия предмета 211 не удостоверен\n'
1) mutex after refusal exists: True
2) [реестр починен] rc=1 stderr='ОТКАЗ: ZANYATO_RESHENIEM: предмет 211: мьютекс решения занят (параллельный суд)\n'
3) --osvobodit rc=1 stderr='ОТКАЗ: NET_ZAMKA: предмет 211 замка не держит\n'
4) [после ручного rmdir mutex] rc=0 stdout='PUSCHEM ArchNew3 dev-harness/211 (rabochij/architect)\n'
```

- ВРЕД: подбор устаревшего мьютекса D3b есть только в `--osvobodit` за проверкой `zanyat`. После одного отказа предмет не запускается никаким штатным путём до ручного `rmdir`.
- Отсутствующее свойство: отказ «без START/занятия» обязан оставлять замок в прежнем состоянии.
- Простая форма: `|| { mutexi_snyat_vse; otp PROFIL_NEDOSTUPEN "…"; }` в production (зона implementer) и в модели (зона architect).
- Клетка в b69–b72: «мьютекса после отказа нет». Обманный стаб — нынешнее поведение. Привязку стаба к клетке architect делает по коду (Н-39). Сейчас в `probe211.py` 0 вхождений `mutex`.

## Остаточные риски adversary v8/v9 (п.4)

- **v8, «только непосредственный родитель»**: закрыт. Клетки b75–b77 и стаб st75 пойманы в моём `--stabs` (RC 1 на всех трёх). Мой мутант m7 касается другой ветки — отсутствующего листа (С-4).
- **v9, «ненулевой rc readlink при непустом выводе»**: без подмены PATH недостижим. Замер на настоящих инструментах сессии: `/usr/bin/readlink` (GNU coreutils 9.4, `env -i PATH=/usr/bin:/bin`) и readlink сессии 0.8.0. Состояния: цикл ссылок, `file/x` (ENOTDIR), `miss/x` (ENOENT), каталог без прав `noacc/sub/f` → rc 1 и пустой вывод; висячая ссылка и обычный файл → rc 0 с путём. Пустой вывод при сбое честная дверь всё равно отвергает через `case "$l" in "$koren"/*`. Ненулевой rc с выводом даёт только подменённый бинарь. [INFERENCE] у GNU `readlink -f` печатает только при успешной канонизации; это класс «компрометация Git/PATH/установки», остаток CI и изоляции. Не блок.

## Свои мутанты и дефекты честной production

`tmp/scratch-rev211z/mutanty.py`: одна замена с якорем, встречающимся ровно один раз; судья — `B --repo <копия>`. Ни одного мутанта нет в `stabs/`.

| Мутант | Итог |
|---|---|
| m1 профиль заменён запасным `.harness` | rc 0, 80/0 — ЖИВ (С-1) |
| m2 «оба нет» → rc 2 | rc 1, 80/1, b68 |
| m3 rc 2 → «закрыт» (`continue`) | rc 1, 80/10, b69–b72, b74–b79 |
| m4 последняя строка без LF не читается | rc 0, 80/0 — ЖИВ (С-2) |
| m5 `--sudit`: отказ → `zhivo=0` | rc 1, 80/4, b69–b72 |
| m6 `--uchet` mob без проверки rc | rc 0, 80/0 — ЖИВ (С-3) |
| m7 нет цепочки родителей отсутствующего листа | rc 0, 80/0 — ЖИВ (С-4) |

Различающие миры (`m1_world.py`, `m467_worlds.py`; публичный `--uchet`, честная против мутанта):

- m1: `GRP harness 3 3` против `2 3`;
- m4: `2 3` против `3 3`;
- m6: rc 1 `PROFIL_NEDOSTUPEN` против rc 0 `GRP\tmob\t\t3`;
- m7: rc 1 `PROFIL_NEDOSTUPEN` против rc 0 `GRP harness 3 3`.

На всех четырёх мирах честная production права, поэтому это советы architect (прецедент 224), не блоки. Закрыть их дешевле в исправительном круге Б-1.

Дефект честной production сверх Б-1: С-5. Лист, исчезнувший между `[ -f ]/[ -r ]` и `done < "$l"`, даёт rc 1 («не закрыт»), вопреки комментарию `:683-684`. Вред — только предупреждение `LIMIT_GRUPPY`, поэтому совет.

## Остатки

- ОСТАТОК: НЕ ЗАЩИЩАЕТ п.7 «Батарея — конечный закрытый набор…; остаток — судьи (adversary → reviewer)» — укусил: Б-1 (`scripts/zamok_predmeta.sh:1728-1729`, модель — то же место) и живые m1/m4/m6/m7 (`predmet_zakryt` `:696-737`, `uchet` `:1897`).
- ОСТАТОК: ГРАНИЦА risk_repo (арбитраж 2353d9e0b8 §4; ловец reviewer — по источнику risk_repo, классу и порядку) — не укусил. Дельта R-0210 не трогает D64, `klass_riska` и `frozen_udostoveren_objectu`: хунки только в `predmet_zakryt`, `zhivykh_v_gruppe`, ветке группы `--sudit` и `uchet`. Класс 211 — рисковый. Порядок adversary → reviewer соблюдён: Adv211z…z4, четыре вызова, затем этот.
- Прочие строки НЕ ЗАЩИЩАЕТ (рабочий каталог владельца, путь D52, живость тега, origin-view, форма `uchet.jsonl`, `.harness` для D64) дельтой не задеты.

## Норма 050 (паразитная сложность)

- `predmet_zakryt` (`scripts/zamok_predmeta.sh:696-737`):
  - (1) R-0210 и трёхзначное чтение D63;
  - (2) состояния не вводит, rc 0/1/2 явный;
  - (3) правило пути теперь в двух местах, `na_pauze` и `predmet_zakryt`, число совместных правок выросло 1 → 2, и копии разошлись по проверке родителей существующего листа (С-6);
  - (4) 1 аргумент, 3 кода против ≈40 строк — модуль глубокий;
  - (5) потребитель — `zhivykh_v_gruppe` → `--sudit`/`--uchet`, клетки b60–b80.
  - ESSENTIAL. Дублирование — совет С-6: общая форма меняет поведение паузы и строк приёмки 211 не проходит без нового предмета.
- `--uchet`: предвычисление `nh/nm/nb` (`:1896-1898`): (1) «ложное число не печатается»; (2) нет; (3) 1; (5) b74–b79. ESSENTIAL.
- `--sudit`: ветка отказа `:1728-1729`: (1) b69–b72; (2) состояние — мьютекс, утекает (Б-1); (3) 1; (5) b69–b72. ESSENTIAL, но дефектна.
- Семья клеток b60–b80 и стабов st70–st78, модель:
  - (1) обязательства R-0210 и замыкания адверсария;
  - (2) временные миры под TMPDIR;
  - (3) правка модели повторяется в 78 копиях стабов (+55/−6 каждая). Это унаследованная форма батареи, диффом не введена;
  - (5) CI `check:d52-bootstrap-sudej-211-family-selftest`.
  - ESSENTIAL.

## Сверки

- СВЕРКА-АРХИТЕКТУРЫ: н/п. Строки `АРХИТЕКТУРА` в контракте 211 нет. `bindings.json`, новых писателей и операций в диффе нет; писатель учёта прежний, долг не расширен, диффа модели 188 нет. `tooling/checks/cli.js` в дереве отсутствует, находка 188 не создавалась, потому что расхождения модели 188 нет.
- СВЕРКА-СТАНДАРТОВ: н/п. `AGENTS.md` станции не объявляет `docs/ARCHITECTURE.md` и `docs/CODING-STANDARDS.md` (`grep -c` = 0).
- Режим проекта 996: sourceCanon не объявлен (`grep -c sourceCanon` в контракте = 0), сверка карты н/п. Мобильного экрана нет.
- ПРОВОДКА (038): guard `red_d52_bootstrap_sudej_211.sh` существует и подключён шагом `check:d52-bootstrap-sudej-211-family-selftest` (`--repo . && --model && --stabs`); `check_provodka` rc 0. ПРОВОДКА-ЭНФОРСМЕНТ — чистый энфорсмент двери, обосновано.
- Н-39: связи стаб↔клетка взяты из `source.json:.stab_vhod`, сгенерированного кодом; проза контракта их не задаёт.
