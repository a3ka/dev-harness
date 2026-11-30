FAIL
OBJECT=3b197a5eefd08c14985a4c99b9fab6a4f477280b
СУД: репо=dev-harness; предмет=223; фаза=реализация; роль=reviewer; вызов=2 (scoped; ремонт census по арбитражу 0976a866c; блок Adv4 a33374309 закрыт без адверсария по R-0347; critic вызова 5 accept 419e9494a); сессия=Rev223b

# Reviewer 223 — ремонт census, вызов 2 (scoped)

**БЛОКИРУЕТ: 1 (Б-1).** **СОВЕТ: 1 (С-1).** Находки с чекбоксами лежат в `.review/2026-11-30-2232.md` (`status: ready`).

- **Б-1 (блок, architect, К-08/К-09).** Клетка `numeric-highest-frozen` не различает порядок по ширине строки версии. Затронуты три мутанта:
  - R11: `int(v) > tags[n][0]` → `len(v) > len(str(tags[n][0]))`;
  - R15: то же с `>=`;
  - R10: `max(v, str(tags[n][0]), key=len) == v`.

  На всех трёх батарея даёт rc 2 `CONTEXT_VERSION_MUTATION_ANCHOR`, а клетка на мутанте зелёная. На реальных refs OBJECT R11 даёт census 73 вместо 75: две frozen-декларации (008, 021) потеряны, источники переезжают на `/1`. На достижимом мире `002/1…7` + `002/8` честный код даёт rc 1, а R11 — rc 0.
- **С-1 (совет, architect, К-15).** Строка счёта `CONTEXT KLETKI 8 STABY 12 EKVIVALENTY 3 ZHIVYH 0` задана литералом, а не посчитана.

Блок Adv4 (`a33374309`: усечение `int(v[-2:])`) **закрыт**. Это проверено моими мутациями по слову владельца R-0347: все три усечения и все строковые порядки, названные в задании, краснят `numeric-highest-frozen` предметным rc 1.

## Среда

- pwd: `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/t2a5ffd1a2/m`.
- `git switch -C wip/223/reviewer 3b197a5eefd08c14985a4c99b9fab6a4f477280b && git rev-parse HEAD` → rc 0, `3b197a5eefd08c14985a4c99b9fab6a4f477280b`.
- Эксперименты шли в одноразовых клонах `git clone --no-hardlinks` внутри копии: `tmp/rev223b-{A,B,C,D,E,F}`, у каждого свой `.git`. TMPDIR для каждого — отдельный `tmp/rev223b-t*` вне клона.
- Refs и файлы копии не менялись. Клоны и scratch-скрипты удалены перед коммитом.

## Область правки

`git diff --name-only 123b525d7 3b197a5ee`:

```
fixtures/workshop_project/arch_ci_review_223/SDACHA.md
fixtures/workshop_project/arch_ci_review_223/context.py
fixtures/workshop_project/arch_ci_review_223/context_freeze.py
fixtures/workshop_project/arch_ci_review_223/context_world.py
verdicts/adversary/contracts-223-impl-v1.md
verdicts/critic/contracts-223-v1.md
```

- Файлы вердиктов внесены коммитами судей под их собственными identity: `61bd7d0b5`/`d374a6a1e` critic, `73f0328f3`/`a33374309` adversary.
- Все коммиты architect — `46dd72f80`, `867aaad71`, `0f452dcf7`, `97d878712`, `3b197a5ee` — `architect|architect@dev-harness.local|architect` и трогают только `fixtures/workshop_project/arch_ci_review_223/`. Проверено через `git log --format='%h %an|%ae|%cn' 123b525d7..3b197a5ee -- fixtures/`.
- `git diff --stat 123b525d7 3b197a5ee -- scripts/ registry/ .github/ model/ contracts/ verdicts/` затрагивает только два файла вердиктов судей: production, реестр, CI и model пусты.
- `git diff --exit-code frozen/contracts/223/1 3b197a5ee -- contracts/223-arch-ci-review.md` → rc 0.
- Дельта последних правок (`git diff --stat 867aaad71 3b197a5ee`): `SDACHA.md`, `context_freeze.py` и вердикт adversary.
- Вне зоны правок нет.

## Стена RC (собственные прогоны на OBJECT, все 384 тега `frozen/contracts/*`)

| Команда | Сырой rc | Наблюдение |
|---|---:|---|
| `python3 -B fixtures/workshop_project/arch_ci_review_223/context.py` (клон A) | 0 | `ДЕКЛАРАЦИИ 75`. sha256 отсортированных строк `ПЕРЕСЕЧЕНИЕ` совпадает с frozen 223/1: `e7afb6a7…03e1` = `e7afb6a7…03e1` |
| `… context.py --live` | 1 | `ДЕКЛАРАЦИИ 76`, `RuntimeError: CONTRACT_OVERLAPS_INCOMPLETE` (231) |
| `python3 -B fixtures/workshop_project/arch_ci_review_223/context_freeze.py` | 0 | `CONTEXT KLETKI 8 STABY 12 EKVIVALENTY 3 ZHIVYH 0`; `numeric-highest-frozen rc=1 expected=1 SOURCE=frozen/contracts/000/1000` |
| `bash scripts/run_ci_lane.sh check:arch-ci-review-223-family-selftest` (клон B) | 0 | `RC=0 SEC=309`. REPO/MODEL `KLETKI 51 KRASNYH 0`, `ZHIVYH 0 SVJAZI 55`, census `8/12/3/0`, `KLETKI 51 STABY 15 EKVIVALENTY 4 SVJAZI 55`, `SINTAKSIS 20 SHELLCHECK 2` |
| `SDACHA_TIMEOUT_SEK=1200 SDACHA_BUDZHET_SEK=3000 VALIDATE_STD_SHELLCHECK=… VALIDATE_STD_PYTHON=/usr/bin/python3 bash scripts/check_sdacha.sh . contracts/223-arch-ci-review.md --run` (клон C) | 0 | `СДАЧА: лист зелёный (двери=10 карта=17/17 дельта=7)`, `RC=0 SEC=621` |

