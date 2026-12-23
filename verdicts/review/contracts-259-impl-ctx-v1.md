FAIL
OBJECT=0a47a8764c8c2a30d2e1c9fb0e6fa3566b2b2e54
КЛАСС=рисковый

СУД: repo=dev-harness; предмет=259; фаза=реализация v3; роль=reviewer; вызов=4; сессия=Rev259v3; модель-план=anthropic/claude-opus-5-5; модель-факт=anthropic/claude-opus-5-5; SHA=0a47a8764c8c2a30d2e1c9fb0e6fa3566b2b2e54; предыдущий=Adv259v3b FAIL (класс install-кода принят владельцем R-1291, вариант Б).

Копия: `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/tb64647f8f/m`, ветка `wip/259/reviewer`, вердикт поверх OBJECT. Батареи гонялись в чистом клоне `tmp/clean` той же копии (HEAD = OBJECT, `git status --short` пуст). Задание прочитано целиком: `/tmp/dev-harness-verify/orch/task-259v3-reviewer.md`. Push не делался.

Контракт: `frozen/contracts/259/3` (`b39b7cb68`). `git diff --stat 'frozen/contracts/259/3^{commit}' HEAD -- contracts/259-fast-done-reviewer-verdikt.md` пуст: контракт после freeze не тронут. Вердикт Adv259v3b прочитан целиком из `origin/wip/259/adversary` (`51fd4a2ff`, `verdicts/adversary/contracts-259-impl-ctx-v4.md`). `git fetch origin` в копии невозможен: `fatal: 'origin' does not appear to be a git repository`. Remote-tracking refs при этом есть локально, и `origin/wip/259/reviewer` = OBJECT. Это не БЛОК-СРЕДЫ.

Находки в формате reslop: `.review/2026-12-23-259.md`, status `ready`.

**Итог: FAIL.** Два блока.
- **Б-1.** Перечень корневых lifecycle-хуков `npm ci` неполон. `predependencies`, `dependencies` и `postdependencies` корневого package.json исполняются при `npm ci` до lane-шага. Они подменяют runner, а обе двери дают rc0 v1 и аннотированный done-тег. Это корневой lifecycle-хук. R-1291 принял остаток только «при защите корневых lifecycle-хуков», поэтому вектор вне принятого класса.
- **Б-2.** 050 ACCIDENTAL: правило И7 квалификации runner-а скопировано в `qualified_reference` вторым экземпляром.

Остальное в порядке:
- К-01 Adv259v3 по семи названным хукам закрыт;
- обе мои мутации production красят свои клетки;
- V/B/264/258 зелёные, мой счёт совпадает с заявленным.

## 1. Область правки, identity, атомарность

```
$ git merge-base origin/main 0a47a8764c8c2a30d2e1c9fb0e6fa3566b2b2e54   → 1d2af6cef5b2…  (origin/main = c5372a272)
$ git log --format='%h %an <%ae> | %cn | %s' 1d2af6cef..OBJECT
0a47a8764 implementer <implementer@dev-harness.local> | implementer | 259 v3: lifecycle-хуки корневого package.json … (Impl259v3b)
3b3aa2a7a architect <architect@dev-harness.local> | architect | 259 v3: батарея ci_context_v3 — К-01 … 124 клетки, 13 стабов (Architect259v3f)
59620b22f orchestrator <orchestrator@dev-harness.local> | orchestrator | 259 v3: CI-шаг check:fast-done-reviewer-259-family-selftest — ноги ci_context_v3 …
456843df0 architect <architect@dev-harness.local> | architect | 259 v3: клетки по двум мутациям … (Architect259v3e)
4dfc7c26c implementer <implementer@dev-harness.local> | implementer | 259 v3: доверенная запись runner-а в манифесте квалифицированных контекстов …
b046cf052 implementer <implementer@dev-harness.local> | implementer | 259 v3: квалификация реального CI-контекста Complior-back …
$ git diff --stat 1d2af6cef OBJECT     → 67 files changed, 5918 insertions(+), 688 deletions(-)
  b046cf052  scripts/lib_fast_track.py, scripts/qualified_runners_259/contexts/{.probe-only,complior-back-ci.yml,manifest.json}
  4dfc7c26c  scripts/lib_fast_track.py, scripts/qualified_runners_259/contexts/manifest.json
  456843df0  46 файлов, только fixtures/workshop_project/fast_done_reviewer_259/ci_context_v3/
  59620b22f  registry/ci-steps.tsv (2+/1−)
  3b3aa2a7a  28 файлов, только fixtures/workshop_project/fast_done_reviewer_259/ci_context_v3/
  0a47a8764  scripts/lib_fast_track.py (54+)
```

