accept
OBJECT=8fc7944b3fe348ed3a3a47b9b312c4eb8b1228dc
СУД: (репо=dev-harness; предмет=218; фаза=impl-v5; роль=reviewer; вызов=SANKCIJA 5 (scoped, фикс Б-1), m3426, учёт 2026-12-01T20:00:34Z; модель-план=config/agent_models.json roles.reviewer=audit → tiers.audit.model=@opus, fallback @gpt-sol; сессия=Reviewer218e; предыдущий=FAIL impl-v4, Reviewer218d, 6d0e4eabe (archive/218/reviewer-v4-fail-6d0e4eabe), OBJECT 673d0de37; модель-факт: архивная строка трассы моделей — не назначение; факт сверяется с назначением реестра audit=@opus)

УЧЁТ: SANKCIJA dev-harness 218 reviewer 8fc7944b3fe348ed3a3a47b9b312c4eb8b1228dc 2026-12-01T20:00:34Z (m3426, слово владельца). Охват — только фикс Б-1 прошлого круга и неизменность остального. Поправка задания учтена: дельта фикса — `registry/ci-steps.tsv` (коммит 8fc7944b3); файла `registry/subject-risk-route.tsv` в дереве нет. Повторный FAIL — арбитру.

# Вердикт reviewer по 218 impl-v5: фикс Б-1 (guard 083 подключён литерально)

**Итог: accept. Блоков нет.**

- Б-1 закрыт. `check_provodka` 083: на main rc 0, на родителе фикса rc 1, на OBJECT rc 0. Это моя мера, раздел C.
- Остальное не изменилось. Дерево OBJECT отличается от прежнего OBJECT 673d0de37 ровно двумя файлами:
  - `registry/ci-steps.tsv` — фикс;
  - `registry/contracts.tsv` — учётные строки базы main.
  У main..OBJECT `registry/contracts.tsv` отсутствует.
- Проверка не ослаблена:
  - батарея 083 исполняется в CI l5 с прежними клетками: на OBJECT `083-батарея: ok=142 FAIL=0`;
  - `fixtures/_krasnye_083.sh`, `fixtures/ci_gen_083/`, `scripts/run_ci_lane.sh`, `scripts/check_provodka.sh`, `package.json` дельтой не тронуты.
- Остатки О-1, О-2, С-1, С-2 остаются открытыми. Ни один не блок, раздел E.

## Среда

- pwd: `/home/harness/.local/state/dev-harness-sessions/32bcfd57/zones/dev/.omp/profiles/dev/wt/tca355c3ec/m` — собственная копия, ветка `wip/218/reviewer`. До коммита ветка стояла на OBJECT.
- Одноразовый SSH-клон — `.rv218e/clone` внутри копии (Н-483):
  - `git clone ssh://git@github.com/a3ka/dev-harness.git`;
  - `git fetch origin wip/int-218/orchestrator main archive/218/reviewer-v4-fail-6d0e4eabe` и теги `frozen/contracts/218/*`;
  - `git checkout --detach 8fc7944b3`.
  - Результат: HEAD=`8fc7944b3fe3…`, `origin/main=3b3f4f1f49ed…`, `origin/wip/int-218/orchestrator=8fc7944b3fe3…`, тег `frozen/contracts/218/1`.
- Мир ДО — worktree клона `.rv218e/wt-85208090a` (родитель фикса). Контроль — `.rv218e/wt-3b3f4f1f4` (main).
- TMPDIR — `.rv218e/tmp`. Батареи запускались под `env -u GIT_AUTHOR_NAME -u GIT_AUTHOR_EMAIL -u GIT_COMMITTER_NAME -u GIT_COMMITTER_EMAIL`, двери — строго по одной.
- Не запускались: 103, pre_critic, check_sdacha, census. Push не делал. В коммит вошёл только этот файл.

## A. Область

