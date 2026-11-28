accept
OBJECT=28dc8248569464b3df9d31e7504f731f0d7d0b41
СУД: репо=dev-harness; предмет=084; фаза=реализация (R-0207, plan_status под pipefail); роль=reviewer; вызов=1 (полный); сессия=Rev084pf; модель-факт=anthropic/claude-opus-5-5 (метаданные станции, поле Model); автор Impl084pf/Impl084pf2 — implementer, Architect084pf/Architect084pf2 — architect; адверсарий: archive/084/adversary-v1-fail-dfa2cd81a (FAIL К-08/К-09), archive/084/adversary-v2-accept-60ad24895 (scoped accept, parent = OBJECT)

# Reviewer 084 — ранний выход читателя под pipefail в scripts/lib_plan.sh, реализация, вызов 1

**БЛОКИРУЕТ: нет.**

**СОВЕТ: 3** — файл `.review/2026-11-28-0841.md` (`status: ready`):

- С-1 (architect): стаб `title_tree` патчит текст implementer в настоящей библиотеке, а пять других стабов — модель.
- С-2 (architect): в пф8 строгое равенство `pipe-max-size == 1048576` и лишний аргумент `1` у вызова; новое SC1010.
- С-3 (orchestrator): у регрессии R-0207 (`--pipefail`/`--stabs`) нет CI-потребителя. CI-шага семьи 084 в `registry/ci-steps.tsv` нет ни на OBJECT, ни на main.

Перепроверил всё: область правки, сырой вывод, не переписаны ли проверки под код. Все прогоны шли в одноразовых клонах внутри моей копии, по одному разу:

- `tmp/scratch-rev084/obj` — HEAD = OBJECT;
- `tmp/scratch-rev084/main` — HEAD = origin/main `3531ecb5d051782273be580325c9ec5e58651aaf`;
- `TMPDIR=…/tmp/scratch-rev084/t`.

Станция: bash 5.2.21, GNU Awk 5.2.1, git 2.43.0, `/proc/sys/fs/pipe-max-size` = 1048576.

## Область правки

Дельта: `git diff --stat $(git merge-base origin/main HEAD) HEAD`, merge-base `21c332c50`. Это 5 файлов (+318/−7):

```
 fixtures/_krasnye_084.sh          |   6 ++
 fixtures/plan_084/.probe-only     |  26 +++++++
 fixtures/plan_084/_toy.sh         | 139 ++++++++++++++++++++++++++++++++++++++
 fixtures/plan_084/red_plan_084.sh | 130 ++++++++++++++++++++++++++++++++++-
 scripts/lib_plan.sh               |  24 +++++--
```

`git diff --stat origin/main HEAD` даёт 71 файл. Разница — 21 коммит main после ответвления (226/227 и прочее), к предмету она не относится.

Коммиты (`git log --format='%H %an <%ae> | %cn | %s' origin/main..HEAD`) и их файлы (`git show --name-status`):

| коммит | автор / коммиттер | файлы |
|---|---|---|
| f2fcb33cd | architect / orchestrator | `fixtures/_krasnye_084.sh`, `fixtures/plan_084/{.probe-only,_toy.sh,red_plan_084.sh}` |
| 702b7b860 | architect / orchestrator | `fixtures/plan_084/{.probe-only,_toy.sh}` |
| 440218e84 | implementer / orchestrator | `scripts/lib_plan.sh` |
| 06904cc55 | implementer / implementer | `scripts/lib_plan.sh` |
| 28dc82485 | architect / architect | `fixtures/_krasnye_084.sh`, `fixtures/plan_084/{.probe-only,_toy.sh,red_plan_084.sh}` |

Зоны frozen 084/1 (`git show frozen/contracts/084/1^{commit}:contracts/084-reestr-plana.md | grep -n '^ЗОНА'`):

