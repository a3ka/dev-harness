FAIL
OBJECT=123b525d71dd2fe5c3cc08859419593f75c1839a
СУД: репо=dev-harness; предмет=223; фаза=контракт; роль=critic; вызов=3 (узкий; SANKCIJA 11:16:06Z, R-0313; дельта клетки census context_freeze.py и листа SDACHA.md); модель-план=openai-codex/gpt-6.1-terra; сессия=Crit223h; предыдущий=accept вызова 2 (тот же путь)

## Границы и учёт

Только дельта 947165f7a..123b525d7: фильтр снимка и замена двери листа; прежний accept по empty-дельте не пересуждается. Источник санкции и учёта указан в задании; в доступном HEAD HANDOFF запись Crit223h и самостоятельный текст санкции не найдены. Фактическая модель и независимость требуют сверки оркестратором по трассе; утверждение задания не заменяет запись.

## Блоки

БЛОКИРУЕТ fixtures/workshop_project/arch_ci_review_223/SDACHA.md:20 и contracts/223-arch-ci-review.md:52 — замена исполняемой двери не сохраняет явно названную команду замороженной приёмки.
ОБЯЗАТЕЛЬСТВО: frozen/contracts/223/1 требует `python3 -B fixtures/workshop_project/arch_ci_review_223/context.py` rc 0 и все реальные frozen-источники и объявления; :30 говорит о каждом высшем frozen-блобе. Смена риска и сужение frozen-обязательств не делегированы.
СОСТОЯНИЕ: обычный клон с опубликованным поздним frozen/contracts/231/1; замеры автора в SDACHA.md:230–236 и описание задания сообщают именно этот наблюдаемый отказ живого census. Тег имеется в клоне, `creatordate` 1795956258 против 1795689140 для 223/1. Команда контракта не менялась; строка листа заменена другой командой.
НАБЛЮДЕНИЕ: авторский сырой замер pre_critic: `ОТКАЗ: строка 20: фактический rc=1 ≠ заявленного 0: fixtures/workshop_project/arch_ci_review_223/context.py`; задание указывает `CONTRACT_OVERLAPS_INCOMPLETE`. Повторно не запускался уже сообщённый красный тест. Новый лист может стать зелёным на историческом подмножестве, хотя прямая команда frozen остаётся красной. Закрывающее свойство: выполнить прямое frozen-обязательство либо получить полномочное решение об изменении обязательства, а не подменить его свидетельством.
ПРОИСХОЖДЕНИЕ: дельта
КЛАСС: К-03

БЛОКИРУЕТ fixtures/workshop_project/arch_ci_review_223/context_freeze.py:57 и :85 — новая семантика включения равной даты не различается текущей клеткой.
ОБХОД: исходная операция `if int(created) > snapshot:` заменена на `>=`. На имеющихся тегах полный вызов клетки даёт rc 0 и 3/2/1/0. Затем в настоящем Git-клоне создан annotated frozen-тег 231/999 с той же секундой creatordate, что у 223/1, и существующим блобом 231/1. Это допускаемая Git-операция и явно названная в дельте граница равенства. Честный код включает его и возвращает rc 1 CONTRACT_OVERLAPS_INCOMPLETE; тот же мутант ошибочно исключает его и вновь возвращает rc 0 3/2/1/0. Поэтому зелёная клетка не доказывает обещанное включение равных дат; нужен различающий настоящий мир равной даты и проверка эффекта, а не обязательно конкретный способ реализации.
ПРОИСХОЖДЕНИЕ: дельта
КЛАСС: К-08

К ВЛАДЕЛЬЦУ: при исчерпанном бюджете 223 разрешить ли изменение frozen-приёмки 223/1 от живого `context.py` к историческому снимку, несмотря на потерю проверки реальных поздних пересечений, или требовать сохранения прямой команды и каким допустимым маршрутом? Самовольного accept и нового вызова не назначаю.

