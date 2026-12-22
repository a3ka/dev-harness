accept
OBJECT=6d91c9e4fe3af8135943a28f1de0481c33b74676
СУД: repo=dev-harness; предмет=264; фаза=реализация (замороженный 264/1); роль=reviewer; вызов=2; модель-план=anthropic/claude-opus-5-5; модель-факт=anthropic/claude-opus-5-5; сессия=Rev264b; SHA=6d91c9e4fe3af8135943a28f1de0481c33b74676; предыдущий=verdicts/review/contracts-264-impl-v1.md

КЛАСС=рисковый. Повтор исправления доказанного дефекта Б-1 (§246, вне счёта кругов). Проверены адресная дельта и воспроизведение Б-1 по закоммиченному блоку v1 (ветка `wip/264/reviewer-v1`, tip `baa1a5691`, раздел К-02). Контракт: `frozen/contracts/264/1`, прочитан целиком через `git show frozen/contracts/264/1^{commit}:contracts/264-fast-done-sync-main-posle-accept.md`. Копия: `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/t6c68e7613/m`, ветка `wip/264/reviewer` на OBJECT. `bash scripts/pre_judge.sh setup --repo "$PWD" --object 6d91c9e4… --subject 264 --role reviewer` → rc 0 (`OBJECT=6d91c9e4…`, `JUDGE_SCRATCH=<копия>/tmp/j`, `JUDGE_BRANCH=wip/264/reviewer`). sourceCanon не объявлен. testFinding=residual. Adversary Adv264b дал accept на этом OBJECT (`wip/264/adversary` 171402872). Предмет я не правил: мутации делались только в одноразовых клонах `tmp/{mut,v1,base}` внутри копии. Push не делал.

Находки в формате reslop — `.review/2026-12-22-264.md`, status: done. Б-1 закрыт (`[x]`). Новых блоков нет. 4 остатка (residual) и 2 совета перенесены без изменений.

## К-01 — Б-1 закрыт: воспроизведение мира К-02 v1

**Дельта** (`git show 6d91c9e4f --format=`):
```diff
-            paths = git_out(repo, 'diff', '--no-renames', '--name-only', '-z',
-                            parents[0], current).split(b'\0')
+            paths = git_out(repo, 'diff', '--no-renames', '--ignore-submodules=none',
+                            '--name-only', '-z', parents[0], current).split(b'\0')
```

**Мир 1 — прямой `sync_tail` на настоящем Git-DAG** (`tmp/j/probe_gitlink.py <lib> <scratch> <mode>`, rc 0 во всех шести запусках). Схема: C0 с gitlink `sub`=111…, затем O (проверенный p.txt), затем линейный X1 (gitlink `sub` 111…→222…), затем H = `merge --no-ff` main Q=B.
```
subject=OBJECT 6d91c9e4f
mode plain   step diff без флага ['sub'] / с флагом ['sub'] → sync_tail: Refusal rc=1 reason=FAST_TRACK_REVIEW tail; refs unchanged: True
mode ignore  step diff без флага []      / с флагом ['sub'] → sync_tail: Refusal rc=1 reason=FAST_TRACK_REVIEW tail; refs unchanged: True
mode config  step diff без флага []      / с флагом ['sub'] → sync_tail: Refusal rc=1 reason=FAST_TRACK_REVIEW tail; refs unchanged: True
subject=7593c5d95 (контроль)
mode plain   → sync_tail: Refusal rc=1 reason=FAST_TRACK_REVIEW tail
mode ignore  → sync_tail: ACCEPTED (returned None); refs unchanged: True
mode config  → sync_tail: ACCEPTED (returned None); refs unchanged: True
во всех: net diff --ignore-submodules=none O..H: ['m.txt', 'sub']; ls-tree O sub 1111…, H sub 2222…
```
(ignore = `.gitmodules` с `ignore = all` в рабочем дереве; config = локальный `diff.ignoreSubmodules=all`.)

**Мир 2 — обе публичные CLI, наблюдатель 259/264, скретч-клетки в клоне семьи** (`tmp/mut` на OBJECT, `tmp/j/patch_world.py`; предмет не правился). Мир взят от `code-before-merge`. До `common base` ставятся `.gitmodules` и gitlink `app/vendor`=111…. После accept-носителя идёт линейный коммит Fixture «unreviewed gitlink bump before sync» (222…), затем честный sync main. Клетки и ожидания каталога клона:
- `gitlink-before-merge` — `.gitmodules ignore = all`, ожидание (1, FAST_TRACK_REVIEW);
- `gitlink-config` — локальный `diff.ignoreSubmodules=all`, ожидание (1, FAST_TRACK_REVIEW);
- `gitlink-plain` — без ignore, контроль.