- `:379` architect — контракт, `fixtures/_krasnye_084.sh`, `fixtures/plan_084/{red_plan_084.sh,_toy.sh,.probe-only}`, профиль check_plan;
- `:380` implementer — `scripts/lib_plan.sh` и др.

Каждый автор остался в своей зоне. Где коммиттер orchestrator — это пересборка стека cherry-pick с сохранённым автором.

Контракт после заморозки не менялся: `git diff --stat frozen/contracts/084/1^{commit} HEAD -- contracts/084-reestr-plana.md` пуст. `roles/`, `AGENTS.md`, `verdicts/` и реестры дельта не трогает. Атомарность соблюдена: пять коммитов — пять шагов, у каждого ссылка на 084/R-0207 в сообщении.

Шесть мест в `scripts/lib_plan.sh` (`git diff 21c332c50 HEAD -- scripts/lib_plan.sh`):

1. `plan_status`, done: `| grep -q .` → `| grep . >/dev/null`.
2. `plan_status`, закрыт без done: `awk '$1==w {f=1; exit} END{exit !f}'` → `'$1==w {f=1} END{exit !f}'`.
3. `plan_status`, frozen: `grep -q .` → `grep . >/dev/null`.
4. `p84_closed_reason`: `{…; print; exit}` → `$1==w && !f {…; print; f=1}`.
5. `p84_h1_title`, ls-tree: `{print; exit}` → `&& !f {print; f=1}`.
6. `p84_h1_title`, cat-file: `NR==1 {…; print; exit}` → `NR==1 {…; print}`.

Четыре места аудита (`p84_is_sym_id`, `p84_is_track`, `p84_nul_line_in`, `p84_utf8_invalid_line_in`) возвращены к main. После отката `06904cc55` других хунков в diff нет.

Смысл каждого места. Stdout и rc без pipefail те же:

- `grep .` без `-q` даёт тот же rc 0/1/2;
- флаг `f` печатает первое совпадение так же, как `exit`;
- `NR==1` печатает ту же первую строку.

Изменился только rc конвейера под `pipefail`: был 141 при SIGPIPE писателя, стал 0. Вызывающие места:

- stdout `p84_closed_reason` берёт только `lib_plan.sh:515`;
- rc `p84_h1_title` берёт `if title="$(p84_h1_title …)"` на `:500`. Прежний 141 давал там ложное «файл контракта отсутствует», правка его исправляет;
- вне `lib_plan.sh` и `fixtures/plan_084` вызовов `p84_closed_reason`/`p84_h1_title` нет (grep по `scripts;.githooks;fixtures` — 0).

Никто не опирался на rc 141.

## Проверки не переписаны под код

- Батарея (`f2fcb33cd`, `702b7b860`) — предок реализации `440218e84`: `git merge-base --is-ancestor 702b7b860 440218e84` rc 0. Красное до реализации показано (раздел «Регресс», main).
- `28dc82485` (architect, после реализации) только добавляет код. `git diff 06904cc55 28dc82485`: удалены лишь списки `пф1…пф7` и `PF_STABS/PF_CELLS`, заменённые на те же списки с пф8/`title_tree`. Прежние клетки и ожидания не ослаблены.
- Implementer фикстур не трогал.
- Оракул задан до вызова субъекта: `expected` берётся из `case "$c"` до `bash -c '. lib; …'`. Сравниваются побайтно stdout (`cmp -s`) и rc команды.
- Связки стабов с клетками живут в коде батареи (`red_plan_084.sh` `PF_STABS/PF_CELLS`), не в прозе контракта (Н-39).

## Регресс

