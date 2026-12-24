accept
OBJECT=ad48d840c6dcacc11b53ff838b6d97aac14be414
КЛАСС=рисковый
СУД: repo=dev-harness; предмет=268; фаза=реализация (замороженный 268/2); роль=reviewer; вызов=2; сессия=Rev268b; модель-план=anthropic/claude-opus-5-5; модель-факт=anthropic/claude-opus-5-5; SHA=ad48d840c6dcacc11b53ff838b6d97aac14be414; предыдущий=Rev268a FAIL Б-1, Adv268c accept; исключение=повтор по доказанному дефекту (§246)

`bash scripts/models_actual.sh --tsv --bind --session Rev268b` → rc 0:
```
reviewer	anthropic/claude-opus-5-5	allowed	Rev268b	ad48d840c6dcacc11b53ff838b6d97aac14be414
reviewer	anthropic/claude-opus-5-5	allowed	Rev268b	ad48d840c6dcacc11b53ff838b6d97aac14be414
```

Суд ограничен исправлением Б-1 из вердикта Rev268a (`fd5c0f069:verdicts/review/contracts-268-impl-v1.md`) и регрессом дельты. Вердикт Adv268c accept лежит в `79b2d1fd2:verdicts/adversary/contracts-268-impl-v3.md` на `wip/268/adversary` поверх того же OBJECT. Я сверил с ним свои измерения и не опирался на его выводы.

Как работал:
- Копия: `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/tb430fa6d9/m`, ветка `wip/268/reviewer` (`git switch -C` на OBJECT).
- Батареи шли в чистом клоне `<копия>/tmp/clean` (`git clone --local --no-hardlinks`, detached OBJECT).
- Окружение: `TMPDIR=<клон>/tmp/j`, `PYTHONDONTWRITEBYTECODE=1`, pinned shellcheck 0.11.0, `nice -n 10`, прогоны по одному.
- Мутанты — в одноразовых клонах `<копия>/tmp/mut-*`. Проба — `<копия>/tmp/rev268b/probe_b1.py`.

Ограничения:
- Push не делал. `zamok_predmeta.sh --sudit` напрямую не запускал: дверь исполняют lock-клетки батареи.
- Запись «СУД» ведёт оркестратор. В копии её нет, и это не БЛОК-СРЕДЫ.

Находки (reslop): `.review/2026-12-23-268.md`, status: done. Блоков нет. Б-1 закрыт. Остатки — О-1…О-6, советы — С-1…С-4.

## К-01. Дельта, зоны, авторство, атомарность — соответствует

```
$ git log --format='%h an=%an <%ae> cn=%cn <%ce>' 236f65e3d..ad48d840c
ad48d840c an=implementer cn=implementer   scripts/lib_fast_track.py +2
de5510ea6 an=architect   cn=architect     fixtures/workshop_project/fast_sudja_slitaya_268/{SDACHA.md,cases.py,evidence.json,lock.py,mutations.py,reference.py,worlds.py} +219/−10
e35e97d3a an=orchestrator cn=orchestrator .github/workflows/ci.yml 14 +-, registry/ci-steps.tsv +1, registry/ci-zamery.tsv +1
d18aa1194 an=implementer cn=implementer   scripts/lib_fast_track.py +176/−9, scripts/zamok_predmeta.sh 8 ++-
$ git diff --stat eaee942ac d18aa1194 -- scripts/lib_fast_track.py scripts/zamok_predmeta.sh      → пусто (production OBJECT4 перенесён без изменений)
$ git diff --stat frozen/contracts/268/2 ad48d840c -- contracts/268-fast-sudja-slitaya-golova.md  → пусто (текст контракта = frozen 268/2)
$ git diff --stat eaee942ac ad48d840c -- fixtures/workshop_project/{fast_track_258,fast_done_reviewer_259,fast_done_sync_264} roles AGENTS.md → пусто
```
Все пути дельты лежат в своих зонах:
- implementer — `scripts/lib_fast_track.py` и `scripts/zamok_predmeta.sh`;
- architect — `fixtures/workshop_project/fast_sudja_slitaya_268/`;
- orchestrator — по одной своей строке в `ci-steps.tsv` и `ci-zamery.tsv`, плюс сгенерированный `ci.yml`.

