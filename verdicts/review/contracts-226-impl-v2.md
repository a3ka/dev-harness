accept
OBJECT=7cff7ae0997f81a2a7a5f6e6e85f0d0305a0d584
СУД: репо=dev-harness; предмет=226; фаза=реализация v2; роль=reviewer; вызов=1 (scoped); модель-план=anthropic/claude-opus-5-5; сессия=Rev226c

# Reviewer 226 — реализация v2 (v+1 226/2), вызов 1, scoped по дельте v1→v2

**Решение: accept.** БЛОКИРУЕТ: нет. Новых дефектов нет. Блоки прошлых судей не переоткрываются. Советы и наблюдения — в разделе «Советы».

Предмет суда — дельта между accept v1 (`verdicts/review/contracts-226-impl-v1.md`, accept, OBJECT `814dd8e43ce494c65a091b5e2220f616352a4a06`, Rev226b) и носителем #1532 (head = OBJECT `7cff7ae09`). Прежний accept по существу реализации не пересуждается. Проверено:
- цепочка заморозки;
- тождество production 226;
- дельта текста контракта и её соответствие реализации;
- батареи и двери формы на OBJECT.

Среда: собственная копия `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/tc6037c6ef/m`, ветка `wip/226/reviewer` от `origin/main` `14305d24c`. Прогоны шли в worktree OBJECT `<копия>/tmp/obj226` (detached `7cff7ae09`). `TMPDIR=<копия>/tmp/t226` — вне судимого дерева. `VALIDATE_STD_SHELLCHECK` — пин 0.11.0. Команды последовательные, `git fetch` не вызывался.

## 0–1. База и цепочка

```
$ git merge-base --is-ancestor 7cff7ae0997f81a2a7a5f6e6e85f0d0305a0d584 origin/main      → rc 0
$ git rev-parse 'frozen/contracts/226/2^{commit}'                                          → c3a4c81fd00025c25462145dfc53791bc5f4cab6
$ git merge-base --is-ancestor c3a4c81fd00025c25462145dfc53791bc5f4cab6 7cff7ae09…        → rc 0
$ git rev-parse frozen/contracts/226/2:contracts/226-…md  7cff7ae09:contracts/226-…md  origin/main:contracts/226-…md
d26e196ad0ed0fddeda62fc0e6b118577f62a758   (все три равны)
```

Условие done-двери выполнено: frozen 226/2 — предок OBJECT. Контракт на OBJECT — ровно блоб v2. Тега `done/contracts/226*` нет.

## 2. Тождество реализации (дельта-карта)

`814dd8e43` НЕ предок OBJECT (`merge-base --is-ancestor` rc 1): носитель пересобран на новой main. Поэтому тождество проверено patch-id коммитов реализации, а не прямым diff.

| v1 (814-история) | OBJECT-история | Автор | patch-id по каждому файлу |
|---|---|---|---|
| `9239ad8bc` | `95189ae0c` | implementer | равны для всех 8 файлов (ниже) |
| `9550b61d4` | `79cce1d2e` | implementer-b | `1ab4705fb758` = `1ab4705fb758` (только комментарии make_task) |

```
scripts/check_architecture_contract.sh                          v1=64d2bb24f7a2 obj=64d2bb24f7a2
scripts/check_architecture_pin.sh                               v1=5e3284891c7d obj=5e3284891c7d
scripts/profile_resolver.sh                                     v1=9e01e6ac5f63 obj=9e01e6ac5f63
scripts/make_task.sh                                            v1=10c886d7cb2c obj=10c886d7cb2c
scripts/freeze_contract.sh                                      v1=4048a8614e86 obj=4048a8614e86
scripts/done_contract.sh                                        v1=7318a24490cf obj=7318a24490cf
fixtures/workshop_project/architecture_process_187/probe.py     v1=d72c3b1d39b6 obj=d72c3b1d39b6
fixtures/workshop_project/architecture_steward_186/pin_probe.py v1=54f528343591 obj=54f528343591
```

Реализация 226 уже в main: `95189ae0c` — предок первого родителя OBJECT `9d7e406bb` (rc 0). Сам носитель #1532 относительно main-родителя несёт только два файла (`git diff --stat 9d7e406bb 7cff7ae09`):
- `contracts/226-arch-door-profile-key.md` +5;
- `verdicts/critic/contracts-226-v2.md` +72.