| Команда (клон obj, если не указано иное) | rc | Вывод |
|---|---|---|
| `bash fixtures/_krasnye_084.sh --pipefail` | 0 | пф1…пф8 ЗЕЛЁНАЯ command_rc=0; `пф8 мир: ls_tree_bytes=3997722 pipe_max_size=1048576` |
| `bash fixtures/_krasnye_084.sh --pipefail <клон main 3531ecb5d>` | 1 | все 8 КРАСНАЯ (ниже) |
| `bash fixtures/_krasnye_084.sh` | 0 | `ИТОГ 084 (реестр плана): клеток 59, красных 0, зелёных 59` (77 с) |
| `bash fixtures/_krasnye_084.sh --model` | 0 | пф1…пф8 ЗЕЛЁНАЯ |
| `bash fixtures/_krasnye_084.sh --stabs` | 0 | честный контроль 8 ЗЕЛЁНАЯ; raw_rc=1 у closed→пф1, done→пф3, frozen→пф4, reason→пф5, title→пф7, title_tree→пф8 |
| `bash -n` lib_plan + 3 фикстуры | 0 | — |
| shellcheck 0.11.0 `-S warning` `scripts/lib_plan.sh` | 1 | 20 предупреждений; на OBJECT и main поштучно одинаковы (SC2128×7, SC2034×8, SC2178×5), новых нет |
| shellcheck фикстур 084 | 1 | main: SC2034×16, SC2148, SC2178×2; OBJECT — то же плюс SC1010 `red_plan_084.sh:253` (см. С-2) |

Красное на main (батарея OBJECT, корень — клон main):

```
084 пф1: КРАСНАЯ command_rc=0 cell_rc=1 expected=«закрыт без done» actual=«заморожен»
084 пф2: КРАСНАЯ command_rc=0 cell_rc=1 expected=«закрыт без done» actual=«заморожен»
084 пф3: КРАСНАЯ command_rc=0 cell_rc=1 expected=«done» actual=«заморожен»
084 пф4: КРАСНАЯ command_rc=0 cell_rc=1 expected=«заморожен» actual=«номер выдан»
084 пф5: КРАСНАЯ command_rc=141 cell_rc=1 expected=«причина R-0207 mc76bjay» actual=«причина R-0207 mc76bjay»
084 пф6: КРАСНАЯ command_rc=141 cell_rc=1 …
084 пф7: КРАСНАЯ command_rc=141 cell_rc=1 expected=«Контракт 950 — R-0207 mc76bjay» actual=«…»
084 пф8: КРАСНАЯ command_rc=141 cell_rc=1 expected=«Контракт 950 — R-0207 mc76bjay» actual=«»
rc=1
```

Число 59 сверено своей мерой, по меткам вывода: к0, б1–б2, р1–р13, и1–и4, е1, з1–з2, т1–т2, р14–р15, б3–б8, с1–с9, д1–д3, ф1–ф11, б9, в1–в2. Итого 3+13+4+1+2+2+2+6+9+3+11+1+2 = 59.

### Реальный реестр

Проба — `tmp/scratch-rev084/status_delta.sh` (удалена). Корень — клон OBJECT. Каждый id `registry/plan.tsv` (153 id) судился старой библиотекой main и новой библиотекой OBJECT на одних refs, при `head=1` и `head=0`:

```
== head=1 ids=153
< 084	заморожен      > 084	закрыт без done
< 138	заморожен      > 138	закрыт без done
  new done=102  закрыт без done=11  заморожен=14  не начат=14  номер выдан=12
== head=0 ids=153   (те же два отличия, те же счёты)
own P0 P1 (pairs of open ids): 3 4
own-vs-new mismatches: 0
[новая]  plan_status 084 . 1 → закрыт без done; plan_parse + p84_p0p1 . 1 → P0=3 P1=4; p84_p0p1 . → P0=3 P1=4
[старая] plan_status 084 . 1 → заморожен;        p84_p0p1 . 1 → P0=2 P1=3
```

Своя мера — без `lib_plan.sh`:

- статус берётся из `git tag -l done/contracts/<id>/*` и `frozen/…`;
- «закрыт» — из первого столбца `git cat-file -p HEAD:registry/closed-without-done.tsv`;
- P0/P1 — две наименьшие пары открытых id (`sort -n | uniq | head -2`).

