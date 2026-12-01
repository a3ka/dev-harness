FAIL
OBJECT=673d0de37f2c686fbf868884cb2b9d1d681a294f
СУД: (репо=dev-harness; предмет=218; фаза=impl-v4; роль=reviewer; вызов=SANKCIJA (дельта-суд CI-проводки), m3400 2026-12-01T17:17:52Z; модель-план=config/agent_models.json roles.reviewer=audit → tiers.audit.model=@opus, fallback @gpt-sol; сессия=Reviewer218d; предыдущий=accept (impl-v3, Reviewer218c, OBJECT f3348b1e3))

# Вердикт reviewer по CI-дельте 218 (orchestrator): батарея 083 перенесена из obshchij в lane-ключ

**Итог: FAIL, один блок — Б-1.**

Причина 218 дельта устраняет. CI на OBJECT зелёный. Проверка 083 не ослаблена: те же команда и клетки, событие снимается только по существующей маске.

Но дельта отключает guard done-контракта 083 по механическому барьеру проводки 038. Это уже измеренный в дереве прецедент (`.review/2026-10-09-02.md` Б-3). Есть однострочная форма в той же зоне, которая проходит все те же строки.

Блок узкий, исправление указано ниже. Дельта в остальном конформна.

## Среда

- pwd: `/home/harness/.local/state/dev-harness-sessions/32bcfd57/zones/dev/.omp/profiles/dev/wt/t259300246/m` (собственная копия), ветка `wip/218/reviewer`.
- Одноразовый SSH-клон — `.rv218d/clone` внутри копии: `git clone ssh://git@github.com/a3ka/dev-harness.git`, затем `git fetch origin wip/218/ci/orchestrator main`. Получено: `origin/main=14c6d1d82`, `FETCH_HEAD=673d0de37`, `git checkout --detach 673d0de37`.
- Мутации — в отдельном worktree `.rv218d/mut` того же клона. В коммит ничего из этого не вошло.
- TMPDIR — `.rv218d/tmp` в копии.
- Все батареи запускались под `env -u GIT_AUTHOR_NAME -u GIT_AUTHOR_EMAIL -u GIT_COMMITTER_NAME -u GIT_COMMITTER_EMAIL`, строго последовательно.
- Не запускались: 103, orch-loop, orch-peak, двери precision-gate/census/consumers/sdacha/pre_critic. Push не делал.

## A. Область

```
$ git show frozen/contracts/218/1^{commit}:contracts/218-okno-frozen-v-pr.md | grep -n '^ЗОНА'
89:ЗОНА orchestrator: registry/ci-steps.tsv registry/ci-zamery.tsv .github/workflows/ci.yml
$ git show --format='%H%n%an <%ae>%n%cn <%ce>%n%P' 673d0de37
673d0de37f2c686fbf868884cb2b9d1d681a294f
orchestrator <orchestrator@dev-harness.local>
orchestrator <orchestrator@dev-harness.local>
87cea43cd0c1cca75330c9a294bc96876ed12537
$ git diff --stat 87cea43cd 673d0de37
 .github/workflows/ci.yml | 16 +++++++---------
 registry/ci-steps.tsv    |  2 ++
 registry/ci-zamery.tsv   |  1 +
 3 files changed, 10 insertions(+), 9 deletions(-)
$ diff <(ci.yml@87cea43cd без блока BEGIN..END GENERATED) <(ci.yml@673d0de37 без блока)
216,217d215
<       - name: Сам-тесты батареи 083 (генератор + исполнение + инкрементальность)
<         run: bash fixtures/_krasnye_083.sh
```
- Вне блока JOBS изменены ровно 2 удалённые строки. Строки `needs` (`tyazhelyj-itog` и прочие) не тронуты.
- Множество ключей матрицы своей мерой: `sed BEGIN..END | grep keys: | tr ' ' '\n' | sort`.
  - Было 138 ключей, стало 139.
  - `diff` множеств → только `> check:ci-family-selftest`.
  - `uniq -d` → пусто, дублей нет.
  - `step`-ключей реестра 139, множество совпадает с матрицей (diff rc 0).
- Перераскладка по lane — продукт генератора: `bash scripts/gen_ci_steps.sh --check` на OBJECT → rc 0.
- Ключ npm: `package.json:82 "check:ci-family-selftest": "bash fixtures/_krasnye_083.sh"`.

