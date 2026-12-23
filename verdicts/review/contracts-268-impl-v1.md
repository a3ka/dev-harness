FAIL
OBJECT=eaee942acf3db9999306518261911a589a3dabcd
КЛАСС=рисковый
СУД: repo=dev-harness; предмет=268; фаза=реализация (замороженный 268/2); роль=reviewer; вызов=1; сессия=Rev268a; модель-план=anthropic/claude-opus-5-5; модель-факт=anthropic/claude-opus-5-5; SHA=eaee942acf3db9999306518261911a589a3dabcd; предыдущий=Adv268b accept

`bash scripts/models_actual.sh --tsv --bind --session Rev268a` → rc 0:
```
reviewer	anthropic/claude-opus-5-5	allowed	Rev268a	eaee942acf3db9999306518261911a589a3dabcd
reviewer	anthropic/claude-opus-5-5	allowed	Rev268a	eaee942acf3db9999306518261911a589a3dabcd
```

Контракт: frozen/contracts/268/2. `git diff frozen/contracts/268/2 HEAD -- contracts/268-fast-sudja-slitaya-golova.md fixtures/workshop_project/fast_sudja_slitaya_268` пуст. Копия: `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/t97814c58a/m`, ветка `wip/268/reviewer`, создана `git switch -C` на OBJECT. Батареи шли в чистом клоне `<копия>/tmp/clean` (`git clone --local --no-hardlinks`, detached OBJECT). Окружение: `TMPDIR=<клон>/tmp/j`, `PYTHONDONTWRITEBYTECODE=1`, pinned shellcheck 0.11.0, `nice -n 10`, прогоны по одному. Мутации и пробы — в одноразовых клонах `<копия>/tmp/{mut1,mut2,mut3,deg1,deg2,deg3,fix1}` и в `<копия>/tmp/repro`. Push не делал. `zamok_predmeta.sh --sudit` напрямую не запускал. Запись «СУД» ведёт оркестратор в HANDOFF ветки состояния origin/wip/011/s1/orchestrator. В этой копии её нет, и это не БЛОК-СРЕДЫ.

Находки (reslop): `.review/2026-12-23-268.md`, status: ready. **Один блок Б-1**, 3 остатка, 2 совета.

## К-01. Область правки, авторство, атомарность — соответствует

```
$ git log --format='%h an=%an <%ae> cn=%cn <%ce>' 738e12368..HEAD
eaee942ac an=implementer <implementer@dev-harness.local> cn=implementer <implementer@dev-harness.local>
43d8cfad6 an=orchestrator <orchestrator@dev-harness.local> cn=orchestrator <orchestrator@dev-harness.local>
eb478c28b an=implementer <implementer@dev-harness.local> cn=implementer <implementer@dev-harness.local>
$ git show --stat --format= <c>
eb478c28b: scripts/lib_fast_track.py +140/−8 (вместе с zamok), scripts/zamok_predmeta.sh 8 ++-
43d8cfad6: .github/workflows/ci.yml 14 +-, registry/ci-steps.tsv +1, registry/ci-zamery.tsv +1
eaee942ac: scripts/lib_fast_track.py +49/−15
```
Хэши в задании (`13d3a3656`, `4b7a2f348`) отличаются от хэшей в ветке, потому что ветку перебазировали. Patch-id совпадают: `8cea19f2…` у 13d3a3656 и eb478c28b, `f77b0990…` у 4b7a2f348 и 43d8cfad6. База OBJECT — `738e12368`, предок `724f96128`; это эпоха 724f96128. Все изменённые файлы лежат в зонах. Implementer правил `scripts/lib_fast_track.py` и `scripts/zamok_predmeta.sh`. Orchestrator правил `registry/ci-steps.tsv` и `registry/ci-zamery.tsv` (по одной своей строке; `+step check:fast-sudja-slitaya-268-family-selftest 150 …`, `+check:fast-sudja-slitaya-268-family-selftest 150 150 0`) и `.github/workflows/ci.yml`; `ci.yml` сгенерирован, `gen_ci_steps.sh --check` даёт rc 0. Контракт и фикстуры architect в дельте 738e12368..OBJECT не менялись, оракул не подогнан (п. 3). Каждый коммит решает одну задачу (п. 5). Норму дельта не правит (п. 6). Строку `РАЗРЕШИЛ-ВЛАДЕЛЕЦ` не пишу.