Счёт census проверен моей мерой по строкам вывода, а не по итоговой строке:
- 8 клеток: before-freeze, missing-snapshot, own-frozen, own-highest-frozen, equal-date-annotated, later-date-annotated, numeric-highest-frozen, own-highest-in-snapshot;
- 12 стабов: 10 строк с меткой `RED` плюс self-included и only-first-self-excluded;
- 3 эквивалента: boundary, numeric-version, literal-equality.

Совпадает с литералом. Литерал при этом не вычисляется — это С-1.

## Мутации самому (по одной, клон A, затем `python3 -B …/context_freeze.py`; файлы восстанавливались, после серии `git status --porcelain` пуст)

Справа указан также прямой `context.py` на реальных refs.

| # | Мутация | rc батареи | Клетка / отказ | прямой context.py |
|---|---|---:|---|---|
| R01 | хранение `int(v)` → `int(v[-1:])` | 1 | `CONTEXT numeric-highest-frozen RED rc=0` | 0, 75 |
| R02 | → `int(v[-2:])` (блок Adv4) | 1 | `numeric-highest-frozen RED rc=0` | 0, 75 |
| R03 | → `int(v[-3:])` | 1 | `numeric-highest-frozen RED rc=0` | 0, 75 |
| R04 | сравнение → `v > str(tags[n][0])` (блок Adv3) | 1 | `numeric-highest-frozen RED rc=0` | 0, 75 |
| R05 | → `v.zfill(2) > str(tags[n][0]).zfill(2)` | 1 | `numeric-highest-frozen RED rc=0` | 0, 75 |
| R06 | `int(v)` → `len(v)` (оба места) | 1 | `numeric-highest-frozen RED rc=0` | 0, **73** |
| R07 | helper `int(created) > snapshot` → `>=` (даты) | 1 | `CONTEXT equal-date-annotated RED rc=0` | 0, 75 |
| R08 | helper: якорь → дата высшей собственной версии (дословный highest-own-version-anchor) | 1 | `CONTEXT own-highest-frozen RED rc=1`, `CONTRACT_OVERLAPS_INCOMPLETE` | 0, 75 |
| R09 | сравнение → `sorted([v, str(tags[n][0])], key=str)[-1] == v` | 1 | `numeric-highest-frozen RED rc=0` | 0, 75 |
| R10 | → `max(v, str(tags[n][0]), key=len) == v` | **2** | клетка зелёная (`rc=1 expected=1`), затем `CONTEXT_VERSION_MUTATION_ANCHOR` → **Б-1** | 0, 75 |
| R11 | → `len(v) > len(str(tags[n][0]))` | **2** | клетка зелёная, затем якорь → **Б-1** | 0, **73** |
| R12 | первая цифра: `int(v)` → `int(v[0])` | 1 | `numeric-highest-frozen RED rc=0` | 0, 75 |
| R13 | префикс `int(v[:2])` | 1 | `numeric-highest-frozen RED rc=0` | 0, 75 |
| R14 | префикс `int(v[:3])` | 1 | `numeric-highest-frozen RED rc=0` | 0, 75 |
| R15 | → `len(v) >= len(str(tags[n][0]))` | **2** | клетка зелёная, затем якорь → **Б-1** | 0, 75 |
| R16 | последний побеждает (`True`) | 1 | `numeric-highest-frozen RED rc=0` | 0, 75 |
| R17 | первый побеждает (`False`) | 1 | `numeric-highest-frozen RED rc=0` | 0, 73 |
| R18 | ведущие нули срезаны, лексически: `v.lstrip('0') > str(…)` | 1 | `numeric-highest-frozen RED rc=0` | 0, 75 |
| R19 | хранение `int(v[-4:])` | 2 | якорь; k=4 ≥ d=4 — вне объявленной границы, не находка | 0, 75 |
| R20 | `int(v) >= tags[n][0]` | 2 | якорь; различает только равные числа (`/0009` и `/9`), порядок написаний одного числа обещанием не задан — эквивалент, не находка | 0, 75 |
| R21 | минимум `int(v) < tags[n][0]` | 1 | `numeric-highest-frozen RED rc=0` | 0, 73 |

R01–R09, R12–R14, R16–R18 и R21 дают предметный rc 1 названной клетки ДО статических якорей: не rc 2 якоря и не отказ среды.

### Б-1 — воспроизведение

- **Реальные refs (клон A), прямая дверь.** Честный код: rc 0, 75. R11: rc 0, 73.
  - Источники переезжают на `/1`: `002/7→002/1`, `003/6→003/1`, `005/2→005/1`, `016/4→016/1`, `027/3→027/1` и далее.
  - Потеряны `ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 008 …` и `… — 021 …`.
