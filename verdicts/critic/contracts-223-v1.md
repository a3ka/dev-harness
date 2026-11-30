accept
OBJECT=867aaad7117a73f97f4fcbf9ef4b9124c2df46e2
СУД: репо=dev-harness; предмет=223; фаза=контракт; роль=critic; вызов=5 (последний узкий; R-0341, SANKCIJA 14:03Z; только Б-1/Б-2 вызова 4); модель-план=openai-codex/gpt-6.1-terra; сессия=Crit223j; предыдущий=FAIL вызова 4 (d374a6a1e, тот же путь)

## Область и решение

Последний узкий суд по Б-1 и Б-2 вызова 4 и зависимому регрессу; прочие поверхности не пересуживались. Основание и санкция переданы заданием; сверка первичных трасс, счёта, фактической модели и независимости до материализации остаётся оркестратору. Вердикт не разрешает done или публикацию и не заменяет требуемые суды реализации.

Б-1 закрыт: разнесены даты 223/1, 000/1 и 223/999; на прежнем OBJECT внешняя замена даты на дату высшей собственной версии проходит батарею, на новом краснит именно own-highest-frozen предметным CONTRACT_OVERLAPS_INCOMPLETE. Внутренняя адресная связь проверяет точное множество 75 + объявление 000, то есть это не служебный отказ. Отдельное состояние с 999 внутри снимка сохраняет self-стабы.

Б-2 закрыт: SDACHA.md:301–309 перечисляет будущие пересечения и --live/reviewer, проводку 236 без заявления готовности, метаданные creatordate не как журнал refs и adversary/reviewer/CI, конечность клеток и их ловцов; установленный обход равенства не принят остатком. Здесь же историческая приёмка объяснена без v+1. Строка машинной дельты К-16 исполняет штатный check_threat_model rc 0; содержательная граница отдельно сверена с арбитражем 0976a866c, машинная проверка сама её не доказывает.

`git diff --stat d374a6a1e 867aaad71` rc 0: только SDACHA.md и context_freeze.py (+88/−10); `git diff --exit-code d374a6a1e 867aaad71 -- contracts scripts registry .github` rc 0; `git diff --exit-code frozen/contracts/223/1 867aaad71 -- contracts/223-arch-ci-review.md` rc 0. Тег 223/1 указывает на 59719f4043d2eb6a11d9151bb65b98251669acc4. Теги дельтой коммитов не изменяются; изменение ref 223/1 отдельно не заявляется как исторически измеренное.

## Карта классов
К-01: без изменений с вызова 4.
К-02: без изменений с вызова 4.
К-03: без изменений с вызова 4.
К-04: без изменений с вызова 4.
К-05: без изменений с вызова 4.
К-06: чисто — вход: missing-snapshot rc 2; при включении 000 ожидается CONTRACT_OVERLAPS_INCOMPLETE и точная лишняя декларация.
К-07: чисто — вход: честный context_freeze.py rc 0, 7/5/2/0.
К-08: чисто — вход: внешний мутант высшей собственной версии до rc 0, после rc 1 own-highest-frozen; внутренняя адресная проверка 000 предметная.
К-09: без изменений с вызова 4.
К-10: без изменений с вызова 4.
К-11: без изменений с вызова 4.
К-12: без изменений с вызова 4.
К-13: без изменений с вызова 4.
К-14: чисто — вход: boundary-equivalent и literal-equality-equivalent зелены в context_freeze.py.
К-15: чисто — вход: context_freeze.py rc 0, 7/5/2/0.
К-16: чисто — вход: SDACHA.md:301–309 и арбитраж 0976a866c; check_threat_model.sh rc 0.
К-17: без изменений с вызова 4.

## Сырые проверки и атаки

`python3 -B fixtures/workshop_project/arch_ci_review_223/context.py` rc 0, `ДЕКЛАРАЦИИ 75`; `python3 -B fixtures/workshop_project/arch_ci_review_223/context.py --live` rc 1, `ДЕКЛАРАЦИИ 76`, `ИСТОЧНИК frozen/contracts/231/1`, `RuntimeError: CONTRACT_OVERLAPS_INCOMPLETE`. Команды исполнялись на OBJECT без изменения тегов. `bash scripts/check_threat_model.sh . contracts/223-arch-ci-review.md` rc 0:
```
модель угроз: секция валидна (ЗАЩИЩАЕТ 3 буллет(ов), НЕ ЗАЩИЩАЕТ 3 буллет(ов))
```

В одноразовом клоне на новом OBJECT `python3 -B fixtures/workshop_project/arch_ci_review_223/context_freeze.py` rc 0:
```
CONTEXT before-freeze rc=0 DECLARATIONS=75
CONTEXT missing-snapshot rc=2 expected=2
CONTEXT own-frozen rc=0 DECLARATIONS=75
CONTEXT own-highest-frozen rc=0 DECLARATIONS=75
CONTEXT highest-own-version-anchor -> own-highest-frozen rc=1 expected=1 RED
CONTEXT equal-date-annotated rc=1 expected=1
CONTEXT boundary-mutant -> equal-date-annotated rc=0 expected=0 RED
CONTEXT later-date-annotated rc=0 expected=0
CONTEXT boundary-mutant -> later-date-annotated rc=1 expected=1 RED
CONTEXT boundary-equivalent rc=0 expected=0 (equal/later)
CONTEXT own-highest-in-snapshot rc=0 DECLARATIONS=75
CONTEXT self-included rc=1 expected=1
CONTEXT only-first-self-excluded rc=1 expected=1
CONTEXT literal-equality-equivalent rc=0 expected=0
CONTEXT KLETKI 7 STABY 5 EKVIVALENTY 2 ZHIVYH 0
```