## К-02 — Б-1 (БЛОК; architect → implementer): ложный допуск судьи FAST на защищённом пути после ff и следующего merge

ПРОИСХОЖДЕНИЕ: пропущен-ранее (Frontier frozen 268/2, исполнен production буквально). КЛАСС: К-16 (граница модели угроз по смыслу); смежно К-09 — нет клетки этого конформного вида DAG.

**ОБЯЗАТЕЛЬСТВО.** §Предмет: «безопасная слитая H допускает судью, защищённая/неопределённая область — нет». И3: «Защищённый путь — прежний rc1 PROTECTED_PATH». И2 и НЕ ЗАЩИЩАЕТ: «От допуска после ff/rebase … именованный отказ». Строка приёмки: «правка … защищённого пути в H … тогда … прежние rc1».

**СОСТОЯНИЕ.** Это настоящий Git-DAG без подделки доверенного R. H меняет `secure/key.js` (protectedPaths `secure/**`), и main переходит на H fast-forward'ом. Следующий обычный PR Y ответвлён от main, то есть от H, и слит `git merge --no-ff`: M2 = merge(H, Y), M2^1 = H. Опубликовано `refs/remotes/origin/main = M2`. Судья: OBJECT=H, head=H, быстрая карточка 761 в H.

**НАБЛЮДЕНИЕ.** `merged_pair` (`scripts/lib_fast_track.py:1478-1508`) отбирает кандидата только по условию `H ≤ не-первый родитель` (`:1492`). H ≤ M2^2, поэтому M2 — единственный кандидат: он на first-parent линии, не octopus. Получается B = M2^1 = H, условие `B ≤ H` истинно, `admit(trusted, card, H, H)` проверяет пустую область, а `scope(H, M2)` проверяет только Y. Собственное изменение H на защищённом пути не проверяет никто, и выдаётся FAST. Тот же вход без последующего merge даёт именованный отказ `judge-no-merge`. Обычный следующий PR превращает этот отказ в допуск.

Воспроизведение: `python3 -B tmp/repro/ff_later_merge.py tmp/clean <hchange> <yfork>`. Проба строит мир по образцу `worlds.py` и вызывает argv батареи `probe.command`. Затем тот же argv исполняется с baseline `1e2277ee3:scripts/lib_fast_track.py`, потом считается оракул `reference.observe`.
```
== protected y-from-h            (rc пробы 0)
H a8ee7926… M2 9a0aaab0… M2^1 a8ee7926… B(mint) 567a8951…
H..B diff: ['secure/key.js']
SUBJECT rc 0 stdout 'FAST\n' stderr ''                                  ← OBJECT: ложный допуск
BASELINE_1e2277ee3 rc 2 stdout '' stderr 'NOT_DETERMINED: refs.base\n'  ← до 268: отказ
ORACLE (0, 'FAST\n', '')                                                 ← оракул батареи согласен с production
== safe y-from-h
SUBJECT rc 0 'FAST\n'; BASELINE rc 2 refs.base; ORACLE FAST
== protected y-from-b            (сосед: Y ответвлён от B, не от H)
SUBJECT rc 2 'NOT_DETERMINED: refs.base:judge-no-merge\n'; BASELINE rc 2 refs.base; ORACLE judge-no-merge
```
Цепочка до двери `--sudit`. `zamok_predmeta.sh:1615-1622` передаёт `subject-admit --klass sudja --main-repo "$REPO" --object "$obj"`. При stdout `FAST` выставляется `_ft_fast=1`, и судья получает START: так выглядит клетка `lock-merged-safe` (`PUSCHEM Reviewer268 Complior-mob/761 (sudja/reviewer)`) на том же шве. Дверь `--sudit` с этим миром я не запускал: задание это запрещает. Вывод START для мира Б-1 — [INFERENCE] по коду и клетке lock-merged-safe.