- **Мир W3a (клон F).** Реальные `002/1…7` плюс настоящий annotated `002/8` с датой 946684800. Его коммит добавляет `ЗОНА implementer: scripts/done_contract.sh`. Ожидание задано до CLI: высшая версия `/8`.

  ```
  W3a honest | rc=1 ['ДЕКЛАРАЦИИ 76'] source002=['frozen/contracts/002/8'] incomplete=True
  W3a R11 len(v) > len(str(cur)) | rc=0 ['ДЕКЛАРАЦИИ 73'] source002=['frozen/contracts/002/1'] incomplete=False
  ```

- **Мир W3b.** Вместо `/8` взят `002/09` с той же зоной.

  ```
  W3b honest | rc=1 ['ДЕКЛАРАЦИИ 76'] source002=['frozen/contracts/002/09'] incomplete=True
  W3b R10 max(key=len) tie->new | rc=0 ['ДЕКЛАРАЦИИ 75'] source002=['frozen/contracts/002/7'] incomplete=False
  W3b R15 len(v) >= len(str(cur)) | rc=0 ['ДЕКЛАРАЦИИ 75'] source002=['frozen/contracts/002/7'] incomplete=False
  ```

- **Батарея на R10/R11/R15.** Строка `CONTEXT numeric-highest-frozen rc=1 expected=1 SOURCE=frozen/contracts/000/1000` показывает, что мутант выбрал `/1000` верно. Затем идёт `NOT_IMPLEMENTED: CONTEXT223: CONTEXT_VERSION_MUTATION_ANCHOR`, rc 2.
  - Причина: в порядке refname `0009, 10, 100, 1000, 9, 99` строка `/0009` хранится как 9 (ширина 1), и каждая более широкая версия по очереди заменяет текущую. Конкурента равной ширины, где большая версия идёт не первой, в мире нет.
  - На реальных refs `002/1…7` такие конкуренты есть, но реальные миры батареи реконструируют только высшую версию номера.
- **Почему это блок, а не совет.**
  - Обход воспроизведён на достижимом Git-состоянии, в том числе на самих refs OBJECT.
  - Операция — замена существующего числового сравнения, тот же класс, что лексические блоки Adv3/Adv4.
  - Стаб `version-width-max` и комментарий клетки («Width alone must not choose /0009») показывают, что ширинный порядок автор сам считал покрываемым.
  - SDACHA §Остаточные риски: установленные обходы числового выбора «НЕ принимаются остатком и должны быть закрыты до accept».
- **Простая форма.** Привязку выбирает architect, Н-39. В мире `000` нужны:
  - конкурент равной ширины с отличающейся зоной, где высшая версия идёт не первой (форма реальных `/1…/7`);
  - ведущий ноль выше более поздней канонической записи той же ширины (`/09` против `/7`).

  R10, R11 и R15 должны краснить `numeric-highest-frozen` предметным rc 1.

### Честность границы SDACHA §Architect223l

Строка `Honest-граница` (SDACHA.md:408):
- усечение до k цифр различимо только при версии длиннее k и различающем конкуренте;
- мир с d=4 различает k=1,2,3;
- k ≥ 4 не различается;
- «не доказывает «любой не-числовой порядок»».

Граница честна и не заявляет «любой порядок»: R19 (k=4) стоит ровно за ней. Мои мутанты R01–R03 и R13/R14 её подтверждают.

Выбор стабов я пересчитал независимой симуляцией того же цикла по порядку refname:
- оба лексических, три усечения и `string-pad-two` → `/99`;
- `version-width-max` → `/0009`;
- честный → `/1000`.

Это совпадает с прозой §Architect223l. Б-1 честности границы не опровергает. Б-1 — установленный обход за её пределами. Ловцом таких обходов SDACHA называет reviewer дельты, и этот ловец сработал.

## Подгонка (п. 4)

- **Мутанты и проверяемый код — один и тот же код.** Стабы строятся `source.replace(...)` от `(HERE / 'context.py').read_text()`, клетки исполняют тот же `source`/`helper`. Моя внешняя правка `context.py` меняет и честный прогон, и базу стабов.
- **Ожидание задано независимо от кода:**
  - 75 строк взяты из `git show frozen/contracts/223/1^{commit}:contracts/223-arch-ci-review.md` до вызова CLI;
  - дополнительная декларация — литерал;
  - источник `/1000` взят из `git rev-parse` plumbing.

  Селектор `latest` в `context_freeze.py` реконструирует только чужие исходные blob'ы. Оракулом синтетического `000` он не служит.
- **Именованные мутанты на ДРУГОМ входе (W2, клон D).** Реальный контракт 002 и настоящие annotated `002/00001`, `002/08`, `002/99` (исходный текст) и `002/1050` (с пересекающейся зоной). Ожидание задано до CLI: `/1050`.

  ```
  W2 honest | rc=1 ['ДЕКЛАРАЦИИ 76'] source002=['frozen/contracts/002/1050'] source_is_1050=True incomplete=True
  W2 R01 store int(v[-1:]) | rc=0 ['ДЕКЛАРАЦИИ 75'] source002=['frozen/contracts/002/99'] …
  W2 R02 store int(v[-2:]) | rc=0 ['ДЕКЛАРАЦИИ 75'] source002=['frozen/contracts/002/99'] …
  W2 R03 store int(v[-3:]) | rc=0 ['ДЕКЛАРАЦИИ 75'] source002=['frozen/contracts/002/99'] …
  W2 R04 cmp v > str(cur) | rc=0 ['ДЕКЛАРАЦИИ 75'] source002=['frozen/contracts/002/99'] …
  W2 R04b cmp max(v,str(cur))==v | rc=0 ['ДЕКЛАРАЦИИ 75'] source002=['frozen/contracts/002/99'] …
  W2 R05 cmp zfill(2) | rc=0 ['ДЕКЛАРАЦИИ 75'] source002=['frozen/contracts/002/99'] …
  W2 R06 int(v)->len(v) both | rc=0 ['ДЕКЛАРАЦИИ 73'] source002=['frozen/contracts/002/00001'] …
  W2 EQ numeric max | rc=1 ['ДЕКЛАРАЦИИ 76'] source002=['frozen/contracts/002/1050'] source_is_1050=True incomplete=True
  ```

  Все семь именованных стабов ошибаются на входе, не подобранном под них. Честный код и эквивалент правы. Подгонки нет.
