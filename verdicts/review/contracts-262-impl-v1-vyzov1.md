accept
OBJECT=be4a29e1e4586a2e9b42b8985d5c8d12b8586e0d
КЛАСС=рисковый

СУД: repo=dev-harness; предмет=262; фаза=реализация v1; роль=reviewer; вызов=1 (полный); сессия=Rev262; модель=anthropic/claude-opus-5-5; ветка=wip/262/reviewer; копия=/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/t5e7f4843e/m. sourceCanon не объявлен. Политика testFinding=residual. Живые рестарты не запускались, стенд и сервисы не тронуты, push не делался.

Находки (reslop): `.review/2026-12-20-2621.md`, status: done. Блоков нет, есть 3 остатка (architect) и 2 совета.

## 1. Область правки, identity, атомарность

```
$ git rev-parse HEAD
be4a29e1e4586a2e9b42b8985d5c8d12b8586e0d
$ git log --format='%H %an <%ae> | %cn <%ce> | %s' c61dcac23..HEAD
be4a29e1e… implementer <implementer@dev-harness.local> | implementer <implementer@dev-harness.local> | implementer 262: ORCH_REPO_ROOT — дверь перезапуска сессий проектов (Н-456)
$ git diff --stat c61dcac23..HEAD
 .omp/agents/orchestrator.md |  2 ++
 roles/orchestrator.md       |  2 ++
 scripts/orch_restart.sh     | 66 ++++++++++++++++++++++++++++++++++++++-------
 3 files changed, 61 insertions(+), 9 deletions(-)
$ git show 'frozen/contracts/262/1^{commit}:contracts/…' | grep -n 'ЗОНА implementer'
66:ЗОНА implementer: scripts/orch_restart.sh roles/orchestrator.md .omp/agents/orchestrator.md
$ git diff --name-only c61dcac23..HEAD -- fixtures contracts registry .github | wc -l
0
$ git merge-base --is-ancestor 'frozen/contracts/262/1^{commit}' HEAD   → rc 0 (ce591a9a4; между тегом и c61dcac23 только реестр 212)
$ git diff --quiet 'frozen/contracts/262/1^{commit}' HEAD -- contracts/262-dver-perezapuska-proektov.md   → rc 0
$ git diff --stat 'frozen/contracts/262/1^{commit}' HEAD -- fixtures/workshop_project/restart_project_262/   → пусто
$ git show c61dcac23:scripts/orch_restart.sh | sha256sum
e1a362ebd4fbb56e95c05a184fb7238851fc9033c7c0bcc45a613d8ba02ce547   (= исходная дверь контракта)
```

Все изменённые пути лежат в ЗОНА implementer. fixtures/contracts/registry/.github не изменены. Автор равен коммиттеру (implementer). Задача одна, коммит один, ссылка на предмет есть. Проверки и фикстуры автор не менял, их правки на OBJECT нет. Норма роли (roles/orchestrator.md) правится по объявленной ПРОВОДКА, это не тихая правка (п. 6).

## 2. Реализация против обязательств (чтение диффа + своя мера)

- И1. `ORCH_REPO_ROOT` читается в одном месте (`scripts/orch_restart.sh:104-120`). Не абсолютный путь даёт отказ (`case /*`). Канонизация физическая и один раз: `$(cd -- … && pwd -P)` (:112). Затем проверяется, что путь — корень рабочего дерева: `git -C … rev-parse --show-toplevel` равен корню, сравнение строковое `[ = ]`, без glob. Все отказы rc 2 с префиксом `NOT_IMPLEMENTED: ORCH_REPO_ROOT:`. Блок стоит до lib_session, до разбора identity и до любого следа, маркера или GC. Fallback нет. `unset GIT_DIR GIT_WORK_TREE …` (:68) выполняется раньше блока.
- И2. `g()` = `git -C "$REPO_ROOT"` (:122). sanity, HEAD, origin/main, porcelain, автор и %ct HANDOFF.md и `worktree list` идут через `g`. `[ -f "$REPO_ROOT/HANDOFF.md" ]` (:327). Детектору передаётся `--check "$REPO_ROOT"` (:428), GC — `--root "$REPO_ROOT"` (:438). Собственный корень исключается сравнением с `$REPO_ROOT` (:445). Исполняемый код check_no_leak/gc/lib_session берётся по-прежнему из `$ROOT/scripts/…` (:158-166, :428, :438).
- И3/И5. Порядок ног не изменён. Швы MARKER/TRACE/SESS_DIR (:73-82) и подключение passwd-HOME 088 в дельте не участвуют. Новых env, кроме ORCH_REPO_ROOT, нет.
- И4. При unset/empty `REPO_ROOT="$ROOT"`. Байтовая эквивалентность станции — ниже, своей мерой.

