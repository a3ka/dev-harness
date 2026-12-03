accept
OBJECT=09d6754b6f6c91580b81af09cd72d45d1c393c38
СУД: repo=dev-harness; предмет=171; фаза=реализация v2 (frozen/contracts/171/2); роль=reviewer; вызов=2 (узкий scoped-повтор: «1 полный + не более 1 scoped», reviewerCalls=2); модель-план=назначение реестра роли reviewer; модель-факт=anthropic/claude-opus-5-5 (по среде судьи; сверка по трассе — оркестратор); сессия=Reviewer171c; SHA=09d6754b6f6c91580b81af09cd72d45d1c393c38; предыдущий=verdicts/review/contracts-171-impl-v2-vyzov1.md (FAIL на OBJECT 815cda9ff; ветка wip/171/reviewer-b на origin, коммит f7d194a80); исключение=нет
Независимость: авторы — Architect171h (architect, клетки), Implementer171h (implementer), orchestrator (перенос). Судья — роль reviewer, не автор.
Находки: `.review/2026-12-03-1713.md` (status: ready). Блоков нет. Остатки О-3 (перенос), О-4, О-5; советы С-1, С-2.

# 171 ODIN-KLASS — суд реализации v2, reviewer, вызов 2 (узкий scoped)

**Итог — accept реализации.** Оба блока Reviewer171b закрыты на OBJECT. Проверено собственными пробами, четырьмя мутациями production и командами контракта на копиях ledger.

**Б-1.** Helper судит карту committed FAIL по её собственному blob: `scripts/lib_klass_nahodki.py:168-172` — `karta_tekst_bloha "$2" "$3"`, затем `karta_proverit "$text" "$2" "$4" --content`. HEAD-версия пути её больше не подменяет. Отказ инструмента карты идёт в rc 2, а пропуск остаётся только для невалидного СОДЕРЖИМОГО.

**Б-2.** Восемь команд «Кандидат v2» rc 2 не дают:
- station2: critic, adversary и reviewer — rc 1 `ОТКАЗ: ODIN_KLASS …`; arbiter — rc 0;
- station1: critic — rc 1, но за 731.6 с; arbiter — rc 0.

Ledger и HEAD неизменны.

**Что остаётся (остатки с ловцами):**
- О-3 — дрейф пересечений frozen-контракта (`context.py` rc 1). Зона architect/владельца, до done.
- О-4 — у ветви `exit 3` нет различающей клетки.
- О-5 — дверь на ledger станции 1 отвечает ~12 минут. Контракт 171 бюджета времени не задаёт, rc 2 не возникает.

## Среда

- Копия (pwd): `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/t9c02c92ce/m`.
- `git switch -C wip/171/reviewer 09d6754b6…` → rc 0, `git rev-parse HEAD` = OBJECT.
- `bash scripts/pre_judge.sh setup --repo <копия> --object 09d6754b6… --subject 171 --role reviewer` → rc 0: `JUDGE_SCRATCH=<копия>/tmp/j`, `JUDGE_BRANCH=wip/171/reviewer`.
- Scratch — `<копия>/.rv171c-scratch/`, TMPDIR=`.rv171c-scratch/tmp`:
  - `git clone ssh://git@github.com/a3ka/dev-harness.git …/clone` → rc 0;
  - `git fetch origin main wip/int-171/orchestrator-d wip/171/reviewer-b wip/171/orchestrator-d --tags --force` → rc 0;
  - `git checkout --detach 09d6754b6…` → HEAD = OBJECT = `origin/wip/171/orchestrator-d` = `origin/wip/int-171/orchestrator-d`.
- Деревья:
  - `clone` — OBJECT;
  - `pre` — worktree `5bf6d137f`: production 815cda9ff и клетки architect, `git diff --quiet 815cda9ff -- scripts` rc 0;
  - `mut` — worktree OBJECT для мутаций;
  - `ref` — `build.reference()` OBJECT.
- Батареи и двери шли строго по одной.
- Копии ledger:
  - `cp -R /tmp/dev-harness-verify/Consult171r/tmp/state-original T/state-station2` (sha256 `2d3ac3ae…`);
  - `cp -R …/state-station1 T/state-station1` (`99c0e606…`);
  - живой ledger этой станции `cp /home/harness/.local/state/dev-harness-sessions/c907157c/zamok/uchet.jsonl T/state-live/` (`db85ece2…`, 821635 байт).

  Живой state не тронут.