- **`ZHIVYH 0`.** Это литерал, который печатается только после прохождения всех проверок: любая непойманная связь даёт `return 1` раньше. Само по себе это не самоподтверждение. Числа счёта не вычисляются — С-1.

## CI и чистый клон (п. 5)

- **Workflow.** `.github/workflows/ci.yml`: job `ci`, matrix `l5` — ключ `check:arch-ci-review-223-family-selftest` первым (`:280`), checkout с `fetch-depth: 0` и `fetch-tags: true` (`:290–291`).
- **Клон E без тегов.** `git clone --no-hardlinks --no-tags`: `tags=0`, `context.py` → rc 2, `NOT_IMPLEMENTED: CONTEXT223: MISSING_SNAPSHOT_TAG frozen/contracts/223/1`.
- **После `git fetch --tags origin`.** 384 тега, `context.py` → rc 0, `ДЕКЛАРАЦИИ 75`.
- **Поздние теги в census не входят.** В копии есть теги позже 223/1 (1795689140): 228/1, 140/6, 229/1, 215/2, 227/2, 228/2, 232/1, 201/2, 224/2, 231/1, 140/7. Тега 236 в копии нет. Ни один источник census не имеет `creatordate` > 223/1 (`sources_after_223_1=0`); 201 и 224 взяты в версии `/1`.
- **Синтетический будущий тег.** В клоне E создан annotated `frozen/contracts/236/1` с текущей датой 1796057533 и `ЗОНА implementer: scripts/done_contract.sh`.
  - default: rc 0, 75;
  - `--live`: rc 1, 77 (231 и 236), `CONTRACT_OVERLAPS_INCOMPLETE`;
  - `context_freeze.py` с этим тегом: rc 0, `8/12/3/0`.
- **Полный CI-ключ.** Прогон в клоне B со всеми поздними тегами: rc 0. Census не зависит от тегов, опубликованных после 223/1. [INFERENCE] После ленда это снимает красный l5 на main, если CI main получает те же теги; сам прогон GitHub CI я не наблюдал.

## Остаточный риск и сверка с арбитражем 0976a866c

- **Б-1 арбитража** — исполнено:
  - дверь `context.py` без аргументов (SDACHA:20, :32) даёт исторический census, rc 0, 75;
  - общий фильтр `context_world.frozen_refs` используется в `context.py` и `context_freeze.py`: дата → затем максимум;
  - без якоря rc 2 NOT_IMPLEMENTED;
  - `--live` и `--write` сохранены (`--write` исполняется в мире клетки later-date);
  - оракул снимается из frozen до CLI.

  Пункт 2 («высшая числовая версия») не закрыт для ширинного порядка — Б-1 этого вердикта.
- **Б-2 арбитража** — исполнено: настоящий annotated-тег на равной секунде, мутант `>=` назван клеткой `equal-date-annotated` (R07 rc 1), +1 секунда исключается.
- **Без v+1 текста 223.** Frozen-текст не тронут (rc 0 выше). Строк `РАЗРЕШИЛ-ВЛАДЕЛЕЦ` в дельте нет.
- **Ловцы.** adversary, reviewer и CI названы в SDACHA §Остаточные риски и ловцы (SDACHA.md:301–309). Постоянная проводка отнесена к 236, готовность 236 не заявлена: «её реализация и готовность здесь НЕ утверждаются».

ОСТАТОК: К-16 — укусил, не блок: остаток принят арбитражем. В клоне E после `git tag -d frozen/contracts/224/1` прямая `context.py` → rc 0, `ДЕКЛАРАЦИИ 74`, а `context_freeze.py` → rc 1 `CONTEXT before-freeze RED rc=0`. После `git update-ref` ref восстановлен, census снова 75. Место в диффе — `context_world.py` (состав refs как вход).
ОСТАТОК: К-03 — не укусил: production `scripts/done_contract.sh` дельтой не тронут, `git diff 123b525d7 3b197a5ee -- scripts/` пуст.
ОСТАТОК: К-13 — не укусил: подмены Git/PATH/API дельта не вводит, помощник вызывает `git` по имени, как и прежде.

## Сверки

СВЕРКА-СТАНДАРТОВ: н/п — `AGENTS.md` станции не объявляет `docs/ARCHITECTURE.md`/`docs/CODING-STANDARDS.md` (`grep -cE 'ARCHITECTURE.md|CODING-STANDARDS' AGENTS.md` = 0).

СВЕРКА-АРХИТЕКТУРЫ: н/п по модели 188 — frozen 223:7 «АРХИТЕКТУРА: н/п — станционный механизм». По существу:
- размещение: только семья `arch_ci_review_223/`;
- новых зависимостей нет, только stdlib и `git`;
- писатели: `--write` пишет рабочий контракт, как прежде; остальное только читает;
- `bindings.json` не тронут;
- долг не расширен;
- уровень diff модели — L0.

