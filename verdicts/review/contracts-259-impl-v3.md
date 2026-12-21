accept
OBJECT=0abee4731c6f4d5b480b46b6e96cf602b4f1c517
КЛАСС=рисковый

СУД: repo=dev-harness; предмет=259; фаза=реализация v2; роль=reviewer; вызов=2; сессия=Rev259b; модель-план=anthropic/claude-opus-5-5; модель-факт=anthropic/claude-opus-5-5; SHA=0abee4731c6f4d5b480b46b6e96cf602b4f1c517; предыдущий=Rev259a FAIL (Б-1/Б-2; повтор исправления, 246); исключение=246.

Копия: `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/tbb04afce7/m`, ветка `wip/259/reviewer`, вердикт поверх OBJECT.

Задание прочитано целиком: `/tmp/dev-harness-verify/orch/task-259-reviewer2.md`. Push не делался.

Прежний вердикт Rev259a (`a3cfb15235e6`, файлы `verdicts/review/contracts-259-impl-v2.md` и `.review/2026-12-21-259.md`) читался целиком. На origin `wip/259/reviewer` уже указывает на OBJECT, поэтому вердикт взят из локальной ветки копии Rev259a (`wt/t5c4bcc107/m`) через `git fetch` в свою копию.

Контракт: `frozen/contracts/259/2` (тег `a7d779f34`). `git diff --stat 'frozen/contracts/259/2^{commit}' OBJECT -- contracts/ fixtures/workshop_project/fast_track_258/ scripts/done_contract.sh roles/ AGENTS.md` пуст, rc 0: норма, контракт и `done_contract.sh` после freeze не тронуты.

Находки в формате reslop: `.review/2026-12-21-259.md`, status `done`. Б-1 и Б-2 закрыты, открытых блоков нет.

**Итог: accept.** Оба блока Rev259a закрыты поведением, и это видно в выводе:
- без git все семь команд и shell-дверь дают rc2, пустой stdout и stderr ровно `NOT_DETERMINED: input`;
- мутация «installation() снова вне try» красит ровно 14 клеток `cli-nogit-*`, а их 14 соседей `cli-git-*` остаются зелёными;
- дубля `qualified_scope_environment` в дереве нет;
- полные `--model`, `--stabs`, `--repo .`, `--catalog`, `--sintaksis` и 258 `--model` зелёные, и мой счёт совпадает с заявленным.

Новых блоков нет. Одно новое наблюдение — С-6, совет. Один остаток только к тесту — О-1, по Г-5.

## 1. Область правки, identity, атомарность (дельта c795773a7..OBJECT)

```
$ git diff --stat c795773a7 0abee4731c6f4d5b480b46b6e96cf602b4f1c517
 fixtures/workshop_project/fast_done_reviewer_259/{SDACHA.md,cases.py,check_context.sh,cli_environment.py,context.json,
   effective_context.py,evidence-v2-reviewer-regression.txt,probe.py,reviewer-regression-results.json,
   reviewer_regression.py,stabs.py}                                    (11 файлов)
 scripts/lib_fast_track.py                          |   27 +-
 12 files changed, 8147 insertions(+), 23 deletions(-)
== 7d0553a60  architect|architect@dev-harness.local|architect|architect@dev-harness.local
 11 files changed, 8139 insertions(+), 4 deletions(-)       — только fixtures/workshop_project/fast_done_reviewer_259/
== 0abee4731  implementer|implementer@dev-harness.local|implementer|implementer@dev-harness.local
 scripts/lib_fast_track.py | 27 ++++++++-------------------   (8+/19−)
$ git diff --name-only c795773a7 0abee4731 | grep -vE '^fixtures/workshop_project/fast_done_reviewer_259/|^scripts/lib_fast_track.py$'
(пусто, rc 1)
$ git ls-tree -r --name-only 0abee4731 | grep -cE '__pycache__|\.pyc$'
0
$ bash scripts/check_zones.sh --incr tmp/zones.sha          (кеш = c795773a7, окно — дельта)
incr: check_zones судит c795773a..0abee473 (2 коммита)
замороженных контрактов: 242 · объявленных авторов: 5 · коммитов в диапазонах: 482 · проверено по зонам: 466
RC=0 ELAPSED=51s
```

