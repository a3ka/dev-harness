FAIL
OBJECT=b686c783c3a5086375863f1e5d0b66de5f578dd3
КЛАСС=рисковый
СУД: repo=dev-harness; предмет=270; фаза=реализация (замороженный 270/1); роль=reviewer; вызов=1; сессия=Rev270a; модель-план=anthropic/claude-opus-5-5; модель-факт=anthropic/claude-opus-5-5; SHA=b686c783c3a5086375863f1e5d0b66de5f578dd3; предыдущий=Adv270a accept
НАХОДКИ: `.review/2026-12-23-270.md` (status: ready). Блок 1: Б-1, orchestrator, CI-шаг. Советов 3: С-1 implementer, С-2 и С-3 architect. Остатков 2: Р-1 и Р-2, оба orchestrator.
КЛАСС РИСКА: рисковый, безопасность двери публикации frozen-тегов. FAST-TRACK не применяется. Accept adversary на этом OBJECT: Adv270a, `verdicts/adversary/contracts-270-impl-v1.md` на `wip/270/adversary` (`9e87e72ac`).

Итог. Production `scripts/gitw_teg_130.sh` (Impl270a) честен. На достижимом конформном входе
нарушения И1–И4 не доказано, моими командами. Приёмка в чистом клоне зелёная, base-красное точное
(`BEFORE_EXACT True`). Три мои мутации красные на названных клетках, живая дверь со своим
bare-origin сходится с моим литеральным оракулом. FAIL только за Б-1 (зона orchestrator). CI-шаг
`check:gitw-teg-sibling-dir-270-family-selftest` вместо обязательной ноги
`fixtures/workshop_project/gitw_teg_sibling_dir_270/check_context.sh` исполняет
`fixtures/workshop_project/fast_sudja_slitaya_268/context.py`, то есть снимок чужого предмета 268.
«Правило CI» frozen 270/1 нарушено, и дрейф снимка 270 CI не ловит (К-06). Implementer-часть
повторного суда не требует. Повтор — адресной дельтой строки `registry/ci-steps.tsv:388` и генерата
по §246.

СВЕРКА-СТАНДАРТОВ: н/п. `AGENTS.md` dev-harness не объявляет `docs/ARCHITECTURE.md`/`docs/CODING-STANDARDS.md`:
`grep -n 'ARCHITECTURE.md\|CODING-STANDARDS' AGENTS.md` → пусто, `ls docs/ARCHITECTURE.md docs/CODING-STANDARDS.md` → No such file.
Идиомы файла соблюдены: `otkaz` с классом и деталью, ранний `return 1`, NUL-разбор `mapfile -d ''`,
regex-сопоставление в той же форме, что у счётчика n (`:127`). Устаревшая шапка — С-1.
СВЕРКА-АРХИТЕКТУРЫ: н/п. Контракт несёт `АРХИТЕКТУРА: н/п — существующий станционный Git-гард`. Размещение
— существующая функция `judge_tag` существующего гарда, второго гарда нет (§Существующее, §Frontier).
Новых зависимостей нет: те же `objgit ls-tree`, bash-builtin `wait`. Писатели не изменились:
refs пишут только прежние `hold`/`publish` (`:258-293` без изменений). Новых операций нет,
`bindings.json` в дереве нет, долг не расширен, diff модели нет — L2/L3 не возникают.
РЕЖИМ ПРОЕКТА (996): sourceCanon не объявлен — н/п. Мобильного экрана нет — н/п.

## Остаток контракта (192) — проверен первым

ОСТАТОК: НЗ-2 (сырой push мимо gitw, недокументированная грамматика, новые виды тегов; ловцы 045/130, hooks, reviewer) — не укусил.
`git diff 724f96128 OBJECT -- scripts/gitw_teg_130.sh` даёт один hunk `@@ -81,11 +81,35 @@`, только внутри
`judge_tag`. `GRAM` (`:33`), `polnoe`, `sostav`, ветвь `push` (фильтр `refs/tags/frozen/*`, done/id
мимо суда), `hold`/`publish` не тронуты. `scripts/gitw` не тронут: `git diff --name-only` — 4 файла, см. К-01.

