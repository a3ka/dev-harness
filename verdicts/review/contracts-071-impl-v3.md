accept
OBJECT=f94c689afbace9b113641c420fa531896300658a
СУД: repo=dev-harness; предмет=071; фаза=реализация frozen/contracts/071/3 (допуск штатных runtime/isolated WT по происхождению; Н-529 вариант В); роль=reviewer; вызов=1 (полный); модель-план=назначение реестра роли reviewer (config/agent_models.json, tier audit); сессия=Reviewer071c; SHA=f94c689afbace9b113641c420fa531896300658a; предыдущий=verdicts/adversary/contracts-071-impl-v3-vyzov2.md (accept, OBJECT тот же); исключение=нет
Находки: `.review/2026-12-04-0711.md` (status: ready). Там Р-1 и С-1…С-4, блоков нет.

# 071 v3 — суд реализации, reviewer, вызов 1 (полный)

## Среда

- Копия: `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/t51a7d5bc5/m`, ветка `wip/071/reviewer`. WORKTREE `/home/harness/dev-harness` — только адрес доставки, туда не писал.
- Вход: `git remote add origin ssh://git@github.com/a3ka/dev-harness.git && git fetch origin wip/071/reviewer-c wip/071/adversary wip/071/arbiter && git switch -C wip/071/reviewer FETCH_HEAD` → rc 0. HEAD = f94c689afbace9b113641c420fa531896300658a.
- `bash scripts/pre_judge.sh setup --repo "$PWD" --object f94c689afbace9b113641c420fa531896300658a --subject 071 --role reviewer` → rc 0. Вывод: `OBJECT=f94c689a…`, `JUDGE_SCRATCH=…/m/tmp/j`, `JUDGE_BRANCH=wip/071/reviewer`.
- Контракт — блоб frozen 071/3. Тег удержан как `refs/frozen-hold/contracts/071/3` = 5e541a6284f65cf50339640bef4622204b8dc3e5. Блоб контракта на hold и на OBJECT один и тот же: 847d7893e03af09cd7382d150c6a0ed5a70d9876.
- Scratch — `tmp/r` внутри копии. Тяжёлые безфлаговые формы 071 и регрессы 157/104/161/095/136 не запускались.
- Диагноз Н-85 (С-3): мой временный `git worktree add tmp/r/base` снял право записи в копию по path-guard М1 п.3. После удаления этого worktree запись вернулась, и замеры дальше шли через `git archive`-выгрузки.

## 1. Область

- `git log --no-merges --format='%h %an|%cn|%ae %s' origin/main..f94c689af`: два коммита implementer (author==committer==implementer <implementer@dev-harness.local>):
  - 027f1b38f (M preflight, A resolver, A schema, M pre_judge);
  - f94c689af (M resolver, D schema).
  Остальные семь коммитов — architect и critic (контракт, клетки, вердикт критика).
- `git diff --name-status 5e541a628 f94c689af` (hold заморозки → OBJECT): только `M scripts/gitw_preflight_071.sh`, `A scripts/gitw_worktrees_071.py`, `M scripts/pre_judge.sh`.
- Все пути implementer входят в ЗОНА implementer frozen 071/3. Строки блоба: «ЗОНА implementer: scripts/gitw scripts/gitw_preflight_071.sh .github/workflows/ci.yml package.json» и «ЗОНА implementer: scripts/pre_judge.sh scripts/gitw_worktrees_071.py scripts/gitw_worktrees_071.schema.json».
- Implementer не трогал контракт, `fixtures/`, `verdicts/`, `scripts/zamok_predmeta.sh`, `scripts/gitw`, ci.yml и package.json. Дельты CI нет.
- ПЕРЕСЕЧЕНИЯ соблюдены:
  - preflight: изменён только WT-допуск (два хунка), порядок (4)→(2)→(3)→(5)→(1) и ci_klass не тронуты;
  - pre_judge: ровно nonce регистрации плюс append `RUNTIME_PREPARE_071` и код отказа `RUNTIME_FAKT_NE_UDOSTOVEREN`; публикация, manifests, leak-detector, judgeSetup и closure не тронуты.
- `check_zones.sh` полностью не гонял: исторически он упирается в timeout 300 с. Зоны сверены своей мерой по блобу (выше). Коммиты сделаны с `--no-verify` из-за неопубликованного тега 071/3 — С-2.
- Атомарность: две задачи, два коммита со ссылкой на 071. Второй коммит — ремонт красного CI на первом (run 47193936456, failure).

## 2. Сырой вывод (команда → rc → секунды → хвост)

