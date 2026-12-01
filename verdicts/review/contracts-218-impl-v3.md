accept
OBJECT=f3348b1e3e4794376bda40ad3dfe713bd6950c01
СУД: (репо=dev-harness; предмет=218; фаза=impl-v2; роль=reviewer; вызов=3 (SANKCIJA 2026-12-01T00:19:01Z); модель-план=config/agent_models.json roles.reviewer=audit → tiers.audit.model=@opus (anthropic/claude-opus-5-5), fallback @gpt-sol; сессия=Reviewer218c; предыдущий=ESCALATE 5d6b28986)

УЧЁТ: SANKCIJA dev-harness 218 reviewer f3348b1e3e4794376bda40ad3dfe713bd6950c01 2026-12-01T00:19:01Z (учёт station2; консультант m3322). Область — ТОЛЬКО Э-1 и Б-1 (m3289), без расширения. FAIL — консультанту, повторов нет. Бюджет фазы impl-v2 исчерпан, вызов санкционирован.

# Вердикт reviewer по реализации 218 — вызов 3 (SANKCIJA, scoped Э-1/Б-1)

**Итог: accept.**
- Э-1 закрыт по варианту (б) m3289: ветвь `main_parent` снята, носитель судится combined-дельтой ко всем родителям (И3). Честная пара E3-allowed-Y даёт rc 0 (И5).
- Б-1 остаётся закрытым: denied-входы E1/E3 дают rc 1 «без разрешения владельца: registry/owner-overrides.tsv» в обоих CLI. `b1_control.py` — rc 0.
- С-7 закрыт: при rc > 1 у чтения предковости — именованный отказ `PR_WINDOW_HISTORY_UNREADABLE`.
- Non-PR байт-в-байт с 9cf4677d3. Дифф — только `scripts/check_charter.sh`.

Блокирующих находок нет. Остатки и советы — `.review/2026-12-01-01.md` (С-5, С-6, С-8) и список ниже.

## Среда

- pwd: `/home/harness/.local/state/dev-harness-sessions/32bcfd57/zones/dev/.omp/profiles/dev/wt/tf0eadbd49/m` (собственная копия), ветка `wip/218/reviewer`.
- origin в копии не был задан. Выполнено: `git remote add origin ssh://git@github.com/a3ka/dev-harness.git`, затем `git fetch origin wip/218/implementer main wip/218/architect wip/218/reviewer --tags --force` и `git switch -C wip/218/reviewer FETCH_HEAD`.
- HEAD = `f3348b1e3e4794376bda40ad3dfe713bd6950c01` = OBJECT, родитель `f5187d428`.
- `git diff --quiet 'frozen/contracts/218/1^{commit}' HEAD -- contracts/218-okno-frozen-v-pr.md` → `frozen_diff_rc=0`.
- Scratch и TMPDIR — `tmp/rev218c/` внутри копии (`tmp/` в `.gitignore:20`).
- Каждый прогон шёл под `env -u GIT_AUTHOR_NAME -u GIT_AUTHOR_EMAIL -u GIT_COMMITTER_NAME -u GIT_COMMITTER_EMAIL`. Двери — строго по одной, последовательно.
- Батареи orch-loop/orch-peak не запускались. Push не делал.

## (5) Дифф, зоны, авторство

```
$ git log --format='%h %an <%ae> | %cn <%ce> | P=%p' -3 HEAD
f3348b1e3 implementer <implementer@dev-harness.local> | implementer <implementer@dev-harness.local> | P=f5187d428
f5187d428 orchestrator <orchestrator@dev-harness.local> | orchestrator <orchestrator@dev-harness.local> | P=9cf4677d3 962acf551
962acf551 architect <architect@dev-harness.local> | architect <architect@dev-harness.local> | P=32c6de8ea
$ git diff --stat f5187d428 HEAD
 scripts/check_charter.sh | 38 +++++++++++++++++++++-----------------
 1 file changed, 21 insertions(+), 17 deletions(-)
git diff --quiet 9cf4677d3 f5187d428 -- scripts      → rc 0 (merge-база несёт production 9cf4677d3 без изменений)
git diff --quiet 962acf551 f5187d428 -- fixtures     → rc 0 (клетки architect без изменений)
git diff --quiet 962acf551 HEAD -- fixtures/workshop_project/okno_frozen_v_pr_218 → rc 0
```
- `scripts/check_charter.sh` входит в «ЗОНА implementer» frozen/contracts/218/1 (`:88`). Коммит один, автор и коммиттер — implementer.
- Merge f5187d428 сделан оркестратором (orchestrator/orchestrator) — заявленное исключение.
- Проверки implementer не трогал: файлов семьи в его коммите нет.
- Содержание диффа (прочитано целиком):
  1. `pr_owner_carriers` (`:808-845`): снят `main_parent` и ветвь `diff-tree <main_parent> <c>`. Осталась одна дельта — `diff-tree --root -r -c … "$c" -- registry/owner-overrides.tsv` (`:833`), её отказ `PR_WINDOW_CARRIER_UNREADABLE` сохранён (`:834`, `:840`).
  2. Цикл по родителям merge различает rc 0/1/>1 у `merge-base --is-ancestor "$parent" "$PR_MAIN"`; rc > 1 → `pr_refuse HISTORY_UNREADABLE` (`:821-829`).
  3. Комментарии `:794-801` и `:950`.
