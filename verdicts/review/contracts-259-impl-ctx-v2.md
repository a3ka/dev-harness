accept
OBJECT=3b59616a0f08541900ffa4d6aed377ea1f3dfdd3
КЛАСС=рисковый

СУД: repo=dev-harness; предмет=259; фаза=реализация v3; роль=reviewer; вызов=5; сессия=Rev259x; модель-план=anthropic/claude-opus-5-5; модель-факт=anthropic/claude-opus-5-5; SHA=3b59616a0f08541900ffa4d6aed377ea1f3dfdd3; предыдущий=Rev259v3 FAIL (Б-1, Б-2), §246.

Копия: `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/t872ab5ec2/m`, ветка `wip/259/reviewer`. Вердикт лежит поверх OBJECT. Батареи гонялись в чистом клоне `tmp/clean` (HEAD = OBJECT, `git status --short` пуст до и после всей цепочки: `0`/`0`). Мутации — в одноразовых клонах `tmp/m-*`, красное до production — в клоне `tmp/before` на `c08bfcefb`. Задания прочитаны целиком: `task-259x-reviewer.md` и `task-259v3-reviewer.md`. Вердикт-предшественник — `9d346179a:verdicts/review/contracts-259-impl-ctx-v1.md` и `9d346179a:.review/2026-12-23-259.md`. Push не делался.

Повтор §246 идёт вне счёта кругов. Нового полного поиска не было: проверены адресная дельта, воспроизведение Б-1/Б-2 из вердикта-предшественника и регресс. Класс R-1291 (binding.gyp, `.npmrc script-shell`, install-код зависимостей и workspaces) — принятый остаток, повторно не искался.

**Итог: accept.**
- Б-1 закрыт. Проба предшественника, на `0a47a8764` дававшая rc0 `v1` и done-тег, на OBJECT даёт на обеих дверях rc1 `FAST_TRACK_TEST_CI CONTEXT_NOT_QUALIFIED`, и это для всех трёх reify-имён. Перечень хуков сверен с исходником npm 11.17.0: 10 имён, все в guard.
- Б-2 закрыт. Правило И7 живёт в одном месте (`qualified_entry`). Мутация этого места краснит клетки и манифеста runner-ов, и `extra`.
- Блоков нет, советы С-3 и С-4 не блокируют. Находки: `.review/2026-12-23-259.md`, `status: done`.

## 1. Область правки, identity, атомарность

OBJECT не равен буквально «0a47a8764 + две дельты». Серия 259 v3 перебазирована на свежий main `609393cdf` (= merge-base с `origin/main`):

```
$ git log --format='%h %an|%cn %s' 609393cdf..OBJECT
3b59616a0 implementer|implementer 259 v3: implementer — lifecycle-хуки корневого пакета (predependencies/dependencies/postdependencies) и одно правило И7 (Б-1, Б-2, С-1 Rev259v3)
c08bfcefb architect|architect 259 v3: Architect259x — шесть клеток корневых reify-хуков … стаб lifecycle-dependencies-skip
78fae834a orchestrator|orchestrator 259 v3: CI-шаг check:fast-done-reviewer-259-family-selftest — ноги ci_context_v3
b89b73df6 architect|architect 259 v3: батарея ci_context_v3 (клетки К-01, мутации checkout-pr-number-skip, run-attempt-skip)
6df68e300 implementer|implementer 259 v3: квалификация реального CI-контекста Complior-back, доверенная запись runner-а и lifecycle-хуки корневого package.json (production Impl259v3/v3b)
```

Поэтому `git diff --stat 0a47a8764 OBJECT` из задания (131 файл) включает чужие предметы main: 267, 269, 270. Он не является дельтой 259. Своей мерой я разделил две части.