Достижимость. Нужны прямой push или ff в main и сразу после него обычный `--no-ff` merge следующего PR от tip main, например «Create a merge commit» на GitHub. Оба события штатные, и модель угроз объявляет ff достижимым входом. Атакующий здесь не нужен.

Классификация. Production исполняет Frontier контракта буквально, и `reference.py` (`:62-84`) на этом входе тоже даёт FAST. Значит, расхождение не между кодом и оракулом, а между Frontier и обещаниями И2/И3 самого frozen 268/2. Поэтому починка начинается у architect: новая редакция Frontier и freeze, затем implementer. Батарея 80/0 этот вход не покрывает: в мире `ff` T=H, последующего merge нет. По Н-39 стаб к ветви и клетку привязывает architect по коду, не по прозе.

Более простая форма, проходящая те же строки приёмки (для architect; не проект). После выбора единственного кандидата нужен отказ, если H уже была на main до M: `if is_ancestor(trusted, head, base): judge_refuse('no-merge')`. Проверка в одноразовом клоне `tmp/fix1` (`python3 -B tmp/repro/mutate.py tmp/fix1 fix1`) — в К-04.

## К-03. Реализация против §Предмет, И1–И6 и Frontier (прочее) — соответствует, кроме Б-1

Диф `scripts/lib_fast_track.py` и `scripts/zamok_predmeta.sh` прочитан целиком (`git diff 738e12368 HEAD -- …`).
- Шов. Новая нога вызывается только при `--klass sudja`, непустых `--main-repo` и `--object` и разрешимом `refs/remotes/origin/main` в R (`:2547`). Иначе работает `legacy_admit`, то есть прежний код `subject-admit` дословно: `card_of` и `admit(repo, card, --base, head)`. Неизвестный класс даёт rc 2 `NOT_DETERMINED: input` (`:2535-2537`). Zamok передаёт `--klass "$klass" --main-repo "$REPO" --object "$obj"`. У судьи OBJECT обязателен: 40 hex, иначе `BITYJ_VHOD` (`zamok_predmeta.sh:1501-1505`). `_ft_head` — SHA из `rev-parse`.
- И2. O=H сравниваются после разрешения в R (`:1539-1542`). T, M и B берутся только из R. `--base`, ветка и SCOPE в новой ноге не участвуют. Клетки poison-* и object-mismatch/gc-fallback зелёные.
- И3. Сначала `admit(trusted, card, B, H)`, затем `scope(trusted, B, M)`. Политики B/H и B/M и BUILTIN — из `scope()` без изменений. Клетки evil-merge, evil-policy, policy-removal, builtin, safe-symlink, safe-gitlink, case-sensitive и empty-merged зелёные.
- Деградация на прежнюю ногу без T/`--object` в R закрыта отказом. Пустой `--base` → `resolve('')` даёт rc 2 `NOT_DETERMINED: refs.base`. Своя проба пути не делалась: Adv268b п. 2–4 прогнал это, и вывод в его вердикте. Ложного допуска на защищённом пути по этому пути я не нашёл (К-04, REV-DEG*).
- И4. `check_fast_track_scope.sh`, `make_task`, `spawn_agent` и `fast_done` не тронуты (дифф). Клетки scope-*, worker-merged и unmerged-* зелёные. Батареи 259/264 дают rc 0 (К-05).
- И5. Новые наружные строки — только `NOT_DETERMINED: refs.base:judge-<место>` из `JUDGE_PLACES` с fallback `base` и прежние строки. Git stderr наружу не выходит: `git_out`/`git_ok`/`commit_of` с `capture_output`.