- Вне функции и комментариев строк нет. Вызовы — только в PR-ветвях: `check_charter.sh:1073`, `check_contract_frozen.sh:124`.

## (1) Э-1 — честная пара и denied-входы своей мерой (`tmp/rev218c/e.sh`)

- Миры строились настоящими `git init`/`commit`/`merge`, с bare origin и `ls-remote`.
- Сравнивались три версии `scripts/`: OBJECT, прежний production `tmp/rev218c/base_9cf` (`git archive 9cf4677d3 scripts`) и `tmp/rev218c/base_e60` (`git archive e60a0bf35`).
- `combined-carrier` — независимый вызов `git diff-tree -r -c --name-only HEAD -- registry/owner-overrides.tsv` в самом мире.
- Команда: `env -u GIT_* (4) TMPDIR=$PWD/tmp/rev218c bash tmp/rev218c/e.sh $PWD` → `script_rc=0`.

```
E1-denied: HEAD=6ebb9c61 parents(HEAD)=1 combined-carrier=[registry/owner-overrides.tsv ]
  OBJECT charter --pr                  rc=1 stdout=0   FAIL уставной документ изменён без разрешения владельца: registry/owner-overrides.tsv в 6ebb9c61
  OBJECT charter event=pull_request --incr rc=1
  OBJECT frozen --pr                   rc=1 stdout=0   FAIL … registry/owner-overrides.tsv в 6ebb9c61
  OBJECT charter non-PR                rc=1            FAIL … registry/owner-overrides.tsv в 6ebb9c61
  prev 9cf4677d3 charter/frozen --pr   rc=1 / rc=1
  old e60a0bf35 charter --pr           rc=0   «уставных документов в окне PR: 1 · изменений в них: 1 · с разрешения: 1»
E1-allowed: OBJECT charter --pr rc=0; event+--incr rc=0; frozen --pr rc=0; non-PR rc=0; prev 9cf rc=0/0; old e60 rc=0
E3-denied (Y без строки, merge без строки): HEAD=82cf949a parents(HEAD)=2 combined-carrier=[]
  OBJECT charter --pr                  rc=1 stdout=0   FAIL … registry/owner-overrides.tsv в c9d4b81a   (Y)
  OBJECT charter event=pull_request --incr rc=1
  OBJECT frozen --pr                   rc=1 stdout=0   FAIL … в c9d4b81a
  OBJECT charter non-PR                rc=1            FAIL … в c9d4b81a
  prev 9cf4677d3 charter --pr          rc=1   FAIL … в c9d4b81a + FAIL … в 82cf949a (merge)
  old e60a0bf35 charter --pr           rc=0
E3-allowed (Y и merge со строкой): OBJECT --pr rc=0; event+--incr rc=0; frozen --pr rc=0; non-PR rc=0; prev 9cf rc=0/0
E3-allowed-Y (Y со строкой, merge «Merge branch 'main' into pr» без строки): HEAD=d9859943 parents(HEAD)=2 combined-carrier=[]
  OBJECT charter --pr                  rc=0 stdout=0   «уставных документов в окне PR: 1 · изменений в них: 1 · с разрешения: 1»
  OBJECT charter event=pull_request --incr rc=0
  OBJECT frozen --pr                   rc=0 stdout=0
  OBJECT charter non-PR                rc=0
  prev 9cf4677d3 charter --pr          rc=1   FAIL … registry/owner-overrides.tsv в d9859943   ← ложный красный Э-1
  prev 9cf4677d3 frozen --pr           rc=1   FAIL … в d9859943
E3-evil (merge сам меняет носитель без строки): HEAD=12ab4175 parents(HEAD)=2 combined-carrier=[registry/owner-overrides.tsv ]
  OBJECT charter --pr                  rc=1   FAIL … registry/owner-overrides.tsv в 12ab4175
  OBJECT charter event=pull_request --incr rc=1;  OBJECT frozen --pr rc=1 (FAIL … в 12ab4175);  non-PR rc=1
E5 (AGENTS.md со строкой + update-branch): OBJECT --pr rc=0; event+--incr rc=0; frozen --pr rc=0; non-PR rc=1 (прежнее first-parent поведение non-PR 228, байт-в-байт с базой — раздел 4)
```
- **Э-1 закрыт.** Пара E3-allowed-Y на OBJECT даёт rc 0 в обоих CLI и обоих PR-режимах. На прежнем 9cf4677d3 тот же вход давал rc 1.
- **Denied не ослаблены.** E1-denied и E3-denied дают rc 1 с полной FAIL-строкой носителя и SHA собственного неразрешённого коммита.
- **Собственный evil merge судится.** Combined-дельта носителя не пуста → rc 1 на SHA самого merge. Поэтому снятие `main_parent` не открыло обход «правка носителя внутри update-branch».