Все команды запускались из копии с `TMPDIR=$PWD/tmp/r`.

| Команда | rc | с | Хвост |
|---|---|---|---|
| `python3 fixtures/gitw_predpolet/provenance_071.py --repo .` (OBJECT) | 0 | 14.91 | `CELLS=28 GREEN=28 RED=0`; runtime-live, branch-plus/unicode/punctuation-live `rc=0 receiver_advanced=True live=True`; registration-replaced/nonce-mismatch/root-marker `rc=1 receiver_advanced=False live=True` |
| то же, `--repo` на дереве 5e541a628 (база v2-production, preflight blob 6498623b0 = origin/main) | 1 | 9.67 | `CELLS=28 GREEN=17 RED=11`. RED: runtime-live, isolated-live, independent-live, runtime-tag/done/land/code/npm-red, branch-plus/unicode/punctuation-live. Все с «посторонний worktree», получатель неподвижен |
| `bash fixtures/_krasnye_071.sh --model` | 0 | 16 | `CELLS=28 GREEN=28 RED=0` |
| `bash fixtures/_krasnye_071.sh --stabs` | 0 | 25 | `STABS=16 CAUGHT=16 RED=0`, у всех 16 `neighbour=True` |
| `env VALIDATE_STD_SHELLCHECK=…/shellcheck/0.11.0/shellcheck bash scripts/check_sdacha.sh . contracts/071-predpolet-gitw-push-main.md --run` (один раз) | 0 | 943.06 | `СДАЧА: лист зелёный (двери=5 карта=17/17 дельта=2)` |
| `bash scripts/check_consumers.sh . contracts/071-predpolet-gitw-push-main.md` | 0 | 78 | — |
| `bash scripts/check_provodka.sh . contracts/071-predpolet-gitw-push-main.md` | 0 | 0 | — |
| `bash scripts/check_precision_gate.sh . contracts/071-predpolet-gitw-push-main.md` | 0 | 14 | `OK` |
| `bash fixtures/dver_pered_kritikom/predverie_172/red_predverie_172.sh` (сосед pre_judge, 172) | 0 | 5 | 16 входов ok ×2, 14 STAB caught |
| `bash fixtures/workshop_project/pre_judge_leak_185/red_pre_judge_leak_185.sh --repo` / `--stabs` (сосед, 185) | 0 / 0 | 1 / 4 | 5 ZELENO; 8 STAB caught |
| `git merge-tree --write-tree --name-only origin/main f94c689af` (origin/main 88899a98) | 0 | — | tree c98de8681, конфликтов нет. За базой на main изменён только `scripts/zamok_predmeta.sh` (180 verdict_sessii), resolver/snapshot/START не задеты |
| GitHub API `actions/runs?head_sha=f94c689a…` | — | — | 1 прогон: 47225525610 pull_request completed success (wip/int-071/orchestrator-freeze3b). На 027f1b38f — 47193936456 failure |

Пояснения:
- База 5e541a628: 11 красных — ровно заявленные в SDACHA (17/11).
- check_sdacha: rc 0 выведен из кода (`scripts/check_sdacha.sh:345-347` печатает эту строку и делает `exit 0`). Строку `echo RC=` инструмент потерял (С-4). Время завышено: параллельно шли мои мутационные прогоны.

Дубль своей мерой (не повтором раннера): AST `provenance_071.py` даёт CASES=28 (уникальных 28) и 16 ключей MUTANTS. В SDACHA regex насчитал 5 дверей и 17 строк карты. Все числа совпали с заявленными: 28/28, 16/16, 17/11, двери=5, карта=17/17.

### Красное предъявлено против сломанной production (своя мера)

Метод: выгрузка `git archive f94c689af scripts`, одна текстовая замена, затем `python3 fixtures/gitw_predpolet/provenance_071.py --repo <выгрузка>`. Скрипт `tmp/r/mut_071.py`, лог `tmp/r/mut.log`.

