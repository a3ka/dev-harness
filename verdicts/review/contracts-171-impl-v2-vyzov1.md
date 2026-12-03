FAIL
OBJECT=815cda9ff6e5c73386b70eb36da57f8c2f9de6a7
СУД: repo=dev-harness; предмет=171; фаза=реализация v2 (frozen/contracts/171/2); роль=reviewer; вызов=1 (полный; reviewerCalls=2, onExhaustion=arbiter); модель-план=назначение реестра роли reviewer (config/agent_models.json: .roles.reviewer=audit → @opus, фолбэк @gpt-sol); модель-факт=anthropic/claude-opus-5-5 (по среде судьи; сверка по трассе — оркестратор); сессия=Reviewer171b; SHA=815cda9ff6e5c73386b70eb36da57f8c2f9de6a7; предыдущий=verdicts/review/contracts-171-impl-v1.md (accept на OBJECT a53c8c960, фаза v1, ветка origin/wip/171/reviewer fee44c613); исключение=нет
Независимость: реализация — Implementer171/171c/171d/171e/171f (MiniMax), CI-шаг — orchestrator. Судья — reviewer (Opus), не автор.
Находки: `.review/2026-12-03-1712.md` (status: ready) — блоки Б-1, Б-2; остатки теста О-1…О-3; советы С-1…С-3.

# 171 ODIN-KLASS — суд реализации v2, reviewer, вызов 1 (полный)

**Итог — FAIL, два блока к production, одна причина.** Батарея семьи зелёная полностью:
- `--repo` 57/57, `--model` 57/57;
- `--stabs` 27 стабов / 45 связей, ZHIVYH=0;
- `--catalog`, `--sintaksis`;
- регресс 054/175/193/208/226/229 и `gen_ci_steps --check` — rc 0.

Политика исторических карт для карт, которые действительно вне грамматики, исполнена точно: мутации (i)/(ii) красят батарею.

Но helper классифицирует НЕ карту committed FAIL. `scripts/lib_klass_nahodki.py:149-151` зовёт `karta_proverit "$text" "$repo" "$path"`. После 232 (`f015a74b7`, `scripts/lib_karta_sdachi.sh:299-313`) эта форма переданный текст не судит: она читает `HEAD:<путь>`, а при отсутствии пути отдаёт rc 1 `вердикт не закоммичен … нет на HEAD`. Ветвь пропуска v2 (`:221`) принимает этот отказ за «карту вне грамматики».

На настоящем Git и копиях ledger станции это даёт два эффекта:
- (Б-1) committed FAIL вне HEAD пропускаются с ложным «не закоммичен», а переписанные пути судятся по чужому (последнему, accept) тексту — И1/И7;
- (Б-2) восемь команд приёмки v2 дают rc 2 на обеих копиях, потому что обход ссылок HEAD-accept занимает 73 с при `KARTA_TIMEOUT=60`, а контракт говорит «rc 2 недопустим».

Reference семьи (pinned `lib_karta_sdachi.sh` базы aaf59bc7b судит переданный текст) на тех же мирах даёт rc 1 `ОТКАЗ: ODIN_KLASS К-06`. Батарея этого не видит (О-1).

## Среда

- Копия (pwd): `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/tc72b52654/m`.
- `git switch -c wip/171/reviewer 815cda9ff…` → rc 0; `git rev-parse HEAD` = OBJECT.
- `bash scripts/pre_judge.sh setup --repo <копия> --object 815cda9ff… --subject 171 --role reviewer` → rc 0: `JUDGE_SCRATCH=<копия>/tmp/j`, `JUDGE_BRANCH=wip/171/reviewer`.
- Scratch: `<копия>/.rv171-scratch/`.
  - `git clone ssh://git@github.com/a3ka/dev-harness.git …/clone` → rc 0.
  - `git fetch origin main wip/int-171/orchestrator-d wip/171/orchestrator-d wip/171/reviewer --tags --force`, затем `git checkout --detach 815cda9ff…` → HEAD = OBJECT = `origin/wip/int-171/orchestrator-d` = `origin/wip/171/orchestrator-d`.
  - Worktree клона: `base` (41110a945), `prev` (fe0eef56a — v2 до политики), `mut` (OBJECT, для мутаций).
  - `ref` — материализация reference семьи (`build.reference()`).
  - TMPDIR = `.rv171-scratch/tmp`.