sourceCanon в `harness.project.json` не объявлен.

ПАРАЗИТНАЯ СЛОЖНОСТЬ (050):
- **`context_world.py`** (24 строки, новый) — ESSENTIAL.
  1. Арбитраж Б-1 п. 3: один источник отбора для `context.py` и `context_freeze.py`.
  2. Состояния нет: на входе `root`, `subject`, `live`, на выходе список refs; отказ — исключение `MISSING_SNAPSHOT_TAG`, видимое в rc 2.
  3. При смене правила отбора меняется 1 файл; без помощника было бы 2.
  4. Интерфейс — 3 аргумента, флагов и env нет; модуль глубокий.
  5. Потребители — `context.py` и `context_freeze.py` (CI `--catalog`). Грамматику не повторяет.
- **`context_freeze.py`** (273 строки, раздут ремонтом) — ESSENTIAL.
  1. Арбитраж Б-1/Б-2 и К-08: клетки времени, якоря и версий с независимым оракулом.
  2. Состояние — временные Git-миры в `ROOT/tmp/context223-*`, явные в выводе, удаляются через `TemporaryDirectory`.
  3. При правке выбора версий меняются `context.py` и `context_freeze.py`, как и до дельты.
  4. Флагов и env нет, rc 0/1/2.
  5. Потребитель — `probe.py:350` (`--catalog` в CI-ключе 223) и SDACHA К-08.

  Более простая форма той же приёмки не видна: каждая клетка исполняется хотя бы одним мутантом таблицы выше. Литерал счёта — совет С-1, не ACCIDENTAL-блок: свойство, которого не хватает, — вычисленный счёт.
- **Флаг `--live` в `context.py`** — ESSENTIAL. Арбитраж Б-1 п. 5 требует сохранить живой режим. Наблюдаемое поведение: rc 1, 76.

Проверку после исправления назначаю main-агенту:
- `python3 -B fixtures/workshop_project/arch_ci_review_223/context_freeze.py` на исправленном OBJECT и внешние мутанты R10/R11/R15 из этой таблицы — каждый обязан дать предметный rc 1 `numeric-highest-frozen`;
- регресс R01–R09, R12–R14, R16–R18, R21;
- `bash scripts/run_ci_lane.sh check:arch-ci-review-223-family-selftest`;
- `check_sdacha.sh --run`.

## Сохранённый вердикт вызова 1 (полностью)

accept
OBJECT=c1a83c1ad4acf7b4fb2c69f4a505202232cf8c37
СУД: репо=dev-harness; предмет=223; фаза=реализация; роль=reviewer; вызов=1 (полный); сессия=c907157c/Rev223; модель-факт=anthropic/claude-opus-5-5 (метаданные станции, поле Model); автор Impl223 — implementer (MiniMax); Architect223c; предыдущие адверсарные: archive/223/adversary-v1-fail-3deff003a, archive/223/adversary-v2-accept-437a65794

# Reviewer 223 — ARCH_CI v2: `.review/**` как служебный путь подъёма SHA*, реализация, вызов 1

**БЛОКИРУЕТ: нет.**

**СОВЕТ: 3** — файл `.review/2026-11-26-2231.md` (`status: ready`):

- С-1 (architect после done, К-08). Мутант `.[Hh]arness/*|.[Rr]eview/*` проходит батарею 47/0, а на мире `.Review/x.md` даёт ложный done. Честная production такой мир отвергает (rc 1).
- С-2 (architect после done, К-08). Сужение `.review/[!.]*` проходит батарею 47/0. Направление — ложный отказ (fail-closed), вреда для авторизации нет.
- С-3 (implementer). Комментарий `scripts/done_contract.sh:531–533` всё ещё говорит «только `.harness/**`».

Перепроверил ВСЁ: область правки, сырой вывод, не переписаны ли проверки под код.

Production `scripts/done_contract.sh` честна. Все прогоны ниже шли в чистом клоне с origin на OBJECT. Теги `frozen/contracts/223/1` (`28b91abd6`) и `228/1` (`da59335ba`) подтянуты. Рабочий каталог — `$PWD/tmp/clone-rev223`, `TMPDIR=$PWD/tmp/scratch-rev223`, shellcheck пинован 0.11.0.

## Область правки

Merge-base: `bcd1de3876bbf13fd6612fd1d3b1df1516a2b94c` (origin/main сейчас `568f0ea63`).

```
$ git diff --name-status bcd1de387 c1a83c1ad
M	.github/workflows/ci.yml
M	fixtures/workshop_project/arch_ci_review_223/SDACHA.md
M	fixtures/workshop_project/arch_ci_review_223/context.py
A	fixtures/workshop_project/arch_ci_review_223/context_freeze.py
M	fixtures/workshop_project/arch_ci_review_223/probe.py
M	registry/ci-steps.tsv
M	registry/ci-zamery.tsv
M	scripts/done_contract.sh
A	verdicts/adversary/contracts-223-impl-v1.md
$ git log --format='%h %an %cn %s' bcd1de387..c1a83c1ad
c1a83c1ad orchestrator orchestrator orchestrator: CI-шаг 223 с --sintaksis (curl shellcheck 0.11.0 …; блок Adv223 К-04)
7fd0c01e9 architect orchestrator 223: exclude own frozen subject from overlap census; lock with catalog regression
13ef31882 adversary orchestrator adversary 223: verdict on ARCH_CI and acceptance wiring
e864b784f orchestrator orchestrator orchestrator: CI-шаг батареи 223 (…--repo/--model/--stabs/--catalog…)
880021340 implementer orchestrator implementer 223: ARCH_CI — служебный хвост .harness/** и .review/**
```

