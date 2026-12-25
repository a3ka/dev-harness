accept
OBJECT=90346b63a744e8e6c15c376080dc1fd94d1a8305
СУД: repo=dev-harness; предмет=274; фаза=контракт v1; роль=critic; вызов=1; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; сессия=Crit274a; SHA=90346b63a744e8e6c15c376080dc1fd94d1a8305; предыдущий=-

## Вердикт и остаток

СОВЕТ contracts/274-fast-object-reviewer-perenos.md:32 — ОСТАТОК в очередь architect, ловец reviewer: батарея не различает префиксное сравнение OBJECT от полного равенства. Вход — явно утверждённая И2 отвергаемая строка TSV с усечённым ключом, остальные ключи точны; источник механизма — замена существующего в `hotfix.diff` `cells[1] == obj` на `obj.startswith(cells[1])`. Полная батарея на мутанте зелена, а отдельный вход приводит к ложному разрешению и тегу; честный эталон его отвергает. См. сырые результаты ниже. Эффективная policy = `testFinding=residual`; представленный production на OBJECT ещё без реализации, эталон честен и сравнивает буквально, поэтому это замечание к тесту, не доказанный дефект production и не FAIL. Рекомендация: отдельно покрыть усечение каждого ключа и полный честный сосед, не меняя контракт И2.

СОВЕТ contracts/274-fast-object-reviewer-perenos.md:50 — адресная строка `--case matched → RED` не содержит явной фазы; её следует читать как ДО согласно предшествующему пункту, иначе она противоречит ПОСЛЕ `--repo . → rc0`. Уточнить границу без изменения обязательства.

Подлинность R-номера и полномочий записи не доказывается программой: доверенная установка, владелец, её review и аудит — ловцы, как в НЕ ЗАЩИЩАЕТ. Префиксный остаток — не разрешение ослаблять И2; проверить реализацию при reviewer/adversary.

## Карта классов

К-01: чисто — `check_sdacha.sh . contracts/274-fast-object-reviewer-perenos.md --run` rc0, 11 дверей, 17/17; policy resolve rc0.
К-02: чисто — вход задания 274, файловый дифф хотфикса и R-1397; `cmp` diff rc0, записи r1397.tsv совпадают с прочитанным TSV установки.
К-03: чисто — вход context.py/context.json и живые refs 248/258/259/264/268/273; в листе context-дверь rc0.
К-04: чисто — вход contracts/274-fast-object-reviewer-perenos.md:69-75, зоны и pinned census; context-дверь rc0.
К-05: чисто — вход приёмки :45-56, с отдельным советом о фазе :50.
К-06: чисто — вход verify.py и reference.py: пустые/недоступные снимки именуются NOT_IMPLEMENTED; сбой отсутствующей таблицы является входом предмета.
К-07: чисто — вход model и stage из сдаточного листа, обе реальные двери; `--repo .` rc1 CELLS 76 FAILURES 22 до реализации.
К-08: чисто — вход `--stabs` rc0 в листе и адресные мутации ниже; остаток префикса отдельно назван.
К-09: чисто — вход catalog.CASES, worlds.py и И2, остаток префикса отдельно назван.
К-10: чисто — вход verify.py:evaluate/invoke, rc, обе трубы, фактический annotated tag и refs.
К-11: чисто — вход literal CASES и expected до invoke; источник эталона BASE + hotfix.diff.
К-12: чисто — вход hotfix.diff, Git blob и Python splitlines/TAB канона.
К-13: чисто — вход замкнутые ожидаемые трубы verify.py:evaluate, offline-миры.
К-14: чисто — вход catalog.CASES matched/four-columns/long-decision/duplicates/crlf/ordinary-tail, и соседи мутаций ниже.
К-15: чисто — вход --catalog в сдаточном листе, 76 клеток/16 стабов; собственный --repo rc1, 76/22.
К-16: чисто — вход :7 и :58-66, рисковый класс и собственность установки.
К-17: н/п — станционная существующая дверь, новых продуктовых операций и writers нет.

## Доказательства

