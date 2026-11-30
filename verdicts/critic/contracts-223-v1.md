FAIL
OBJECT=46dd72f80569e1f2c7373e6de366e36fd8bda3ef
СУД: репо=dev-harness; предмет=223; фаза=контракт; роль=critic; вызов=4 (узкий; SANKCIJA 13:07Z, арбитраж 0976a866c; только Б-1/Б-2 по списку Arbiter223); модель-план=openai-codex/gpt-6.1-terra; сессия=Crit223i; предыдущий=FAIL вызова 3 (61bd7d0b5, тот же путь)

## Область и решение

Узкое исполнение решения арбитра 0976a866c по Б-1/Б-2. Исходная дверь восстановлена, равная дата теперь различается внешним мутантом; однако клетка не различает подмену якоря при следующей собственной версии, и обязательные остатки в листе отсутствуют. Счёт и фактическую модель, независимость и санкцию оркестратор должен сверить по первичным трассам до материализации; подтверждение в задании не заменяет эту сверку. Другие поверхности не пересуживались. После FAIL новый вызов критика не назначается.

## Блоки

БЛОКИРУЕТ fixtures/workshop_project/arch_ci_review_223/context_freeze.py:83 — мир own-highest-frozen устанавливает для 223/999 ту же дату, что для 223/1, поэтому не различает выбор неправильного якоря.
ОБХОД: исходную операцию получения `creatordate` тега 223/1 в `context_world.py:11-16` заменил в одноразовом клоне на выбор даты высшей числовой версии своего тега, сохранив проверку наличия 223/1 и остальной фильтр. `context_freeze.py` с этим мутантом возвращает rc 0 и 6/4/2/0. Достижимый вход — обычный `git tag frozen/contracts/223/999 frozen/contracts/231/1`; это собственная высшая версия 223 с датой 1795956258 вместо даты якоря 1795689140. На нём тот же мутант даёт rc 1, 76 деклараций и ложное пересечение 231; честный код в том же клоне — rc 0, 75 деклараций. Источник ошибки — замена существующей операции выбора 223/1 выбором высшей собственной версии; источник входа — поддерживаемая Git-операция и уже объявленное состояние own-highest-frozen. Свойство закрытия: клетка различает реальный якорь 223/1 и более позднюю собственную высшую версию, не предписывая механизм реализации.
ПРОИСХОЖДЕНИЕ: дельта
КЛАСС: К-08

БЛОКИРУЕТ fixtures/workshop_project/arch_ci_review_223/SDACHA.md:266 — описание ремонта не фиксирует обязательную конечную границу и ловцов, заданные арбитром.
ОБЯЗАТЕЛЬСТВО: решение `verdicts/arbitration/predmet-223-granica-census.md` (0976a866c), разделы Б-1/Б-2 «ОСТАТОЧНЫЙ РИСК + ЛОВЕЦ», и задание требуют назвать в SDACHA остатки: будущие пересечения за cutoff, --live/reviewer и будущую проводку 236; creatordate не является журналом публикации refs и ловцов adversary/reviewer/CI; конечные клетки не доказывают произвольную реализацию. 236 не объявляется реализованной.
СОСТОЯНИЕ: весь SDACHA.md на OBJECT прочитан; его раздел Architect223h описывает снимок и зелёные результаты, но не содержит этих границ и ловцов. Адресный поиск `НЕ ЗАЩИЩАЕТ|ловц|Ловц|236|публикац` находит только строку 108 о прежней модели угроз, не об историческом census.
НАБЛЮДЕНИЕ: лист не содержит обязательного описания предела нового исторического census; зелёность snapshot не сообщает читателю о необнаруживаемых будущих пересечениях или подмене дат refs. Закрывающее свойство: явно зафиксировать в SDACHA остатки и реально назначенных ловцов по решению арбитра, не выдавая будущую проводку за реализованную.
ПРОИСХОЖДЕНИЕ: узкое-закрытие
КЛАСС: К-16

К ВЛАДЕЛЬЦУ / АРБИТРУ: при исчерпанном разрешённом числе вызовов какой полномочный маршрут исправления и принятия двух перечисленных недостатков разрешён без нового автоматического critic-вызова и без изменения frozen-обязательств?

## Карта классов
К-01: чисто — вход: дельта и машинная дверь SDACHA.
К-02: без изменений с вызова 3.
К-03: чисто — вход: context.py rc 0, 75 деклараций; Context-дверь восстановлена.
К-04: без изменений с вызова 3.
К-05: без изменений с вызова 3.
К-06: чисто — вход: missing-snapshot rc 2 NOT_IMPLEMENTED; красные клетки проверяют предметное сообщение.
К-07: чисто — вход: context_freeze.py rc 0, 6/4/2/0.
К-08: блок — подмена якоря высшей собственной версией проходит клетку.
К-09: чисто — вход: настоящий annotated-тег на равной и следующей секунде.
К-10: чисто — вход: context_freeze.py сравнивает список деклараций с frozen и проверяет причину отказа.
К-11: чисто — вход: 75 деклараций оракула извлечены из frozen 223/1 до вызова.
К-12: чисто — вход: настоящий Git for-each-ref и git show.
К-13: без изменений с вызова 3.
К-14: чисто — вход: два эквивалента в context_freeze.py rc 0.
К-15: чисто — вход: context_freeze.py 6/4/2/0; catalog 51/15/4/55.
К-16: блок — остатки и ловцы арбитража отсутствуют в SDACHA.
К-17: без изменений с вызова 3.