## 1. Область и атомарность

`git log --no-merges --format='%h %an|%cn|%ae|%ce %s' 815cda9ff..09d6754b6`:
```
09d6754b6 implementer|implementer|implementer@dev-harness.local|implementer@dev-harness.local 171: карта committed FAIL судится по своему blob (реестр 232), не по HEAD-версии пути
5bf6d137f architect|architect|architect@dev-harness.local|architect@dev-harness.local 171: красные миры committed blob и ошибок инструмента карты
```
- author==committer.
- `git diff --stat 815cda9ff 09d6754b6` — 6 файлов, +235/−45:
  - architect — только `fixtures/workshop_project/klass_nahodki_171/{SDACHA.md,build.py,committed.py(новый),probe.py,reference.py}` ⊆ ЗОНА architect;
  - implementer — только `scripts/lib_klass_nahodki.py` (+32/−10) ⊆ ЗОНА implementer.
- `git diff --quiet 815cda9ff 09d6754b6 -- contracts/171-odin-klass-povtor-klassa-nahodki.md` → rc 0: контракт не менялся.
- Одна задача — один коммит у каждого автора. Область соблюдена.

**Изменения существующего у architect** (назвать обязан). Ослабления прежних 57 клеток нет.

- `probe.py`: только +5 строк — импорт `committed`, `CASES += COMMITTED_CASES`, диспетчер в `cell()`. Удалённых строк 0.
- `build.py`:
  1. Новый `GRAMMAR_BASE=815cda9ff` для `GRAMMAR_FILES`. Reference теперь берёт `lib_karta_sdachi.sh` (грамматика 232) и замыкание её читателя реестра с этого SHA, а не с BASE aaf59bc7b. Это смена оракула для ВСЕХ клеток, не только новых.
  2. В `MUTATIONS['accept-is-fail']` к существующим связям добавлены три (`blob-side-accept`, `blob-archive-accept`, `blob-deleted-accept`).
  3. Добавлены три стаба.
- `reference.py` — две правки существующей логики:
  - `diff-tree --diff-filter=d`: удаляющий коммит больше не предъявляется как blob. Прежнее ограничение reference `TOOL_UNAVAILABLE` на удаляющем коммите, отмеченное в вызове 1, снято;
  - вызов карты: blob → `karta_tekst_bloha` → `karta_proverit … --content` вместо трёхаргументного.
- Своя мера (AST литералов 815cda9ff против OBJECT, другой командой):
  - `old 27 new 30`; `old keys changed in dict literal: []`; добавлены `blob-uses-head`, `karta-ignore-stderr`, `karta-tool-continue`;
  - `CASES/HIST equal: True`.

  Прежние 27 стабов, их 45 связей и 57 клеток литерально те же. Смена оракула (1) не ослабляет их: все 57 зелёные на `--model` и на production, ни одна прежняя связь не умерла (`ZHIVYH=0`).

## 2. Б-1 закрыт — сырой вывод

W = `bash fixtures/workshop_project/klass_nahodki_171/red_klass_nahodki_171.sh`.

| Где | Команда | rc | с | Хвост |
|---|---|---|---|---|
| OBJECT | `W --repo .` | 0 | 56 | `KLETKI=70 ZELENYE=70 KRASNYE=0` |
| OBJECT | `W --model` | 0 | 51 | `KLETKI=70 ZELENYE=70 KRASNYE=0` |
| OBJECT | `W --stabs` | 0 | 94 | честный контроль 70/70; 58 строк `POIMAN`, в том числе `POIMAN blob-uses-head blob-side-fail RESULT_RC` … `POIMAN karta-ignore-stderr karta-stderr-error RESULT_RC`; `STABS=30 BINDINGS=58 ZHIVYH=0` |
| OBJECT | `W --catalog` | 0 | <1 | `CELLS=70 STABS=30 BINDINGS=58` |
| OBJECT | `VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck W --sintaksis` | 0 | <1 | `SYNTAX rc=0` |
| `pre` (production 815cda9ff + клетки architect) | `W --repo .` | 1 | 56 | `KLETKI=70 ZELENYE=62 KRASNYE=8` |