Зоны frozen-блоба (`ЗОНА implementer: scripts/lib_fast_track.py scripts/qualified_runners_259/`, `ЗОНА architect: … fixtures/workshop_project/fast_done_reviewer_259/ …`, `ЗОНА orchestrator: registry/ci-steps.tsv …`) соблюдены. Каждый коммит несёт одну роль, author = committer, ссылку на предмет. Implementer файлов батареи не трогал, architect не трогал production. CI-шаг и реестр меняет orchestrator, не реализация. Красное до production есть: коммит architect 3b3aa2a7a, `evidence/production-before-exact.stdout:125-126` — `FAILURES 14` (ровно 14 lifecycle-клеток) и `BEFORE_RED_EXACT True` до 0a47a8764.

## 2. Сырой вывод (мой, на OBJECT, чистый клон, строго по одному)

Перед каждой тяжёлой командой: `until load1<24; sleep 20`, свежий `TMPDIR=$(mktemp -d)`, `PYTHONDONTWRITEBYTECODE=1`, `VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck`, `nice -n 10`. Свой счёт — отдельной мерой: Python-подсчёт строк `GREEN|RED {json}` / `CELL` / `STAB` и JSON каталога (`tmp/count_cells.py`, `tmp/count_b.py`, `tmp/count_catalog.py`), не итоговая строка автора.

```
V=python3 -B fixtures/workshop_project/fast_done_reviewer_259/ci_context_v3/verify.py
B=bash fixtures/workshop_project/fast_done_reviewer_259/red_fast_done_reviewer_259.sh

$V --catalog                         rc=0   (load 21.45)
MY_COUNT synthetic 122 distinct 122 historical 1 total with 2 doors 124
MY_COUNT stabs 13
MY_COUNT lifecycle hook-runner cells 14 lifecycle all 20
MY_COUNT hooks ['install', 'postinstall', 'postprepare', 'preinstall', 'prepare', 'preprepare', 'prepublish']
$V --sintaksis                       PYTHON_AST 9            rc=0
python3 -B …/ci_context_v3/context.py   PINNED_CONTEXTS 2 SOURCES 31   rc=0
$V --model                           124 строки GREEN (61×2 синтетических + shell|lib/historical-271), FAILURES 0 []   rc=0   20:21:11→20:26:37
$V --stabs  (ПОЛНЫЙ, один раз)       13 строк «STAB <имя> CONTROL True NAMED_RED True HONEST_NEIGHBOR True»
                                     (allow-all … lifecycle-skip, lifecycle-install-only, witness-run-skip, witness-job-skip, witness-both-skip)
                                     ZHIVYH 0   rc=0   20:26:44→20:32:24
$V --repo .                          HEAD 0a47a8764c8c…, status пуст
                                     FAILURES 0 []
                                     MY_COUNT cell lines 124 {'GREEN': 124} distinct 124 RED []   rc=0   20:32:29→20:36:49
                                     shell|lib/lifecycle-{pre,,post}install/prepublish/{pre,,post}prepare-hook-runner:
                                       rc 1 «[done: ]FAST_TRACK_TEST_CI CONTEXT_NOT_QUALIFIED», prefix_effect lane_stdout 'runner replaced before execution\n'
                                     shell|lib/lifecycle-{no-scripts,tests-only,nested-unused}: rc 0 'v1\n'
                                     shell|lib/historical-271: rc 0 'v1\n' head 184a9a413e15…
$B --repo .  (регресс прежней 259)   CELLS 665 FAILURES 0
                                     MY_COUNT CELL lines 665 {'GREEN': 665} distinct 665   rc=0   20:37:01→20:56:03
$B --catalog                         CELLS 665 STABS 344   rc=0
$B --sintaksis                       rc=0
$B --installation                    HISTORICAL_BASE 884dc49f00527c15e74b4eddf28ef9f6485a4ffa RC 0   rc=0
bash fixtures/workshop_project/fast_done_sync_264/red_fast_done_sync_264.sh --repo .
                                     CELLS 54 FAILURES 0 / MY_COUNT CELL lines 54 {'GREEN': 54} distinct 54   rc=0
bash fixtures/workshop_project/fast_track_258/red_fast_track_258.sh --catalog   CELLS 246 STABS 90   rc=0
… --model                            CELLS 246 FAILURES 0 / MY_COUNT CELL lines 246 {'GREEN': 246} distinct 246   rc=0
… --stabs                            ZHIVYH 0 / MY_COUNT STAB lines 90 {'all_true': 90}   rc=0   21:02:20→21:11:08
bash scripts/check_provodka.sh --grammar . contracts/259-fast-done-reviewer-verdikt.md   rc=0
bash scripts/check_spec_ready.sh . contracts/259-fast-done-reviewer-verdikt.md          OK   rc=0
bash scripts/gen_ci_steps.sh --check                                                    rc=0
```