Первый запуск `check_zones --incr` дал rc 1 `ОТКАЗ: реестр заморозок … missing-remote`. Лечение то же, что у Rev259a: `git fetch --no-tags origin '+refs/tags/frozen/*:refs/tags/frozen/*'` (460 тегов), второй запуск — выше.

Зоны frozen-блоба соблюдены:
- architect менял только `fixtures/workshop_project/fast_done_reviewer_259/`;
- implementer менял только `scripts/lib_fast_track.py`.

Атомарность: два коммита, у каждого одна роль, author равен committer, в сообщении ссылка на предмет и на находки Rev259a. Клетки architect (7d0553a60) стоят ДО production-правки (0abee4731). Implementer файлов батареи не трогал, architect не трогал production.

## 2. Б-1 — воспроизведение и закрытие (класс прежде: БЛОК production; теперь: закрыт)

Правка — `scripts/lib_fast_track.py:2256-2260`. `installation()` теперь первым оператором внутри общего `try`, и `Refusal` по-прежнему глушится локально:

```
    try:
        try:
            installation()
        except Refusal:
            pass
        if command == 'scope':
```

**Пробы руками.** `tmp/nogit_probe.py` запускает OBJECT против main v1 `1355a71d3`. Lib и дверь извлечены из обоих коммитов в `tmp/nogit/{object,main}/scripts/`. Lib на `origin/main` (29ea8a731) побайтно равна v1: `git diff --stat 1355a71d3 origin/main -- scripts/lib_fast_track.py scripts/check_fast_track_scope.sh` пуст. Формат вызова — `env -i PATH=/nonexistent /usr/bin/python3 -B <lib> <cmd> --repo <копия> …`. Сравниваются сырые байты:

```
lib scope         OBJECT rc=2 stdout=b'' stderr=b'NOT_DETERMINED: input\n' main rc=2 stderr=b'NOT_DETERMINED: input\n' EQUAL=True OK=True
lib classify      OBJECT rc=2 stdout=b'' stderr=b'NOT_DETERMINED: input\n' main rc=2 stderr=b'NOT_DETERMINED: input\n' EQUAL=True OK=True
lib card-path     OBJECT rc=2 stdout=b'' stderr=b'NOT_DETERMINED: input\n' main rc=2 stderr=b'NOT_DETERMINED: input\n' EQUAL=True OK=True
lib subject-admit OBJECT rc=2 stdout=b'' stderr=b'NOT_DETERMINED: input\n' main rc=2 stderr=b'NOT_DETERMINED: input\n' EQUAL=True OK=True
lib spawn-admit   OBJECT rc=2 stdout=b'' stderr=b'NOT_DETERMINED: input\n' main rc=1 stderr=b'FAST_TRACK_CARD\n' EQUAL=False OK=False
lib admit         OBJECT rc=2 stdout=b'' stderr=b'NOT_DETERMINED: input\n' main rc=2 stderr=b'NOT_DETERMINED: input\n' EQUAL=True OK=True
lib done          OBJECT rc=2 stdout=b'' stderr=b'NOT_DETERMINED: input\n' main rc=2 stderr=b'NOT_DETERMINED: input\n' EQUAL=True OK=True
git in shell PATH: none
door check_fast_track_scope.sh OBJECT rc=2 stdout=b'' stderr=b'NOT_DETERMINED: input\n' main rc=2 stderr=b'NOT_DETERMINED: input\n' EQUAL=True OK=True
lib bogus OBJECT (2, b'', b'NOT_DETERMINED: input\n')
lib bogus main   (2, b'', b'NOT_IMPLEMENTED: lib_fast_track.py <scope|…> --repo R [--base B] … [--reason S]\n')
NOGIT_BAD 1
rc=1
```

Все семь команд и дверь дают rc2, пустой stdout и ровно `NOT_DETERMINED: input\n`. Трассировки и абсолютных путей нет. Б-1 закрыт.