| Мутант | Что сделано | rc | CELLS | Красные клетки |
|---|---|---|---|---|
| none (контроль выгрузки) | — | 0 | 28/28 | — |
| nonce-equality-dropped | убрано сравнение nonce с записью | 1 | 27/1 | registration-nonce-mismatch |
| common-dir-dropped | — | 1 | 27/1 | foreign-common-dir |
| starttoken-dropped | — | 1 | 27/1 | isolated-dead-owner |
| runtime-object-dropped | — | 1 | 27/1 | wrong-object |
| prepare-fact-elsewhere | append в `$LEDGER.void` | 1 | 18/10 | runtime-live, independent-live, runtime-*-red ×5, branch-*-live ×3 |
| nonce-written-elsewhere | — | 1 | 18/10 | тот же набор |
| resolver-rc-ignored | в preflight `ok=1` безусловно | 1 | 15/13 | все отрицательные provenance-входы |
| prepare-fact-not-appended (`\| true`) | — | 2 | — | NOT_IMPLEMENTED: настоящий prepare отказал `RUNTIME_FAKT_NE_UDOSTOVEREN`. Это свидетельство «ошибка записи факта не выдаёт успех», а не валидный мутант |
| **isolated-object-dropped** | убрана проверка HEAD=OBJECT START у isolated | **0** | **28/28** | — (Р-1) |

Собственная проба `tmp/r/iso_obj_071.py`: isolated WT с коммитом на той же ветке, HEAD ≠ OBJECT START.

```text
ISO-OBJ honest-OBJECT head_differs=True rc=1 receiver_advanced=False live=True refused_named=True
причина отказа: происхождение не подтверждено: OBJECT START не совпадает с HEAD worktree
ISO-OBJ mutant-isolated-object-dropped head_differs=True rc=0 receiver_advanced=True live=True refused_named=False
```

Production честен, у батареи нет клетки. По testFinding=residual это ОСТАТОК architect (Р-1), не FAIL.

Схема (контракт: «schema побайтово из fixture-канона»):
- `EMBEDDED_SCHEMA` в resolver побайтно равен `fixtures/gitw_predpolet/provenance_071.schema.json`: 1799 = 1799 байт, равенство True, структурно True;
- удалённый `scripts/gitw_worktrees_071.schema.json` (027f1b38f) через `cmp` тоже равен канону.

## 3. Подгонка и роль шапки

- Implementer не менял файлы проверок и фикстур: дельта hold→OBJECT ограничена `scripts/`. Клетки не ослаблены: CASES/MUTANTS заморожены коммитами architect до кода.
- f94c689af делает две вещи:
  1. Шапка `# НЕ БАРЬЕР: …` — только комментарий.
  2. Перенос канона схемы: файл в scripts/ заменён встроенной копией со сверкой против fixture-канона.
- Поведенческая разница одна и fail-closed: если достижимый канон расходится со встроенной копией, resolver отказывает. Допуск не расширен. Все шесть отказных предикатов resolver красят свои клетки (таблица мутаций).

## 4. Контракт против кода (инвариант 6 и приёмка v3)

Runtime:
- prepare пишет nonce через `rev-parse --absolute-git-dir` → tmp+mv `runtime-prepare-071.nonce` (64 hex + LF), затем `jq -nc … >> S/uchet.jsonl` с семью полями $defs.prepare. Ошибка любого шага → `refuse RUNTIME_FAKT_NE_UDOSTOVEREN`.
- Resolver берёт последнюю запись точного canonical пути и проверяет:
  - schema Draft202012;
  - `git check-ref-format`;
  - предмет = сегменту ветки и каталогу NNN;
  - safe-branch по побайтовому tr;
  - detached;
  - repoCommonDir;
  - регистрацию непосредственно под `<common>/worktrees/`;
  - nonce не симлинк, `[0-9a-f]{64}\n`, равен записи;
  - HEAD = object.

Isolated:
- проверяется owner вне m (не симлинк, schema), живой `/proc/<pid>/stat` starttime, ветка `wip/NNN/{critic,adversary,reviewer,arbiter}`;
- repoId — `${url##*/}` без .git, как у 140;
- START по schema (isolated const true), holder=id, предмет и роль; HEAD = OBJECT START;
- ledger-симлинк и state внутри WT/repo отвергаются.

Общее и порядок:
- canonical common-dir буквально, toplevel = WT. Нет python3, resolver или jsonschema → отказ (rc≠0 = отказ).
- Порядок предполёта не тронут: изменены только хунки WT-скана (`git diff 5e541a628 f94c689af -- scripts/gitw_preflight_071.sh`).

Совет С-1: граница «S вне основного WT» считается от cwd push. Не блок: обход nonce не показан, достижимость не воспроизведена.

## 5. Вердикт Adv071b и арбитраж contracts-071-impl-b1