`gen_ci_steps.sh --check` дал rc 0. `e35e97d3a` — перебазированный `43d8cfad6`. Patch-id отличается (`5f7b41fd…` против `f77b0990…`), потому что `ci.yml` перегенерирован на новой main: в нём перераспределены lane-ключи. Строки tsv дословно те же: `+step check:fast-sudja-slitaya-268-family-selftest 150 …` и `+check:fast-sudja-slitaya-268-family-selftest 150 150 0`. Каждый коммит решает одну задачу. Норм дельта не трогает. Строку `РАЗРЕШИЛ-ВЛАДЕЛЕЦ` не пишу.

Порядок «оракул раньше кода». Architect `de5510ea6` (05:10:39Z) идёт раньше implementer `ad48d840c` (05:11:03Z). Мутант `drop-guard` (п. К-04) сохраняет фикстуры `de5510ea6`, а lib в нём побайтно равен OBJECT4. Он даёт ровно 8 красных клеток новой батареи. Значит, новые литералы ловят production OBJECT4, а не подогнаны под исправление.

Изменения в фикстурах только добавляют. В `cases.py` +4 CASES и +1 LINKS, в `lock.py` +2 CASES, в `reference.py` +2 строки (`git diff --numstat`: 5/0, 2/0, 2/0). Ни один прежний литерал не изменён. `mutations.py` переписывает только схему ожидаемых красных (кортеж) и ставит исправление в исторического свидетеля `f29961ae7`, прежние мутации остаются.

## К-02. Б-1 — ЗАКРЫТ (исполнением на OBJECT)

Строки исправления — `scripts/lib_fast_track.py:1508-1509`, сразу после `if not is_ancestor(trusted, base, head): judge_refuse('base')`:
```
    if is_ancestor(trusted, head, base):
        judge_refuse('no-merge')
```
Проба: `python3 -B tmp/rev268b/probe_b1.py tmp/clean tmp/clean tmp/rev268b/old tmp/rev268b/base` → rc 0. Субъекты:
- `clean` — OBJECT;
- `old` — `eaee942ac:scripts/lib_fast_track.py`, blob `7a7ae72fd`;
- `base` — `1e2277ee3:scripts/lib_fast_track.py`, blob `8bab73511`.