- Батареи и двери шли строго по одной.
- Живой state не тронут. Копии ledger получены `cp`: `/tmp/dev-harness-verify/Consult171r/tmp/state-original` → `T/state-station2`, `…/state-station1` → `T/state-station1`, `/home/harness/.local/state/dev-harness-sessions/32bcfd57/zamok/uchet.jsonl` → `T/state-live`. После прогонов `cmp T/state-live/uchet.jsonl <живой>` → 0.
- Контракт и семья на OBJECT равны frozen: `git diff --quiet frozen/contracts/171/2 815cda9ff -- contracts/171-odin-klass-povtor-klassa-nahodki.md fixtures/workshop_project/klass_nahodki_171` → rc 0.
- CI: `gh pr view 1619` → `headRefOid=815cda9ff…`, `wip/int-171/orchestrator-d`, OPEN, CLEAN. Check-runs на SHA: `success=16 skipped=1`.

## A. Область и атомарность

`git log --no-merges --format='%h %an|%cn|%ae|%ce %s' 41110a945..815cda9ff` — 8 коммитов, merge-коммитов нет:
```
815cda9ff implementer|implementer|implementer@dev-harness.local|implementer@dev-harness.local 171: обычный показ табло — порог спрашивается лениво (факт раньше порога)
2cac05def implementer|… 171: scripts/profile_resolver.sh — слияние git.behindWarningCommits: имена --slurpfile r/p вместо repo/project
53b57bb2b implementer|… 171: scripts/lib_klass_nahodki.py — политика исторических карт: карта вне грамматики пропускается целиком с адресным предупреждением
fe0eef56a orchestrator|… 171: шаг CI семьи check:klass-nahodki-171-family-selftest (вес 110, замер 107 с …)
5a6704684 implementer|… 171: scripts/profile_resolver.sh — merged.git.behindWarningCommits без правки якорного git/ci-блока (054 m7)
a8535a75d implementer|… 171: scripts/lib_klass_nahodki.py — шапка НЕ БАРЬЕР (классификатор антиплацебо)
beb55222e implementer|… 171: табло — показ отставания по веткам предметов в работе, остальные счётчиком
56b3b9429 implementer|… 171: ODIN-KLASS — общий class-check дверей (pre_critic/pre_judge/--sudit) и сигнал отставания ветки
```
- author==committer везде.
- По `--name-only`:
  - implementer — только `.omp/agents/orchestrator.md`, `ops/server/user/orch-tablo`, `registry/harness-project.json`, `roles/orchestrator.md`, `scripts/{lib_klass_nahodki.py,pre_critic.sh,pre_judge.sh,profile_resolver.sh,zamok_predmeta.sh}` ⊆ ЗОНА implementer;
  - orchestrator — только `.github/workflows/ci.yml`, `registry/ci-steps.tsv`, `registry/ci-zamery.tsv` ⊆ ЗОНА orchestrator.
- `git diff --stat 41110a945 815cda9ff` — 12 файлов, +526/−13.
- `41110a945` — предок OBJECT (rc 0). `origin/main` = 590c55fb6 ушёл вперёд на 2 коммита.
- Фикстуры и контракт не трогались. В общих файлах только дельта 171: `ci.yml` — вывод генератора, проверено `gen_ci_steps --check` rc 0.
- Область соблюдена.

## B. Красное → зелёное (W = `bash fixtures/workshop_project/klass_nahodki_171/red_klass_nahodki_171.sh`)

| Где | Команда | rc | Хвост |
|---|---|---|---|
| base 41110a945 | `W --repo .` | 1 | `KLETKI=57 ZELENYE=0 KRASNYE=57`: 51 `CAPABILITY_ABSENT`; prepare `RESULT_DIAG 'ОТКАЗ: VETKA_NET_LOKALNO…'`; precritic `RESULT_DIAG 'использование: pre_critic.sh [--repo R]…'`; spawn-wiring `RESULT_RC 0!=1` |
| prev fe0eef56a (v2 без политики) | `W --repo .` | 1 | `KLETKI=57 ZELENYE=51 KRASNYE=6` — только historical-empty/missing-call/extended-status/phrase/mixed/mixed-receipt с `KARTA_INVALID` (строка приёмки «только новые несовпадения политики») |
| OBJECT | `W --repo .` | 0 | `KLETKI=57 ZELENYE=57 KRASNYE=0` (45 с) |
| OBJECT | `W --model` | 0 | `KLETKI=57 ZELENYE=57 KRASNYE=0` |
| OBJECT | `W --stabs` | 0 | честный контроль 57/57; 45 строк `POIMAN <стаб> <клетка> RESULT_RC|RESULT_DIAG|RESULT_STDOUT`; `STABS=27 BINDINGS=45 ZHIVYH=0` |
| OBJECT | `W --catalog` | 0 | `CELLS=57 STABS=27 BINDINGS=45` |
| OBJECT | `VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck W --sintaksis` | 0 | `SYNTAX rc=0` |
| OBJECT | `python3 fixtures/workshop_project/klass_nahodki_171/context.py` | **1** | `FROZEN_ZONE_ROWS=2553 OVERLAPS=174 MISSING=1` / `MISSING implementer .omp/agents/orchestrator.md 124` (О-3) |