```
$ git log --no-merges --format='%h %an <%ae>|%cn <%ce> %s' 3b3f4f1f4..8fc7944b3
8fc7944b3 orchestrator <orchestrator@dev-harness.local>|orchestrator <orchestrator@dev-harness.local> 218: фикс Б-1 Reviewer218d — команда lane-ключа 083 литеральным вызовом guard-файла
85208090a orchestrator <…>|orchestrator <…> 218: CI-дельта orchestrator — батарея 083 из ручного шага obshchij в lane-ключ check:ci-family-selftest
c00c8c3dd reviewer|reviewer · 20a4a9c88 reviewer|reviewer · f3348b1e3 implementer|implementer · 962acf551 architect|architect
9cf4677d3 implementer|implementer · 32c6de8ea architect|architect · 1b8b32d1d architect|architect · e60a0bf35 implementer|implementer · 6cfb20f64 architect|architect
```
- author == committer у каждого из 11 коммитов.
- Граф: `fedcf2260` — merge, первый родитель main `3b3f4f1f4`, второй — принятая цепочка `c00c8c3dd`. Над ним два коммита orchestrator: `85208090a` (дельта прошлого круга) и `8fc7944b3` (фикс).

Пути по коммитам (`git show --name-only` каждого) против живой ЗОНЫ:
```
$ git show 'frozen/contracts/218/1^{commit}:contracts/218-okno-frozen-v-pr.md' | grep -n '^ЗОНА'
87:ЗОНА architect: contracts/218-okno-frozen-v-pr.md fixtures/workshop_project/okno_frozen_v_pr_218/
88:ЗОНА implementer: scripts/check_contract_frozen.sh scripts/check_charter.sh scripts/lib_incr.sh scripts/lib_pr_window.sh
89:ЗОНА orchestrator: registry/ci-steps.tsv registry/ci-zamery.tsv .github/workflows/ci.yml
92:ЗОНА reviewer: verdicts/review/
8fc7944b3 → registry/ci-steps.tsv
85208090a → .github/workflows/ci.yml registry/ci-steps.tsv registry/ci-zamery.tsv
c00c8c3dd → verdicts/review/contracts-218-impl-v3.md · 20a4a9c88 → .review/2026-12-01-01.md verdicts/review/contracts-218-impl-v3.md
f3348b1e3, 9cf4677d3, e60a0bf35 → scripts/check_charter.sh scripts/check_contract_frozen.sh scripts/lib_incr.sh
962acf551, 32c6de8ea, 1b8b32d1d, 6cfb20f64 → fixtures/workshop_project/okno_frozen_v_pr_218/…
```
- Коммиты этого круга (`8fc7944b3`, `85208090a`) лежат внутри ЗОНЫ orchestrator.
- Остальные коммиты — принятая ранее цепочка, каждый в своей ЗОНЕ. `.review/2026-12-01-01.md` — reslop-файл ревьюера вызова 3, он уже был в принятом носителе c00c8c3dd.

Дифф против прежнего объекта суда:
```
$ git diff --stat 673d0de37 8fc7944b3
 registry/ci-steps.tsv  | 4 ++--
 registry/contracts.tsv | 4 ++--
$ git diff 673d0de37 8fc7944b3 -- registry/contracts.tsv
-016 → 87b5824c…  +016 → e70cd714…   -233 → 084b91a7…  +233 → c548a1b0…
$ git diff --stat 3b3f4f1f4 8fc7944b3 | grep contracts.tsv   → пусто (43 файла, registry/contracts.tsv среди них нет)
```
- Строки REPLACE 016/233 в OBJECT совпадают с main. Это перенос базы, а не дельта 218.
- `.github/workflows/ci.yml` у родителя фикса и у OBJECT — один блоб: `704de02ec9930d1a5a10f97c1e7ba5d73feaaa56` в обоих.
- Вне файлов ЗОНЫ находок нет.

## B. Фикс