На `pre` красны ровно 8 клеток:
- blob-side-fail, blob-both-side-fail, blob-archive-fail, blob-deleted-fail — `RESULT_RC 0!=1` с предупреждением `вердикт не закоммичен … нет на HEAD`;
- blob-overwritten-fail, blob-heavy-head — `RESULT_RC 0!=1`, stderr пуст;
- blob-invalid-side, blob-invalid-overwritten — `RESULT_DIAG`: причина «не закоммичен» вместо «статус вне алфавита», либо предупреждения нет вовсе.

karta-tool-error и karta-stderr-error на 815cda9ff зелёные. Production тогда уже поднимал rc 2 (`KARTA_INVALID`), то есть О-2 был остатком теста, а не дефектом.

Своя мера счёта (AST, не печать батареи):
- `MUTATIONS keys 30`, литеральных связей 55, плюс `extend` 3 = 58;
- `CASES 43 + HISTORICAL_CASES 14 + COMMITTED_CASES 13 = 70`;
- строк POIMAN, сосчитанных по выводу `--stabs`, — 58.

Совпадает.

**Свои пробы** (`.rv171c-scratch/probe_rv.py`; миры — `world()/verdict()` probe.py семьи, вне батареи). Судят production `clone`, reference `ref` и `pre`; `python3 -B ../probe_rv.py . . ../ref ../pre` → rc 0, 18 с:
```
PROBE fail_on_side_branch        clone rc=1 'ОТКАЗ: ODIN_KLASS К-06' | ref rc=1 то же | pre rc=0 ПРЕДУПРЕЖДЕНИЕ «…contracts-362-v1.md нет на HEAD»
PROBE both_on_side_branches      clone rc=1 'ОТКАЗ: ODIN_KLASS К-06' | ref rc=1 то же | pre rc=0 два «нет на HEAD»
PROBE fail_then_accept_same_path clone rc=1 'ОТКАЗ: ODIN_KLASS К-06' | ref rc=1 то же | pre rc=0 stderr=''
PROBE fail_file_deleted          clone rc=1 'ОТКАЗ: ODIN_KLASS К-06' | ref rc=1 то же | pre rc=0 «нет на HEAD»
PROBE both_deleted_archive_ref   clone rc=1 'ОТКАЗ: ODIN_KLASS К-06' | ref rc=1 то же | pre rc=0 два «нет на HEAD»
PROBE control_invalid_off_head   clone rc=0 stderr='ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED {"commit":"e2a0a554ae6f68da111c26df01e6a139100067dd","path":"verdicts/critic/contracts-362-v1.md","reason":"статус вне алфавита (чисто|блок|н/п|ссылка) или нет « — »: К-17: проверены гейты выше"}' | ref — побайтно то же | pre rc=0, причина «нет на HEAD»
PROBE control_invalid_off_head_plus_repeat clone rc=1 то же предупреждение + 'ОТКАЗ: ODIN_KLASS К-06' | ref — побайтно то же | pre rc=0
head_ledger_same=True во всех (каждый мир, каждый судья)
```
Миры:
- `fail_on_side_branch` — FAIL 362 на `wip/362/critic`, HEAD на основной линии;
- `both_on_side_branches` — оба FAIL на своих ветках;
- `fail_then_accept_same_path` — FAIL 361 позже переписан тем же путём на accept с `К-06: чисто`;
- `fail_file_deleted` — FAIL 362 удалён `git rm`;
- `both_deleted_archive_ref` (новый) — FAIL 361 удалён на HEAD, FAIL 362 живёт только на `refs/remotes/origin/archive/362/critic-fail`;
- контроли — невалидная по содержимому карта 362 вне HEAD, отдельно и при действительном повторе 361+363 вне HEAD.

Политика v2 цела: пропуск только по содержимому, адрес — полный SHA коммита карты, повтор по остальным картам даёт rc 1 после предупреждения.

## 3. Мутации production (worktree `mut`, по одной; `git checkout -- scripts/lib_klass_nahodki.py` после каждой, `git status --short` пуст)

Применитель — `.rv171c-scratch/mut.py` (якорь обязан встретиться ровно один раз).

