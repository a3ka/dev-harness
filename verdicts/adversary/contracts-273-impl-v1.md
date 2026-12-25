accept
OBJECT=76005e6a9c099296acdc5f1dcf7b900a049d7e2b
КЛАСС=рисковый
СУД: repo=dev-harness; предмет=273; фаза=реализация (замороженный 273/1); роль=adversary; вызов=1; сессия=Adv273a; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=76005e6a9c099296acdc5f1dcf7b900a049d7e2b; предыдущий=-

Блокирующего нарушения предъявленного production на OBJECT не обнаружено. Ниже отдельно назван реально пробитый остаток батареи: политика `config/judges-policy.json` — `testFinding=residual`, а сам контракт прямо исключает production runner pins из защиты fixture-only проверки. Это не утверждение, что изменённый runner допустим по И1.

## Остатки и обманные реализации

ОСТАТОК: К-11 — укусил. `trusted.installation` заменяет production-реестр и pins синтетическим набором, поэтому B не замечает изменения производственного эталона runner. В одноразовом `git clone --local --no-hardlinks "$PWD" "$PWD/tmp/mut273"` к `scripts/qualified_runners_259/complior-back-184a9a.py` добавлена строка `# adversarial changed pin`, остальные байты не изменены; `B --repo "$PWD/tmp/mut273"` → rc0, `CELLS 60 FAILURES 0`. Без мутации полный production-контроль тоже зелёный. Причина — `fixtures/workshop_project/fast_done_reviewer_259/trusted.py:installation` перезаписывает fixture pins, а `canon.py` проверяет binding contexts/manifest, но не production runner bytes. Это свидетельство слабости B, а не дефект предъявленного OBJECT: `git diff --name-only f4d9bb49b57eb255a34046098e7dd03491d3103e OBJECT -- scripts/qualified_runners_259/manifest.json scripts/qualified_runners_259/complior-back-184a9a.py scripts/qualified_runners_259/contexts/manifest.json` → rc0, пусто. В очередь architect: независимая проверка production pins, если желательна сверх явно названного остатка; reviewer сверяет происхождение и зону. Изменение кода зависимости после установки, компрометация TCB и продуктовый CI отдельно исключены контрактом и здесь не объявляются проверенными.

ОСТАТОК: К-08 — не укусил в предъявленной адресной пробе. В том же клоне добавлен `return True` в начало `context_lifecycle_safe`; `B --repo "$PWD/tmp/mut273"` → rc1, `CELLS 60 FAILURES 2`: только `shell/root-hook-defense` и `lib/root-hook-defense`, обе дают недопустимые rc0/`v1` и `REFS_CHANGED`; честные соседи зелёные. Это не доказывает полноту против произвольной семантической переписи, которую контракт исключил; ловец reviewer.

ОСТАТОК: К-06 — не укусил для отсутствующего инструмента: `VALIDATE_STD_SHELLCHECK="$PWD/tmp/missing-shellcheck" B --sintaksis` → rc2, `NOT_IMPLEMENTED: [Errno 2] No such file or directory`. Компрометация настоящего PATH/npm/Node/Git/Python не моделировалась: TCB вне предмета.

Обманный отказ: вместо тела guard подставлен `raise SystemExit(127)`, `B --repo "$PWD/tmp/mut273" --case clean` → rc1, `CELLS 2 FAILURES 2`; shell subject rc2 `NOT_IMPLEMENTED: done:`, lib subject rc127, обе клетки обнаружили `RC`, `WHITELIST`, `TAG_MISSING`. Пустой внешний workflow: `B --project-workflow "$PWD/tmp/empty-273.yml"` → rc1, Python `TypeError: 'NoneType' object is not subscriptable`, не ложный ready; это не подтверждает корректность диагностики для неконформного пустого документа.

Константа/не тот адрес/нейтрализация: независимо, в клоне по одной меняли первый root run, после каждой пробы байты возвращали. `B --repo "$PWD/tmp/mut273"`: старый `npm ci --no-audit --no-fund` (то же удаление `--ignore-scripts`) → rc1, `CELLS 60 FAILURES 6`, включая обе `canon-root-harness-fixtures` и `canon-complete`; порядок `--no-audit --ignore-scripts` → rc1, 60/6; дополнительный `npm install` после этого шага → rc1, 60/4, обе `CANON_COMPLETE`; удаление `--no-audit` → rc1, 60/6. Каждая проба проводилась при неизменных соседях. Команды B исполняют настоящий npm и lane, подменён только проверяемый disposable-клон.

## Объект, контроль и регресс

