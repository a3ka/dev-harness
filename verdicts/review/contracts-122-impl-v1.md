FAIL
OBJECT=877c6c339bb92e2f6ba10da10e6ef2d88077e3bd
СУД: репо=dev-harness; предмет=122; фаза=impl-v1; роль=reviewer; вызов=1 (полный); модель-план=audit → @opus (фолбэк @gpt-sol), config/agent_models.json .roles.reviewer/.tiers.audit; модель-факт=anthropic/claude-opus-5-5; сессия=Reviewer122; предыдущий=Adversary122c accept (вердикт-коммит 15ed79eb0, wip/122/adversary); исключение=нет. Архивная строка трассы моделей — не назначение; факт сверяется с назначением реестра audit=@opus.

# 122 v7 — суд реализации command-witness, reviewer, вызов 1

Кандидат: OBJECT 877c6c339 (PR #1559, ветка wip/int-122/orchestrator-b). Это merge двух коммитов поверх 27cfc28ae: Implementer122 8d2b3c4a6 и Architect122L 02fa05bb8. Контракт `contracts/122-ci-proekta.md` на OBJECT совпадает с `frozen/contracts/122/7`: `git diff --stat frozen/contracts/122/7 877c6c339 -- contracts/122-ci-proekta.md fixtures/workshop_project/ci_proekta_122/` даёт только `sdacha_122.md | 6 ++++--`. Файл вердикта заменяет на HEAD прежний `contracts-122-impl-v1.md` круга 1 frozen/122/2 (Rev122, bf5336c47; в истории он сохранён). Имя задано заданием.

Итог: **FAIL по одной блокирующей находке Б-1.** Ключи command-witness без `--witness-plan` (или с пустым значением) молча уходят в старую ветвь Г2: rc 0 и `CIPREFLIGHT_OK`. Контракт v7 требует rc 2, а база на том же входе даёт rc 2. Остальная семантика v7 реализована по тексту. Батареи 122 и регресс зелёные, `pre_critic` и `check_provodka` дают rc 0. `check_sdacha --run` у меня rc 1: бюджет листа 900 исчерпан под нагрузкой на повторном `--stabs`. Это остаток среды и листа (С-9), не production. Найдено восемь адресных дыр батареи (пять мои, три адверсария): это ОСТАТОК architect, не FAIL, потому что честный production на каждой отказывает именованно (проверено своей пробой). Находки в формате reslop — `.review/2026-12-02-01.md` (status: ready).

Среда: изолированная копия `/home/harness/.local/state/dev-harness-sessions/32bcfd57/zones/dev/.omp/profiles/dev/wt/tc72a4ea55/m`. Батареи и мутации шли в одноразовом SSH-клоне внутри неё (`.rv122-scratch/clone`), по одной:
- `git clone ssh://git@github.com/a3ka/dev-harness.git`;
- `git fetch origin wip/int-122/orchestrator-b main wip/122/adversary`;
- `git checkout --detach 877c6c339…`;
- `origin/main` = b2f1d380c.

База дельты — `git worktree add` на 27cfc28ae в том же scratch.

## Блок

### Б-1 (implementer; клетка — architect). Witness-вызов без `--witness-plan` → rc 0 `CIPREFLIGHT_OK`

- **Обязательства v7.**
  - «RESULT и границы свидетельства», последний абзац: «Ошибка вызова/неизвестный ключ/нет обязательного аргумента и witness-tool-unavailable дают rc2».
  - Там же: «`CIPREFLIGHT_OK` в этой ветви запрещён».
  - Вступление v7: «Старый CLI, маркеры и отказы Г2 сохраняются».
- **Фрагмент.** `scripts/ci_preflight.sh:85-88` принимает четыре новых ключа в общем разборе. `:103` `if [ -n "$PLAN" ]` включает ветвь v7 только при непустом PLAN. Иначе управление идёт в `:520` (старая Г2), а `BASE/HEAD/EVIDENCE` отбрасываются без следа.
- **Репро** (мир: `git init`, `.github/workflows/ci.yml` = один job, `steps: [{run: "true"}]`, один коммит; BASE/HEAD заведомо ложные):
  ```
  bash scripts/ci_preflight.sh --repo $S/r --workflow .github/workflows/ci.yml --base 000…0 --head 111…1 --evidence $S/out
  CIPREFLIGHT_OK jobs=1 station=0
  rc_object_no_plan=0 out_exists=no
  bash scripts/ci_preflight.sh --repo $S/r --workflow .github/workflows/ci.yml --witness-plan '' --base 000…0 --head 111…1 --evidence $S/out
  CIPREFLIGHT_OK jobs=1 station=0
  rc_object_empty_plan=0 out_exists=no
  # тот же вход, scripts/ci_preflight.sh из 27cfc28ae:
  preflight ОТКАЗ: неизвестный ключ: --base
  rc_basetree_no_plan=2
  ```
  Исполняемая модель (`RV_MODEL=1`, `witness_model.py`) на witness-мире без `--witness-plan`: rc 2, `witness_model.py: error: the following arguments are required: --witness-plan`.
- **Противоречие.**
  - По старой грамматике это «неизвестный ключ» (rc 2, как на базе). По новой — «нет обязательного аргумента» (rc 2, как в модели). Production даёт rc 0 и маркер успеха другой ветви, а HEAD/BASE не сверяет вовсе.
  - Достижимо одной пустой переменной в `--witness-plan "$PLAN"`. Цепочка `&&` по rc 0 пропускает такой вызов как успех.
  - Батарея этого не видит: все клетки WITNESS122 передают `--witness-plan` (`witness_probe.py observe`), а ROOTS122/74 не передают witness-ключей.
- **Не FAIL-часть.** Остальное поведение CLI (rc 2 на отсутствие BASE/HEAD/OUT при PLAN, rc 2 на `--job` с PLAN) соответствует.

## Проверки (сырой вывод, свои прогоны)

A. **Область и атомарность.**
- `git log --no-merges --format='%h %an|%cn %s' 27cfc28ae..877c6c339` →
  - `02fa05bb8 architect|architect 122: актуализировать repo-двери листа…`;
  - `8d2b3c4a6 implementer|implementer implementer: 122 v7 — ветвь command-witness…`.
- E-mail автора и коммиттера совпадают (`implementer@` / `architect@dev-harness.local`).
- `git show --numstat`:
  - 8d2b3c4a6 → `449 4 scripts/ci_preflight.sh` (ЗОНА implementer);
  - 02fa05bb8 → `4 2 fixtures/workshop_project/ci_proekta_122/sdacha_122.md` (ЗОНА architect).
- Своя мера: `git diff 27cfc28ae 877c6c339 -- scripts/ci_preflight.sh | grep -c '^-[^-]'` → 4. Это ровно четыре строки разбора ключей, выровненные заново. Хунков три: шапка-комментарий, разбор ключей, вставка блока `if [ -n "$PLAN" ] … fi` перед прежним `exec python3`. Тело прежней Г2 не тронуто.
- Тесты и фикстуры автором реализации не менялись. Architect поменял только ожидания repo-дверей листа (`· 1 · 1` → `· 0 · 0`) после реализации. Это актуализация, а не подгонка: сама батарея не менялась.
- Атомарность: один коммит на автора, оба со ссылкой на 122.

B. **Красное → зелёное, батарея 122 (scratch-клон, по одной).**
- База 27cfc28ae, `red_ci_proekta_122.sh --repo . --cell w7` → rc 1, `WITNESS122 TOTAL=56 GREEN=1 RED=55`, `preflight ОТКАЗ: неизвестный ключ: --witness-plan`.
- OBJECT:

  | команда | rc | время | вывод |
  |---|---|---|---|
  | `--repo . --cell w7` | 0 | 29.9 с | `WITNESS122 TOTAL=56 GREEN=56 RED=0` |
  | `--model --cell w7` | 0 | 24.5 с | `TOTAL=56 GREEN=56 RED=0` |
  | `--model` | 0 | **51.2 с** | `ИТОГ 122 (model): клеток 74, зелёных 74, красных 0`; `ROOTS122 TOTAL=43 GREEN=43`; `WITNESS122 TOTAL=56 GREEN=56` |
  | `--stabs` | 0 | **106.0 с** | `ROOTS122 STABS=36 CAUGHT=36`; `WITNESS122 STABS=19 CAUGHT=19`; `AGGREGATE122 STABS=1 CAUGHT=1` |
  | `--repo .` | 0 | 61.0 с | `ИТОГ 122 (red): клеток 74, зелёных 74, красных 0`; `ROOTS122 TOTAL=43 GREEN=43 RED=0`; `WITNESS122 TOTAL=56 GREEN=56 RED=0` |
  | `--catalog` | 0 | — | `ROOTS122 CASES=43 STABS=36` / `WITNESS122 CASES=56 STABS=19` / `AGGREGATE122 CASES=11 STABS=1` |
  | `--sintaksis` (`VALIDATE_STD_SHELLCHECK=…/0.11.0/shellcheck`) | 0 | — | `SINTAKSIS122 PYTHON=5` |
  | `witness_probe.py --census` | 0 | — | `WITNESS122 CASES=56 STABS=19` |

- Своя мера, другая команда:
  - построчный счёт `repo.log`: 74/74 `CASE … ЗЕЛЁНАЯ`, 43 `ROOTS122 … ЗЕЛЁНАЯ`, 56 `WITNESS122 … GREEN`, 0 RED;
  - построчный счёт `stabs.log`: 36 `STAB … ПОЙМАН`, 19 `caught=True`;
  - AST `witness_probe.py`: CASES = 53 ключа + 3 из `**{… for case in OUTPUTS}` = 56, STABS = 19.
  Числа задания подтверждены.
- Н-488(2): `--stabs` один занимает 106 с, `--model` 51 с — меньше порога 300 с. Красный «бюджет листа 900» у Architect122L — нагрузка машины (load 15.5 на 16 ядрах при моём замере), не дефект `--stabs`. Это остаток с ловцом orchestrator (бюджет pre_critic), не блок.

C. **Регресс (команды `registry/ci-steps.tsv`; ключа `*-195-*` в реестре нет).**
- `check:ci-proekta-122-family-selftest` (`--model`) → rc 0, см. B.
- `red_124.sh` → rc 0, `red_124: клеток 70, зелёных 70, красных 0` (118 с).
- 196 `--stabs` → rc 0, `ИТОГ 196: rc=0 OBMANOK=34 POIMANY=34 ZHIVYH=0`.
- 197 `--stabs` → rc 0, `стабов 38, непойманных 0`.
- 207 `--repo .` → rc 0, `KLETKI=50 ZELENYE=50 KRASNYE=0`.
- `red_odin_agent_140.sh` → rc 0, `KLETKI 245 KRASNYH 0`.
- `red_predverie_172.sh` → rc 0 (4 STAB caught).
- `red_pre_judge_leak_185.sh --repo` → rc 0.
- `red_pre_judge_leak_185.sh --stabs` → rc 0.
- `process_ekrany_140.py --repo . --evidence tmp/r0191-ci` — **не выполнено судьёй: среда (UNSAFE_SESSION_ROOT)**. Ссылка на независимое свидетельство оркестратора `/tmp/dev-harness-verify/evidence-122/ekrany.log` (прочитано): `HEAD=877c6c339…`, `F0_RESULTS CHECKS=33 BAD=0`, `process_ekrany_140 rc=0`, `185 --repo rc=0`, `172 rc=0`.

D. **Двери.**
- `bash scripts/check_provodka.sh . contracts/122-ci-proekta.md` → rc 0, вывод пуст.
- `bash scripts/check_sdacha.sh . contracts/122-ci-proekta.md --run` → **rc 1** (904.8 с): `ОТКАЗ: строка 51: бюджет листа 900 исчерпан на команде: bash fixtures/workshop_project/ci_proekta_122/red_ci_proekta_122.sh --stabs`.
  - Строка 51 — карта К-08, **второй** прогон `--stabs` в листе (первый — строка 19). Строки 13–50 уложились в 900 с.
  - Первая дверь листа — сам `pre_critic` (строка 13): отдельно он шёл 738.8 с. Сумма моих одиночных замеров остальных батарейных дверей без повторов (model 51 + stabs 106 + repo 61 + w7 30 + w7-model 25) — около 270 с.
  - Load average при замере 16.4–18.0 на 16 ядрах. У Adversary122c тот же лист дал rc 0 за 764.58 с.
  - Вывод: потолок упирается в нагрузку плюс повторы команд в карте листа (строки 49–57). Сам `--stabs` — 106 с, меньше 300 с. По правилу задания (Н-488(2)) это остаток с ловцом orchestrator/architect (бюджет и повторы листа, С-9), не блок production.
- `bash scripts/pre_critic.sh --repo . contracts/122-ci-proekta.md` → rc 0 (738.8 с), `КРИТИК: дверь зелёная`. Строки «модель угроз/потолки/проводка/сдаточный лист красны» помечены `ok` — это внутренние отрицательные контроли двери.

E. **CI.**
- `gh pr view 1559` → `OPEN`, head `877c6c339bb92e2f6ba10da10e6ef2d88077e3bd`.
- `gh run list --branch wip/int-122/orchestrator-b` → `46738355243 877c6c339… completed success ci pull_request`; 17 джоб: `success=16, skipped=1`.
- `gh api …/runs/46738355243 --jq .run_attempt` → **3**. Attempts 1 и 2 — `failure`, единственная красная джоба `ci (l5, …)` (job 142968508348 и 142994882723):
  ```
  fixtures/ci_gen_083/red_ci_a_083.sh: line 1612: printf: write error: Broken pipe
    FAIL И0б/check_charter: предмет отсутствует/лжёт: ждали rc 0 + маркер '(3 коммит' + кеш=HEAD; rc=0: incr: check_charter судит 27cfc28a..877c6c33 (3 коммита)
  lane: отказ ключа check:ci-family-selftest (rc=1)
  ```
  Класс SIGPIPE Н-484 подтверждён: маркер в выводе есть, rc=0. Поправка к заданию: перезапусков было **два**, не один (С-8). На 122 не влияет: клетка 083, вне дельты.
- `bash scripts/ci_klass.sh dokaz 877c6c339…` → rc 0, `dokaz 877c6c339bb92e2f6ba10da10e6ef2d88077e3bd`.

F. **Известный остаток.** `red_potrebiteli_116_195.sh` → rc 1, `195: честных клеток 14, зелёных 13, красных: k187a-okno-187-s-probami-r0`; k187b зелена. Клетка предсуществует на базе, в `ci-steps.tsv` её нет, дельта 122 её не трогает. Остаток с ловцом — владелец семьи 195 / architect, не блок.

## Смысл реализации против текста v7 (главный вопрос)

Production-тело (`:119-518`) — это `witness_model.py`, перенесённый в heredoc. Своя мера — построчный diff нормализованных строк: 309 строк модели против 339 production. Семантически они расходятся в трёх местах:
- CLI в bash вместо argparse — отсюда Б-1;
- `declared_names` по прежней грамматике Г3 (верно: «прежний sekrety-ne-perechisleny»);
- нечитаемые schema/canon → rc 2.

Подгонки под батарею не найдено: production не узнаёт мир батареи, `grep toy|fixture|CI122_|run_backend_ci` даёт только путь к данным семьи (`:118`).

По пунктам (своя проба — `.rv122-scratch/rv_probe.py`: мир `witness_probe.world()` плюс ровно одно изменение; субъект — production, с `RV_MODEL=1` — модель):
1. **Успех/алфавит.** Успех — ровно `CIPREFLIGHT_WITNESS_OK`, rc 0 и `OUT/result.json` (клетки honest/relocated/…, своя проба honest-вариантов). На отказах result.json отсутствует. rc 1 только из алфавита v7, rc 2 — usage/tool. **Нарушение — Б-1.**
2. **Strict JSON/схема.**
   - Повтор ключа, NaN и хвост отвергаются (`strict_json`, клетки duplicate-key/nan/trailing-json).
   - Дополнительные свойства отвергаются схемой.
   - `"index": 1.0` и `"schemaVersion": 1.0` принимаются: проба float-index/float-schema-version, rc 0, в RESULT `index` = `1.0`. Модель ведёт себя так же; JSON Schema 2020-12 считает 1.0 целым. Вопрос к канону — С-1, не блок.
3. **До команд и до OUT.** Порядок: изоляция (свой `.git`, git-common-dir, alternates, чистота tracked) → origin буквально → profile_resolver (штатный, `SCRIPTS_DIR/profile_resolver.sh`) → ревизии → пути/symlink → байты/YAML → whole-source scan → OUT → покрытие → внешние источники. `out.mkdir` стоит на `:470`, после всех проверок. Свои пробы: origin-main-drift (plan.base = `--base`, origin/main другой) → rc 1 `witness-revision-mismatch`, OUT нет; alternates → rc 1 `witness-isolation-mismatch`, OUT нет.
4. **Исполнение.** run извлекаются из YAML (BaseLoader) до subprocess и исполняются `bash -e -o pipefail -c` по одному разу в `OUT/checkout`, копии R со своим `.git`. Источник после прогона неизменен (клетки сверяют байты и `show-ref`). **Совет С-4:** в копию попадают untracked/ignored файлы R (проба untracked-leak: `leaked_into_execution_copy=true`). Контракт требует только чистоты tracked.
5. **env.**
   - Ambient задаются по канону. Внешние значения кладутся только в env ребёнка, PG — через libpq env, не в argv.
   - Stdout/stderr команд сохраняются только digest-ами. Вывод наружу — маркер или одна строка причины.
   - **Совет С-5:** на `with: ''` у checkout и на `.permissions` = `null` печатается traceback (rc 1, значений нет).
   - **Вопрос С-2:** pg18 подменяет любой литерал.
6. **Station.**
   - Совпадение со станционным run только буквальное (`canon['station']`), stationReason должен совпадать.
   - Station не исполняется: `rc/evidencePath=null`.
   - `stationObligations` — все поля кроме jobs/steps/run, JSON Pointer с экранированием `~0/~1`, sha256 канонического JSON, NOT_RUN.
   - `notAuthority` берётся из канона дословно. ghaCheckout — четыре честных NOT_RUN.
7. **Прежний CLI/Г1–Г3.** Ветвь прежней Г2 не изменена (A). 74 + ROOTS122 43 зелёные на `--repo .`. legacy-token зелёная. **Исключение — Б-1:** прежний отказ «неизвестный ключ: --base» rc 2 превратился в rc 0.

**Собственные мутации production (≥3, вне STABS ROOTS122/WITNESS122)** — `.rv122-scratch/rv_mutate.py`: одна замена в `scripts/ci_preflight.sh`, затем `red_ci_proekta_122.sh --repo . --cell w7`, файл восстановлен (`git status --porcelain` пуст):
```
RVMUT workflow-arg-vs-plan rc=0 ['WITNESS122 TOTAL=56 GREEN=56 RED=0'] caught=False
RVMUT out-preexisting      rc=0 ['WITNESS122 TOTAL=56 GREEN=56 RED=0'] caught=False
RVMUT expr-in-local-run    rc=0 ['WITNESS122 TOTAL=56 GREEN=56 RED=0'] caught=False
RVMUT missing-workdir      rc=0 ['WITNESS122 TOTAL=56 GREEN=56 RED=0'] caught=False
RVMUT non-bash-shell       rc=0 ['WITNESS122 TOTAL=56 GREEN=56 RED=0'] caught=False
```
Честный production на входах-различителях:
```
RVPROBE workflow-arg-differs rc=1 'preflight ОТКАЗ: witness-isolation-mismatch' out_exists=false
RVPROBE out-preexisting      rc=1 'preflight ОТКАЗ: witness-isolation-mismatch' (OUT создан пробой заранее, result.json нет)
RVPROBE expr-in-local-run    rc=1 'preflight ОТКАЗ: witness-coverage-mismatch' out_exists=false
RVPROBE missing-workdir      rc=1 'preflight ОТКАЗ: witness-isolation-mismatch' out_exists=false
RVPROBE non-bash-shell       rc=1 'preflight ОТКАЗ: witness-source-mismatch' out_exists=false
```
Это пять дыр батареи при честном production. По `judges.policy.testFinding=residual` это ОСТАТОК architect (С-3), не FAIL.

**Три мутации Adversary122c (оценка по существу).** Обязательства v7 о достижимом состоянии там есть: «refs/remotes/origin/main=base», «без alternates», «исполнение в копии sourceHead». Production каждое исполняет: мои пробы origin-main-drift и alternates дают rc 1 до OUT, сверка HEAD копии стоит в коде `:491-493`. Не хватает только клетки. Согласен: ОСТАТОК architect, не блок.

## Паразитная сложность (050)

- **Ветвь `--witness-plan` в `scripts/ci_preflight.sh` (4 ключа + heredoc).**
  - (1) Свойство: CLI v7 «CLI, формат и происхождение» и «новых production helpers нет».
  - (2) Новое состояние: OUT и копия внутри него, явные (аргумент `--evidence`, `result.json`, `step-N.json`).
  - (3) При правке свойства меняются вместе production, `witness_model.py` и `witness_probe.py`. Число не выросло: модель — канон.
  - (4) Глубина: интерфейс — 4 флага и 8 причин rc 1 v7 (плюс прежние sekrety/predposylki и rc 2 usage/tool), за ним 400 строк проверки и исполнения. Модуль глубокий.
  - (5) Потребитель: `--repo .`/`--cell w7` в листе и `--model` в CI. Грамматика `declared_names` повторена внутри файла (С-6). Вынуждено запретом helpers.
  - ESSENTIAL.
- **`sdacha_122.md` (+4/−2).** (1) Двери листа после реализации; (2) нет; (3) 1; (4) —; (5) check_sdacha. ESSENTIAL.

## Остатки (контракт 192)

Строк `К-NN` с ловцом reviewer в контракте нет. Строки «НЕ ЗАЩИЩАЕТ» с ловцом «ревью»:
- ОСТАТОК: НЗ «злонамеренный субъект, распознающий пробы батареи» (раздел «Модель угроз») — не укусил. Production не содержит узнавания мира, см. «Смысл реализации».
- ОСТАТОК: НЗ v7 «будущий GHA / неполное локальное свидетельство как весь CI» — укусил частично, С-4: копия несёт untracked/ignored файлы R. Ловец — required CI на точном HEAD (124).
- ОСТАТОК: НЗ v7 «враждебный код с доступом uid / гонка после сверки» — не укусил. В дельте нет кода, расширяющего доступ команд за копию: cwd = копия, env закрыт.

## СВЕРКА

СВЕРКА-СТАНДАРТОВ: `grep -n -E 'ARCHITECTURE|CODING-STANDARDS' AGENTS.md` → пусто. Документ архитектуры и стандарт кода не объявлены, сверка по разделам н/п.

СВЕРКА-АРХИТЕКТУРЫ:
- Размещение: production только в существующем `scripts/ci_preflight.sh`, как требует v7 «Зона».
- Зависимости: scripts → данные семьи `fixtures/workshop_project/ci_proekta_122/{witness.schema.json,witness_canon.json}` (санкционировано v7: «читает эти данные») и штатный `profile_resolver.sh`.
- Писатели: только OUT вызывающего; реестры и state не пишутся.
- Операции: новая ветвь CLI.
- `bindings.json` в дельте нет. Долг не расширен, кроме дубля грамматики (С-6).
- Diff модели L0: `tooling/checks/cli.js` в дереве отсутствует, находки L1–L3 не заводились.

## Что НЕ запускал

- `process_ekrany_140.py`: среда (UNSAFE_SESSION_ROOT), см. C.
- Батарею 103: запрет задания.
- Живую приёмку, станционные run, сеть/Docker/PG18: вне объёма v7.
