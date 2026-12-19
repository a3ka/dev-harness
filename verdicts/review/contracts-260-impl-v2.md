accept
OBJECT=c18e3e3fd231d6477c840501232992b183bcaf94
СУД: repo=dev-harness; предмет=260; фаза=реализация v2; роль=reviewer; вызов=1; сессия=Reviewer260v2; модель-план=anthropic/claude-opus-5-5; модель-факт=anthropic/claude-opus-5-5; SHA=c18e3e3fd231d6477c840501232992b183bcaf94; предыдущий=нет

Независимость: production писал implementer (143c355b7, ebaef575a, 0795cc3f2, b4321aa31, 8d6363a18), клетки и стабы — architect (e15516ac2), CI-проводку — orchestrator (874cb2ceb). Судья — отдельная сессия Reviewer260v2, автором ни одного коммита цепочки не является. Адверсарий: Adversary260v2 FAIL на 874cb2ceb (3e3e61156), затем Adversary260v2b accept на 8d6363a18 (c18e3e3fd).
Находки: блокирующих нет. Файл `.review/` не завожу: задание требует единственный коммит с этим вердиктом. Остатки О-1…О-3 и советы С-1…С-5 перечислены ниже.

# 260 v2 — дверь архитектуры L2: внешний OBJECT. Суд реализации, reviewer, вызов 1

## Итог

Дельта 8a9825b63..OBJECT лежит целиком в зонах frozen 260/2. Контракт не тронут. Замороженные клетки и стабы не ослаблены: в каталог только добавлено 10 клеток и 5 стабов (43/15 → 53/20).

Дефект вызова 1 адверсария закрыт в production. Повреждённая или бессодержательная схема установки даёт rc 2 `DOOR_INFRA_ERROR` без traceback и без слияния. Схема грузится до чтения акта. Это видно на моём собственном мире, где акта нет вовсе: битая схема → rc 2, а честная → `L2_OWNER_APPROVAL_REQUIRED` rc 1.

На коде до 8d6363a18 клетки `l2-schema-*` красные: дверь сливает. На OBJECT они зелёные.

Батарея B (`--repo .`, `--model`, `--stabs`, `--catalog`, `--sintaksis`, `--production-residuals`), context.py, все rc-команды «Правила», соседи 186/252 и `check_sdacha --run` дали rc 0.

Приёмочную строку «независимо предъявляют adversary/reviewer на … живой трассе» адверсарий оставил НЕ ПРОВЕРЕНО. Я её предъявил: настоящий `zamok_predmeta.sh --sudit` с внешним triple против живого PR CompliorOS-architecture#63. Результат: START с внешним OBJECT и repository/pr; чужой head отказывает до START; committed architecture-вердикт даёт RELEASE `verdikt_zakommiten`.

CI на head PR #1815 = OBJECT: все 7 check-runs completed, `success|skipped`. Пропуск тяжёлого подтверждён `ci_klass.sh dokaz` rc 0: код-хеш совпадает с e651ae4a5, а на нём lane l1 исполнил шаг 260 с 53/20 и FAILURES 0. Формальный `check_ci_gate.sh` по OBJECT даёт rc 1 структурно: коммит ещё не на origin/main (см. п.4).

## Среда

- Копия (pwd): `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/tf02895546/m`. Ветка `wip/260/reviewer`, до коммита вердикта она уже стояла ровно на OBJECT (`git rev-parse wip/260/reviewer` = c18e3e3fd…).
- Прогоны шли в одноразовом клоне `git clone --no-hardlinks --no-local` (свой `.git`) в `<pwd>/.scratch260/obj`, detached на OBJECT. `TMPDIR` и песочница замка лежали внутри `<pwd>/.scratch260`. Задано `PYTHONDONTWRITEBYTECODE=1`, `VALIDATE_STD_SHELLCHECK=…/shellcheck/0.11.0/shellcheck`. Перед коммитом вердикта scratch удалён.
- Нагрузка. Первый запуск одиночных клеток встретил страж батареи (`verify.py:capacity`): `NOT_IMPLEMENTED: BLOCK_ENV: disk >= 85%` rc 2 (used/total = 0.855). Подождал замерами по 120 с той же мерой стража: `ZAMER 1 09:16:22 load1=8.73 disk_used/total=0.7798 READY`. После этого всё шло последовательно, соло, load1 8.06–9.79.
- После каждой мутации клон восстановлен: `git status --porcelain` пуст (`RESTORED status=[]`, `END status=[]`).

## Таблица проверок 1–6