## B. Не ослаблена ли проверка

- `fixtures/_krasnye_083.sh`, `fixtures/ci_gen_083/*` и `scripts/run_ci_lane.sh` дельтой не тронуты (diff --stat выше).
- Маска `scripts/run_ci_lane.sh:94-101` — `*-family-selftest|check:document|drill:contract-change` → `env -u GITHUB_EVENT_NAME`, прочие ключи — `bash -c` с событием.
  - `check:ci-family-selftest` попадает в маску по суффиксу, новой ветви нет.
  - legkij-шаги (`check:charter`, `check:contract-frozen`) лежат вне блока JOBS и вне маски. Событие у них сохранено.
- Ссылки на удалённый шаг: `git grep -e 'Сам-тесты батареи 083' -e '_krasnye_083' 673d0de37` в коде/CI находит только `package.json:82`, комментарий `registry/ci-steps.tsv:145` и сам скрипт. Остальное — история (.review/HANDOFF/forks/context.json). Живых ссылок на шаг obshchij нет.
- CI-лог attempt 2, джоба obshchij (142822693233) — шаги `##[group]Run`:
  ```
  actions/checkout@v4 · bash scripts/ci_klass.sh strip … · actions/setup-node@v4 · npm run check:ci-parity · TMP_ROOT=… (antiplacebo) · bash fixtures/_krasnye_087.sh
  ```
  Строк `083-батарея` — 0. Батарея 083 исполняется только в l5.

## C. Паритет, веса, потолки, 087 (OBJECT, чистый клон)

```
bash scripts/gen_ci_steps.sh --check            rc=0
npm run -s check:ci-parity                      rc=0  «workflow-команд: 18 · … · matrix-ключей: 47 · … · расхождений: 0»
bash scripts/check_ci_weights.sh                rc=0  «ok: веса по замеру: 145 ключей»
npm run -s check:ceilings                       rc=0  «потолки в порядке»
env -u GITHUB_EVENT_NAME bash fixtures/_krasnye_087.sh        rc=0  «ИТОГ 087: клеток ok=110 КРАСНО=0; стаб-пак: поймано 31/31 (subject)»
env GITHUB_EVENT_NAME=pull_request bash fixtures/_krasnye_087.sh rc=0  «ИТОГ 087: клеток ok=110 КРАСНО=0; стаб-пак: поймано 31/31 (subject)»
```
Клетки 087 «проводка ci.yml» присутствия шага 083 в obshchij не требуют: rc 0 без шага.

## D. Воспроизведение (одноразовый SSH-клон, origin/main=14c6d1d82)

```
== (i) ДО 87cea43cd, env GITHUB_EVENT_NAME=pull_request bash fixtures/_krasnye_083.sh
  FAIL И0/check_charter: предмет отсутствует: нет маркера 'incr: check_charter судит' (rc=0)
  FAIL И0б/check_charter: … ждали rc 0 + маркер '(11 коммит' + кеш=HEAD; rc=0: pr: check_charter main=14c6d1d822871aea5ff283e19df425b9ff1fe58f base=14c6…
  FAIL И1: полный режим на toy неожиданен (rc=1, ждал rc 1 + имя c4a4b0a3): fatal: 'origin' does not appear to be a git repository
  FAIL И2 / И3 / И4-1 / И4-2 / И4-3/линия / И4-3/объект / И4-4/линия / И4-4/объект / И5 / И4-5: … fatal: 'origin' does not appear to be a git repository
083-батарея: ok=129 FAIL=13
rc=1
== (ii) ПОСЛЕ 673d0de37, env GITHUB_EVENT_NAME=pull_request bash scripts/run_ci_lane.sh check:ci-family-selftest
  FAIL И0б/check_charter: … ждали rc 0 + маркер '(1 коммит' + кеш=HEAD; rc=0: incr: check_charter судит 87cea43c..673d0de3 (1 коммит)
  FAIL И0/check_zones: предмет отсутствует: нет маркера 'incr: check_zones судит' (rc=0)
  FAIL И0б/check_zones: … ждали rc 0 + маркер '(1 коммит' + кеш=HEAD; rc=0: incr: check_zones судит 87cea43c..673d0de3 (1 коммит)
083-батарея: ok=139 FAIL=3
замер: check:ci-family-selftest 149
lane: отказ ключа check:ci-family-selftest (rc=1)
== (iii) КОНТРОЛЬ main 14c6d1d82 (без 218), env -u GITHUB_EVENT_NAME bash fixtures/_krasnye_083.sh
  FAIL И0б/check_charter: … rc=0: incr: check_charter судит 2d4ea8d4..14c6d1d8 (1 коммит)
  FAIL И0/check_zones: предмет отсутствует: нет маркера 'incr: check_zones судит' (rc=0)
  FAIL И0б/check_zones: … rc=0: incr: check_zones судит 2d4ea8d4..14c6d1d8 (1 коммит)
083-батарея: ok=139 FAIL=3
```