## К-04. Честность проверки — мутации по одной в одноразовых клонах

`python3 -B tmp/repro/mutate.py tmp/<n> <n>` — одна замена с точным якорем, затем `bash $B --repo .` в клоне.
```
REV-MUT1 (снят scope(trusted, B, M), :1558)        → rc 1 CELLS 80 FAILURES 7: RED judge-merge-policy-not-read/alpha, evil-merge/alpha|beta,
                                                     evil-policy/alpha|beta (OUTCOME rc 0 FAST), lock-evil/alpha|beta (CHANNELS,RC,DENIAL_LEDGER PUSCHEM)
REV-MUT2 (снято head_sha != object_sha, :1541)     → rc 1 CELLS 80 FAILURES 4: RED object-mismatch/alpha|beta (rc 0 FAST),
                                                     gc-fallback/alpha|beta (rc 2 judge-no-merge вместо judge-head)
REV-MUT3 (снято B ≤ H в merged_pair, :1506)        → rc 1 CELLS 80 FAILURES 2: RED base-not-ancestor/alpha|beta (rc 2 refs.base вместо refs.base:judge-base)
REV-DEG1 (снято условие опубликованной main, :2547) → rc 0 CELLS 80 FAILURES 0   (О-1)
REV-DEG2 (снято условие --object, :2547)            → rc 0 CELLS 80 FAILURES 0   (О-1)
REV-DEG3 (снят шлюз быстрой карточки, :1537)       → rc 0 CELLS 80 FAILURES 0   (О-1)
REV-FIX1 (+ if is_ancestor(trusted, head, base): judge_refuse('no-merge') после :1507) → rc 0 CELLS 80 FAILURES 0;
          проба Б-1 на tmp/fix1: SUBJECT rc 2 'NOT_DETERMINED: refs.base:judge-no-merge\n' (ORACLE по-прежнему FAST)
```
Три предметные мутации ловятся названными клетками, так что оракул не подогнан под код. Деградационные мутации по О-1 батарея не ловит. Достижимость реального дефекта из них:
- DEG1. Ложного допуска нет. Без T в R судья уходит в merged-ногу, и та отказывает (`judge-base`/топология). Это регресс ключей CI, тот же класс, что доказанный дефект OBJECT3: Adv268b воспроизвёл честный rc 0 FAST против mutant rc 2 `NOT_DETERMINED: refs.base:judge-base`. Ловят его сейчас только CI-ключи, батарея 268 его не ловит.
- DEG2. Из production недостижимо: zamok для судьи всегда передаёт 40-hex OBJECT (`zamok_predmeta.sh:1501-1505`). При пустом `--object` в публичном CLI нога даёт отказ `judge-head`, ложного допуска нет.
- DEG3. Ложного допуска нет. Предмет без быстрой карточки получил бы топологический отказ вместо прежнего `NOT_FAST` и попал бы в регресс полного маршрута судьи (класс OBJECT3).

Итог: из недостающих клеток О-1 ложный допуск на защищённом пути недостижим, регресс ключей CI достижим только как будущая правка. Это совет architect (testFinding=residual), не блок.

Рецепт мира Б-1 (то же делает `tmp/repro/ff_later_merge.py`; репозиторий — как в `worlds.py`, protectedPaths `secure/**`, карточка 761):
```
git switch -c wip/761/author;  echo candidate > secure/key.js; git commit -am candidate      # H
git switch main; git merge --ff-only H                                                      # H на main без merge
git switch -c wip/999/other H; echo other > app/other.js; git add -A; git commit -m other   # Y от H
git switch main; git merge --no-ff --no-edit wip/999/other                                  # M2 = merge(H, Y)
git update-ref refs/remotes/origin/main M2; git clone --local --no-hardlinks . ../candidate
python3 -B scripts/lib_fast_track.py subject-admit --repo ../candidate --base M2 --head H --number 761 \
        --klass sudja --main-repo . --object H     → rc 0 FAST
```

