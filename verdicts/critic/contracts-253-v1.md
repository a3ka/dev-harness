accept
OBJECT=411504e16b3f645182be005a9a1a8b83a0872891
СУД: repo=dev-harness; предмет=253; фаза=контракт; роль=critic; вызов=2/2; модель-план=openai-codex/gpt-6.1-terra; сессия=Crit253b; модель-факт=openai-codex/gpt-6.1-terra; SHA=411504e16b3f645182be005a9a1a8b83a0872891; предыдущий=Crit253a FAIL d84b305a4; исключение=нет

## Область и вывод

Повтор ограничен исправлением К-07 и последствиями дельты; исходные поверхности не переисследованы. `contracts/253-karta-kesh-kljuch.md:32` и `:36`: поддерживаемый rc0 с произвольным stderr и непустым stdout теперь кэшируется, rc1 с посторонней диагностикой и пустой stdout нет. Прежний блок закрыт: воспроизведение Crit253a возвращает полные одинаковые каналы, parser_calls=1; честные соседи проверены отдельно. `probe.py` использует реальный parser и внешний strace, а не только счётчик Python.

Прежний остаток об истории при неизменном дереве адресован: `probe.py:273` создаёт и удаляет второй источник отдельными коммитами, проверяет равенство tree, требует новый cold и неоднозначность; `build.py:28` привязывает мутацию digest(history) к этой клетке и честному reference-warm. Предыдущий FAIL сохранён побайтно в `contracts-253-v1-vyzov1-fail.md`.

## Проверено

- `git remote -v` rc0, origin отсутствовал; после `git remote add origin ssh://git@github.com/a3ka/dev-harness.git`, `git fetch --no-tags origin main wip/253/critic wip/253/architect-a`, `git switch -C wip/253/critic 411504e16b3f645182be005a9a1a8b83a0872891` rc0. На момент fetch origin/wip/253/critic = OBJECT, а origin/wip/253/architect-a = a74256f961e9c0856f3c45cfdd80712be986c5d9, не OBJECT, вопреки заданию; сам OBJECT доступен и авторский коммит подтверждён. Оркестратору требуется сверить доставку авторской ветки.
- `bash scripts/pre_judge.sh setup --repo "$PWD" --object 411504e16b3f645182be005a9a1a8b83a0872891 --subject 253 --role critic` rc0.
- В заданном env-i `bash scripts/check_sdacha.sh . contracts/253-karta-kesh-kljuch.md --run` rc0: `СДАЧА: лист зелёный (двери=8 карта=17/17 дельта=3)`; заявленный rc совпадает. Дверь запускает model/stabs/repo/catalog/syntax/census и три дельта-команды последовательно, без печати их подробных каналов.
- В заданном env-i `bash fixtures/workshop_project/karta_kesh_253/red_karta_kesh_253.sh --stabs` rc0: полный честный контроль 32 клеток зелёный, `STABS 12 ЖИВЫХ 0 []`; выдержка адресных результатов:
```
GREEN cache-mixed-rc0 {"cold": 1, "second": 0, "parser_calls": 1}
GREEN reference-history-only {"cold": 1, "second": 1}
RED cache-mixed-rc0 CACHE_NOT_REUSED CACHE_NOT_REUSED 1
GREEN negative-warm {"cold": 1, "second": 0}
STAB mixed-rc0-cold NAMED_RED True HONEST_NEIGHBOR True
RED reference-history-only REFERENCE_STALE REFERENCE_STALE [0, 'К-01\tн/п\nК-02\tн/п\nК-03\tн/п\nК-04\tн/п\nК-05\tн/п\nК-06\tблок\nК-07\tн/п\nК-08\tн/п\nК-09\tн/п\nК-10\tн/п\nК-11\tн/п\nК-12\tн/п\nК-13\tн/п\nК-14\tн/п\nК-15\tн/п\nК-16\tн/п\nК-17\tн/п\n', '']
GREEN reference-warm {"cold": 1, "second": 0}
STAB blind-history NAMED_RED True HONEST_NEIGHBOR True
STABS 12 ЖИВЫХ 0 []
```
- В заданном env-i `python3 -B fixtures/workshop_project/karta_kesh_253/verify.py --critic-repro` rc0:
```
attempt= 0 result= (0, 'К-01\tблок\n', 'ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED test\nother diagnostic\n')
attempt= 1 result= (0, 'К-01\tблок\n', 'ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED test\nother diagnostic\n')
parser_calls= 1
```
- Собственная соседняя проверка `python3 -B "$PWD/tmp/critic253-neighbors.py"` в том же env-i, rc0: постоянный ключ, раздельный SQLite-state на случай, два вызова, сравнение всех каналов:
```
rc= 0 stderr= 'unrelated diagnostic\n' parser_calls= 1
rc= 1 stderr= 'ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED test\n' parser_calls= 1
rc= 1 stderr= 'unrelated diagnostic\n' parser_calls= 2
```
- Собственная соседняя мутация `python3 -B "$PWD/tmp/critic253-mutation.py"` в том же env-i, rc0: операция `result.returncode == 0 or` в копии модели заменена на `(result.returncode == 0 and warnings_only) or`; независимая от смешанного предупреждения диагностика rc0 даёт два parser exec, честный rc1 warning — один. Это тот же класс прежнего дефекта, адресованный `mixed-rc0-cold` в `build.LINKS`. Сырой вывод:
```
mutant rc= 0 stderr= 'unrelated diagnostic\n' parser_calls= 2
mutant rc= 1 stderr= 'ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED test\n' parser_calls= 1
```
- `git fetch --no-tags origin wip/011/s1/orchestrator` rc0; HANDOFF содержит запись вызова Crit253b до старта, фактическую модель оркестратор обязан дописать и сверить независимость.