Дельта фикса (`git diff 673d0de37 8fc7944b3 -- registry/ci-steps.tsv`):
```
-step	check:ci-family-selftest	92	npm run check:ci-family-selftest
+step	check:ci-family-selftest	92	bash fixtures/_krasnye_083.sh
```
Изменён и комментарий `:145`: «Команда — ЛИТЕРАЛЬНЫЙ вызов guard-файла … scripts/check_provodka.sh в package.json не заглядывает … Б-1 вердикта contracts-218-impl-v4 … lane-замер 133 с — совет С-1, вес не меняем». Ключ и вес прежние. `package.json:82` по-прежнему `"check:ci-family-selftest": "bash fixtures/_krasnye_083.sh"`, команда та же.

Проверки на OBJECT (чистый клон, последовательно):
```
bash scripts/check_provodka.sh . contracts/083-ci-a-parallelnye-dzhoby-generator-shagov.md   rc=0
bash scripts/gen_ci_steps.sh --check                                                       rc=0
npm run -s check:ci-parity                                                                 rc=0  «workflow-команд: 18 · скриптов в приёмке: 86 · объявленных исключений: 28 · matrix-ключей: 47 · анти-плацебо-запусков: 2 · расхождений: 0»
bash scripts/check_ci_weights.sh                                                           rc=0  «ok: веса по замеру: 145 ключей»
npm run -s check:ceilings                                                                  rc=0  «потолки в порядке»
```

Матрица своей мерой: ключи блока `GENERATED CI JOBS`, `sort | uniq -c`.
```
3b3f4f1f4 (main)   keys=138 dups=0
85208090a          keys=139 dups=0
8fc7944b3 (OBJECT) keys=139 dups=0
diff <(step-ключи реестра) <(ключи блока JOBS) @OBJECT → rc 0
grep -n 'check:ci-family-selftest' .github/workflows/ci.yml → одна строка: :278, lane l5
```
- Дубля ключа нет. Множество step-ключей реестра (139) равно множеству ключей матрицы.

Исполнение lane-шагом. Маска `scripts/run_ci_lane.sh:95-96`: `*-family-selftest|check:document|drill:contract-change) env -u GITHUB_EVENT_NAME bash -c "$cmd"`. Ключ попадает в неё по суффиксу.
- CI на OBJECT, l5, job 142886666213:
  ```
  18:43:42 + bash fixtures/_krasnye_083.sh
  18:43:49 ok И0/check_charter: --incr на живом дереве: пустое окно, маркер, кеш=8fc7944b3fe3…
  18:45:05 ok И0б/check_charter: непустое окно: маркер с истинным N=1, кеш перезаписан HEAD
  18:45:44 ok И0/check_zones … · 18:46:25 ok И0б/check_zones … · ok И0/И0б check_ids, check_protected
  18:46:32 083-батарея: ok=142 FAIL=0
  18:46:34 083-Г11-стабы: поймано=8 пропущено=0
  18:46:34 замер: check:ci-family-selftest 172
  ```
  Лог команды показывает литеральный вызов guard-файла, а не `npm run`.
- Станция, `env GITHUB_EVENT_NAME=pull_request bash scripts/run_ci_lane.sh check:ci-family-selftest` @OBJECT:
  ```
  + bash fixtures/_krasnye_083.sh
    ok   И0/check_charter: --incr на живом дереве: пустое окно, маркер, кеш=8fc7944b3fe3…
    FAIL И0б/check_charter: … ждали rc 0 + маркер '(1 коммит' + кеш=HEAD; rc=0: incr: check_charter судит 85208090..8fc7944b (1 коммит)
    FAIL И0/check_zones: предмет отсутствует: --incr не распознан, чек ушёл в полный прогон (timeout 60)
    FAIL И0б/check_zones: … rc=0: incr: check_zones судит 85208090..8fc7944b (1 коммит)
    ok   И0/И0б check_ids, check_protected
  083-батарея: ok=139 FAIL=3
  083-Г11-стабы: поймано=8 пропущено=0
  замер: check:ci-family-selftest 260
  lane: отказ ключа check:ci-family-selftest (rc=1)
  ```
  - Режим во всех клетках И0/И0б — `incr:`. Событие снято, клеток класса 218 (`pr:`/origin) — 0.
  - Три красные клетки по именам совпадают с (ii) и с контролем main (iii) вердикта v4. Это остаток О-1 (раздел E).
  - Станционный контроль на main (раздел C (iii)) даёт те же три имени: `ok=139 FAIL=3`.

