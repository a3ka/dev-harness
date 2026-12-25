accept
OBJECT=76005e6a9c099296acdc5f1dcf7b900a049d7e2b
КЛАСС=рисковый
СУД: repo=dev-harness; предмет=273; фаза=реализация (замороженный 273/1); роль=reviewer; вызов=1; сессия=Rev273a; модель-план=anthropic/claude-opus-5-5; модель-факт=anthropic/claude-opus-5-5; SHA=76005e6a9c099296acdc5f1dcf7b900a049d7e2b; предыдущий=Adv273a accept

Блокирующих находок нет. Production на OBJECT выполняет И1–И4 замороженного `contracts/273-fast-ignore-scripts-v4.md` (`frozen/contracts/273/1^{commit}` = `d3077a018`; блоб контракта на OBJECT побайтно равен frozen: `git diff --quiet frozen.. HEAD -- contracts/273-…` → rc0). `.review/` не создаю: открытых находок нет. Все счётные утверждения ниже — моя мера (`tmp/j/count.py` считает строки GREEN/RED/STAB/`CELL` в сыром выводе), а не пересказ строк FAILURES.

Среда: изолированная копия `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/tb8bbf65c9/m`, `git switch -C wip/273/reviewer 76005e6a9…`, `bash scripts/pre_judge.sh setup --repo "$PWD" --object 76005e6a9… --subject 273 --role reviewer` → rc0 (`OBJECT=76005e6a9c099296acdc5f1dcf7b900a049d7e2b`, `JUDGE_SCRATCH=…/m/tmp/j`, `JUDGE_BRANCH=wip/273/reviewer`). Все прогоны последовательно, `nice -n 10`, `TMPDIR=$PWD/tmp/j`, `PYTHONDONTWRITEBYTECODE=1`, `VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck`. Мутанты — в одноразовых `git clone --local --no-hardlinks "$PWD" "$PWD/tmp/<имя>"`, чистый main — в `tmp/base` (`55dd50d1f9581104520f3b890a91f16708e4ca60`). B = `bash fixtures/workshop_project/fast_ignore_scripts_273/red_fast_ignore_scripts_273.sh`.

## 1. Соответствие контракту

- И1 (структурно, PyYAML по обоим блобам `55dd50d1f` и OBJECT): у `complior-back-ci.yml` неизменны список jobs, все поля верхнего уровня и число шагов каждого job; отличаются ровно 6 шагов, у каждого только `run` `npm ci --no-audit --no-fund` → `npm ci --ignore-scripts --no-audit --no-fund`: `harness-fixtures[2]`, `arch[7]`, `backend[3]`, `postgres[7]`, `checks[4]`, `runtime-r0[4]` (`name: Install root PG driver`). Это ровно адреса `canon.ROOT_STEPS`. Все npm-команды с `--prefix` (`.architecture` ×2, `tests/historical-server`, `tests/spikes/runtime-r0` ×2) — байтно прежние.
- `scripts/lib_fast_track.py` — только комментарии: `ast.dump(ast.parse(old)) == ast.dump(ast.parse(new))` → `True`; поток токенов без COMMENT/NL/NEWLINE равен → `True`.
- `manifest.json` не тронут: `git diff --quiet 55dd50d1f HEAD -- scripts/qualified_runners_259/contexts/manifest.json scripts/qualified_runners_259/manifest.json scripts/qualified_runners_259/complior-back-184a9a.py` → rc0. Binding-поля совпадают с BASE ещё и по клетке `canon-manifest` (GREEN на обеих дверях, `B --repo .`).
- И2–И4 на публичных швах (`B --repo .` rc0, 60 строк GREEN по моему счёту, 0 RED): `binding-gyp`, `script-shell`, `dependency-postinstall`, `workspace-lifecycle`, `env-false` дают `install_ran: false`, `runner_unchanged: true`, `lane_ran: true`, падающий lane → rc1 `FAST_TRACK_TEST_CI` без тега; их `-pass` пары с зелёным lane → rc0 `v1` и тег; `root-hook-defense` → rc1 `FAST_TRACK_TEST_CI CONTEXT_NOT_QUALIFIED` (guard 259/3 остаётся); `prefix-failure` (npm rc1 EUSAGE) → rc1; `candidate-no-flag`/`candidate-install`/`candidate-separator` → rc1 `CONTEXT_NOT_QUALIFIED`; `unknown-runner` → rc1. Shell-дверь `scripts/done_contract.sh:673,681` вызывает тот же `lib_fast_track.py classify|done`, второго канона нет — каноны shell и lib тождественны по построению.

