accept
OBJECT=8fa56d5a5419d3096a12ad766fceb1d15aa82e32
СУД: repo=dev-harness; предмет=268; фаза=контракт v1; роль=critic; вызов=1; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; сессия=Crit268a; SHA=8fa56d5a5419d3096a12ad766fceb1d15aa82e32; предыдущий=-

СОВЕТ contracts/268-fast-sudja-slitaya-golova.md:62 — повторная строка о красном merged-safe не говорит «ДО»; соседняя строка 61 уже явно разводит ДО и ПОСЛЕ. Для устранения неоднозначности полезно перенести эту временную оговорку и сюда.

## Карта классов
К-01: чисто — вход: сдаточный лист SDACHA.md и двери формы; pre_judge setup rc0.
К-02: чисто — вход: предмет и Frontier строк 14–39; R-1263 через задание, 258/259/264 в §Существующее.
К-03: чисто — вход: frozen 258/2 И2/И9; сохранение публичного scope и явное условие удостоверения маршрута пересечений перед реализацией.
К-04: чисто — check_context.sh rc0: FROZEN_SOURCES 157 INTERSECTIONS 393 PINNED_TAGS 461; implementer в зонах 258/259/264.
К-05: чисто — вход: §Приёмочный критерий, команды B и формы; контекст ДО/ПОСЛЕ отделён строкой 61.
К-06: чисто — вход: probe.py main, reference.py prior/ancestor; отсутствие якоря/ошибка выдаёт NOT_IMPLEMENTED.
К-07: чисто — --model rc0, CELLS 78 FAILURES 0, включая настоящий замок модели и обе области.
К-08: чисто — --stabs rc0 ZHIVYH 0; собственные мутации ниже краснят адресные клетки.
К-09: чисто — вход: worlds.py: ветви DAG, ff/rebase/octopus, второй родитель, mainline, GC и обе области.
К-10: чисто — вход: probe.py evaluate и lock.py evaluate: байты каналов, снимки, START/ledger.
К-11: чисто — вход: литералы cases.py и снимки до субъекта; future-refs ниже.
К-12: чисто — вход: настоящие Git-команды и pinned scope 258 в reference.py.
К-13: чисто — вход: точное сравнение полных rc/stdout/stderr в probe.py и lock.py.
К-14: чисто — вход: alpha/beta и честные соседи --stabs, пустая дельта и регистр --model.
К-15: чисто — --catalog rc0 CELLS 78 STABS 10; check_context.sh rc0 157/393/461.
К-16: чисто — check_threat_model.sh rc0; вход: доверенный R и исключение компрометации origin/main.
К-17: н/п — станционная Git-дверь, новые продуктовые операции и схемы не заявлены.

## След и проверки
`bash scripts/models_actual.sh --tsv --bind --session Crit268a` rc0, полный вывод:
```
critic	openai-codex/gpt-6.1-terra	allowed	Crit268a	8fa56d5a5419d3096a12ad766fceb1d15aa82e32
critic	openai-codex/gpt-6.1-terra	allowed	Crit268a	8fa56d5a5419d3096a12ad766fceb1d15aa82e32
```
`bash scripts/pre_judge.sh setup --repo "$PWD" --object 8fa56d5a5419d3096a12ad766fceb1d15aa82e32 --subject 268 --role critic` rc0, назначена wip/268/critic. Первоначальный вызов на предоставленном detached HEAD aa2b55de0 получил JUDGE_OBJECT_MISMATCH rc1; после `git switch wip/268/critic` повторное setup успешно.