Строка `spawn-admit` с `EQUAL=False` не возврат Б-1. В пробе намеренно взят манифест с provenance `fast-track:x:y:z`, который v1 отказывает до git. Это следствие порядка R-4, разбор — в С-6 ниже. На валидном манифесте клеток architect `lib|shell/cli-nogit-spawn-admit` v1 и OBJECT дают одно и то же: SDACHA architect: «reference и исторический main-v1 дают по 28 зелёных CLI-клеток», а мои `--repo .` и `--model` показывают их GREEN.

Пробы прошли по семи командам и shell-двери, как требует задание. Прочие станционные двери (`make_task`/`spawn_agent`/`zamok`/`done_contract`) проверяют git раньше lib: `spawn_agent.sh:100` выходит `NOT_IMPLEMENTED: нет git`.

**Порядок R-4 сохранён.** `installation()` остаётся первым оператором `main()` после разбора argv, до любой ветки, читающей кандидата. Клетки `ctx-order`/`ctx-order-fixed` GREEN в моём `--repo .`.

**Новых проглатываний нет.** В дельте добавлены только вложенный `try` с прежним `except Refusal: pass` и комментарий. `except Exception` — 2 вхождения и на c795773a7, и на OBJECT (`git grep -c`). Внешние обработчики не менялись.

**Нормальный путь (git доступен) побайтно прежний.** `tmp/normal_probe.py` сравнивает lib OBJECT и lib c795773a7 над копией судьи: шесть неписущих команд, плюс неизвестная команда и пустой argv. `done` исключён, он пишет тег; его git-путь закрыт клетками `cli-git-done` с проверкой тега.

```
scope         OBJECT=(2, b'', b'NOT_DETERMINED: profile.base\n') EQUAL_PREV=True
classify      OBJECT=(0, b'not-fast\n', b'') EQUAL_PREV=True
card-path     OBJECT=(0, b'contracts/259-fast-done-reviewer-verdikt.md\n', b'') EQUAL_PREV=True
subject-admit OBJECT=(0, b'NOT_FAST\n', b'') EQUAL_PREV=True
spawn-admit   OBJECT=(0, b'NO_FAST\n', b'') EQUAL_PREV=True
admit         OBJECT=(0, b'NOT_FAST\n', b'') EQUAL_PREV=True
bogus         OBJECT=(2, b'', b'NOT_IMPLEMENTED: lib_fast_track.py <scope|…>\n') EQUAL_PREV=True
(empty)       OBJECT=(2, b'', b'NOT_IMPLEMENTED: lib_fast_track.py <scope|…>\n') EQUAL_PREV=True
NORMAL_DIFFER 0
rc=0
```

Это совпадает и с построением кода. Если `installation()` вернулся или бросил `Refusal`, поток управления тождествен прежнему. Меняется только судьба прочих исключений `installation()`: прежде они уходили трассировкой, теперь попадают во внешние обработчики.

**Клетки на production** (мой `--repo .`, §5): все 14 `lib|shell/cli-nogit-*` GREEN `SUBJECT_RC 2`, все 14 `lib|shell/cli-git-*` GREEN `SUBJECT_RC 0`.

## 3. Б-2 — закрытие (класс прежде: БЛОК 050 ACCIDENTAL; теперь: закрыт)

```
$ git grep -c qualified_scope_environment 0abee4731 ; echo rc=$?
rc=1                                                     (0 вхождений во всём дереве OBJECT)
grep qualified_scope_environment по рабочему дереву копии  → No matches found
$ git grep -n qualified_environment 0abee4731 -- scripts/lib_fast_track.py fixtures/…/SDACHA.md
scripts/lib_fast_track.py:767:def qualified_environment(workflow, job, step):
scripts/lib_fast_track.py:837:    if not qualified_environment(workflow, job, step):
fixtures/workshop_project/fast_done_reviewer_259/SDACHA.md:240:| env-workflow / env-job / env-target | `qualified_environment`: единая охрана workflow/job/целевого env |
```