Своя мера счёта — AST build.py/probe.py, другой командой, а не печать батареи:
- `MUTATIONS keys 27 bindings 45`, `CASES 43` + `HISTORICAL_CASES 14` = 57;
- строк POIMAN в выводе `--stabs` — 45.

Совпадает. Важно: `--stabs` мутирует **reference**, а не production. Мутации production — мои, раздел D.

## C. Регресс (scratch-клон на OBJECT, по одной)

| Семья | Команда (ключ ci-steps) | rc | Хвост |
|---|---|---|---|
| gen | `bash scripts/gen_ci_steps.sh --check` | 0 | — |
| 175 | `check:tablo-demo-175-family-selftest` (`--repo . && --model && --stabs`) | 0 | `175 STAB … caught @ …` — поимки стабов |
| 208 | `check:zamok-object-predok-208-family-selftest` | 0 | `SUBJEKT 208: KLETKI 35 KRASNYH 0`, `MODEL 208: KLETKI 35 KRASNYH 0`, `STABY 208: SVJAZI 73 ZHIVYH 0` (28 с) |
| 054 | `bash scripts/verify_antiplacebo.sh --scope profile_resolver` (шард ap5) | 0 | `барьеров: 1 · фикстур: 10 · предъявлено красным повторным прогоном: 10` |
| 193 | `check:sdacha-193-family-selftest` | 0 | `ИТОГ 193: rc=0 KLETKI=152 ZELENYE=152 KRASNYE=0` ×2, `ИТОГ 193: rc=0 OBMANOK=59 POIMANY=59 ZHIVYH=0` (270 с) |
| 226 | `check:arch-door-profile-key-226-family-selftest` (5 команд, pinned shellcheck) | 0 | `KLETKI 954 KRASNYH 0 SVJAZI 79 ZHIVYH 0`, `REPAIR_STABY 2 SVJAZI 2 ZHIVYH 0`, `CAUGHT_REPAIR X4 …`, `CAUGHT_REPAIR Y3 …` (336 с); GRID_JQ_SEAM не поднят: один merge-jq цел |
| 229 | `check:judges-policy-229-family-selftest` (`--repo . && --stabs && --sintaksis`, pinned shellcheck) | 0 | `KLETKI 139 KRASNYH 0`, `STABY 41 SVJAZI 55 ZHIVYH 0` (656 с) |
| 171 | шаг `check:klass-nahodki-171-family-selftest` | 0 | те же пять команд п. B (shellcheck pinned вместо curl) |

055 — не ключ CI, по заданию пропущен. `_krasnye_054.sh` (гоночный b11m) не гонялся: CI-ключ 054 — antiplacebo-шард.

## D. Контрдефекты production (worktree `mut`, по одной, файл восстановлен `git checkout`; `git status` после — clean)

| Мутант | Замена | Батарея | rc | Итог |
|---|---|---|---|---|
| (i) карта вне грамматики не пропускается | `:221` → `if False:` | W --repo | 1 | `KRASNYE=6`: шесть historical-клеток `RESULT_RC 2!=…` KARTA_INVALID — **пойман** |
| (ii) пропуск расширен на карты в грамматике | `:221` → `p.returncode in (0, 1) and …` | W --repo | 1 | `KRASNYE=40` (repeat, receipts, prepare/precritic/spawn-wiring, historical-*) — **пойман** |
| (iii-a) ошибка Git проглатывается | `run()`: `raise …TOOL_UNAVAILABLE` → `return ''` | W --repo | 1 | `KRASNYE=2`: historical-git-error `RESULT_RC (0,'','')`, historical-profile-error `RESULT_DIAG` — **пойман** |
| (iii-b) ошибка ledger проглатывается | битые строки ledger отбрасываются | W --repo | 1 | `KRASNYE=2`: ledger-broken, historical-ledger-error — **пойман** |
| (iii-c) сбой/таймаут инструмента карты проглатывается | `:231` `raise …KARTA_INVALID` → `continue` | W --repo | **0** | `KRASNYE=0` — **жив** (О-2) |
| (iii-d) stderr инструмента не различается | `:221` без `and not p.stderr` | W --repo | **0** | `KRASNYE=0` — **жив** (О-2) |
| (iv) табло зовёт резолвер безусловно | `limit171 = behind_limit(REPO)` | 175 `--repo . && --model` | 1 | 32 клетки `AssertionError: unexpected dependency: ['bash', …profile_resolver.sh…]` — **пойман** |