ОСТАТОК: НЗ-3 (расширение смысла frozen 130 без полномочия; ловцы orchestrator, precision-гейт, reviewer по маршруту пересечений) — не укусил.
Новый класс отказа `дерево под тегом не читается` расширяет «ровно семь» классов 130
(`contracts/130-teg-posle-teksta.md:43`). Полномочие есть: литерал диагноза задан И3 frozen 270/1,
маршрут — `intersections.txt:5` `ПЕРЕСЕЧЕНИЕ implementer: scripts/gitw_teg_130.sh — 130 только предмет 270`,
`check_precision_gate.sh . contracts/270-…md` → rc 0 `OK`. Остальные обязательства 130 сохранены:
`red_teg_posle_teksta_130.sh --repo . --seed 7` и безфлаговая нога — 83/83. Шапка гарда «ровно семь» устарела — С-1.

ОСТАТОК: НЗ-1 (подмена Git/PATH тем же uid; ловцы изоляция, оператор, независимые судьи) — не укусил.
Дифф не меняет разрешение `REALGIT`/PATH. PATH-fault применяется только как конформный ошибочный
вход чтения, в мирах батареи и в моей двери.

## К-01 — область правки, атомарность, норма

`git diff --numstat 724f96128 b686c783c` → rc 0, ровно 4 файла:
`.github/workflows/ci.yml 7/7`, `registry/ci-steps.tsv 1/0`, `registry/ci-zamery.tsv 1/0`, `scripts/gitw_teg_130.sh 26/2`.
- `6aa4e55a0`, `implementer <implementer@dev-harness.local>`: только `scripts/gitw_teg_130.sh` — ЗОНА implementer.
- `b686c783c`, `orchestrator <orchestrator@dev-harness.local>`: `ci-steps.tsv`, `ci-zamery.tsv`, `ci.yml` — ЗОНА orchestrator.
- В реестрах только свои строки: `git diff 724f96128 OBJECT -- registry/ | grep -c '^-[^-]'` → `0`.
  Добавлены `step check:gitw-teg-sibling-dir-270-family-selftest 150 …` и
  `check:gitw-teg-sibling-dir-270-family-selftest 150 150 0`.
- `ci.yml` — только 7 строк `keys:` шардов (перераспределение генератором), `gen_ci_steps.sh --check` → rc 0.
- Контракт и фикстуры с freeze не тронуты: `git diff --name-only frozen/contracts/270/1 OBJECT` даёт
  `ci.yml, ci-steps.tsv, ci-zamery.tsv, registry/contracts.tsv, scripts/gitw_teg_130.sh`.
  `registry/contracts.tsv` — REPLACE строки 270 в базовом `724f96128`, в диффе от базы его нет.
  Фикстуры 270 последний раз менял architect (`7aa6f5a34`), до freeze.
- Норма не тронута: ролей, устава, `contracts/` в диффе нет. Два коммита — две задачи со ссылкой на 270.

## К-02 — сырой вывод (чистый клон `tmp/clean` = OBJECT; база `tmp/base` = `724f96128`; последовательно)

Оболочка `tmp/run1.sh`: `nice -n 10`, `TMPDIR=<клон>/tmp/j` (абсолютный путь), `PYTHONDONTWRITEBYTECODE=1`,
`VALIDATE_STD_SHELLCHECK=…/shellcheck/0.11.0/shellcheck`. Полные логи — `tmp/logs/*.log`.