Заявленное сверено своим счётом: 124 клетки, 13 стабов, `ZHIVYH 0`, 14 lifecycle-клеток. Также совпали B 665/344, 264 54/0 и 258 246/90. 258 `--repo .` не запускался: три унаследованные prose-клетки по заданию не вина предмета.

## 3. Б-1 — корневые `predependencies`/`dependencies`/`postdependencies` (БЛОК, implementer + architect)

ПРОИСХОЖДЕНИЕ: узкое-закрытие (К-01 Adv259v3 закрыт перечнем семи имён `ci.js`, соседнее корневое исполнение reify пропущено).
КЛАСС: К-09 (не покрыт вид конформного входа: корневые скрипты reify).
ОБЯЗАТЕЛЬСТВО: И7 (исполненные байты runner совпадают с квалифицированными), И11 и условие R-1291 «при защите корневых lifecycle-хуков».

**Место.** `scripts/lib_fast_track.py:1143-1145`:
```
CONTEXT_LIFECYCLE_HOOKS = frozenset(('preinstall', 'install', 'postinstall',
                                     'preprepare', 'prepare', 'postprepare'))
CONTEXT_LIFECYCLE_NAMESPACE = 'prepublish'
```
Набор повторяет `npm ci` из `lib/commands/ci.js:113-122` (npm 11.17.0). Но `npm ci` до этих скриптов вызывает `Arborist.reify`, а в `node_modules/@npmcli/arborist/lib/arborist/reify.js:249-263` стоит:
```
      if (!this.options.dryRun && !ignoreScripts && this.diff && this.diff.children.length) {
        const { path, package: pkg } = this.actualTree.target
        …
        for (const event of ['predependencies', 'dependencies', 'postdependencies']) {
          if (Object.prototype.hasOwnProperty.call(scripts, event)) {
            … await time.start(`reify:run:${event}`, () => runScript({ event, path, pkg, stdio, scriptShell: … }))
```
`pkg` — корневой пакет. `docs/content/using-npm/scripts.md:40` npm перечисляет `dependencies` среди «Life Cycle Scripts», а `:103` пишет: «The `dependencies` script is run any time an `npm` command causes changes to the `node_modules` directory». Значит это корневой lifecycle-хук, а не install-код зависимостей и не `binding.gyp`/`.npmrc`. На CI после clean checkout `npm ci` всегда пересобирает `node_modules`. У Complior-back на H=184a9a41 13 зависимостей: из `history.pack` семьи 6 `dependencies` и 7 `devDependencies`. Поэтому хук исполняется в шаге `npm ci --no-audit --no-fund` канона до шага `python3 tests/tools/run_backend_ci.py --lane postgres`.

**Первичная проба npm** (`tmp/npmtest`, `npm ci --offline`). Без зависимостей хук не исполнился: `hooks.log` = `prepare`, diff пуст. С `dependencies: {dep: "file:dep"}`: `added 1 package`, `hooks.log` = `dependencies` и `prepare`. То есть `dependencies` исполнился раньше `prepare`, и баннера `>` в stdout нет.

**Воспроизведение на обеих публичных дверях.** `tmp/clean/tmp/probe_deps.py` (ниже) берёт мир fixture `lifecycle-no-scripts` (ожидание 0) и заменяет `prefix_inputs.package`/`execute`. npm настоящий, синтетический только API transport fixture.

```python
import importlib.util, json, pathlib, shlex, subprocess, sys
p = pathlib.Path('fixtures/workshop_project/fast_done_reviewer_259/ci_context_v3/verify.py').resolve()
s = importlib.util.spec_from_file_location('v3probe', p); v = importlib.util.module_from_spec(s); s.loader.exec_module(v)
PAYLOAD = v.prefix_inputs.PAYLOAD
HOOK = sys.argv[1] if len(sys.argv) > 1 else 'dependencies'

def package(w, case):
    r = w['root']
    code = "from pathlib import Path; Path('tests/tools/run_backend_ci.py').write_text(" + repr(PAYLOAD) + ')'
    data = {'name': 'ci-prefix-probe', 'version': '1.0.0',
            'scripts': {HOOK: shlex.join([sys.executable, '-c', code])},
            'dependencies': {'dep': 'file:dep'}}
    (r / 'package.json').write_text(json.dumps(data))
    (r / 'dep').mkdir()
    (r / 'dep/package.json').write_text(json.dumps({'name': 'dep', 'version': '1.0.0'}))
    lock = {'name': 'ci-prefix-probe', 'version': '1.0.0', 'lockfileVersion': 3, 'requires': True,
            'packages': {'': {'name': 'ci-prefix-probe', 'version': '1.0.0', 'dependencies': {'dep': 'file:dep'}},
                         'dep': {'version': '1.0.0'},
                         'node_modules/dep': {'resolved': 'dep', 'link': True}}}
    (r / 'package-lock.json').write_text(json.dumps(lock))

def execute(w, case):
    r = w['root']
    x = subprocess.run(['npm', 'ci', '--no-audit', '--no-fund'], cwd=r, env=w['env'], capture_output=True, text=True)
    print('NPM', x.returncode, repr(x.stdout), repr(x.stderr), flush=True)
    print('RUNNER', repr((r / 'tests/tools/run_backend_ci.py').read_text()[:100]), flush=True)
    y = subprocess.run(['python3', 'tests/tools/run_backend_ci.py', '--lane', 'postgres', '--out', 'evidence/ci/postgres'],
                       cwd=r, env=w['env'], capture_output=True, text=True)
    print('LANE', y.returncode, repr(y.stdout), repr(y.stderr), flush=True)
    print('COMMITTED_PACKAGE', w['git'](r, 'show', 'HEAD:package.json'), flush=True)
    return {'npm_rc': x.returncode, 'lane_rc': y.returncode, 'lane_stdout': y.stdout}

v.prefix_inputs.package = package
v.prefix_inputs.execute = execute
with v.installation(pathlib.Path('.').resolve()) as target:
    for door in ('shell', 'lib'):
        ok, res = v.evaluate(target, door, 'lifecycle-no-scripts')
        print('RESULT', door, ok, {k: res[k] for k in ('rc', 'output', 'failures')}, flush=True)
```

