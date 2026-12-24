accept
OBJECT=3b59616a0f08541900ffa4d6aed377ea1f3dfdd3
КЛАСС=рисковый
СУД: repo=dev-harness; предмет=259; фаза=реализация v3; роль=adversary; вызов=7; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; сессия=Adv259x-2; SHA=3b59616a0f08541900ffa4d6aed377ea1f3dfdd3; предыдущий=Adv259v3b FAIL, Rev259v3 FAIL; исключение=повтор исправления §246.

Суд ограничен исправлением доказанных блоков и его последствиями. Копия суда: `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/ta3d180d75/m/tmp/adv259-copy`, ветка `wip/259/adversary`. `pre_judge.sh setup` rc0 на OBJECT; исходный назначенный checkout имел другой HEAD и отказал `JUDGE_OBJECT_MISMATCH`, после чего создана своя копия. Модельный след `bash scripts/models_actual.sh --tsv --bind --session Adv259x-2` rc0: `adversary openai-codex/gpt-6.1-terra allowed Adv259x-2 3b59616a0f08541900ffa4d6aed377ea1f3dfdd3` (две одинаковые строки).

## Закрытие Б-1 и Б-2

Реальный npm 11.17.0, `python3 -B tmp/j/probe_npm.py`: `npm ci --offline --no-audit --no-fund` с локальной file-зависимостью rc0. Сырые события: `predependencies\ndependencies\npostdependencies\npreinstall\ninstall\npostinstall\nprepublish\npreprepare\nprepare\npostprepare\n`. Добавленные в scripts prepack/postpack/publish/shrinkwrap/Preinstall/` preinstall` не исполнились. Сверены npm `lib/commands/ci.js` и `@npmcli/arborist/lib/arborist/reify.js`: первый содержит семь имён, второй три reify-события при изменении дерева зависимостей.

Три `python3 -B fixtures/workshop_project/fast_done_reviewer_259/ci_context_v3/verify.py --repo . --synthetic --case lifecycle-<имя>-hook-runner`, имя `predependencies`, `dependencies`, `postdependencies`, в чистом клоне: каждое rc0, обе двери rc1 `FAST_TRACK_TEST_CI CONTEXT_NOT_QUALIFIED`, `failures: []`, npm rc0 и подменённый runner фактически исполнился; fixture проверяет отсутствие тега и посторонних ref-изменений. `lifecycle-no-scripts`, `lifecycle-tests-only`, `lifecycle-nested-unused`: обе двери rc0 `v1`, failures []. Б-1 закрыт на этих входах.

Б-2: `git diff 0a47a8764..OBJECT -- scripts/lib_fast_track.py` показывает одну `qualified_entry`, вызываемую и в переборе manifest runner-ов, и для extra. `python3 -B tmp/j/probe_reference.py` rc0: `extra-good b'code'`, `extra-shadow None`, `extra-bad-dependency None`, `manifest-priority None`. Это адресная проверка API с подставленными источниками; публичные двери также прошли всю батарею V ниже.

## Атаки и контроль

`python3 -B tmp/j/mutations.py` создавал отдельный клон на каждую мутацию production. Удаление каждого из трёх новых имён красит ровно соответствующую названную пару `lifecycle-<имя>-hook-runner`: команда клетки rc1, две строки RED `expected 1 rc 0 'v1\n'` и `RC, REASON_OR_OUTPUT, NAMED_REASON, REFS_CHANGED`. Удаление вызова guard и замена отказа на `pass` также красят пару predependencies так же. Для каждого мутанта `lifecycle-tests-only` отдельно GREEN на обеих дверях rc0. Остальные клетки этих мутантов не запускались: утверждение о единственности красных относится только к адресным пробам, не ко всей батарее.

`python3 -B tmp/j/probe_guard.py` rc0: `predependencies False`, `dependencies False`, `postdependencies False`, `test True`, `array False`, `null False`, `duplicate False`, `bom False`, `utf16 False`, `capital True`, `spaces True`, `proto True`. Проверка npm выше показала, что другие регистры и пробел не запускаются; влияние `__proto__` на npm end-to-end отдельно не проверялось. `python3 -B tmp/j/probe_git.py` rc0: symlink/gitlink/tree → False, absent → True, ошибка git → Refusal. Это адресные пробы подставленного Git API, не end-to-end всех форм. Workspaces входят в принятый R-1291 и повторно не атакованы.