Миры строятся поверх каркаса `worlds.world('unmerged-{protected,safe}')`: профиль, карточка 761, protectedPaths `secure/**`, main = B. DAG после этого я строил сам, фикстурные миры ff-later-merge не использовал. Argv тот же, что у батареи (`subject-admit --repo cand --base T --head H --number 761 --klass sudja --main-repo R --object H`).
```
== protected ff-then-y-from-h            T^1=H   B..H ['secure/key.js']
   clean rc 2 '' 'NOT_DETERMINED: refs.base:judge-no-merge\n'     ← OBJECT: Б-1 закрыт
   old   rc 0 'FAST\n' ''                                         ← OBJECT4: прежний ложный допуск (воспроизведён)
   base  rc 2 '' 'NOT_DETERMINED: refs.base\n'
== protected ff-then-y-from-h-then-main  (ещё коммит в main после M2)
   clean rc 2 judge-no-merge | old rc 0 FAST | base rc 2 refs.base
== protected ff-then-y-from-h-protected-y (Y сам меняет secure/y.js)
   clean rc 2 judge-no-merge | old rc 1 PROTECTED_PATH "secure/y.js" | base rc 2 refs.base
== protected ff-then-y-from-b             clean rc 2 judge-no-merge | old rc 2 judge-no-merge | base rc 2 refs.base
== protected ff-then-x-then-y-from-x      (H<B: прямой коммит X после ff, Y от X)
   clean rc 2 judge-base | old rc 2 judge-base | base rc 2 refs.base
== protected ff-then-y-then-z             (два поздних merge с H в ancestry)
   clean rc 2 judge-ambiguous | old rc 2 judge-ambiguous | base rc 2 refs.base
== protected ff-only                      clean rc 2 judge-no-merge | old rc 2 judge-no-merge | base rc 0 FAST
== protected honest-no-ff                 clean rc 1 '' 'PROTECTED_PATH: "secure/key.js"\n' | old rc 1 то же | base rc 2 refs.base
== safe ff-then-y-from-h                  clean rc 2 judge-no-merge | old rc 0 FAST | base rc 2 refs.base
== safe ff-then-y-from-h-then-main        clean rc 2 judge-no-merge | old rc 0 FAST | base rc 2 refs.base
== safe ff-then-y-from-h-protected-y      clean rc 2 judge-no-merge | old rc 1 PROTECTED_PATH "secure/y.js" | base rc 2 refs.base
== safe ff-then-y-from-b                  clean rc 2 judge-no-merge | old rc 2 judge-no-merge | base rc 2 refs.base
== safe ff-then-x-then-y-from-x           clean rc 2 judge-base | old rc 2 judge-base | base rc 2 refs.base
== safe ff-then-y-then-z                  clean rc 2 judge-ambiguous | old rc 2 judge-ambiguous | base rc 2 refs.base
== safe ff-only                           clean rc 2 judge-no-merge | old rc 2 judge-no-merge | base rc 0 FAST
== safe honest-no-ff                      clean rc 0 'FAST\n' '' | old rc 0 FAST | base rc 2 refs.base
```
Итог:
- **Отказ.** На OBJECT каждый мир «H уже на main до M» (ff, затем merge PR от H, в любом продолжении) даёт именованный rc 2. Это И2 и НЗ-3: «допуск после ff → именованный отказ». На OBJECT4 те же миры давали FAST или чужой PROTECTED_PATH.
- **Честный сосед.** Настоящий `--no-ff` безопасной H остаётся FAST, защищённой H — rc 1 `PROTECTED_PATH`, как требует И3.
- **Полнота закрытия.** Шире Б-1 исправление закрывает весь класс «H ≤ M^1». Предыдущая строка уже доказала `B ≤ H`. Вместе с `H ≤ B` это значит `B = H`, а при `H < B` отказ даёт `judge-base`. Других путей с `H ≤ M^1` в `merged_pair` нет.
- **Дверь.** Lock-клетки `lock-ff-later-merge-{protected,safe}/{alpha,beta}` на OBJECT дают rc 1 `FAST_TRACK_CARD` без START. На OBJECT4 те же клетки дают rc 0 `PUSCHEM Reviewer268 Complior-mob/761 (sudja/reviewer)` (К-04 drop-guard). Так START на настоящей `--sudit` для мира Б-1 измерен; в вызове 1 он был [INFERENCE].

## К-03. Приёмка — сырой вывод своей мерой (чистый клон на OBJECT)