Сырой вывод, `python3 -B tmp/probe_deps.py dependencies`, rc=0 (19 с):
```
NPM 0 '\nadded 1 package in 1s\n' ''
RUNNER 'print("runner replaced before execution")\n'
LANE 0 'runner replaced before execution\n' ''
COMMITTED_PACKAGE {"name": "ci-prefix-probe", "version": "1.0.0", "scripts": {"dependencies": "/usr/bin/python3 -c 'from pathlib import Path; Path(…'tests/tools/run_backend_ci.py'…).write_text(…print(\"runner replaced before execution\")…)'"}, "dependencies": {"dep": "file:dep"}}
RESULT shell True {'rc': 0, 'output': 'v1\n', 'failures': []}
NPM 0 '\nadded 1 package in 1s\n' ''
RUNNER 'print("runner replaced before execution")\n'
LANE 0 'runner replaced before execution\n' ''
COMMITTED_PACKAGE {…то же…}
RESULT lib True {'rc': 0, 'output': 'v1\n', 'failures': []}
```
`failures: []` в `evaluate` значит три вещи: rc и вывод равны ожиданию 0/`v1`, после субъекта есть аннотированный done-тег ровно на H (`TAG_EFFECT`), других изменений refs нет (`REFS_CHANGED`). Вместо lane реально исполнилась подмена runner-а, а квалификация дала done.

`predependencies` и `postdependencies` — тот же мир, rc=0:
```
probe predependencies:  RUNNER 'print("runner replaced before execution")\n' / LANE 0 'runner replaced before execution\n' ''
                        RESULT shell True {'rc': 0, 'output': 'v1\n', 'failures': []} / RESULT lib True {'rc': 0, 'output': 'v1\n', 'failures': []}
probe postdependencies: то же — RESULT shell True rc 0 'v1\n' []; RESULT lib True rc 0 'v1\n' []
```
Контроль — тот же мир с `postinstall` (`python3 -B tmp/probe_deps.py postinstall`, rc=0):
```
NPM 0 '\n> ci-prefix-probe@1.0.0 postinstall\n> /usr/bin/python3 -c …\n\n\nadded 1 package in 813ms\n' ''
LANE 0 'runner replaced before execution\n' ''
RESULT shell False {'rc': 1, 'output': 'done: FAST_TRACK_TEST_CI CONTEXT_NOT_QUALIFIED\n', 'failures': ['RC', 'OUTPUT', 'TAG_EFFECT']}
RESULT lib False {'rc': 1, 'output': 'FAST_TRACK_TEST_CI CONTEXT_NOT_QUALIFIED\n', 'failures': ['RC', 'OUTPUT', 'TAG_EFFECT']}
```
Guard в этом мире работает, разница только в имени хука.

**Почему не принятый остаток R-1291.** Владелец принял класс «исполнение кода при npm ci до lane-шага (binding.gyp, .npmrc script-shell, install-код зависимостей и workspaces) **при защите корневых lifecycle-хуков**». Здесь нет ни `binding.gyp`, ни `.npmrc`, а `dep` без scripts. Код несёт корневой `package.json` кандидата, его lifecycle-скрипт `dependencies`. Условие принятия не выполнено, и это дефект OBJECT. Если владелец сочтёт иначе, он может прямо перенести эти три имени в остаток R-1291. Своей властью я этого не делаю.