| № | Проверка | Команда / мера | rc | Сырой вывод (ключевое) |
|---|---|---|---|---|
| 1 | Цепочка | `git log --format='%h %an\|%cn %s' 8a9825b63..OBJECT`; `git log --merges 8a9825b63..OBJECT \| wc -l` | 0 | 9 коммитов: 143c355b7, ebaef575a, 0795cc3f2, b4321aa31 implementer; 874cb2ceb orchestrator; 3e3e61156 adversary; e15516ac2 architect; 8d6363a18 implementer; c18e3e3fd adversary. Merge-коммитов 0. 8a9825b63 — предок OBJECT; `frozen/contracts/260/2^{commit}` = d1c88553f, предок 8a9825b63 |
| 1 | Область ↔ автор | `git log --name-only --format='== %h %an' 8a9825b63..OBJECT` | 0 | implementer: `scripts/{architecture_l2.py,architecture_object.py,merge_architecture_pr.sh,pre_judge.sh,zamok_predmeta.sh}`, `config/architecture_l2.schema.json` (перенос `{scripts => config}` в 0795cc3f2, 100 %). architect: 9 файлов `fixtures/workshop_project/architecture_door_260/`. orchestrator: `.github/workflows/ci.yml`, `registry/ci-steps.tsv`, `registry/ci-zamery.tsv`. adversary: два файла `verdicts/adversary/`. Каждый путь ⊆ строки `ЗОНА` своего автора; чужих путей нет |
| 1 | Только шаг 260 в CI | свой скрипт: ключи сгенерированного блока ci.yml до/после + сравнение текста вне блока | 0 | `OLD keys 169`, `NEW keys 170`, `ADDED ['check:architecture-door-260-family-selftest']`, `REMOVED []`, `OUTSIDE_BLOCK_IDENTICAL True`. Перетасовка lane — генерация 083, `gen_ci_steps --check` rc 0. registry: ровно +1 строка в ci-steps (шаг 260: gen_ci_steps --check, B --repo ., --model, --stabs, --catalog, --sintaksis, context.py) и +1 в ci-zamery |
| 1 | Старая схема удалена | `git ls-tree OBJECT scripts/architecture_l2.schema.json \| wc -l`; `cmp config/architecture_l2.schema.json fixtures/…/approval.schema.json` | 0 / 0 | `0`; `CMP_RC=0`. Дубля схемы нет |
| 2 | Контракт не тронут | `git diff --stat 8a9825b63 OBJECT` | 0 | `contracts/` в диффе отсутствует |
| 2 | Клетки и стабы не ослаблены | `git diff 8a9825b63 OBJECT -- fixtures/…/{probe,build,l2_model,verify}.py` | 0 | `CELLS`: +10 строк, удалений 0. `LINKS`: +5, удалений 0. Предикат клетки изменён только ветвью `expected == 2`; на 8a9825b63 клеток с rc 2 не было (`grep "(2, '"` → 0). Стаб-предикат: добавлен дизъюнкт только для `schema-error-is-record`. `OWNER_SNAPSHOT` пишется иначе только для новой клетки. SDACHA: таблица «Двери» без изменений, абзац 2 сменил имена evidence-файлов, добавлен раздел «Исправительный замер» |
| 2 | Красное на коде до 8d6363a18 | в клоне `git checkout 8d6363a18^ -- scripts/architecture_l2.py`, `B --repo . --case <c>` | см. §Сырой вывод | `l2-schema-empty`, `l2-schema-object-only`, `l2-schema-invalid-keyword` — `RED rc=0 … СЛИТО`, B rc 1. `l2-base-outside-protected` на том же коде OK: проверка ancestry к protected была в production и до 8d6363a18, клетка закрывает тестовый остаток вызова 1. Поэтому её краснота показана на сломанном production `(sha, protected)` → `(sha,)`: `RED rc=0 … СЛИТО`, B rc 1. Честный сосед `l2-owner` в обоих случаях OK |
| 3 | Сырой вывод на OBJECT | см. §Сырой вывод | все 0 | B `--repo .` FAILURES 0, `--model` FAILURES 0, `--stabs` 20× True + FAILURES 0, `--catalog` CELLS 53 STABS 20, `--sintaksis` SYNTAX 0, `--production-residuals` FAILURES 0, context.py `AST_CELLS 53 AST_STABS 20`, 186 rc 0, 252 `CELLS 70 STABS 0 FAILURES 0`, sdacha `лист зелёный` |
| 3 | Живое: схема установки | `.scratch260/live_schema.sh`: прямой вызов `scripts/architecture_l2.py` на пустом Git-мире с `refs/remotes/origin/main` (акта нет), подмена только `config/architecture_l2.schema.json` | 2 ×6 | `{}`, `{"type":123}`, `[]`, пустой файл, `null`, `{"type":"object"}` → `rc=2 stdout='' traceback=no stderr=DOOR_INFRA_ERROR: …`. Честная схема в том же мире → `rc=1 stdout=L2_OWNER_APPROVAL_REQUIRED`. `REFS unchanged`. Слияния нет: до `gh` дверь не доходит |
| 3 | Своя мера счёта | import `probe`/`build` из OBJECT; подсчёт строк вывода | 0 | `IMPORT CELLS 46 LINKS 20`; `all_cells = {**CELLS, **judge_probe.CELLS}` (probe.py:221) — 46 + 7 внешних = 53. Строк `CELL … OK rc=` в выводе `B --repo .` — 53. Строк `NAMED_RED True HONEST_NEIGHBOR True` в `--stabs` — 20. Клеток `l2-schema-*` — 8, все с ожиданием rc 2 |
| 3 | Живая трасса замка | `.scratch260/trace.sh` (см. §Живая трасса) | 1 / 0 / 0 | чужой head → `OBJECT_RASHODITSJA` до START (учёт 0 строк). Честный triple → `PUSCHEM`, START `object=ea26163…`, `repository`, `pr:63`. Внешнего SHA в харнессе нет. Committed вердикт → `OSVOBOZHDEN … prichina=verdikt_zakommiten` |
| 4 | CI на head | `gh pr view 1815`; `gh api --paginate …/commits/OBJECT/check-runs`; `…/actions/runs?head_sha=OBJECT` | 0 | `headRefOid c18e3e3fd…`, `mergeStateStatus CLEAN`. Run 50462364451 `pull_request completed success`. 7 check-runs: klass/legkij success; vorota/antiplacebo/ci/obshchij/tyazhelyj-itog skipped |
| 4 | Пропуск тяжёлого законен | `ci_klass.sh hash` OBJECT и e651ae4a5; `ci_klass.sh dokaz OBJECT`; блобы деревьев через API | 0 | `hash OBJECT : b77aadfc…ed9` = `hash e651ae4: b77aadfc…ed9`; `dokaz e651ae4a59fc…` rc 0. Дерево e651ae4a5 → OBJECT отличается только двумя `verdicts/adversary/*.md`. Run 50449887579 (head e651ae4a5): все 7 lane ci и 5 antiplacebo success. Лог job l1 155665463226: `замер: check:architecture-door-260-family-selftest 103`, `FAILURES 0` ×2, 20× `STAB … NAMED_RED True HONEST_NEIGHBOR True`, `CELLS 53 STABS 20`, `SYNTAX 0`, `AST_CELLS 53 AST_STABS 20` |
| 4 | check_ci_gate | `bash scripts/check_ci_gate.sh . OBJECT` (клон, origin → github a3ka/dev-harness, fetch main) | **1** | `ОТКАЗ: коммит c18e3e3fd231 не на origin/main — CI по нему не запускался; запушь и дождись прогона`. Это шаг 2 режима 4б/087: гейт судит только закоммиченное в main. Шаги 4–5 (полный список, все completed, success/skipped по `dokaz`) я проверил вручную выше. Повтор гейта на merge-коммите main — обязанность оркестратора до done |
| 5 | Остатки вызова 2 | §Находки О-1…О-3 | — | К-08 и К-06 — остаток в очередь architect, не нарушение обязательства frozen. Порядок загрузки схемы в production доказан моим живым миром (п.3) |
| 6 | Мёртвое и временное | `git diff --name-only 8a9825b63 OBJECT` | 0 | 20 путей: production, схема, батарея, evidence-файлы, которые SDACHA объявляет «исправительным замером» и `--production-residuals`, вердикты. Scratch, отладочных файлов и `*.orig` нет |