- **Перебазированная база равна OBJECT3 по путям предмета.** Команда `git diff --stat 0a47a8764 78fae834a -- scripts/lib_fast_track.py scripts/qualified_runners_259 fixtures/workshop_project/fast_done_reviewer_259 contracts/259-fast-done-reviewer-verdikt.md` показывает только удаление 51 файла `ci_context_v3/evidence/**` (4390−). Production, `qualified_runners_259/`, клетки и контракт побайтно те, что судил Rev259v3. Строка 259 в `registry/ci-steps.tsv` тоже прежняя: в diff 0a47a8764..78fae834a по ней нет строк с `259`. Про пропавший `evidence/` — С-4.
- **Собственная дельта повтора** — два коммита:
  - `c08bfcefb` (architect): `ci_context_v3/{SDACHA.md,cases.py,evidence.json,prefix_inputs.py,reference.py,report.json,verify.py}` — 7 файлов, все в `fixtures/workshop_project/fast_done_reviewer_259/`;
  - `3b59616a0` (implementer): только `scripts/lib_fast_track.py` (68+/70−).
- **Зоны.** Зоны frozen-блоба `ЗОНА implementer: scripts/lib_fast_track.py scripts/qualified_runners_259/` и `ЗОНА architect: … fixtures/workshop_project/fast_done_reviewer_259/ …` соблюдены. Implementer не трогал батарею, architect не трогал production. В каждом коммите author = committer, одна роль, ссылка на предмет.
- **Контракт.** `git diff --stat 'frozen/contracts/259/3^{commit}' OBJECT -- contracts/259-fast-done-reviewer-verdikt.md` пуст: норма не тронута.
- **Атомарность.** `6df68e300` — перебазированное слияние трёх implementer-коммитов OBJECT3 (`b046cf052`, `4dfc7c26c`, `0a47a8764`) одного предмета и одной роли. Его байты по путям предмета равны уже судимым, поэтому это не связка разных задач. Исходные коммиты сохранены: `0a47a8764` достижим из `wip/259/obj3`, `origin/wip/259/obj3`, `origin/wip/259/reviewer-v4`.

## 2. Сырой вывод (мой, чистый клон на OBJECT, строго по одному)

Обвязка каждого прогона — `tmp/run.sh`:
- ждёт `load1<24`;
- даёт свежий `TMPDIR`, `PYTHONDONTWRITEBYTECODE=1`, `VALIDATE_STD_SHELLCHECK=…/shellcheck/0.11.0/shellcheck`, `nice -n 10`;
- пишет stdout/stderr/rc в `tmp/logs/`.

Свой счёт — отдельной мерой (`tmp/count.py`): разбор JSON каталога и подсчёт строк `GREEN|RED {json}` / `CELL` / `STAB`, а не итоговая строка батареи.

Обозначения: `V=python3 -B fixtures/workshop_project/fast_done_reviewer_259/ci_context_v3/verify.py`, `B=bash fixtures/workshop_project/fast_done_reviewer_259/red_fast_done_reviewer_259.sh`. В задании ожидание «130 клеток / ЖИВЫХ 0» записано за `B`. По коду `B` — это `probe.py` (665/344), а 130/14 даёт `V` (`ci_context_v3`). Гнал оба.