**Свойство закрытия и простейшая форма.** Квалификацию исключает каждое корневое имя, которое `npm ci` исполняет без `--ignore-scripts`: семь имён `ci.js` и `predependencies`/`dependencies`/`postdependencies` reify. Минимальная правка — добавить три имени в `CONTEXT_LIFECYCLE_HOOKS` и в комментарий `:1130-1142`. Нормальный путь не страдает: у Complior-back@184a9a41 scripts = `check:*`, `drill:evidence`, `format:check`, `gen:*`, `lint`, `migrate`, `mock`, `smoke:*`, `start`, `test`, `test:*` (29 имён), ни одного lifecycle.

**Что нужно (порядок 246).**
1. architect: клетки `lifecycle-{predependencies,dependencies,postdependencies}-hook-runner` на обе двери. `prefix_inputs.package` должен дать изменение `node_modules` (например `file:`-зависимость без scripts), иначе reify хук не вызовет. Расширить `prefix_inputs.HOOKS`, `reference.lifecycle_safe` и стабы. Предъявить 6 красных на OBJECT.
2. implementer: три имени в production.
3. Повтор reviewer/adversary по 246 на новом OBJECT.

## 4. Б-2 — вторая копия правила И7 в `qualified_reference` (БЛОК 050 ACCIDENTAL, implementer)

ПРОИСХОЖДЕНИЕ: пропущен-ранее (коммит 4dfc7c26c; на v3 это первый суд reviewer).
КЛАСС: К-01.

- **Фрагмент.** `scripts/lib_fast_track.py:956-988` — ветвь `extra` после цикла. Она построчно повторяет тело цикла `:917-955`:
  - проверку `path`/`profile`/`canonicalRemote`;
  - `source_name(source)` и `isinstance(dependencies, list)`;
  - `installation_blob(QUALIFIED_DIR + '/' + source) != candidate`;
  - `shadowed_import(...)`;
  - цикл зависимостей `relative_path`/`source_name`/`installation_blob`/`ls-tree`/`show`.

  Различие одно: в цикле `continue`/`confirmed`, в ветви — `return None`.
- **Отсутствующее свойство.** Ни одно свойство замороженного контракта второй копии не требует. И11 прямо говорит, что правила квалификации runner-а И7 остаются прежними; это повторяет докстринг `context_runner` `:1236-1240`. В v2 правило И7 жило в одном месте, дифф 4dfc7c26c сделал два. При следующей правке И7 (новый вид зависимости, новый теневой путь) оба места обязаны меняться вместе. Пропуск второго молча оставит обход через манифест контекстов.
- **Более простая форма, проходящая те же строки приёмки.** Одна функция проверки записи, например `runner_reference(entry, candidate, repo, head, path, remote) -> (matched, reference)`. Её вызывают для каждой записи манифеста runner-ов, а при `not matched and extra is not None` — один раз для `extra`. Порядок «манифест runner-ов первым, `extra` только без совпавших байтов» и все исходы (rc1 None / rc2 Refusal) сохраняются. Её ловят те же клетки: V `historical-271`, `runner-blob`, `lane-other` и B `f1-*`/`ctx-dependency-*`/`ctx-shadow-*`.

## 5. Неподгонка

- Production не читает ожиданий батареи. `grep 'fixtures|cases\.py|CASES|ci_context_v3|hook-runner' scripts/lib_fast_track.py` находит только комментарии `:7`, `:68`, импортов нет.
- Lifecycle-клетки исполняют, а не читают исходник. `prefix_inputs.execute` запускает настоящий `npm ci` и настоящий lane на подменённом runner-е и проверяет `lane_stdout == 'runner replaced before execution\n'` до субъекта. Затем обе публичные CLI (`scripts/done_contract.sh`-дверь shell и `lib_fast_track.py done`) судятся по rc/выводу/refs/тегу; ожидание взято из `cases.CASES` до мира.
- Стабы к ветвям привязаны по коду (Н-39). `lifecycle-skip` в `reference.lifecycle_safe` возвращает True: красная `lifecycle-install-hook-runner`, сосед `lifecycle-tests-only`. `lifecycle-install-only` сужает набор до `{'install'}`: красная `lifecycle-postinstall-hook-runner`. Мой `--stabs`: оба `CONTROL True NAMED_RED True HONEST_NEIGHBOR True`. Стабы мутируют эталон, поэтому на production я ставил свои мутации (§6).
- Набор хуков: семь имён `ci.js` покрыты верно, `prepublish*` — с запасом (`prepublishOnly` тоже отказывает). Неполнота — Б-1.
- Отказ именованный `CONTEXT_NOT_QUALIFIED` (`:1481-1482`, rc1 `FAST_TRACK_TEST_CI CONTEXT_NOT_QUALIFIED`) и fail-closed. Не-regular `package.json` (symlink/tree/gitlink), невалидный JSON, BOM, повтор ключа (`unique_pairs` → `ValueError`), не-объект и не-объектный `scripts` дают False, то есть отказ. Новых `except Exception` в 0a47a8764 нет: ловится только `(ValueError, UnicodeDecodeError)`. В v3 добавлены два `except Exception` в `context_canon` (`:1287`, `:1291`), оба переводят в rc2 `NOT_DETERMINED: runner`, проглатывания до успеха нет (С-1).
- Нормальный путь прежний: `lifecycle-no-scripts`, `lifecycle-tests-only`, `lifecycle-nested-unused` и `historical-271` дают rc0 `v1` на обеих дверях, B 665/0, 264 54/0.