| Мутант | Замена в `scripts/lib_klass_nahodki.py` | `W --repo .` | rc | Итог |
|---|---|---|---|---|
| (a) трёхаргументный вызов по пути/HEAD | `:170` `karta_proverit "$text" "$2" "$4" --content` → `karta_proverit "$text" "$2" "$4"` | KRASNYE=8 (те же 8 blob-*, что на `pre`) | 1 | **пойман** |
| (b) отказ инструмента карты — в пропуск | `:253` `raise RuntimeError('KARTA_UNAVAILABLE ' …)` → `continue` | KRASNYE=2: karta-tool-error `RESULT_RC (0,'','')`, karta-stderr-error `RESULT_RC (0,'','')` | 1 | **пойман** |
| (c) stderr парсера игнорируется | `:242` `… and p.stdout and not p.stderr:` → `… and p.stdout:` | KRASNYE=1: karta-stderr-error `RESULT_RC (0,'','ПРЕДУПРЕЖДЕНИЕ: …KARTA_SKIPPED …')` | 1 | **пойман** |
| (d) пропуск шире (валидная карта в грамматике пропускается) | `:242` `p.returncode == 1 and …` → `p.returncode in (0, 1) and …` | KRASNYE=51 (repeat, receipts, prepare/precritic/spawn-wiring, historical-*, blob-*) | 1 | **пойман** |
| (b2, своя) отказ `karta_tekst_bloha` на blob карты выдан за содержимое | `:169` `exit 3; }` → `exit 1; }` | KRASNYE=0 | **0** | **жив** — остаток теста О-4 |

Время прогонов (a)–(d) — 55–66 с каждый.

Мутант (b2) не блок по `testFinding=residual`. Production честен: rc 3 ≠ 1 ведёт в `KARTA_UNAVAILABLE` → rc 2. Различающей клетки нет:
- karta-tool-error роняет весь дочерний bash до `karta_tekst_bloha`;
- ошибка Git в `cat-file` пишет stderr и ловится признаком `not p.stderr` и без exit 3.

Мутант достижим только при отказе читателя реестра 232 на blob самой карты: `KARTA_REGISTRY_INVALID …` идёт в stdout, rc 1, stderr пуст (`scripts/karta_registry.py:54-56`). Это битая установка.

## 4. Б-2 — восемь команд контракта (дословная форма; K = клон на OBJECT, T внутри копии; `live.py`)

```
uptime 11:18:21 load 0.60/16
state-station2 role=critic    rc=1 t=2.3s   warnings=1 stdout='' 'ОТКАЗ: ODIN_KLASS К-03,К-04,К-07,К-08,К-09,К-10' head_ledger_same=True ledger_sha=2d3ac3ae3bfbbd38
state-station2 role=adversary rc=1 t=2.3s   warnings=1 (то же)
state-station2 role=reviewer  rc=1 t=2.3s   warnings=1 (то же)
state-station2 role=arbiter   rc=0 t=0.1s   warnings=0
  единственное предупреждение: {"commit":"a2e3f4ea7762b69a25a9967a99d9049235f0b9dc","path":"verdicts/critic/contracts-090-v2.md","reason":"статус вне алфавита (чисто|блок|н/п|ссылка) или нет « — »: К-05: чисто по дельте — …"}
uptime 11:18:34 load 0.70/16
state-station1 role=critic    rc=1 t=731.6s warnings=24 stdout='' 'ОТКАЗ: ODIN_KLASS К-01,К-02,К-03,К-04,К-05,К-06,К-07,К-08,К-09,К-10,К-14,К-15,К-16' head_ledger_same=True ledger_sha=99c0e6066a53dfa6
state-station1 role=arbiter   rc=0 t=0.1s   warnings=0
uptime 11:30:46 load 1.12/16
```
Station1 adversary/reviewer по отдельности как команды контракта не запускал. Обоснование по коду: `role` в `check()` читается ОДИН раз (`if role == 'arbiter': return 0`), дальше путь одинаков для critic/adversary/reviewer. Вместо этого reviewer прогнан обёрткой хронометража — тот же `check()` production, обёрнута только `karta` (`timed.py`):
```
TIMED state-station1 role=reviewer rc=1 total=730.4s karta_calls=137 karta_sum=729.3s max=71.3s
   71.3s rc=0 verdicts/critic/contracts-223-v1.md d9b889d56a48
   71.1s rc=0 verdicts/critic/contracts-223-v1.md ea8bbcace715
   70.9s rc=0 verdicts/critic/contracts-232-v1.md 39deb1ee7fc4
   70.9s rc=0 verdicts/critic/contracts-224-v1-vyzov2-fail.md 3242b3a0d8c2
   70.8s rc=0 verdicts/critic/contracts-229-v1.md e88fd06f5152
   70.6s rc=0 verdicts/critic/contracts-229-v1.md e88fd06f5152   (тот же blob — второй раз под другим коммитом)
   70.5s rc=1 …225-v1 e67d72a4e3f6 | 70.5s rc=1 …225-v1 2011000d1697 | 70.4s rc=1 …214-v1 8ecc6d714a56
   30.0s rc=0 …224-v2 | 30.0s rc=1 …225-v2 | 17.4s rc=1 …193-v3 | прочие ≤0.1 с
тот же отказ ОТКАЗ: ODIN_KLASS К-01,…,К-16; те же 24 предупреждения
```
- После обоих прогонов: `sha256sum T/state-station1/uchet.jsonl` = `99c0e606…`, `T/state-station2/uchet.jsonl` = `2d3ac3ae…` — равны исходным в `/tmp/dev-harness-verify/Consult171r/tmp/`. `git rev-parse HEAD` = OBJECT, `git status --short` пуст.
- Все 24 предупреждения station1 — отказы ПО СОДЕРЖИМОМУ: «карта 0 строк» ×11, «ссылка вне грамматики» ×4, «статус вне алфавита» ×4, «отсутствует вызов N» ×5 (подсчёт по выводу построчно). Ни одного «не закоммичен» или отказа инструмента. «Ссылка на отсутствующий вызов» И7 прямо относит к карте вне грамматики.
- Своя мера времени совпадает с докладом implementer (775–793 с) по порядку величины: 731.6 и 730.4 с при load ≈1/16.