```
B=fixtures/workshop_project/fast_sudja_slitaya_268/red_fast_sudja_slitaya_268.sh
bash $B --repo .     → rc 0; CELLS 92 FAILURES 0 (135 с). Все 92 строки GREEN:
                        judge-ff-later-merge-protected/{alpha,beta} rc 2 refs.base:judge-no-merge,
                        judge-ff-later-merge-safe/{alpha,beta} rc 2 refs.base:judge-no-merge,
                        judge-ff-later-merge-honest/{alpha,beta} rc 0 FAST,
                        judge-ff-later-merge-y-from-b/{alpha,beta} rc 2 refs.base:judge-no-merge,
                        lock-ff-later-merge-{protected,safe}/{alpha,beta} rc 1 FAST_TRACK_CARD,
                        lock-merged-safe/lock-unmerged rc 0 PUSCHEM
bash $B --model      → rc 0; CELLS 92 FAILURES 0
bash $B --catalog    → rc 0; CELLS 92 STABS 13
bash $B --sintaksis  → rc 0
bash $B --stabs      → rc 0; 26 строк STAB (13 имён × alpha/beta), все CONTROL True NAMED_RED True HONEST_NEIGHBOR True;
                        в т.ч. STAB accept-preexisting-head judge-ff-later-merge-protected/{alpha,beta} … True True True; ZHIVYH 0 LIVE []
bash fixtures/workshop_project/fast_sudja_slitaya_268/check_context.sh → rc 0 (FROZEN_SOURCES 157 INTERSECTIONS 393 PINNED_TAGS 461; 258/2, 259/2, 264/1)
своя мера каталога: python3 импорт cases/lock → direct 38 случаев / 74 клетки (две клетки только alpha), lock 9 / 18, итого 92, уникальных 92, LINKS 13;
                    новые: 4 direct + 2 lock случая = 12 клеток (80 → 92)
bash fixtures/workshop_project/fast_track_258/red_fast_track_258.sh --repo . → rc 1; не-зелёные строки ровно (своя мера: grep -Ev '^(CELL [^ ]+ GREEN|GREEN )'):
  CELL norms RED NORMS_MISSING SUBJECT_RC 1
  CELL route-five-steps RED NORM_MISSING SUBJECT_RC 1
  CELL reviewer-real-test RED NORM_MISSING SUBJECT_RC 1
  CELLS 246 FAILURES 3
bash fixtures/workshop_project/fast_done_reviewer_259/red_fast_done_reviewer_259.sh --repo . → rc 0; CELLS 665 FAILURES 0 (строк RED нет)
bash fixtures/workshop_project/fast_done_sync_264/red_fast_done_sync_264.sh --repo .          → rc 0; CELLS 54 FAILURES 0
  (258/259/264 вместе — 2068 с, последовательно)
bash scripts/gen_ci_steps.sh --check → rc 0
bash scripts/verify_ci_parity.sh     → rc 0 (… расхождений: 0)
bash scripts/check_ci_weights.sh     → rc 0 (ok: веса по замеру: 185 ключей)
bash scripts/check_provodka.sh . contracts/268-fast-sudja-slitaya-golova.md          → rc 0
bash scripts/check_provodka.sh --grammar . contracts/268-fast-sudja-slitaya-golova.md → rc 0
```

## К-04. Честность — мутации по одной в одноразовых клонах

`python3 -B tmp/rev268b/mut268b.py tmp/clean <мутация> [case …]` делает одну точную замену (якорь ровно один), затем запускает `bash $B --repo .` в клоне мутанта.
```
drop-guard        (удалены строки 1508-1509; lib = blob 7a7ae72fd = OBJECT4)  → rc 1 CELLS 92 FAILURES 8:
                    RED judge-ff-later-merge-protected/{alpha,beta} OUTCOME rc 0 FAST
                    RED judge-ff-later-merge-safe/{alpha,beta}      OUTCOME rc 0 FAST
                    RED lock-ff-later-merge-protected/{alpha,beta}  CHANNELS,RC,DENIAL_LEDGER rc 0 PUSCHEM
                    RED lock-ff-later-merge-safe/{alpha,beta}       CHANNELS,RC,DENIAL_LEDGER rc 0 PUSCHEM
                    (honest, y-from-b, merged-safe и прочие 84 — GREEN)
guard-vs-tip      (is_ancestor(trusted, head, base) → (…, head, tip): перезапрет) → rc 1 CELLS 92 FAILURES 38:
                    RED merged-safe/*, merged-later-main/*, judge-ff-later-merge-honest/{alpha,beta}, evil-*/*, builtin/*, …
                    (все rc 2 judge-no-merge), RED lock-merged-safe/{alpha,beta} CHANNELS,RC,START_EFFECT rc 1
guard-place-base  ('no-merge' → 'base' в новой строке), --case по одному → judge-ff-later-merge-protected rc 1 CELLS 2 FAILURES 2
                    (rc 2 judge-base), judge-ff-later-merge-safe rc 1 2/2; honest, y-from-b, merged-safe, ff, lock-ff-later-merge-protected — rc 0
```
Что показывают мутации:
- Каждая мутация новой строки ловится названной клеткой.
- Перезапрет ловит честный сосед `judge-ff-later-merge-honest` и `merged-safe`, так что сосед настоящий.
- Неверное место отказа ловится литералом stderr. На lock-клетке оно не видно: дверь отображает любой отказ в `FAST_TRACK_CARD`, и это ожидаемо по Frontier.
- Стаб `accept-preexisting-head` ловится в двух слоях:
  - в модели — `--stabs`: NAMED_RED True и HONEST_NEIGHBOR True на обоих вариантах;
  - на production — `drop-guard` воспроизводит ровно то, что предъявляет LINKS: protected-клетка red, honest-сосед green.