## Карта классов
К-01: чисто — вход: проверены форма дельты и два изменённых файла.
К-02: чисто — вход: указанные в задании слово владельца и границы узкого суда.
К-03: блок — прямая frozen-команда заменена в листе.
К-04: без изменений с вызова 2.
К-05: без изменений с вызова 2.
К-06: чисто — вход: отсутствие тега 223/1 даёт NOT_IMPLEMENTED rc 2; адресные отрицательные случаи проверяют CONTRACT_OVERLAPS_INCOMPLETE.
К-07: чисто — вход: context_freeze.py rc 0 на трёх состояниях.
К-08: блок — равная дата не различается клеткой.
К-09: чисто — вход: настоящие lightweight и annotated теги с равной секундой в атаке.
К-10: чисто — вход: точные 75 строк и отсутствие собственного источника в трёх состояниях.
К-11: чисто — вход: frozen-блоб 223/1 снимается до вызова census.
К-12: чисто — вход: для дат и объектов используется git for-each-ref и git show.
К-13: без изменений с вызова 2.
К-14: чисто — вход: literal-equality-equivalent rc 0.
К-15: чисто — вход: три состояния, два стаба, один эквивалент и 75 деклараций в сыром выводе.
К-16: без изменений с вызова 2.
К-17: без изменений с вызова 2.

## Сырые проверки и атака

В одноразовом `git clone --no-hardlinks . tmp/critic223-test`: `python3 -B fixtures/workshop_project/arch_ci_review_223/context_freeze.py`, rc 0:
```
CONTEXT before-freeze rc=0 DECLARATIONS=75
CONTEXT own-frozen rc=0 DECLARATIONS=75
CONTEXT own-highest-frozen rc=0 DECLARATIONS=75
CONTEXT self-included rc=1 expected=1
CONTEXT only-first-self-excluded rc=1 expected=1
CONTEXT literal-equality-equivalent rc=0 expected=0
CONTEXT KLETKI 3 STABY 2 EKVIVALENTY 1 ZHIVYH 0
```
Код варианта проверяет не только rc 1: stderr содержит CONTRACT_OVERLAPS_INCOMPLETE и вывод содержит собственное пересечение. `git for-each-ref` на исходных тегах, rc 0:
```
frozen/contracts/223/1 commit 1795689140 59719f4043d2eb6a11d9151bb65b98251669acc4
frozen/contracts/231/1 commit 1795956258 6081ed201c732a15bbe61f5a59f6c36aa8c23e28
```