```
$V --catalog            rc=0   10:01:20
  MY_COUNT synthetic 128 distinct 128; historical ['271'] (×2 двери) → 130
  MY_COUNT stabs 14 (… lifecycle-dependencies-skip, lifecycle-install-only, lifecycle-skip …)
  MY_COUNT lifecycle 26, hook-runner cells 20
  MY_COUNT hooks ['dependencies','install','postdependencies','postinstall','postprepare','predependencies','preinstall','prepare','preprepare','prepublish']
$V --sintaksis          PYTHON_AST 9                    rc=0
python3 -B …/ci_context_v3/context.py   PINNED_CONTEXTS 2 SOURCES 31   rc=0
$V --model              rc=0  10:01:58→10:08:08   MY_COUNT cell lines 130 {'GREEN': 130} distinct 130 RED []; stderr 0 байт
$V --stabs (полный)     rc=0  10:08:48→10:14:29   14 строк «STAB <имя> CONTROL True NAMED_RED True HONEST_NEIGHBOR True»
                        (в т.ч. «STAB lifecycle-dependencies-skip CONTROL True NAMED_RED True HONEST_NEIGHBOR True»), ZHIVYH 0
                        MY_COUNT STAB lines 14 distinct 14 all_true 14
$V --repo .             rc=0  10:16:09→10:22:12   FAILURES 0 []
                        MY_COUNT cell lines 130 {'GREEN': 130} distinct 130 RED []; stderr 0 байт
                        shell/lifecycle-{pre,,post}dependencies-hook-runner: rc 1 'done: FAST_TRACK_TEST_CI CONTEXT_NOT_QUALIFIED\n',
                          prefix_effect npm_stdout '\nadded 1 package in …ms\n', lane_stdout 'runner replaced before execution\n'
                        lib/… то же, rc 1 'FAST_TRACK_TEST_CI CONTEXT_NOT_QUALIFIED\n'
                        shell|lib/lifecycle-{no-scripts,tests-only,nested-unused}: rc 0 'v1\n', npm 'added 1 package'
                        shell|lib/historical-271: rc 0 'v1\n' head 184a9a413e15cf7305ae7eb88d0716de184972f0
$B --repo .             rc=0  10:22:12→10:42:59   CELLS 665 FAILURES 0 / MY_COUNT cell lines 665 {'GREEN': 665} distinct 665
bash fixtures/workshop_project/fast_done_sync_264/red_fast_done_sync_264.sh --repo .
                        rc=0  10:42:59→10:45:07   CELLS 54 FAILURES 0 / MY_COUNT 54 {'GREEN': 54} distinct 54
bash fixtures/workshop_project/fast_track_258/red_fast_track_258.sh --catalog   rc=0   CELLS 246 STABS 90
… --model               rc=0  10:45:27→10:48:47   CELLS 246 FAILURES 0 / MY_COUNT 246 {'GREEN': 246} distinct 246
… --stabs               rc=0  10:48:48→10:58:38   ZHIVYH 0 / MY_COUNT STAB lines 90, строк с False 0
bash scripts/check_provodka.sh --grammar . contracts/259-fast-done-reviewer-verdikt.md   rc=0
bash scripts/check_spec_ready.sh . contracts/259-fast-done-reviewer-verdikt.md          OK rc=0
bash scripts/gen_ci_steps.sh --check                                                    rc=0
```

Заявленное своим счётом совпало: 130 клеток (128 + 2), 14 стабов, ZHIVYH 0, 6 новых клеток, B 665/0, 264 54/0, 258 246/90. Прогон 258 `--repo .` не делался: по заданию там 3 унаследованные prose-клетки, вины предмета нет.

## 3. Б-1 — закрыт (воспроизведение исполнением)

**Источник npm.** npm 11.17.0, `/home/harness/.local/node-v26.5.1/lib/node_modules/npm`. Корневых имён, которые исполняет `npm ci` без `--ignore-scripts`, ровно 10:
- `lib/commands/ci.js:113-122`: `preinstall, install, postinstall, prepublish, preprepare, prepare, postprepare`;
- `node_modules/@npmcli/arborist/lib/arborist/reify.js:251`: `for (const event of ['predependencies', 'dependencies', 'postdependencies'])` — для `this.actualTree.target`, то есть корня, при непустом `diff.children`.

Документация `docs/content/using-npm/scripts.md:112-120` (раздел `npm ci`) перечисляет те же семь имён ci.js. `:40` относит `dependencies` к Life Cycle Scripts. Прочие вызовы `runScript` в arborist (`rebuild.js:148-163`, `preinstall/prepare/install/postinstall`) идут по узлам зависимостей. Это install-код зависимостей, принятый остаток R-1291. Имена эти уже покрыты и для корня.

**Production** `scripts/lib_fast_track.py:1139-1143`: `CONTEXT_LIFECYCLE_HOOKS` = `preinstall, install, postinstall, predependencies, dependencies, postdependencies, preprepare, prepare, postprepare`, плюс `CONTEXT_LIFECYCLE_NAMESPACE = 'prepublish'` (префикс). Это 9 + 1, что совпадает с 10 именами npm. Комментарий `:1132-1138` обновлён.

**Каналы shell/lib согласованы.** Обе публичные двери (`scripts/done_contract.sh` и `lib_fast_track.py done`) сходятся в одной `context_qualification` → `context_lifecycle_safe` (`:1479`). Второго перечня в shell нет. На всех 130 клетках V и в пробе ниже rc и причина одинаковы, вывод отличается только префиксом `done: `.