**ДО:** 13 клеток режима PR/origin — тот же набор имён, что в CI run 46637894019 (obshchij 142609272479) и run 46670109494 attempt 1 (obshchij 142723681518); в обоих `083-батарея: ok=129 FAIL=13`, сверено через `gh api …/jobs/<id>/logs`.

**ПОСЛЕ ≡ КОНТРОЛЬ:** те же 3 имени. Клеток класса 218 (`pr:`/origin) — 0. Дельта убирает причину 218 и не добавляет своей.

**Расхождение с заданием.** Оркестратор сообщал «(i) FAIL=15» и «check_zones — timeout 60». У меня:
- (i) даёт FAIL=13 без трёх клеток среды;
- в (ii)/(iii) у check_zones rc=0, а не 124: строка И0 печатает `(rc=0)`, ветка таймаута не выбрана.

Все три клетки среды — rc 0 при верном выводе, то есть тот же класс SIGPIPE, что и в CI (раздел «CI-история»), а не таймаут.

**Моя проба на реальном выводе** (OBJECT, `bash -c 'set -uo pipefail; …'`, cache=HEAD~1):
```
rc=0 bytes=34406 after=673d0de37 head=673d0de37
predicate_false=50/50     (printf '%s' "$out" | grep -q "incr: check_charter судит .* (1 коммит")
herestring_rc=0           (grep -q … <<<"$out")
```
Синтетика, 32 324 байта, маркер в первой строке, `bash -c` под pipefail: отказ 200/200, `PIPESTATUS=141 0`, here-string rc 0.

**(iv) Мутация «вернуть удалённый шаг»** в `.rv218d/mut`: 2 строки после шага 087, не коммитилось.
```
gen_ci_steps.sh --check rc=0 · check:ci-parity rc=0 («workflow-команд: 19 … расхождений: 0») · check_ci_weights rc=0
env GITHUB_EVENT_NAME=pull_request bash fixtures/_krasnye_087.sh rc=0 «ok=110 КРАСНО=0; 31/31»
grep: ci.yml:217 run: bash fixtures/_krasnye_083.sh  +  ci.yml:280 lane l5 keys … check:ci-family-selftest
```
Дельта не пустая: мутант исполнял бы 083 дважды, в obshchij с PR-событием, то есть возвращал бы 13 красных (i). Но ни один механический барьер мутанта не ловит. Единственный ловец — живой PR-CI. Это совет С-2, не блок.

**(v) CI-доказательство** (`gh run view 46689784305` и `gh api …/attempts/N/jobs`):
```
headSha=673d0de37f2c686fbf868884cb2b9d1d681a294f conclusion=success event=pull_request run_attempt=2
attempt 1: obshchij 142793857919 success · ci (l5) 142793858325 failure
attempt 2: ci (l5) 142822692170 success · obshchij 142822693233 success; все 16 джоб success, vorota skipped
l5 attempt 2: «+ npm run check:ci-family-selftest» · «083-батарея: ok=142 FAIL=0» · «замер: check:ci-family-selftest 133»
```

## CI-история объекта: красная l5 в attempt 1 — свойство клетки 083, не дельты