- Прочитаны `origin/wip/071/adversary:verdicts/adversary/contracts-071-impl-v3-vyzov2.md` (accept, tip 5625e6ca1) и `origin/wip/071/arbiter:verdicts/arbitration/contracts-071-impl-b1.md` («блок отвергнут», 0bfc9d1f3).
- Гонка «чужой WT после WT-скана до exec» — СОВЕТ, не блок. Арбитр сказал прямо: v+1 контракта не требуется, запись ограничения идёт в вердикт.
- Строка `НЕ ЗАЩИЩАЕТ: от изменения состава worktree другим процессом после WT-скана и до exec обмена; …` дословно стоит:
  - в разделе ОСТАТОК вердикта Adv071b;
  - в арбитраже, п.(б) «Готовая запись ограничения для этого вердикта».
  Это то место, которое назначил арбитраж. Frozen-текст 071/3 не правился, и правка там не требуется.
- Полный поиск адверсария не повторял.

## Блоки

Нет. Доказанного нарушения обязательства frozen 071/3 на достижимом состоянии не найдено.

## Советы и остатки (подробно — `.review/2026-12-04-0711.md`)

- Р-1 (architect, остаток теста): у isolated «HEAD=OBJECT START» нет различающей клетки. Production честен (проба выше).
- С-1 (implementer, совет): «S вне основного WT» считается от `$PWD` push, а не от основного WT.
- С-2 (оркестратор): `--no-verify` из-за неопубликованного тега 071/3. Перед лендом `check_zones` должен видеть зоны v3.
- С-3 (оркестратор, среда): linked worktree в копии судьи снимает запись по path-guard М1 п.3. Red-before строить через `git archive`.
- С-4 (инструмент): потеря хвоста вывода bash-захвата.

## Остатки контракта (НЕ ЗАЩИЩАЕТ с ловцом reviewer)

ОСТАТОК: К-16 — укусил ранее (НЗ v3 «подделку доверенного внешнего state/owner или Git metadata полномочным процессом с общим uid»; ловцы — страж записи, adversary/reviewer, CI).
- Место в диффе: `scripts/gitw_worktrees_071.py` `resolve_runtime`/`resolve_isolated`. Все факты читаются из записываемых тем же uid `S/uchet.jsonl`, `<common>/worktrees/*/runtime-prepare-071.nonce` и `.omp-isolation-owner.json`.
- Замер подделки — у Adv071 (`verdicts/adversary/contracts-071-impl-v3.md`). Мной не повторялся. Объявленная граница, не FAIL.

ОСТАТОК: К-08 — укусил (граница арбитража contracts-071-impl-b1: состав WT после скана до exec).
- Место: `scripts/gitw_preflight_071.sh`, WT-скан до чека (2); хвост до exec в `scripts/gitw:732-752`.
- Замер Adv071b и арбитра: after-scan `rc=0 advanced=True foreign=True`. Мной не повторялся.
- Строка НЕ ЗАЩИЩАЕТ внесена туда, куда указал арбитраж (п.5).

## Паразитная сложность (050)

1. `scripts/gitw_worktrees_071.py` (resolver, 347 строк).
   - (1) Свойство — инвариант 6: допуск по происхождению, schema стандартным движком, Git rev-parse.
   - (2) Состояние только читается (ledger, nonce, owner, /proc). В аргументах: --repo, --worktree, --branch. Отказ печатается причиной в stderr, preflight передаёт её как «причина отказа».
   - (3) При правке формы меняются вместе fixture-канон и `EMBEDDED_SCHEMA`: 2 файла. До f94c689af тоже было 2 (канон и scripts/schema.json), число не выросло.
   - (4) Интерфейс: 3 флага и rc 0/1/2, за ним 30 именованных отказов (`grep -c "raise Fail("` = 30) — глубокий модуль.
   - (5) Потребитель — preflight (строка приёмки v3 provenance). Логику 140 повторяют `safe_branch` и repoId, но этого требует контракт (побайтовый tr и конвенция 140). ESSENTIAL.
   - Встроенная копия схемы со сверкой: более простая форма «отдельный JSON в scripts/» уже провалила antiplacebo area-scan (run 47193936456), «только fixture-канон» не работает в мирах батареи с копией одного scripts/. ESSENTIAL.
   - Поиск канона ещё и по `--repo`: вероятно ACCIDENTAL, но фрагмент и более простая форма названы только советом (С-1), не блок.
2. Хунк preflight (RESOLVER, вызов, «причина отказа»).
   - (1) Инвариант 6. (2) Состояния нет. (3) 1 файл. (4) Вызов без новых флагов и env. (5) Потребитель — та же приёмка. ESSENTIAL.