В одноразовых клонах временный attack.py заменял единственную строку `snapshot = int(created)` после проверки наличия 223/1 на выбор `(версия, дата)` максимальной собственной версии; остальной код не менялся, helper восстанавливался. `python3 -B attack.py own`, старый OBJECT 46dd72f80: команда rc 0, внутри MUTANT own RC 0:
```
CONTEXT before-freeze rc=0 DECLARATIONS=75
CONTEXT missing-snapshot rc=2 expected=2
CONTEXT own-frozen rc=0 DECLARATIONS=75
CONTEXT own-highest-frozen rc=0 DECLARATIONS=75
CONTEXT equal-date-annotated rc=1 expected=1
CONTEXT boundary-mutant -> equal-date-annotated rc=0 expected=0 RED
CONTEXT later-date-annotated rc=0 expected=0
CONTEXT boundary-mutant -> later-date-annotated rc=1 expected=1 RED
CONTEXT boundary-equivalent rc=0 expected=0 (equal/later)
CONTEXT self-included rc=1 expected=1
CONTEXT only-first-self-excluded rc=1 expected=1
CONTEXT literal-equality-equivalent rc=0 expected=0
CONTEXT KLETKI 6 STABY 4 EKVIVALENTY 2 ZHIVYH 0
```
На новом OBJECT `python3 -B ../../scratch-223-old/attack.py own` rc 0:
```
MUTANT own RC 1
STDOUT:
CONTEXT before-freeze rc=0 DECLARATIONS=75
CONTEXT missing-snapshot rc=2 expected=2
CONTEXT own-frozen rc=0 DECLARATIONS=75
STDERR:
CONTEXT own-highest-frozen RED rc=1
Traceback (most recent call last):
  File "/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/tba33a90c3/m/scratch-223-new/scratch-223-lane/tmp/context223-siwrvr15/fixtures/workshop_project/arch_ci_review_223/context.py", line 87, in <module>
    main()
  File "/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/tba33a90c3/m/scratch-223-new/scratch-223-lane/tmp/context223-siwrvr15/fixtures/workshop_project/arch_ci_review_223/context.py", line 82, in main
    raise RuntimeError('CONTRACT_OVERLAPS_INCOMPLETE')
RuntimeError: CONTRACT_OVERLAPS_INCOMPLETE
```
Условие `check(..., 1, extra)` в клетке требует не только rc 1, но ровно ожидаемые объявления плюс 000 и эту ошибку. Отдельное диагностическое добавление вывода в `check` на одноразовой копии `context_freeze.py` (`python3 -B ../../scratch-223-old/inspect_world.py`, rc 0) подтвердило непосредственно для этой связи:
```
CONTEXT highest-own-version-anchor -> own-highest-frozen rc=1 expected=1 RED
RAW-000-STDOUT ['ИСТОЧНИК frozen/contracts/000/1 8cbf0137722070d5b7f44a9537dd23a06331b9cd contracts/000-equal-date.md', 'ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 000 только пути SHA*, остальные гейты сохранены']
RAW-000-STDERR ['RuntimeError: CONTRACT_OVERLAPS_INCOMPLETE']
```
Диагностика печатала также остальные клетки и завершилась `BATTERY RC 0`; логи не подменяют исходную немодифицированную батарею выше.

Соседняя замена той же операции на максимальную версию среди всех предметов, с сохранением проверки существования 223/1: `python3 -B ../../scratch-223-old/attack.py all` rc 0:
```
MUTANT all RC 1
STDOUT:
STDERR:
CONTEXT before-freeze RED rc=1
Traceback (most recent call last):
  File "/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/tba33a90c3/m/scratch-223-new/scratch-223-lane/tmp/context223-buzyu25d/fixtures/workshop_project/arch_ci_review_223/context.py", line 87, in <module>
    main()
  File "/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/tba33a90c3/m/scratch-223-new/scratch-223-lane/tmp/context223-buzyu25d/fixtures/workshop_project/arch_ci_review_223/context.py", line 82, in main
    raise RuntimeError('CONTRACT_OVERLAPS_INCOMPLETE')
RuntimeError: CONTRACT_OVERLAPS_INCOMPLETE
```
Общий helper используется и при подготовке исходного мира, поэтому результат не следует приписывать поимке именно own-highest-frozen.

`bash scripts/run_ci_lane.sh check:arch-ci-review-223-family-selftest` в одноразовом клоне rc 0, 293 с: REPO/MODEL/CONTROL 51 зелёных, `ZHIVYH 0 SVJAZI 55`, census 7/5/2/0, `SINTAKSIS 20 SHELLCHECK 2`. `SDACHA_TIMEOUT_SEK=1200 SDACHA_BUDZHET_SEK=3000 VALIDATE_STD_SHELLCHECK=/tmp/dev-harness-verify/sc/shellcheck-v0.11.0/shellcheck VALIDATE_STD_PYTHON=/usr/bin/python3 bash scripts/check_sdacha.sh . contracts/223-arch-ci-review.md --run` rc 0, 589 с:
```
СДАЧА: лист зелёный (двери=10 карта=17/17 дельта=7)
```
`bash scripts/check_verdict_karta.sh . verdicts/critic/contracts-223-v1.md` rc 0: `КАРТА: 17/17 зелёный` (карта не изменялась при записи сырых результатов). Одноразовые клоны удалены.