Она совпала с новой библиотекой на всех 153 id (0 расхождений) и дала P0=3, P1=4. Значит, ложного «закрыт без done» нет ни у одного id. Следствие для freeze: пара id 140/225/122 в `plan.tsv` — 4, это P1, так что отказа «вне плана» в `freeze_contract.sh:281` больше нет.

Набор отличий старой библиотеки нестабилен:

- у меня — 084, 138;
- у Impl084pf — 084, 138, 147/148, 163;
- у Adv084pf — 084, 138, 141, 147, 163.

`registry/closed-without-done.tsv` весит 13261 байт, это меньше буфера трубы, поэтому SIGPIPE на нём зависит от планировщика. Все шесть названных id есть в TSV (строки 4, 10, 19, 32, 33, 34). На игрушечных мирах батареи (поток 1–5 МБ, больше pipe-max-size) красное детерминированно.

## Свои мутанты и дефекты честной production

Мутант — копия `scripts/lib_plan.sh` OBJECT, в которой ровно одна замена (`tmp/scratch-rev084/mutate.py`, якорь единственный; удалён). Прогон: `bash fixtures/_krasnye_084.sh --pipefail <копия>`.

| Мутант | rc | Красные клетки |
|---|---|---|
| m1 — п.5 задания: `plan_status` closed `{f=1; exit}` | 1 | пф1, пф2: actual=«заморожен», command_rc=0 |
| m2 (не стаб) — `p84_h1_title` cat-file `\| head -n 1 \| sed …` | 1 | пф7: command_rc=141 |
| m3 (не стаб) — ls-tree `\| grep -m1 -F "contracts/${id}-"` | 1 | пф8: command_rc=141, actual=«» |
| m4 (не стаб) — done `\| sed -n '1{p;q}' \| grep . >/dev/null` | 1 | пф3: actual=«закрыт без done» |

Иные формы раннего выхода читателя (`head`, `grep -m1`, `sed q`) батарея тоже различает: клетки ловят свойство «читатель дочитывает поток», а не текст. Шесть отдельных откатов к старой форме adversary v2 показал раньше (таблица `verdicts/adversary/contracts-084-impl-v2.md`), я их не повторял. На честной production дефектов на достижимом состоянии не нашёл.

## Остальной CI PR #1459

`gh pr view 1459 --repo a3ka/dev-harness --json headRefOid,statusCheckRollup`: headRefOid = OBJECT. Итог: SUCCESS 13, SKIPPED 1 (`vorota`), IN_PROGRESS 1 (lane l1), FAILURE 1 (lane l2).

Лог l2 (`gh api …/actions/jobs/141020719515/logs`): `lane: неизвестный ключ: check:arch-door-profile-key-226-family-selftest`, exit 1. Причина — несоответствие базы, а не дельта 084:

- список ключей lane приходит из workflow main, где ключ 226 есть: `git show origin/main:registry/ci-steps.tsv | grep -c` = 1, `ci.yml` = 1;
- реестр берётся из checkout OBJECT, где ключа нет: 0 и 0.

Ветка отстаёт от main на 21 коммит. Этот вердикт CI не удостоверяет. Для ленда нужен rebase на main и зелёный CI нового SHA. Сам accept привязан к OBJECT. Если rebase окажется несемантическим, доказательство есть: `git diff --stat 21c332c50 3531ecb5d -- scripts/lib_plan.sh fixtures/plan_084 fixtures/_krasnye_084.sh` пуст, то есть файлы предмета на main не менялись. Решение о переносе accept за оркестратором.

## Остатки

Строк `НЕ ЗАЩИЩАЕТ` с ловцом reviewer в frozen 084 нет (`contracts/084-reestr-plana.md:248–253`: пять строк, без ловца-роли).