Перестановку guard до `B ≤ H` я не мутировал. Её измерил Adv268c (`CELLS 92 FAILURES 0`, меняется только место отказа при H<B), это остаток О-1. Ложного допуска из неё нет: обе ветви дают rc 2.

## К-05. Проводка и CI

- `ПРОВОДКА: guard=scripts/lib_fast_track.py`, `guard=scripts/zamok_predmeta.sh` и `ПРОВОДКА-ЭНФОРСМЕНТ` в дельте не менялись. `check_provodka.sh` дал rc 0, `--grammar` — rc 0.
- Ноги шага `check:fast-sudja-slitaya-268-family-selftest` (`registry/ci-steps.tsv:316`, разбор по ` && `):
  - `gen_ci_steps.sh --check`, pinned shellcheck;
  - `$B --repo .`, `--model`, `--stabs`, `--catalog`, `--sintaksis`;
  - `python3 -B fixtures/workshop_project/fast_sudja_slitaya_268/context.py`.

  Все ноги критерия на месте. Контекстная нога относится к этому предмету. С-2 (`context.py` вместо `check_context.sh`) в дельту не входит: строка шага та же, что в `43d8cfad6`. Поэтому С-2 остаётся открытым советом с прежним состоянием и не закрыт. `check_context.sh` = `exec python3 -B "$HERE/context.py"`, исполняется одно и то же. Guard подключён исполнением: `$B --repo .` вызывает настоящие `scripts/lib_fast_track.py subject-admit` (`probe.command`) и `zamok_predmeta.sh --sudit` (`lock.py`).
- CI на точном HEAD (`gh`, см. О-6):
  - `gh run list --commit ad48d840c…` → run 51515554433 (`pull_request`, conclusion success). Jobs: `klass` success, `legkij` success, `ci`/`obshchij`/`antiplacebo`/`tyazhelyj-itog` skipped.
  - Причина — `tyazh=reuse`. `GITHUB_REPOSITORY=a3ka/dev-harness bash scripts/ci_klass.sh reshenie` в чистом клоне на OBJECT → `kod=cc732d672e937a5f036a6c95f16578d96b7d8a6a3f1b22017c7a0b123a5be696`, `tyazh=reuse`, `istochnik=9cbe45d2d1ce358a646453331bdfd753380f3276`. `ci_klass.sh hash 9cbe45d2d` → тот же kod.
  - Тяжёлый run источника 51483189712 (9cbe45d2d): все lane `ci (l1…l7)` success, `tyazhelyj-itog` success, `legkij` failure. Лог l7 (job 159143018030) содержит `+ bash scripts/gen_ci_steps.sh --check && … fast_sudja_slitaya_268 …`, `CELLS 92 FAILURES 0` ×2, `ZHIVYH 0 LIVE []`, `CELLS 92 STABS 13`, `замер: check:fast-sudja-slitaya-268-family-selftest 117`.
  - Шаг 268 исполнен на коде с тем же кодовым хешем `ci_klass.sh` (учётные пути исключены). На самом SHA OBJECT он исполнен reuse-механизмом. Для рискового класса это допустимое свидетельство PR-гейта, а до done нужен штатный прогон на HEAD слияния (О-6).

## К-06. Советы Rev268a и прочие остатки

- **С-1** (T читается дважды, `:2549` и `:1545`) — вне дельты, состояние прежнее, не пересуживается.
- **С-2** — вне дельты, состояние прежнее, см. К-05.
- **Новые советы:**
  - С-3 (implementer): guard равносилен `base == head`. Ветвь сбоя Git у `is_ancestor` здесь значит «не отказывать». Без уничтожения объектов доверенного R это недостижимо.
  - С-4 (orchestrator): «8 новых клеток» в задании — на деле 12 клеток (8 direct + 4 lock), красных на OBJECT4 — 8.