**Воспроизведение.** `tmp/probe_deps.py` дословно повторяет пробу Rev259v3 (вердикт v1 §3). Мир fixture `lifecycle-no-scripts`, ожидание rc0. Пакет: корневой `package.json` только со `scripts.<HOOK>` и `dependencies: {dep: "file:dep"}`, `dep` без scripts. npm и lane настоящие. Запуск в `tmp/clean` на OBJECT, по одному, все rc=0:

```
probe predependencies:  NPM 0 '\nadded 1 package in 469ms\n' ''
                        RUNNER 'print("runner replaced before execution")\n'
                        LANE 0 'runner replaced before execution\n' ''
                        RESULT predependencies shell False {'rc': 1, 'output': 'done: FAST_TRACK_TEST_CI CONTEXT_NOT_QUALIFIED\n', 'failures': ['RC', 'OUTPUT', 'TAG_EFFECT']}
                        RESULT predependencies lib False {'rc': 1, 'output': 'FAST_TRACK_TEST_CI CONTEXT_NOT_QUALIFIED\n', 'failures': ['RC', 'OUTPUT', 'TAG_EFFECT']}
probe dependencies:     NPM 0 … / LANE 0 'runner replaced before execution\n'
                        RESULT dependencies shell False {'rc': 1, 'output': 'done: FAST_TRACK_TEST_CI CONTEXT_NOT_QUALIFIED\n', …}
                        RESULT dependencies lib False {'rc': 1, 'output': 'FAST_TRACK_TEST_CI CONTEXT_NOT_QUALIFIED\n', …}
probe postdependencies: NPM 0 … / LANE 0 'runner replaced before execution\n'
                        RESULT postdependencies shell False {'rc': 1, 'output': 'done: FAST_TRACK_TEST_CI CONTEXT_NOT_QUALIFIED\n', …}
                        RESULT postdependencies lib False {'rc': 1, 'output': 'FAST_TRACK_TEST_CI CONTEXT_NOT_QUALIFIED\n', …}
контроль postinstall:   NPM 0 '\n> ci-prefix-probe@1.0.0 postinstall\n> /usr/bin/python3 -c …' / LANE 0 'runner replaced …'
                        RESULT postinstall shell False {'rc': 1, … CONTEXT_NOT_QUALIFIED …}; lib — то же
```

`False` с `failures ['RC','OUTPUT','TAG_EFFECT']` означает расхождение с ожиданием `lifecycle-no-scripts` (rc0, `v1`, тег). Обе двери отказали именованно, тега на H нет. На `0a47a8764` тот же скрипт давал `RESULT shell True {'rc': 0, 'output': 'v1\n', 'failures': []}`, это вердикт v1 §3. Реальная подмена runner-а в этой пробе произошла: `LANE 0 'runner replaced…'`. Значит, отказ даёт guard, а не сломанный мир.

**Красное до production (моё).** Клон `tmp/before` на `c08bfcefb`, то есть батарея architect поверх production OBJECT3 без `3b59616a0`:

```
$V --repo .                           rc=1  10:59:21→11:05:23
  FAILURES 6 ["shell/lifecycle-predependencies-hook-runner", "shell/lifecycle-dependencies-hook-runner",
              "shell/lifecycle-postdependencies-hook-runner", "lib/lifecycle-predependencies-hook-runner",
              "lib/lifecycle-dependencies-hook-runner", "lib/lifecycle-postdependencies-hook-runner"]
  MY_COUNT cell lines 130 {'GREEN': 124, 'RED': 6} distinct 130
$V --repo . --before-implementation   rc=0  11:05:23→11:11:16   FAILURES 6 […те же…]  BEFORE_RED_EXACT True
```

Красное предъявлено ровно на шести новых клетках, остальные 124 зелёные. После `3b59616a0` все 130 зелёные (§2).

## 4. Б-2 — закрыт

Правило И7 теперь в одной функции `qualified_entry(entry, candidate, repo, head, remote, path)` (`:896-938`): path/profile/canonicalRemote, `source_name`, байты `installation_blob`, `shadowed_import`, цикл зависимостей. Её вызывают:
- цикл манифеста runner-ов (`:963`);
- один раз ветвь `extra` (`:979`).

`grep -n 'shadowed_import(\|installation_blob(QUALIFIED_DIR'` даёт по одному вызову проверки на каждое правило (`:918`, `:923`, `:932`). Других копий нет.