Своя проба `.rev262-scratch/own_probe.py`: свои Git-миры установки и проекта. Установка — копия `scripts/` OBJECT. Установка нарочно впереди своего origin/main, в проекте лежат ловушки `scripts/{check_no_leak,gc_agent_branches,lib_session}.sh`, которые при исполнении пишут sentinel. Сырой вывод (rc 0):

```
CASE green-plain OK {"rc": 0, "out": "ПЕРЕЗАПУСК: маркер поставлен\n", "err": "", "garbage_left": false, "sentinel": [], "pwned": false}
CASE green-symlink-slash OK {"rc": 0, "out": "ПЕРЕЗАПУСК: маркер поставлен\n", "err": "", "garbage_left": false, "sentinel": [], "pwned": false}
CASE green-meta-unicode OK {"rc": 0, "out": "ПЕРЕЗАПУСК: маркер поставлен\n", "err": "", "garbage_left": false, "sentinel": [], "pwned": false}
CASE green-cwd-install-gitdir OK {"rc": 0, "out": "ПЕРЕЗАПУСК: маркер поставлен\n", "err": "", "garbage_left": false, "sentinel": [], "pwned": false}
CASE project-ahead OK {"rc": 1, "out": "", "err": "ОТКАЗ: HEAD расходится с origin/main\n"}
CASE project-behind OK {"rc": 1, "out": "", "err": "ОТКАЗ: HEAD расходится с origin/main\n"}
CASE invalid-relative OK {"rc": 2, "out": "", "err": "NOT_IMPLEMENTED: ORCH_REPO_ROOT: требуется абсолютный корень репозитория\n"}
CASE invalid-relative-dot OK {"rc": 2, "out": "", "err": "NOT_IMPLEMENTED: ORCH_REPO_ROOT: требуется абсолютный корень репозитория\n"}
CASE invalid-missing OK {"rc": 2, "out": "", "err": "NOT_IMPLEMENTED: ORCH_REPO_ROOT: нет каталога\n"}
CASE invalid-file OK {"rc": 2, "out": "", "err": "NOT_IMPLEMENTED: ORCH_REPO_ROOT: нет каталога\n"}
CASE invalid-plain-dir-in-copy OK {"rc": 2, "out": "", "err": "NOT_IMPLEMENTED: ORCH_REPO_ROOT: требуется корень рабочего репозитория\n"}
CASE invalid-nongit-outside OK {"rc": 2, "out": "", "err": "NOT_IMPLEMENTED: ORCH_REPO_ROOT: нет рабочего репозитория\n"}
CASE invalid-bare OK {"rc": 2, "out": "", "err": "NOT_IMPLEMENTED: ORCH_REPO_ROOT: нет рабочего репозитория\n"}
CASE invalid-subdir OK {"rc": 2, "out": "", "err": "NOT_IMPLEMENTED: ORCH_REPO_ROOT: требуется корень рабочего репозитория\n"}
CASE invalid-dotgit OK {"rc": 2, "out": "", "err": "NOT_IMPLEMENTED: ORCH_REPO_ROOT: нет рабочего репозитория\n"}
CASE valid-no-handoff OK {"rc": 2, "err": "NOT_IMPLEMENTED: нет HANDOFF.md\n"}
CASE valid-no-origin OK {"rc": 2, "err": "NOT_IMPLEMENTED: нет origin/main\n"}
CASE valid-no-commit OK {"rc": 2, "err": "NOT_IMPLEMENTED: в /…/proj-nocommit нет ни одного коммита\n"}
CASE live-subagent OK {"rc": 1, "err": "ОТКАЗ: живые субагенты: Sub1\n"}
CASE station-unset-empty-explicit OK {"unset": [1, "", "ОТКАЗ: HEAD расходится с origin/main\n"], "empty": [1, "", "ОТКАЗ: HEAD расходится с origin/main\n"], "explicit": [1, "", "ОТКАЗ: HEAD расходится с origin/main\n"]}
CASE install-unchanged OK
OWN_CASES 21 BAD 0 []
```

