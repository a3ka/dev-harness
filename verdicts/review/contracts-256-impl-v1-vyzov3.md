FAIL
OBJECT=ef56bf2d5f3ba40c24a3c35928af20f787f674a4
СУД: repo=dev-harness; предмет=256; фаза=реализация v1; роль=reviewer; вызов=3 (повтор исправления по 246); сессия=Reviewer256n; модель-план=anthropic/claude-opus-5-5; модель-факт=anthropic/claude-opus-5-5; SHA=ef56bf2d5f3ba40c24a3c35928af20f787f674a4; предыдущий=verdicts/review/contracts-256-impl-v1-vyzov2.md

## Решение

FAIL, блок Б1 (production, класс Б1 adversary вызов 3 закрыт не полностью). Корень со значением ровно `-` по-прежнему специальный случай: `arch187_abs_dir` (`scripts/check_architecture_contract.sh:300`) делает `cd -- "$dir"`, а для `cd` операнд `-` даже после `--` означает `cd "$OLDPWD"` с печатью каталога. Последствия:

- современный pin с `ARCHITECTURE_ROOT=-` или `.clone="-"` — rc2 с ложной причиной `ARCH_PIN: коммит … не разрешается`. Тот же клон в форме `./-` или абсолютной — rc0;
- legacy pin с `-` на main 3d764e652 был rc0, на OBJECT стал rc2. Это регресс старого ABI (И2), внесённый дельтой;
- `--repo -` при заданном `OLDPWD` — rc0 `ARCH_187A_SKIP` для проекта в режиме 187а. Старое поведение, но строку дельта переписала именно под этот класс.

Нарушены И1 («Значения путей … не специальные случаи») и И2, а также заявление SDACHA §Дельта «класс … с ведущим `-` закрыт». Исправление — одна строка `case $dir in /*) ;; *) dir="./$dir" ;; esac`: проба в копии зелёная на всех `-`-входах и на `B --repo .`. Все регрессии на OBJECT зелёные. Остальное — совет С6 и остаток В5 (тест). Подробности и чекбоксы — `.review/2026-12-15-2563.md` (status: ready).

Модель-план: `config/agent_models.json` → anthropic/claude-opus-5-5. Модель-факт: `bash scripts/models_actual.sh --tsv --bind --session Reviewer256n` → `reviewer	anthropic/claude-opus-5-5	allowed	Reviewer256n	ef56bf2d5f3ba40c24a3c35928af20f787f674a4` (строка напечатана дважды, общий rc команды 0).

Окружение: под каждый тяжёлый прогон свежий системный `TMPDIR=$(mktemp -d)`, `PYTHONDONTWRITEBYTECODE=1`, `VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck`. Прогоны шли последовательно, по одному. Пробы `minus.py`/`minus2.py` лежат в `/tmp/dev-harness-verify/rev256n/`, вне копии.

## Таблица

