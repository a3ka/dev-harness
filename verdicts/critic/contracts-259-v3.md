accept
OBJECT=608ff76d1746b6b2697ef2202871db7f03f58cb9
СУД: repo=dev-harness; предмет=259; фаза=контракт v3; роль=critic; вызов=4/3 (сверх предела по санкции R-1267); модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; сессия=Crit259v3b; SHA=608ff76d1746b6b2697ef2202871db7f03f58cb9; предыдущий=verdicts/critic/contracts-259-v2.md (accept, вызов 3); исключение=R-1267

Суд полного кандидата v3 по отдельной санкции владельца R-1267, не обнуляющей прежний счёт; при FAIL санкция не разрешает следующий вызов. Автор OBJECT — architect, не этот судья. `config/agent_models.json`: critic → apex-sol → Terra. Вызов `bash scripts/models_actual.sh --tsv --bind --session Crit259v3b` непосредственно перед вердиктом, rc0, полный вывод:
```
critic	openai-codex/gpt-6.1-terra	allowed	Crit259v3b	608ff76d1746b6b2697ef2202871db7f03f58cb9
critic	openai-codex/gpt-6.1-terra	allowed	Crit259v3b	608ff76d1746b6b2697ef2202871db7f03f58cb9
```
Первоначальный setup в предоставленном detached дереве отказал `JUDGE_OBJECT_MISMATCH` rc1; создана локальная копия `tmp/crit259-copy`, ветка `wip/259/critic` на OBJECT, повторный `bash scripts/pre_judge.sh setup --repo "$PWD" --object 608ff76d1746b6b2697ef2202871db7f03f58cb9 --subject 259 --role critic` в ней rc0. Содержательный суд и коммит — в этой копии.

## Область и свидетельства

Сопоставлены `frozen/contracts/259/2` (a7d779f3404b0d1b76c7a970f359ddcfcb8a8922) и контракт на OBJECT: добавлены И11–И12, историческая приёмка и v3-двери, прежние И1–И10 не удалены. Коммит OBJECT содержит санкцию R-1254 на квалификацию контекста и e2e 271. `contracts/259-fast-done-reviewer-verdikt.md:8,65` явно относит вторую карточку 275–287 к отдельному условию выпуска /42 с держателем consultant, не выдавая её за выполненную v3; задание передаёт это разделение как решение по R-1254. Это не сужение замороженной v2. Исходные данные 271 — сохранённые workflow, карточка, API, лог и Git pack, не синтетическая карточка; `context.py` проверил 31 закреплённый источник. `historical.py` восстанавливает Git-мир на сохранённом H и проверяет обе реальные публичные CLI, файлы, index, refs и аннотированный тег. Модельный прогон дал обе исторические клетки GREEN с rc0/v1 на H=184a9a413e15cf7305ae7eb88d0716de184972f0.

Область контракта, риск, исполнитель и границы объявлены; код production в коммите OBJECT не менялся. Критерий задаёт команды и rc, в том числе дореализационную красноту, а не утверждает, что production уже реализован. Карточки с неконформным ТЕСТ и проверка второй карточки остаются у названного держателя выпуска. Живой GitHub и реальная квалификация доверенного self-hosted окружения этим судом не исполнялись; они не подменены результатом offline-модели.

## Собственные мутации и остатки

СОВЕТ contracts/259-fast-done-reviewer-verdikt.md:49,64 — две отдельные ошибки операции эталона не различаются имеющейся v3-батареей. Это недостаточность теста, не установленный дефект честного production: v3 ещё не реализована, а effective `judges.policy.testFinding=residual`. Инвариант И12 сохраняется без ослабления. Передать architect в очередь, ловец reviewer после реализации: добавить адресные отрицательные предъявления и честные соседи обеих CLI для (1) fetch N=42 при checkout N=43 и (2) несовпадающих run/job run_attempt. Существующий `log-pr-other` меняет оба номера одновременно; отдельного attempt-входа в `cases.py` нет.

Мутации только в отдельных `git clone --local --no-hardlinks` внутри копии. `tmp/mutate.py` удаляет соответственно уже существующее сравнение `checkout[1] != str(number)` или `api_job.get('run_attempt') != run.get('run_attempt')` в fixture-only `ci_context_v3/reference.py`. `tmp/probe.py` подаёт синтетический лог с разными номерами либо API с разными попытками; это проба механизма, не утверждение о наблюдавшемся реальном злоупотреблении. Команды `python3 -B "$PWD/tmp/probe.py" "$PWD" "$PWD"`, затем с `"$PWD/tmp/mut"` и `"$PWD/tmp/mut-attempt"`, все rc0. Полный сырой вывод по порядку:
```
checkout-number-mismatch: None
run-attempt-mismatch: 'CHECKOUT_MERGE_REF_UNPROVEN'
checkout-number-mismatch: 608ff76d1746b6b2697ef2202871db7f03f58cb9
run-attempt-mismatch: 'CHECKOUT_MERGE_REF_UNPROVEN'
checkout-number-mismatch: None
run-attempt-mismatch: ''
```
На каждой мутированной копии отдельно выполнена полная `python3 -B tmp/<mut или mut-attempt>/fixtures/workshop_project/fast_done_reviewer_259/ci_context_v3/verify.py --model`: каждая rc0, 90 синтетических и обе исторические клетки GREEN, итоговый сырой вывод `FAILURES 0 []`. Следовательно ни одна клетка не различила каждую из двух удалённых операций; это не доказывает допуска на настоящем production и не делает сам инвариант необязательным. Классы К-08/К-09 — остаток, не блок.