**13-минутная дверь против текста контракта.**
- Строка приёмки «rc 2 недопустим» соблюдена.
- Бюджета времени двери контракт не задаёт: «бюджет 229» и «кап кругов» — счёт вызовов судей, «Frozen 192/193/208 и бюджет 229 сохраняются: новый отказ между предметами не ужесточает кап кругов».
- «Не зависает» в инвариантах нет. И4 требует rc 2 при «недоступности/таймауте инструмента карты» — так и есть: `subprocess.TimeoutExpired` ловится в `main()` → rc 2.
- Итог: не блок, а остаток О-5. Ловец — orchestrator перед установкой на станцию 1. Ускорение чтения реестра (`scripts/lib_karta_sdachi.sh:230` → `scripts/karta_registry.py:124-127` — `validate_std.sh json` на каждый blob фазы) — вне зоны 171.
- spawn-guard зовёт `--sudit` синхронно и без таймаута (`.omp/extensions/spawn-guard.ts:449-465`): спавн судьи на станции 1 будет ждать ~12 минут.

**`KARTA_TIMEOUT` 60→180 против И4.**
- Ветвь таймаута не изменена: `subprocess.run(…, timeout=KARTA_TIMEOUT)` → `TimeoutExpired` → `main()` → rc 2 `NOT_IMPLEMENTED: ODIN_KLASS_UNAVAILABLE`. Отказ инструмента по-прежнему rc 2; растёт только время до rc 2 при зависании (≤180 с на вызов).
- Запас: своя мера максимума одного вызова — 71.3 с из 180, то есть 2.5× при load ≈1/16. На достижимом состоянии И4 не ослаблен.
- Ложного зелёного от увеличения timeout нет: blob-heavy-head требует rc 1 К-06, а мутант (a) его красит.

## 5. Дверь prepare на копии живого ledger

Форма — как в вызове 1, раздел E: `bash scripts/pre_judge.sh prepare --repo <клон> --branch wip/171/orchestrator-d --sostojanie T/state-live --role reviewer`.

- Локальная `wip/171/orchestrator-d` = `origin/wip/171/orchestrator-d` = OBJECT.
- T/state-live — копия ЖИВОГО ledger этой станции `c907157c/zamok/uchet.jsonl` (sha256 `db85ece2…`, 821635 байт). Он новее копии station1 Consult171r (797760 байт).

