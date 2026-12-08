FAIL
OBJECT=fb44e01d9c3c1bf097e3302382797cc1210045cc
СУД: repo=dev-harness; предмет=245; фаза=контракт v1; роль=critic; вызов=1; сессия=Crit245a; модель-план=config/agent_models.json; SHA=fb44e01d9c3c1bf097e3302382797cc1210045cc

Модель-факт по среде запуска: openai-codex/gpt-6.1-terra; назначение critic — apex-sol → gpt-terra, autoFallback выключен. Автор двух коммитов предмета — architect, не критик. Доступная история не содержит предыдущего вызова критика 245; дополнение учётной записи в живом HANDOFF фактическим trace и сверка независимости — оркестратору. Политика station: criticCalls=2, testFinding=residual. Рабочая копия `/tmp/dev-harness-verify/dev-harness-worktrees/c907157c/Crit245a`, ветка `wip/245/critic`.

## Блок: живые будущие refs меняют результат обязательной модели

БЛОКИРУЕТ contracts/245-odin-klass-dyry-sessii.md:69,82 — К-07/К-11, нарушение инварианта закреплённого мира, а не только недостаточность теста. `--model` зелёный, но реальный helper в обязательной честной модели не сохраняет предметный stderr при будущем frozen-теге. Здесь не изменялась реализация или тест субъекта, и ошибка находится в существующей production-операции, которую честная модель оставляет неизменной; поэтому это не остаток только теста по station/testFinding=residual.

ОБЯЗАТЕЛЬСТВО: §Приёмочный критерий требует, чтобы более поздние собственные и чужие теги в собственном мире не меняли результат тёплого расчёта; §Проверяемый шов обещает собственный Git-мир независимо от будущих frozen/refs origin. Норма 237 требует сравнивать rc, предметные stdout/stderr и эффект при наличии снимка. И3 сохраняет ключ и инвалидации 239, реальный parser и warning.

СОСТОЯНИЕ: реальный Git-мир из `kesh_karty_239/probe.py`, закреплённый BASE и обязательная `model.honest`, настоящий helper и внешний strace. До первого вызова создан тег снимка `frozen/contracts/245/1` на HEAD; до вызова также создан недостижимый commit с тем же деревом и автором critic. START и полный адрес существующего historical-invalid вердикта конформны штатному миру. После холодного и тёплого вызовов добавлены теги `frozen/contracts/245/2` и `frozen/contracts/998/1` на заранее существовавший недостижимый commit, как в локальный Git, так и в отдельный собственный bare origin. HEAD, дерево, ledger, OBJECT и установка не менялись. Вход — штатная committed FAIL-карта/START и прямо обещанное добавление будущих тегов. Источник ошибочного механизма — имеющаяся `scripts/lib_klass_nahodki.py:133` операция `git log --all`, не изменяемая честной моделью: новый тег включает ранее недостижимую историю в выборку `history`, и `check` снова выдаёт предупреждение для того же содержимого.

НАБЛЮДЕНИЕ: `python3 -B "$PWD/tmp/j/future245.py"` rc 0; сырой вывод предметных сравнений:

```text
SNAPSHOT frozen/contracts/245/1 aa55fc8ea9499750455c0bec79cc1d1631f88b88 FUTURE a92b12aba03e7103aae31f92a8ae8e02f95ef4a1
COLD (0, '', 'ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED {"commit":"aa55fc8ea9499750455c0bec79cc1d1631f88b88","path":"verdicts/critic/contracts-362-v1.md","reason":"карта 16 строк: нет: К-17"}\n', 2)
BEFORE (0, '', 'ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED {"commit":"aa55fc8ea9499750455c0bec79cc1d1631f88b88","path":"verdicts/critic/contracts-362-v1.md","reason":"карта 16 строк: нет: К-17"}\n', 0)
AFTER_TAGS_LOCAL_AND_ORIGIN (0, '', 'ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED {"commit":"aa55fc8ea9499750455c0bec79cc1d1631f88b88","path":"verdicts/critic/contracts-362-v1.md","reason":"карта 16 строк: нет: К-17"}\nПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED {"commit":"a92b12aba03e7103aae31f92a8ae8e02f95ef4a1","path":"verdicts/critic/contracts-362-v1.md","reason":"карта 16 строк: нет: К-17"}\n', 0)
EQUAL False
HISTORY_NEIGHBOR (0, '', 'ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED {"commit":"aa55fc8ea9499750455c0bec79cc1d1631f88b88","path":"verdicts/critic/contracts-362-v1.md","reason":"карта 16 строк: нет: К-17"}\nПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED {"commit":"a92b12aba03e7103aae31f92a8ae8e02f95ef4a1","path":"verdicts/critic/contracts-362-v1.md","reason":"карта 16 строк: нет: К-17"}\n', 2)
```