ОСТАТОК: различение N checkout и run_attempt в батарее И12; К-08/К-09; architect — адресные клетки и стабы, reviewer — проверка реализации и их результатов.

## Выполненные двери

Все тяжёлые команды последовательно с `nice -n 10`, `TMPDIR=$PWD/tmp/j`, `PYTHONDONTWRITEBYTECODE=1`; shellcheck задан `/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck`. Для листа и pre_critic задан документированный шов `SDACHA_BUDZHET_SEK=2400 SDACHA_TIMEOUT_SEK=600`, штатные лимиты не менялись.

- `bash scripts/check_sdacha.sh . contracts/259-fast-done-reviewer-verdikt.md --run` rc0: `СДАЧА: лист зелёный (двери=3 карта=17/17 дельта=0)`, совпадает с заявленным rc. `bash scripts/pre_critic.sh --repo . contracts/259-fast-done-reviewer-verdikt.md` rc0: `КРИТИК: дверь зелёная`.
- `check_precision_gate.sh . <контракт>`, `check_ceilings.sh .`, `check_spec_ready.sh . <контракт>`, `check_provodka.sh --grammar . <контракт>`, `check_threat_model.sh . <контракт>` — каждый rc0. `V --catalog` rc0: 90 синтетических клеток, две двери исторической 271, шесть стабов. `V --sintaksis` rc0: `PYTHON_AST 8`; `ci_context_v3/context.py` rc0: `PINNED_CONTEXTS 2 SOURCES 31`.
- `V --model` rc0: 90 синтетических GREEN, обе исторические GREEN, `FAILURES 0 []`. `V --stabs` rc0, сырой вывод:
```
STAB allow-all CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STAB ignore-runner CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STAB ignore-ref CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STAB ignore-step CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STAB ignore-base CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STAB other-step CONTROL True NAMED_RED True HONEST_NEIGHBOR True
ZHIVYH 0
```
- `V --repo .` до реализации rc1, 78 красных синтетических клеток и обе исторические красные: в том числе `shell/historical-271` и `lib/historical-271` получили FAST_TRACK_TEST_CI вместо v1 и не создали тег. Это ожидаемая краснота новой обязанности, не притворная успешная приёмка. `V` — `python3 -B fixtures/workshop_project/fast_done_reviewer_259/ci_context_v3/verify.py`.
- `bash fixtures/workshop_project/fast_done_reviewer_259/red_fast_done_reviewer_259.sh --repo .` rc0: `CELLS 665 FAILURES 0`, включая `full-path-unchanged`.
- `bash fixtures/workshop_project/fast_done_reviewer_259/check_context.sh` и тот же вызов `--forward` rc0: `FROZEN 449 INTERSECTIONS 387 CELLS 665 STABS 344`; forward на отдельном реальном Git-клоне добавил собственный и чужой будущие frozen-теги, без изменения ожидаемых stdout/stderr и context.json: `HISTORICAL_CONTROL True OWN_FUTURE_TAG True FOREIGN_FUTURE_TAG True`.

## Карта классов

К-01: чисто — check_sdacha --run и pre_critic rc0; форма и precision rc0.
К-02: чисто — вход R-1254 в теле OBJECT и контекст/приёмка строк 8, 65; условие /42 сохранено отдельно.
К-03: чисто — diff с frozen/contracts/259/2 и B --repo . rc0, 665 клеток.
К-04: чисто — diff OBJECT к родителю, зоны строк 92–100; 44 изменённых пути в области architect.
К-05: чисто — вход: строки приёмочного критерия 54–66, rc-команды и исторический V.
К-06: чисто — вход: И11–И12 определяют rc2 нечитаемого канона и rc1 отсутствующего лога; V --model rc0.
К-07: чисто — V --model rc0 и две исторические CLI на закреплённом H; V --repo . rc1 до реализации.
К-08: чисто — блокирующего нарушения нет; ОСТАТОК: две непойманные мутации И12, см. раздел «Собственные мутации и остатки».
К-09: чисто — блокирующего нарушения нет; ОСТАТОК: входы с несогласованными номером checkout и попыткой, см. там же.
К-10: чисто — вход: historical.py и verify.py сравнивают rc, stdout, файлы/index, refs и тег.
К-11: чисто — вход: cases.py literal ожидания, сохранённый pack и context.json; check_context --forward rc0.
К-12: чисто — вход: reference.py использует стандартный yaml.safe_load и существующий YAML guard, Git plumbing для ancestry.
К-13: чисто — вход: verify.py проверяет закрытый список наружных сообщений, а не поиск известных секретов.
К-14: чисто — V --stabs rc0, все шесть HONEST_NEIGHBOR True; V --model включает yaml-equivalent и другие честные варианты.
К-15: чисто — V --catalog rc0: 90 синтетических + 2 исторические, 6 стабов; B --repo .: 665.
К-16: чисто — строка КЛАСС РИСКА рисковый, модель угроз и check_threat_model rc0; граница доверенной среды объявлена.
К-17: н/п — станционная дверь, не новая операция продуктовой архитектуры; вход: АРХИТЕКТУРА в строке 6 контракта.