Запуск: `bash tmp/j/cells.sh <копия> <subject> <case>…` — внутри `cd tmp/mut && TMPDIR=<копия>/tmp/j/c nice -n 10 bash fixtures/workshop_project/fast_done_sync_264/red_fast_done_sync_264.sh --repo <subject> --case <c>`.
```
### subject=6d91c9e4f case=lib/gitlink-before-merge    CELL … GREEN  SUBJECT_RC 1   CELLS 1 FAILURES 0  rc=0
### subject=6d91c9e4f case=shell/gitlink-before-merge  CELL … GREEN  SUBJECT_RC 1   CELLS 1 FAILURES 0  rc=0
### subject=6d91c9e4f case=lib/gitlink-config          CELL … GREEN  SUBJECT_RC 1   CELLS 1 FAILURES 0  rc=0
### subject=6d91c9e4f case=shell/gitlink-config        CELL … GREEN  SUBJECT_RC 1   CELLS 1 FAILURES 0  rc=0
### subject=7593c5d95 case=lib/gitlink-before-merge    CELL … RED RC,REASON,TAG_BEFORE_DENIAL,OBJECT_DB_CHANGED SUBJECT_RC 0 / v1   rc=1
### subject=7593c5d95 case=shell/gitlink-before-merge  CELL … RED RC,REASON,TAG_BEFORE_DENIAL,OBJECT_DB_CHANGED SUBJECT_RC 0 / v1   rc=1
### subject=7593c5d95 case=lib/gitlink-config          CELL … RED RC,REASON,TAG_BEFORE_DENIAL,OBJECT_DB_CHANGED SUBJECT_RC 0 / v1   rc=1
### subject=7593c5d95 case=shell/gitlink-config        CELL … RED RC,REASON,TAG_BEFORE_DENIAL,OBJECT_DB_CHANGED SUBJECT_RC 0 / v1   rc=1
### subject=6d91c9e4f и 7593c5d95, case=lib|shell/gitlink-plain  CELL … RED OUTPUT SUBJECT_RC 2  «NOT_DETERMINED: "app/vendor"» (shell: «NOT_IMPLEMENTED: done: NOT_DETERMINED: "app/vendor"»)  rc=1
```
GREEN у наблюдателя означает одновременно rc 1, причину FAST_TRACK_REVIEW, отсутствие тега и неизменные refs и object DB. На OBJECT обе CLI в обоих конфигурационных способах спрятать gitlink отказывают с rc1 без тега. На 7593c5d95 тот же мир даёт rc0, `v1` и done-тег — дефект v1 воспроизведён. Контроль `gitlink-plain` одинаков на обоих SHA: rc2 из `scope()` 258, до ноги 264 он не доходит. RED там только потому, что у скретч-ожидания иная форма вывода. Это моё скретч-ожидание, а не находка, то же было в v1.

**Б-1 закрыт.**

## К-02 — Дельта, зона, единообразие флага в `sync_tail` (своя мера)

```
$ git diff --stat 7593c5d95 6d91c9e4f   → scripts/lib_fast_track.py | 4 ++--  (1 file, +2/−2)
$ git log --format='%h %an %ae' a81157d24..6d91c9e4f
6d91c9e4f implementer implementer@dev-harness.local
7593c5d95 implementer implementer@dev-harness.local
$ git diff --stat a81157d24 6d91c9e4f   → scripts/lib_fast_track.py | 129 (+118/−11), 1 file
```
Frozen `ЗОНА implementer: scripts/lib_fast_track.py`. Зона автора ⊆ frozen-зоны. Фикстуры, CI, роли и registry не тронуты, проверка под код не подгонялась. Коммит один, ссылается на предмет и на исправляемый блок.