## Сырой вывод (B = `bash fixtures/workshop_project/architecture_door_260/red_architecture_260.sh`, cwd = одноразовый клон OBJECT)

### Красное до implementer-правки 8d6363a18

```text
REVERTED scripts/architecture_l2.py to e15516ac2 blob 9460138f4cc1b6e4bfc2bb679583329c881211d8
$ B --repo . --case l2-schema-empty   # pre-fix production
CELL l2-schema-empty RED rc=0 {"stdout": "СЛИТО: a3ka/CompliorOS-architecture PR 42 head f6fe022ee018be9d3ab461b8291de9b81eb55d2c\n", "stderr": ""}
FAILURES 1
RC 1
$ B --repo . --case l2-schema-object-only   # pre-fix production
CELL l2-schema-object-only RED rc=0 {"stdout": "СЛИТО: a3ka/CompliorOS-architecture PR 42 head 2b9a4bdfc7af5c181df43bd7cf1df5f4fc150503\n", "stderr": ""}
FAILURES 1
RC 1
$ B --repo . --case l2-schema-invalid-keyword   # pre-fix production
CELL l2-schema-invalid-keyword RED rc=0 {"stdout": "СЛИТО: a3ka/CompliorOS-architecture PR 42 head 2b9a4bdfc7af5c181df43bd7cf1df5f4fc150503\n", "stderr": ""}
FAILURES 1
RC 1
$ B --repo . --case l2-base-outside-protected   # pre-fix production (ancestry к protected уже был)
CELL l2-base-outside-protected OK rc=1 {"stdout": "L2_OWNER_APPROVAL_BINDING_MISMATCH\n", "stderr": ""}
RC 0
$ B --repo . --case l2-owner   # pre-fix production, честный сосед
CELL l2-owner OK rc=0 {"stdout": "СЛИТО: …"}
RC 0
RESTORED status=[] blob 6c6266c920c6dc96cf1de18f2945077d52e8b27c
MUTATED ancestry: 1 line(s)        # for ref in (sha, protected): → for ref in (sha,):
$ B --repo . --case l2-base-outside-protected   # mutation (sha,)
CELL l2-base-outside-protected RED rc=0 {"stdout": "СЛИТО: a3ka/CompliorOS-architecture PR 42 head 8f4d0130ca7a0e029d8e7f2f951605548ab78e6e\n", "stderr": ""}
FAILURES 1
RC 1
$ B --repo . --case l2-owner   # mutation (sha,), честный сосед
CELL l2-owner OK rc=0
RC 0
RESTORED status=[]
$ B --repo . --case l2-schema-empty   # OBJECT production
CELL l2-schema-empty OK rc=2 {"stdout": "", "stderr": "DOOR_INFRA_ERROR: схема акта непригодна: нет конверта акта: ожидается объект с type=object\n"}
RC 0
$ B --repo . --case l2-base-outside-protected   # OBJECT production
CELL l2-base-outside-protected OK rc=1 {"stdout": "L2_OWNER_APPROVAL_BINDING_MISMATCH\n", "stderr": ""}
RC 0
```