## C. Проверка не ослаблена; ДО/ПОСЛЕ

```
$ git diff --stat 3b3f4f1f4 8fc7944b3 -- fixtures/_krasnye_083.sh fixtures/ci_gen_083 scripts/run_ci_lane.sh scripts/check_provodka.sh package.json
(пусто, rc 0)
$ git log --format=%h 3b3f4f1f4..8fc7944b3 -- <те же пути> | wc -l
0
```

(i)–(ii) Барьер проводки 038 в трёх мирах, одна команда — `bash scripts/check_provodka.sh . contracts/083-ci-a-parallelnye-dzhoby-generator-shagov.md`:
```
@3b3f4f1f4 (main, прямой шаг obshchij)    rc=0
@85208090a (родитель фикса, npm-посредник) rc=1  «проводка: guard не подключён: fixtures/_krasnye_083.sh не вызывается в .githooks/ или .github/workflows/»
@8fc7944b3 (OBJECT, литеральная команда)  rc=0
```
- Красное предъявлено. Барьер отказывает на сломанной форме и зеленеет только после фикса.
- Попутное наблюдение: комментарий `:145` у родителя уже содержал литерал `` `bash fixtures/_krasnye_083.sh` ``, и барьер всё равно дал rc 1. Значит, guard подключает step-строка, а не текст комментария.

Остальные места исполнения 083:
```
$ git grep -n '_krasnye_083' 8fc7944b3 -- .github .githooks registry package.json
package.json:82:    "check:ci-family-selftest": "bash fixtures/_krasnye_083.sh",
registry/ci-steps.tsv:145:# КОНТРАКТ 218 … (комментарий)
registry/ci-steps.tsv:146:step	check:ci-family-selftest	92	bash fixtures/_krasnye_083.sh
```
- Вне блока JOBS `ci.yml` main и OBJECT различаются ровно двумя удалёнными строками шага obshchij — те же, что в v4:
  `216,217d215 < - name: Сам-тесты батареи 083 … < run: bash fixtures/_krasnye_083.sh`.
- Шаги джобы obshchij на OBJECT (job 142886665940, `##[group]Run`):
  ```
  actions/checkout@v4 · bash scripts/ci_klass.sh strip … · actions/setup-node@v4 · npm run check:ci-parity · TMP_ROOT=… (antiplacebo) · bash fixtures/_krasnye_087.sh
  ```
  Строк `_krasnye_083` и `083-батарея` в obshchij нет. 083 исполняется один раз — в l5.

(iii) Контроль main 3b3f4f1f4, станция, `env -u GITHUB_EVENT_NAME bash fixtures/_krasnye_083.sh`:
```
3b3f4f1f49ed08e61aa06f7e7593831f809d0af7
  ok   И0/check_charter: --incr на живом дереве: пустое окно, маркер, кеш=3b3f4f1f49ed…
  FAIL И0б/check_charter: … ждали rc 0 + маркер '(6 коммит' + кеш=HEAD; rc=0: incr: check_charter судит 047437aa..3b3f4f1f (6 коммитов)
  FAIL И0/check_zones: предмет отсутствует: нет маркера 'incr: check_zones судит' (rc=0)
  FAIL И0б/check_zones: … rc=0: incr: check_zones судит 047437aa..3b3f4f1f (6 коммитов)
083-батарея: ok=139 FAIL=3
CTRL_RC=1
```
- Три имени станционных FAIL на OBJECT и на main без дельты 218 совпадают: `И0б/check_charter`, `И0/check_zones`, `И0б/check_zones`.
- Форма И0/check_zones различается. На OBJECT ветка таймаута: «timeout 60», прогон 260 с под нагрузкой станции. На main: «нет маркера … (rc=0)» — SIGPIPE-форма О-1.
- Итог: станционный остаток не зависит от дельты. В CI на OBJECT все три клетки зелёные.