Итог: **rc 1** за 734 с (load 0.82→1.91/16). 24 адресных предупреждения — те же, что на station1, все отказы по содержимому. Затем `ОТКАЗ: ODIN_KLASS К-01,К-02,К-03,К-04,К-05,К-06,К-07,К-08,К-09,К-10,К-14,К-15,К-16`. Дверь остановилась ДО публикации/OBJECT/START — rc 2 нет. После: `sha256sum T/state-live/uchet.jsonl` = `db85ece2…` (неизменен), HEAD клона = OBJECT.

Вызов 1 на этом месте давал rc 2 (таймаут 60 с). Теперь rc 1 — допустимый промежуточный исход строки «Кандидат v2».

**Последствие для rollout (оркестратору).** На живом SOST станции после установки каждый новый critic/adversary/reviewer получит rc 1 по 13 классам, и каждая дверь будет думать ~12 минут (О-5). Снятие — один arbiter: запись `ОДИН-КЛАСС: <JSON>` на КАЖДЫЙ класс (helper читает все такие строки одного committed-вердикта арбитра) с двумя SHA FAIL разных предметов. Это поведение, предписанное И2/И3, а не дефект.

## 6. Регресс затронутого (клон на OBJECT, по одной)

| Семья | Команда | rc | с | Хвост |
|---|---|---|---|---|
| gen | `bash scripts/gen_ci_steps.sh --check` | 0 | <15 | — |
| 171 | шаг `check:klass-nahodki-171-family-selftest` — пять команд п. 2 по одной (shellcheck pinned вместо curl) | 0 | 56+51+94+<1+<1 | см. п. 2 |
| 175 | шаг `check:tablo-demo-175-family-selftest` (`--repo . && --model && --stabs`) | 0 | 1 | 32 клетки `ok rc=0`, четыре контроля `CONTROL ctl-glob/ctl-fullpath/ctl-find/ctl-walk 32/32 ok` (дважды), 32 строки `175 STAB … caught @ …` |
| 208 (выбор) | шаг `check:zamok-object-predok-208-family-selftest` | 0 | 28 | `SUBJEKT 208: KLETKI 35 KRASNYH 0`, `MODEL 208: KLETKI 35 KRASNYH 0` ×2, `STABY 208: SVJAZI 73 ZHIVYH 0` |

193/226/229/054 не гонял: по заданию одна семья на выбор. Дельта вызова 2 — только `karta()` helper-а и семья 171, ни один из этих файлов дельта не трогает.

## 7. Остатки вызова 1

- **О-1** (клетки слепы к Б-1) — **закрыт**. 13 клеток blob-*/karta-*; на production 815cda9ff 8 красных; мутант (a) — 8 красных.
- **О-2** (iii-c/iii-d) — **закрыт**. Мутанты (b) и (c) красны своими клетками своей причиной `RESULT_RC`. Новый живой (b2) — О-4.
- **О-3** — **остаётся**:
  - `python3 fixtures/workshop_project/klass_nahodki_171/context.py` → rc 1 (15 с): `FROZEN_ZONE_ROWS=2553 OVERLAPS=174 MISSING=1`, `MISSING implementer .omp/agents/orchestrator.md 124`;
  - `SDACHA_TIMEOUT_SEK=1800 SDACHA_BUDZHET_SEK=3600 VALIDATE_STD_SHELLCHECK=<pinned> bash scripts/check_sdacha.sh . contracts/171-odin-klass-povtor-klassa-nahodki.md --run` → **rc 1**, 62 с: `ОТКАЗ: строка 30: фактический rc=1 ≠ заявленного 0: fixtures/workshop_project/klass_nahodki_171/context.py`. Это та же строка и причина, что в SDACHA у architect (59.88 с). `git status --short` клона после прогона пуст.
  - Оценка: красна строка приёмки «Форма: … context.py → rc 0 при доступном полном реестре». Это обязательство ФОРМЫ frozen-контракта: в нём нет строки ПЕРЕСЕЧЕНИЕ `implementer: .omp/agents/orchestrator.md — 124`. Текст контракта — зона architect, frozen.
  - Implementer закрыть это не может, дельта реализации путь не трогала. Поведения production (И1–И7) это не касается, CI PR зелёный (по учёту оркестратора).
  - Реализацию не блокирует. Блокирует **done**: строку формы нельзя объявить зелёной. Нужны решение владельца или v+1 пересечений (ловцы orchestrator/critic), а не правка этой пачкой.