| команда | дерево | rc | итог |
|---|---|---|---|
| `B --repo .` | OBJECT | 0 | `CELLS 52 FAILURES 0` |
| `B --model` | OBJECT | 0 | `CELLS 52 FAILURES 0` |
| `B --catalog` | OBJECT | 0 | `CELLS 52 STABS 10`, 10 строк `LINK` |
| `B --sintaksis` | OBJECT | 0 | `SYNTAX_VALIDATED` |
| `B --stabs` (полный, один раз, 15 с) | OBJECT | 0 | `ZHIVYH 0 LIVE []` |
| `B --repo . --case sibling-product-dir` | OBJECT | 0 | `CELLS 2 FAILURES 0` |
| `B --repo . --case sibling-product-dir` | база | 1 | `CELLS 2 FAILURES 2`, RED `… под тегом файлов contracts/172-*.md: 0` |
| `B --repo . --before-implementation` | база | 0 | `CELLS 52 FAILURES 16`, `BEFORE_EXACT True` |
| `B --repo .` | база | 1 | `CELLS 52 FAILURES 16` (= BEFORE_RED) |
| `gitw_teg_sibling_dir_270/check_context.sh` | OBJECT | 0 | `FROZEN_SOURCES 158 INTERSECTIONS 378 PINNED_TAGS 463` |
| `… check_context.sh --future-refs` | OBJECT | 0 | тот же снимок |
| `red_teg_posle_teksta_130.sh --repo . --seed 7` | OBJECT | 0 | `клеток 83, сошлось 83, расхождений 0` |
| `red_teg_posle_teksta_130.sh` (безфлаговая нога ключа 130) | OBJECT | 0 | `клеток 83, сошлось 83, расхождений 0 (seed 18357)` |
| `gen_ci_steps.sh --check` | OBJECT | 0 | без вывода |
| `verify_ci_parity.sh` | OBJECT | 0 | `… matrix-ключей: 47 · анти-плацебо-запусков: 2 · расхождений: 0` |
| `check_ci_weights.sh` | OBJECT | 0 | `ok: веса по замеру: 183 ключей` |
| `check_spec_ready.sh . C` | OBJECT | 0 | `OK` |
| `check_provodka.sh --grammar . C` | OBJECT | 0 | без вывода |
| `check_threat_model.sh . C` | OBJECT | 0 | `ЗАЩИЩАЕТ 3 … НЕ ЗАЩИЩАЕТ 3` |
| `check_precision_gate.sh . C` | OBJECT | 0 | `OK` |
| `check_predposylki.sh . C` | OBJECT | 0 | `PREDPOSYLKI_OK secrets=0 variables=0 environments=0 settings=2` |
| `check_ceilings.sh .` | OBJECT | 0 | `потолки в порядке` |
| `check_provodka.sh . C` (полный) | OBJECT | 1 | `проводка: guard не подключён: scripts/gitw_teg_130.sh не вызывается в .githooks/ или .github/workflows/` |
| `check_provodka.sh . C` (полный) | база | 1 | тот же вывод, `cmp` → identical (Р-1) |
| `bash scripts/check_context.sh` («корня») | OBJECT | 127 | `No such file or directory`: в `scripts/` нет `*context*` (glob пуст). Корневая форма — нога 270 из корня (выше, rc 0) |

`C` = `contracts/270-gitw-teg-130-sibling-dir.md`.

Счёт своей мерой, другой командой:
- `grep -cE '^(GREEN|RED) '`, уникальные имена, GREEN/RED по логам: repo — 52/52/52/0; model — 52/52/52/0;
  before и база — 52/52/36/16.
- AST `cases.py` (`ast.parse`, длина литеральных dict) → `{'CASES': 26, 'VARIANTS': 2}` = 52.
- `--stabs`: 20 строк `STAB`; строк с `CONTROL True NAMED_RED True HONEST_NEIGHBOR True` — 20. Заявленное «52/10/ЖИВЫХ 0» совпадает.
- Base-красное содержательно. `ls-tree-station-first-fail/both-layouts/contracts` на базе → rc 0, тег
  `frozen/contracts/172/1` опубликован при станционном FAIL. Это ровно опасность И2/И3, на OBJECT — rc 1.

## К-03 — смысл кода против И1–И4 (прочитан весь дифф и весь `judge_tag` `:59-155`)

- `:83` станционное чтение — прежнее. `:89-92`: `wait "$!"` берёт статус ребёнка process substitution.
  bash 5.2.21 сохраняет статус procsub, и `mapfile -d` (bash ≥ 4.4) уже был нижней границей файла.
  Ненулевой статус → `otkaz … "дерево под тегом не читается" "ls-tree $dir/ упал"`, `return 1`.
  Проектное чтение не выполняется, то есть ошибка станционного чтения кандидата не создаёт (И3).
  Честный rc 0 даёт прежний путь: все GREEN-клетки publish.