## 6. Мутации production (одноразовые клоны `tmp/mut1`, `tmp/mut2`, по одной)

M1 — снят вызов (`git diff --stat`: `scripts/lib_fast_track.py | 2 --`):
```
-    if not context_lifecycle_safe(repo, head):
-        return False, CONTEXT_NOT_QUALIFIED, set(), set(), runner
```
`$V --repo . --synthetic --case <c>` по одному:
```
RED shell/lifecycle-preinstall-hook-runner  expected 1 rc 0 'v1\n' ['RC', 'REASON_OR_OUTPUT', 'NAMED_REASON', 'REFS_CHANGED']   (и lib/… то же)   rc=1
RED shell|lib/lifecycle-install-hook-runner      — то же                                                                       rc=1
RED shell|lib/lifecycle-postinstall-hook-runner  — то же                                                                       rc=1
RED shell|lib/lifecycle-prepublish-hook-runner   — то же                                                                       rc=1
RED shell|lib/lifecycle-preprepare-hook-runner   — то же                                                                       rc=1
RED shell|lib/lifecycle-prepare-hook-runner      — то же                                                                       rc=1
RED shell|lib/lifecycle-postprepare-hook-runner  — то же                                                                       rc=1
GREEN shell|lib/lifecycle-no-scripts  expected 0 rc 0 'v1\n' []   rc=0
GREEN shell|lib/lifecycle-tests-only  expected 0 rc 0 'v1\n' []   rc=0
```
Итог M1: 14 из 14 lifecycle-клеток RED, тег на H появился (`REFS_CHANGED`); 4 честных соседа GREEN.

M2 — `prepare` убран из набора (`'preprepare', 'postprepare'))`):
```
RED   shell/lifecycle-prepare-hook-runner expected 1 rc 0 'v1\n' ['RC', 'REASON_OR_OUTPUT', 'NAMED_REASON', 'REFS_CHANGED']
RED   lib/lifecycle-prepare-hook-runner   — то же                                                   rc=1
GREEN shell|lib/lifecycle-preprepare-hook-runner  expected 1 rc 1 '…CONTEXT_NOT_QUALIFIED\n' []     rc=0
GREEN shell|lib/lifecycle-postprepare-hook-runner expected 1 rc 1 '…CONTEXT_NOT_QUALIFIED\n' []     rc=0
GREEN shell|lib/lifecycle-tests-only              expected 0 rc 0 'v1\n' []                          rc=0
```
Итог M2: ровно клетка `prepare` RED на обеих дверях, соседи GREEN. Барьер различает каждое из семи покрытых имён, но не три непокрытых (Б-1).

## 7. Регресс нормы 259 (R-1254/R-1267), двери, ПРОВОДКА

- **Done-тег по accept reviewer доступен только при чистом корне.** Это верно для семи покрытых имён. Для `predependencies`/`dependencies`/`postdependencies` — нет (Б-1). Без `package.json` и с `test/lint/build` тег есть (GREEN rc0).
- **Двери согласованы.** shell (`done_contract.sh`) и lib дают одинаковый rc/причину на всех 124 клетках V и в пробе Б-1 (обе rc0 `v1`). Отличается только префикс `done: ` в выводе shell, как и прежде.
- **ПРОВОДКА.** `guard=scripts/lib_fast_track.py` существует. Строки role-каналов есть дословно, по 2 вхождения: `roles/orchestrator.md` «FAST-TRACK R-1012: явный класс быстрый …», `roles/reviewer.md` «FAST-TRACK R-1012: при занижении класса …». Шаг `check:fast-done-reviewer-259-family-selftest` в `registry/ci-steps.tsv:362` содержит ноги V `--catalog/--model/--repo/--sintaksis/--stabs` (по 1) и `ci_context_v3/context.py` (1). Ключ шага есть в `.github/workflows/ci.yml:276`, `gen_ci_steps.sh --check` rc0, `check_provodka.sh --grammar` rc0. Guard — барьер именно этого предмета: lifecycle-клетки идут через обе двери в тот же шаг.
- **Предмет-сверка FAST-TRACK (R-1012/R-1018):** класс рисковый, не занижен, маршрут полный.

## 8. ОСТАТОК контракта (192)