Ложного зелёного по ветвям (i)/(ii)/(iii-a,b)/(iv) нет. Ветвь И4 «недоступность/таймаут инструмента карты» не имеет различающей клетки: production честен (`:230-231` поднимает rc 2), это остаток теста (testFinding=residual) — О-2.

## Свои пробы инвариантов (`probe_rv.py`; миры — `world()/verdict()` probe.py семьи, судят три helper-а)

Деревья: `clone` = production OBJECT, `ref` = reference семьи, `prev` = fe0eef56a (v1-логика).
```
PROBE plain_repeat             clone rc=1 'ОТКАЗ: ODIN_KLASS К-06' | ref rc=1 то же | prev rc=1 то же
PROBE fail_on_side_branch      clone rc=0 stderr='ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED {"commit":"f48eb6bba…","path":"verdicts/critic/contracts-362-v1.md","reason":"вердикт не закоммичен (AGENTS п.9): verdicts/critic/contracts-362-v1.md нет на HEAD"}'
                               ref rc=1 'ОТКАЗ: ODIN_KLASS К-06' | prev rc=2 '…KARTA_INVALID вердикт не закоммичен …'
PROBE both_on_side_branches    clone rc=0 два предупреждения «не закоммичен» | ref rc=1 'ОТКАЗ: ODIN_KLASS К-06' | prev rc=2
PROBE fail_then_accept_same_path clone rc=0 stderr='' | ref rc=1 'ОТКАЗ: ODIN_KLASS К-06' | prev rc=0
PROBE fail_file_deleted        clone rc=0 предупреждение «не закоммичен» | ref rc=2 TOOL_UNAVAILABLE (git show на удаляющем коммите) | prev rc=2 KARTA_INVALID
PROBE historical_in_grammar_block_after_invalid  clone rc=1 предупреждение (К-17: проверены) + 'ОТКАЗ: ODIN_KLASS К-06' | ref то же | prev rc=2
head_ledger_same=True во всех
```
Миры:
- `fail_on_side_branch` — FAIL 362 закоммичен на ветке `wip/362/critic`, HEAD вернулся на основную линию;
- `fail_then_accept_same_path` — FAIL 361 позже переписан тем же путём на accept с `К-06: чисто`.

И2/И3/И5/И6 (двери до START/замков, arbiter-выход, запись арбитра, порог/табло) на OBJECT подтверждены зелёными клетками W и мутациями (iv). Повторной ручной сверки v1 по ним не делал: дельта v2 этих мест не меняла (`git diff a8535a75d 53b57bb2b` — только `karta()`/ветвь пропуска; 2cac05def — имена slurpfile; 815cda9ff — ленивый порог).

## E. Живое состояние (v1 Н-1) и строка приёмки «Кандидат v2 перед установкой»

Восемь команд контракта дословно, K = клон на OBJECT, T = `.rv171-scratch/T` (scratch внутри копии). Плюс та же форма на копии живого ledger 32bcfd57 (`live.py`):
```
state-station2 role=critic    rc=2 warnings=3 NOT_IMPLEMENTED: ODIN_KLASS_UNAVAILABLE Command '[… karta_proverit …, 'verdicts/critic/contracts-234-v1.md']' timed out after 60 seconds  t=96.3s
state-station2 role=adversary rc=2 (то же)   role=reviewer rc=2 (то же)   role=arbiter rc=0 warnings=0 t=0.1s
state-station1 role=critic    rc=2 warnings=3 … 'verdicts/critic/contracts-223-v1.md']' timed out after 60 seconds  t=62.1s
state-station1 role=adversary rc=2  role=reviewer rc=2  role=arbiter rc=0
state-live     role=critic    rc=2 warnings=6 … contracts-234-v1.md … timed out after 60 seconds  t=96.0s
state-live     role=adversary rc=2  role=reviewer rc=2  role=arbiter rc=0
```
Предупреждения на копиях — все с причиной «вердикт не закоммичен (AGENTS п.9): … нет на HEAD»:
- station2 (3): `6d0e4eabe` review/218-impl-v4, `bbd3b5a88` review/234-impl-v2, `8ebfd1e41` adversary/234-impl-v1;
- station1 (3): `d1a86a5c1` critic/235-v2, `d5be2a782` adversary/236-impl-v3, `d206a8081` adversary/232-impl-v5;
- live (6): `f3fdbd30a`/`cbda3e501`/`f8689ba2f` critic/175-v3 + три station2.