## К-05. Приёмка — сырой вывод своей мерой (чистый клон на OBJECT)

```
B=fixtures/workshop_project/fast_sudja_slitaya_268/red_fast_sudja_slitaya_268.sh
bash $B --repo .     → rc 0; последняя строка CELLS 80 FAILURES 0 (все 80 строк GREEN, включая lock-merged-safe/lock-unmerged PUSCHEM)
bash $B --model      → rc 0; CELLS 80 FAILURES 0; своя мера: awk '{print $1}'|uniq -c → 80 GREEN, дубликатов имён 0
bash $B --catalog    → rc 0; CELLS 80 STABS 12
bash $B --sintaksis  → rc 0
bash $B --stabs      → rc 0; 24 строки STAB (12 имён × alpha/beta), все CONTROL True NAMED_RED True HONEST_NEIGHBOR True; ZHIVYH 0 LIVE []
bash fixtures/workshop_project/fast_sudja_slitaya_268/check_context.sh → rc 0 (FROZEN_SOURCES 157 INTERSECTIONS 393 PINNED_TAGS 461; 258/2, 259/2, 264/1)
python3 -B fixtures/workshop_project/fast_sudja_slitaya_268/context.py → rc 0 (тот же вывод)
bash fixtures/workshop_project/fast_track_258/red_fast_track_258.sh --repo . → rc 1; ровно не-зелёные строки:
  CELL norms RED NORMS_MISSING SUBJECT_RC 1
  CELL route-five-steps RED NORM_MISSING SUBJECT_RC 1
  CELL reviewer-real-test RED NORM_MISSING SUBJECT_RC 1
  CELLS 246 FAILURES 3            (своя мера: grep -v '^CELL [^ ]+ GREEN' оставил только эти 4 строки)
258 штатные CI-ноги: --model rc 0 CELLS 246 FAILURES 0; --stabs rc 0 ZHIVYH 0; --catalog rc 0 CELLS 246 STABS 90; --sintaksis rc 0;
  python3 -B fixtures/workshop_project/fast_track_258/context.py rc 0;
  bash scripts/check_fast_track_scope.sh --repo . --base HEAD --head HEAD → rc 2 (NOT_DETERMINED: profile.base) — рецепт `[ $? -eq 2 ]` даёт успех
bash fixtures/workshop_project/fast_done_reviewer_259/red_fast_done_reviewer_259.sh --repo . → rc 0; CELLS 665 FAILURES 0
bash fixtures/workshop_project/fast_done_sync_264/red_fast_done_sync_264.sh --repo .          → rc 0; CELLS 54 FAILURES 0
bash scripts/gen_ci_steps.sh --check → rc 0
bash scripts/verify_ci_parity.sh     → rc 0 (… расхождений: 0)
bash scripts/check_ci_weights.sh     → rc 0 (ok: веса по замеру: 183 ключей)
bash scripts/check_provodka.sh . contracts/268-fast-sudja-slitaya-golova.md          → rc 0
bash scripts/check_provodka.sh --grammar . contracts/268-fast-sudja-slitaya-golova.md → rc 0
bash scripts/check_spec_ready.sh / check_threat_model.sh / check_precision_gate.sh . <контракт> → rc 0 / 0 (ЗАЩИЩАЕТ 3, НЕ ЗАЩИЩАЕТ 5) / 0
```
Семь ключей прогонялись через `bash scripts/run_ci_lane.sh <ключ>`, по одному:
```
check:zamok-object-predok-208-family-selftest → rc 0 (68 с; STABY 208: SVJAZI 73 ZHIVYH 0)
check:obryv-167-family-selftest               → rc 0 (13 с; CHECKED 8 CASES; FAILURES 0 ×2)
check:bjudzhet-krugov-246-family-selftest     → rc 0 (255 с; CELLS 53 FAILURES 0; CELLS 53 STABS 25 PRODUCTION_RED 2)
check:judges-policy-229-family-selftest       → rc 0 (1566 с; STABY 62 SVJAZI 84 ZHIVYH 0)
check:okno-frozen-v-pr-218-family-selftest    → rc 0 (309 с; STABY=43 SVJAZI=88 POIMANY=88 ZHIVYH=0; CELLS=254 MUTATIONS=43 BINDINGS=88)
check:vynos-znachenij-234-family-selftest     → rc 0 (103 с; STABY 26 SVJAZI 32 ZHIVYH 0; FORMAT 0 CATALOG 0 CELLS 48 STABS 26 LINKS 32)
check:zakryt-spawn-235-family-selftest        → прогон 1 rc 2 (1342 с; CELL unknown-spawn-architect-lib-unreadable-row KRASNO … нет свидетельства модели: architect)
                                                прогон 2 rc 2 (117 с; CELL hook-project-process-open KRASNO … REESTR_ZAKRYTIJ_NEDOSTUPEN: 118)
                                                прогон 2b rc 2 (0 с; NOT_IMPLEMENTED: [Errno 28] No space left on device … run-lqaqzgf7)
                                                прогон 3 (после освобождения диска) rc 1 (1613 с): --repo/--model/--stabs/--catalog зелёные
                                                  (CELLS=376 KRASNYE=0 ×3; MUTANTS=75 LINKS=75 ZHIVYH=0; CELLS=376 MUTANTS=75 LINKS=75);
                                                  отказ на ноге context.py, вручную: --sintaksis rc 0;
                                                  python3 -B …/zakryt_spawn_235/context.py rc 1 AssertionError: SNAPSHOT_TAG_CHANGED frozen/contracts/001/1
```
235 отнесён к среде, а не к дефекту 268. Обоснование:
1. В прогонах 1–2 на станции кончился диск. `df -h .` показал `437G 414G 474M 100%`, прогон 2b упал на ENOSPC. Мой scratch `tmp/clean/tmp/j` (3,0 ГБ) я удалил, после этого `40G` свободно. Красные клетки 1–2 различны и лежат в 235-слое (`make_task`/`lib_closed_subject.sh`), а дельта 268 его не трогает.
2. Прогон 3 зелёный на всех предметных ногах. Нога `context.py` сверяет снимок ref-идентичностей тегов, и в копии ref `frozen/contracts/001/1` лёгкий: `for-each-ref` → `commit 9a821fb31…`. Снимок 235 ждёт объект аннотированного тега `892b07e33…` (`git cat-file -t` → `tag`, объект в копии есть). Расходится локальное хранилище refs копии, а не OBJECT. Фикстуры 235 в дельте 738e12368..OBJECT не менялись, поэтому на базе исход тот же: те же теги, тот же файл. Нога context.py 235 — NOT_RUN (среда). Задание говорит, что CI OBJECT зелёный, но своей мерой я это не подтверждал.