## 2. Границы зон

`git diff --name-only 55dd50d1f OBJECT` → 7 файлов, все в объявленных зонах. По коммитам (`%an <%ae> | %cn <%ce>`):
- `b77dca90f` implementer|implementer → `scripts/lib_fast_track.py`, `scripts/qualified_runners_259/contexts/complior-back-ci.yml`;
- `4917a5d01` architect|architect → `fixtures/workshop_project/fast_ignore_scripts_273/SDACHA.md`, `…/sdacha-checks.json`;
- `76005e6a9` orchestrator|orchestrator → `.github/workflows/ci.yml`, `registry/ci-steps.tsv`, `registry/ci-zamery.tsv`.

Каждый коммит — одна роль, автор==коммиттер. Реестры поэлементно: `ci-steps.tsv` 391→392 строк, множество строк: −1 (старая 259) +2 (новая 259 и новая 273); у строки 259 колонки 0–2 равны, ноги через ` && `: удалена ровно одна `python3 -B fixtures/workshop_project/fast_done_reviewer_259/ci_context_v3/verify.py --repo .`, добавленных 0, порядок остальных 15 сохранён. `ci-zamery.tsv`: +1 строка `check:fast-ignore-scripts-273-family-selftest	150	150	0`. `ci.yml`: ключ добавлен 1, удалено 0, дублей 0; прочие jobs, верх, тело job `ci` кроме `strategy` и все include-поля кроме `keys` равны; 7 шардов. Перераспределение ключей по шардам — вывод генератора; `bash scripts/gen_ci_steps.sh --check` → rc0.

Предикаты батареи не переписаны под реализацию: `git diff --stat frozen/contracts/273/1^{commit} HEAD -- fixtures/workshop_project/fast_ignore_scripts_273/ contracts/273-… fixtures/workshop_project/fast_done_reviewer_259/` → только `SDACHA.md` и `sdacha-checks.json`. `verify.py`/`catalog.py`/`canon.py`/`regression.py` и семья 259 после freeze не менялись.

## 3. Приёмка

На OBJECT (`tmp/j/obj-battery.log`; отметки времени 07:39:38–07:49:07):

| команда | rc | моя мера |
|---|---|---|
| `B --repo .` | 0 | 60 GREEN / 0 RED, `CELLS 60 FAILURES 0` |
| `B --model` | 0 | 60 GREEN / 0 RED |
| `B --stabs` | 0 | 21 строка STAB, у каждой CONTROL/NAMED_RED/HONEST_NEIGHBOR True; `ZHIVYH 0` |
| `B --forward` | 0 | `FORWARD_UNCHANGED True` |
| `B --regression-v3` | 0 | 128 v3-строк GREEN + 2 GREEN исторического reference 271; `LEGACY_271_REFUSED True`; `REGRESSION_V3_CELLS 128 FAILURES 0 []` |
| `B --catalog` | 0 | `COUNTS {CELLS 60, STABS 21, BEFORE_RED 42}`, `ROOT_COMMAND npm ci --ignore-scripts --no-audit --no-fund` |
| `B --sintaksis` | 0 | — |
| `python3 -B …/fast_ignore_scripts_273/context.py` | 0 | `FROZEN_SOURCES 159 INTERSECTIONS 389 PINNED_TAGS 467` |
| `check_context.sh` / `--future-refs` | 0 / 0 | `OWN_FUTURE_REF True FOREIGN_FUTURE_REF True` |
| `B --repo . --before-implementation` | **1** | 60 GREEN; `BEFORE_RED_EXACT False` — на OBJECT красного нет, как и положено |