- `:101-105` — селектор, байт-в-байт равный хотфиксу `6c88ecc0c`
  (`git show 6c88ecc0c -- scripts/gitw_teg_130.sh`). Кандидат — непосредственная запись
  `^<dir>/<NNN>-[^/]+\.md$`. `ls-tree` без `-r` даёт только непосредственные записи; `dir`/`nnn` взяты из `GRAM`,
  то есть цифры и `contracts|plans`, без regex-метасимволов (И1). Чужой номер, `.md.bak`,
  `nested/<NNN>-…` и `unaided/` кандидатом не становятся — GREEN `sibling-*` ×8.
- `:106-112` — проектное чтение только при `_st_has=0`. Его ошибка — тот же класс с путём
  `.harness/$dir/` (И3), а не fallback.
- И2: при `_st_has=1` проектное чтение не делается вовсе, поэтому fallback невозможен при любом
  последующем n, blob или verdict. Draft-фильтр `:125-126` стоит ПОСЛЕ выбора и не изменён. GREEN:
  `station-priority`, `station-invalid-no-fallback`, `station-draft-priority` (n=0 после draft),
  `station-fail-no-fallback`.
- И4: вне hunk ничего не изменено (НЗ-2). Регресс 130 — 83/83 ×2.
- Подгонки под фикстуры нет: в диффе нет литералов `172`, `583`, `unaided`, `FIXTURE_`, `teg270`.
  Тексты отказа совпадают с литералами И3, которые оракул `worlds.py:148-151` строит сам.

## К-04 — свои мутации (одноразовый клон `tmp/mut` = OBJECT; `tmp/mut.py`, по одной; `tmp/mutrun.sh` — полный `B --repo .`, затем откат `git checkout`)

- M1 `whole-dir-empty` (селектор → прежний `[ "${#names[@]}" -eq 0 ]`) → rc 1, `FAILURES 8`. RED
  `sibling-product-dir`, `sibling-other-number`, `sibling-extension`, `sibling-nested-number` ×{contracts,plans},
  у всех `… под тегом файлов <dir>/<NNN>-*.md: 0`.
- M2 `no-project-wait` (снят `wait "$!"` у проектного чтения `:109-112`) → rc 1, `FAILURES 2`. RED
  `ls-tree-project-fail/contracts`, `ls-tree-project-fail/plans`: ошибка проглочена как «файлов 0».
- M3 `station-error-fallback` (ошибка станционного чтения → `names=()`, переход к проектной раскладке)
  → rc 1, `FAILURES 6`. RED `ls-tree-error` ×2: диагноз ушёл на `.harness/…`. RED
  `ls-tree-station-first-fail/{both-layouts,project-only}` ×2: rc 0, тег опубликован, на
  `both-layouts` — при станционном FAIL.
- M4 `selector-dotstar` (`[^/]+` → `.*`, остаток (а) Adv270a) → rc 0, `FAILURES 0`: не различён. См. К-07.

После каждой мутации `git -C tmp/mut status --short` пуст.

## К-05 — живая дверь (`tmp/live_door.py`, свой литеральный оракул, свой bare-origin, настоящие `hold`/`publish`)

Против `tmp/clean/scripts` (OBJECT):
- `sibling-dir`: проектный текст + `contracts/unaided/README.md` → `hold` rc 0; `publish` rc 0, stderr
  `To …/origin.git\n * [new tag] frozen/contracts/172/1 -> …`. Локально и на цели
  `refs/tags/frozen/contracts/172/1 a054cb009…` — тот же tag-object, hold снят. `ORACLE MATCH`.
- `sibling-dir-fault`: то же + PATH-shim, роняющий каждый `ls-tree` → rc 1, stderr ровно
  `gitw ТЕГ-ОТКАЗ: frozen/contracts/172/1: дерево под тегом не читается: ls-tree contracts/ упал`.
  Локально только `refs/frozen-hold/…` (hold сохранён), на цели тегов нет. `ORACLE MATCH`.