Ни одного пропуска по содержимому.

Дверь, форма prepare: `bash clone/scripts/pre_judge.sh prepare --repo <клон> --branch wip/171/orchestrator-d --sostojanie T/state-live --role reviewer` → **rc 2**. Шесть тех же предупреждений, затем `NOT_IMPLEMENTED: ODIN_KLASS_UNAVAILABLE Command '[… contracts-234-v1.md …]' timed out after 60 seconds` (96 с). HEAD клона = OBJECT, ledger неизменен (`cmp` 0).

Своя мера причины таймаута: `bash -c 'source scripts/lib_karta_sdachi.sh; karta_proverit "$(git show 80b3bff5d:verdicts/critic/contracts-234-v1.md)" "$PWD" verdicts/critic/contracts-234-v1.md'` → rc 0, 17 строк, **73 с**. Load 2.81/16 (`uptime`), то есть время не от нагрузки. Части: `karta_tekst_bloha` 0 с, `karta_stroki` 0 с — время уходит на обход ссылок HEAD-текста.

История пути, своя мера (`git log --all --full-history -- verdicts/critic/contracts-234-v1.md`, по каждому коммиту — первая строка, `вызов=`, число ссылок):
- `1003edeb1 critic` — FAIL, вызов 1, ссылок 0;
- `80b3bff5d critic` — accept, вызов 2/2, ссылок 7.

HEAD несёт accept. Helper судит FAIL `1003edeb1` по HEAD-accept. То же у `contracts-223-v1.md`: FAIL `d374a6a1e` (вызов 4) и `61bd7d0b5` (вызов 3) против HEAD-accept вызова 5 с 11 ссылками.

Карты пропущенных FAIL валидны по содержимому. Pinned `karta_proverit` базы aaf59bc7b на тексте коммита дал rc 0 у всех восьми, с классами `блок`:
- `6d0e4eabe` 218 — К-03;
- `bbd3b5a88` 234 — К-03,К-07,К-08,К-10;
- `8ebfd1e41` 234 — К-01,К-08,К-09,К-10;
- `d1a86a5c1` 235 — К-01;
- `d5be2a782` 236 — К-06;
- `d206a8081` 232 — К-09,К-14;
- `f3fdbd30a` 175 — К-05;
- `1003edeb1` 234 — К-02,К-04,К-08,К-09.

Например, К-03 в двух разных предметах (218, 234) теряется пропуском ещё до учёта START/записей.

Reference на той же живой копии сравнения не дал: `env HARNESS_PROJECT_LAYER_ROOT=<клон> python3 ref/scripts/lib_klass_nahodki.py --repo <клон> --sostojanie T/state-live --role critic` → rc 2 `TOOL_UNAVAILABLE … git show e9a4cb022…:verdicts/critic/contracts-178-v2.md … does not exist` (6 с). Это прежнее ограничение reference на удаляющем коммите, отмеченное в v1; production его обходит в `blob_stream`. Поэтому различие production и reference показано минимальными мирами probe_rv.py.

Вывод по Н-1 v1: **не закрыт**. rc 2 в живом scope остаётся, сменилась только причина: карта 090-v2 больше не поднимает KARTA_INVALID, а таймаут теперь даёт Б-1(б).

## Блоки