Красный контроль на чистом main `tmp/base` (`55dd50d1f`): `B --repo .` → rc1, 18 GREEN / 42 RED по моему счёту (`CELLS 60 FAILURES 42`); `B --repo . --before-implementation` → rc0, `BEFORE_RED_EXACT True`. На main честно падают все 13 поведенческих клеток (`INSTALL_EXECUTED`, `LANE_EFFECT`, `runner replaced before execution`, `lane_ran: false`, на атаках rc0 `v1` и `REFS_CHANGED`) и обе `canon-root-*`/`canon-complete`/`canon-yaml-equivalent`. Приёмка не ослаблена.

Статические двери на OBJECT, rc каждой 0: `check_spec_ready.sh . contracts/273-…` (`OK`), `check_provodka.sh --grammar . …`, `check_provodka.sh . …` (полный режим), `check_threat_model.sh . …` (`ЗАЩИЩАЕТ 3, НЕ ЗАЩИЩАЕТ 6`), `check_precision_gate.sh . …` (`OK`), `check_ceilings.sh` (`потолки в порядке`), `verify_ci_parity.sh` (`расхождений: 0`), `check_ci_weights.sh` (`веса по замеру: 186 ключей`), `gen_ci_steps.sh --check`.

`SDACHA_TIMEOUT_SEK=900 SDACHA_BUDZHET_SEK=2400 nice -n 10 bash scripts/check_sdacha.sh . contracts/273-fast-ignore-scripts-v4.md --run` → rc0, `СДАЧА: лист зелёный (двери=15 карта=17/17 дельта=3)` (09:00:20–09:10:52, ≈632 с).

## 4. Честность проверки и мутации

Оракул независим от субъекта: `canon.expected` берёт `complior-back-ci.yml` и `contexts/manifest.json` из `git show catalog.BASE:` (`f4d9bb49b…`), сверяет, что на 6 литеральных адресах `ROOT_STEPS` стоит старая команда, и подставляет литерал `catalog.COMMAND`. Ожидаемые rc/выходы — литералы `catalog.CASES`/`v3 cases.CASES`, они заданы до субъекта. Из `complior-back-ci.yml`/`lib_fast_track.py` OBJECT ничего не читается как ожидание.

Мои мутации, по одной на клон, с одинаковым `B --repo tmp/<клон>`:
- `tmp/mut`: `postgres[7]` возвращён к `npm ci --no-audit --no-fund` (строка 225) → rc1, 32 RED (`CELLS 60 FAILURES 32`). По 16 на каждую дверь: `canon-root-postgres` (`CANON_ROOT_COMMAND:postgres`), `canon-complete`, `canon-yaml-equivalent` (`CANON_COMPLETE`) и 13 поведенческих (`canon` `CANON_BYTES`; атаки и `-pass` `INSTALL_EXECUTED`/`LANE_EFFECT`; `candidate-no-flag`; `root-hook-defense`). Связанный lane красится и статически, и по поведению.
- `tmp/mutB`: у `arch[7]` снят `--ignore-scripts` (строка 118) → rc1, ровно 6 RED: `shell|lib/canon-root-arch`, `shell|lib/canon-complete`, `shell|lib/canon-yaml-equivalent`. Нелокальный (не postgres) шаг пойман адресно.
- `tmp/mutC`: после `runtime-r0` `Install root PG driver` добавлен шаг `- run: npm install --no-audit --no-fund` → rc1, ровно 4 RED: `shell|lib/canon-complete`, `shell|lib/canon-yaml-equivalent` (`CANON_COMPLETE`). Тот же мутант в `--regression-v3` (ROOT = клон) → rc1, `REGRESSION_CANON_REFUSED` (`static/canon-complete` `CANON_COMPLETE`) до миграционной проекции — это обязательство «B --regression-v3 также отказывает неполному канону».