### Приёмка на OBJECT

```text
HEAD c18e3e3fd231d6477c840501232992b183bcaf94 status=[] load1=9.26
$ B --repo .
CELL l2-owner OK rc=0 {"stdout": "СЛИТО: a3ka/CompliorOS-architecture PR 42 head 5d2fe8c62606d242579cac254ea144cf5e25451c\n", "stderr": ""}
CELL l2-base-outside-protected OK rc=1 {"stdout": "L2_OWNER_APPROVAL_BINDING_MISMATCH\n", "stderr": ""}
CELL l2-owner-snapshot-differs OK rc=1 {"stdout": "BASELINE_NOT_PASS\n", "stderr": ""}
CELL l2-schema-empty OK rc=2 {"stdout": "", "stderr": "DOOR_INFRA_ERROR: схема акта непригодна: нет конверта акта: ожидается объект с type=object\n"}
CELL l2-schema-object-only OK rc=2 {"stdout": "", "stderr": "DOOR_INFRA_ERROR: схема акта непригодна: нет обязательных полей конверта акта: format, approvals\n"}
CELL l2-schema-empty-file OK rc=2 {"stdout": "", "stderr": "DOOR_INFRA_ERROR: схема акта недоступна: Expecting value: line 1 column 1 (char 0)\n"}
CELL l2-classified-l3 OK rc=1 {"stdout": "L3_OWNER_APPROVAL_REQUIRED\n", "stderr": ""}
CELL l2-page-two-red OK rc=1 {"stdout": "CI_NOT_GREEN_ON_HEAD\n", "stderr": ""}
CELL external-prepare OK rc=0 …   CELL external-verdict OK rc=0 {"stdout": "EXTERNAL_VERDICT_READY\n", "stderr": ""}
… (53 строки CELL, все OK)
FAILURES 0
RC 0  27s
$ B --model
FAILURES 0
RC 0  28s
$ B --stabs
STAB owner-absent / foreign-pair / stale-before / stale-delta / pr-record / schema-no-check / schema-empty-allowed / schema-error-is-record / base-not-protected / candidate-is-baseline / phase-wrong-level / exception-any-text / wrong-head / red-ci / self-author / self-merger / trace-unbound / baseline-bypass / no-head-pin / external-no-trace — каждая строка «NAMED_RED True HONEST_NEIGHBOR True» (20)
FAILURES 0
RC 0  50s
$ B --catalog
CELLS 53 STABS 20
RC 0
$ B --sintaksis
SYNTAX 0
RC 0
$ B --repo . --production-residuals
PRODUCTION_STAB base-not-protected NAMED_RED True HONEST_CONTROL True HONEST_NEIGHBOR True rc=0 {"stdout": "СЛИТО: … head 2676b6c51b874481d03a46bcb7a384e720f646aa\n", "stderr": ""}
PRODUCTION_STAB candidate-is-baseline NAMED_RED True HONEST_CONTROL True HONEST_NEIGHBOR True rc=0 {"stdout": "СЛИТО: … head 773e048567b5553da33bf9566338605ecab30237\n", "stderr": ""}
FAILURES 0
RC 0
$ B --repo . --case l2-owner
CELL l2-owner OK rc=0 {"stdout": "СЛИТО: a3ka/CompliorOS-architecture PR 42 head 8939af94d2ba66182250a8a48472ffb56be681c8\n", "stderr": ""}
RC 0
$ python3 -B fixtures/workshop_project/architecture_door_260/context.py
FROZEN 236 SOURCES 148 INTERSECTIONS 378 MISSING 0 EXTRA 0
AST_CELLS 53 AST_STABS 20
RC 0
$ bash scripts/check_spec_ready.sh . contracts/260-dver-arhitektury-l2-vneshnij-objekt.md
OK
RC 0
$ bash scripts/check_provodka.sh --grammar . contracts/260-dver-arhitektury-l2-vneshnij-objekt.md
RC 0
$ bash scripts/check_provodka.sh . contracts/260-dver-arhitektury-l2-vneshnij-objekt.md
RC 0
$ bash scripts/check_threat_model.sh . contracts/260-dver-arhitektury-l2-vneshnij-objekt.md
модель угроз: секция валидна (ЗАЩИЩАЕТ 4 буллет(ов), НЕ ЗАЩИЩАЕТ 3 буллет(ов))
RC 0
$ bash scripts/check_precision_gate.sh . contracts/260-dver-arhitektury-l2-vneshnij-objekt.md
OK
RC 0
$ bash scripts/gen_ci_steps.sh --check
RC 0
$ bash scripts/verify_ci_parity.sh
workflow-команд: 18 · скриптов в приёмке: 86 · объявленных исключений: 28 · matrix-ключей: 47 · анти-плацебо-запусков: 2 · расхождений: 0
RC 0
$ bash fixtures/workshop_project/architecture_steward_186/red_architecture_186.sh --repo .
186 … ok (роль, реестр, 81 door-клетка, 5 pin), 186 door l2_without_owner ok: rc=1 output=L2_OWNER_APPROVAL_REQUIRED, 186 door l3_without_owner ok: rc=1 output=L3_OWNER_APPROVAL_REQUIRED
RC 0  28s
$ bash fixtures/workshop_project/architecture_actors_252/red_actors_252.sh --repo .
CELLS 70 STABS 0 FAILURES 0
RC 0  22s
$ env SDACHA_BUDZHET_SEK=2400 SDACHA_TIMEOUT_SEK=600 bash scripts/check_sdacha.sh . contracts/260-dver-arhitektury-l2-vneshnij-objekt.md --run
СДАЧА: лист зелёный (двери=9 карта=17/17 дельта=0)
RC 0  151s
END status=[]
```