**Б-1. Карта committed FAIL подменяется HEAD-версией пути; отказ не по содержимому принимается за «карту вне грамматики».**
КЛАСС: К-03. ПРОИСХОЖДЕНИЕ: пропущен-ранее (вызов `karta()` из v1) + дельта (v2 превращает rc 2 в тихий пропуск).
- Место: `scripts/lib_klass_nahodki.py:149-151` (трёхаргументный `karta_proverit`, после 232 — HEAD-режим `lib_karta_sdachi.sh:307-309`); `:221`/`:229` (пропуск по «rc 1 + stdout + пустой stderr»).
- Обязательства:
  - И1 «класс `блок` раскрытой карты committed FAIL судьи в двух различных subjectId»;
  - И7 «карта вне грамматики — отказ штатного karta_proverit по содержимому committed-карты», «полный SHA коммита»: предупреждение называет коммит, а судится blob HEAD.
- Репро (а), FAIL вне HEAD: проба `fail_on_side_branch` — production rc 0 с предупреждением «не закоммичен», reference rc 1 `ОТКАЗ: ODIN_KLASS К-06`. На данных станции 3/3/6 таких пропусков (раздел E), в том числе FAIL на `origin/archive/218/reviewer-v4-fail-6d0e4eabe` и `origin/archive/234/reviewer-v2-fail`. Это штатное место архивирования FAIL дверью `pre_judge archive`.
- Репро (б), путь переписан: проба `fail_then_accept_same_path` — production rc 0 без предупреждения, reference rc 1. На данных: 234-v1 и 223-v1 (раздел E). Все вызовы критика пишутся в один `contracts-NNN-v1.md`, поэтому FAIL ранних вызовов систематически судятся по последнему accept.
- Достижимо: настоящий Git, committed-судьи, START, профильные пути — конформные миры контракта.

**Б-2. Строка приёмки «Кандидат v2 перед установкой» красна: rc 2 на обеих копиях ledger.**
КЛАСС: К-07. ПРОИСХОЖДЕНИЕ: дельта (строка v2).
- Контракт требует: «итоговая готовность — helper всех ролей rc 0 на обеих копиях … rc 2 недопустим».
- Факт (раздел E): восемь команд → critic/adversary/reviewer rc 2 на state-station2 и state-station1 (`… timed out after 60 seconds`), arbiter rc 0. Дверь prepare на копии живого ledger — rc 2.
- Причина — Б-1(б): FAIL `1003edeb1` без ссылок судится по HEAD-accept с семью ссылками, обход 73 с > `KARTA_TIMEOUT = 60` (`:66`). Обработка таймаута как rc 2 сама по себе верна И4. Неверно, что таймаут вообще возникает на карте, которую судить не следовало.
- Что закрыть — свойство, без проектирования: классифицировать blob `<commit>:<path>` штатной грамматикой (с реестром 232, как `karta_tekst_bloha`). Отказы не по содержимому не должны вести в ветвь пропуска.

## Остатки и советы (подробно — `.review/2026-12-03-1712.md`)

- О-1 (architect, К-08/К-09, testFinding=residual). W слепа к Б-1: все миры держат вердикты на HEAD неизменными, reference пинит доклассовую (до 232) `lib_karta_sdachi.sh`.
- О-2 (architect, К-06). Мутанты (iii-c)/(iii-d) живы.
- О-3 (architect). context.py rc 1, MISSING=1 (124/2 заморожен в 20:23Z, 171/2 — в 20:27Z), дрейф реестра. v1 Н-5: было 8, стало 1.
- С-1. «rc 1 + stdout + пустой stderr» пропускает и `KARTA_REGISTRY_INVALID: нет читателя реестра` (`lib_karta_sdachi.sh:350-351`), хотя это И4 rc 2. Так же в reference; достижимо только порчей установки.
- С-2. Табло 171f, см. ниже.
- С-3. v1 Н-2/Н-3/Н-8/Н-9 дельтой v2 не тронуты, остаются. Н-4 (доказательство на refs) поглощён Б-1(а): доказательство вне HEAD теперь пропускается вовсе. Н-6 закрыт для этого SHA: check-runs success 16, skipped 1. Н-7: CI-ключ 054 rc 0.

**Поведенческая дельта 171f (табло).** Раньше в мире «ни одна ветка не отстаёт И профиль недоступен» печаталось `ОТСТАВАНИЕ НЕИЗВЕСТНО: PROFILE_UNAVAILABLE`, теперь — тишина. Противоречия И5/И6 нет:
- факт из Git есть и равен 0;
- для любого допустимого порога (целое ≥0) строки нет;
- «недоступность не становится нулём» относится к факту Git, а он не подменён;
- `--behind` на битом профиле по-прежнему rc 2 `BEHIND_UNAVAILABLE PROFILE_UNAVAILABLE` (клетка behind-invalid);
- правило `behind_limit → behind_line` одно.