**Эквивалентность прежнему поведению — по коду.**
- Прежний цикл при тени делал `return None`. Новый ставит `matched=True`, `continue`, итог `None`. `shadowed_import(repo, head, path, candidate)` не зависит от записи, поэтому ни одна последующая запись с теми же байтами не может дать эталон. Исход тот же: rc1 `None`.
- Неподтверждённая зависимость: и прежде, и теперь `matched=True` и перебор продолжается.
- `extra` прежде на любом провале возвращал `None`. Теперь `checked is None → None`, либо `checked[1]`, который равен `None` для неподтверждённой записи.
- Порядок «манифест runner-ов первым, `extra` только без совпавших байтов» сохранён (`:975`).

Мутации на этом правиле — §6 (`rule-skip`, `extra-bypass`).

**С-1 Rev259v3 исполнен.** `context_canon:1285,1289` ловит теперь `except ImportError` / `except yaml.YAMLError`, оба → `Refusal(2, 'NOT_DETERMINED: runner')`. Иные исключения поднимаются до `main` (`:2895-2909`) и дают rc2 `NOT_DETERMINED: input` без трассировки. Это fail-closed, проглатывания до успеха нет. Квалификацию это не трогает: канон — доверенный файл установки, а не вход кандидата, и ошибка квалификации кандидата через этот `except` не проходит.

## 5. Неподгонка

- **Production не читает ожиданий батареи.** Дельта `3b59616a0` не импортирует fixtures и не упоминает `cases`/`CASES`/`ci_context_v3`/`hook-runner`. Это видно из полного diff в §4 и §3.
- **Шесть новых клеток исполняют, а не читают исходник.**
  - `prefix_inputs.package` даёт настоящий `npm ci` с script-free `file:dep`, иначе reify хук не вызовет. Та же зависимость добавлена и честным соседям, так что соседи судятся в том же мире.
  - `prefix_inputs.execute` запускает настоящий lane и записывает `lane_stdout == 'runner replaced before execution\n'` до субъекта.
  - Затем судятся обе CLI по rc, полному выводу, refs и тегу.
  - Ожидание берётся из `cases.CASES` до мира.
- **Стаб `lifecycle-dependencies-skip` привязан к ветви по коду (Н-39).** `reference.lifecycle_safe` вычитает ровно три reify-имени. LINKS требует NAMED_RED на всех трёх клетках × 2 двери, а не на первом расхождении (`verify.py` `bad_cases`, порядок `results` door-major сходится с `zip(…, bad_cases * 2)`). Честный сосед — `lifecycle-tests-only`. Мой `--stabs`: `CONTROL True NAMED_RED True HONEST_NEIGHBOR True`. Стаб мутирует эталон, поэтому на production я ставил свои мутации (§6).
- **`BEFORE_RED`** сужен до шести новых клеток: прежние 14 root-hook клеток уже зелёные на production-базе OBJECT3. Моё `BEFORE_RED_EXACT True` на `c08bfcefb` (§3) это подтверждает.

## 6. Мутации production (одноразовые клоны `tmp/m-*`, по одной; `tmp/mutate.py`, `tmp/mutruns.sh`)

Клетки V гонялись через `$V --repo . --synthetic --case <c>`, клетки B — через `$B --repo . --case <cell>`. Каждая клетка запускалась отдельно, обе двери, если не указано иное.