С TMPDIR=копия/tmp/j и указанным pinned shellcheck: check_spec_ready rc0 `OK`; check_provodka --grammar rc0; check_threat_model rc0 `модель угроз: секция валидна (ЗАЩИЩАЕТ 3 буллет(ов), НЕ ЗАЩИЩАЕТ 4 буллет(ов))`; check_precision_gate rc0 `OK`; --catalog rc0 `CELLS 78 STABS 10`; --sintaksis rc0; --model rc0 `CELLS 78 FAILURES 0`; --stabs rc0, полный вывод:
```
STAB always-admit protected-head/alpha CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STAB always-admit protected-head/beta CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STAB tip-without-ancestor evil-merge/alpha CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STAB tip-without-ancestor evil-merge/beta CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STAB author-base poison-author-base/alpha CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STAB author-base poison-author-base/beta CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STAB head-only evil-merge/alpha CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STAB head-only evil-merge/beta CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STAB accept-ff ff/alpha CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STAB accept-ff ff/beta CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STAB worker-too worker-merged/alpha CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STAB worker-too worker-merged/beta CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STAB worker-origin poison-worker-origin/alpha CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STAB worker-origin poison-worker-origin/beta CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STAB ignore-object object-mismatch/alpha CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STAB ignore-object object-mismatch/beta CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STAB first-candidate ambiguous/alpha CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STAB first-candidate ambiguous/beta CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STAB ignore-mainline off-mainline/alpha CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STAB ignore-mainline off-mainline/beta CONTROL True NAMED_RED True HONEST_NEIGHBOR True
ZHIVYH 0 LIVE []
```
`check_context.sh --future-refs` rc0 `FUTURE_REFS_UNCHANGED`; pinned контекст читается по commit:path. Отдельная проба настоящих refs в созданном worlds.py Git-мире: `nice -n 10 python3 -B tmp/refs268.py` rc0, полный вывод:
```
world=merged-safe/alpha; expected= (0, 'FAST\n', '') before= (0, 'FAST\n', '') after= (0, 'FAST\n', '')
```
В оба world-репозитория между наблюдениями добавлены frozen/contracts/268/99 и frozen/contracts/999/99, указывающие на тот же tip. Это проверка модели, не утверждение о реализованном production.

## Собственные мутации
Одноразовый `git clone --local --no-hardlinks` внутри копии; `nice -n 10 python3 -B tmp/mutate268.py`. Скрипт последовательно удалял из reference.py проверку B≤H, проверку числа родителей и вторую операцию `scope(B,M)`, каждый раз возвращая исходник. Сырой вывод, общая команда rc0:
```
MUTATION base-not-ancestor COMMAND bash fixtures/workshop_project/fast_sudja_slitaya_268/red_fast_sudja_slitaya_268.sh --model --case base-not-ancestor RC 1
RED base-not-ancestor/alpha OUTCOME {"rc": 2, "stdout": "", "stderr": "NOT_DETERMINED: refs.base\n"}
RED base-not-ancestor/beta OUTCOME {"rc": 2, "stdout": "", "stderr": "NOT_DETERMINED: refs.base\n"}
CELLS 2 FAILURES 2

MUTATION octopus COMMAND bash fixtures/workshop_project/fast_sudja_slitaya_268/red_fast_sudja_slitaya_268.sh --model --case octopus RC 1
RED octopus/alpha OUTCOME {"rc": 0, "stdout": "FAST\n", "stderr": ""}
RED octopus/beta OUTCOME {"rc": 0, "stdout": "FAST\n", "stderr": ""}
CELLS 2 FAILURES 2

MUTATION evil-merge COMMAND bash fixtures/workshop_project/fast_sudja_slitaya_268/red_fast_sudja_slitaya_268.sh --model --case evil-merge RC 1
RED evil-merge/alpha OUTCOME {"rc": 0, "stdout": "FAST\n", "stderr": ""}
RED evil-merge/beta OUTCOME {"rc": 0, "stdout": "FAST\n", "stderr": ""}
CELLS 2 FAILURES 2
```

Остаточная граница: доверенный origin/main и Git не контролируются автором PR; ошибочное восстановление исходного PR среди нескольких подходящих merges не обещано — отказ, ловец полный маршрут/оператор (контракт, модель угроз).

`check_sdacha.sh . contracts/268-fast-sudja-slitaya-golova.md --run` при указанном pinned shellcheck и TMPDIR rc0: `СДАЧА: лист зелёный (двери=10 карта=17/17 дельта=0)`. Первый запуск без нужного VALIDATE_STD_SHELLCHECK дал rc1 на --sintaksis rc2; результат не относится к заданной среде.

`B --repo .` до реализации rc1 `CELLS 78 FAILURES 54`: merged-safe/alpha и beta — SUBJECT rc2 `NOT_DETERMINED: refs.base`; lock-merged-safe — rc1 FAST_TRACK_CARD; lock-gc ошибочно rc0 START. Это воспроизведённые дефекты текущего production, на исправление которых направлен контракт, не дефекты предъявленной спецификации.