## Карта классов

К-01: чисто — сдаточный лист rc0; прочее без изменений с вызова 1.
К-02: чисто — вход первого вызова: задание, И1–И6 и форк; без изменений.
К-03: чисто — вход: новый предикат rc0 и сценарии соседей выше.
К-04: чисто — вход первого вызова: зоны контракта и pinned census; без изменений.
К-05: чисто — вход первого вызова: приёмочные команды; без изменений.
К-06: чисто — вход первого вызова: И6 и обработка ошибок probe.py; без изменений.
К-07: чисто — `--critic-repro` rc0, parser_calls=1.
К-08: чисто — `--stabs` rc0, адресные мутации старого предиката и digest(history).
К-09: чисто — `--stabs` rc0: дополнительные четыре процессных случая и отдельный history-only.
К-10: чисто — вход: `probe.py` сравнение каналов и внешний strace.
К-11: чисто — вход первого вызова: pinned canonical; без изменений.
К-12: чисто — вход первого вызова: штатный karta_proverit и реестр; без изменений.
К-13: н/п — секреты и их публикация вне предмета; без изменений.
К-14: чисто — собственные соседние случаи rc0/rc1 выше.
К-15: чисто — `check_sdacha --run` rc0 включает catalog и census дельты.
К-16: чисто — вход первого вызова: рисковый класс по безопасности допуска и модель угроз; без изменений.
К-17: н/п — станционная библиотека, продуктовая операция 188 не объявлена; без изменений.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Crit253b` rc0, полный вывод:
```
critic	openai-codex/gpt-6.1-terra	allowed	Crit253b	411504e16b3f645182be005a9a1a8b83a0872891
critic	openai-codex/gpt-6.1-terra	allowed	Crit253b	411504e16b3f645182be005a9a1a8b83a0872891
```

## Непроверенное и freeze

Повторный полный аудит исходной модели угроз и всех frozen-блобов не выполнялся. Прежний вердикт указывает ограничения первого прохода; этот повтор их не расширяет. Production 253 не реализован. Freeze требует независимого свидетельства форка и полномочного слова владельца на замену frozen-обязательств, строки плана и материализации фактической модели/независимости в учёте суда; порядок 251 перед реализацией 253. CI-проводка и суды реализации следуют после реализации.