Зелёные случаи проверяют маркер, обновлённый след, удалённый GC чистый мусорный worktree проекта и пустой sentinel: проектные скрипты не исполнялись. Путь metachar — `proj $(touch PWNED) \`x\` * ? [a] "q" ;& Ж/`, PWNED не создан. В green-cwd-install-gitdir cwd = установка, при этом экспортированы `GIT_DIR`/`GIT_WORK_TREE` на установку. Невалидные корни проверены при отсутствующем следе: след не создан, маркера нет, мусорный worktree соседнего проекта на месте, stderr ровно одна строка. install-unchanged — отпечаток файлов, refs и worktree установки до и после всех случаев. Первый прогон пробы дал 2 BAD по моим ошибкам во входах. (1) Журнал субагента лежал в подкаталоге, а не в `<sess>/*.jsonl`. (2) В пути был `|`, а `|` контракт исключает из конформных путей. Результат на `|`: rc 1 `ОТКАЗ: мусорный worktree: …`, маркера нет, ложной зелени нет (совет С-2). Ожидания я исправил по документированным швам, дверь не менялась.

Своя проба `.rev262-scratch/cfg_probe.py`: `ORCH_REPO_ROOT=<proj>/sub` при экспортированной `GIT_CONFIG_COUNT=1 core.worktree=<proj>/sub` → `rc=2 stderr='NOT_IMPLEMENTED: ORCH_REPO_ROOT: требуется корень рабочего репозитория\n' marker=False`. Без формулы результат тот же. GIT_CONFIG_* корнем не становится (Н-199).

Станция, своя мера `.rev262-scratch/station_cmp.py`: дверь BASE c61dcac23 против двери OBJECT в одинаковых мирах. Из stderr вычитается только путь мира (`<I>`).

```
STATION green unset BASE_RC 0 OBJ_RC 0 BYTE_EQUAL True stderr='' stdout='ПЕРЕЗАПУСК: маркер поставлен\n' marker=True
STATION green empty BASE_RC 0 OBJ_RC 0 BYTE_EQUAL True stderr='' stdout='ПЕРЕЗАПУСК: маркер поставлен\n' marker=True
STATION ahead unset BASE_RC 1 OBJ_RC 1 BYTE_EQUAL True stderr='ОТКАЗ: HEAD расходится с origin/main\n' stdout='' marker=False
STATION ahead empty BASE_RC 1 OBJ_RC 1 BYTE_EQUAL True stderr='ОТКАЗ: HEAD расходится с origin/main\n' stdout='' marker=False
STATION dirty unset BASE_RC 1 OBJ_RC 1 BYTE_EQUAL True stderr='ОТКАЗ: porcelain непуст\n' stdout='' marker=False
STATION dirty empty BASE_RC 1 OBJ_RC 1 BYTE_EQUAL True stderr='ОТКАЗ: porcelain непуст\n' stdout='' marker=False
STATION author unset BASE_RC 1 OBJ_RC 1 BYTE_EQUAL True stderr='ОТКАЗ: HANDOFF.md изменён не этой сессией\n' stdout='' marker=False
STATION author empty BASE_RC 1 OBJ_RC 1 BYTE_EQUAL True stderr='ОТКАЗ: HANDOFF.md изменён не этой сессией\n' stdout='' marker=False
STATION no-handoff unset BASE_RC 2 OBJ_RC 2 BYTE_EQUAL True stderr='NOT_IMPLEMENTED: нет HANDOFF.md\n' stdout='' marker=False
STATION no-handoff empty BASE_RC 2 OBJ_RC 2 BYTE_EQUAL True stderr='NOT_IMPLEMENTED: нет HANDOFF.md\n' stdout='' marker=False
STATION_CASES 10 DIFF 0
station_cmp rc=0
```

## 3. ПРОВОДКА и производная

```
норма из frozen (regex «^- role=roles/orchestrator.md «(.*)»$»): 488 байт
roles_exact_lines 1      (строка roles/orchestrator.md:333 побайтно равна норме)
agents_exact_lines 1     (.omp/agents/orchestrator.md — та же строка)
$ node scripts/gen-harness.ts --check
харнес соответствует roles/ (13 ролей)
gen_check rc=0
$ bash scripts/check_provodka.sh . contracts/262-dver-perezapuska-proektov.md
provodka rc=0
```

Строка стоит в разделе `## Автоперезапуск orch-loop и два слота` (roles/orchestrator.md:321). Прежняя строка вызова 072 (:326) не тронута: у обоих файлов numstat `2 0`. Канал (038): норма поведенческая, идёт role-каналом в роль ведущей сессии. Производную пишет генератор, второго источника нет.

## 4. Своя мера батарей (OBJECT, `nice -n 10`, последовательно; load1 перед стартом 5.93)