## Сырые проверки и атаки

`git diff --stat 61bd7d0b5 46dd72f80` rc 0: только SDACHA.md, context.py, context_freeze.py, context_world.py (+168/-41). `git diff --exit-code 61bd7d0b5 46dd72f80 -- contracts scripts registry .github` rc 0, пусто; `git diff --exit-code frozen/contracts/223/1 46dd72f80 -- contracts/223-arch-ci-review.md` rc 0, пусто. Тег 223/1: 59719f4043d2eb6a11d9151bb65b98251669acc4. Существование указанных санкции и слов владельца передано заданием, отдельно не утверждается их независимая проверка.

`python3 -B fixtures/workshop_project/arch_ci_review_223/context.py` rc 0: `ДЕКЛАРАЦИИ 75`, источники 201/1 и 224/1. `python3 -B fixtures/workshop_project/arch_ci_review_223/context.py --live` rc 1: `ДЕКЛАРАЦИИ 76`, источник 231/1 и `RuntimeError: CONTRACT_OVERLAPS_INCOMPLETE`. --live не входит в дверь листа. По коду --write вызывает живой census и пишет раздел «Пересечения»; настоящая клетка проверяет запись лишнего пересечения в отдельном Git-мире.

`git for-each-ref --format='%(refname:short) %(objecttype) %(creatordate:unix)' ...` rc 0:
```
frozen/contracts/201/1 commit 1794950005
frozen/contracts/201/2 commit 1795956258
frozen/contracts/223/1 commit 1795689140
frozen/contracts/224/1 commit 1795633409
frozen/contracts/224/2 commit 1795956258
frozen/contracts/231/1 commit 1795956258
```

`python3 -B fixtures/workshop_project/arch_ci_review_223/context_freeze.py` в одноразовом `git clone --no-hardlinks` rc 0:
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
`bash fixtures/workshop_project/arch_ci_review_223/red_arch_ci_review_223.sh --catalog` rc 0: тот же census 6/4/2/0; `KLETKI 51 STABY 15 EKVIVALENTY 4 SVJAZI 55`.

Внешняя подмена `int(created) > snapshot` на `int(created) >= snapshot` в отдельном клоне; `python3 -B fixtures/workshop_project/arch_ci_review_223/context_freeze.py` rc 1:
```
CONTEXT before-freeze rc=0 DECLARATIONS=75
CONTEXT missing-snapshot rc=2 expected=2
CONTEXT own-frozen rc=0 DECLARATIONS=75
CONTEXT own-highest-frozen rc=0 DECLARATIONS=75
CONTEXT equal-date-annotated rc=0 expected=1
CONTEXT equal-date-annotated RED rc=0
```

В том же одноразовом клоне новый соседний мутант: после существующей проверки наличия 223/1 `snapshot = int(created)` заменён получением всех собственных refs `for-each-ref` и выбором `max((int(version), date))`. Сохранены весь остальной helper и реальный код subject. `python3 -B fixtures/workshop_project/arch_ci_review_223/context_freeze.py` rc 0 — полный вывод в точности совпал с приведённым выше честным 6/4/2/0. Затем `python3 -B attack_anchor.py` rc 0: создаёт собственный 223/999 на commit 231/1, запускает мутант и восстанавливаемый из HEAD честный helper на одном состоянии. Сырой существенный вывод:
```
mutant rc= 1
ИСТОЧНИК frozen/contracts/231/1 6081ed201c732a15bbe61f5a59f6c36aa8c23e28 contracts/231-sovmestimost-doski-224.md
ДЕКЛАРАЦИИ 76
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 231 только пути SHA*, остальные гейты сохранены
    raise RuntimeError('CONTRACT_OVERLAPS_INCOMPLETE')
RuntimeError: CONTRACT_OVERLAPS_INCOMPLETE
honest rc= 0
ДЕКЛАРАЦИИ 75
```

В отдельных клонах со своей .git и TMPDIR вне клона:
- `bash scripts/run_ci_lane.sh check:arch-ci-review-223-family-selftest` rc 0: REPO/MODEL/CONTROL 51/0, `ZHIVYH 0 SVJAZI 55`, census 6/4/2/0, `SINTAKSIS 20 SHELLCHECK 2`, замер 303 с.
- `SDACHA_TIMEOUT_SEK=1200 SDACHA_BUDZHET_SEK=3000 VALIDATE_STD_SHELLCHECK=/tmp/dev-harness-verify/sc/shellcheck-v0.11.0/shellcheck VALIDATE_STD_PYTHON=/usr/bin/python3 bash scripts/check_sdacha.sh . contracts/223-arch-ci-review.md --run` rc 0: `СДАЧА: лист зелёный (двери=10 карта=17/17 дельта=6)`; 612 с.
- `pre_critic.sh` отдельно не запускался: задача требует перепроверить хотя бы check_sdacha; авторский rc 0 не выдаётся за свой.

## История

Вызов 2, OBJECT 6c2c9bd45, scoped accept: проверка пустоты дельты различалась двумя клетками, четыре соседние мутации красны, эквиваленты зелены. Его прогоны и выводы — исторические; они не заявляются результатами этого вызова. Вызов 3, OBJECT 123b525d7, FAIL по замене исходной двери и отсутствию различения >=; его полный текст и сырые замеры доступны в `61bd7d0b5:verdicts/critic/contracts-223-v1.md`.