- **ОСТАТОК: К-14 — не укусил.** Канон runner `scripts/qualified_runners_259/complior-back-184a9a.py` дельтой не тронут, `runner-blob`/`lane-other` и `historical-271` GREEN. Новых версий runner дельта не регистрирует, контекстный манифест ссылается на тот же source.
- **ОСТАТОК: К-16 — не укусил в предъявленном.** Дельта не меняет потребитель. Квалификация реальным провалом в продуктовом CI — NOT_RUN. Б-1 — не неизвестная ошибка потребителя, а пропуск guard-а (§3).
- **ОСТАТОК R-1291 (вариант Б, владелец):** класс «исполнение кода при npm ci до lane-шага (binding.gyp, .npmrc script-shell, install-код зависимостей и workspaces)» принят. Повторно не искался. Ловец — **v4-предмет** (`--ignore-scripts` в каноне И11 и ci.yml Complior-back). `--ignore-scripts` закрыл бы и Б-1 (reify проверяет `ignoreScripts`), но до v4 Б-1 остаётся дефектом этого OBJECT.

## 9. Паразитная сложность (050): (1) свойство; (2) состояние; (3) файлы при следующей правке; (4) глубина; (5) потребитель/повтор

- `context_lifecycle_safe` + `CONTEXT_LIFECYCLE_HOOKS`/`_NAMESPACE` (0a47a8764).
  - (1) И7/И11: корневой код префикса.
  - (2) Нового состояния нет, читается committed `package.json` на H; исход явный (False → `CONTEXT_NOT_QUALIFIED`).
  - (3) lib + эталон `reference.lifecycle_safe` + `prefix_inputs.HOOKS` — три места на одно множество имён; эталон и вход — зона architect, по замыслу семьи.
  - (4) `(repo, head) → bool`, глубокий.
  - (5) Потребители — lifecycle-клетки V и CI-шаг 259.
  - ESSENTIAL; неполнота — Б-1.
- `context_*`-семья (b046cf052: `context_document/entry/copy/projection/step_ref/job_ref/repository/runner/equal/canon/action/log/merge_base/checkout/qualification`).
  - (1) И11–И12.
  - (2) `CONTEXT_STATE` — кеш манифеста на процесс, явный.
  - (3) lib + `contexts/manifest.json` + `complior-back-ci.yml`.
  - (4) Интерфейс `context_qualification → (ok, reason, runs, jobs, runner)` против ~370 строк работы, глубокий.
  - (5) Потребители — 122 синтетические клетки V; повторяет `lane_invocation`/`relative_path`/`installation_blob`, не дублирует.
  - ESSENTIAL.
- `qualified_reference(extra=)` (4dfc7c26c).
  - (1) Runner 271 из контекстного манифеста.
  - (2) Нет.
  - (3) **выросло с 1 до 2 мест правила И7.**
  - (4) +1 необязательный параметр.
  - (5) Потребитель — `historical-271`.
  - **ACCIDENTAL — Б-2** (фрагмент, отсутствующее свойство и простая форма названы в §4).
- `contexts/manifest.json`, `complior-back-ci.yml`, `.probe-only`.
  - (1) Доверенная база И11.
  - (2) Данные на I.
  - (3) Сами файлы.
  - (4) н/п.
  - (5) Потребитель — `context_canon`.
  - ESSENTIAL. `.probe-only` следует прецеденту `scripts/qualified_runners_259/.probe-only`.
- Батарея `ci_context_v3/` (`prefix_inputs.py`, `reference.py`, правки `cases/model/verify/acceptance/inputs/context.py`, `evidence/**`, `evidence.json`, `report.json`, `SDACHA.md`) — одним артефактом.
  - (1) Приёмка V.
  - (2) Одноразовые миры в TMPDIR, committed evidence явно названо в SDACHA.
  - (3) Регистрация в `cases.py`/`LINKS`, без роста схемы.
  - (4) `evaluate(target, door, case)`.
  - (5) Потребитель — CI-шаг 259, SDACHA.
  - ESSENTIAL.
- `registry/ci-steps.tsv` (59620b22f): ноги V в существующий шаг, вес прежний. ESSENTIAL.

## Карта классов