Лист сдачи Architect273d (diff построчно): в `## Двери` заменены только две строки, `Before … --repo . --before-implementation` → `Production … --repo .` и `Regression-reference … --regression-v3 --reference` → `Regression … --regression-v3` (ожидаемые rc 0·0). Остальные 13 дверей, вся `## Карта классов` К-01…К-17 и `## Дельта` (3 команды `--stabs --mutation partial-*`) байтно прежние. Проза переименовала прежний итог в исторический и сохранила запись `B --repo .` rc1 CELLS 60 FAILURES 42 / `BEFORE_RED`. `sdacha-checks.json`: новый `records` (`nice -n 10 bash scripts/check_sdacha.sh … --run` rc0, 600.11 с) плюс поле `historical` с прежней записью 675.87 с без изменений. `evidence.json`, `checks.json`, `gates.json`, `correction-checks.json` не тронуты. Ослабления нет.

## 5. Миграция v3-ноги

Что проверяла снятая `ci_context_v3/verify.py --repo .`: в `trusted.installation(repo)` с production `lib_fast_track.py` и production каноном все 64 `cases.CASES` на обеих дверях (128 клеток: структура workflow/job/шагов, checkout/ref/merge-лог, witness, runner-blob/lane, 13 lifecycle с исполнением payload через `prefix_inputs.execute`), затем `historical(target)` — сохранённый 271 с ожиданием допуска. После И1 эта нога на production неизбежно красная: её `CANON` = `saved/271/ci.yml` со старым префиксом.

Чем заменена (`regression.run`, нога `--regression-v3` нового шага): `battery.installation(repo)` с тем же production lib и production каноном. Сначала полный канон и binding-поля сверяются с независимым v4-оракулом; неполнота даёт ранний отказ, это показано мутантом `mutC`. Затем `v3.CANON` подменяется оракулом v4, не документом субъекта, и прогоняются те же 64 `v3.CASES` × 2 двери с неизменными `v3.evaluate` и литеральным `cases.CASES`. Мера — 128 GREEN. Единственная семантическая замена разрешена контрактом («сохраняют отказ root guard, но не требуют исполнения payload»): `prefix_inputs.execute` для `lifecycle-*` заменён настоящим npm с v4-командой; при npm rc≠0 или изменённом runner он даёт NOT_IMPLEMENTED, в выводе 13×2 `prefix_effect {"npm_rc": 0, "runner_unchanged": true}`. Исторический 271: на v4 обязан быть отказан — `LEGACY_271_REFUSED True`, обе двери rc1 `CONTEXT_NOT_QUALIFIED`, read-only по снимку/refs/index. Исторический v3 reference в pinned-установке BASE остаётся зелёным (2 GREEN). Непокрытого предмета не нашёл: каждая клетка старой ноги исполняется заново на production с тем же ожидаемым исходом, а исторический допуск 271 заменён ровно тем, что требует контракт.

Остальные ноги шага 259 — в реестре байтно прежние (поэлементно выше). Прогон на OBJECT: `red_fast_done_reviewer_259.sh --repo .` rc0 — 665 строк `CELL … GREEN` / 0 RED по моему счёту (`CELLS 665 FAILURES 0`); `--model` rc0 — 665 GREEN / 0 RED; `--stabs` rc0 — 344 строки STAB, у каждой NAMED_RED/HONEST_NEIGHBOR/CONTROL True, `ZHIVYH 0`; `--catalog` rc0 (`CELLS 665 STABS 344`); `--installation` rc0; `--sintaksis` rc0 (настоящий shellcheck); `ci_context_v3/verify.py --model` rc0 (128 GREEN + 2 исторических, `FAILURES 0 []`), `--stabs` rc0 (14 STAB, `ZHIVYH 0`), `--catalog` rc0, `--sintaksis` rc0 (`PYTHON_AST 9`); `ci_context_v3/context.py` rc0 (`PINNED_CONTEXTS 2 SOURCES 31`); `( python3 -B scripts/lib_fast_track.py --help; [ $? -eq 2 ] )` rc0; `fast_done_reviewer_259/context.py` rc0 (`FROZEN 449 INTERSECTIONS 387 CELLS 665 STABS 344`).

## 6. Проводка и CI