`git log 9d7e406bb..7cff7ae09 -- scripts/ .githooks/ .omp/ <пробы 187/186>` пуст.

`git diff --stat 814dd8e43 7cff7ae09 -- scripts/ .githooks/ .omp/` — 12 путей, 1307+/435−. Атрибуция по `git log --no-merges 814dd8e43..7cff7ae09 -- <путь>`:

| Путь | Предметы коммитов | К 226? |
|---|---|---|
| `.omp/extensions/spawn-guard.ts` | 140 (implementer `3e5bbd76a`) | нет |
| `scripts/check_charter.sh` | 228 (implementer), owner grandfather 140/193/215 | нет |
| `scripts/check_contract_frozen.sh` | 228 | нет |
| `scripts/check_protected.sh` | 228 | нет |
| `scripts/check_zones.sh` | 228; owner grandfather 231/137/147 | нет |
| `scripts/ci_sreda_jsonschema.sh` | 231 (owner, среда CI) | нет |
| `scripts/done_contract.sh` | 231 (implementer `a575665e7`, `abc2d1cdf`, `8ae2d081f`) + `95189ae0c` (226, пересобранный, patch-id = v1) | зона 226, но изменение — только 231 |
| `scripts/lib_owner.sh` | 228 | нет |
| `scripts/lib_plan.sh` | 084 | нет |
| `scripts/run_ci_lane.sh` | 083, 231 (owner) | нет |
| `scripts/verify_antiplacebo.sh` | 231 (owner) | нет |
| `scripts/zamok_predmeta.sh` | 140, 211 | нет |

`done_contract.sh` — единственный путь зоны 226 в дельте. Все 8 добавленных строк хунка 226 (различение ошибки scope) есть в `7cff7ae09:scripts/done_contract.sh`, строки 591–594:

```
591:  _scope_rc=0
592:  arch187_scope "$ROOT" || _scope_rc=$?
593:  [ "$_scope_rc" -le 1 ] || die "$ARCH187_REFUSAL"
594:  if [ "$_scope_rc" = 0 ]; then
```

Хунк сдвинут правками 231, содержимое не тронуто. Оговорка о моей мере: первый построчный замер дал «ABSENT» для двух строк. Это ложный сигнал `grep -q` под `pipefail` (SIGPIPE у `git show`). Повтор `grep -nF` без `-q` показал все строки.

Прочие файлы зоны implementer 226 между 814 и OBJECT не менялись: `git diff --stat` по ним пуст. **Дельта реализации 226: нет.**

Семья батареи 226 после accept v1 тоже менялась. Это architect-коммит `e6a580a4b` — закрытие советов С-4/С-5 Rev226b, предок frozen 226/2. Изменения только аддитивные:
- SDACHA +12;
- `repair_checks.py` +40;
- `probe.py` +7;
- `build.py` +3;
- `source.json` +30/−2: две «−» — перенос запятой в списках `repairs`, к ним добавлены `missing-own-freeze-fail-closed` и `public-red-non-grid-failure`.

Ни одно ожидание не снято. Проверка под код не переписана: implementer семью не трогал.

## 3. Дельта текста v1→v2 и соответствие реализации

`git diff frozen/contracts/226/1:… frozen/contracts/226/2:…` — один хунк, +5/−0 (`--numstat`: `5 0`). Обязательства, критерии, зоны, класс риска и ПРОВОДКА не тронуты.