Атака в отдельном `git clone --no-hardlinks . tmp/critic223-attack`, команда `python3 -B attack223.py` rc 0: скрипт заменил единственное `> snapshot` на `>= snapshot`, запустил клетку, восстановил текст, создал `git tag -a frozen/contracts/231/999 frozen/contracts/231/1 -m 'equal date attack'` с `GIT_COMMITTER_DATE='@1795689140 +0000'`, повторил честный и мутантный запуск, удалил тег, предъявил удаление фильтра и затем удалил тег 223/1. Все действия только в клоне. Сырой вывод (пути traceback сохранены):
```
=== MUTANT_GE_CURRENT_TAGS rc= 0
CONTEXT before-freeze rc=0 DECLARATIONS=75
CONTEXT own-frozen rc=0 DECLARATIONS=75
CONTEXT own-highest-frozen rc=0 DECLARATIONS=75
CONTEXT self-included rc=1 expected=1
CONTEXT only-first-self-excluded rc=1 expected=1
CONTEXT literal-equality-equivalent rc=0 expected=0
CONTEXT KLETKI 3 STABY 2 EKVIVALENTY 1 ZHIVYH 0
GIT tag -a frozen/contracts/231/999 frozen/contracts/231/1 -m equal date attack rc=0 
GIT for-each-ref --format=%(refname:short) %(objecttype) %(creatordate:unix) refs/tags/frozen/contracts/223/1 refs/tags/frozen/contracts/231/999 rc=0 frozen/contracts/223/1 commit 1795689140
frozen/contracts/231/999 tag 1795689140
=== HONEST_EQUAL_TAG rc= 1
CONTEXT before-freeze RED rc=1
Traceback (most recent call last):
  File "/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/td3dbfe371/m/tmp/critic223-attack/tmp/context223-012i__oz/fixtures/workshop_project/arch_ci_review_223/context.py", line 83, in <module>
    main()
  File "/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/td3dbfe371/m/tmp/critic223-attack/tmp/context223-012i__oz/fixtures/workshop_project/arch_ci_review_223/context.py", line 79, in main
    raise RuntimeError('CONTRACT_OVERLAPS_INCOMPLETE')
RuntimeError: CONTRACT_OVERLAPS_INCOMPLETE
=== MUTANT_GE_EQUAL_TAG rc= 0
CONTEXT before-freeze rc=0 DECLARATIONS=75
CONTEXT own-frozen rc=0 DECLARATIONS=75
CONTEXT own-highest-frozen rc=0 DECLARATIONS=75
CONTEXT self-included rc=1 expected=1
CONTEXT only-first-self-excluded rc=1 expected=1
CONTEXT literal-equality-equivalent rc=0 expected=0
CONTEXT KLETKI 3 STABY 2 EKVIVALENTY 1 ZHIVYH 0
GIT tag -d frozen/contracts/231/999 rc=0 Deleted tag 'frozen/contracts/231/999' (was ebe370f26)
=== MUTANT_IGNORE_FILTER rc= 1
CONTEXT before-freeze RED rc=1
Traceback (most recent call last):
  File "/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/td3dbfe371/m/tmp/critic223-attack/tmp/context223-z8bvdwmc/fixtures/workshop_project/arch_ci_review_223/context.py", line 83, in <module>
    main()
  File "/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/td3dbfe371/m/tmp/critic223-attack/tmp/context223-z8bvdwmc/fixtures/workshop_project/arch_ci_review_223/context.py", line 79, in main
    raise RuntimeError('CONTRACT_OVERLAPS_INCOMPLETE')
RuntimeError: CONTRACT_OVERLAPS_INCOMPLETE
GIT tag -d frozen/contracts/223/1 rc=0 Deleted tag 'frozen/contracts/223/1' (was 59719f404)
=== MISSING_SUBJECT_TAG rc= 2
NOT_IMPLEMENTED: CONTEXT223: CONTEXT_WORLD ['git', '-C', '/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/td3dbfe371/m/tmp/critic223-attack', 'show', 'frozen/contracts/223/1^{commit}:contracts/223-arch-ci-review.md']: b"fatal: invalid object name 'frozen/contracts/223/1^{commit}'.\n"
```

## Вызов 2 — сохранённый смысл прежнего вердикта

OBJECT=6c2c9bd45eeb71c684a60d4cced633a5523b0794; Crit223b, scoped accept по дельте от 862ed947bd9a760d33e84b074b51bd42f405c4fd. Содержательно закрыт К-08: удаление существующей проверки пустоты различается двумя клетками HEAD-success и parent-success; четыре соседние мутации красны, эквивалентные предикаты зелены. Независимость подтверждалась `models_actual.sh --bind`, но учётная строка фактической сессии в доступных HANDOFF не была найдена, поэтому accept не материализован без восстановления оркестратором. Предыдущие неизменённые классы и полный текст карты/сырые результаты сохранены в git-истории этого же пути.

### Мутации вызова 2

Дословное удаление `[ "$_a187_npaths" -eq 0 ] ||` из проверки даёт в REPO и MODEL две красные клетки из 47; четыре соседние мутации удаляют инкремент, меняют `-eq 0` на `-eq 1`, `-gt 2` на `-ge 2`, либо обнуляют инициализацию. Каждая дала RED 2; e03/e04 зелены и обоснованы неотрицательностью счётчика и целочисленностью родителей.

### Проверки вызова 2

`check_sdacha --run` rc 0 (двери 10, карта 17/17, дельта 1); `pre_critic` rc 0; precision rc 0; `--stabs` rc 0 (47 контрольных клеток, 43 связи, живых 0); регрессы 187 rc 0 111/0/0, 201 rc 0 62/0/0, 224 rc 0 100/0. Это исторические результаты, не текущие прогоны.