ЗОНА frozen 223/1 (`git show frozen/contracts/223/1^{commit}:contracts/223-arch-ci-review.md | grep '^ЗОНА'`): implementer — `scripts/done_contract.sh`; architect — контракт и `arch_ci_review_223/`; orchestrator — `registry/ci-steps.tsv registry/ci-zamery.tsv .github/workflows/ci.yml`; adversary — `verdicts/adversary/`.

Сверка по авторам:
- implementer `880021340` → только `scripts/done_contract.sh`;
- architect `7fd0c01e9` → только `arch_ci_review_223/`;
- orchestrator `e864b784f`/`c1a83c1ad` → только три CI-файла; в `ci.yml` правка лежит целиком внутри `# BEGIN/END GENERATED CI JOBS (083)`, `gen_ci_steps.sh --check` rc 0;
- adversary `13ef31882` → только `verdicts/adversary/`.

Вне зоны правок нет.

Контракт не менялся: `git diff --stat frozen/contracts/223/1 HEAD -- contracts/223-arch-ci-review.md` пуст, `git diff bcd1de387 HEAD -- contracts/ | wc -l` = 0.

Production после implementer не трогали: `diff <(git show 880021340:scripts/done_contract.sh) scripts/done_contract.sh` пуст.

**Проверки не подогнаны под код.** После freeze architect менял в батарее только четыре места:
- `context.py`: исключение SUBJECT из census;
- `context_freeze.py`: новый;
- `probe.py`: +1 строка, вызов context_freeze в `--catalog`;
- `SDACHA.md`.

CASES, оракул, stabs.tsv, source.json и MUTATIONS не тронуты: `git diff frozen/contracts/223/1 HEAD -- …/probe.py` показывает одну строку в ветке `--catalog`. Implementer фикстуры не трогал.

Модель отличается от production только комментариями: `diff model/done_contract.sh scripts/done_contract.sh` даёт 25 строк, после отбрасывания строк `#` не остаётся ни одной.

## Полный diff production (+25/−11; код +7/−4)

```
+_arch_ci_service_path() {          # :295–300, вызывается один раз (:547)
+  case "$1" in
+    .harness/*|.review/*) return 0 ;;
+    *) return 1 ;;
+  esac
+}
-            case "$_a187_path" in
-              .harness/*) : ;;
-              *) _a187_only=0 ;;
-            esac
+            _arch_ci_service_path "$_a187_path" || _a187_only=0
```

Остальная дельта — комментарии.

- **Граница каталога.** `case` сравнивает литеральный префикс `.harness/` или `.review/` и не складывает регистр: `nocasematch`/`shopt` в файле нет, grep пуст. Префикс без `/` (`.review`, `.review.md`, `.reviewx/`), `.REVIEW/`, `.Review/`, `docs/.review/`, `other/.review/` попадают в `*) return 1`.
  - `./`- и `..`-компоненты git не выдаёт; инв. 4 проверяет это клетка `normalized-escape`.
  - Невалидный UTF-8 под `.review/` при `LC_ALL=C.UTF-8` и `LC_ALL=C` даёт service, `.r\xc3\xa9view/x` — product (собственный прогон `bash -c 'case …'`).