```
repo rc=0 secs=18          (B --repo .)
case_ahead rc=0 secs=1     (B --repo . --case project-install-ahead)
model rc=0 secs=18         (B --model)
stabs rc=0 secs=37         (B --stabs)
catalog rc=0 secs=0        (B --catalog → «CELLS 50 STABS 16»)
sintaksis rc=2 secs=0      (B --sintaksis без VALIDATE_STD_SHELLCHECK → «VALIDATOR_MISSING: shellcheck»)
model_compat rc=0 secs=95  (B --model --compat)
repo_compat rc=0 secs=103  (B --repo . --compat)
check_context rc=0 secs=2
b234 rc=0 secs=50          (red_vynos_znachenij_234.sh --repo .)
$ VALIDATE_STD_SHELLCHECK=<pinned 0.11.0> B --sintaksis
SYNTAX
sintaksis_pinned rc=0
```

Без pinned shellcheck `--sintaksis` отвечает rc 2 `VALIDATOR_MISSING`. Это честный отказ инструмента, а не зелень. Лист сдачи задаёт pinned `VALIDATE_STD_SHELLCHECK` явно.

Хвосты (сырые):
```
repo.out:   CELLS 50 FAILURES 0       repo.err: 0 байт
model.out:  CELLS 50 FAILURES 0
stabs.out:  CELLS 50 FAILURES 0 … STABS 16 ZHIVYH 0     stabs.err: 0 байт
case_ahead: GREEN project-install-ahead {… "rc": 0, "stdout": "ПЕРЕЗАПУСК: маркер поставлен\n", "stderr": "", "calls": [[…/installation/scripts/check_no_leak.sh, ["--check", …/project]], [ …/installation/scripts/gc_agent_branches.sh, ["--root", …/project]] …}
            CELLS 1 FAILURES 0
check_context: SOURCE_SHA256 e1a362eb…ce547 / FROZEN_SOURCES 54 INTERSECTIONS 79
b234:       KLETKI 48 KRASNYH 0      b234.err: 0 байт
```

Счёт клеток я считал отдельной командой по выводу, а не по итоговой строке батареи:
```
repo:  GREEN=50 RED=0
model: GREEN=50 RED=0
stabs: STAB_LINES=16 ALL_TRUE=16 (NAMED_RED/CONTROL/HONEST_NEIGHBOR True) STABS_GREEN_CONTROL=50
repo_compat  COMPAT=4 EQ=4   (072, 080, 088 D0–D11, verify_antiplacebo --scope orch_restart; «BEFORE_RC 0 AFTER_RC 0 BYTE_EQUAL True»)
model_compat COMPAT=4 EQ=4
b234 OK=48 (+5 строк SHORT_PROFILE … OK, 1 DASHBOARD_CHECKOUT absent OK)
```

Это совпадает с заявленным у adversary (`CELLS 50 FAILURES 0`, `STABS 16 ZHIVYH 0`), с листом (`CELLS 50 STABS 16`) и с critic (`FROZEN_SOURCES 54 INTERSECTIONS 79`).

Красное своей мерой: та же батарея против двери BASE c61dcac23 (`git archive c61dcac23 scripts fixtures` → `.rev262-scratch/base-tree`):
```
repo_base rc=1
CELLS 50 FAILURES 33         (grep: RED=33 GREEN=17)
case_ahead_base rc=1
RED project-install-ahead {"cell": "project-install-ahead", "ok": false, "errors": ["RESULT", "MARKER", "DELEGATION_ROOT"], "rc": 1, "stdout": "", "stderr": "ОТКАЗ: HEAD расходится с origin/main\n", "calls": []}
CELLS 1 FAILURES 1
```
На BASE барьер красный (33, как в листе), на OBJECT зелёный (0).

```
$ bash -n scripts/orch_restart.sh
bash_n rc=0
$ shellcheck(0.11.0) scripts/orch_restart.sh            → rc=1: SC2034 gc_rc (:438), SC2034 wt_head (:443)
$ git show c61dcac23:scripts/orch_restart.sh | shellcheck -  → rc=1: SC2034 gc_rc (:390), SC2034 wt_head (:395)
```
Оба SC2034 были и на BASE, номера строк сдвинуты на +48. Новых замечаний нет.

Формы контракта на OBJECT:
```
check_spec_ready      OK        rc=0
check_precision_gate  OK        rc=0
check_threat_model    модель угроз: секция валидна (ЗАЩИЩАЕТ 4 буллет(ов), НЕ ЗАЩИЩАЕТ 5 буллет(ов))  rc=0
check_ceilings        потолки в порядке  rc=0
check_provodka --grammar  rc=0
```