Лог l5 attempt 1 (job 142793858325):
```
16:30:40 + npm run check:ci-family-selftest
16:31:50   FAIL И0б/check_charter: предмет отсутствует/лжёт: ждали rc 0 + маркер '(1 коммит' + кеш=HEAD; rc=0: incr: check_charter судит 87cea43c..673d0de3 (1 коммит)
16:33:02 083-батарея: ok=141 FAIL=1
16:33:04 lane: отказ ключа check:ci-family-selftest (rc=1)
16:33:04 замер: check:ci-family-selftest 144
```
- Режим здесь `incr:`, а не `pr:`. Значит, событие снято, и дельта сработала.
- Красна ровно `И0б/check_charter` при rc=0 и маркере в первой строке.
- Предикат `fixtures/ci_gen_083/red_ci_a_083.sh:1612` стоит под `set -uo pipefail` (`:167`) в форме `printf '%s' "$out" | grep -q …`. Тот же файл в `:408-409` сам называет эту форму «ложное красное (А-373)» и лечит here-string.
- Моя проба выше воспроизводит: rc 0, кеш == HEAD, маркер есть, а конвейер ложен.
- На родителе в PR-режиме красны ДРУГИЕ клетки — 13 клеток `pr:`/origin (раздел D(i)).

Вывод: это свойство клетки 083 (класс Н-214/А-111/А-373). Ни дельта, ни production 218 к нему отношения не имеют. Клетку не правил. Записано остатком О-1.

## Находки (формат reslop; отдельный файл `.review/` не создан — задание: «Коммит — только вердикт»)

---
status: ready
---

- [ ] **Б-1** (orchestrator; К-03 чужие frozen-обязательства, ПРОВОДКА 038 контракта 083; БЛОК).
  - Дельта удаляет единственную строку, где guard done-контракта 083 подключён литерально: шаг obshchij `run: bash fixtures/_krasnye_083.sh`.
  - Взамен появляется строка реестра с командой-посредником `npm run check:ci-family-selftest`. Барьер `scripts/check_provodka.sh` (`guard_is_wired`, `:396-485`) ищет basename guard-а словом в `.githooks/`, `.github/workflows/*.yml` и командах `registry/ci-steps.tsv`. Через `package.json` он не разыменовывает.
  - Мера:
    ```
    $ bash scripts/check_provodka.sh . contracts/083-ci-a-parallelnye-dzhoby-generator-shagov.md
    @87cea43cd: rc=0
    @673d0de37: rc=1  «проводка: guard не подключён: fixtures/_krasnye_083.sh не вызывается в .githooks/ или .github/workflows/»
    ```
  - Фрагмент: `registry/ci-steps.tsv:146` `step	check:ci-family-selftest	92	npm run check:ci-family-selftest` вместе с удалёнными строками `ci.yml:216-217`.
  - Недостающее свойство: guard 083 (`contracts/083…:468 guard=fixtures/_krasnye_083.sh`; ПРОВОДКА-ЭНФОРСМЕНТ `:470` — «подключение прямым ci-шагом `bash fixtures/_krasnye_083.sh`») подключён по мере 038.
  - Достижимое состояние: `done_contract.sh` шаг 6 (`:782-790`) на 083 отказывает. Ровно туда ведёт v+1 083, которую предлагает остаток О-1.
  - Это тот же класс, что и Б-3 `.review/2026-10-09-02.md:41-48` (та же команда, база rc 0, субъект rc 1).
  - Более простая форма, проверенная живьём в `.rv218d/mut`: `registry/ci-steps.tsv:146` → `step	check:ci-family-selftest	92	bash fixtures/_krasnye_083.sh`. Ключ, вес, маска и блок JOBS прежние, ci.yml не меняется.
    ```
    check_provodka 083 rc=0 · gen_ci_steps --check rc=0 · check:ci-parity rc=0 «расхождений: 0» · check_ci_weights rc=0 «145 ключей»
    check:ceilings rc=0 · env GITHUB_EVENT_NAME=pull_request bash fixtures/_krasnye_087.sh rc=0 «ok=110 КРАСНО=0; 31/31»
    ```
  - Прецедент формы — не менее 10 ключей package.json с `bash`-командой в реестре, например `check:ops-server-family-selftest`, `check:watchdog-082-family-selftest`.
  - Комментарий `:145` («команда — существующий npm-…») — поправить вместе.

## Остатки и советы (не блок)