Своя мутация production (`tmp/rev218c/pm.sh` на тех же мирах). `off` — вызов `pr_owner_carriers` снят в обоих CLI; `mp` — OBJECT с `check_charter.sh` из 9cf4677d3, то есть с возвращённым `main_parent`:
```
e1d  obj rc=1/1 (FAIL носителя)   off rc=0/0   mp rc=1/1
e3d  obj rc=1/1                   off rc=0/0   mp rc=1/1 (две FAIL: Y и merge)
e3ay obj rc=0/0                   off rc=0/0   mp rc=1/1 (FAIL … в merge)
(charter/frozen, --pr; pm_rc=0)
```

## Клетки семьи — красное предъявлено своей мерой

Клетки @OBJECT прогонялись против трёх production, по одной двери: `python3 fixtures/workshop_project/okno_frozen_v_pr_218/probe.py --repo <R>`.
- `R=.` — сам OBJECT, через W;
- `R=tmp/rev218c/r_9cf4677d3` — клон @OBJECT, в рабочем дереве `scripts/` из 9cf4677d3;
- `R=tmp/rev218c/r_e60a0bf35` — то же со `scripts/` из e60a0bf35.

```
W --repo .            rc=0 t=3m45s  CELLS=254 MUTATIONS=43 BINDINGS=88 · KLETKI=254 ZELENYE=254 KRASNYE=0
probe --repo r_9cf    rc=1 t=2m14s  KLETKI=254 ZELENYE=246 KRASNYE=8
   RED: {frozen,charter}-history-registry-merge-denied-{event,explicit[,cache,explicit-cache]} (6, причина RC, rc=1)
        frozen-carrier-ancestor-error, charter-carrier-ancestor-error (rc=0; ANCESTOR_NAMED_REFUSAL,DIAGNOSIS,RC)
probe --repo r_e60    rc=1 t=2m05s  KLETKI=254 ZELENYE=228 KRASNYE=26
   RED: 24 × {frozen,charter}-history-registry-{e1,e3,rename,transient}-denied-* (rc=0; DIAGNOSIS,RC,REGISTRY_CARRIER_<sha>)
        2 × *-carrier-ancestor-error (rc=0; ANCESTOR_FAULT_NOT_EXERCISED,…)
```
Своя мера (B2d) — `grep` по сохранённым логам, а не повтор итоговой строки:
- `grep -c ' GREEN ' w-repo.out` → 254;
- `history-registry-.* GREEN` → 72;
- `history-registry-[a-z0-9]*-denied-.* GREEN` → 30;
- `merge-denied-.* GREEN` → 6;
- `carrier-ancestor-error GREEN` → 2;
- в `p-e60.out`: `' RED '` → 26, из них `-denied-` → 24, `merge-denied` → 0.

**Точность утверждения задания «30 прежних denied-клеток на e60a0bf35 остались красными».**
- Остались красными 24 из 30.
- Шесть `merge-denied` перевёрнуты architect (962acf551, SDACHA «Перевёрнутые и новые клетки») в ожидание rc 0. Ровно этого требует Э-1 (б) по И3/И5, поэтому на e60 они зелёные.
- Ожидания 24 denied не ослаблены: та же причина, rc 1 и SHA носителя.
- Против 9cf4677d3 красны ровно 6 перевёрнутых и 2 новые С-7 клетки. Это различающее красное для обеих правок OBJECT.