- `ctx-fault`: прямой `bash scripts/gitw -C <repo> push origin frozen/contracts/172/1` (путь CTX) при
  падающем `ls-tree` → rc 1, тот же диагноз, на цели тегов нет. `ORACLE MATCH`.
- `station-fail-fault`: станционный FAIL + проектный accept, падает только `ls-tree contracts/` → rc 1,
  станционный диагноз И3, тега нет. `ORACLE MATCH`.
- `empty-stem`: проектный текст + `contracts/172-.md` → rc 0, опубликован. `ORACLE MATCH`.

## К-06 — проводка и CI

- `ПРОВОДКА: - guard=scripts/gitw_teg_130.sh`: файл существует. Подключён крюком `scripts/gitw:113-116`
  (`bash "$t130" push "$CANON" "$REAL" "$T130_PSI" "${orig[@]}"`), это исполняемый путь живой двери (К-05).
- **Б-1.** `registry/ci-steps.tsv:388`. Ноги шага: `gen_ci_steps.sh --check`, shellcheck 0.11.0,
  `B --repo .`, `--model`, `--stabs`, `--catalog`, `--sintaksis` и последней
  `python3 -B fixtures/workshop_project/fast_sudja_slitaya_268/context.py`.
  `grep -c 'gitw_teg_sibling_dir_270/check_context.sh' registry/ci-steps.tsv` → `0` (rc 1).
  Нога 268 в клоне → rc 0 и печатает `SOURCE frozen/contracts/264/1 …`, `ЗОНА implementer: scripts/lib_fast_track.py`.
  Красного нет: в `tmp/mut` переворачиваю один hex в `gitw_teg_sibling_dir_270/context.json`
  (`tmp/ctxmut.py` → `FLIPPED abcb1d74f037`). Нога 270 `check_context.sh` → rc 2
  `NOT_IMPLEMENTED: FROZEN_CONTEXT_DRIFT`, нога шага (268) → rc 0. Нарушены «Правило CI» frozen 270/1
  (обязательная нога `check_context.sh`) и правило 6 устава: у ноги 268 нет пункта приёмки 270.
  `verify_ci_parity.sh` rc 0 этого не различает. Ловец — reviewer; исправляет orchestrator.
- Р-1: полный `check_provodka.sh` rc 1 одинаково на OBJECT и на базе. Причина: `guard_is_wired`
  (`scripts/check_provodka.sh:396-`) признаёт только `.githooks/`, `.github/workflows/`,
  `registry/ci-steps.tsv` и gate профиля, а подключение через `scripts/gitw` не признаёт. Done-предусловие
  orchestrator по критерию «полный check_provodka до done → rc0».

## К-07 — остаток (а) Adv270a: достижим ли опасный вход из `[^/]+` → `.*`

Нет, опасная публикация недостижима. Совет architect — С-2.
- Структурно. Для станционной раскладки счётчик n (`:127`) использует тот же regex
  `^${dir}/${nnn}-[^/]+\.md$` (`pre_re` пуст). Запись, выбранная мутантом и не выбранная OBJECT, по
  определению не матчит `[^/]+`, поэтому в n не входит. Если OBJECT кандидата не нашёл, мутант
  выбирает станционную раскладку с n=0 → rc 1 «файлов 0». Это ложный отказ, а не публикация. Мутант
  лишь расширяет множество станционных кандидатов, то есть делает fallback реже, и нарушить И2
  (запрет fallback) не может.
- Записи `ls-tree` без `-r` — непосредственные имена без `/`. Значит, разница `.*`/`[^/]+` — только
  пустая основа `<dir>/<NNN>-.md`.
- Исполнением. `empty-stem` на мутанте → rc 1 `под тегом файлов contracts/172-*.md: 0`, на базе тоже
  rc 1, на OBJECT — rc 0, опубликован. Это различающая клетка, которой нет в батарее.

## К-08 — паразитная сложность (норма 050), по каждому артефакту диффа