- **О-1** (architect/owner; остаток клетки 083, а не дельты, m3400). `И0/И0б` для check_charter и check_zones (`red_ci_a_083.sh:1585`, `:1612`): `printf | grep -q` под pipefail даёт ложный красный на выводе ≥ ~14 КБ.
  - CI: l5 attempt 1 run 46689784305.
  - Станция: 3 клетки в (ii)/(iii), моя проба 50/50.
  - Форма лечения уже есть в том же файле (`:408-410`, here-string). Это v+1 083 — решение владельца. При этом v+1 упрётся в Б-1, если Б-1 не закрыть.
- **О-2** (orchestrator; остаток 218 до done). Самотест 218 в CI не подключён.
  - `package.json` и `registry/ci-steps.tsv` не несут `okno-frozen`.
  - `bash scripts/check_provodka.sh . contracts/218-okno-frozen-v-pr.md` @OBJECT → rc 1 «guard не подключён: fixtures/workshop_project/okno_frozen_v_pr_218/red_okno_frozen_v_pr_218.sh». Это ожидаемо по ПРОВОДКА-ЭНФОРСМЕНТ 218 («полный done-гейт — после CI-подключения»).
  - Дубля ключа в матрице нет (раздел A).
- **С-1** (orchestrator; веса). Вес/замер 92 с взят из шага obshchij. В lane ключ занял 144 с (attempt 1), 133 с (attempt 2), 149 с на станции. `check_ci_weights` зелёный только потому, что `ci-zamery.tsv` несёт те же 92. LPT-раскладка l5 недооценивает ключ примерно в 1,5 раза. Обновить замер по lane-измерению.
- **С-2** (architect 083/087; совет). Возврат удалённого шага (мутация iv) не ловит ни один барьер: parity, gen --check, weights, 087 — все rc 0. Двойное исполнение 083 и PR-красное ловит только живой CI. Клетка «батарея семьи не исполняется в obshchij при наличии lane-ключа» — кандидат v+1 087.

## Остатки контракта 218 (192)

- ОСТАТОК: НЗ-1 (подмена origin/CI-event/PATH) — не укусил. Дельта меняет только место исполнения self-test-а внутри существующей маски снятия события. legkij-проверки (`check:charter`, `check:contract-frozen`) по-прежнему видят `GITHUB_EVENT_NAME=pull_request`: строки вне блока JOBS не тронуты, раздел A.
- ОСТАТОК: НЗ-2 (асимптотика) — не укусил. Production 218 дельтой не меняется.
- ОСТАТОК: НЗ-3 (публикация/предполёт/Д4, ловцы 200/210/217/083/992/071) — не укусил. Ловец 083 остаётся в CI с прежней командой и клетками (l5, `ok=142 FAIL=0`). Его надёжность ограничена О-1, а его проводка по 038 — Б-1.

## ПРОВОДКА (038) и паразитная сложность (050)

ПРОВОДКА: guard 083 по барьеру 038 отключён — Б-1. Канал 218 не тронут, остаток О-2.

050 — по каждому артефакту дельты:
1. `registry/ci-steps.tsv:145-146` (комментарий и строка `step`).
   - (1) Свойство: И1 218 (окно PR по событию) × приёмка 083 `bash fixtures/_krasnye_083.sh` rc 0 в CI.
   - (2) Состояние явное: ключ, вес и команда в строке.
   - (3) Вместе меняются реестр, ci-zamery и порождённый ci.yml — как у любого ключа, число файлов не выросло.
   - (4) Интерфейс прежний, ключ lane.
   - (5) Потребитель — lane l5 и `check:ci-parity`.
   - ESSENTIAL. Но форма `npm run …` против `bash fixtures/_krasnye_083.sh` — ACCIDENTAL-посредник, ломающий 038: Б-1 с фрагментом, свойством и простой формой.
2. `registry/ci-zamery.tsv:148`.
   - (1) Свойство: веса 083 (check_ci_weights).
   - (2) Состояние явное.
   - (3) Пара с реестром, как и прежде.
   - (4) Интерфейс не меняется.
   - (5) Потребитель — `check_ci_weights.sh`.
   - ESSENTIAL. Значение — совет С-1.
3. `.github/workflows/ci.yml`: блок JOBS порождён генератором (`--check` rc 0), удалены 2 строки шага.
   - (1) Свойство: тот же сдвиг исполнения.
   - (2) Нового состояния нет.
   - (3) Число файлов не выросло.
   - (4) Интерфейс не меняется.
   - (5) Потребитель — CI.
   - ESSENTIAL.