## К-06. Проводка и CI-шаг

`ПРОВОДКА: guard=scripts/lib_fast_track.py`, `guard=scripts/zamok_predmeta.sh` плюс `ПРОВОДКА-ЭНФОРСМЕНТ`: обоснование чистого энфорсмента (механическая ветвь двери судьи, нормы ролей не меняются) честное. `check_provodka.sh` даёт rc 0. Ноги шага `check:fast-sudja-slitaya-268-family-selftest` (разбор `ci-steps.tsv` по ` && `): `gen_ci_steps.sh --check`, pinned shellcheck, затем `$B --repo .`, `--model`, `--stabs`, `--catalog`, `--sintaksis` и `python3 -B fixtures/workshop_project/fast_sudja_slitaya_268/context.py`. Все ноги из строки критерия на месте. Контекстная нога относится именно к этому предмету (`fast_sudja_slitaya_268/context.py`; `check_context.sh` = `exec python3 -B "$HERE/context.py"`; совет С-2). В строке шага guard не назван словом. Подключён он иначе: нога `$B --repo .` исполняет настоящие `scripts/lib_fast_track.py subject-admit` (probe.command) и `scripts/zamok_predmeta.sh --sudit` (lock.py, `source=repo`). По word-boundary оба guard также названы в шагах 259 (`python3 -B scripts/lib_fast_track.py --help; [ $? -eq 2 ]`) и 167 (`bash -n scripts/zamok_predmeta.sh`). Ключ шага стоит в lane l7 `ci.yml:282`.