Среда: `git switch -C wip/274/critic 90346b63a744e8e6c15c376080dc1fd94d1a8305` rc0; `bash scripts/pre_judge.sh setup --repo "$PWD" --object 90346b63a744e8e6c15c376080dc1fd94d1a8305 --subject 274 --role critic` rc0, OBJECT совпадает. TMPDIR — tmp/j внутри копии. Автор OBJECT — architect.

`python3 -B scripts/judges_policy.py resolve --repo "$PWD"` rc0:
```
{"criticCalls": 2, "reviewerCalls": 2, "adversaryCalls": 2, "environmentRetries": 2, "interruptionRetries": 2, "onExhaustion": "arbiter", "adversary": "risk-only", "testFinding": "residual", "waitingOwner": "yield-slot"}
```
`bash scripts/models_actual.sh --tsv --bind --session Crit274a` rc0, полный вывод:
```
critic	openai-codex/gpt-6.1-terra	allowed	Crit274a	90346b63a744e8e6c15c376080dc1fd94d1a8305
critic	openai-codex/gpt-6.1-terra	allowed	Crit274a	90346b63a744e8e6c15c376080dc1fd94d1a8305
```

Сдаточный лист перезапущен первым предметным прогоном с VALIDATE_STD_SHELLCHECK, SDACHA_BUDZHET_SEK=2400 и SDACHA_TIMEOUT_SEK=900. `nice -n 10 bash scripts/check_sdacha.sh . contracts/274-fast-object-reviewer-perenos.md --run` rc0, сырой вывод:
```
СДАЧА: лист зелёный (двери=11 карта=17/17 дельта=0)
```
Лист исполняет по одной --model, --stabs, --stage-check, --catalog, --sintaksis, --forward, context.py, spec, grammar, threat, precision, сверяя каждый rc с 0. Отдельно `nice -n 10 bash scripts/check_predposylki.sh . contracts/274-fast-object-reviewer-perenos.md` rc0 `PREDPOSYLKI_OK secrets=0 variables=0 environments=0 settings=2`; `nice -n 10 bash scripts/check_ceilings.sh .` rc0 `потолки в порядке`. `cmp fixtures/workshop_project/fast_object_transfer_274/hotfix.diff /tmp/dev-harness-verify/arch274/hotfix-627d606b0.diff` rc0, пустой вывод. `git for-each-ref` подтвердил 248/1,2; 258/1,2; 259/1,2,3; 264/1; 268/1,2; 273/1. Плотная сверка источников и пересечений в работающей context-двери, а не утверждение о регрессе будущей реализации.

`nice -n 10 bash fixtures/workshop_project/fast_object_transfer_274/red_fast_object_transfer_274.sh --repo .` rc1, сырой итог `CELLS 76 FAILURES 22`; красные — 11 именованных transfer-зависимых случаев на каждой двери, в том числе identity, где отсутствие переноса прерывает раньше. Это ожидаемый ДО, не production после реализации.

Отдельная атака будущими тегами: `nice -n 10 bash fixtures/workshop_project/fast_object_transfer_274/red_fast_object_transfer_274.sh --forward` rc0. Существующий forward создаёт собственный Git-мир, до вызова фиксирует ожидаемые rc/трубы/эффект, затем добавляет собственный `frozen/contracts/777/99` и чужой `frozen/contracts/999/99` на будущем коммите и повторяет те же вызовы:
```
FORWARD shell True H b8a15452fc6b6fc72de3bb60069be1dd31be30ff FUTURE aa10cd4b9a9b48b0edf6c4f3bc87ff1a04130634
FORWARD lib True H 3b2dd63b1287b8997f6abe3c519db61a65021478 FUTURE c9318ac393aca8b004f62c1fdbba2a545e1b2249
```

## Независимые мутации в одноразовом клоне