check_sdacha на OBJECT (остаток О-1):
```
$ SDACHA_BUDZHET_SEK=7200 SDACHA_TIMEOUT_SEK=4200 VALIDATE_STD_SHELLCHECK=<pinned> nice -n 10 bash scripts/check_sdacha.sh . contracts/262-dver-perezapuska-proektov.md --run
(load1 5.86, 144 с)
sdacha rc=1
ОТКАЗ: строка 9: фактический rc=0 ≠ заявленного 1: bash fixtures/workshop_project/restart_project_262/red_restart_project_262.sh --repo .
```

## 5. Остатки

- ОСТАТОК: НЕ ЗАЩИЩАЕТ-1 (ошибочный корень, сессия или маркер от caller; ловец «роль и reviewer проверяют живой вызов») — не укусил. Живого проектного вызова в дельте нет. Норма роли (roles/orchestrator.md:333) требует передавать все три шва сессии и явный корень. Станционные умолчания проектной изоляцией не объявлены.
- ОСТАТОК: НЕ ЗАЩИЩАЕТ-3 (субагент, молчащий >120 с; гонки Git/FS; ловец оператор/reviewer) — не укусил. lib_session.sh и порог 120 с в дельте не тронуты, порядок ног тот же.
- ОСТАТОК Crit262c (К-03, compat без 234, мутант ORCH_MARK) — не укусил. `MARKER=` (:73) не изменён, ORCH_MARK в двери нет, батарея 234: rc 0 `KLETKI 48 KRASNYH 0`. Передан architect (.review О-3).
- ОСТАТОК Adv262 (К-08/К-09, мутант `--ignore-submodules=all` не пойман) — не укусил. Строка porcelain (:386) равна BASE. Остаток к батарее, передан architect (.review О-2).
- Совет adversary про GIT_CONFIG `status.showUntrackedFiles=no` относится к семантике Git, которая была ещё на BASE (adversary показал, что BASE ведёт себя так же). Дельта 262 его не вводит, и он не блок.

## 6. Строки норм

СВЕРКА-СТАНДАРТОВ: н/п. AGENTS.md станции не объявляет документа архитектуры и стандарта кода (поиск `ARCHITECTURE.md|CODING-STANDARDS` в AGENTS.md пуст). Механические проверки (bash -n, shellcheck, gen --check) — в §4.
СВЕРКА-АРХИТЕКТУРЫ: н/п. Контракт объявляет `АРХИТЕКТУРА: н/п — станционный Bash CLI, не продуктовая операция 188`. bindings.json и модель в дельте не тронуты (3 пути, §1). Новых писателей и операций нет. Долг не расширен: новый ввод один (ORCH_REPO_ROOT), исполняемые зависимости прежние.
Мобильный экран: н/п. FAST-TRACK: н/п (класс рисковый, быстрый маршрут не заявлен).

Паразитная сложность (050), по артефактам дельты:
- Блок выбора корня `scripts/orch_restart.sh:104-120` + переменная REPO_ROOT + читаемая env ORCH_REPO_ROOT. (1) Свойство: И1/И2, явный выбранный корень, отличный от корня кода. (2) Состояние одно, REPO_ROOT, видимое: оно попадает в argv детектора и GC и в текст отказов. (3) Файлов, меняющихся вместе: 1 (дверь), плюс норма роли с производной. (4) Интерфейс: +1 env, 4 именованных отказа rc 2, за ними канонизация и проверка корня рабочего дерева. Интерфейс не растёт быстрее функции. (5) Потребители — 35 клеток project-* батареи (`grep -c "^GREEN project-" repo.out` = 35; станционных 15) и ПРОВОДКА. Грамматику не повторяет: используются `pwd -P` и `rev-parse --show-toplevel`, второго resolver нет. ESSENTIAL.
- Строка нормы роли и её производная — ESSENTIAL (ПРОВОДКА требует её дословно, производную пишет генератор).
- Двойной комментарий (шапка :8-22 и блок :91-103) — ACCIDENTAL. Это совет С-1: фрагмент назван, но отсутствующего свойства нет, поэтому не блок.

## Вывод

accept. OBJECT выполняет И1–И5 для конформных входов. Это проверено своей мерой: собственные миры, невалидные корни, ловушки в проектных scripts/, байтовая станция против BASE, полная батарея 262 и compat, батарея 234, ПРОВОДКА и генератор. На BASE та же батарея красная (33). Блокирующих находок нет. Остатки О-1…О-3 идут в очередь architect. О-1 (after-строки листа сдачи) закрыть до повторного `check_sdacha --run`, если оно понадобится.
