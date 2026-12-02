accept
OBJECT=9bbaf9fe76a742d9ea438fc852c4da7355bc2bb5
СУД: репо=dev-harness; предмет=122; фаза=impl-v1; роль=reviewer; вызов=2 (scoped-исправительный, после FAIL Б-1 вызова 1); модель-план=audit → @opus (фолбэк @gpt-sol), config/agent_models.json .roles.reviewer/.tiers.audit; модель-факт=anthropic/claude-opus-5-5; сессия=Reviewer122b; предыдущий=Reviewer122 FAIL (вердикт-коммит c73cc40ea, wip/122/reviewer; Б-1; остатки С-1…С-9); исключение=нет. Архивная строка трассы моделей — не назначение; факт сверяется с назначением реестра audit=@opus.

# 122 v7 — суд реализации command-witness, reviewer, вызов 2 (scoped-исправительный)

Кандидат: OBJECT 9bbaf9fe7 (PR #1559, ветка wip/int-122/orchestrator-b). Это merge-носитель: первый родитель — вердикт-коммит круга 1 c73cc40ea, второй — голова работы 2845fd1ef. Дельта к судимому в круге 1 (877c6c339) — четыре коммита:
- 8644d6f50 и ef3d18ebf (architect): клетки и замер ДО;
- 74767caa3 (implementer): production-правка;
- 2845fd1ef (architect): двери листа после правки.

Контракт на OBJECT совпадает с `frozen/contracts/122/7`: `git diff --stat frozen/contracts/122/7 9bbaf9fe7 -- contracts/122-ci-proekta.md` пуст. Файл вердикта заменяет на HEAD FAIL круга 1, тот сохранён в истории (c73cc40ea).

Итог: **accept.** Б-1 устранён по существу. Ключи command-witness без `--witness-plan` или с пустым значением теперь дают rc 2 с usage-диагностикой. `CIPREFLIGHT_OK` не печатается, OUT не создаётся и не меняется. Это проверено на 22 формах CLI (6 legacy + 16 witness, плюс `--help`), включая формы, которых нет в клетках. Вызовы без witness-ключей дают те же rc и маркеры, что на 27cfc28ae и 877c6c339 («Старый CLI, маркеры и отказы Г2 сохраняются» не нарушено). Шесть новых клеток красны на ef3d18ebf (клетки без правки) и зелены на OBJECT. Клетки после правки не менялись. Шесть собственных мутаций правки пойманы каждая своей клеткой. Батареи 122, регресс, `check_provodka`, `check_sdacha --run`, `pre_critic` и CI зелёные. Новых блоков нет. Остатки С-1…С-9 круга 1 в этот круг не входили и не изменились; добавлен один совет С-10.

Среда: изолированная копия `/home/harness/.local/state/dev-harness-sessions/32bcfd57/zones/dev/.omp/profiles/dev/wt/t5fb6dd482/m`, ветка `wip/122/reviewer` (до вердикта = OBJECT). Батареи и мутации шли в одноразовом SSH-клоне внутри неё (`.rv122b-scratch/clone`), строго по одной:
- `git clone ssh://git@github.com/a3ka/dev-harness.git`;
- `git fetch origin wip/int-122/orchestrator-b main`;
- `git checkout --detach 9bbaf9fe7…`;
- `origin/main` = b2f1d380c.

Базы — `git worktree add` в том же scratch: `base877` (877c6c339), `base27c` (27cfc28ae), `cells` (ef3d18ebf). После суда scratch удалён.

## Б-1 — устранён (объём (а))

Фрагмент правки (`git diff 877c6c339 74767caa3 -- scripts/ci_preflight.sh`, +15/−5):
- каждый из четырёх witness-ключей ставит `WITNESS_KEYS=1`, даже при пустом значении;
- вход в ветвь — `if [ -n "$PLAN" ] || [ -n "$WITNESS_KEYS" ]`;
- первая usage-проверка — `[ -n "$PLAN" ] || { … usage … exit 2; }`;
- прежняя Г2 и тело ветви v7 не тронуты.

Своя проба `.rv122b-scratch/probe_b1.sh <дерево>`. Мир круга 1: `git init`, `.github/workflows/ci.yml` = один job `steps: [{run: "true"}]`, один коммит, BASE/HEAD = `0`×40/`1`×40. Субъект — `scripts/ci_preflight.sh` указанного дерева. Сырой вывод, сжатый до rc/маркера/OUT/stderr:

| форма | OBJECT 9bbaf9fe7 | 877c6c339 | 27cfc28ae |
|---|---|---|---|
| legacy `--repo` | rc 0 `CIPREFLIGHT_OK jobs=1 station=0` | rc 0 то же | rc 0 то же |
| legacy `--workflow` | rc 0 то же | rc 0 то же | rc 0 то же |
| legacy `--workflow --job a` | rc 0 то же | rc 0 то же | rc 0 то же |
| legacy `--bogus x` | rc 2 `неизвестный ключ: --bogus` | rc 2 то же | rc 2 то же |
| legacy `--job nope` | rc 2 `несуществующая джоба: nope` | rc 2 то же | rc 2 то же |
| legacy без `--repo` | rc 2 usage Г2 | rc 2 то же | rc 2 то же |
| `--base --head --evidence`, без плана | **rc 2** usage witness, OUT нет | rc 0 `CIPREFLIGHT_OK` | rc 2 `неизвестный ключ: --base` |
| `--witness-plan ''` + три ключа | **rc 2** usage witness | rc 0 `CIPREFLIGHT_OK` | rc 2 неизв. ключ |
| только `--witness-plan ''` | **rc 2** | rc 0 `CIPREFLIGHT_OK` | rc 2 |
| только `--base` / `--head` / `--evidence` | **rc 2** ×3, OUT нет | rc 0 ×3 | rc 2 ×3 |
| `--witness-plan ' '` + три ключа | rc 1 `witness-plan-invalid`, OUT нет | rc 1 то же | rc 2 |
| повтор `--base`/`--head` без плана | **rc 2** | rc 0 `CIPREFLIGHT_OK` | rc 2 |
| ключи после `--contract x.md` | **rc 2** usage witness | rc 2 `контракт не найден` | rc 2 |
| три ключа, висячий `--witness-plan` в конце | **rc 2** | rc 0 `CIPREFLIGHT_OK` | rc 2 |
| висячий `--base` | **rc 2** | rc 0 | rc 2 |
| `--base ''` | **rc 2** | rc 0 | rc 2 |
| все четыре ключа пустые | **rc 2** | rc 0 | rc 2 |
| `--job a --base Z`, без плана | **rc 2** | rc 0 | rc 2 |
| `--witness-plan x --witness-plan ''` + ключи | **rc 2** | rc 0 | rc 2 |
| `--base` без `--workflow` и плана | **rc 2** | rc 0 | rc 2 |
| `--help` | rc 0, две usage-строки (не маркер) | rc 0 то же | rc 0, одна строка |

Во всех 16 witness-формах OBJECT stdout пуст, `CIPREFLIGHT_OK`/`CIPREFLIGHT_WITNESS_OK` нет, OUT не создан. Форма `--witness-plan ' '` — непустой путь к несуществующему плану: rc 1 `witness-plan-invalid` из алфавита v7. Так же ведёт себя исполняемая модель. Своя проба модели `.rv122b-scratch/probe_model.sh`:
```
MODEL noplan-all3         rc=2 out_exists=no :: witness_model.py: error: the following arguments are required: --witness-plan
MODEL emptyplan-all3      rc=2 out_exists=no :: witness_model.py: error: argument --witness-plan: expected a nonempty value
MODEL space-plan-all3     rc=1 out_exists=no :: preflight ОТКАЗ: witness-plan-invalid
MODEL keys-after-contract rc=2 out_exists=no :: witness_model.py: error: the following arguments are required: --witness-plan
MODEL noplan-base         rc=2 out_exists=no :: witness_model.py: error: the following arguments are required: --witness-plan, --head, --evidence
```
Production и модель согласны на всех пяти формах. Обязательство v7 «нет обязательного аргумента … дают rc2; `CIPREFLIGHT_OK` в этой ветви запрещён» исполнено.

## Старый CLI сохранён (объём (б))

Шесть legacy-форм выше дают на OBJECT тот же stdout, stderr (в пределах вывода пробы) и rc, что на обеих базах. Разница с 27cfc28ae есть только в witness-формах, и она обязательна по v7: там «неизвестный ключ», на OBJECT — usage новой ветви, rc 2 в обоих случаях. Разница в `--help` (вторая usage-строка) пришла из 8d2b3c4a6 и судилась в круге 1. Прежние когорты на `--repo .` зелёные: 74/74/0, ROOTS122 43/43/0. legacy-token входит в 62/62 WITNESS122.

## Клетки не подогнаны (объём (в))

- `git diff --stat ef3d18ebf 9bbaf9fe7 -- fixtures/ contracts/` → только `sdacha_122.md | 14 ++++++++------`. Probe/model после production-правки не менялись. Автор production (implementer) клеток не трогал. Architect в 2845fd1ef поменял только ожидания repo-дверей листа.
- Красное на ef3d18ebf (production = 877c6c339), `red_ci_proekta_122.sh --repo . --cell w7` → **rc 1**, `WITNESS122 TOTAL=62 GREEN=56 RED=6`. Красны ровно шесть новых клеток, каждая в обоих состояниях OUT, все с `rc=0 want=2, usage-produced-success-marker, missing-plan-diagnostic`:
  ```
  WITNESS122 no-plan-all-witness-keys subject_rc=0 RED absent-out:rc=0 want=2,absent-out:usage-produced-success-marker,absent-out:missing-plan-diagnostic,existing-out:rc=0 want=2,…
  (аналогично empty-plan-all-witness-keys, no-plan-base-only, no-plan-head-only, no-plan-evidence-only, empty-plan-only)
  WITNESS122 TOTAL=62 GREEN=56 RED=6
  rc=1
  ```
- Зелёное на OBJECT: тот же вызов → rc 0, `WITNESS122 TOTAL=62 GREEN=62 RED=0`.
- Стаб `missing-plan-falls-through` в `--stabs` даёт ровно 6 строк `caught=True`, по одной на каждую новую клетку, перед каждой — честный контроль. Сводный улов требует всех шести (`caught+=bool(catches) and all(catches)`).
- **Свои мутации исправления** (`.rv122b-scratch/rv_mutate.py`): одна замена в `scripts/ci_preflight.sh` scratch-клона, затем `--repo . --cell w7`, файл восстановлен, `git status --porcelain` → `CLEAN`:
  ```
  RVMUT no-witness-keys-entry  rc=1 ['WITNESS122 TOTAL=62 GREEN=56 RED=6'] caught=True red=[все 6 новых]
  RVMUT base-not-flagged       rc=1 ['WITNESS122 TOTAL=62 GREEN=61 RED=1'] caught=True red=['no-plan-base-only']
  RVMUT head-not-flagged       rc=1 ['WITNESS122 TOTAL=62 GREEN=61 RED=1'] caught=True red=['no-plan-head-only']
  RVMUT evidence-not-flagged   rc=1 ['WITNESS122 TOTAL=62 GREEN=61 RED=1'] caught=True red=['no-plan-evidence-only']
  RVMUT plan-not-flagged       rc=1 ['WITNESS122 TOTAL=62 GREEN=61 RED=1'] caught=True red=['empty-plan-only']
  RVMUT plan-check-rc1         rc=1 ['WITNESS122 TOTAL=62 GREEN=56 RED=6'] caught=True red=[все 6 новых]
  ```
  Каждая мутация краснит ровно ту клетку, которая различает удалённую операцию. Клетки адресные, а не общий «rc≠0».

## Проверки (сырой вывод, свои прогоны)

A. **Область и атомарность.**
- `git log --no-merges --format='%h %an <%ae>|%cn <%ce> %s' 877c6c339..9bbaf9fe7`:
  - `2845fd1ef architect <architect@…>|architect <architect@…>`;
  - `74767caa3 implementer <implementer@…>|implementer <implementer@…>`;
  - `ef3d18ebf architect|architect`;
  - `8644d6f50 architect|architect`;
  - `c73cc40ea reviewer|reviewer` (вердикт круга 1).

  Везде author==committer. Merge 9bbaf9fe7 — `orchestrator|orchestrator`, родители `c73cc40ea 2845fd1ef`. Разрешения конфликтов merge не несёт: `git diff --stat 2845fd1ef 9bbaf9fe7` → только `.review/2026-12-02-01.md` и `verdicts/review/contracts-122-impl-v1.md`; `git diff --stat c73cc40ea 9bbaf9fe7 -- verdicts .review` → пусто.
- Пути коммитов работы:
  - 8644d6f50 → `witness_model.py`, `witness_probe.py`;
  - ef3d18ebf, 2845fd1ef → `sdacha_122.md` (ЗОНА architect `fixtures/workshop_project/ci_proekta_122/`);
  - 74767caa3 → `scripts/ci_preflight.sh` (ЗОНА implementer).
- `git diff 877c6c339 9bbaf9fe7 --stat` → 6 файлов: `.review/2026-12-02-01.md`, `sdacha_122.md`, `witness_model.py`, `witness_probe.py`, `scripts/ci_preflight.sh`, `verdicts/review/contracts-122-impl-v1.md`. Сверх ожидаемого ничего.
- Атомарность: клетки, production и лист — отдельные коммиты, у каждого ссылка на 122/Б-1.

B. **Батарея 122 на OBJECT (scratch-клон, по одной).**

| команда | rc | время | вывод |
|---|---|---|---|
| ef3d18ebf `--repo . --cell w7` | **1** | 33.5 с | `WITNESS122 TOTAL=62 GREEN=56 RED=6` |
| `--repo . --cell w7` | 0 | 26 с | `WITNESS122 TOTAL=62 GREEN=62 RED=0` |
| `--repo .` | 0 | 61 с | `ИТОГ 122 (red): клеток 74, зелёных 74, красных 0`; `ROOTS122 TOTAL=43 GREEN=43 RED=0`; `WITNESS122 TOTAL=62 GREEN=62 RED=0` |
| `--model --cell w7` | 0 | 37 с | `WITNESS122 TOTAL=62 GREEN=62 RED=0` |
| `--model` | 0 | **52 с** | `ИТОГ 122 (model): клеток 74, зелёных 74, красных 0`; ROOTS122 43/43/0; WITNESS122 62/62/0 |
| `--stabs` | 0 | **94 с** | `ROOTS122 STABS=36 CAUGHT=36`; `WITNESS122 STABS=20 CAUGHT=20`; `AGGREGATE122 STABS=1 CAUGHT=1` |
| `--catalog` | 0 | — | `ROOTS122 CASES=43 STABS=36` / `WITNESS122 CASES=62 STABS=20` / `AGGREGATE122 CASES=11 STABS=1` |
| `--sintaksis` (`VALIDATE_STD_SHELLCHECK=…/0.11.0/shellcheck`) | 0 | — | `SINTAKSIS122 PYTHON=5` |
| `python3 …/witness_probe.py --census` | 0 | — | `WITNESS122 CASES=62 STABS=20` |
| `shellcheck -S warning scripts/ci_preflight.sh` (0.11.0) | 0 | — | пусто (на 877c6c339 тоже 0) |

Своя мера, другой командой:
- построчный счёт `obj-repo.log`: 74 строки `CASE … ЗЕЛЁНАЯ`, 43 `ROOTS122 … ЗЕЛЁНАЯ`, 62 `WITNESS122 <клетка> … GREEN`, 0 красных;
- `obj-stabs.log`: 36 `ПОЙМАН`, 25 `caught=True` (19 прежних + 6 строк нового стаба), 0 `caught=False`;
- AST `witness_probe.py` (`.rv122b-scratch/ast_count.py`, без исполнения пробы): `AST CASES=62 unique=62 PLAN_USAGE=6 STABS=20`.

Числа задания и листа подтверждены.

C. **Регресс** (команды `registry/ci-steps.tsv` и задания; `.rv122b-scratch/regress.sh`, по одной):
```
REGRESS k124      rc=0 secs=162 last=[red_124: клеток 70, зелёных 70, красных 0 …]
REGRESS k196      rc=0 secs=3   last=[ИТОГ 196: rc=0 OBMANOK=34 POIMANY=34 ZHIVYH=0]
REGRESS k197      rc=0 secs=27  last=[стабов 38, непойманных 0]
REGRESS k207      rc=0 secs=91  last=[KLETKI=50 ZELENYE=50 KRASNYE=0]
REGRESS k195      rc=1 secs=71  last=[195: честных клеток 14, зелёных 13, красных: k187a-okno-187-s-probami-r0]
REGRESS k140      rc=0 secs=67  last=[KLETKI 245 KRASNYH 0]
REGRESS k172      rc=0 secs=6   last=[STAB ignore_leak_rc caught on leak_reject with local fake]
REGRESS k185repo  rc=0 secs=2   (--repo без значения)
REGRESS k185stab  rc=0 secs=3   last=[185 STAB fallback_to_local caught]
```
- Ключ 122 — `check:ci-proekta-122-family-selftest` = `--model`, см. B. Ключа `*-195-*` в `ci-steps.tsv` нет (`grep -n 195 registry/ci-steps.tsv` → rc 1).
- k195 красна и на базе 877c6c339 тем же образом: `FAIL k187a: окно 187 несёт пробы … rc 1, ожидался 0`, `rc_base877=1`. Это предсуществующий остаток (F круга 1), не регресс.
- Потребителей `ci_preflight` вне семьи 122 в `scripts/`, `.github/` и `fixtures/` нет (grep → пусто). Смежных батарей правка не касается.
- `process_ekrany_140.py` — **не выполнено судьёй: среда** (`UNSAFE_SESSION_ROOT`, Н-85, не обходил). Ссылка на свидетельство оркестратора `/tmp/dev-harness-verify/evidence-122/ekrany.log` (прочитано): `HEAD=877c6c339…`, `F0_RESULTS CHECKS=33 BAD=0`, `process_ekrany_140 rc=0`, `185 --repo rc=0`, `172 rc=0`. Дельта 877c6c339..OBJECT не трогает ничего, кроме `ci_preflight.sh` и файлов семьи 122. Потребителей `ci_preflight` в 140/172/185 нет (grep пуст), поэтому свидетельство применимо.

D. **Двери.**
- `bash scripts/check_provodka.sh . contracts/122-ci-proekta.md` → rc 0, вывод пуст (1 с).
- `bash scripts/check_sdacha.sh . contracts/122-ci-proekta.md --run` → **rc 0**, 478 с, `СДАЧА: лист зелёный (двери=13 карта=17/17 дельта=9)`. Load average при старте 7.28, в конце 5.98 на 16 ядрах. Отдельно: `--stabs` 94 с, `--model` 52 с — оба меньше 300 с, находки по Н-488(2) нет. С-9 круга 1 на этой нагрузке не укусил; остаток сохраняется.
- `bash scripts/pre_critic.sh --repo . contracts/122-ci-proekta.md` → **rc 0**, 536 с (load 5.66 → 7.20), `КРИТИК: дверь зелёная`; 7 строк `ok`, ни одной иной (`grep -cvE '^\s+ok |КРИТИК|^\s*$'` → 0). Строки «модель угроз/потолки/проводка/сдаточный лист красны» — внутренние отрицательные контроли двери.

E. **CI.**
- `gh pr view 1559` → `OPEN`, `headRefName=wip/int-122/orchestrator-b`, `headRefOid=9bbaf9fe76a742d9ea438fc852c4da7355bc2bb5`.
- `gh run list … --event pull_request --limit 8` → `46794083093 9bbaf9fe7… completed success` (и прежний `46738355243 877c6c339… success`).
- Попытки: `gh run view 46794083093 --json attempt,conclusion` → `Unknown JSON field: "attempt"` (в этой версии gh поля нет, у задания неверная форма). Своя форма: `gh api repos/a3ka/dev-harness/actions/runs/46794083093 --jq '{run_attempt,conclusion,head_sha,event}'` → `{"conclusion":"success","event":"pull_request","head_sha":"9bbaf9fe7…","run_attempt":1}`. Попытка одна, красных попыток нет.
- Джобы: `{"skipped":1,"success":16}`.
- `bash scripts/ci_klass.sh dokaz 9bbaf9fe7…` → rc 0, `dokaz 9bbaf9fe76a742d9ea438fc852c4da7355bc2bb5`.

F. **Контрольные пробы Б-1** — таблица раздела «Б-1». Без плана с `--base/--head/--evidence`: rc 2, stdout без `CIPREFLIGHT_OK`, OUT не создан. С `--witness-plan ''`: rc 2. Без witness-ключей: `CIPREFLIGHT_OK jobs=1 station=0`, rc 0.

## Находки

Блоков нет.

- **С-10 (architect, совет; не блок).** `sdacha_122.md`, раздел «Исправление по Б-1», первый абзац: «Исправляется только батарея; production и frozen/contracts/122/7 не меняются». Для коммита клеток 8644d6f50 это верно. На OBJECT production изменён (74767caa3), и тот же лист двумя абзацами ниже пишет об этом сам («После production-исправления Implementer122R 74767caa3… 62/62/0»). Противоречия в числах нет, но фраза читается как утверждение о всей дельте. Совет: уточнить «этим коммитом architect». Машинные двери листа это не затрагивает.
- **Поправка к заданию (orchestrator, учёт).** Команда E `gh run view <id> --json attempt` в установленной gh неисполнима (`Unknown JSON field: "attempt"`). Число попыток взято из `gh api …/runs/<id>` → `run_attempt`.

Остатки С-1…С-9 круга 1 (`.review/2026-12-02-01.md`) этим кругом не исправлялись и не судились заново. Новые находки ими не изменены. Своей мерой проверено:
- дельта 877c6c339..OBJECT не трогает мест С-1, С-2, С-4…С-7: тело ветви v7 после `[ -n "$PLAN" ]`-проверки, `declared_names`, copytree, обработка `with`/`.permissions` в diff не входят (хунки — только разбор ключей и вход в ветвь);
- С-3 (пять непойманных мутаций) сохраняется — лист сам так и пишет (testFinding=residual);
- С-8 к этому run неприменим: попытка одна;
- С-9 не укусил при load ≈6–7 (`check_sdacha --run` rc 0, 478 с).

Reslop-файл по заданию не создаётся (accept); С-10 — совет, записан здесь.

## Остатки (контракт 192)

Строк `К-NN` с ловцом reviewer в контракте нет. Строки «НЕ ЗАЩИЩАЕТ» с ловцом «ревью», в пределах дельты:
- ОСТАТОК: НЗ «злонамеренный субъект, распознающий пробы батареи» — не укусил. Правка (`ci_preflight.sh`, +15/−5) не узнаёт мир клеток: она смотрит только на встречу ключа, а свои пробы на мирах вне батареи (таблица Б-1) дают те же rc.
- ОСТАТОК: НЗ v7 «будущий GHA / неполное локальное свидетельство» — дельтой не затронут. С-4 круга 1 сохраняется, ловец — required CI на точном HEAD (124).
- ОСТАТОК: НЗ v7 «враждебный код с доступом uid / гонка после сверки» — не укусил: дельта не добавляет исполнения.

## Паразитная сложность (050)

- **Флаг `WITNESS_KEYS` и вход `|| [ -n "$WITNESS_KEYS" ]` в `scripts/ci_preflight.sh`.**
  - (1) Свойство v7: «нет обязательного аргумента → rc2» и «`CIPREFLIGHT_OK` в этой ветви запрещён» при любом witness-ключе.
  - (2) Состояние: одна локальная переменная разбора, видимая в коде. Наружу — только rc 2 и usage-строка.
  - (3) При следующей правке того же свойства меняются вместе `ci_preflight.sh`, `witness_model.py` (argparse) и `witness_probe.py`. Число не выросло.
  - (4) Интерфейс не вырос: ни флагов, ни env, ни кодов возврата.
  - (5) Потребитель — шесть клеток PLAN_USAGE в `--repo .`/`--cell w7`. Грамматику не дублирует.
  - Более простой формы, проходящей те же клетки, нет: проверка только `[ -n "$BASE$HEAD$EVIDENCE" ]` пропустила бы `empty-plan-only`. ESSENTIAL.
- **Семья клеток PLAN_USAGE + `observe_plan_usage` + стаб `missing-plan-falls-through` (`witness_probe.py`), `nonempty_plan_path` (`witness_model.py`).**
  - (1) Красный барьер на Б-1 (v7 rc2 / запрет маркера).
  - (2) Состояние: одноразовые миры в mktemp, явные.
  - (3) Три файла семьи, как раньше.
  - (4) `model_source` вынесен из `observe` без изменения поведения: остальные 56 клеток зелёные на модели и repo. `stab_cases` расширяет привязку стаба до кортежа — новый интерфейс STABS, обоснованный тем, что один мутант наблюдаем на шести входах.
  - (5) Потребители — `--cell w7`, `--model` (CI) и `--stabs`.
  - ESSENTIAL.
- **`sdacha_122.md` (+51/−4 за два коммита).** Замер ДО/ПОСЛЕ, двери листа. Потребитель — `check_sdacha`. ESSENTIAL; см. С-10.

## СВЕРКА

СВЕРКА-СТАНДАРТОВ: `grep -n -E 'ARCHITECTURE|CODING-STANDARDS' AGENTS.md` → rc 1, пусто. Документ архитектуры и стандарт кода не объявлены, сверка по разделам н/п.

СВЕРКА-АРХИТЕКТУРЫ:
- Размещение: правка только в существующем `scripts/ci_preflight.sh` (v7 «Зона»: новых production helpers нет).
- Зависимости: не добавлены.
- Писатели: правка ничего не пишет; usage-отказ стоит до любого обращения к OUT (клетки сверяют байты OUT в обоих состояниях).
- Операции: прежние, сужен вход в Г2.
- `bindings.json` в дельте нет. Долг не расширен.
- Diff модели L0: `test -e tooling/checks/cli.js` → rc 1 (в дереве нет), находки L1–L3 не заводились.

## Что НЕ запускал

- `process_ekrany_140.py`: среда (`UNSAFE_SESSION_ROOT`), см. C.
- Батарею 103: запрет задания.
- Живую приёмку, станционные run, сеть/Docker/PG18: вне объёма v7 и scoped-круга.
- Полный исследовательский повтор семантики v7 (пункты 1–7 круга 1): вне scoped-объёма. Дельта их не трогает (A).