| Пункт | Итог | Доказательство (команда → rc, сырой вывод) |
|---|---|---|
| Кандидат | OBJECT = main 3d764e652 + 6 | `git rev-parse HEAD` = ef56bf2d5…; `git log --format='%h %an' 3d764e652..ef56bf2d5`: 3ac64eca9 architect, 3ccfdcf24 implementer, b75da96c3 architect, 266c0b74a architect, b4eab663f implementer, ef56bf2d5 architect. 3d764e652 — предок OBJECT и origin/main |
| Production-дельта: читаемость | приемлема | `git diff 3d764e652 ef56bf2d5 -- scripts/check_architecture_contract.sh`: два одинаковых блока разрешения корня (ENV, затем lock) свёрнуты в `arch187_root`; новая `arch187_abs_dir`; model_prepare работает через `root_abs`, а в тексте отказа печатает исходный `root`; trust_prepare и `--repo` переведены на `arch187_abs_dir`; к `cmp`/`ln`/`cd node_modules` добавлены `--`. `local` объявлены отдельно, поэтому rc подстановки не теряется. Режим `set -uo pipefail` без `-e` (`:1576`). Все `cd` в подшелле |
| Production-дельта: ловушки путей | **Б1** | Функция сама (`source <(sed -n '/^arch187_abs_dir()/,/^}/p' …)`): `-donor`, `--`, `a b`, `./lnk`→real, `deep/sub/../..` корректны; `missing`/пусто → rc1. Но `[-] rc=0 out=$'<p1>/old\n<p1>/old'` — это OLDPWD. Дверь (`minus2.py`) на OBJECT: `dash-root root='-'` → `RC 2 CHECK 0 … ARCH_PIN: коммит … не разрешается в клоне модели: -`; `./-` и абсолютная → `RC 0 CHECK 1 TRUST_FLAG True`. `dash-lock-clone` — то же. `legacy-dash-root`/`legacy-dash-lock-clone`/`legacy-dash-root-deps` с `-` → rc2. `product repo='-' OLDPWD=True` → `RC 0 CHECK 0 STDOUT 'ARCH_187A_SKIP: проект не в режиме 187а (repoId/пин модели)'` |
| Б1 — регресс против main | доказан | Скрипт 3d764e652 в копии (`git checkout 3d764e652 -- scripts/check_architecture_contract.sh`, sha256 f9564f3b38b2…): `legacy-dash-root root='-'` → `RC 0 CHECK 1 … ARCH_187A_OK`; `legacy-dash-lock-clone root='-'` → `RC 0 CHECK 1`; `dash-root root='-'` → `RC 2 ARCH_NOT_EVALUATED`; `product repo='-' OLDPWD=True` → `RC 0 ARCH_187A_SKIP`. Откат: `git checkout HEAD -- …`, `git diff --quiet HEAD` → CLEAN, sha256 fa8654634e3b… (= OBJECT) |
| Б1 — более простая форма | проходит приёмку | В копии добавил одну строку `case $dir in /*) ;; *) dir="./$dir" ;; esac` перед `cd`. `minus2.py`: 19/19 `RC 0 CHECK 1 … ARCH_187A_OK`, включая `-` для ENV, lock, legacy и `--repo` с `OLDPWD` и без. `B --repo .` → `CELLS 41 FAILURES 0` rc0. shellcheck — те же 3. Откат → CLEAN, sha256 fa8654634e3b… |
| Закрытый отказ / fail-open | донор: закрыт; продукт: открыт (старое поведение) | Для донора `-` все исходы rc2, check не зовётся, `SAME True TMP_LEFT []`. Для `--repo -` исход rc0 SKIP без check: отказ открытый. На main то же самое — не регресс, входит в Б1 как тот же корень дефекта |
| shellcheck 0.11.0 | те же 3, новых нет | OBJECT: `:203 SC2034`, `:1006 SC2020`, `:1573 SC2317` (rc1). main 3d764e652: `:198 SC2034`, `:952 SC2020`, `:1519 SC2317` (rc1). Сдвиг строк — от вставок |
| Контракт | не тронут | `git rev-parse 'frozen/contracts/256/1^{commit}'` = cd681ed6f55328ba573a8e61d8413c2235b458c7, предок OBJECT; `git diff --stat cd681ed6f ef56bf2d5 -- contracts/256-door-187a-approval-trust.md` пуст |
| Область правки | соблюдена | `git diff --name-only 3d764e652 ef56bf2d5`: `scripts/check_architecture_contract.sh` и 6 файлов `fixtures/workshop_project/approval_trust_256/` (SDACHA.md, build.py, evidence.json, evidence.txt, probe.py, source.json). Зоны frozen (`ЗОНА implementer: scripts/check_architecture_contract.sh`, `ЗОНА architect: contracts/256-… fixtures/workshop_project/approval_trust_256/`): production-файл менял только implementer (3ccfdcf24, b4eab663f), fixtures — только architect |
| Подгонка проверок | нет | Красные клетки architect (3ac64eca9, 266c0b74a) закоммичены ДО production implementer (3ccfdcf24, b4eab663f), evidence — после. Ожидания клеток задаются в `CELLS` и `world` до субъекта. Эквивалентность форм (`RELATIVE_PATH_EQUIVALENCE`) сравнивает полный rc/stdout/stderr, заменяя только заданный root. Пять новых стабов `build.LINKS` мутируют reference-модель семьи, а не production; у каждого честный сосед |
| `B --repo .` | rc0 | `CELLS 41 FAILURES 0`, все 41 `CELL … GREEN`, `TMP_LEFT []` везде (лог `/tmp/dev-harness-verify/rev256n/b-repo.log`). Первый прогон занял 1047 с, в конкуренции с параллельной батареей сессии; итоговые строки за него в выводе не видны, поэтому засчитан повтор (60 с) |
| `B --model` | rc0 | `CELLS 41 FAILURES 0` |
| `B --stabs` | rc0 | 16 строк `STAB … NAMED_RED True HONEST_NEIGHBOR True` (из них новые: trust-root-without-option-end, deps-cmp-without-option-end, deps-cmp-without-option-end-lock, deps-node-modules-without-option-end, repo-without-option-end), `STABS 16 ZHIVYH 0` |
| `B --catalog` / `--sintaksis` | rc0 / rc0 | `CELLS 41 STABS 16` / вывод пустой |
| `context.py` | rc0 | `FROZEN 231 SOURCES 142 INTERSECTIONS 338 MISSING 0 EXTRA 0` |
| `verify.py` | rc0 | context/catalog/sintaksis/model/stabs/production-after-implementation/spec/grammar/threat/precision/provodka-done/ceilings/chk235-local/sdacha — все `RC 0 EXPECTED 0`, `AUTHOR_FAILURES []` (1005 с). Перегенерированный evidence отличался от закоммиченного путями копии и stderr sdacha: `ПРЕДУПРЕЖДЕНИЕ: паритет CI красен (verify_ci_parity.sh rc 1) …` (предупреждение, rc sdacha 0). Откат: `git checkout HEAD -- evidence.*` |
| `check_sdacha --run` | rc0 | `SDACHA_TIMEOUT_SEK=1800 SDACHA_BUDZHET_SEK=2700` → `СДАЧА: лист зелёный (двери=13 карта=17/17 дельта=21)` rc0 (525 с) |
| Сохранение 187 | rc0 | `bash fixtures/workshop_project/architecture_process_187/red_architecture_process_187.sh --repo .` → `CELLS=161 STABS=0 FAILURES=0` (398 с) |
| Сохранение 226 | rc0 | `bash fixtures/workshop_project/arch_door_profile_key_226/red_arch_door_profile_key_226.sh --repo .` → `KLETKI 954 KRASNYH 0 SVJAZI 0 ZHIVYH 0` (126 с) |
| `gen_ci_steps.sh --check` | rc0 | вывод пустой, `rc=0` |
| В5 (остаток adversary, ловец reviewer) | ОСТАТОК теста, не блок | Честная диагностика root не теряет: `minus.py` `dash-root-deps-mismatch`/`dash-root-deps-no-modules` в формах абсолютной, `-donor`, `./-donor` и `deps-mismatch-absolute` → `…: <root как задан>; npm ci …`, `ROOT_IN_STDERR=True`. Обязательства «путь в тексте» в контракте нет («собственный rc/причину» соблюдено). Единственная достижимая потеря пути — `NOT_IMPLEMENTED: корень проекта не найден:` (С6, старое поведение) |
| `.review/` по 256 | 2561, 2562 — done; новый 2563 — ready | В `.review/2026-12-14-2561.md` и `.review/2026-12-14-2562.md` стоит `status: done`. Других файлов с `subject`/`contract` по 256 нет (grep `^(subject|contract): .*(contracts/256|256 дверь)`). Новый `.review/2026-12-15-2563.md` — status: ready (Б1, С6, В5) |