`ПРОВОДКА: - guard=scripts/lib_fast_track.py` + `ПРОВОДКА-ЭНФОРСМЕНТ` (чистая замена install-префикса существующего guard). Guard существует, обе done-двери его вызывают (`done_contract.sh:673,681`; lib — сама дверь). Это барьер именно этого предмета: канон, который он читает, — `contexts/complior-back-ci.yml`, а клетки `canon`/`candidate-*` красятся на его изменении (мутанты выше). Обоснование ЭНФОРСМЕНТ честное: новой поведенческой нормы роли нет. `check_provodka.sh` полный → rc0.

Шаг `check:fast-ignore-scripts-273-family-selftest` (вес 150) — 12 звеньев: `gen_ci_steps.sh --check`; загрузка shellcheck v0.11.0 (среда для `--sintaksis`); `B --repo .`, `--model`, `--stabs`, `--catalog`, `--sintaksis`, `--forward`, `--regression-v3`; `python3 -B …/context.py`. Каждое исполняемое звено — пункт приёмки «Дано CI»; лишних нет, пропущенных нет. Production-нога `--repo .` стоит в шаге без карантина (реализация есть). В `ci.yml` matrix ключ встречается ровно 1 раз (`.jobs.ci.strategy.matrix.include[6].keys`). Живой CI на OBJECT (run 51729614776) назван в задании, сам не наблюдал; NOT_RUN.

Паразитная сложность (050), артефакты диффа:
- CI-строка 273 и замер: (1) пункт приёмки «Дано CI… запускает B --model, --stabs, --repo ., --catalog, --sintaksis, --forward, --regression-v3 и context.py»; (2) состояния нет, кроме `mktemp` в аргументах; (3) при следующей правке свойства вместе меняются `ci-steps.tsv`, `ci-zamery.tsv`, сгенерированный `ci.yml` — та же тройка, что у соседей, не выросла; (4) интерфейс — rc звеньев; (5) потребитель — CI matrix и `verify_ci_parity`, грамматику соседей 259/268 повторяет, своей не вводит. ESSENTIAL.
- 6 строк YAML: (1) И1; (2) состояния нет; (3) 1 файл; (4)–(5) потребитель — `context_qualification`, клетки `canon-*`. ESSENTIAL.
- Комментарии lib: исполняемого состояния не вводят (AST равен); контракт прямо предусматривает «комментарий канона v4». ESSENTIAL по контракту, нагрузки нет.
- Правка листа: (1) `check_sdacha --run` на done; (2) запись прогона в `sdacha-checks.json` — явная; (3) 2 файла, как раньше. ESSENTIAL — без неё временная pre-freeze нога Before делала бы лист красным при зелёной production.

## Оценка К-11 по существу (поручено заданием)

Наблюдение Adv273a воспроизведено: в `tmp/mutK` к `scripts/qualified_runners_259/complior-back-184a9a.py` дописана строка `# reviewer changed production pin` → `B --repo tmp/mutK` rc0, 60 GREEN / 0 RED. Батарея 273 `--repo` этот pin не видит: `trusted.installation` пишет synthetic `*.py` и подставляет `runner.source=base.py`.

Ложный done отсюда **не достижим** на этом OBJECT и под действующим CI:
1. OBJECT pin не меняет (`git diff --quiet … complior-back-184a9a.py` → rc0). Сверка зоны — то, что контракт поручил reviewer в НЕ ЗАЩИЩАЕТ.
2. Нога **того же шага 273** ловит мутант: `cd tmp/mutK && B --regression-v3` → rc1, `REGRESSION_V3_CELLS 128 FAILURES 1 ["historical-271-v3-reference"]`, обе двери RED rc1 `FAST_TRACK_TEST_CI`. `regression.real_pin` регистрирует именно production-файл `complior-back-184a9a.py` из скопированного `scripts/`.
3. Production-приёмка 259 ловит независимо: `bash fixtures/workshop_project/fast_done_reviewer_259/red_fast_done_reviewer_259.sh --repo tmp/mutK --case shell/f1-clean` → rc1 (`CELL shell/f1-clean RED RC,TAG_EFFECT,REFS_CHANGED SUBJECT_RC 1`), `--case lib/f1-clean` → rc1. Те же клетки на OBJECT → rc0 GREEN. `f1f2.installation` держит настоящий production manifest и pin.