Удалены функция целиком (`:780-790` прежней нумерации) и её единственный вызов. Нового кода нет. Адрес в SDACHA указывает на существующую функцию. Маскировку эталона в `effective_context.py:365` architect сократил до тех имён, что остались в production.

Поведение env-клеток прежнее. В моём `--repo .` на OBJECT `ctx-env-{workflow,job,target,prior,function,output,state,unrelated,expression}` и `f1-env-{workflow,job,step}` GREEN `SUBJECT_RC 1`, `ctx-env-empty` GREEN `SUBJECT_RC 0` — так на обеих дверях. В `--model` все 665 тоже GREEN.

Маскировки больше нет. Это видно в evidence architect `evidence-v2-reviewer-regression.txt:115-144` (`reviewer_regression.py --env`, мутант исторического OBJECT): без дубля честная установка даёт 14 из 14 GREEN. Ослабление единственной `qualified_environment` до env цели даёт 12 RED с причиной `RC,REASON,TAG_BEFORE_DENIAL`, два `ctx-env-empty` остаются GREEN. Это зеркалит мои mut1/mut3 Rev259a. Собственную мутацию по Б-2 в этом вызове не делал: по заданию она одна, и она по Б-1.

## 4. Проверки не подогнаны под код

- Production не читает ответы батареи. `grep -nE 'fixtures|cli_environment|reviewer_regression' scripts/lib_fast_track.py` находит только комментарии `:7`, `:61`, импортов нет.
- Клетки `cli-*` исполняют субъекта, а не читают исходник. `cli_environment.evaluate` строит Git-мир, запускает настоящий `check_fast_track_scope.sh` (scope/shell) либо `exec` lib CLI и сравнивает литералы, зафиксированные до субъекта:
  - без git — `(2, '', 'NOT_DETERMINED: input\n')`;
  - с git — `FAST_TRACK_SCOPE 0`, `fast`, путь карточки, `FAST`, head, `FAST`, `v1`.
  Дополнительно сверяются снимок файлов и `show-ref`, у успешного `done` — ровно один аннотированный тег на H.
- Без git PATH субъекта — симлинки на все системные программы, кроме `git*`. Shim-ов и поддельных отказов git нет.
- Стабы `cli259-*` привязаны по коду (Н-39 исполнен в `LINKS`/`installation`, не прозой). `cli_environment.installation(mutation=...)` берёт pinned production c795773a7 без патча `EARLY→COVERED`, то есть ровно форму дефекта «installation() вне try». Контроль — тот же блоб с охватывающим `try`.
- В моём `--stabs` все 14 `cli259-{shell,lib}-*` дают `NAMED_RED True HONEST_NEIGHBOR True CONTROL True REASON RC,OUTPUT`.
- Каталог по моему счёту: 14 `cli259`-стабов, у каждого красная клетка `cli-nogit-*` и сосед `cli-git-*`.
- Красное предъявлено до production. В коммите architect 7d0553a60 (до 0abee4731) `reviewer-regression-results.json` содержит `repo.raw_rc 1`, `red_cells` = ровно 14 `{lib,shell}/cli-nogit-*` на c795773a7. Evidence: `CELLS 665 FAILURES 14`, `RAW_RC 1`. Моя мутация M1 (§6) воспроизводит это независимо на OBJECT.
- Текст правки implementer совпадает с патчем-эталоном architect `COVERED`. Это та простая форма, которую предписал Б-1 Rev259a («перенести `installation()` внутрь существующего `try`»), а не чтение батареи: production её не импортирует, поведение судится исполнением.

## 5. Сырой вывод контрольных прогонов (мой, на OBJECT, строго по одному)

Обёртка `tmp/run.sh` создаёт свежий `TMPDIR=$(mktemp -d <копия>/tmp/j/run.XXXXXX)` и выставляет `PYTHONDONTWRITEBYTECODE=1` и `VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck`. Команда идёт под `nice -n 10`, первая строка вывода — HEAD и load1, последняя — rc. load1 был < 24 при каждом старте.