Последний вызов — честный сосед: новый достижимый commit при прежнем дереве требует холодного разбора; strace наблюдает 2 exec. Он не является сравнением одинакового мира. Имеющаяся клетка `cache-future` зелёная: её будущий commit создаётся с author=implementer и не проходит существующую сверку автора critic, поэтому не воспроизводит эту предметную ветвь. Закрывающее свойство: в заявленном закреплённом мире добавление более поздних собственных и чужих refs не меняет ни полный предметный результат, ни эффект; при этом достижимая история, START, политика и нужные инвалидации по-прежнему проверяются. Требуется исправить обязательную модель/контрактную конструкцию и различающую батарею, не просто изменить оракул или подавить предупреждение; конкретный способ фиксации допустимого мира не предписывается.

## Тестовый остаток

СОВЕТ contracts/245-odin-klass-dyry-sessii.md:24 — К-08, отдельный остаток теста, ловец architect и reviewer. В одноразовом клоне с собственным `.git` к честной модели добавлен второй последовательный вызов той же `judgeAsync` перед существующим; это изменение существующего вызова двери, на поддерживаемом task-событии. Команда `python3 -B "$PWD/tmp/j/double245.py" && TMPDIR="$PWD/tmp/j" bash fixtures/workshop_project/odin_klass_dyry_245/red_odin_klass_dyry_245.sh --repo "$PWD/tmp/j/mutant"` rc 0, сырой итог `CELLS 25 FAILURES 0`; адресная `--case hook-warning` также `ok hook-warning`, `CELLS 1 FAILURES 0`, rc 0. Контракт требует ровно один вызов с неизменными argv/корнями; управляемый процесс в hook-клетке не считает вызовы. Различать второй реальный вызов/изменённые argv, сохранив честного соседа. По testFinding=residual это замечание к тесту, не самостоятельный FAIL production.

## Проверки и прочие атаки

`git remote -v`, `git fetch origin wip/245/architect-b`, создание собственного клона, switch и `git rev-parse origin/wip/245/architect-b` rc 0; SHA совпал. `bash scripts/pre_judge.sh setup --repo "$PWD" --object fb44e01d9c3c1bf097e3302382797cc1210045cc --subject 245 --role critic` rc 0, scratch `tmp/j`. Официальный `SDACHA_TIMEOUT_SEK=1500 SDACHA_BUDZHET_SEK=3000 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck bash scripts/check_sdacha.sh "$PWD" contracts/245-odin-klass-dyry-sessii.md --run` rc 0: `СДАЧА: лист зелёный (двери=10 карта=17/17 дельта=0)`; расхождения rc с автором нет.

С `TMPDIR=$PWD/tmp/j` и закреплённым shellcheck, B — раннер из §Приёмка: `B --repo .` rc 1, `CELLS 25 FAILURES 17` (включая `GC_SIGPIPE (141, '')`, `INVALID_NOT_CACHED calls=1`, предупреждение вместо причины); `B --model` rc 0 `CELLS 25 FAILURES 0`; `B --stabs` rc 0 `STABS 21 ЖИВЫХ 0`, все 21 вывода содержат `NAMED_RED True HONEST_NEIGHBOR True`; `B --catalog` rc 0 `CELLS 25 STABS 21`; `B --sintaksis` rc 0. `python3 -B fixtures/workshop_project/odin_klass_dyry_245/context.py` rc 0 `FROZEN_SOURCES 141 INTERSECTIONS 112 CELLS 25`. `bash scripts/check_provodka.sh --grammar . contracts/245-odin-klass-dyry-sessii.md` и `bash scripts/check_precision_gate.sh "$PWD" contracts/245-odin-klass-dyry-sessii.md` rc 0. `git show` по commit:path из source.json для frozen 016/5, 104/2, 140/8, 171/3, 193/3, 204/1, 232/1, 235/2, 239/1 rc 0. R-0731/V-0290 и измерения сверены с `/tmp/dev-harness-verify/orch/task-245-delta.md`; таблица R-0756 в контракте, новая граница допуска и три замены названы; отдельное утверждение без trace не производится.