Пять ответов: (1) свойство, (2) состояние и его явность, (3) мест правки вместе, (4) глубина, (5) потребитель и повтор.
- Блок проверки статуса станционного чтения `:89-92`: (1) И3 «станционного всегда»; (2) нет, rc и stderr
  явные; (3) один файл; (4) 0 аргументов, одна ветвь; (5) клетки `ls-tree-error`,
  `ls-tree-station-first-fail/*` — ESSENTIAL.
- Селектор `_st_has` `:101-105`: (1) И1, «перенести селектор хотфикса»; (2) локальный флаг; (3) regex
  совпадает со счётчиком `:127` — 2 места. Слить их нельзя: селектор судит станционный префикс до
  выбора, счётчик — выбранный. Более простая форма, проходящая И1 и И2, не найдена;
  (5) клетки `sibling-*`, `station-*` — ESSENTIAL.
- Блок проверки проектного чтения `:109-112`: (1) И3 «проектного при отсутствии кандидата»; (2)–(4) как
  у станционного; (5) `ls-tree-project-fail` — ESSENTIAL. Два почти одинаковых блока: путь
  разный, и общий helper ради 4 строк не уменьшил бы интерфейс — не находка.
- Строка CI-шага: (1) «Правило CI»; (5) повторяет форму соседних шагов, но последняя нога чужая —
  дефект содержания (Б-1), а не сложность.
- Строка замера `150 150 0` и генерат `ci.yml`: (1) вес шага; (3) `ci.yml` — генерат — ESSENTIAL.

## К-09 — честность проверки

- Фикстуры и контракт автор реализации не менял (К-01). Оракул литерален и строится до субъекта:
  `worlds.py:124-156` ожидаемые rc/stderr/refs собирает из `cases.py` и путей мира, гард не читает.
- `--model`/`--stabs` исполняют `reference.materialize` (BASE + repair), а не OBJECT. OBJECT судит только
  `--repo .`. Поэтому мои мутации ставились на OBJECT и гонялись через `--repo .` (К-04).
- Красное предъявлено: база → 16 RED, ровно BEFORE_RED (К-02); M1–M3 красные (К-04).

## Карта классов

- Б-1 — БЛОК, класс «нарушение критерия контракта (Правило CI)», зона orchestrator, ловец reviewer.
- С-1 — СОВЕТ, устаревший комментарий, implementer.
- С-2 — СОВЕТ, недостающая клетка (ложный отказ, не публикация), architect.
- С-3 — СОВЕТ/вопрос точности И1 (подкаталог с именем точной формы: fail-closed отказ, как у базы и хотфикса), architect.
- Р-1 — ОСТАТОК orchestrator, done-предусловие `check_provodka` rc 0; на базе так же.
- Р-2 — ОСТАТОК orchestrator, CI-свидетельство на точном HEAD мной не наблюдалось.

## NOT_RUN

- Полный `RED_113_FULL=1` — запрещён заданием.
- Живой GitHub merge и CI-прогон на точном HEAD. Видел только метаданные `pr://a3ka/dev-harness/1867`
  (draft, 4 файла), SHA прогона и job ключа 270 не видел.
- `check_sdacha.sh . C --run` — не запускал, это нога orchestrator (pre_critic).
- `zamok_predmeta.sh --sudit` — запрещён заданием.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Rev270a` → rc 0, полный вывод:

```
reviewer	anthropic/claude-opus-5-5	allowed	Rev270a	b686c783c3a5086375863f1e5d0b66de5f578dd3
reviewer	anthropic/claude-opus-5-5	allowed	Rev270a	b686c783c3a5086375863f1e5d0b66de5f578dd3
```

## Предел результата

- Мои скрипты и логи лежат в `tmp/` этой копии (gitignored): `run1.sh`, `mut.py`, `mutrun.sh`,
  `live_door.py`, `live_door_tree.py`, `ctxmut.py`, `logs/*.log`.
- Поведение `wait "$!"` измерено на bash 5.2.21 и git 2.43.0. На bash < 4.4 файл неисполним и раньше
  (`mapfile -d`).