## D. CI

```
$ gh pr view 1524 -R a3ka/dev-harness --json headRefName,headRefOid,state
wip/int-218/orchestrator 8fc7944b3fe348ed3a3a47b9b312c4eb8b1228dc OPEN
$ gh pr view 1524 … statusCheckRollup → SKIPPED=1 SUCCESS=16
$ gh run list -R a3ka/dev-harness --branch wip/int-218/orchestrator --limit 5
46715516774 pull_request success headSha=8fc7944b3fe3… (2026-12-01T18:30:20Z)
46689784305 pull_request success headSha=673d0de37…   · 46685867652 cancelled 3fa5a4967… · 46670109494 failure b98cf4081…
$ gh api …/actions/runs/46715516774 → run_attempt=1
jobs: klass, legkij, obshchij, antiplacebo ap1–ap5, ci l1–l7, tyazhelyj-itog — success (16); vorota — skipped
$ bash scripts/ci_klass.sh dokaz 8fc7944b3fe348ed3a3a47b9b312c4eb8b1228dc
dokaz 8fc7944b3fe348ed3a3a47b9b312c4eb8b1228dc
rc=0
```
- 16/16 success с первой попытки. В прошлом круге l5 attempt 1 падал на О-1.

## E. Остатки прошлого круга

- **Б-1 — закрыт**, разделы B и C.
- **О-1 — открыт, без изменений.** Остаток клетки 083, а не дельты; v+1 083 решает владелец.
  - На станции под нагрузкой: `И0б/check_charter`, `И0/check_zones`, `И0б/check_zones` при `incr:` и rc 0 (раздел B). Контроль main — раздел C (iii).
  - В CI на OBJECT не укусил: `ok=142 FAIL=0`.
  - Ловец — живой CI l5. Б-1 больше не мешает v+1 083 пройти done-гейт: проводка 083 rc 0.
- **О-2 — открыт, ожидаем.** `git grep -n 'okno-frozen\|okno_frozen' 8fc7944b3 -- package.json registry/ci-steps.tsv .github` → пусто (rc 1).
  - Самотест 218 в CI по-прежнему не подключён. Это проводка orchestrator до done 218 (ПРОВОДКА-ЭНФОРСМЕНТ 218: «полный done-гейт — после CI-подключения»).
  - Дверь `check_provodka 218` в этом круге не перегонял: дельта путей 218 не касается.
- **С-1 — открыт, совет.** Вес/замер 92 с против lane-замеров:
  - 133 с — v4 attempt 2;
  - 172 с — CI на OBJECT;
  - 260 с — станция под нагрузкой.
  Фикс сознательно не меняет вес (комментарий `:145`). `check_ci_weights` зелён, потому что `ci-zamery.tsv` несёт те же 92. Раскладка l5 недооценивает ключ примерно вдвое.
- **С-2 — открыт, совет.** Возврат шага obshchij механикой не ловится. Дельта 087, parity и генератор не трогает, мутацию v4 (iv) не перегонял — scoped.