## (2) Б-1 — b1_control и стабы

```
$ python3 fixtures/workshop_project/okno_frozen_v_pr_218/b1_control.py        (t=10s)
B1 BEFORE_OBJECT=32c6de8eac5689a710f6ed2a29c3901d0c54a10d
B1 phase=before honest_rc=0 mutant_rc=1 KLETKI=4 KRASNYE=4
B1 phase=after honest_rc=0 mutant_rc=1 KLETKI=4 KRASNYE=4
B1_CONTROL {"after_mutant_rc": 1, "before_mutant_rc": 1, "before_object": "32c6de8eac5689a710f6ed2a29c3901d0c54a10d"}
b1_rc=0
$ bash …/red_okno_frozen_v_pr_218.sh --stabs            rc=0 t=1m38s
z36 -> charter-history-registry-{e1-denied-event,e3-denied-explicit-cache,rename-denied-explicit,transient-denied-cache,e1-denied-explicit}: POIMAN ×5
z37 -> frozen-history-registry-{e1-denied-explicit,e3-denied-event,rename-denied-event,transient-denied-explicit,e3-denied-explicit}: POIMAN ×5
z38-registry-main-parent-merge-only -> charter-…-merge-denied-explicit-cache, frozen-…-merge-denied-explicit: POIMAN ×2
z39-registry-ancestor-error-clean -> charter-carrier-ancestor-error, frozen-carrier-ancestor-error: POIMAN ×2
STABY=43 SVJAZI=88 POIMANY=88 ZHIVYH=0
```
- b1_control мутирует reference (`model/pr_window.sh`), а не production — так и заявлено в SDACHA.
- Для production то же свойство показал мой мутант `off` выше: denied rc 1 → rc 0 в обоих CLI.
- Своя мера:
  - `git ls-tree --name-only HEAD …/stabs/ | wc -l` → 43;
  - `grep -vc '^#' stabs.tsv` → 89 (заголовок + 88);
  - `cut -f1 stabs.tsv | sort -u | wc -l` → 44 (заголовок + 43);
  - `grep -c ' -> '` и `grep -c 'POIMAN$'` по `w-stabs.out` → 88 и 88.
- `source.json`: `census={'cells': 254, 'mutations': 43, 'bindings': 88}`, **`owner_baseline=51c1c391861e40c05653ea29f2043ef62fdffe0b` сохранён**, `baseline=a32c577f2…`, `b1_before=32c6de8ea…`.

## (3) С-7 — именованный отказ чтения предковости (`tmp/rev218c/c7.sh`)

- git-обёртка отказывает (`exit 128` или `exit 2`) только у `merge-base --is-ancestor … <sha origin/main>`, и каждый отказ пишется в лог инъекции.
- `mut` — копия OBJECT с моей заменой блока `:822-828` на прежнее `if g merge-base --is-ancestor "$parent" "$PR_MAIN"; then break; fi` (форма z39).

```
e3ay obj  check_charter          fault=none rc=0 injected=0
e3ay obj  check_charter          fault=128  rc=1 stdout=0 injected=1 :: PR_WINDOW_HISTORY_UNREADABLE
e3ay obj  check_charter          fault=2    rc=1 stdout=0 injected=1 :: PR_WINDOW_HISTORY_UNREADABLE
e3ay obj  check_contract_frozen  fault=none rc=0 / 128 rc=1 PR_WINDOW_HISTORY_UNREADABLE / 2 rc=1 PR_WINDOW_HISTORY_UNREADABLE
e3ay mut  check_charter          fault=128  rc=0 stdout=0 injected=2 ::            ← поглощение
e3ay mut  check_contract_frozen  fault=128  rc=0 injected=2;  fault=2 rc=0 injected=2
e3d  obj  оба CLI                fault=128|2 rc=1 :: FAIL … в 5382c80a | PR_WINDOW_HISTORY_UNREADABLE
e3d  mut  оба CLI                fault=128|2 rc=1 :: только FAIL … в 5382c80a (отказ не назван)
script_rc=0
```
- Отказ — именованный, строкой `PR_WINDOW_HISTORY_UNREADABLE`. Это не молчаливый combined и не другой текст.
- Мутант z39-формы поглощает ошибку: rc 0 без имени. Стаб z39 ловит его (раздел 2).
- `PR_WINDOW_CARRIER_UNREADABLE` сохранён. Отказ только у `diff-tree … -- registry/owner-overrides.tsv` (обёртка `tmp/rev218c/fault/git`):
  ```
  e1a/e3ay/e3d × {check_charter, check_contract_frozen}: fault rc=1 :: PR_WINDOW_CARRIER_UNREADABLE | clean rc=0/0/1
  ```