Вывод: К-11 — остаток конечной батареи 273 `--repo`, который контракт назвал сам; он закрыт двумя другими существующими дверями CI и сверкой зоны. Не FAIL.

## Остатки контракта (192)

- ОСТАТОК: К-11 (НЕ ЗАЩИЩАЕТ: внешний реестр `scripts/qualified_runners_259/manifest.json` и байты production runner pins; ловцы — production-приёмка 259 и зона-сверка reviewer) — не укусил: в диффе этих файлов нет (rc0 выше); мутация pin ловится `--regression-v3` (rc1) и 259 `f1-clean` (rc1 ×2).
- ОСТАТОК: К-08 (НЕ ЗАЩИЩАЕТ: произвольная семантическая переписка `lib_fast_track.py` вне публичных швов; provenance-проза manifest) — не укусил: правка lib — только комментарии (AST равен), manifest не тронут. Мутант Adv273a `return True` в `context_lifecycle_safe` пойман `root-hook-defense` — это не доказательство полноты, а свидетельство адресной клетки.
- ОСТАТОК: К-06/К-16 (НЕ ЗАЩИЩАЕТ: TCB npm/Node/Python/Git/PATH/GitHub, same-uid TOCTOU) — не укусил: дифф не трогает инструменты и их пины. Отсутствующий shellcheck → rc2 NOT_IMPLEMENTED (наблюдение Adv273a, не повторял).
- ОСТАТОК: К-16 (НЕ ЗАЩИЩАЕТ: код зависимостей, явно импортируемый lane, вредоносное изменённое приложение; ловец — предмет-сверка reviewer) — не укусил: дифф не трогает lane, runner и продукт. Замечание без блока: в несвязанных job канона остаются `--prefix`-команды без `--ignore-scripts` (`historical[3]`, `runtime-r0[5]`). Контракт оставляет их «неизменными». `contexts/manifest.json` связывает только `postgres`, а там обе `--prefix`-команды уже с флагом. Квалифицированный префикс эти шаги не исполняет; при появлении новой привязки job/lane они станут предметом отдельного суда.

## СВЕРКА-СТАНДАРТОВ / АРХИТЕКТУРЫ

СВЕРКА-СТАНДАРТОВ: н/п. `grep -c -E 'docs/ARCHITECTURE.md|docs/CODING-STANDARDS.md' AGENTS.md` → 0, файлов в дереве нет. Production-правка — 6 YAML-строк и комментарии Python без кода.
СВЕРКА-АРХИТЕКТУРЫ: н/п по модели 188 (контракт: `АРХИТЕКТУРА: н/п`; `tooling/checks/cli.js` → `No such file or directory`). Размещение — существующие файлы guard и канона. Новых зависимостей, писателей и операций нет. `bindings.json` нет, долг не расширен, diff модели нет; находки 188 не заводятся.
Режим проекта 996: sourceCanon не объявлен. Мобильного экрана нет. FAST-TRACK 258 к предмету не применяется: класс рисковый, полный путь.

## NOT_RUN

Полный `check_zones.sh` (~84 мин, предсуществующий долг). 113 «холодный клон». Живой CI Complior-back и внешняя готовность `B --project-workflow` на продуктовом `ci.yml` (по контракту NOT_RUN до сессии Complior-back). Живой CI станции на OBJECT (run 51729614776) сам не наблюдал. Живой done-тег. Отсутствующий shellcheck (К-06) не повторял. Предсуществующее вне предмета не гонял: 258 `--repo .`, флаки `check:sharing-family-selftest`, race 229/235, `missing-remote`.

## МОДЕЛЬНЫЙ СЛЕД

`bash scripts/models_actual.sh --tsv --bind --session Rev273a` → rc0:
```
reviewer	anthropic/claude-opus-5-5	allowed	Rev273a	76005e6a9c099296acdc5f1dcf7b900a049d7e2b
reviewer	anthropic/claude-opus-5-5	allowed	Rev273a	76005e6a9c099296acdc5f1dcf7b900a049d7e2b
```