- ОСТАТОК: «расхождение локальных тегов с origin» — не укусил. `plan_status` по-прежнему читает refs запуска (`for-each-ref`). Дельта меняет только то, как читатель потребляет поток, источник истины прежний.
- Остальные четыре строки (таблица §Перенос, второй порядок, удаление plan.tsv, «Следующая сессия») дельту не затрагивают.

## Норма 050

- **Шесть правок `scripts/lib_plan.sh`:**
  - (1) И-2 (статус) и И-3/И-8 (P0/P1) под `set -uo pipefail` библиотеки;
  - (2) нового состояния нет, локальный флаг `f` awk;
  - (3) 1 файл, как прежде;
  - (4) интерфейсы функций прежние;
  - (5) потребители — check_plan/gen_plan/track_digest/freeze/make_task.
  - ESSENTIAL. Более простой формы нет: меньше, чем снять `exit`/`-q`, сделать нельзя.
- **Диспетчер `--pipefail|--model|--stabs` (`fixtures/_krasnye_084.sh`, 4 строки `exec`):**
  - (1) команды приёмки задания R-0207;
  - (2) состояния нет;
  - (3) раннер + батарея, 2 файла;
  - (4) тонкий переходник, но интерфейс раннера контракт уже назвал, а новый вход без флага не меняется;
  - (5) потребитель — строки приёмки задания; CI-потребителя нет (С-3).
  - ESSENTIAL.
- **`pipefail_suite` и режимы (`red_plan_084.sh`):**
  - (1) различение шести швов;
  - (2) временный мир `mktemp`, чистка `trap`, режим и клетка видны в argv, вывод `command_rc`/`cell_rc`;
  - (3) 1 файл;
  - (4) 2 аргумента против ~110 строк работы;
  - (5) приёмка.
  - ESSENTIAL.
- **`p84_pipefail_world` / `p84_pipefail_tree_world` (`_toy.sh`):**
  - (1) входы больше буфера трубы с совпадением в начале — без этого клетки не различают старую форму (К-08 Adv084pf v1);
  - (2) настоящие git-миры, размер проверяется до вызова;
  - (3) 1 файл;
  - (4) глубокие;
  - (5) `pipefail_suite`.
  - ESSENTIAL. Строгое равенство pipe-max-size — С-2.
- **`p84_pipefail_lib` (модель + 6 стабов):**
  - (1) `--model`/`--stabs`, Н-39;
  - (2) disposable-файл, `scripts/` не меняется;
  - (3) 1 файл;
  - (4) 3 аргумента;
  - (5) `--model`/`--stabs`.
  - ESSENTIAL. Асимметрию `title_tree` (настоящая библиотека против модели) я не считаю ACCIDENTAL-блоком. Мутация настоящей библиотеки сильнее модели: она доказывает, что клетка различает форму из прода. Это совет С-1.
- **`.probe-only`** — описание швов, состояния нет. Без замечаний.

Итог: блокирующих ACCIDENTAL нет.

## Сверки

- СВЕРКА-АРХИТЕКТУРЫ: н/п. Frozen 084 не несёт строки `АРХИТЕКТУРА` (grep 0), модели 188 у предмета нет. В диффе нет `bindings.json`, новых писателей и операций. `lib_plan.sh` только читает refs/HEAD/файл. Долг не расширен, diff модели нет.
- СВЕРКА-СТАНДАРТОВ: н/п. `AGENTS.md` станции не объявляет `docs/ARCHITECTURE.md`/`docs/CODING-STANDARDS.md` (`grep -c` = 0).
- Режим проекта 996: sourceCanon не объявлен, сверка карты н/п. Мобильного экрана нет.
- ПРОВОДКА (038): guard `fixtures/_krasnye_084.sh` существует, новые режимы идут через него (`exec … red_plan_084.sh`). ПРОВОДКА-ЭНФОРСМЕНТ контракта (механика, не поведенческая норма) дельтой не меняется. CI-канал семьи 084 отсутствует ещё до дельты — С-3.