`python3 -B tmp/j/probe_exceptions.py` rc0: `YAMLError -> Refusal NOT_DETERMINED: runner`, `ValueError -> ValueError bad`. При отдельных мутациях `except yaml.YAMLError` на `except ()` или `except Exception` обычная клетка predependencies остаётся GREEN rc0 на обеих дверях; проверялась только эта клетка, не вся батарея. Та же прямая проба мутанта с `except ()` даёт `YAMLError -> YAMLError bad`, с `except Exception` — `ValueError -> Refusal NOT_DETERMINED: runner`. Это не доказательство допуска на честном production. ОСТАТОК К-08: шесть lifecycle-клеток не должны считаться доказательством различения ветви исключения; адресную клетку ошибки может добавить architect. Прежние witness run/job стабы теперь присутствуют в V --stabs; отдельная новая мутация production run/job не выполнялась.

## Проверки и сырые итоги

Все V и 264/258 запущены по одному на `tmp/clean` на OBJECT; B ошибочно запускалась в самой копии суда, а не в чистом клоне, что оговорено отдельно.

- `python3 -B fixtures/workshop_project/fast_done_reviewer_259/ci_context_v3/verify.py --repo .` rc0, `FAILURES 0 []`, 130 клеток включая historical-271 на обеих дверях.
- V `--model` rc0, `FAILURES 0 []`; V `--stabs` rc0, 14 строк `CONTROL True NAMED_RED True HONEST_NEIGHBOR True`, `ZHIVYH 0`; `--catalog` rc0; `--sintaksis` rc0 `PYTHON_AST 9`; `context.py` rc0 `PINNED_CONTEXTS 2 SOURCES 31`.
- `bash fixtures/workshop_project/fast_done_reviewer_259/red_fast_done_reviewer_259.sh --repo .` rc0 `CELLS 665 FAILURES 0`, в копии суда, не в чистом клоне. Это прежняя батарея B, не V из 130 клеток: задание приписывает 130 указанной B, фактически эти 130 выдаёт V.
- `bash fixtures/workshop_project/fast_done_sync_264/red_fast_done_sync_264.sh --repo .` rc0 `CELLS 54 FAILURES 0`.
- 258 `--model` rc0 `CELLS 246 FAILURES 0`, `--stabs` rc0 `ZHIVYH 0`, `--catalog` rc0 `CELLS 246 STABS 90`. 258 `--repo .` не запускался; три унаследованные prose-клетки по заданию не являются блоком.
- `bash scripts/gen_ci_steps.sh --check`, `bash scripts/verify_ci_parity.sh`, `bash scripts/check_ci_weights.sh`: rc0; у parity расхождений 0, веса 183 ключей.
- `git log --format='%h %an %s' --name-only` и `git show --stat 3b59616a`: коммит 3b59616a implementer меняет только scripts/lib_fast_track.py, c08bfcefb architect — только fixtures/workshop_project/fast_done_reviewer_259/ci_context_v3/; в frozen-зонах. Исходный предыдущий вердикт adversary прочитан по `51fd4a2ff`, reviewer — по `9d346179a`.

ОСТАТОК: К-14 — не укусил; команда probe_reference.py rc0 и V historical-271 rc0; неизвестные новые версии канона вне среза, ловец reviewer/adversary при обновлении.
ОСТАТОК: К-16 — не укусил; адресные пробы обеих дверей дают отказ на три хука и допускают честные соседи, ловец reviewer/adversary и CI реального провала.
ОСТАТОК R-1291 — принят владельцем, binding.gyp/.npmrc/install-код зависимостей/workspaces, ловец v4-предмет.

## Карта классов
К-01: чисто — вход: две двери для трёх хуков дают именованный отказ, общее правило И7 в qualified_entry.
К-02: н/п — sourceCanon не объявлен.
К-03: чисто — вход: B 665/0, 264 54/0 и 258 модель 246/0.
К-04: чисто — вход: git show --stat 3b59616a и c08bfcefb.
К-05: чисто — вход: команды наблюдений выше и rc.
К-06: чисто — вход: probe_git.py, Refusal при ошибке git.
К-07: чисто — вход: npm ci rc0, V 130/0 и tests-only обе двери rc0.
К-08: чисто — вход: пять адресных мутаций красят обе двери, сосед зелёный; остаток исключений указан выше.
К-09: чисто — вход: probe_guard.py и три новых хука.
К-10: чисто — вход: fixture проверяет rc, причину и refs.
К-11: чисто — вход: npm и runner запускаются до вызова двери.
К-12: чисто — вход: штатные JSON/PyYAML и npm.
К-13: чисто — вход: именные причины двух дверей.
К-14: чисто — вход: qualified_entry и probe_reference.py.
К-15: чисто — вход: V catalog, V 130/0 и B 665/0.
К-16: чисто — вход: граница R-1291 и честные соседи.
К-17: н/п — архитектурная модель не объявлена.