## К-07. Остатки и советы

- Остатки: О-1 (architect, = Adv268b О-1, клетки деградации; исход по К-04), О-2 (architect, = Adv268a К-08), О-3 (orchestrator, три известные красные 258 — вне 268). Подробности и ловцы — в `.review/2026-12-23-268.md`.
- Советы: С-1 (implementer, T читается дважды, `:2547` и `:1543`), С-2 (orchestrator, имя контекстной ноги).

## Карта классов

К-01: чисто — `check_spec_ready.sh`, `check_threat_model.sh`, `check_precision_gate.sh`, `check_provodka.sh [--grammar]` → rc 0 каждая; `check_sdacha.sh --run` — NOT_RUN (ниже).
К-02: н/п — sourceCanon контракт не объявляет (`grep sourceCanon` по контракту пуст).
К-03: чисто — 258 `--repo .` CELLS 246 FAILURES 3 (ровно три известные), 259 CELLS 665 FAILURES 0, 264 CELLS 54 FAILURES 0, ноги CI 258 rc 0.
К-04: чисто — `git show --stat` по трём коммитам ⊆ ЗОНА implementer/orchestrator; `gen_ci_steps.sh --check` rc 0.
К-05: чисто — каждый пункт приёмки К-05 записан командой с rc.
К-06: чисто — отказ среды (ENOSPC) дал `NOT_IMPLEMENTED … rc 2` у 235, а не красную клетку 268.
К-07: чисто — `$B --repo .` rc 0 против настоящих `lib_fast_track.py` и `zamok_predmeta.sh`.
К-08: блок — Б-1 (ни одна клетка не различает «H уже в main до M»); остаток О-1/О-2.
К-09: блок — Б-1 (конформный вид DAG «ff + последующий merge от H» не покрыт).
К-10: чисто — батарея сравнивает полный rc/stdout/stderr и эффект (`probe.py evaluate`, `lock.py` CHANNELS/START_EFFECT/REPO_EFFECT).
К-11: чисто — миры строят собственные .git с опубликованным `refs/remotes/origin/main` (`worlds.py`), это не репозиторий субъекта.
К-12: чисто — оракул исполняет pinned-код `aa2b55de0:scripts/lib_fast_track.py` (`reference.prior`), формат не самописный.
К-13: н/п — секретных входов у ноги нет; наружный whitelist проверен по `JUDGE_PLACES` (К-03 И5).
К-14: чисто — `--stabs` HONEST_NEIGHBOR True у всех 24 предъявлений.
К-15: чисто — числа К-05 взяты из вывода; CELLS 80 и 24 STAB пересчитаны своей мерой.
К-16: блок — Б-1.
К-17: н/п — «АРХИТЕКТУРА: н/п — станционная Git-дверь»; `tooling/checks/cli.js` в дереве нет.

## Строки норм