Новые находки: нет.
- Наблюдение без класса находки: ПРОВОДКА-ЭНФОРСМЕНТ 083 (`contracts/083…:470`) называет форму «прямым ci-шагом `bash fixtures/_krasnye_083.sh`». Сейчас та же литеральная команда исполняется lane-шагом CI из реестра.
- Это не FAIL:
  - барьер 038 эту форму принимает (rc 0);
  - ловец именно этот guard — других скриптов он не ищет;
  - та же форма у 98 family-ключей реестра (`git show 8fc7944b3:registry/ci-steps.tsv | grep -cP '^step\t\S+-family-selftest\t\d+\tbash fixtures/'` → 98, включая этот);
  - норма 083 не тронута.

## Остатки контракта 218 (192)

- ОСТАТОК: НЗ-1 (подмена origin/CI-event/PATH) — не укусил.
  - Фикс меняет только текст команды внутри существующей маски снятия события.
  - legkij-проверки (`check:charter`, `check:contract-frozen`) лежат вне блока JOBS, ci.yml не менялся (тот же блоб).
  - Клетки Г11-PR станции: `check:charter`/`check:contract-frozen` — событие=pull_request.
- ОСТАТОК: НЗ-2 (асимптотика) — не укусил. Production 218 (`scripts/check_charter.sh`, `check_contract_frozen.sh`, `lib_incr.sh`) против 673d0de37 не менялся (diff --stat, раздел A).
- ОСТАТОК: НЗ-3 (публикация/предполёт/Д4; ловцы 200/210/217/083/992/071) — не укусил. Ловец 083 в CI исполняется (l5, `ok=142 FAIL=0`) и снова подключён по мере 038 (rc 0). Его надёжность на станции ограничена О-1.

## ПРОВОДКА (038) и паразитная сложность (050)

ПРОВОДКА:
- guard 083 (`fixtures/_krasnye_083.sh`) существует и подключён: `check_provodka 083` @OBJECT rc 0. Красное — на родителе фикса, rc 1.
- Барьер — именно этого предмета: `guard_is_wired` ищет basename guard-а 083 в командах реестра, а не любой скрипт дерева.
- Канал 218 не тронут — остаток О-2.

050 — по артефакту дельты этого круга (`registry/ci-steps.tsv:145-146`, комментарий и команда step):
1. Свойство: guard 083 подключён по мере 038 при исполнении lane-ключом (И1 218 — событие снято маской). Это строки приёмки `check_provodka 083 rc 0`, `gen_ci_steps --check rc 0`, CI l5 `ok=142`.
2. Состояние явное: ключ, вес и команда в одной строке. Нового флага, env или файла нет.
3. Число совместно меняемых файлов не выросло. Реестр, ci-zamery, порождённый ci.yml — как у любого ключа. ci.yml фикс не тронул.
4. Интерфейс прежний: ключ, вес, маска. Посредник `npm run` снят — модуль стал мельче на один косвенный уровень, не глубже.
5. Потребители — lane l5, `check:ci-parity`, `check_provodka`. Повтора грамматики нет: форма `bash fixtures/…` уже живёт в реестре у других семей.

Итог: ESSENTIAL. Более простой формы того же свойства нет: прежняя `npm run …` не проходила `check_provodka 083`.

СВЕРКА-СТАНДАРТОВ: `docs/ARCHITECTURE.md` и `docs/CODING-STANDARDS.md` в дереве OBJECT отсутствуют (`git ls-tree --name-only 8fc7944b3 docs/ARCHITECTURE.md docs/CODING-STANDARDS.md` → пусто). AGENTS.md станции их не объявляет, сверять не с чем.

СВЕРКА-АРХИТЕКТУРЫ: контракт 218 — «АРХИТЕКТУРА: не применимо — ремонт станционного guard, продуктовой модели 188 нет» (frozen :6).
- Размещение: строка реестра CI в ЗОНЕ orchestrator.
- Новых зависимостей, писателей и операций нет. `bindings.json` не затронут.
- Долг не расширен, Б-1 погашен. Уровня diff модели нет.

## Двери вердикта (замер; путь не правился)