Свой счёт — отдельной мерой: Python-подсчёт строк `CELL`/`STAB` и JSON каталога (`tmp/count_cells.py`, `tmp/count_catalog.py`), не итоговая строка автора.

```
B=bash fixtures/workshop_project/fast_done_reviewer_259/red_fast_done_reviewer_259.sh

$B --catalog
RUN: … --catalog ; HEAD=0abee4731c6f4d5b480b46b6e96cf602b4f1c517 ; load=5.64 ; start=2026-12-21T16:09:51Z
CELLS 665 STABS 344
RC=0 ELAPSED=0s
MY_COUNT cells 665 stabs 344
MY_COUNT cli cells 28 nogit 14
nogit expected {(2, 'NOT_DETERMINED')}      git expected {(0, '')}
cli259_production_red 14 True               (== множеству cli-nogit-* каталога)
cli259_commands ['scope', 'classify', 'card-path', 'subject-admit', 'spawn-admit', 'admit', 'done']
MY_COUNT expected_rc0 165 expected_nonzero 500
MY_COUNT cli259 stabs 14 red=nogit & neighbor=git: True

$B --sintaksis
RUN: … --sintaksis ; HEAD=0abee4731… ; load=5.64 ; start=2026-12-21T16:09:51Z
RC=0 ELAPSED=0s

$B --stabs          (ПОЛНЫЙ, без --case, один раз)
RUN: … --stabs ; HEAD=0abee4731c6f4d5b480b46b6e96cf602b4f1c517 ; load=5.46 ; start=2026-12-21T16:09:58Z
ZHIVYH 0
RC=0 ELAPSED=1364s end=2026-12-21T16:32:42Z
MY_COUNT STAB lines 344 all_true 344 distinct 344
MY_COUNT by prefix: review/v2/прежние 44 (exists 1, no 1, equal 1, any 2, first 1, foreign 1, untracked 1, self 1,
  require 1, swallow 1, writes 1, regex 1, v2 24, review 6, object 1) + adv259 90 + context259 196 + cli259 14 = 344
cli259-{shell,lib}-{scope,classify,card-path,subject-admit,spawn-admit,admit,done}: REASON RC,OUTPUT (все 14)

$B --model
RUN: … --model ; HEAD=0abee4731c6f4d5b480b46b6e96cf602b4f1c517 ; load=4.44 ; start=2026-12-21T16:33:21Z
CELLS 665 FAILURES 0
RC=0 ELAPSED=629s end=2026-12-21T16:43:50Z
MY_COUNT CELL lines 665 {'GREEN': 665} distinct 665
MY_COUNT HONEST_NEIGHBOR False 0
MY_COUNT RED []

$B --repo .
RUN: … --repo . ; HEAD=0abee4731c6f4d5b480b46b6e96cf602b4f1c517 ; load=5.83 ; start=2026-12-21T16:43:57Z
CELLS 665 FAILURES 0
RC=0 ELAPSED=740s end=2026-12-21T16:56:17Z
MY_COUNT CELL lines 665 {'GREEN': 665} distinct 665
MY_COUNT HONEST_NEIGHBOR False 0
MY_COUNT cli cells 28 cli RED []
CELL {shell,lib}/cli-nogit-{scope,classify,card-path,subject-admit,spawn-admit,admit,done} GREEN  SUBJECT_RC 2   (14)
CELL {shell,lib}/cli-git-{…}                                                                GREEN  SUBJECT_RC 0   (14)

bash fixtures/workshop_project/fast_track_258/red_fast_track_258.sh --model
RUN: … ; HEAD=0abee4731c6f4d5b480b46b6e96cf602b4f1c517 ; load=7.24 ; start=2026-12-21T16:56:24Z
CELLS 246 FAILURES 0
RC=0 ELAPSED=162s end=2026-12-21T16:59:06Z
MY_COUNT CELL lines 246 {'GREEN': 246} distinct 246
MY_COUNT HONEST_NEIGHBOR False 0
```