B = `bash fixtures/workshop_project/fast_ignore_scripts_273/red_fast_ignore_scripts_273.sh`; тяжелые команды последовательно `nice -n 10`, `TMPDIR=$PWD/tmp/j`, `PYTHONDONTWRITEBYTECODE=1`, `VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck`.

Позитивный контроль: `bash scripts/check_sdacha.sh . contracts/273-fast-ignore-scripts-v4.md --run` → rc0, `СДАЧА: лист зелёный (двери=15 карта=17/17 дельта=3)`. Дополнительно последовательно на чистом клоне OBJECT: B `--repo .` → rc0 `CELLS 60 FAILURES 0`; `--model` → rc0 60/0; `--stabs` → rc0 `ZHIVYH 0`; `--catalog`, `--sintaksis` → rc0; `--forward` → rc0 `FORWARD_UNCHANGED True`; `--regression-v3` → rc0 `LEGACY_271_REFUSED True`, `REGRESSION_V3_CELLS 128 FAILURES 0 []`; `python3 -B fixtures/workshop_project/fast_ignore_scripts_273/context.py` → rc0 `FROZEN_SOURCES 159 INTERSECTIONS 389 PINNED_TAGS 467`. Исторический чистый main 55dd50d1f в отдельном клоне: `B --repo "$PWD/tmp/main273"` → rc1 `CELLS 60 FAILURES 42`. Например, `shell/binding-gyp` на старом префиксе: `install_ran=true`, `runner_unchanged=false`, lane не запущен, shell subject rc0/`v1`; новый контроль проходит.

`git diff --name-only 55dd50d1f OBJECT` → ровно `.github/workflows/ci.yml`, два файла листа 273, `registry/ci-steps.tsv`, `registry/ci-zamery.tsv`, `scripts/lib_fast_track.py`, `scripts/qualified_runners_259/contexts/complior-back-ci.yml`. Python `ast.dump(ast.parse(...))` старого и нового lib → `AST_EQUAL True`. Байтная сверка канона с catalog.BASE: `old count 6 byte-exact replacement True`; остальные npm-команды содержат `--prefix` и не тронуты. Обе done-двери вызывают один lib guard. Сгенерированная matrix содержит новый ключ ровно один раз. `gen_ci_steps.sh --check`, `verify_ci_parity.sh`, `check_ci_weights.sh` → rc0 (`расхождений: 0`, `186 ключей`); `check_provodka.sh . contracts/273-fast-ignore-scripts-v4.md` → rc0. Первые две мои попытки полного check_provodka без достаточных аргументов rc1 usage; правильный вызов приведён выше. Syntax B, context.py, check_spec_ready, grammar и check_threat_model — rc0.

Миграция: `ci_context_v3/verify.py` проверяет тот же набор `CASES` на обоих CLI с checkout/log/witness и lifecycle; `regression.py` перебирает все эти клетки с независимым v4-каноном, заменяет лишь исполнение lifecycle-префикса наблюдением настоящего npm и неизменности runner, отдельно проверяет отказ исторической 271 на v4 и старый исторический reference. Действующий исторический `--model`, `--stabs`, `--catalog`, `--sintaksis`, `context.py` → rc0 (`FAILURES 0 []`, `ZHIVYH 0`). Батарея 259: `--repo .` → rc0 `CELLS 665 FAILURES 0`, `--model` → rc0 665/0, `--stabs` → rc0 `ZHIVYH 0`, `--catalog` → rc0 `CELLS 665 STABS 344`, `--installation`, `--sintaksis`, `context.py` → rc0. Baseline 258 → rc1 `CELLS 246 FAILURES 3`: только известные `norms`, `route-five-steps`, `reviewer-real-test`; 264 → rc0 54/0; 268 → rc0 92/0. Отдельно запущенная `pin_pr_271 --repo .` → rc1 `CELLS 50 FAILURES 50`, `MISSING_PRODUCTION scripts/prepare_pin_pr_271.sh`: этот файл отсутствует и на 55dd50d1f, и на OBJECT; эта другая незавершённая семья не изменена предметом и не выдаётся за регресс 273.

Внешняя готовность Complior-back не предъявлена, живой CI и полный check_zones не запускались; это не доказательство их успеха.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Adv273a` → rc0:
```
adversary	openai-codex/gpt-6.1-terra	allowed	Adv273a	76005e6a9c099296acdc5f1dcf7b900a049d7e2b
adversary	openai-codex/gpt-6.1-terra	allowed	Adv273a	76005e6a9c099296acdc5f1dcf7b900a049d7e2b
```