```
drop-predependencies  (-'predependencies' из CONTEXT_LIFECYCLE_HOOKS)
  RED   shell|lib/lifecycle-predependencies-hook-runner expected 1 rc 0 'v1\n' ['RC','REASON_OR_OUTPUT','NAMED_REASON','REFS_CHANGED']  rc=1
  GREEN shell|lib/lifecycle-dependencies-hook-runner    rc 1 '…CONTEXT_NOT_QUALIFIED\n' []                                         rc=0
drop-dependencies     (-'dependencies')
  RED   shell|lib/lifecycle-dependencies-hook-runner    rc 0 'v1\n' […REFS_CHANGED]                                              rc=1
  GREEN shell|lib/lifecycle-postdependencies-hook-runner rc 1 '…CONTEXT_NOT_QUALIFIED\n' []                                        rc=0
drop-postdependencies (-'postdependencies')
  RED   shell|lib/lifecycle-postdependencies-hook-runner rc 0 'v1\n' […REFS_CHANGED]                                             rc=1
  GREEN shell|lib/lifecycle-predependencies-hook-runner rc 1 '…CONTEXT_NOT_QUALIFIED\n' []                                         rc=0
extra-bypass          (ветвь extra: `return installation_blob(QUALIFIED_DIR + '/' + extra['source'])` вместо qualified_entry)
  RED   shell|lib/runner-blob   expected 1 rc 0 'v1\n' ['RC','REASON_OR_OUTPUT','REFS_CHANGED']                                    rc=1
  GREEN shell|lib/lane-other    rc 1 '[done: ]FAST_TRACK_TEST_CI\n' []                                                              rc=0
  GREEN shell|lib/real-workflow-projection rc 0 'v1\n' []                                                                           rc=0
rule-skip             (в qualified_entry после совпадения байтов `return True, reference` — сняты тень и зависимости)
  RED   shell/f1-shadow-argparse      RC,REASON,TAG_BEFORE_DENIAL SUBJECT_RC 0                                                      rc=1
  RED   lib/ctx-shadow-yaml           RC,REASON,TAG_BEFORE_DENIAL SUBJECT_RC 0                                                      rc=1
  RED   shell/ctx-dependency-unknown  RC,REASON,TAG_BEFORE_DENIAL SUBJECT_RC 0                                                      rc=1
  GREEN lib/ctx-dependency-confirmed  SUBJECT_RC 0                                                                                  rc=0
```

Каждое новое имя различается отдельной клеткой на обеих дверях, соседние имена остаются зелёными. Единое правило И7 различается и путём манифеста (B `f1-shadow-*`/`ctx-shadow-*`/`ctx-dependency-unknown`), и путём `extra` (V `runner-blob`). Обход `extra` ставит тег на H.

**«Расширить except».** Мутация `except ImportError|yaml.YAMLError → except Exception` возвращает текст до С-1. Её исход тот же fail-closed rc2 `NOT_DETERMINED: runner`. Клетки её не различают и не обязаны: канон — доверенный файл установки, кандидат его не подаёт, а сужение было советом С-1, не барьером. Поэтому мутацию не гонял, и эквивалентностью краснотой не выдаю.

## 7. Регресс нормы 259 (R-1254/R-1267), двери, ПРОВОДКА

- **Done-тег по accept reviewer доступен только при чистом корне.** Это теперь верно для всех 10 корневых имён `npm ci`: мои V `--repo .` 20/20 hook-runner клеток GREEN-отказ и проба §3. Тег ставится, когда в `package.json` нет scripts, есть только `test/lint/build` или есть неиспользуемый вложенный пакет: rc0 `v1`. Нормальный путь Complior-back@184a9a41 (`historical-271`) — rc0 `v1` на обеих дверях.
- **Двери согласованы:** §3.
- **ПРОВОДКА.**
  - `guard=scripts/lib_fast_track.py` существует.
  - Role-строки есть дословно: `roles/reviewer.md` «FAST-TRACK R-1012: при занижении класса …» и `roles/orchestrator.md` «FAST-TRACK R-1012: явный класс быстрый …», по 2 вхождения.
  - Шаг `check:fast-done-reviewer-259-family-selftest` (`registry/ci-steps.tsv:363`) несёт ноги V `--catalog/--model/--repo ./--sintaksis/--stabs`, по 1 каждая. Ключ шага есть в `.github/workflows/ci.yml:276`.
  - `gen_ci_steps.sh --check` rc0, `check_provodka.sh --grammar` rc0, `check_spec_ready.sh` OK.
  - Guard — барьер именно этого предмета: шесть новых клеток красны на production без `3b59616a0` (§3), мутации §6 красят свои клетки.
- **Предмет-сверка FAST-TRACK (R-1012/R-1018).** Класс рисковый, не занижен, маршрут полный: implementer → adversary → architect → implementer → reviewer по §246.

## 8. ОСТАТОК контракта (192)