## Блоки

Нет. Доказанного нарушения обязательства контракта на достижимом состоянии в дельте не найдено.

## Остатки и советы (подробно — `.review/2026-12-03-1713.md`)

- **О-3** (architect/orchestrator; перенос) — см. п. 7.
- **О-4** (architect; К-08; testFinding=residual) — мутант (b2) `exit 3 → exit 1` жив. Простая клетка: битый `registry/karta-exceptions.json` в установке субъекта → rc 2 без `KARTA_SKIPPED`.
- **О-5** (вне зоны 171; ловец orchestrator перед установкой, владелец реестра 232) — дверь на ledger станции 1 отвечает 731 с. Корень — `validate_std` на каждый blob фазы в `karta_index`. Повторная оценка одного и того же blob (`229-v1 e88fd06f5152` ×2) без запоминания.
- **С-1** (перенос, сужен) — в ветви ссылок `karta_index` отказ читателя реестра на blob ДРУГОГО вызова печатается в stdout с rc 1 без stderr (`scripts/lib_karta_sdachi.sh:230`). Helper пропустит такую карту как невалидную. Только при порче установки; у reference так же.
- **С-2** (implementer) — комментарий `:70-74` называет 71 с; своя мера максимума — 71.3 с. При росте истории фазы бюджет 180 с снова станет таймаутом И4 (rc 2, не ложный зелёный). Клеткой это не мерится — контракт этого не требует.

ОСТАТОК: НЗ-1 «неверная классификация судьёй / необязательная отсутствующая карта (cognitive-only)» — не укусил в дельте. Отсутствующая карта по-прежнему пропускается без догадки (`'## Карта классов' not in lines` → continue).
ОСТАТОК: НЗ-2 «потеря классификации пропущенной исторической карты (R-0480/V-0082; ловцы orchestrator/reviewer по адресным предупреждениям)» — не укусил. Все предупреждения на копиях ledger (1 на station2, 24 на station1) — отказы по содержимому в границе И7. Пропуска «не закоммичен» больше нет.
ОСТАТОК: НЗ-3 «внешний запуск LLM мимо ядра / подмена Git/PATH/state/авторства одним uid» — не укусил. Дельта не трогала автора (`%an`) и источники.
ОСТАТОК: НЗ-4 «два уже начавшихся суда до второго committed FAIL» — не укусил. Двери в дельте не менялись.
ОСТАТОК: НЗ-5 «непослушание роли обновлению/решению арбитра (cognitive-only)» — не укусил. Нормы в дельте не менялись.

## Паразитная сложность (050) по артефактам дельты

- **`scripts/lib_klass_nahodki.py`** (+32/−10) — ESSENTIAL: проще (a) не проходит 8 клеток, без различения 3/1 не проходит И4.
  - (1) свойство: И1/И7 — карта committed FAIL; И4 — отказ инструмента rc 2;
  - (2) нового состояния нет; `blob` — явный аргумент `karta()`, отдаётся `blob_stream` из того же `cat-file --batch`, второго чтения нет;
  - (3) правило в одном файле; число файлов, меняющихся вместе, не выросло;
  - (4) интерфейс `karta(root, repo, path, blob)` той же арности; внутренний код 3 не наружу — наружу те же rc 0/1/2;
  - (5) потребители — три двери и W.
- **`KARTA_TIMEOUT=180`** — ESSENTIAL под приёмку «rc 2 недопустим»: при 60 с вызовы по 70 с дают rc 2.
  - (1) свойство: И1 — раскрытая карта, плюс строка «Кандидат v2»;
  - (2) константа;
  - (5) потребитель — строка приёмки «Кандидат v2».
- **`committed.py`** (13 клеток одной семьёй) — ESSENTIAL:
  - (1) Б-1/О-1/О-2;
  - (2) миры в tmp, BASH_ENV — явный вход клетки;
  - (3) потребитель — прежний `cell()`, новый файл не дублирует грамматику (судит штатная);
  - (5) приёмка W.