`git clone --local --no-hardlinks "$PWD" "$PWD/tmp/mut"` rc0; свой .git. Ни основная копия, ни установка не менялись. В клоне `attack274.py` оборачивает `reference.prepare` и на готовой модели по одному заменяет исходный предикат, затем вызывает `verify.evaluate` для обеих дверей; `RED` означает отличие от дословного ожидаемого rc/труб/эффекта. Команда `nice -n 10 python3 -B attack274.py`, rc0; полный сырой вывод:
```
blob shell/wrong-blob RED ['rc', 'stdout', 'stderr', 'effect']
blob shell/matched GREEN []
blob lib/wrong-blob RED ['rc', 'stdout', 'stderr', 'effect']
blob lib/matched GREEN []
object shell/wrong-object RED ['rc', 'stdout', 'stderr', 'effect']
object shell/matched GREEN []
object lib/wrong-object RED ['rc', 'stdout', 'stderr', 'effect']
object lib/matched GREEN []
head shell/wrong-head RED ['rc', 'stdout', 'stderr', 'effect']
head shell/matched GREEN []
head lib/wrong-head RED ['rc', 'stdout', 'stderr', 'effect']
head lib/matched GREEN []
decision shell/short-decision RED ['rc', 'stdout', 'stderr', 'effect']
decision shell/matched GREEN []
decision lib/short-decision RED ['rc', 'stdout', 'stderr', 'effect']
decision lib/matched GREEN []
project shell/project-only RED ['rc', 'stdout', 'stderr', 'effect']
project shell/matched RED ['rc', 'stdout', 'stderr', 'effect']
project lib/project-only RED ['rc', 'stdout', 'stderr', 'effect']
project lib/matched RED ['rc', 'stdout', 'stderr', 'effect']
any-review-refusal shell/review-object GREEN []
any-review-refusal shell/matched GREEN []
any-review-refusal lib/review-object GREEN []
any-review-refusal lib/matched GREEN []
read-error shell/missing-table RED ['rc', 'stdout', 'stderr', 'effect']
read-error shell/matched GREEN []
read-error lib/missing-table RED ['rc', 'stdout', 'stderr', 'effect']
read-error lib/matched GREEN []
notice shell/matched RED ['stdout']
notice shell/ordinary-tail GREEN []
notice lib/matched RED ['stderr']
notice lib/ordinary-tail GREEN []
short-row shell/short-row RED ['rc', 'stdout', 'stderr', 'effect']
short-row shell/matched GREEN []
short-row lib/short-row RED ['rc', 'stdout', 'stderr', 'effect']
short-row lib/matched GREEN []
prefix shell/wrong-object GREEN []
prefix shell/matched GREEN []
prefix lib/wrong-object GREEN []
prefix lib/matched GREEN []
```
`project` использует неподходящего для этого мутанта соседа matched (поэтому RED); штатный --stabs использует no-row. `any-review-refusal` меняет только фильтр внутри catch sync_tail, но review-object возникает до catch; его GREEN не демонстрирует обход отказа. Штатный all-refusals в --stabs атакует всю дверь и проверяет отдельные отказы.

`nice -n 10 python3 -B fullprefix274.py` rc0: для всей `--model` замена единственного равенства `cells[1] == obj` на `obj.startswith(cells[1])`; сырой последний вывод `CELLS 76 FAILURES 0` (76 отдельных GREEN, полный вывод захвачен запуском). Контрпример: `nice -n 10 python3 -B prefix274.py` rc0; в строке установки на I заменён только второй ключ на первые 20 hex реального OBJECT, прочие ключи и R сохранены. Сырой вывод:
```
honest shell/wrong-object GREEN []
honest shell/matched GREEN []
honest lib/wrong-object GREEN []
honest lib/matched GREEN []
prefix shell/wrong-object RED ['rc', 'stdout', 'stderr', 'effect']
prefix shell/matched GREEN []
prefix lib/wrong-object RED ['rc', 'stdout', 'stderr', 'effect']
prefix lib/matched GREEN []
```
Перед первым успешным запуском мутаций были два отказа временного инструмента: отсутствовал tmp/j в клоне (FileNotFoundError, rc1), затем конфликт имени импортированного verify (AttributeError, rc1). Создан scratch и загружен именно verify.py семьи; эти сбои не предметная краснота.