Заявленное implementer сверено со своим счётом: `--repo .` 665/0, `--model` 665/0, `--catalog` 665/344, `--sintaksis` rc0, 258 `--model` 246/0. Всё совпало. Полный `--stabs`, который implementer не гонял, исполнен здесь: 344/344, `ZHIVYH 0`. Счёт architect «637→665, 330→344, +14 клеток nogit и 14 соседей» тоже совпал: 665 − 637 = 28 = 14 + 14, 344 − 330 = 14.

## 6. Мутация M1 (собственная, одноразовая копия)

`git clone --local --no-hardlinks "$PWD" "$PWD/tmp/mut"`, checkout OBJECT. `tmp/mutate.py` заменяет ровно одно вхождение и возвращает форму c795773a7:

```
-        try:
-            installation()
-        except Refusal:
-            pass
+        installation()
+    except Refusal:
+        pass
+    try:
```

Мутация закоммичена в одноразовом клоне как `6b809d4fb6c3`. Прогон `tmp/run_mut.sh`, load1 10.81: по одному `probe.py --repo tmp/mut --case <door>/cli-{nogit,git}-<cmd>`.

```
rc=1 CELL shell/cli-nogit-scope RED RC,OUTPUT SUBJECT_RC 1          rc=0 CELL shell/cli-git-scope GREEN  SUBJECT_RC 0
rc=1 CELL shell/cli-nogit-classify RED RC,OUTPUT SUBJECT_RC 1       rc=0 CELL shell/cli-git-classify GREEN  SUBJECT_RC 0
rc=1 CELL shell/cli-nogit-card-path RED RC,OUTPUT SUBJECT_RC 1      rc=0 CELL shell/cli-git-card-path GREEN  SUBJECT_RC 0
rc=1 CELL shell/cli-nogit-subject-admit RED RC,OUTPUT SUBJECT_RC 1  rc=0 CELL shell/cli-git-subject-admit GREEN  SUBJECT_RC 0
rc=1 CELL shell/cli-nogit-spawn-admit RED RC,OUTPUT SUBJECT_RC 1    rc=0 CELL shell/cli-git-spawn-admit GREEN  SUBJECT_RC 0
rc=1 CELL shell/cli-nogit-admit RED RC,OUTPUT SUBJECT_RC 1          rc=0 CELL shell/cli-git-admit GREEN  SUBJECT_RC 0
rc=1 CELL shell/cli-nogit-done RED RC,OUTPUT SUBJECT_RC 1           rc=0 CELL shell/cli-git-done GREEN  SUBJECT_RC 0
rc=1 CELL lib/cli-nogit-scope RED RC,OUTPUT SUBJECT_RC 1            rc=0 CELL lib/cli-git-scope GREEN  SUBJECT_RC 0
rc=1 CELL lib/cli-nogit-classify RED RC,OUTPUT SUBJECT_RC 1         rc=0 CELL lib/cli-git-classify GREEN  SUBJECT_RC 0
rc=1 CELL lib/cli-nogit-card-path RED RC,OUTPUT SUBJECT_RC 1        rc=0 CELL lib/cli-git-card-path GREEN  SUBJECT_RC 0
rc=1 CELL lib/cli-nogit-subject-admit RED RC,OUTPUT SUBJECT_RC 1    rc=0 CELL lib/cli-git-subject-admit GREEN  SUBJECT_RC 0
rc=1 CELL lib/cli-nogit-spawn-admit RED RC,OUTPUT SUBJECT_RC 1      rc=0 CELL lib/cli-git-spawn-admit GREEN  SUBJECT_RC 0
rc=1 CELL lib/cli-nogit-admit RED RC,OUTPUT SUBJECT_RC 1            rc=0 CELL lib/cli-git-admit GREEN  SUBJECT_RC 0
rc=1 CELL lib/cli-nogit-done RED RC,OUTPUT SUBJECT_RC 1             rc=0 CELL lib/cli-git-done GREEN  SUBJECT_RC 0
MUT_M1 total=28 nogit_red=14 git_green=14
```

Итог: ровно 14 из 14 `cli-nogit-*` RED (`SUBJECT_RC 1` — трассировка вместо rc2), 14 из 14 честных соседей GREEN. Барьер различает дефект Б-1 на настоящем production-коде, а не только на эталоне стабов.