СВЕРКА-СТАНДАРТОВ: `docs/ARCHITECTURE.md` и `docs/CODING-STANDARDS.md` в станции отсутствуют (glob: Path not found), AGENTS.md станции их не объявляет — сверять не с чем.

СВЕРКА-АРХИТЕКТУРЫ: контракт 218 — «АРХИТЕКТУРА: не применимо» (ремонт станционного guard, модели 188 нет).
- Размещение: CI-проводка в ЗОНЕ orchestrator.
- Новых зависимостей и писателей нет, `bindings.json` не затронут.
- Долг не расширен, кроме Б-1 (отключение guard 083 по 038). Уровня diff модели нет.

## Дверь карты (замер, путь не правился)

- `bash scripts/check_verdict_karta.sh . verdicts/review/contracts-218-impl-v4.md` → rc 1 «ОТКАЗ: путь вердикта вне грамматики verdicts/critic/…: verdicts/review/contracts-218-impl-v4.md». Это отказ по пути: путь задан ЗОНОЙ reviewer (frozen 218 `:92`) и заданием. Диагноз среды для оркестратора — тот же, что в impl-v3.
- Текст карты проверен той же грамматикой: `source scripts/lib_karta_sdachi.sh; karta_stroki` → rc 0, 17 строк (12 «чисто», 1 «блок», 4 «н/п»).
- `bash scripts/pre_judge.sh verdict --repo <копия> --file <абс. путь вердикта>` → rc 0, `VERDICT_BRANCH=wip/218/reviewer`.

## Карта классов
К-01: чисто — gen_ci_steps.sh --check rc 0, npm run check:ci-parity rc 0, check_ci_weights.sh rc 0, npm run check:ceilings rc 0, _krasnye_087.sh rc 0 с событием и без на OBJECT в чистом клоне.
К-02: чисто — вход: задание Reviewer218d (SANKCIJA m3400, m3386 (A)), frozen/contracts/218/1 ЗОНА orchestrator :89, ПРОВОДКА :194-197.
К-03: блок — Б-1 guard done-контракта 083 отключён по барьеру 038 (check_provodka 083 rc 0 → rc 1).
К-04: чисто — git diff --stat 87cea43cd 673d0de37: три файла ЗОНЫ orchestrator; author==committer orchestrator; вне JOBS только 2 удалённые строки.
К-05: чисто — каждый пункт A–D — команда с rc и сырым выводом выше.
К-06: н/п — дельта не вводит путей отказа среды; rc 2 не меняется.
К-07: чисто — CI run 46689784305 attempt 2 l5 «083-батарея: ok=142 FAIL=0», conclusion success; станция (ii) = контроль main (iii), ok=139 FAIL=3.
К-08: чисто — ДО (i) 13 клеток pr:/origin, ПОСЛЕ (ii) 0 таких; мутант (iv) механикой не ловится — совет С-2.
К-09: чисто — входы: 087 с GITHUB_EVENT_NAME=pull_request и без; lane-ключ с событием; база main без 218; родитель с прямым шагом.
К-10: чисто — сравнивались имена FAIL-клеток, счёт ok/FAIL, rc, шаги ##[group]Run джоб CI, а не итоговая строка.
К-11: чисто — свидетель вне субъекта: логи GitHub Actions (gh api jobs/<id>/logs) runs 46637894019, 46670109494, 46689784305 и одноразовый SSH-клон.
К-12: н/п — дельта не вводит оракул формата.
К-13: н/п — секреты не предмет дельты.
К-14: чисто — честный эквивалент (реестр с bash fixtures/_krasnye_083.sh) зелёный: provodka 083, gen --check, parity, weights, ceilings, 087 rc 0.
К-15: чисто — числа своей мерой: ключей 138 → 139, diff множеств = +check:ci-family-selftest, дублей 0, step-строк 139; FAIL 13/3/3 из вывода, проба 50/50.
К-16: чисто — класс рисковый; НЗ-1/НЗ-2/НЗ-3 сверены, не укусили; событие у legkij сохранено.
К-17: н/п — архитектурная модель 188 контрактом 218 не объявлена.