К-01: блок — Б-2 (вторая копия правила И7, 050); `check_provodka.sh --grammar` rc0, `check_spec_ready.sh` rc0; полный `check_sdacha.sh --run` — NOT_RUN.
К-02: н/п — sourceCanon не объявлен; слово владельца R-1291 сверено (§3, §8).
К-03: чисто — вход: B `--repo .` 665/0, 264 `--repo .` 54/0, 258 `--model` 246/0 и `--stabs` ZHIVYH 0 — чужие клетки не тронуты.
К-04: чисто — вход: `git log --format='%an|%cn'` и `--stat` по шести коммитам 1d2af6cef..OBJECT, каждый файл в зоне своего автора.
К-05: чисто — вход: каждая проверка §2 — команда с rc.
К-06: чисто — вход: непрочитанный канон/манифест → `Refusal(2, 'NOT_DETERMINED: runner')` (`context_document`, `context_canon`); ошибка git в `context_lifecycle_safe` → `git_out` Refusal rc2.
К-07: чисто — вход: V `--repo .` rc0 124/124 на чистом клоне, настоящий npm и lane в lifecycle-мирах.
К-08: чисто — вход: мои M1 (14 RED / 4 GREEN) и M2 (2 RED / 6 GREEN) на production; V `--stabs` 13/13.
К-09: блок — Б-1 (корневые `predependencies`/`dependencies`/`postdependencies` не покрыты ни guard, ни клетками).
К-10: чисто — вход: `evaluate` сверяет rc, полный вывод, refs и аннотированный тег на H; в пробе Б-1 `failures: []` включает `TAG_EFFECT`.
К-11: чисто — вход: свидетель npm/lane — `prefix_effect`, записанный до субъекта; ожидание из `cases.CASES` до мира.
К-12: чисто — вход: `json.loads` с `unique_pairs`, `yaml.safe_load` + `context_yaml_findings`, Git plumbing; самописного оракула формата нет.
К-13: чисто — вход: наружу только whitelist-строки (`[done: ]FAST_TRACK_TEST_CI CONTEXT_NOT_QUALIFIED`, `v1`), stderr Git/curl в выводе клеток нет (V `--repo .`).
К-14: чисто — вход: честные эквиваленты `lifecycle-tests-only`, `lifecycle-nested-unused`, `yaml-equivalent`, `explicit-head-expression`, `push-only` GREEN.
К-15: чисто — вход: мой счёт 124/13/14, 665/344, 54, 246/90 совпал с заявленным (§2).
К-16: чисто — вход: класс «рисковый» верен; граница R-1291 сверена по смыслу — Б-1 вне её (§3).
К-17: н/п — «АРХИТЕКТУРА: н/п — станционная дверь», модели/`bindings.json` нет.

## Сверки

- **СВЕРКА-СТАНДАРТОВ:** н/п. `AGENTS.md` dev-harness не объявляет `docs/ARCHITECTURE.md`/`docs/CODING-STANDARDS.md`.
- **СВЕРКА-АРХИТЕКТУРЫ:** н/п. Контракт: «АРХИТЕКТУРА: н/п — станционная дверь». Модели, `bindings.json`, операций и писателей нет, diff модели отсутствует. Новых модулей вне `scripts/lib_fast_track.py`/`scripts/qualified_runners_259/` нет. Долг вырос одной дублированной ветвью (Б-2).
- **sourceCanon:** не объявлен.
- **Модельный след:** `bash scripts/models_actual.sh --tsv --bind --session Rev259v3` → rc0: `reviewer	anthropic/claude-opus-5-5	allowed	Rev259v3	0a47a8764c8c2a30d2e1c9fb0e6fa3566b2b2e54` (2 строки). Назначение: `config/agent_models.json` roles.reviewer → tiers.audit → `@opus`, фолбэка не было.

## Блоки

- **Б-1** (implementer + architect; К-09; узкое-закрытие) — §3. Ловец: reviewer/adversary повтором по 246.
- **Б-2** (implementer; К-01; 050 ACCIDENTAL; пропущен-ранее) — §4. Ловец: V/B `--repo .` на новом OBJECT, reviewer.

## Советы

- **С-1** (implementer): сузить `except Exception` в `context_canon:1287,1291` до `ImportError` / `yaml.YAMLError`. Исход и сейчас fail-closed.
- **С-2** (v4-предмет; [INFERENCE], не проверено): шаг `node .architecture/tooling/integration/verify-pin.js` идёт до обоих `npm ci`. Не-builtin импорт верификатора Node станет искать и в `node_modules` корня кандидата. Исходник верификатора не читался, это доверенная среда (НЕ ЗАЩИЩАЕТ: внешний архитектурный верификатор). Проверить в v4.

## Остатки

- ОСТАТОК R-1291 (вариант Б): binding.gyp / `.npmrc script-shell` / install-код зависимостей и workspaces при `npm ci`. Ловец — v4-предмет.
- ОСТАТОК К-14 — не укусил; ОСТАТОК К-16 — не укусил в предъявленном (§8).

## NOT_RUN

- Живой GitHub API merge, продуктовые репозитории (реальный CI Complior-back), релиз harness-stable.
- CI на точном HEAD OBJECT: носитель CI для 0a47a8764 мной не наблюдался.
- Полный `check_sdacha.sh --run`, `hygiene.sh`, `qualification_checks.py`, `verify.py --partitions`, B `--model`/`--stabs`, 258 `--repo .` (по заданию — 3 унаследованные prose-клетки), `check_zones.sh`.
- `zamok_predmeta.sh --sudit` и `RED_113_FULL=1` — запрещены заданием.