3. Хунк pre_judge (nonce, append, код `RUNTIME_FAKT_NE_UDOSTOVEREN`).
   - (1) Инвариант 6 «Runtime», ПЕРЕСЕЧЕНИЕ 235 «ровно одно изменение».
   - (2) Состояние явное: файл в admin-каталоге регистрации и строка в существующем учёте. Код отказа назван в шапке.
   - (3) 1 файл. (4) Новых аргументов нет. (5) Потребитель — resolver и приёмка v3. ESSENTIAL.
4. Удаление `scripts/gitw_worktrees_071.schema.json` уменьшает сложность (одна копия в коде вместо файла).

СВЕРКА-СТАНДАРТОВ: AGENTS.md не объявляет документ архитектуры и стандарт кода — `grep 'ARCHITECTURE\|CODING-STANDARDS\|bindings.json' AGENTS.md` дал 0 совпадений. Сверка по разделам н/п.
СВЕРКА-АРХИТЕКТУРЫ: размещение — соседний модуль у существующего предполёта (пин по каталогу, не PATH) плюс существующая дверь pre_judge. Новых зависимостей нет, кроме объявленной в ПРЕДПОСЫЛКАХ jsonschema 4.26.0 (на станции 4.26.0). Писатели: факт пишет только prepare, resolver только читает. Новой операции/реестра нет, учёт прежний `S/uchet.jsonl`. `bindings.json` в дельте нет. Долг не расширен (файл схемы удалён). diff модели L0: каталога architecture/ и модели 188 в дереве нет. Находок L1–L3 не заводил.

## Карта классов

К-01: чисто — check_sdacha --run rc 0 (двери=5, карта=17/17, дельта=2), 943.06 с; двери и карта пересчитаны своей regex-мерой (5/17)
К-02: чисто — инвариант 6 (runtime/isolated/общие условия), ПЕРЕСЕЧЕНИЯ pre_judge/preflight и порядок 7 сопоставлены с кодом OBJECT (п.4)
К-03: чисто — соседи pre_judge 172 (rc 0) и 185 --repo/--stabs (rc 0); check_consumers rc 0; merge-tree с origin/main чистый; zamok_predmeta не тронут
К-04: чисто — пути implementer ⊆ ЗОНА implementer frozen 071/3 по блобу; контракт/fixtures/verdicts реализацией не тронуты; author==committer
К-05: чисто — --model 28/28, --stabs 16/16, provenance --repo на OBJECT 28/28, каждое rc 0 своим прогоном
К-06: чисто — нет python3/resolver/jsonschema → rc≠0 → отказ предполёта (код); ошибка записи факта → настоящий отказ prepare `RUNTIME_FAKT_NE_UDOSTOVEREN` (мутант `| true`)
К-07: чисто — runtime-live, isolated-live, independent-live, branch-plus/unicode/punctuation-live: receiver_advanced=True live=True на OBJECT
К-08: чисто — отрицательные входы rc 1 с неподвижным получателем; 8 из 9 моих production-мутантов красят свою клетку; isolated-object-dropped жив — остаток Р-1 (testFinding=residual), production честен своей пробой
К-09: чисто — Git-допустимые +, Unicode, пунктуация допущены; недопустимая ветка и ветка вне формы prepare отказаны настоящим prepare
К-10: чисто — World.push снимает before/after получателя и живость observer до/после субъекта; положительные требуют before≠after, отрицательные before==after
К-11: чисто — ожидаемые rc/причина заданы в `_exercise` до вызова субъекта; ledger субъекта для оракула не перечитывается
К-12: чисто — Draft202012Validator, git rev-parse/check-ref-format, /proc stat; встроенная схема побайтно равна канону (1799 B)
К-13: н/п — секретов и их печати дельта не вводит
К-14: чисто — все 16 стабов с neighbour=True; честный сосед runtime-live зелёный в каждом мире стаба
К-15: чисто — CASES=28 и MUTANTS=16 через AST, base 17/11 своим прогоном на 5e541a628, совпали с SDACHA
К-16: чисто — рисковый класс: nonce закрывает remove/add (registration-* красны у мутантов), остальные ноги не обходятся (runtime-*-red); single-uid подделка — объявленная граница НЗ, ОСТАТОК выше
К-17: н/п — модели 188 и architecture/ в дереве нет, инфраструктурный предмет

## Что НЕ запускал

- Безфлаговый `bash fixtures/_krasnye_071.sh` (~756 с, запрещён в копии). Его покрывает CI PR run 47225525610 success на OBJECT.
- Полный `check_zones` (историческое время 300 с, тег 071/3 не опубликован).
- Регрессы 157/104/161/095/136, батарея 229 (960 с), production push, `check_no_leak --snapshot`, конкурентный замер гонки (принят из Adv071b и арбитража).