## (4) Non-PR — байт-в-байт против 9cf4677d3 (`tmp/rev218c/nonpr.sh`, `cmp`)

```
HEAD=f3348b1e3e4794376bda40ad3dfe713bd6950c01 tracked-dirty=0
charter        rc obj=0 base=0 · stdout 0/0 B · stderr 110531/110531 B · out=cmp0 err=cmp0 rc=cmp0   («уставных документов: 210 · изменений в них: 458 · с разрешения: 458»)
charter-incr   rc obj=0 base=0 · stdout 0/0 B · stderr 46132/46132 B   · out=cmp0 err=cmp0 rc=cmp0   cache obj=base=f3348b1e3…  («incr: check_charter судит f5187d42..f3348b1e (1 коммит)»)
frozen         rc obj=1 base=1 · stdout 0/0 B · stderr 37992/37992 B   · out=cmp0 err=cmp0 rc=cmp0   (8 FAIL: поздние теги соседей 226/234/235/236 — прежняя боль 218, не дельта)
after: HEAD=f3348b1e3… tracked-dirty=0   nonpr_rc=0   t=4m44s
```
Для каждой из трёх команд `cmp` stdout, stderr и rc вернул 0. Non-PR не изменился.

## Остатки контракта (192)

- ОСТАТОК: К-16 (подмена origin/CI-event/PATH, НЗ-1) — не укусил. Дельта не вводит чтения среды. Мои инъекции PATH — инструмент суда, а не вход production.
- ОСТАТОК: К-08 (асимптотика, НЗ-2) — не укусил. Число git-вызовов на коммит окна не выросло: снят второй `diff-tree`, остались ≤N `--is-ancestor` по родителям merge и один `diff-tree -c`. Всё — в пределах `PR_COMMITS`.
- ОСТАТОК: К-03 (публикация/предполёт/Д4, НЗ-3) — укусил смежно, без изменений с вызова 2: С-5 (E4) и различие PR combined и non-PR first-parent (E5 non-PR rc 1). Ловец — first-parent main и 071.

## ПРОВОДКА (038) и паразитная сложность (050)

ПРОВОДКА: guard прежний (`red_okno_frozen_v_pr_218.sh`), барьер этого предмета; CI-строка у orchestrator, в OBJECT не тронута.

050 — по изменённой функции `pr_owner_carriers` (дифф −17/+21):
1. Свойство: И3 (combined ко всем родителям) и И5 (честная пара rc 0) × 228 И5 (носитель без MD-фильтра); С-7/И2 — именованный отказ чтения истории.
2. Состояние: локальная `ancestor_rc`, явная. Отказ виден строкой `PR_WINDOW_HISTORY_UNREADABLE`; `main_parent` удалён.
3. При следующей правке того же свойства вместе меняются `check_charter.sh` и эталон `model/pr_window.sh` — как и раньше, число не выросло.
4. Интерфейс не изменился; работы стало меньше — одна форма дельты вместо двух.
5. Потребители — оба CLI и клетки `history-registry`/`carrier-ancestor-error`.

ESSENTIAL. Чтение предковости больше не выбирает дельту и нужно только ради отказа. Более простая форма без него не проходит клетки `*-carrier-ancestor-error` (m3289 Б), поэтому ACCIDENTAL-блока нет; вопрос записан советом С-8.

## СВЕРКА-СТАНДАРТОВ

СВЕРКА-СТАНДАРТОВ: `docs/ARCHITECTURE.md` и `docs/CODING-STANDARDS.md` в станции отсутствуют (glob: Path not found), AGENTS.md станции их не объявляет — сверять не с чем.

## СВЕРКА-АРХИТЕКТУРЫ

СВЕРКА-АРХИТЕКТУРЫ: контракт «АРХИТЕКТУРА: не применимо — ремонт станционного guard, продуктовой модели 188 нет».
- Размещение прежнее: функция в `check_charter.sh`, импорт в `check_contract_frozen.sh` через CHARTER_LIB.
- Новых зависимостей и писателей нет: только приватный `tmp/pr-owner.*`.
- `bindings.json` не затронут, долг не расширен, уровня diff модели нет.