### Живое: схема установки (прямой CLI `scripts/architecture_l2.py`, мир без акта)

```text
SCHEMA '{}'                  rc=2 stdout='' traceback=no stderr=DOOR_INFRA_ERROR: схема акта непригодна: нет конверта акта: ожидается объект с type=object
SCHEMA '{"type":123}'        rc=2 stdout='' traceback=no stderr=DOOR_INFRA_ERROR: схема акта непригодна: 123 is not valid under any of the given schemas …
SCHEMA '[]'                  rc=2 stdout='' traceback=no stderr=DOOR_INFRA_ERROR: схема акта непригодна: [] is not of type 'object', 'boolean' …
SCHEMA '' (пустой файл)      rc=2 stdout='' traceback=no stderr=DOOR_INFRA_ERROR: схема акта недоступна: Expecting value: line 1 column 1 (char 0)
SCHEMA 'null'                rc=2 stdout='' traceback=no stderr=DOOR_INFRA_ERROR: схема акта непригодна: None is not of type 'object', 'boolean' …
SCHEMA '{"type":"object"}'   rc=2 stdout='' traceback=no stderr=DOOR_INFRA_ERROR: схема акта непригодна: нет обязательных полей конверта акта: format, approvals
HONEST schema restored: cmp-rc0
HONEST schema, no act on protected main: rc=1 stdout=L2_OWNER_APPROVAL_REQUIRED stderr=
REFS unchanged
clone status=[]
merge-base unknown base rc=128 stderr=fatal: Not a valid commit name 0123456789abcdef0123456789abcdef01234567
```