ОСТАТОК: НЗ-1 «компрометация доверенного REPO/refs/remotes/origin/main, Git/PATH/same-uid; ловец оператор и независимый reviewer» — не укусил. Б-1 не требует подделки R: топология настоящая.
ОСТАТОК: НЗ-2 «определение исходного PR среди нескольких merges; отказ, не эвристика» — не укусил. В мире Б-1 кандидат ровно один, отказа неоднозначности нет, и это проявление Б-1, а не НЗ-2.
ОСТАТОК: НЗ-3 «допуск после ff/rebase … именованный отказ» — укусил: `merged_pair :1478-1508`. ff с последующим merge от H даёт FAST вместо именованного отказа (Б-1).
ОСТАТОК: НЗ-4 «ложный смысл integration/e2e карточки; ловец reviewer и CI» — не укусил: карточная грамматика `admit()` и `required_test` в дельте не тронуты.
ОСТАТОК: НЗ-5 «три отказа 258 norms/route-five-steps/reviewer-real-test; ловцы adversary/reviewer» — не укусил: на OBJECT ровно эти три (К-05).
СВЕРКА-СТАНДАРТОВ: н/п. В AGENTS.md не найдено ни ARCHITECTURE.md, ни CODING-STANDARDS (`grep -c` → 0), `docs/ARCHITECTURE.md` и `docs/CODING-STANDARDS.md` в дереве нет. Внутреннее соглашение файла соблюдено: все git-вызовы новой ноги идут через `git_env()`.
СВЕРКА-АРХИТЕКТУРЫ: н/п. Контракт объявляет «АРХИТЕКТУРА: н/п — станционная Git-дверь». `tooling/checks/cli.js`, `bindings.json` и модель в дереве отсутствуют или не тронуты. Новых писателей нет: нога только читает. Долг не расширен. Находку командой `finding new` завести нечем: инструмента нет.
ПАРАЗИТНАЯ СЛОЖНОСТЬ (050):
- `judge_admit`/`merged_pair`/`judge_refuse`/`JUDGE_PLACES`. (1) Frontier и И1–И3. (2) Состояние явное: аргументы и rc/строка отказа. (3) Вместе меняются lib и zamok (1 строка вызова), число не выросло. (4) Интерфейс +3 опции, работа — восстановление M/B и две области; глубина нормальная. (5) Потребитель — `$B --repo .` и шаг CI. Повтора нет, `scope()` переиспользован. ESSENTIAL.
- `legacy_admit`/`card_of`/`commit_of`/`is_ancestor`. (1) И4: прежняя семантика. (2) Явное. (3) 1 файл. (4) Тонкие обёртки над существующим. (5) Используются обеими ногами. ESSENTIAL: `card_of` убирает дубль прежнего кода `fast_cards`+проверка единственности.
- Шлюз `:2547` (T, `--object`, затем карточка в `judge_admit`). (1) Сохранность ключей CI при прежних входах без T: доказанный дефект OBJECT3. (2) Явное, по аргументам и refs R. (3) 1 файл. (4) 1 строка. (5) CI-ключи 208/167/246/229/235/218/234. ESSENTIAL. Различающих клеток нет — остаток О-1.
- CI-шаг и замер. (1) Строка «CI-шаг … запускает B …». (2) Нет. (3) Генерация через `gen_ci_steps.sh`. (4) —. (5) Строка приёмки. ESSENTIAL.

## NOT_RUN

- Полный `RED_113_FULL=1`: запрещён заданием.
- Живой GitHub merge PR #1865 и CI-статус PR: в копии нет сети/`gh`. «CI зелёный 16:52Z» взят из задания, своей мерой не проверен.
- `bash scripts/check_sdacha.sh . contracts/268-fast-sudja-slitaya-golova.md --run`: не запускал (по заданию NOT_RUN).
- `zamok_predmeta.sh --sudit` на мире Б-1: запрещён заданием. Дверь проверена клетками lock-* батареи.

## Вывод

FAIL. Блок Б-1: судья получает FAST на защищённом пути, если H попала в main fast-forward'ом и следующий PR слит `--no-ff` от tip H. До 268 этот вход отказывал. Код исполняет Frontier контракта буквально, оракул согласен, поэтому починка начинается с architect (новая редакция и freeze), затем implementer. Остальная приёмка зелёная своей мерой.