Ленивость вынуждена 175: обычный показ не зовёт внешних скриптов, мутант (iv) это подтверждает. На станции сотни refs отстают, так что резолвер в показе зовётся всегда. Совет, не блок.

ОСТАТОК: НЗ-1 «неверная классификация судьёй / необязательная отсутствующая карта (cognitive-only; ловцы 192/193, reviewer/arbiter)» — не укусил в дельте. Отсутствующая карта пропускается без догадки (`lib_klass_nahodki.py:218-219`).
ОСТАТОК: НЗ-2 «потеря классификации пропущенной исторической карты (R-0480/V-0082; ловцы orchestrator/reviewer по адресным предупреждениям)» — **укусил**. По адресным предупреждениям на копиях все 3/3/6 пропусков — не карты вне грамматики, а валидные карты committed FAIL с причиной «нет на HEAD» (`:221`, `:229`). Граница R-0480 покрывает только отказ по содержимому, поэтому это Б-1, а не допустимая потеря.
ОСТАТОК: НЗ-3 «внешний запуск LLM мимо ядра / подмена Git/PATH/state/авторства одним uid» — не укусил в дельте. Автор записи арбитра по-прежнему проверяется по `%an` (`:95`, `:197`) — прежняя граница.
ОСТАТОК: НЗ-4 «два уже начавшихся суда до второго committed FAIL» — не укусил: отказ стоит только на новом спавне (`zamok_predmeta.sh:1471-1476` — до первого `mutex_zajavit` на `:1555`).
ОСТАТОК: НЗ-5 «непослушание роли обновлению/решению арбитра (cognitive-only)» — не укусил: норма ПРОВОДКА доставлена дословно в `roles/orchestrator.md` и `.omp/agents/orchestrator.md` (+8 строк каждая), поведение LLM механикой не доказывается.

## Паразитная сложность (050) по артефактам дельты

- `scripts/lib_klass_nahodki.py` (277 строк; v2 +19 строк в `karta()`/ветви пропуска):
  - (1) Frontier «общий helper», И1–И4, И7;
  - (2) состояния не вводит; исход — rc 0/1/2, stderr-строки;
  - (3) правило в одном файле;
  - (4) интерфейс — три аргумента и три rc, за ним Git-история, карта, схема записи: модуль глубокий;
  - (5) потребители — три двери и W.

  ESSENTIAL. Дефект Б-1 — не сложность, а неверный вызов штатного источника.
- Обёртки `klass171()` в pre_critic/pre_judge/zamok:
  - (1) И2;
  - (3) три места при смене CLI;
  - (5) клетки prepare/precritic/spawn-wiring.

  ESSENTIAL. `case critic|adversary|reviewer` в `--sudit` исключает служебную `critic-sol`, а helper её в argparse не знает. Иначе спавн critic-sol получил бы rc 2. Это соответствует И2: «critic/adversary/reviewer».
- `profile_resolver.sh` (схема ×2, валидатор, отдельная стадия jq с `--slurpfile r/p`):
  - (1) И5;
  - (3) три места против двух у `canonicalRemote` — вынуждено якорем 054 m7 и швом 226 «ровно один merge-jq» (имена repo/project). Имена r/p — существующая конвенция юнитов 229 (`_judges`, `_hook`), свойство 226 (сетка hooks.archBrief по главному merge) не обойдено: 226 rc 0, GRID_JQ_SEAM не поднят;
  - (5) клетки behind-*.

  ESSENTIAL.
- `registry/harness-project.json` `behindWarningCommits: 50` — (1) И5 дословно. ESSENTIAL.
- `orch-tablo` (behind_limit/fact/facts/line, `--behind`, блок показа, ленивый порог):
  - (1) И5/И6;
  - (5) клетки behind-*, 175.

  Два источника факта — прежний совет v1 Н-8. Ленивость — ESSENTIAL для 175 (мутант iv).
- Нормы `roles/orchestrator.md` / `.omp/agents/orchestrator.md` — (1) ПРОВОДКА role. ESSENTIAL.
- `ci-steps.tsv`/`ci-zamery.tsv`/`ci.yml`: (1) «Orchestrator подключает CI selftest»; (5) CI. ESSENTIAL.