## 7. Находки этого вызова

- **Б-1 — ЗАКРЫТ** (§2, §6).
- **Б-2 — ЗАКРЫТ** (§3).
- **С-6 — СОВЕТ, implementer/architect, не блок.**
  - Что видно. Ранний `installation()` (R-4, введён в c795773a7, не дельтой) делает git обязательным и для ветвей, которые в v1 git не трогали. Без git:
    - `spawn-admit` с манифестом без строки `card` даёт rc2 `NOT_DETERMINED: input`, а v1 — rc0 `NO_FAST` (`tmp/nogit/nocard.tsv`; `object rc=2` против `main rc=0`);
    - с манифестом, который v1 отказывает до git, OBJECT даёт rc2, а v1 — rc1 `FAST_TRACK_CARD`;
    - неизвестная команда даёт `NOT_DETERMINED: input` вместо usage, rc2 в обоих.
  - Почему не блок:
    - исход fail-closed: ложного FAST, тега или записи нет, наружу только whitelist (И10 по выводу соблюдён);
    - через станционные двери состояние недостижимо: единственный вызов `spawn-admit` — `spawn_agent.sh:483`, а раньше него `spawn_agent.sh:100` выходит rc2 `NOT_IMPLEMENTED: нет git`; неизвестную команду двери не передают;
    - порядок — прямое следствие R-4, Rev259a признал его ESSENTIAL (§7 прежнего вердикта);
    - с git исход побайтно прежний (`NORMAL_DIFFER 0`).
  - Совет. Architect: клетка «spawn-admit NO_FAST без git» с явным ожиданием владельца. Implementer: при желании держать `installation()` только на ветвях, читающих доверенную базу, сохраняя R-4.
- **О-1 — ОСТАТОК, architect, только тест; Г-5, testFinding=residual.** `check_context.sh` (5 строк, `НЕ БАРЬЕР`) — обёртка `exec python3 -B context.py`, единственный потребитель — `reviewer_regression.py:121`. Подробнее — §8.
- **С-1…С-5 прежнего вызова** дельтой не тронуты и остаются советами в `.review/2026-12-21-259.md`. С-3 правкой Б-1 не изменён: `Refusal` → `pass`, повторный резолв I при чтении базы сохраняется.

## 8. Паразитная сложность (050) — по артефактам дельты: (1) свойство; (2) состояние; (3) файлы при следующей правке; (4) глубина; (5) потребитель/повтор

- Вложенный `try` в `main()` (`lib:2256-2260`).
  - (1) И10/И4: rc2 и whitelist при недоступном git; R-4 сохраняется.
  - (2) Нового состояния нет.
  - (3) 1 файл.
  - (4) Интерфейс не изменился.
  - (5) Потребители — клетки `cli-nogit-*`.
  - ESSENTIAL. Простая форма, названная Rev259a.
- Удаление `qualified_scope_environment`: сложность убыла (−13 строк). Число мест для правки свойства env снова 1.
- `cli_environment.py` (семья: CASES/NEIGHBORS/LINKS/installation/without_git/evaluate).
  - (1) Клетки Б-1 на обе двери.
  - (2) Одноразовые Git-миры и no-git каталог в TMPDIR, явно.
  - (3) `cli_environment.py` + регистрация в `cases.py`/`stabs.py`/`probe.py` — та же схема, что у f1f2/effective_context, без роста.
  - (4) Узкий интерфейс `evaluate(cell, repo, snapshot, mutation)`.
  - (5) Потребители — `probe.py`, `--model`/`--repo`/`--stabs`, CI-шаг 259. Повторно переиспользует `world`/`f1f2.installation`.
  - ESSENTIAL.