- **`build.py` `GRAMMAR_BASE`/`GRAMMAR_FILES`** — ESSENTIAL: без замыкания reference падает rc 2 (SDACHA, «Наблюдение процесса»).
  - (1) reference обязан судить грамматикой 232 с реестром, иначе О-1;
  - (2) пин SHA явный;
  - (3) +1 место (список файлов замыкания) при смене версии оракула — названо architect.

СВЕРКА-СТАНДАРТОВ: AGENTS.md не объявляет документа архитектуры и стандарта кода (`docs/ARCHITECTURE.md`, `docs/CODING-STANDARDS.md` в дереве нет; вызов 1: `grep -nE 'ARCHITECTURE|CODING-STANDARDS' AGENTS.md` пусто). Сверка по разделам н/п.
СВЕРКА-АРХИТЕКТУРЫ:
- размещение прежнее — helper назван контрактом, правка внутри `karta()`/ветви пропуска;
- зависимости — та же штатная `lib_karta_sdachi.sh`, теперь в режиме `--content` с `karta_tekst_bloha` (реестр 232), то есть в штатном контракте 232 И8;
- писатели — не пишут: HEAD/ledger неизменны во всех пробах, восьми командах и prepare;
- операции — чтение и расчёт;
- `bindings.json` в дереве нет;
- долг не расширен;
- diff модели L0 — `АРХИТЕКТУРА: н/п`, `tooling/checks/cli.js` в дереве нет; находок L1–L3 нет.

Режим проекта 996 и мобильный экран — н/п.

## Что НЕ запускал

- Батарея 103 — запрещена заданием.
- Station1 adversary/reviewer как отдельные команды контракта — по коду путь идентичен critic. Reviewer прогнан хронометражной обёрткой того же `check()`, итог тот же.
- 193/226/229/054 — по заданию выборочно одна семья (п. 6).
- Rollout в станцию/mob/back/agent — оркестратор после ленда.

Стабы к ветвям привязывает architect по коду, НЕ проза контракта; контракт несёт инварианты + rc-команды.

## Карта классов

К-01: чисто — gen_ci_steps --check rc 0; W --catalog/--sintaksis rc 0; CI PR #1619 на OBJECT — учёт оркестратора до вызова.
К-02: чисто — вход: frozen/contracts/171/2 И1/И4/И7 и строка «Кандидат v2» сверены с кодом OBJECT; контракт не менялся (diff --quiet rc 0).
К-03: чисто — Б-1 закрыт: karta() судит committed blob через karta_tekst_bloha и karta_proverit --content; пять проб и два контроля совпали с reference.
К-04: чисто — 815cda9ff..09d6754b6: architect только семья 171, implementer только lib_klass_nahodki.py; author==committer.
К-05: чисто — восемь команд «Кандидат v2»: rc 1/0, rc 2 нет; prepare на копии живого ledger прогнан (п. 5).
К-06: чисто — отказ инструмента карты rc 2 (exit 3, stderr, таймаут), мутанты b/c пойманы; живой b2 — остаток теста О-4.
К-07: чисто — Б-2 закрыт: station2 rc 1 за 2.3 с, station1 rc 1 за 731.6 с, arbiter rc 0, ledger/HEAD неизменны.
К-08: чисто — мутанты a/b/c/d production красят свои клетки своей причиной; b2 жив — остаток О-4 (testFinding=residual).
К-09: чисто — вход: свой мир both_deleted_archive_ref и контроль невалидной карты вне HEAD при повторе.
К-10: чисто — сверены rc, оба потока, HEAD и ledger в пробах, командах и prepare (sha256 до/после равны).
К-11: чисто — свидетели: reference семьи и pre-дерево 815cda9ff, а не сам субъект.
К-12: чисто — грамматика только штатная lib_karta_sdachi.sh 232, своего парсера в дельте нет.
К-13: н/п — секретов в предмете нет.
К-14: чисто — честные эквиваленты: контроли invalid-off-head совпали с reference побайтно; accept вне HEAD остаётся rc 0 (клетки blob-*-accept).
К-15: чисто — 70/30/58 сверены AST build/probe/committed и подсчётом строк POIMAN; изменения существующего названы.
К-16: чисто — КЛАСС РИСКА обычный, процессный учёт.
К-17: н/п — АРХИТЕКТУРА: н/п, продуктовой модели нет.