СВЕРКА-СТАНДАРТОВ: AGENTS.md не объявляет документа архитектуры и стандарта кода (`grep -nE 'ARCHITECTURE|CODING-STANDARDS' AGENTS.md` → пусто, rc 1). Сверка по разделам н/п.
СВЕРКА-АРХИТЕКТУРЫ:
- размещение: helper назван контрактом, вызовы — в существующих дверях;
- зависимости: Git, jsonschema, штатные `profile_resolver.sh` и `lib_karta_sdachi.sh`. Последний вызван в режиме, семантика которого после 232 не совпадает с ожиданием helper — это Б-1;
- писатели: helper и табло не пишут (HEAD/ledger неизменны во всех пробах и в prepare);
- операции: чтение и расчёт;
- `bindings.json` в дереве нет;
- долг не расширен;
- diff модели L0: `АРХИТЕКТУРА: н/п`, `tooling/checks/cli.js` нет (`ls` rc 2), находок L1–L3 нет.

Режим проекта 996 и мобильный экран — н/п.

## G. Rollout

Установка в станцию/mob/back/agent — обязанность оркестратора после ленда. При текущем кандидате обещание «повтор → отказ critic/reviewer» на живом SOST станции не исполнится:
- до учёта повторов helper падает rc 2 по таймауту (Б-2);
- FAIL на `archive/*` и ветках судей выпадают из учёта (Б-1а).

В свежем SOST с вердиктами на HEAD (модель W) обещание исполняется.

## Карта классов

К-01: чисто — check-runs PR #1619 на OBJECT success=16 skipped=1; gen_ci_steps --check rc 0; W --catalog/--sintaksis rc 0.
К-02: чисто — вход: frozen/contracts/171/2 Предмет/И1–И7/приёмка/НЕ ЗАЩИЩАЕТ сверены с кодом OBJECT; контракт и семья на OBJECT равны frozen (diff --quiet rc 0).
К-03: блок — Б-1: трёхаргументный karta_proverit после 232 судит HEAD-путь, а не committed FAIL (И1/И7).
К-04: чисто — git log --name-only 41110a945..815cda9ff: пути implementer/orchestrator ⊆ своих ЗОН, author==committer.
К-05: чисто — каждая строка приёмки прогнана командой с rc (разделы B, C, E).
К-06: чисто — production поднимает rc 2 на ошибках Git/ledger/профиля/записи/таймаута (мутанты iii-a/iii-b пойманы); живые iii-c/iii-d — остаток теста О-2.
К-07: блок — Б-2: восемь команд «Кандидат v2» дают rc 2 на обеих копиях ledger.
К-08: чисто — мутанты i/ii/iii-a/iii-b/iv production красят свои клетки; слепота W к Б-1 — остаток О-1.
К-09: чисто — вход: FAIL вне HEAD и переписанный путь проверены пробами probe_rv.py вне батареи (Б-1).
К-10: чисто — сверены rc, оба потока, HEAD и ledger в пробах и prepare (head_ledger_same=True, cmp 0).
К-11: чисто — свидетели: reference семьи и pinned karta базы aaf59bc7b, не сам субъект.
К-12: чисто — грамматика карты только штатная lib_karta_sdachi.sh, своего парсера в дельте нет.
К-13: н/п — секретов в предмете нет.
К-14: чисто — честные эквиваленты: plain_repeat и historical_in_grammar_block_after_invalid совпадают с reference.
К-15: чисто — числа 57/27/45 сверены AST build.py/probe.py и подсчётом строк POIMAN.
К-16: чисто — КЛАСС РИСКА обычный: процессный учёт, без прав/денег/ПД.
К-17: н/п — АРХИТЕКТУРА: н/п, продуктовой модели нет.

## Что НЕ запускал

- Батарея 103 — запрещена заданием. spawn_guard_157 — известное ограничение среды `/zones/`. 055 — не ключ CI. `_krasnye_054.sh` (гоночный) — CI-ключ 054 прогнан шардом antiplacebo.
- Rollout в станцию/mob/back/agent — оркестратор после ленда.
- `check_spec_ready`/`check_provodka`/`check_precision_gate`/`check_sdacha --run` формы контракта: контракт побайтно равен frozen 171/2, критик принял форму при freeze; дельта v2 реализации формы не меняет.

Стабы к ветвям привязывает architect по коду, НЕ проза контракта; контракт несёт инварианты + rc-команды.

Проверки для оркестратора после правки: те же восемь команд «Кандидат v2» на обеих копиях (rc 0/1, не 2); пробы Б-1 (FAIL вне HEAD, переписанный путь) — rc 1 как у reference; W --repo/--model/--stabs.