Git-вызовы в `sync_tail` (:1985–2037) и её помощниках я перечислил сам, grep по `'diff'|'ls-tree'|name-only|name-status|'diff-tree'|ignore-submodules`:
- `:1995` diff O..H — `--ignore-submodules=none`;
- `:2010` diff линейного шага — `--ignore-submodules=none` (это дельта);
- `allowed_path :1705` — `ls-tree -z <tree> -- <path>`. Читает запись дерева, `ignore` на неё не действует; gitlink 160000 → не blob → отказ;
- `canonical_merge_tree` — `merge-tree --write-tree` в одноразовой bare-.git без worktree и `.gitmodules`; сравнивается полный OID дерева, diff не используется;
- остальное — `rev-list`, `show -s --format`, `rev-parse ^{tree}`, на них submodule-ignore не влияет.

В новой ноге не осталось diff/name-only без флага. Вне ноги, не блок: `scope()` :1125 и :1136 (258), `reviewer_commits` :1884 (`diff-tree`), `required_test` :1511 (`--name-status`) — флаг не передают. Это поверхности 258/259, дельта их не меняет, см. О-3.

## К-03 — Сырой вывод (своя мера)

Каждая команда запускалась отдельно, по одной, через `tmp/j/battery.sh`: `nice -n 10`, `TMPDIR=<копия>/tmp/j/tN`, `PYTHONDONTWRITEBYTECODE=1`, `VALIDATE_STD_SHELLCHECK=…/shellcheck/0.11.0/shellcheck`, cwd — корень копии на OBJECT. Лог — `tmp/j/battery-object.log`, сырьё — `.outN`.
```
=== red_fast_done_sync_264.sh --repo .     (HEAD=6d91c9e4f…) rc=0   CELLS 54 FAILURES 0
=== red_fast_done_sync_264.sh --model                        rc=0   CELLS 54 FAILURES 0
=== red_fast_done_sync_264.sh --catalog                      rc=0   CELLS 54 STABS 36
=== red_fast_done_sync_264.sh --sintaksis                    rc=0
=== red_fast_done_sync_264.sh --stabs                        rc=0   ZHIVYH 0
=== red_fast_done_reviewer_259.sh --repo .                   rc=0   CELLS 665 FAILURES 0
=== red_fast_track_258.sh --repo .                           rc=1   CELLS 246 FAILURES 3
    CELL norms RED NORMS_MISSING / CELL route-five-steps RED NORM_MISSING / CELL reviewer-real-test RED NORM_MISSING
```
Чистый клон базы `tmp/base` на a81157d24c8d29dd0d97f906972304926a6543f0 (`tmp/j/battery-base.log`):
```
=== red_fast_track_258.sh --repo .  (HEAD=a81157d24…) rc=1   CELLS 246 FAILURES 3   — те же norms, route-five-steps, reviewer-real-test
```
Пересчёт другой командой, `grep -c` по сырым `.outN`, а не по итоговой строке:
- 264 `--repo .`: CELL=54 GREEN=54 RED=0;
- `--stabs`: STAB=36, все 36 «CONTROL True NAMED_RED True HONEST_NEIGHBOR True»;
- 259: CELL=665 GREEN=665 RED=0;
- 258: CELL=246 GREEN=243 RED=3 на OBJECT и CELL=246 GREEN=243 RED=3 на базе, имена клеток совпадают.

Красные клетки 258 уже были на базе, к 264 они отношения не имеют (О-4). Красное предъявлено: К-01, клон 7593c5d95, обе CLI RED.

## К-04 — Остатки и советы v1: по каждому

- О-1 (architect, residual) — **остаётся остатком**. Клетки gitlink/ignore в семье нет: `grep -c gitlink` по catalog.py и worlds.py на OBJECT даёт 0 и 0. Регресс к 7593c5d95 батарея 54/54 не поймает, это показывает К-01. Production честен, поэтому по testFinding=residual это не FAIL.
- О-2 (architect, = Adv264 К-08) — **остаток**. Предикат автора merge (`:2026`) не изменён и клетками не изолирован. Ловец — `reviewer_commits` (`diff-tree -m`, отказ identity).
- О-3 (вне 264, 258 `scope()` :1125/:1136, а также :1884 и :1511) — **остаток, не блок**. Frozen-критерий 264 о B..H scope не говорит, и дельта эту поверхность не трогает.
- О-4 (orchestrator, вне 264) — **остаток**. Три красные клетки 258 одинаковы на базе и на OBJECT (К-03). Orchestrator заводит отдельный предмет.
- С-1 (метка `NOT_DETERMINED: input` при OSError tempfile) — **совет**. rc2 верен, достижимого пути, нарушающего frozen-критерий, нет.
- С-2 (обход до корня, если O вне first-parent) — **совет**. Исход rc1 определён, вопрос только в стоимости.