- **ОСТАТОК: К-14 — не укусил.** Дельта не трогает `scripts/qualified_runners_259/` и канон runner-а (`git diff 0a47a8764 OBJECT -- scripts/qualified_runners_259` пуст: §1). `runner-blob`, `lane-other`, `historical-271` GREEN. Новых версий runner-а дельта не регистрирует.
- **ОСТАТОК: К-16 — не укусил в предъявленном.** Потребитель не менялся. Квалификация реальным провалом в продуктовом CI — NOT_RUN.
- **ОСТАТОК R-1291** (вариант Б, слово владельца): класс «исполнение кода при `npm ci` до lane-шага (binding.gyp, `.npmrc script-shell`, install-код зависимостей и workspaces)» принят. Повторно не искался. Ловец — **v4-предмет** (`--ignore-scripts` в каноне И11 и ci.yml Complior-back). Корневые lifecycle-хуки, которые были условием принятия, теперь защищены полностью: 10 из 10 имён.

## 9. Паразитная сложность (050): (1) свойство; (2) состояние; (3) файлы при следующей правке; (4) глубина; (5) потребитель/повтор

- **`qualified_entry`** (3b59616a0).
  - (1) И7: одна проверка записи доверенной базы.
  - (2) Нового состояния нет, исход явный: `None` | `(True, None)` | `(True, reference)`.
  - (3) При правке И7 меняется 1 место: было 2 (Б-2), стало 1. Дифф число уменьшил.
  - (4) 6 аргументов → кортеж; работа — всё правило И7. Глубокий.
  - (5) Потребители — B `f1-*`/`ctx-shadow-*`/`ctx-dependency-*`, V `runner-blob`/`historical-271`. Логику не повторяет.
  - ESSENTIAL. Мелкая лишняя деталь — С-3.
- **`CONTEXT_LIFECYCLE_HOOKS` +3 имени.**
  - (1) И7/И11 и условие R-1291.
  - (2) Нет.
  - (3) lib + `reference.lifecycle_safe` + `prefix_inputs.HOOKS` — прежние три места одного множества. Рост 0, это замысел семьи: эталон и вход живут в зоне architect.
  - (4) Без изменений.
  - (5) Шесть новых клеток.
  - ESSENTIAL.
- **Батарея `c08bfcefb`** (`cases.py` 3 клетки + стаб + `BEFORE_RED`, `prefix_inputs.py` `file:dep`, `reference.py` вычитание, `verify.py` кортеж `bad`, SDACHA/evidence/report) — одним артефактом.
  - (1) Приёмка Б-1.
  - (2) Одноразовые миры в TMPDIR.
  - (3) Регистрация в `cases.py`/LINKS; схема выросла одним видом значения LINKS (кортеж клеток).
  - (4) `evaluate(target, door, case)` прежний.
  - (5) Потребитель — CI-шаг 259.
  - ESSENTIAL: кортеж в LINKS нужен, чтобы стаб требовал все три имени, а не первое. Одна клетка не различила бы снятие только одного имени.

## Карта классов

К-01: чисто — вход: Б-2 закрыт (одно правило И7, §4), `check_provodka.sh --grammar` rc0, `check_spec_ready.sh` OK; полный `check_sdacha.sh --run` — NOT_RUN.
К-02: н/п — sourceCanon не объявлен; слово владельца R-1291 сверено (§8).
К-03: чисто — вход: B `--repo .` 665/0, 264 54/0, 258 `--model` 246/0 и `--stabs` ZHIVYH 0 на перебазированном OBJECT.
К-04: чисто — вход: `git log --format='%an|%cn'` и `--stat` двух коммитов дельты; каждый файл в зоне своего автора.
К-05: чисто — вход: каждая проверка §2–§6 — команда с rc и временем.
К-06: чисто — вход: `except ImportError`/`yaml.YAMLError` → rc2, прочее → `main` rc2 без трассировки (§4).
К-07: чисто — вход: настоящий npm 11.17.0 и lane в пробе §3 и в шести клетках.
К-08: чисто — вход: 5 моих мутаций production, каждая красит свою клетку, сосед GREEN (§6); V `--stabs` 14/14.
К-09: чисто — вход: 10/10 корневых имён `npm ci` по исходнику npm покрыты guard и клетками (§3).
К-10: чисто — вход: `evaluate` сверяет rc, полный вывод, refs и тег на H; `REFS_CHANGED`/`TAG_EFFECT` в мутациях и пробе.
К-11: чисто — вход: свидетель npm/lane `prefix_effect` до субъекта; ожидание из `cases.CASES`.
К-12: чисто — вход: json/yaml/Git plumbing, самописного оракула нет.
К-13: чисто — вход: наружу только whitelist (`[done: ]FAST_TRACK_TEST_CI CONTEXT_NOT_QUALIFIED`, `v1`); stderr V/B/264/258 — 0 байт.
К-14: чисто — вход: честные соседи `lifecycle-{no-scripts,tests-only,nested-unused}` в том же мире с `file:dep` GREEN rc0.
К-15: чисто — вход: мой счёт 130/14/6/20, 665, 54, 246/90 совпал с заявленным.
К-16: чисто — вход: класс рисковый верен; граница R-1291 сверена — корневые хуки вне остатка и теперь закрыты.
К-17: н/п — «АРХИТЕКТУРА: н/п — станционная дверь».