- **О-2** (остаточный риск текста). Frontier frozen 268/2 не называет отказ «H ≤ M^1 → `judge-no-merge`». Код и оракул (`reference.py:85`) следуют И2 («Отсутствие M при ff … собственные причины Frontier») и обещанию §Предмет, не букве Frontier. Текст 268/2 я не меняю. Правка возможна только в v3 с критиком и словом владельца.

## Карта классов

К-01: чисто — `check_provodka.sh [--grammar]` → rc 0; текст контракта = frozen 268/2 (diff пуст); `check_sdacha.sh --run` — NOT_RUN.
К-02: н/п — sourceCanon контракт не объявляет.
К-03: чисто — 258 `--repo .` ровно три известные красные, 259/264 rc 0 (К-03 выше).
К-04: чисто — `git show --stat` по четырём коммитам ⊆ ЗОНА implementer/architect/orchestrator; `gen_ci_steps.sh --check` rc 0.
К-05: чисто — каждый пункт приёмки записан командой с rc.
К-06: чисто — сбоев среды в приведённых прогонах не было.
К-07: чисто — `$B --repo .` rc 0 против настоящих `lib_fast_track.py` и `zamok_predmeta.sh`; честный no-ff FAST.
К-08: остаток — О-1 (порядок проверок при H<B), О-4 (судят M вместо H).
К-09: чисто для Б-1 — конформный DAG «ff + поздний merge от H» покрыт клетками protected/safe/honest/y-from-b и своей пробой; остаток О-1.
К-10: чисто — `probe.py:evaluate` сравнивает полный rc/stdout/stderr и снимки до/после; lock-клетки проверяют CHANNELS/START_EFFECT/DENIAL_LEDGER.
К-11: чисто — миры строят собственные `.git` с опубликованным `refs/remotes/origin/main` (`worlds.py`); своя проба — свои DAG.
К-12: чисто — литералы `cases.py:15-18` фиксированы до вызова субъекта; architect-коммит раньше implementer; drop-guard = OBJECT4 → 8 RED.
К-13: н/п — новых секретов и каналов вывода дельта не вводит; место `no-merge` из закрытого `JUDGE_PLACES`.
К-14: чисто — `--stabs` 26 предъявлений, HONEST_NEIGHBOR True у всех.
К-15: чисто — CELLS 92 / STABS 13 / 12 новых клеток пересчитаны своей мерой (импорт каталога).
К-16: чисто — Б-1 закрыт исполнением (К-02); класс «H ≤ M^1» закрыт целиком.
К-17: н/п — «АРХИТЕКТУРА: н/п — станционная Git-дверь».

## Строки норм