## Советы (не блок)

- **С-1** (остаток вызова 1) — без изменений. Combined не видит update-branch, который оставил свою версию поверх отзыва в main. По И3 этот класс теперь распространяется и на носитель. Ловец — first-parent main, 071.
- **С-2** (остаток вызова 1) — без изменений.
- **С-3** (совет вызова 1, `lib_incr.sh`) — не тронут, в силе.
- **С-5** (architect/owner, остаток) — без изменений: E4, собственный merge своих веток откатывает носитель main. Это класс С-1.
- **С-6** (architect, остаток теста, testFinding=residual) — клетки на `PR_WINDOW_CARRIER_UNREADABLE` по-прежнему нет: grep по семье пуст. Production отказывает честно, замер в разделе 3.
- **С-7** — **закрыт** (раздел 3).
- **С-8** (новый, implementer/architect, 050-совет) — предковость читается только ради отказа. При rc 0 `break` не удостоверяет остальных родителей. Нужен ли этот удостоверитель после снятия `main_parent` — вопрос architect/owner.

## Дверь карты (после коммита 35eaebf04)

- `bash scripts/check_verdict_karta.sh . verdicts/review/contracts-218-impl-v3.md` → rc 1: «ОТКАЗ: путь вердикта вне грамматики verdicts/critic/…».
- Это отказ по пути, а не по тексту. Дверь (контракт 193, И7) принимает только `verdicts/critic/…`, а путь reviewer-вердикта `verdicts/review/` задан ЗОНОЙ reviewer (frozen 218 `:92`) и заданием. Поправить его текстом нельзя.
- Текст карты проверен той же грамматикой (`scripts/lib_karta_sdachi.sh`) по закоммиченному HEAD-блобу:
  - `karta_stroki` → rc 0, 17 строк (13 «чисто», 4 «н/п»);
  - `karta_proverit "$t" "$PWD" verdicts/review/contracts-218-impl-v3.md` → rc 0, 17 строк.
- Диагноз среды для оркестратора: дверь карты не поддерживает путь `verdicts/review/`.

## Карта классов
К-01: чисто — вход: SDACHA семьи (962acf551); W --repo rc 0 254/254, W --stabs rc 0 88/88, b1_control.py rc 0 — собственные последовательные прогоны.
К-02: чисто — вход: SANKCIJA 2026-12-01T00:19:01Z, m3289 вариант Б, frozen/contracts/218/1 И3/И5, предыдущий вердикт 5d6b28986 (Э-1, С-7).
К-03: чисто — non-PR check_charter, --incr, check_contract_frozen: cmp stdout/stderr/rc против 9cf4677d3 = 0; frozen-текст 218 rc 0.
К-04: чисто — git diff f5187d428..OBJECT: только scripts/check_charter.sh, ЗОНА implementer; author==committer.
К-05: чисто — каждый пункт области — команда с rc: e.sh, c7.sh, pm.sh, nonpr.sh, probe, W, b1_control.
К-06: н/п — вне области Э-1/Б-1; отказ среды rc 2 в дельте не менялся.
К-07: чисто — честный мир после реализации зелёный той же командой: W --repo . rc 0; E3-allowed-Y rc 0 на настоящем git.
К-08: чисто — против 9cf4677d3 красны ровно 6 перевёрнутых и 2 С-7 клетки; z38/z39 пойманы; свои мутанты off/mp/z39 красны.
К-09: чисто — вход: E1/E3 denied, allowed, allowed-Y, evil merge, E5; оба CLI; --pr и event+--incr; отказ 128 и 2.
К-10: чисто — сверяются rc, пустой stdout, полная FAIL-строка с SHA, самостоятельная строка отказа и маркер инъекции.
К-11: чисто — свидетель вне субъекта: combined-дельта считается git diff-tree в мире, ожидания клеток заданы до вызова CLI.
К-12: н/п — дельта не вводит оракул формата.
К-13: н/п — секреты не предмет 218.
К-14: чисто — честные эквиваленты зелёны: E1-allowed, E3-allowed, E3-allowed-Y rc 0; без инъекции rc 0.
К-15: чисто — числа из вывода и grep по логам: 254, 72, 30, 26/24, 8, 43/88/88.
К-16: чисто — класс риска рисковый; остатки НЗ-1/НЗ-2/НЗ-3 сверены, К-03 укусил смежно (С-5).
К-17: н/п — архитектурная модель 188 не объявлена контрактом 218.