## Находки этого вызова

| ID | Класс | Место | Суть |
|---|---|---|---|
| Б1 | БЛОК, production (implementer; клетка до исправления — architect) | `scripts/check_architecture_contract.sh:300` (вызовы `:343`, `:784`, `:1602`) | `cd -- -` — это OLDPWD. Корень `-` даёт rc2 с ложной причиной (современный pin), регресс rc0→rc2 у legacy-pin и rc0 SKIP при `--repo -`. Нарушены И1/И2 и заявление SDACHA. Простая форма — префикс `./` у относительного операнда |
| С6 | совет, production | `:1602-1604` | Текст `корень проекта не найден:` печатает пустую строку: присваивание выполняется до `||`. Старое поведение, не регресс |
| В5/С5 | ОСТАТОК теста (testFinding=residual), очередь architect | `probe.py:observe` | Нет предиката «stderr содержит исходный root». Честный код root печатает |

## Остатки с ловцами (192)

- ОСТАТОК: НЕ ЗАЩИЩАЕТ п.1 (компрометация Git/Node/PATH/кода pin, доверенный lock) — не укусил. Дельта меняет только разбор значения корня (`arch187_root`, `arch187_abs_dir`), `--` у `cmp`/`ln`/`cd`.
- ОСТАТОК: НЕ ЗАЩИЩАЕТ п.2 (ложь издателя, семантика модели) — не укусил: канал доверия дельта не трогает.
- ОСТАТОК: НЕ ЗАЩИЩАЕТ п.3 (вредоносный субъект, знающий fixture; same-uid TOCTOU) — не укусил. Подмена каталога между `cd`/`pwd -P` и `git -C` равносильна подмене клона. Б1 к этой границе не относится: это детерминированный разбор значения, а не гонка.
- Остатки прошлых вызовов (С1, С2, С4, К-10) записаны в SDACHA §«Остатки с ловцами», дельта их не меняет.