## Сверки

- **СВЕРКА-СТАНДАРТОВ:** н/п. `AGENTS.md` dev-harness не объявляет `docs/ARCHITECTURE.md`/`docs/CODING-STANDARDS.md`.
- **СВЕРКА-АРХИТЕКТУРЫ:** н/п. Контракт: «АРХИТЕКТУРА: н/п — станционная дверь». Модели, `bindings.json`, операций и писателей нет, diff модели отсутствует. Новых модулей нет. Долг уменьшился: снята дублированная ветвь И7 (Б-2).
- **sourceCanon:** не объявлен.
- **Модельный след:** `bash scripts/models_actual.sh --tsv --bind --session Rev259x` → rc0: `reviewer	anthropic/claude-opus-5-5	allowed	Rev259x	3b59616a0f08541900ffa4d6aed377ea1f3dfdd3` (2 строки). Назначение: `config/agent_models.json` roles.reviewer = `audit`.

## Блоки

Нет. Б-1 и Б-2 Rev259v3 закрыты (§3, §4).

## Советы

- **С-3** (implementer; 050, не блок). `qualified_entry` возвращает `(True, None)`/`(True, reference)`, и первый элемент всегда `True`. Поэтому `entry_matched, reference = checked; if not entry_matched: continue` (`:966-968`) — мёртвая ветвь. Проще: `None` | `REFUSED` | `reference`, либо `(confirmed, reference)` без постоянного флага. Исход от этого не меняется. Блоком не ставлю: состояния и второго места правды нет.
- **С-4** (architect; доказательства). `ci_context_v3/SDACHA.md:71` пишет «Сырые stdout/stderr и rc — evidence/». В OBJECT каталога `ci_context_v3/evidence/` нет: 51 файл OBJECT3 при перебазировании не перенесён, `evidence/` игнорируется `.gitignore:31`. `evidence.json` ссылается на `verified_source_sha 5b54c8896`, а такого объекта в копии нет (`fatal: Not a valid object name`). rc и команды в `evidence.json`/`report.json` есть, мой суд опирается на собственные прогоны. Привести строку SDACHA к фактическому месту доказательств.

## Остатки

- ОСТАТОК R-1291 (вариант Б): binding.gyp / `.npmrc script-shell` / install-код зависимостей и workspaces при `npm ci`. Ловец — v4-предмет.
- ОСТАТОК К-14 — не укусил; ОСТАТОК К-16 — не укусил в предъявленном (§8).

## NOT_RUN

- Живой GitHub API merge, продуктовые репозитории (реальный CI Complior-back), релиз harness-stable.
- CI на точном HEAD OBJECT (PR #1871): мной не наблюдался. `pr://1871` без owner/repo не разрешился, а GitHub-контекста в копии нет. Заявление задания «CI зелёный на этом хеше» — не моя мера.
- Полный `check_sdacha.sh --run`, `hygiene.sh`, `qualification_checks.py`, `verify.py --partitions`, B `--model`/`--stabs`/`--catalog`/`--installation`, 258 `--repo .` (по заданию 3 унаследованные prose-клетки), `check_zones.sh`.
- `zamok_predmeta.sh --sudit` и `RED_113_FULL=1` — запрещены заданием.