Новый доказанный блок на достижимом состоянии production не обнаружен.

## Строки норм

ОСТАТОК: НЗ-1 (скомпрометированный Git/GitHub/PATH/same-uid; ловец reviewer/владелец) — не укусил. Б-1 и его исправление не опираются на компрометацию: Git штатно исполняет tracked `.gitmodules` и локальный конфиг, и флаг `--ignore-submodules=none` перекрывает оба (К-01).
ОСТАТОК: НЗ-2 (семантическая несовместимость чисто сливаемых изменений; предмет-сверка reviewer на H) — не укусил. Дельта не трогает `required_test` и CI-ногу.
ОСТАТОК: НЗ-4 (промежуточный откат на старой verdict-only ноге; ловец аудит reviewer) — не укусил. Ранний `return` при `not tail_failed and not merges` (:2001) не изменён, клетка verdict-only GREEN.
СВЕРКА-СТАНДАРТОВ: н/п. AGENTS.md не объявляет docs/ARCHITECTURE.md и docs/CODING-STANDARDS.md. Внутреннее соглашение файла — все diff хвоста O..H/H..O/O..S передают `--ignore-submodules=none` (:1995, :2010, :2132, :2137) — теперь соответствует; расхождение v1 на :2010 устранено.
СВЕРКА-АРХИТЕКТУРЫ: н/п. Контракт: «АРХИТЕКТУРА: н/п — станционная Git-дверь». Дельта +2/−2 не добавляет ни писателей, ни операций, ни зависимостей. `bindings.json` и модель не тронуты, долг не расширен, уровень diff модели — нет.
ПРОВОДКА (038): guard=scripts/lib_fast_track.py — барьер именно этого предмета (`reviewer_accept → sync_tail`). ПРОВОДКА-ЭНФОРСМЕНТ обоснована, дельта её не меняет.
Мобильный экран: н/п. FAST-TRACK R-1012/R-1018: н/п (класс рисковый). Предмет-сверка 996: sourceCanon не объявлен.
Паразитная сложность (050), дельта `:2010`: (1) И2 — каждый линейный шаг судится по реальным путям, включая gitlink; (2) нового состояния нет; (3) файл один, число совместно меняемых мест не выросло, напротив, флаг выровнен с :1995; (4) интерфейс не меняется; (5) потребитель — `reviewer_accept`, повторов нет. ESSENTIAL.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Rev264b` → rc 0, полный вывод перед коммитом:
```text
reviewer	anthropic/claude-opus-5-5	allowed	Rev264b	6d91c9e4fe3af8135943a28f1de0481c33b74676
reviewer	anthropic/claude-opus-5-5	allowed	Rev264b	6d91c9e4fe3af8135943a28f1de0481c33b74676
```
С назначенной модели не уходил.

## NOT_RUN

Не запускал `check_sdacha.sh --run`, check_spec_ready, check_provodka, check_threat_model и `context.py`: контракт и фикстуры frozen, дельта их не меняет. CI-шаг 264 не входит в предмет этого суда. `B264 --before-implementation` на базе измерен в v1 (BEFORE_EXACT True), дельта его не касается. Живой GitHub-PR не проверялся.

## Остаточные риски

- В семье нет клетки gitlink/ignore (О-1): будущий регресс флага на :2010 батарея 264 не поймает, ловит только суд.
- 258 `scope()` слеп к gitlink при ignore=all (О-3), отдельный предмет.
- 258 остаётся rc1 по трём норм-клеткам (О-4) до переноса прозы 259 v2 в роли.

## Вывод

accept. Б-1 закрыт коммитом 6d91c9e4f: линейный шаг `sync_tail` считается с `--ignore-submodules=none`. Мир К-02 v1 на OBJECT отклоняется обеими CLI с rc1 FAST_TRACK_REVIEW без тега — и при `.gitmodules ignore=all`, и при `diff.ignoreSubmodules=all`. На 7593c5d95 тот же мир даёт rc0 `v1` и тег. Дельта — один путь, +2/−2, внутри frozen-зоны implementer. Батарея на OBJECT: 264 — 54/54, stabs ZHIVYH 0, 259 — 665/665, 258 — rc1 по трём клеткам, которые были на базе. Нового доказанного блока нет; остатки О-1…О-4 переданы architect и orchestrator.