## Проводка, сложность, сверки

ПРОВОДКА: guard — `scripts/check_architecture_contract.sh`, барьер самого предмета. Каналы прежние, дельта их не меняет.

Паразитная сложность (050):
- `arch187_root` (production). (1) И1: один порядок источников корня (ENV, затем lock) для model и trust. (2) Состояния нет, значение возвращается через stdout. (3) Раньше две копии, теперь одна — число файлов на правку уменьшилось. (4) Интерфейс из одного аргумента. (5) Потребители — обе prepare. ESSENTIAL.
- `arch187_abs_dir` (production). (1) И1/И5: один смысл пути у всех форм. (2) Состояния нет, отказ — rc≠0. (3) 1 файл. (4) Мелкая функция с тремя потребителями. (5) Потребители — model_prepare, trust_prepare, `--repo`. ESSENTIAL, но несёт Б1.
- Ветка `[ -z "$root_abs" ]` в model_prepare с тем же текстом, что у отказа git. (1) Закрытый отказ при неразрешимом каталоге. (2)–(5) без нового интерфейса. ESSENTIAL.
- `--` у `cmp`/`ln`/`cd node_modules` при уже абсолютных путях. По мутациям adversary они избыточны: defense in depth, новых состояний нет. Совет, не находка.
- Клетки dash-*/legacy-dash-* (одна семья) и 5 новых стабов `build.LINKS`. (1) И1 и закрытие Б1 adversary. (2) Временный мир под TMPDIR, явный. (3) probe/build/source.json — как у прежних клеток. (4) Каталог 20→41 клеток, 11→16 стабов при новом классе. (5) Потребители — `B --repo/--model/--stabs` и CI-шаг семьи. ESSENTIAL. Значения `-` нет ни в одной клетке (см. Б1).

СВЕРКА-СТАНДАРТОВ: н/п — AGENTS.md станции не объявляет docs/ARCHITECTURE.md / docs/CODING-STANDARDS.md (как в vyzov2).
СВЕРКА-АРХИТЕКТУРЫ: в контракте `АРХИТЕКТУРА: н/п` (станционная дверь). Размещение — один production-файл в зоне implementer. Зависимости — только закреплённый модуль модели. Писатели, операции и `bindings.json` н/п. Долг не расширен. Diff модели нет, L2/L3 не затронуты.
sourceCanon не объявлен (996 н/п).

## NOT_RUN

- Сеть: CI, PR и origin не проверял, push не делал.
- Продуктовые репозитории и живой `merge_architecture_pr.sh`: 252 в дельте не менялся.
- `B --pinned <kit24>` на настоящей модели не запускал. Б1 доказан на синтетическом мире, а real-pin прогон в этот вызов не входил.
- Достижимость `ARCHITECTURE_ROOT=-` / `--repo -` у штатных вызывающих двери (они передают `.` или абсолютный путь) не устанавливал. Блок основан на И1 («значения путей не специальные случаи») и на прецеденте Б1 adversary (вызов 3) для того же класса.