Мир один и тот же, меняется только схема. Честная схема даёт отказ по отсутствию акта (rc 1), битая — rc 2. Значит, схема проверяется раньше чтения акта: перестановка `load_schema()` после `trusted_blob` дала бы здесь `L2_OWNER_APPROVAL_REQUIRED` rc 1.

### Живая трасса замка (приёмка «adversary/reviewer на CLI двери и живой трассе»)

Песочница: учёт, журналы и замки — `<pwd>/.scratch260/z`. `--repo` — одноразовый клон OBJECT; origin ведёт на github a3ka/dev-harness и используется только на чтение. PR — живой `a3ka/CompliorOS-architecture#63`, заголовок `COMPLIOR-186: …`. Вердикт-носитель закоммичен в клоне под именем `critic` на локальной ветке песочницы. Ветка удалена, ничего не пушилось.

```text
LIVE PR#63 headRefOid=ea2616396ecad4f7b16594a9c7e13cccb86b30b9; foreign head (PR#70)=1d0cc378787284fbb732591ec0a43320914e1a98
harness has external head? fatal: git cat-file: could not get object info
=== 1) чужой head: zamok --sudit (ledger lines before: 0)
ОТКАЗ: OBJECT_RASHODITSJA: предмет 186: внешний OBJECT 1d0cc378787284fbb732591ec0a43320914e1a98 ≠ head PR 63 (a3ka/CompliorOS-architecture): ea2616396ecad4f7b16594a9c7e13cccb86b30b9
RC 1  ledger lines after: 0  zanyat: 0
=== 2) честный внешний triple: zamok --sudit
ПРЕДУПРЕЖДЕНИЕ: RABOCHEGO_NET: предмет 186: рабочего START в учёте нет
PUSCHEM CriticExt260R dev-harness/186 (sudja/critic)
RC 0  ledger lines after: 2
{"t":"START","repoId":"dev-harness","subjectId":"186","group":"-","holder":"CriticExt260R","klass":"sudja","rol":"critic","object":"ea2616396ecad4f7b16594a9c7e13cccb86b30b9","worktree":"-","branch":"-","at":"2026-12-19T09:26:12Z","isolated":false,"repository":"a3ka/CompliorOS-architecture","pr":63}
=== 3) сдача судьи + committed architecture-вердикт → --osvobodit
committed 675d26638 critic verdicts/critic/architecture-63-ea2616396ecad4f7b16594a9c7e13cccb86b30b9.md
OSVOBOZHDEN dev-harness/186 holder=CriticExt260R prichina=verdikt_zakommiten
RC 0
{"t":"RELEASE","repoId":"dev-harness","subjectId":"186","holder":"CriticExt260R","prichina":"verdikt_zakommiten","at":"2026-12-19T09:26:25Z"}
clone back at c18e3e3fd231d6477c840501232992b183bcaf94 status=[]
```

(Первый заход упал без записей на неподготовленной песочнице: `ОТКАЗ: BITYJ_VHOD: judges.policy accounting unavailable` — файла учёта не было. Повтор шёл с пустым `uchet.jsonl`.)

## Находки

### БЛОК

Нет. Выхода за зону нет. Контракт и прежние клетки не ослаблены. Дефект схемы вызова 1 закрыт в production и красен на коде до правки. Регресс 186/252 зелёный. Проводка CI — ровно один новый ключ. Живой маршрут замка с внешним OBJECT работает.

### ОСТАТОК (testFinding=residual: замечание к тесту при честном production — не FAIL)

- **О-1** (architect; К-08 вызова 2 адверсария) — подтверждаю как остаток.
  - Батарея не различает восемь удалений частей структурного минимума схемы и перестановку `load_schema()` после чтения акта.
  - Нарушения обязательства frozen 260/2 нет. «Каталог, адресные мутации и честные соседи — в исполняемом коде» не требует стаба на каждую строку. Строка `--stabs` (каждый NAMED_RED True) выполнена.
  - Production по этим свойствам честен. Порядок доказан моим миром без акта (§Живое). Каждая из шести испорченных схем — rc 2.
  - Различающий мир порядка дешёв: тот же `l2-schema-empty`, но без источника акта. Перестановка дала бы `L2_OWNER_APPROVAL_REQUIRED` rc 1 вместо rc 2.