- `reviewer_regression.py` + `evidence-v2-reviewer-regression.txt` + `reviewer-regression-results.json` — одним артефактом.
  - (1) Правило «красное предъявлено» по Б-1/Б-2.
  - (2) Пишет в committed evidence, явно названо в SDACHA.
  - (3) Сам recorder.
  - (4) Флаги `--cli`/`--env`/`--full`/`--after-implementation`.
  - (5) Потребитель — строка приёмки SDACHA. Прецедент — `evidence-v2-effective-context.txt`.
  - ESSENTIAL.
- `check_context.sh`.
  - (1) Свойства нет, это обёртка.
  - (2) Нет.
  - (3) +1 файл.
  - (4) Мелкий.
  - (5) Единственный потребитель — `reviewer_regression.py:121`. Форма повторяет прецедент `red_fast_done_reviewer_259.sh`.
  - ACCIDENTAL. Только тест, поэтому по Г-5 ОСТАТОК architect О-1, не FAIL. Простая форма: `[sys.executable, '-B', HERE / 'context.py']`.
- Правки `cases.py`/`stabs.py`/`probe.py`/`effective_context.py`/`context.json`/`SDACHA.md` — регистрация и снимок. Новой грамматики нет. ESSENTIAL.

## 9. ОСТАТОК контракта (192), ПРОВОДКА, сверки

- **ОСТАТОК: К-14 — не укусил.** Дельта не трогает `qualified_reference`. `shell/f1-comment` и `lib/f1-comment` GREEN в моём `--repo .`.
- **ОСТАТОК: К-16 — не укусил.** Дельта не трогает `scripts/qualified_runners_259/`, вывод Rev259a в силе. Полная квалификация consumer — NOT_RUN (R-5).
- **ПРОВОДКА.** Дельта каналов не меняет: guard `scripts/lib_fast_track.py`, его двери и CI-шаг `check:fast-done-reviewer-259-family-selftest` прежние. Новые клетки входят в тот же `probe.py`, который гонит шаг. Носитель #1831 (`origin/wip/int-259/impl/orchestrator` = c5febce2b) OBJECT НЕ содержит (`merge-base --is-ancestor 0abee4731 c5febce2b` → 1). Поэтому CI на точном HEAD нового OBJECT не наблюдал (NOT_RUN ниже).
- **СВЕРКА-СТАНДАРТОВ:** н/п. `AGENTS.md` dev-harness не объявляет `docs/ARCHITECTURE.md`/`docs/CODING-STANDARDS.md`.
- **СВЕРКА-АРХИТЕКТУРЫ:** н/п. В контракте «АРХИТЕКТУРА: н/п — станционная дверь». Модели, `bindings.json` и операций нет, diff модели отсутствует. Дельта не вводит писателей и модулей, долг уменьшен удалением дубля.
- **Предмет-сверка FAST-TRACK (R-1012/R-1018):** класс рисковый, не занижен. Маршрут полный.
- **sourceCanon:** не объявлен.

## 10. Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Rev259b` → rc 0:

```
reviewer	anthropic/claude-opus-5-5	allowed	Rev259b	0abee4731c6f4d5b480b46b6e96cf602b4f1c517
reviewer	anthropic/claude-opus-5-5	allowed	Rev259b	0abee4731c6f4d5b480b46b6e96cf602b4f1c517
```

Назначение: `config/agent_models.json` roles.reviewer → tiers.audit → `@opus`. Модель-факт та же, фолбэка не было.

## 11. NOT_RUN

- CI на точном HEAD 0abee4731. Носитель #1831 ещё на c5febce2b (§9). Перед done orchestrator обязан пересобрать носитель на OBJECT и предъявить зелёный шаг 259 на его HEAD. Этот accept CI не заменяет.
- Живой GitHub API merge, продуктовые репозитории, релиз — не запускались.
- `zamok_predmeta.sh --sudit` — не запускался, по заданию.
- Локально не запускались: `--installation`, `context.py`/`check_context.sh`, `reviewer_regression.py`, 258 `--stabs`, `hygiene.sh`, `verify_ci_parity.sh`, полный `check_zones.sh` без `--incr`.
- Собственная мутация по Б-2 не делалась: задание — одна мутация, и она по Б-1. Для Б-2 использованы evidence architect и mut1/mut3 Rev259a.