`python3 -B "$PWD/tmp/j/attacks245.py"` rc 0; каждая атака прогоняла названную клетку B против собственной копии с `.git`, поверх честной модели. Сырой итог:

```text
ATTACK optimistic CASE hook-responsive
RED hook-responsive HOOK_REASON None
CELLS 1 FAILURES 1
ATTACK_RC 1
ATTACK double-door CASE hook-warning
ok hook-warning
CELLS 1 FAILURES 0
ATTACK_RC 0
ATTACK timeout-skip CASE cache-timeout
RED cache-timeout TIMEOUT_NOT_NAMED (0, 'ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED ... cached timeout ...')
CELLS 1 FAILURES 1
ATTACK_RC 1
ATTACK negative-as-positive CASE cache-invalid
RED cache-invalid WARM_POLICY_CHANGED
CELLS 1 FAILURES 1
ATTACK_RC 1
ATTACK explicit-bad CASE trace-explicit-bad
RED trace-explicit-bad TRACE_EMPTY_OR_EXPLICIT rc=0
CELLS 1 FAILURES 1
ATTACK_RC 1
```

В строке timeout выше сокращены динамические commit-адреса двух предупреждений; фактический вывод показал rc 0, оба предупреждения и `reason` `cached timeout`, не traceback. Остальные строки приведены буквально. Полный двойной вызов и собственный future-world — выше. По отдельности изменение argv не атаковано; реальный замок в живом state не запускался. Наблюдавшийся повторный разбор при настоящей смене HEAD не доказывает фиксированных wall-clock границ. После реализации нужны scoped-семьи из приёмки и станционный замер оркестратора.

## Карта классов

К-01: чисто — check_sdacha --run rc 0, precision и грамматика проводки rc 0.
К-02: чисто — входы R-0731/V-0290 и task-245-delta, таблица R-0756 контракта.
К-03: чисто — git show девяти pinned frozen-источников rc 0, замены и сохранение названы в §Совместимость.
К-04: чисто — context.py rc 0, 141 источник и 112 пересечений, зоны в контракте.
К-05: чисто — §Приёмка, фактически запущены B и сдаточный лист.
К-06: чисто — probe.py обрабатывает исключения построения/strace как NOT_IMPLEMENTED rc 2; `--stabs` не засчитывает их именованным RED.
К-07: блок — живые будущие refs меняют результат обязательной модели.
К-08: чисто — `--stabs` rc 0, 21/21; тестовый остаток двойного вызова назван выше с ловцом.
К-09: чисто — входы trace, GC, cache и hook в probe.py и результаты B; остаток двойного вызова назван выше.
К-10: чисто — probe.py сравнивает потоки, ledger и strace; исключение для будущих refs составляет блок К-07.
К-11: блок — живые будущие refs меняют результат обязательной модели.
К-12: чисто — существующий реальный parser, Git и strace в probe.py; `--sintaksis` rc 0.
К-13: н/п — синтетические журналы и Git-мир, секретные входы не входят в предмет.
К-14: чисто — `--model` rc 0, 21 HONEST_NEIGHBOR True в `--stabs`.
К-15: чисто — `--catalog` rc 0: 25 клеток/21 стаб; `--repo` rc 1: 17 красных; context.py rc 0.
К-16: чисто — рисковый допуск судей, fail-closed и граница угроз в контракте; timeout-open пойман.
К-17: н/п — станционный инструмент, не продуктовая операция модели 188.