- **О-2** (architect; К-06 вызова 2) — подтверждаю как остаток. Мутация «схема от `Path.cwd()`» краснит 19 клеток отказом среды (rc 2), предметной поимки нет. По И6 это не засчитывается. Production берёт схему от `__file__` (`scripts/architecture_l2.py:56`), не от cwd/env. Нарушения нет.
- **О-3** (CI/оркестратор). `check_ci_gate.sh` по OBJECT — rc 1, потому что коммита нет на origin/main (п.4). Это не красный CI: все check-runs completed, success/skipped, skipped доказан `dokaz`. Гейт обязан пройти на merge-коммите main до done.
  - Рядом: «оба accept на одном OBJECT». Accept адверсария стоит на 8d6363a18, мой — на c18e3e3fd. `git diff --name-status 8d6363a18 c18e3e3fd` → `A verdicts/adversary/contracts-260-impl-v2-vyzov2.md`, код-хеш идентичен. Решение, засчитывается ли это done-дверью, — за оркестратором.

### СОВЕТ

- **С-1** (implementer, `scripts/architecture_l2.py:202–204`). `baseCommit`, которого нет в клоне архитектуры, даёт `git merge-base --is-ancestor` rc 128. `run(..., (0, 1))` превращает это в `DOOR_INFRA_ERROR` rc 2, а не в `L2_OWNER_APPROVAL_BINDING_MISMATCH` rc 1. Свой замер: `merge-base unknown base rc=128 stderr=fatal: Not a valid commit name …`. Fail-closed, слияния нет. Честная модель architect ведёт себя так же (`l2_model.py:82`), и отличить «нет такого коммита» от неполного клона дверь не может. Поэтому это совет, не блок. При желании — `git cat-file -e base^{commit}` при полном клоне → BINDING_MISMATCH.
- **С-2** (implementer, `scripts/architecture_l2.py:177–180`). `str(SchemaError)` печатает в stderr всю метасхему, десятки строк (см. клетки `l2-schema-array/string/null`). Первая строка корректна. Короче было бы `error.message`.
- **С-3** (implementer, `scripts/architecture_object.py:120–125`). `[INFERENCE]` из чтения кода, не прогонял. Не-UTF-8 файл вердикта даёт `UnicodeDecodeError` (подкласс ValueError), а ловится только `OSError` — будет traceback вместо `VERDICT_BINDING_MISMATCH`. Там же `check_sud_model` rc 2 («нечем проверить») сворачивается в `CRITIC_TRACE_REJECTED` rc 1 (:142–145). Отказ в обоих случаях есть, слияния нет.
- **С-4** (implementer, `scripts/zamok_predmeta.sh` блок 260 в проходе 1). `REPOSITORY=`/`PR=` берутся первой строкой (`sed -n '1p'`). Две разные строки `REPOSITORY=` молча берут первую, а для `OBJECT=`/`SUBJECT=` дубль — отказ `BITYJ_VHOD`. Повтора не испытывал. Живой PR всё равно сверяется с OBJECT, так что чужой head не пройдёт.
- **С-5** (совет адверсария, владелец установки). Сверка схемы установки с доверенным каноном или пином. Подмена `$defs.approval.properties` проходит метасхему и минимум. Это внутри TCB (НЕ ЗАЩИЩАЕТ п.1), обязательством frozen 260/2 не является.

## Остатки контракта (НЕ ЗАЩИЩАЕТ с ловцом reviewer)

- ОСТАТОК: К-13 (подмена Git/PATH/gh/checker, same-uid — TCB станции) — не укусил.
  - Место: `scripts/architecture_l2.py:56`. Схема берётся от корня установки, а не от cwd/env/кандидата.
  - Место: `:67–79`. `git_env()` снимает `GIT_DIR/GIT_WORK_TREE/…`.
  - Место: `:105–114`. Акт и owner-snapshot — только regular blob 100644 с protected ref.
  - Место: `:218–252`. Checker (`node tooling/checks/cli.js`) исполняется из checkout кандидата. Его изменения входят в `deltaSha256` всего дерева (`:205–208`), который owner привязывает актом, и в critic accept на head. Новой подмены сверх 252 (там `npm run check` тоже из checkout) дифф не вводит.
  - Подмена файла схемы установки при same-uid ослабляет грамматику (С-5) — это ровно заявленная граница.
- ОСТАТОК: К-16 (Git user.name не удостоверяет владельца; компрометация owner-канала protected main) — не укусил.
  - Место: `scripts/architecture_l2.py:192–199`. Источник — только `refs/remotes/origin/main` архитектуры, единственная запись по repository/pr/head.
  - `l2-pr-record-only` и `l2-source-ancestor` зелёные. Запись в PR/checkout дверь не открывает.
  - Подлинность самого protected main (ruleset, права оператора) — вне ловца reviewer; живого ruleset не проверял.

## Паразитная сложность (050)