```
+ПОТРЕБИТЕЛЬ fixtures/check_check_contract_ready/: bash fixtures/check_check_contract_ready/doc_048/probe_zhivoy_vyzov_048.sh
+ПОТРЕБИТЕЛЬ fixtures/drill_contract_change/: bash scripts/verify_antiplacebo.sh --scope drill_contract_change
+ПОТРЕБИТЕЛЬ scripts/spawn_agent.sh: bash scripts/verify_antiplacebo.sh --scope spawn_agent
+ПОТРЕБИТЕЛЬ scripts/check_spec_ready.sh: bash scripts/check_spec_ready.sh . contracts/226-arch-door-profile-key.md
+замер: `cat scripts/consumers.d/*.tsv | wc -l` = 6 census scripts/consumers.d/*.tsv
```

Своей мерой — Python-подсчёт `\n` по `git show 7cff7ae09:<tsv>` для каждого `*.tsv` из `git ls-tree`, а не `cat | wc -l`: `LINES 6`. Пары писатель→потребитель:
- `done_contract.sh→check_spec_ready.sh`;
- `freeze_contract.sh→fixtures/check_check_contract_ready/`;
- `freeze_contract.sh→fixtures/drill_contract_change/`;
- `freeze_contract.sh→spawn_agent.sh`;
- `lib_registry.sh→check_spec_ready.sh`;
- `lib_registry.sh→spawn_agent.sh`.

Писатели зоны 226 — `done_contract.sh` и `freeze_contract.sh`. Их потребители — ровно четыре ПОТРЕБИТЕЛЬ-строки. `lib_registry.sh` вне зоны 226. Все пути-цели существуют на OBJECT (`git cat-file -e` rc 0).

Реализация строкам соответствует. Все команды запущены на OBJECT:

```
bash fixtures/check_check_contract_ready/doc_048/probe_zhivoy_vyzov_048.sh   → 7× ok, «ветви all зелены», RC=0
bash scripts/verify_antiplacebo.sh --scope drill_contract_change            → фикстур 1, красным повтором 1, RC=0
bash scripts/verify_antiplacebo.sh --scope spawn_agent                      → фикстур 2, красным повтором 2, RC=0
bash scripts/check_spec_ready.sh . contracts/226-arch-door-profile-key.md   → OK, RC=0
bash scripts/check_consumers.sh . contracts/226-arch-door-profile-key.md    → RC=0
bash scripts/check_provodka.sh . contracts/226-arch-door-profile-key.md     → RC=0
bash scripts/gen_ci_steps.sh --check                                        → RC=0
```

Селектор читает ключ из профиля, а не из зашивки. В `7cff7ae09:scripts/check_architecture_contract.sh` полный resolver идёт до чтения листа (`:146-150`, отказ `ARCH_PROFILE`, rc 2 scope). Затем `profile_get "$repo" hooks.archBrief false` (`:153`). `grep Complior` по файлу пуст.

В `check_architecture_pin.sh` адрес продукта — `PRODUCT_REPO="$ARCH187_PRODUCT_REPO"` из того же шва (`:58-62`). При пустом адресе — `ARCH_PROFILE_REQUIRED: hooks.archBrief` до gh. Из env адрес не читается. Единственный `Complior` — `ARCH_REPO` по умолчанию `a3ka/CompliorOS-architecture` (`:45`); инвариант 4 его сохраняет, `Complior-back` нет.

## 4. Батареи и двери формы на OBJECT (сырой rc)

```
$ bash …/red_arch_door_profile_key_226.sh --model       KLETKI 954 KRASNYH 0 SVJAZI 0 ZHIVYH 0                       @@ RC=0 SEC=128
$ bash …/red_arch_door_profile_key_226.sh --stabs       CAUGHT_REPAIR Y3 public-red-non-grid-failure
                                                        REPAIR_CONTROLS 14 / REPAIR_STABY 2 SVJAZI 2 ZHIVYH 0
                                                        KLETKI 954 KRASNYH 0 SVJAZI 79 ZHIVYH 0                      @@ RC=0 SEC=274
$ bash …/red_arch_door_profile_key_226.sh --sintaksis   SINTAKSIS 68 SHELLCHECK_DIFFERENTIAL 6 BASELINE_DIAGNOSTICS 30 @@ RC=0 SEC=9
$ bash …/red_arch_door_profile_key_226.sh --repo .      KLETKI 954 KRASNYH 0 SVJAZI 0 ZHIVYH 0                       @@ RC=0 SEC=134
$ bash …/red_arch_door_profile_key_226.sh --repo . (повтор, счёт своей мерой: Counter по первому слову строк stdout)
                                                        OWN_COUNT GREEN 954 RED 0 LINES 980                          @@ RC=0
$ python3 -B …/arch_door_profile_key_226/context.py     FROZEN 209 BLOBS 208 OVERLAPS 113 MISSING 0; LATE_FROZEN 19  @@ RC=0
$ SDACHA_TIMEOUT_SEK=1200 SDACHA_BUDZHET_SEK=2400 bash scripts/check_sdacha.sh . contracts/226-arch-door-profile-key.md --run
СДАЧА: лист зелёный (двери=17 карта=17/17 дельта=16)                                                                @@ RC=0 SEC=2122
$ SDACHA_TIMEOUT_SEK=1200 SDACHA_BUDZHET_SEK=2400 bash scripts/pre_critic.sh --repo . contracts/226-arch-door-profile-key.md
  ok   гейт предпосылок: PREDPOSYLKI_OK secrets=0 variables=0 environments=0 settings=2
  ok   гейт трека:
  ok   дверь архитектуры 187а: ARCH_187A_SKIP: проект не в режиме 187а (repoId/пин модели)
  ok   модель угроз красна
  ok   потолки красны
  ok   проводка красна
  ok   сдаточный лист красен
КРИТИК: дверь зелёная                                                                                              @@ RC=0 SEC=1604
```

Первый прогон `pre_critic` шёл в одной очереди после `check_sdacha`. Его убил часовой лимит моей очереди на шаге «сдаточный лист», rc не получен. Повтор изолированно — выше, rc 0. `git status --porcelain` worktree OBJECT до и после: 0 строк.

Числа своей мерой:
- `REPAIR_CONTROLS 14` = `source.json` `repairs`: context 5 + status 9.
- `REPAIR_STABY 2` = `repair_bindings` X4 и Y3. Обе мутации, живые в вызове 2 Rev226b, теперь пойманы, ZHIVYH 0.
- OVERLAPS 116 (v1) → 113 объяснены поштучно списком LATE_FROZEN. Новые поздние версии 201/2 (`probe.py`, `done_contract.sh`) и 224/2 (`done_contract.sh`) — ровно −3. Остальные новые LATE_FROZEN (229/231/234/235/236) — новые номера, которых в выборке v1 не было.

## Карта классов

К-01: чисто — patch-id 8 файлов + make_task-комментарии равны v1; дельта scripts/.githooks/.omp атрибутирована, 226 в ней нет; check_sdacha --run rc 0
К-02: н/п — дельта v1→v2 не меняет источники, R-слова и предмет
К-03: чисто — frozen 226/2 предок OBJECT (rc 0); context.py rc 0, OVERLAPS 113 MISSING 0
К-04: чисто — зоны не тронуты (diff v1→v2 +5/−0); check_consumers rc 0; хунк 226 в done_contract.sh цел (стр. 591–594)
К-05: чисто — W --model rc 0, KLETKI 954 KRASNYH 0
К-06: н/п — дельта v1→v2 не меняет обработку отказа среды; GridFailure/Y3 закреплён --stabs (CAUGHT_REPAIR Y3)
К-07: чисто — W --repo . rc 0 на OBJECT; четыре ПОТРЕБИТЕЛЬ-команды rc 0
К-08: чисто — W --stabs rc 0, SVJAZI 79 ZHIVYH 0, REPAIR_STABY 2 ZHIVYH 0
К-09: н/п — дельта v1→v2 не меняет оракул и конформные входы
К-10: чисто — пробы потребителей предъявляют красные повторы (drill 1, spawn 2) и ветви отказа 048
К-11: н/п — дельта v1→v2 не меняет независимого свидетеля батареи
К-12: чисто — W --sintaksis rc 0 на пинованном shellcheck 0.11.0
К-13: н/п — новых секретов и сетевых разрешений нет
К-14: н/п — дельта v1→v2 не вводит запрещающий предикат
К-15: чисто — свой счёт GREEN 954 RED 0; census consumers.d 6 строк (Python по git-объектам); REPAIR 5+9=14
К-16: н/п — класс риска и модель угроз не изменены
К-17: н/п — станционный предмет, продуктовую модель не меняет

## Советы и наблюдения (не блокируют)

- **Н-1 (наблюдение, CI).** Check-runs на `7cff7ae09` (`gh api …/commits/7cff7ae09…/check-runs`):
  - красные: `ci` l1, l2, l6; `obshchij`; `vorota`.
  - 226 здесь ни при чём. Шаг `check:arch-door-profile-key-226-family-selftest` в l2 прошёл: `KLETKI 954 STABY 61 SVJAZI 79 … REPAIR_STABY 2 SVJAZI 2 SINTAKSIS 68 …`, `замер: … 252`, отказа ключа нет.
  - Красноту дают чужие ключи:
    - l1 — `check:sharing-family-selftest`;
    - l2 — `check:precision-family-selftest` (`реестр заморозок не читается: missing-remote`);
    - l6 — `check:precision-battery`;
    - `obshchij` — `fail-family-selftest`/`fail-real` rc 127, `missing-remote`;
    - `vorota` — «код в main только через PR … нет зелёного тяжёл…».
  - Состояние CI для done-двери — забота orchestrator. Предмету 226 это не находка.
- **Н-2 (наблюдение, census).** `context.py` выбирает высшую версию frozen. Когда старшая версия уже ранее пересекавшегося номера заморожена после 226/1 (201/2, 224/2), пересечение уходит в LATE_FROZEN. Предковая версия (201/1, 224/1) при этом в OVERLAPS не учитывается. [INFERENCE по выводу, код census не перечитывал.] На OBJECT вреда нет: ПЕРЕСЕЧЕНИЕ-строки 201 и 224 в контракте есть, MISSING 0.
- Остаток C-3 (межрепозиторная доставка `hooks.archBrief` в профиль backend и живая проба `ARCH_COMPONENT_NET`) — без изменений с v1. Это условие cutover, ловцы — reviewer/orchestrator. Репозиторным блоком этого вызова не является.

## Остатки (контракт 192)

- ОСТАТОК: НЕ ЗАЩИЩАЕТ-1 (санкционированный false/отсутствие листа, опечатка имени, отсутствующий lock) — не укусил. Production 226 по patch-id та же, что в v1.
- ОСТАТОК: НЕ ЗАЩИЩАЕТ-2 (подмена установки/TOCTOU профиля) — не укусил. Дельта v1→v2 механизма чтения не касается.
- ОСТАТОК: НЕ ЗАЩИЩАЕТ-3 (содержание брифа/модели, inherited shellcheck) — не укусил. `--sintaksis` rc 0, BASELINE_DIAGNOSTICS 30 без новых.

## Норма 050

Новых артефактов дельта v1→v2 не вводит. Добавлены пять строк контракта: четыре ПОТРЕБИТЕЛЬ и census. Ответы:
- (1) свойство — реестр потребителей писателей зоны (`scripts/consumers.d`);
- (2) состояния нет;
- (3) при новом потребителе меняются вместе tsv и строка контракта — число не выросло;
- (4) интерфейса нет;
- (5) потребитель — `check_consumers`/`check_spec_ready`.

ESSENTIAL. Ремонт семьи `e6a580a4b` (`REPAIR_BINDINGS`, ветка `--stabs` → `repair_checks.py --stabs`):
- (1) советы С-4/С-5 Rev226b, К-04/К-06;
- (2) состояние видно в выводе (`REPAIR_STABY`, `CAUGHT_REPAIR`);
- (3) 2 файла — `repair_checks.py` и `source.json`, сверку держит `REPAIR_BINDINGS_DRIFT`;
- (4) интерфейс не расширен, флагов не добавлено;
- (5) потребитель — `W --stabs` в CI-шаге 226.

ESSENTIAL.

## Сверки

- СВЕРКА-АРХИТЕКТУРЫ: н/п. Контракт: «АРХИТЕКТУРА: н/п — станционные двери, продуктовую модель не меняем». Дельта v1→v2 не трогает:
  - размещение, зависимости, писателей и операции;
  - `bindings.json`;
  - модель (уровень diff модели — нет).

  Долг не расширен.
- СВЕРКА-СТАНДАРТОВ: н/п. `AGENTS.md` станции не объявляет `docs/ARCHITECTURE.md`/`docs/CODING-STANDARDS.md`.
- Режим проекта 996: sourceCanon не объявлен. Мобильного экрана нет.
- ПРОВОДКА (038): каналы не изменены (guard = `check_architecture_contract.sh`, `check_architecture_pin.sh`), `check_provodka` rc 0, `gen_ci_steps --check` rc 0.

## Среда записи вердикта (контракт 206, Н-85)

Сессия судьи непиннованная (`worktree:null`). path-guard отказывает любой write в собственную копию:

```
write <копия>/verdicts/review/contracts-226-impl-v2.md →
запись в чекаут из непиннованной сессии запрещена — Н-85/А-122: путь …/m/verdicts/review/contracts-226-impl-v2.md не в null-allowlist (/tmp/dev-harness-verify/**, artifact://)
```

Тот же отказ получили `<копия>/tmp/run226a.sh` и `agent://Main`. Допустимая форма (абсолютный путь внутри своей копии) отказана повторно. Поэтому файл вердикта лежит в разрешённом scratch: `/tmp/dev-harness-verify/rev226c/contracts-226-impl-v2.md`. Коммит в `wip/226/reviewer` и `pre_judge verdict` из этой сессии невозможны. Материализацию передаю оркестратору: файл копируется как есть, затем `pre_judge.sh verdict` и коммит под `reviewer`. Страж не обходился.