- `bash scripts/pre_judge.sh verdict --repo <копия> --file <абсолютный путь этого вердикта>` → rc 0, `VERDICT_BRANCH=wip/218/reviewer`.
- `bash scripts/check_verdict_karta.sh . verdicts/review/contracts-218-impl-v5.md` → rc 1 «ОТКАЗ: путь вердикта вне грамматики verdicts/critic/…».
  - Это отказ по пути. Путь задан ЗОНОЙ reviewer (frozen 218 :92) и заданием.
  - Тот же диагноз среды, что в impl-v3/v4.
- Текст карты проверен той же грамматикой: `source scripts/lib_karta_sdachi.sh; karta_stroki "$(cat <вердикт>)"` → 17 строк, 13 «чисто», 4 «н/п», ошибки нет.

## Находки (формат reslop; отдельный файл `.review/` не создан — задание: «Ничего вне вердикта не правь»)

---
status: ready
---

- [x] **Б-1 (закрыт)** — guard 083 подключён литерально: `registry/ci-steps.tsv:146` `bash fixtures/_krasnye_083.sh`. `check_provodka 083`: родитель rc 1 → OBJECT rc 0.
- [ ] **О-1** (architect/owner; остаток клетки 083, v+1 083) — без изменений. Станция: 3 клетки при `incr:` и rc 0. CI на OBJECT: 0.
- [ ] **О-2** (orchestrator; до done 218) — самотест 218 в CI не подключён.
- [ ] **С-1** (orchestrator; совет) — вес 92 с против lane 133/172/260 с.
- [ ] **С-2** (architect 083/087; совет) — возврат шага obshchij механикой не ловится.

## Карта классов
К-01: чисто — check_provodka 083 rc 0, gen_ci_steps --check rc 0, check:ci-parity rc 0, check_ci_weights rc 0, check:ceilings rc 0 на OBJECT в чистом SSH-клоне.
К-02: чисто — вход: задание Reviewer218e (SANKCIJA 5, m3426, поправка про ci-steps.tsv), вердикт v4 6d0e4eabe Б-1, frozen/contracts/218/1 ЗОНА :89.
К-03: чисто — Б-1 закрыт: guard done-контракта 083 подключён по 038 (rc 1 → rc 0); норма 083 не тронута.
К-04: чисто — git diff --stat 673d0de37..OBJECT: ci-steps.tsv (фикс) + contracts.tsv (= main); author==committer у 11 коммитов; ci.yml — тот же блоб.
К-05: чисто — каждый пункт A–E — команда с rc и сырым выводом выше.
К-06: н/п — фикс не вводит путей отказа среды.
К-07: чисто — CI run 46715516774 на OBJECT: 16/16 success, l5 «083-батарея: ok=142 FAIL=0», dokaz rc 0.
К-08: чисто — красное предъявлено: родитель фикса rc 1 по check_provodka 083 на той же команде.
К-09: чисто — входы: main (прямой шаг), родитель (npm-посредник), OBJECT (литерал); lane с событием pull_request; контроль main без события.
К-10: чисто — сравнивались имена FAIL-клеток, режим маркера (incr:/pr:), шаги ##[group]Run джоб CI и строки «+ <команда>», а не итоговые строки.
К-11: чисто — свидетели вне субъекта: логи GitHub Actions (jobs 142886666213, 142886665940) и одноразовый SSH-клон.
К-12: н/п — фикс не вводит оракул формата.
К-13: н/п — секреты не предмет фикса.
К-14: чисто — честная форма зелёна всеми барьерами и CI.
К-15: чисто — числа своей мерой: ключей 138/139/139, дублей 0, step=matrix (diff rc 0), коммитов 11, FAIL 0 в CI и 3 на станции из вывода.
К-16: чисто — класс рисковый; НЗ-1/НЗ-2/НЗ-3 сверены, не укусили.
К-17: н/п — архитектурная модель 188 контрактом 218 не объявлена.