- `scripts/architecture_l2.py` (+263, новый):
  - (1) И1/И4 и §Источник — L2 по акту, нечем проверить → rc 2;
  - (2) состояние — `TemporaryDirectory` с before/approved/trust/report, явное и удаляемое;
  - (3) правка грамматики акта меняет схему (config + фикстура, побайтно) и `require_act_grammar`;
  - (4) интерфейс — 4 позиционных аргумента и rc 0/1/2, работа глубокая;
  - (5) клетки `l2-*`, шаг CI 260.

  ESSENTIAL. Структурный минимум дублирует часть схемы, но иначе отличить «пустую оболочку» от грамматики нельзя, а `{}` проходит метасхему. Более простая форма (только `check_schema`) не проходит `l2-schema-empty`/`l2-schema-object-only`.
- `config/architecture_l2.schema.json`: (1) §Источник, побайтово; (5) cmp rc 0. ESSENTIAL.
- `scripts/architecture_object.py` (+151):
  - (1) §Внешний шов pre_judge;
  - (2) временный trace.tsv;
  - (4) две формы, argparse;
  - (5) клетки `external-*`.

  Повторов чужой логики нет: зовёт штатные setup/verdict/models_actual/check_sud_model. ESSENTIAL.
- `--level L2` в двери: (1) §Интерфейс — одна конечная пара; (3) арность в двух местах (`[ "$#" -eq 12 ] || -eq 14` и разбор `options[-2:]`). То же ACCIDENTAL-замечание, что у 252 (С арности), — совет, не блок.
- Буфер `EXT`/`ext_zapis`/`ext_dlya` в замке:
  - (1) §Спавн — внешний OBJECT и repository/pr в START;
  - (2) состояние в памяти процесса, видно в START;
  - (5) живая трасса выше.

  ESSENTIAL.
- `probe.py --production-residuals`, `verify.py --schema-repair/--production-residuals`, evidence-файлы:
  - (1) красное предъявление двух остатков вызова 1 и исправительный замер;
  - (5) SDACHA и `--production-residuals`.

  Флаг `--production-residuals` не входит в шаг CI. Он гоняется вручную как предъявление мутаций production. ESSENTIAL для приёмки, совет: подключить к CI не требуется.

ПРОВОДКА (038):
- `guard=scripts/merge_architecture_pr.sh`, `guard=scripts/pre_judge.sh`, `guard=scripts/zamok_predmeta.sh` существуют.
- Батарея 260 в шаге `check:architecture-door-260-family-selftest` исполняет настоящий CLI двери и обе новые формы pre_judge.
- Замок проверен живой трассой; в CI шагом 260 он не исполняется. Его семья 140/208 — собственные шаги.
- ПРОВОДКА-ЭНФОРСМЕНТ честна: новой роли и нового журнала нет. Уставные тексты roles/ дифф не трогает: строки «Уставный запрос» остаются за owner-каналом.

СВЕРКА-СТАНДАРТОВ: AGENTS.md не объявляет документ архитектуры и стандарт кода (`grep 'ARCHITECTURE\.md|CODING-STANDARDS|стандарт кода' AGENTS.md` → 0 совпадений). Сверка по разделам н/п.
СВЕРКА-АРХИТЕКТУРЫ:
- Контракт «АРХИТЕКТУРА: н/п — станционная дверь».
- Размещение: существующие двери `merge_architecture_pr.sh`/`pre_judge.sh`/`zamok_predmeta.sh`, две внутренние helper-реализации в scripts/. Второй публичной двери нет.
- Зависимости: `jsonschema` (уже был у фикстуры), штатные `models_actual`/`check_sud_model`/setup 229.
- Писатели: дверь пишет только tmp. Замок пишет START/RELEASE в прежний учёт с двумя новыми полями. В архитектуру до merge ничего не пишется (fingerprint клеток).
- `bindings.json` нет, операций 188 нет, долг не расширен. Находок L1–L3 не заводил.

Режим проекта / sourceCanon: не объявлены.

## Не проверено

- Живой owner-акт на protected main архитектуры, реальный merge и живой ruleset. `real_checker.py` против #63 не повторял: каталога `/tmp/dev-harness-verify/orch/arch63/repo` в задании нет.
- `check_ci_gate.sh` на merge-коммите main (О-3). Его нет до слияния.
- Сквозной spawn-guard перед `zamok --sudit`: замок звал напрямую по CLI, событие сформировал сам.
- Отрицательный контроль RELEASE (`obryv_bez_verdikta` без вердикта) не гонял.
- С-3 и С-4 не воспроизводил.

## Модельный след

```
$ bash scripts/models_actual.sh --tsv --bind --session Reviewer260v2   (rc=0)
reviewer	anthropic/claude-opus-5-5	allowed	Reviewer260v2	c18e3e3fd231d6477c840501232992b183bcaf94
reviewer	anthropic/claude-opus-5-5	allowed	Reviewer260v2	c18e3e3fd231d6477c840501232992b183bcaf94
```