ОСТАТОК: НЗ-1 «компрометация доверенного REPO/refs/remotes/origin/main, Git/PATH/same-uid» — не укусил: проба и батарея не подменяют R; топология настоящая (`merge --ff-only`, `merge --no-ff`). Место в диффе: `merged_pair` читает только `trusted`.
ОСТАТОК: НЗ-2 «определение исходного PR среди нескольких merges; отказ, не эвристика» — не укусил: `ff-then-y-then-z` → rc 2 `judge-ambiguous` (своя проба); клетки ambiguous/{alpha,beta} GREEN.
ОСТАТОК: НЗ-3 «допуск после ff/rebase … именованный отказ» — не укусил на OBJECT: `scripts/lib_fast_track.py:1508-1509` даёт `judge-no-merge` во всех мирах «ff + поздний merge» (К-02); в вызове 1 — укусил (Б-1), закрыто.
ОСТАТОК: НЗ-4 «ложный смысл integration/e2e карточки» — не укусил: `admit()`/`required_test` в дельте не тронуты (diff — две строки `merged_pair`).
ОСТАТОК: НЗ-5 «три отказа 258 norms/route-five-steps/reviewer-real-test» — не укусил: на OBJECT ровно эти три (К-03).
СВЕРКА-СТАНДАРТОВ: н/п. AGENTS.md не объявляет `docs/ARCHITECTURE.md` и `docs/CODING-STANDARDS.md`, этих файлов в дереве нет. Внутреннее соглашение файла соблюдено: новая строка использует существующие `is_ancestor` и `judge_refuse` из закрытого `JUDGE_PLACES`.
СВЕРКА-АРХИТЕКТУРЫ: н/п. Контракт объявляет «АРХИТЕКТУРА: н/п — станционная Git-дверь». В дереве нет `tooling/checks/cli.js` и `bindings.json`, поэтому находку командой `finding new` завести нечем. Новых писателей нет: нога только читает. Новых операций нет, долг не расширен.
ПАРАЗИТНАЯ СЛОЖНОСТЬ (050):
- guard `is_ancestor(trusted, head, base) → judge_refuse('no-merge')`. (1) И2, НЗ-3, §Предмет. (2) Состояния нет, отказ явный. (3) Один файл, число файлов не выросло. (4) Две строки, интерфейс не растёт. (5) Потребитель — клетки ff-later-merge и шаг CI. ESSENTIAL. Форма проще — `base == head` (С-3), тот же исход на 92 клетках [INFERENCE: эквивалентность выведена из уже доказанного B ≤ H, прогон не делал].
- Клетки `judge-ff-later-merge-*` / `lock-ff-later-merge-*` / LINKS `accept-preexisting-head` / `mutations.py`. (1) Б-1 (К-09/К-16). (2) Нет. (3) Каталог фикстуры. (4) —. (5) `$B --repo .`, `--stabs`, шаг CI. ESSENTIAL: без них drop-guard зелёный, как было на 80/0.
- `mutations.INTRODUCED_HEAD_GUARD`/`introduce_head_guard`. (1) Мутации на историческом свидетеле `f29961ae7` должны сохранять свои красные клетки после Б-1. (2) Явное, отказ `INTRODUCED_HEAD_ANCHOR`. (3) 1 файл. (4) Мелкая функция. (5) `--mutations` — нога SDACHA, не шага CI; не повторяет `mut268b`. ESSENTIAL.

## NOT_RUN

- Полный `RED_113_FULL=1` — запрещён заданием.
- Живой GitHub merge PR #1874. CI-статус прочитан через `gh` (К-05), сам merge не делался.
- `bash scripts/check_sdacha.sh . contracts/268-fast-sudja-slitaya-golova.md --run` — по заданию NOT_RUN.
- `bash $B --mutations` (нога SDACHA, вне строки шага CI) — не запускал. Вместо неё — свои три мутации (К-04).
- Семь CI-ключей 208/167/246/229/235/218/234 по одному — вне scoped-повтора. Дельта Б-1 меняет только `merged_pair`, а он достижим лишь после шлюза `:2549`. Свидетельство — тяжёлые lane l1–l7 success на коде-близнеце `9cbe45d2d` (К-05).
- Перестановка guard до `B ≤ H` — не мутировал, см. замер Adv268c (О-1).
- Полный baseline 258 на `1e2277ee3` — не перезапускал. Сверена точная тройка из frozen 268/2 на OBJECT. Rev268a К-05 на OBJECT4 дал те же три клетки.

## Вывод

accept. Б-1 закрыт исполнением. Миры «H на main fast-forward'ом, затем merge следующего PR от H» на OBJECT дают rc 2 `judge-no-merge`, а на дверь `--sudit` — rc 1 без START. На OBJECT4 те же миры давали FAST и START. Честный `--no-ff` безопасной H остаётся FAST, защищённой — rc 1 PROTECTED_PATH. Приёмка 268 даёт 92/0, stabs — ZHIVYH 0, у 258 ровно три известные красные, 259 и 264 дают rc 0. Остатки О-1…О-6 и советы С-1…С-4 слияние не блокируют. До done orchestrator должен получить штатный тяжёлый прогон на HEAD слияния (О-6).