- **Сбор путей.** Строка `:542` не изменилась: `git diff --no-renames --ignore-submodules=none --name-only -z p1 SHA*`, чтение `read -r -d ''`. Список NUL-разделён и полон: rename даёт обе стороны, gitlink виден даже при `diff.ignoreSubmodules=all` и `diff.renames=copies` в конфиге репо (собственная клетка `gitlink-src-userconfig-ignore` GREEN rc=1).
- **Пустая дельта и octopus.** Предикат `[ "$_a187_npaths" -eq 0 ] || [ "$_a187_only" -ne 1 ]` сохранён на `:550`. Ветвь octopus `-gt 2` (`:523`), root и предел 50 не тронуты.
- **Порядок ARCH_CI (187а/201(г)).** Запрос check-run, имена `arch`/`arch …`/`arch (…)` и `head_sha ∈ {SHA*, HEAD}` не изменились.
- **R-0102.** Литералов проектов нет: в коде только два корневых каталога.
- **Ветвь `.harness/**`.** Не сломана: клетки `harness-merge`, `empty-second-harness` и собственные `delete-harness-only`/`delete-harness-add-review` GREEN rc=0.
- **Реальный мир done 177/6 (09f8ba63).** Клетка `backend177-chain` (`.review/` PR #1031, затем `.harness`/`.review`/`.harness` merge) GREEN rc=0: запрос к продуктовому SHA*, тег на HEAD.
- **Shellcheck и синтаксис.** `bash -n` rc 0. Shellcheck 0.11.0 `-S warning` на HEAD и на базе выдаёт одни и те же 5 предупреждений (SC2034×4, SC1010) со сдвигом строк на 13. Новых находок нет; rc 1 у обоих — пред-существующий.

## Собственные мутанты production (НЕ из stabs.tsv), `probe.py --repo <мутант>`

| мутант | правка | батарея | итог |
|---|---|---|---|
| m01 | `.review*/*` | 47/1 (`reviewx` RED rc=0) | убит |
| m02 | `+*/.review/*` | 47/1 (`review-not-root` RED rc=0) | убит |
| m03 | `.[Hh]arness/*\|.[Rr]eview/*` | **47/0** | жив → С-1 |
| m04 | без `-z`, `read` по LF | 47/2 (`review-unicode`, `review-newline`) | убит |
| m05 | `.review/[!.]*` | **47/0** | жив → С-2 (только ложный отказ) |
| m06 | `+*.md` | 47/10 | убит |
| m07 | `+.review` (файл) | 47/1 (`review-file`) | убит |
| m08 | `--diff-filter=d` | 47/2 (`review-delete`, `product-rename-in`) | убит |
| m09 | `.review/*.md` | 47/1 (`review-symlink`) | убит |
| m10 | `case "${1#./}"` | 47/0 | эквивалент: git не выдаёт `./` |

Сырой вывод живых мутантов:
```
m03-partial-fold: KLETKI 47 KRASNYH 0
m03-partial-fold RC=0
EXTRA review-titlecase RED RC,QUERY,TAG rc=0 q=302c0cdca | ARCH_CI: HEAD=b44eab69…; SHA*=302c0cdc…; успешный check-run arch засчитан   # m03
EXTRA review-titlecase GREEN rc=1 q=4f1164d8a | … SHA*=4f1164d8…(=HEAD); успешного check-run arch нет                               # честная
m05-review-no-dotfiles: KLETKI 47 KRASNYH 0
EXTRA review-dotfile RED RC,QUERY,TAG rc=1 …        # m05
EXTRA review-dotfile GREEN rc=0 q=96799e6d3 …       # честная
```

## Собственные Git-миры на честной production (настоящий CLI двери, API-шлюз как в probe.py)

Конструктор — `world201.build` и помощники `probe.py`. Ожидания заданы литералами до запуска двери. Скрипт был scratch, после суда удалён.

```
EXTRA delete-harness-plus-scripts GREEN rc=1   (SHA*=HEAD)
EXTRA delete-harness-only GREEN rc=0           (SHA*=продукт)
EXTRA delete-harness-add-review GREEN rc=0
EXTRA rename-review-to-scripts GREEN rc=1      (.review/old.md → scripts/a.md)
EXTRA review-bak-dir GREEN rc=1                (.review.bak/x)
EXTRA harnessx-dir GREEN rc=1
EXTRA harness-prefix-file GREEN rc=1           (.harness.md)
EXTRA review-prefix-file GREEN rc=1            (.review.md)
EXTRA review-dir-to-file GREEN rc=1            (каталог .review → файл .review)
EXTRA gitlink-review GREEN rc=0                (gitlink .review/sub)
EXTRA gitlink-src GREEN rc=1
EXTRA gitlink-src-userconfig-ignore GREEN rc=1 (diff.ignoreSubmodules=all, diff.renames=copies)
EXTRA status-editing GREEN rc=0                (.review/… status: editing — служебен по пути, НЕ ЗАЩИЩАЕТ)
EXTRA mid-product-stops GREEN rc=1             (review-merge → продуктовый коммит → review-merge: SHA* = продуктовый коммит)
EXTRA depth-50 GREEN rc=0
EXTRA depth-51 GREEN rc=1                      (лимит глубины подъёма (50) исчерпан, API не вызван)
EXTRA review-titlecase GREEN rc=1 / other-nested-review GREEN rc=1 / review-dotfile GREEN rc=0
EXTRA quote-name GREEN rc=0 / leading-dash GREEN rc=0
EXTRA KLETKI 18 KRASNYH 0  (+3 отдельным прогоном, все GREEN)
```

Список задания п.4 проверен целиком, ложного done на честной production нет:
- продуктовая дельта, смесь: `mixed-*`, `delete-harness-plus-scripts`;
- `.review` как префикс строки;
- регистр;
- rename `.review/a` → `scripts/a`;
- удаление `.harness/x` вместе со `scripts/y`;
- merge без check-run на предке: клетка `review-missing-run` rc 1;
- `status: editing`: служебен по пути, контракт этого и не обещает.

## «Три искусственных расширения классификатора» (совет Adv223/Adv223b)

Расширения `.review.bak/*`, `.Review/*`, `other/.review/*` на честной production недостижимы.
- Её шаблон — литерал `.harness/*|.review/*` (`:297`). Все три пути попадают в `*) return 1`.
- Миры `review-bak-dir`, `review-titlecase`, `other-nested-review` дают GREEN rc=1: SHA* = HEAD, тега нет.
- Ложного done нет, поэтому это совет, а не блок. Класс «частичное складывание регистра» — С-1. Два других расширения — произвольные литеральные добавки; конечная батарея их не исключает. Обобщённые формы m01 и m02 батарея убивает.

## Регресс (чистый клон, OBJECT)

```
W --repo .      : KLETKI 47 KRASNYH 0, RC=0 (1m44s)
W --model       : KLETKI 47 KRASNYH 0, RC=0
W --stabs       : 24 красные связи RED, ZHIVYH 0 SVJAZI 43, RC=0
W --catalog     : CONTEXT KLETKI 3 STABY 2 EKVIVALENTY 1 ZHIVYH 0; KLETKI 47 STABY 12 EKVIVALENTY 4 SVJAZI 43, RC=0
W --sintaksis   : SINTAKSIS 17 SHELLCHECK 2, RC=0 (VALIDATE_STD_SHELLCHECK=пин 0.11.0; без пина — rc 2 VALIDATOR_MISSING, среда)
context.py      : ДЕКЛАРАЦИИ 75, RC=0
check_sdacha --run (1200/2400): СДАЧА: лист зелёный (двери=10 карта=17/17 дельта=2), RC=0
pre_critic      : КРИТИК: дверь зелёная, RC=0 (с пином shellcheck; первый прогон без пина rc 1 на --sintaksis — моя среда)
check_precision_gate: OK RC=0
check_provodka  : RC=0
check_spec_ready: OK RC=0
gen_ci_steps --check: RC=0
224 --repo .    : KLETKI 100 KRASNYH 0, RC=0
187 --repo .    : CELLS=111 STABS=0 FAILURES=0, RC=0
201 --repo .    : CELLS=62 STABS=0 FAILURES=0, RC=0
205 --repo .    : KLETKI=24 ZELENYE=24 KRASNYE=0, RC=0
992 fail_closed : cases=25 observations=25 failures=0, RC=0
038 consumers   : RC=0
116/195         : RC=1 — 195: честных клеток 14, зелёных 13, красных: k187a-okno-187-s-probami-r0
                  БАЗА bcd1de387 (отдельный клон): RC=1 — та же клетка k187a и та же причина
                  «потребители 116: замер маппинга отсутствует (контракт правит писателя scripts/done_contract.sh)»
                  (писатель-коммитов 8 на базе / 9 на OBJECT) — пред-существующее, не хуже базы
verify_antiplacebo --scope done_contract: барьеров 1, фикстур 1, предъявлено красным 1, RC=0
CI на OBJECT (gh api check-runs c1a83c1ad): все ci (l1…l7), antiplacebo ap1…ap5, klass/legkij/obshchij/tyazhelyj-itog — success; vorota — skipped
```

CI-шаг: строка 223 в `registry/ci-steps.tsv` содержит `--repo . && --model && --stabs && --catalog && curl shellcheck-v0.11.0 … VALIDATE_STD_SHELLCHECK=… --sintaksis`. Замер `ci-zamery.tsv` — `450 320 0`. Ключ стоит в lane l4 сгенерированной секции.

## Модель угроз и ПРОВОДКА

Модель угроз и НЕ ЗАЩИЩАЕТ в контракте записаны, у каждого остатка назван ловец.

ПРОВОДКА: guard `fixtures/workshop_project/arch_ci_review_223/red_arch_ci_review_223.sh` — барьер именно этого предмета. Он подключён шагом `check:arch-ci-review-223-family-selftest` (l4), `check_provodka.sh . contracts/223-arch-ci-review.md` rc 0.

Строка `ПРОВОДКА-ЭНФОРСМЕНТ` обоснована честно: меняется только классификатор существующей двери, новой поведенческой нормы роли нет.

ОСТАТОК: К-16 — не укусил: `git diff --name-only bcd1de387 c1a83c1ad | grep -cE '^\.(harness|review)/'` = 0. Продуктового содержимого в служебных каталогах дифф не несёт. Мир `status-editing` подтверждает: классификация идёт только по пути, как и записано.
ОСТАТОК: К-03 — не укусил: кодовая дельта production — только функция `:295–300` и строка `:547`. Остальные ноги done (вердикты, freeze/OBJECT, риск, профиль, consumers, проводка, 996) не тронуты. Регресс 224/187/201/205/992/038 зелёный, 116/195 — как на базе.
ОСТАТОК: К-13 — не укусил: подмена Git/PATH/API исключена моделью угроз. Новой аутентификации дифф не вводит.

## Сверки

СВЕРКА-СТАНДАРТОВ: н/п — `AGENTS.md` станции не объявляет `docs/ARCHITECTURE.md`/`docs/CODING-STANDARDS.md` (`grep -nE 'ARCHITECTURE.md|CODING-STANDARDS' AGENTS.md` пуст).

СВЕРКА-АРХИТЕКТУРЫ: н/п по модели 188 — контракт пишет «АРХИТЕКТУРА: н/п — станционный механизм». По существу:
- размещение: функция лежит в единственном файле-потребителе;
- новых зависимостей и писателей нет;
- операции: только чтение `git diff`;
- `bindings.json` дифф не трогает;
- долг не расширен: классификатор задан одной функцией вместо inline-`case`;
- уровень diff модели — L0, решения владельца не требуется.

ПАРАЗИТНАЯ СЛОЖНОСТЬ (050), по пять вопросов на артефакт:
- **`_arch_ci_service_path`** — ESSENTIAL.
  1. Предмет требует «одной функцией/константой», инв. 1.
  2. Состояния нет: аргумент на входе, rc на выходе.
  3. При смене набора служебных путей меняется 1 место плюс комментарии; дифф это число не увеличил.
  4. Интерфейс — 1 аргумент и rc, мелким не стал.
  5. Потребитель — цикл `:547`, мерит его `B --repo`.
- **`context_freeze.py`** — ESSENTIAL.
  1. Приёмка «context.py → rc 0, реальные frozen-источники» и закрытие К-01 Adv223.
  2. Состояние — временные Git-миры в TMPDIR, результат явно в выводе.
  3. Меняется вместе с `context.py`: 2 файла.
  4. Флагов нет.
  5. Потребитель — `B --catalog` в CI-шаге.
- **`SUBJECT` в `context.py`** — ESSENTIAL: одно место исключения собственного предмета; без него rc 1 `CONTRACT_OVERLAPS_INCOMPLETE`.
- **CI-строка и замер** — ESSENTIAL: ПРОВОДКА guard. Грамматика curl-shellcheck взята из 215/226, своей не заводит.
