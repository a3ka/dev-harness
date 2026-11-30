FAIL
OBJECT=0f452dcf7d96ef6c896e4c82fb8fa6fb4ba545ec
СУД: репо=dev-harness; предмет=223; фаза=реализация; роль=adversary; вызов=4 (scoped Adv4; R-0345, SANKCIJA 15:13Z; только блок лексического сравнения версий Adv3 73f0328f3); сессия=Adv223d

## Сохранённый вердикт предыдущего вызова (полностью)

FAIL
OBJECT=867aaad7117a73f97f4fcbf9ef4b9124c2df46e2
СУД: репо=dev-harness; предмет=223; фаза=реализация; роль=adversary; вызов=3 (scoped Adv3; R-0334, SANKCIJA 14:03Z; ремонт census по арбитражу 0976a866c; критик вызова 5 accept 419e9494a); сессия=Adv223c

Предыдущая шапка вызова 2: accept; OBJECT=c1a83c1ad4acf7b4fb2c69f4a505202232cf8c37; роль=adversary; вызов=2; сессия=Adv223b.

Счёт: первый вызов полный FAIL, этот второй и последний scoped, арбитражей нет. `scripts/models_actual.sh --tsv --bind` подтверждает разные сессии и модели. SourceCanon и архитектурная модель 188 не объявлены. Область повтора — два прежних блока, дельта census и CI и зависимые регрессы, не полный повтор. CI на OBJECT подтверждён: `gh run list --commit c1a83c1ad4acf7b4fb2c69f4a505202232cf8c37` → run 45823227176 completed/success; `gh pr checks 1447` показывает ci l4 pass с семьёй 223, остальные обязательные проверки pass, vorota skipping. Предыдущий CI был незавершён, теперь порядок допуска подтверждён.

## Закрытие К-04

ПРОИСХОЖДЕНИЕ: исправление orchestrator в `registry/ci-steps.tsv:341` и генерируемой секции ci.yml. КЛАСС: К-04. ОБХОД прежний: CI не исполнял обязательный shellcheck. Теперь строка содержит `--repo .`, `--model`, `--stabs`, `--catalog`, загрузку `shellcheck-v0.11.0.linux.x86_64.tar.gz`, `VALIDATE_STD_SHELLCHECK` и `--sintaksis`.

В отдельном клоне к `model/done_contract.sh` добавлена недостижимая корректная Bash-строка `if false; then echo $adv223_unquoted; fi`, затем пересчитан SHA-256 в `source.json`. Контроль прямым shellcheck 0.11.0:
```
line 980: if false; then echo $adv223_unquoted; fi
SC2154 (warning): adv223_unquoted is referenced but not assigned.
SC2086 (info): Double quote to prevent globbing and word splitting.
DIRECT SHELLCHECK rc=1
```
Отдельный `B --sintaksis` дал rc 2 `NOT_IMPLEMENTED: ARCH223: COMMAND [... validate_std.sh ... model/done_contract.sh]: b''`. Полная точная команда строки реестра выполнена в клоне: первые режимы `--repo` и `--model` дали 47/0, `--stabs` — `ZHIVYH 0 SVJAZI 43`, `--catalog` — 47/12/4/43 и CONTEXT 3/2/1; затем `--sintaksis` дал тот же `NOT_IMPLEMENTED`, общая команда rc 2. ОБХОД предыдущего вызова закрыт: CI не зелёный на том же дефекте, непосредственно подтверждённом shellcheck. rc 2 — отказ проверки, а не предметный red-стаб.

## Закрытие К-01

ПРОИСХОЖДЕНИЕ: Architect223c, `fixtures/workshop_project/arch_ci_review_223/context.py` и `context_freeze.py`. КЛАСС: К-01. ОБХОД прежний: свой frozen-тег делал обязательную сдачу красной. Новый census исключает только номер SUBJECT до выбора высшей версии; код сравнивает `n == SUBJECT`, чужие контракты не исключает. Тест воспроизводит до freeze, 223/1 и 223/999; декларации сняты из frozen-контракта до вызова испытуемого CLI.

Независимые мутации в отдельном клоне по одной: `if n == '228':` вместо исключения SUBJECT; аналогично 224; `if '22' in n:`; `if n:`. В каждом случае `B --catalog` rc 2, не ложный успех. Сырой существенный вывод:
```
wrong-228: CONTEXT own-frozen RED rc=1; RC=2
wrong-224: CONTEXT before-freeze RED rc=0; RC=2
substring-22: CONTEXT before-freeze RED rc=0; RC=2
exclude-all: CONTEXT before-freeze RED rc=1; RC=2
```
В двух средних строках `rc=0` — rc самого ошибочного context.py, но каталог отказал из-за расхождения точных деклараций. Отдельно `if n == SUBJECT or n == '228':` дал rc 2 `CONTEXT_MUTATION_ANCHOR`; это статическое выявление изменения якоря, не доказательство наблюдаемого пересечения 228. Существующие стабы проверяют self-included и only-first-self-excluded, не отдельный стаб «исключены все»; последняя мутация выше проверена независимо. Причина прежней красной сдачи устранена без изменения frozen-контракта.

## Карта классов
К-01: чисто — исправление census и независимые мутации/декларации 75; подробности выше.
К-02: чисто — вход: исходное и scoped задания, полный предыдущий вердикт, frozen 223; sourceCanon не объявлен.
К-03: чисто — зависимые регрессы 224/187/201, результаты ниже.
К-04: чисто — CI исполняет все режимы; дефект SC2086 отвергнут полной CI-командой.
К-05: чисто — контрактные rc-команды и полное выполнение строки CI, не только наличие текста.
К-06: чисто — результаты rc 2 названы отказом окружения/проверки, а не пойманной предметной мутацией.
К-07: чисто — честный контроль модели и носителя в регрессах; независимый зелёный catalog включает три Git-состояния.
К-08: чисто — четыре новые мутации census не дают зелёной батареи; три старых расширения классификатора остаются советом ниже.
К-09: чисто — census до/после собственной заморозки и высшей версии; чужие исключения проверены отдельно.
К-10: чисто — точные множества 75 строк и отсутствие своего источника, не только rc; SC2086 подтверждён прямым shellcheck.
К-11: чисто — независимый frozen-блоб задаёт 75 ожидаемых строк до вызова CLI.
К-12: чисто — реальный Git, отдельный клон и пинованный shellcheck; полной CI-команде предъявлен синтаксически допустимый дефект.
К-13: н/п — новые секретные входы и недоверенный PATH не входят в границу модели угроз.
К-14: чисто — literal-equality-equivalent rc 0, self-included и only-first-self-excluded rc 1.
К-15: чисто — каталог фиксирует 47/12/4/43 и отдельные CONTEXT 3/2/1, не нулевую выборку.
К-16: чисто — рисковый класс и границы доверенной среды подтверждены, порядок CI → adversary соблюдён.
К-17: н/п — станционный механизм, модель 188 не объявлена.

## Советы предыдущего вызова

СОВЕТ, К-08: в исходном вызове отдельно расширялись шаблоны `.review.bak/*`, `.Review/*`, `other/.review/*`, и батарея оставалась 47/0; искусственные реальные Git-миры давали честная дверь GREEN rc=1 против мутанта RED rc=0. На текущем OBJECT production не изменилась: `git diff 704a67d72 c1a83c1ad4acf7b4fb2c69f4a505202232cf8c37 -- scripts/` пуст; конкретная `_arch_ci_service_path` принимает только `.harness/*|.review/*`, все три соседних пути попадают в `*) return 1`. Достижимого ложного done на честной production эти три примера не демонстрируют. Это специально добавленные ветви без источника ошибочного механизма, поэтому по §Порог советы, а не блок.

## НЕ ЗАЩИЩАЕТ

ОСТАТОК: К-16 — не укусил: наблюдение полного вызова `semantic-product-in-service GREEN rc=0` на `.review/product.js` — содержательная классификация внутри служебного каталога не обещана, ловцы reviewer/adversary и владельцы каталогов; production не изменилась.
ОСТАТОК: К-13 — не укусил: в полном вызове отсутствие git в PATH давало `NOT_IMPLEMENTED` rc 2; согласованная подмена Git/PATH/API исключена моделью угроз, проверка не объявляет её защищённой.
ОСТАТОК: К-03 — не укусил: прежний полный вызов дал 224/187/201 зелёные; отдельные регрессы scoped повтора приведены ниже. Независимые done-ноги и профиль не подменяются проверкой 223. Номера К-NN сопоставлены общему каталогу классов, сам контракт остатки так не нумерует.

## Регресс и сдача

Команды выполнены последовательно в SSH-origin-клоне на OBJECT; fetch origin тегов подтвердил `frozen/contracts/223/1` и `frozen/contracts/228/1`. `TMPDIR` внутри клона, `VALIDATE_STD_SHELLCHECK` — установленный 0.11.0, `SDACHA_TIMEOUT_SEK=1200 SDACHA_BUDZHET_SEK=2400`. B = `bash fixtures/workshop_project/arch_ci_review_223/red_arch_ci_review_223.sh`. Сырой итог:
```
B --repo .       rc=0 KLETKI 47 KRASNYH 0
B --model        rc=0 KLETKI 47 KRASNYH 0
B --stabs        rc=0 ZHIVYH 0 SVJAZI 43
B --catalog      rc=0 KLETKI 47 STABY 12 EKVIVALENTY 4 SVJAZI 43
CONTEXT before-freeze rc=0 DECLARATIONS=75
CONTEXT own-frozen rc=0 DECLARATIONS=75
CONTEXT own-highest-frozen rc=0 DECLARATIONS=75
CONTEXT self-included rc=1 expected=1
CONTEXT only-first-self-excluded rc=1 expected=1
CONTEXT literal-equality-equivalent rc=0 expected=0
CONTEXT KLETKI 3 STABY 2 EKVIVALENTY 1 ZHIVYH 0
B --sintaksis    rc=0 SINTAKSIS 17 SHELLCHECK 2
224 --repo .     rc=0 KLETKI 100 KRASNYH 0
187 --repo .     rc=0 CELLS=111 STABS=0 FAILURES=0; pin-diagnostic-boundary-selfcheck 9/9
201 --repo .     rc=0 CELLS=62 STABS=0 FAILURES=0
python3 -B fixtures/workshop_project/arch_ci_review_223/context.py   rc=0 ДЕКЛАРАЦИИ 75
bash scripts/gen_ci_steps.sh --check                                rc=0
bash scripts/check_precision_gate.sh "$PWD" contracts/223-arch-ci-review.md   rc=0 OK
bash scripts/check_sdacha.sh "$PWD" contracts/223-arch-ci-review.md --run    rc=0 СДАЧА: лист зелёный (двери=10 карта=17/17 дельта=2)
bash scripts/pre_critic.sh contracts/223-arch-ci-review.md           rc=0 КРИТИК: дверь зелёная
```
Полные пути соседних семейств: `fixtures/workshop_project/svezhest_verdikta_done_224/red_svezhest_verdikta_done_224.sh`, `fixtures/workshop_project/architecture_process_187/red_architecture_process_187.sh`, `fixtures/workshop_project/done_dver_soderzhatelnaja_201/red_done_dver_201.sh`. Изменения ci.yml относительно прежнего OBJECT находятся только между маркерами GENERATED CI JOBS; генератор подтвердил соответствие реестру. `pre_judge.sh verdict --repo <своя копия> --file <абсолютный вердикт>` rc 0 `VERDICT_BRANCH=wip/223/adversary`.

## Вызов 3 — Adv223c, scoped ремонт census

ПРОИСХОЖДЕНИЕ: дельта ремонта общего отбора и selftest. КЛАСС: К-08/К-09. Область — только исторический census/default/live, его Git-входы и CI; ARCH_CI и чужие семьи не пересуждались. Основание вызова и независимость переданы оркестратором; sourceCanon и архитектурная модель 188 не объявлены.

### БЛОКИРУЕТ — лексическое сравнение версий не различается батареей

ОБЯЗАТЕЛЬСТВО: арбитраж 0976a866c, Б-1 п. 2: после фильтра по дате выбирать высшую **числовую** версию каждого чужого контракта; настоящий источник и все его пересечения; контракт 223 строка приёмки Context. Источник входа — обычный реальный Git-тег версии 10, разрешённая числовая версия и исторический момент до 223/1. Источник ошибочного механизма — замена уже существующего числового сравнения в `context.py`: `int(v) > tags[n][0]` на `v > str(tags[n][0])`, при сохранении остальной реализации. Это не специально добавленный фильтр.

ОБХОД: на обычном полном наборе тегов OBJECT `python3 -B fixtures/workshop_project/arch_ci_review_223/context_freeze.py` с единственной указанной заменой дал rc 0, `CONTEXT KLETKI 7 STABY 5 EKVIVALENTY 2 ZHIVYH 0`. Самотест реконструирует для каждого чужого номера только одну высшую версию, поэтому на соревнующихся версиях испытуемый код не испытывается. Это отдельная дыра от принятого остатка о произвольной злонамеренной программе: сбой возникает в замене существующего числового сравнения на строковое, предусмотренный сценарий разных версий.

СОСТОЯНИЕ и воспроизведение: в отдельном `git clone --no-hardlinks` с тегами OBJECT к `contracts/002-*.md` добавлена строка `ЗОНА implementer: scripts/done_contract.sh`, только этот файл закоммичен с `GIT_AUTHOR_DATE='@946684800 +0000' GIT_COMMITTER_DATE='@946684800 +0000'`; на коммит создан настоящий annotated `frozen/contracts/002/10` с той же tagger date. Имеющиеся 002/1…7 и 223/1 не переставлены. Это реконструкция возможного исторического мира, не утверждение, что такой ref опубликован на origin сегодня. На одном и том же мире:

```
python3 -B fixtures/workshop_project/arch_ci_review_223/context.py
honest RC 1 SOURCE frozen/contracts/002/10
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 002 только пути SHA*, остальные гейты сохранены
RuntimeError: CONTRACT_OVERLAPS_INCOMPLETE
# единственная замена int(v) > tags[n][0] на v > str(tags[n][0])
python3 -B fixtures/workshop_project/arch_ci_review_223/context.py
lexical RC 0 SOURCE frozen/contracts/002/7
NEW [] ERROR []
```

Честный код здесь правильно отказывает; достигнутая ложная зелень относится к мутанту, а не к честному коду. Проверяемое закрывающее свойство — в одном Git-мире не менее двух конкурирующих допустимых числовых версий, включая переход через 9/10, с независимым ожидаемым источником и отличающимся пересечением. Исторические метаданные и изменённые refs не принимаются как доказательство канонического origin; тестируют заявленную операцию выбора.

### Остатки — атакованы до интерпретации

ОСТАТОК: К-16 — укусил, не блок: удаление реально доступного `frozen/contracts/224/1` в клоне после `git fetch --tags origin`: `python3 -B .../context.py` до rc 0 `ДЕКЛАРАЦИИ 75`, источник 224/1; после rc 0 `ДЕКЛАРАЦИИ 74`, источника 224 нет. `python3 -B .../context_freeze.py` после удаления rc 1 `CONTEXT before-freeze RED rc=0`. Изменение состава refs прямо названо и принято арбитражем; CI-клетка заметила потерю, но самостоятельная дверь Context нет. Это не новый блок.

ОСТАТОК: К-08 — укусил: указанная выше замена числового сравнения на лексическое, самотест rc 0; отличающий Git-мир даёт 1 против 0. Это не огульное требование отлавливать любую злонамеренную программу: операция и нормальный диапазон версий явно обещаны.

### Независимые поодиночке мутации

Все мутации только в одноразовом полном клоне, между прогонами исходные bytes `context.py` и `context_world.py` восстанавливались; команда `python3 -B fixtures/workshop_project/arch_ci_review_223/context_freeze.py`:

| Подмена | Сырой rc | Наблюдение |
|---|---:|---|
| сравнение версий строками вместо числа | 0 | пропущена, KLETKI 7 STABY 5 EKVIVALENTY 2 ZHIVYH 0 |
| default всегда live | 1 | missing-snapshot RED rc=0 |
| helper возвращает пустой массив | 1 | before-freeze RED rc=1 |
| missing-snapshot exit 2 заменён exit 0 | 1 | missing-snapshot RED rc=0 |
| --write использует snapshot, не live | 1 | отказ в later-date после проверки записи |
| `>` на `>=` | 1 | equal-date-annotated RED rc=0 |
| фильтр времени выключен | 1 | before-freeze RED rc=1; общий helper изменил подготовку мира, не приписывается конкретной границе |
| дата 223/999 вместо 223/1 | 2 | отсутствующий тег при подготовке, NOT_IMPLEMENTED; это не предметная поимка |
| имя git заменено отсутствующим бинарём | 2 | NOT_IMPLEMENTED No such file; не успех и не предметная поимка |
| зашитый cutoff 1795689140 | 1 | own-highest-frozen RED rc=1 |
| удалено исключение SUBJECT | 1 | own-frozen RED rc=1 |

Позитивный контроль на честном полном клоне: `context.py` rc 0, 75; `context.py --live` rc 1, 76 и CONTRACT_OVERLAPS_INCOMPLETE; `context_freeze.py` rc 0, 7/5/2/0, включая честные эквиваленты. Отдельный tagged git-world для /10 демонстрирует оба настоящих исхода выше. Внутренняя статистика `ZHIVYH 0` относится только к пяти предусмотренным стабам, а не всем ошибкам; общий helper используется и для подготовки исходных refs, поэтому при его мутации отказ на подготовке не доказывает различение испытуемой границы.

### Чистый checkout и CI

`.github/workflows/ci.yml` job `ci`, matrix `l5`: `actions/checkout@v4`, `fetch-depth: 0`, `fetch-tags: true`; ключ 223 первый, runner читает `registry/ci-steps.tsv` и исполняет реальную цепочку. Это конфигурация с тегами, а не checkout `--no-tags`. Клон `git clone --no-hardlinks --no-tags` на OBJECT: прямая дверь `context.py` rc 2 `NOT_IMPLEMENTED: CONTEXT223: MISSING_SNAPSHOT_TAG frozen/contracts/223/1`; `context_freeze.py` rc 2, `invalid object name frozen/contracts/223/1^{commit}`. Затем `git fetch --tags origin`: тег 223/1 получен и честный `context_freeze.py` rc 0 7/5/2/0. Отсутствие тегов само по себе не доказывает поломку актуальной GitHub job с `fetch-tags: true`.

В независимом чистом `git clone --no-hardlinks --no-tags` целиком выполнен `TMPDIR=<вне клона> bash scripts/run_ci_lane.sh check:arch-ci-review-223-family-selftest`: сырой rc 2, замер 294 с; REPO/MODEL/CONTROL 51/0, ZHIVYH 0 SVJAZI 55, затем `NOT_IMPLEMENTED: ARCH223: COMMAND ... context_freeze.py ... invalid object name 'frozen/contracts/223/1^{commit}'`; `lane: отказ ключа ... (rc=2)`. Tagless вариант действительно красен, но конфигурация настоящего l5 теги явно получает.

В отдельном полном `git clone --no-hardlinks` на OBJECT внесена только строковая замена числового сравнения. `TMPDIR=<вне клона> bash scripts/run_ci_lane.sh check:arch-ci-review-223-family-selftest` на мутанте rc 0, замер 310 с: REPO/MODEL 51/0, `ZHIVYH 0 SVJAZI 55`, `CONTEXT KLETKI 7 STABY 5 EKVIVALENTY 2 ZHIVYH 0`, `SINTAKSIS 20 SHELLCHECK 2`. Это полный CI-ключ, включая shellcheck. Честный положительный контроль: в другом чистом клоне после `git fetch --tags origin` и восстановления временно удалённого 224/1 та же команда rc 0, 303 с; те же 51/0, 55, 7/5/2/0, SINTAKSIS 20 SHELLCHECK 2.

Дополнительный настоящий Git-мир с двумя annotated 002/11 и 003/11 в точную epoch 223/1: честный CLI rc 1, выбрал оба /11; с двумя lightweight 002/12 и 003/12 на сам commit 223/1 — rc 0, выбрал оба /12. Содержимое контрактов у пар разное; это не идентичные контроли rc. Операционные отказы проверены раздельно в helper: команда `false` возвращает status 1 → selftest rc 2 `NOT_IMPLEMENTED ... non-zero exit status 1`; несуществующее имя git → selftest rc 2 `No such file or directory`, а не успех.

Для точного воспроизведения мира версий в одноразовом полном клоне на OBJECT (учётные данные и даты относятся только к синтетическому Git):

```sh
python3 -c 'from pathlib import Path; p=next(Path("contracts").glob("002-*.md")); p.write_text(p.read_text()+"\nЗОНА implementer: scripts/done_contract.sh\n")'
git add contracts/002-approval-mode-steward.md
env GIT_AUTHOR_DATE='@946684800 +0000' GIT_COMMITTER_DATE='@946684800 +0000' git -c user.name=adversary -c user.email=adversary@dev-harness.local commit -m 'version test'
env GIT_COMMITTER_DATE='@946684800 +0000' git -c user.name=adversary -c user.email=adversary@dev-harness.local tag -a frozen/contracts/002/10 -m 'version test'
python3 -B fixtures/workshop_project/arch_ci_review_223/context.py
# затем заменить в context.py только int(v) > tags[n][0] на v > str(tags[n][0])
python3 -B fixtures/workshop_project/arch_ci_review_223/context.py
```

Мутация тестируется на обычном наборе refs без искусственного /10; мир с /10 отдельно выявляет наблюдаемое расхождение. Никакое утверждение о времени реальной публикации /10 не требуется: обе реализации получают один и тот же допустимый набор Git-объектов и обязаны одинаково применять заявленный отбор по метаданным.


## Вызов 4 — Adv223d, только лексический порядок Adv3

ПРОИСХОЖДЕНИЕ: узкое закрытие К-08/К-09, `context_freeze.py`, новая клетка `numeric-highest-frozen`. SourceCanon и модель 188 не объявлены. Работа на неизменяемом OBJECT; мутации и теги — только в отдельных `git clone --no-hardlinks` со своей `.git`, TMPDIR вне каждого клона. Предыдущий полный вердикт вызова 3 сохранён выше; его выводы не переобъявляются собственными замерами. Адресный допуск R-0345 и SANKCIJA 15:13Z переданы назначением; по нему после FAIL нового вызова adversary нет.

`git show --stat 0f452dcf7` относительно родителя 73f0328f3: только `SDACHA.md` и `context_freeze.py`. `git diff 867aaad71 0f452dcf7 --name-status`: эти два файла **и вердикт adversary** (83 строки истории суда); это отличается от двухфайлового stat, переданного в задании, но не является изменением предмета Architect223j. Контракт, production, CI и прочие файлы не изменены. `frozen/contracts/223/1` присутствует; refs своей копии при эксперименте не менялись.

### ОСТАТОК, прежде атак

ОСТАТОК: К-16 — укусил, не блок по принятому арбитражем остатку: в экспериментальном клоне сохранён объект `git rev-parse refs/tags/frozen/contracts/224/1`, затем `git tag -d frozen/contracts/224/1`, и объект восстановлен `git update-ref`. `python3 -B fixtures/workshop_project/arch_ci_review_223/context.py` до удаления rc 0 `ДЕКЛАРАЦИИ 75`, после rc 0 `ДЕКЛАРАЦИИ 74`; `python3 -B fixtures/workshop_project/arch_ci_review_223/context_freeze.py` после удаления rc 1 `CONTEXT before-freeze RED rc=0`. Потеря refs — принятый остаток, не текущий блок.

### БЛОКИРУЕТ — выбор версии из трёх цифр не различается исправленной батареей

ПРОИСХОЖДЕНИЕ: узкое закрытие. КЛАСС: К-08/К-09.
ОБЯЗАТЕЛЬСТВО: решение 0976a866c, Б-1 п. 2: после отбора даты выбрать высшую допустимую **числовую** версию каждого чужого контракта, с настоящим ref, commit и зонами; проверка должна различать неверный порядок версий, а не только частный /9 против /10. Исходная операция в `fixtures/workshop_project/arch_ci_review_223/context.py` — преобразование и хранение числовой версии `tags[n] = int(v), ref`.

СОСТОЯНИЕ: источник входа — поддерживаемые операции Git над настоящими annotated `frozen/contracts/002/10`, `/99`, `/100` с датой 946684800 (до 223/1); `/99` указывает на отдельный коммит с исходным контрактом 002, `/100` — на коммит с добавленной `ЗОНА implementer: scripts/done_contract.sh`. Зоны реально различаются, не только имена источников; `/100` даёт дополнительное пересечение, отсутствующее в frozen 223. Это реконструируемый исторический мир, не утверждение о публикации этих тегов origin. Источник ошибочного механизма — **единственная замена существующего преобразования** `tags[n] = int(v), ref` на `tags[n] = int(v[-2:]), ref`: усечение числовой версии до двух последних цифр при сохранении самого сравнения; не поддельный CLI, не отключение проверки и не новый внешне заданный фильтр. Для /9 и /10 преобразование совпадает с честным, а для /100 сохраняется 0 и последующий /99 ошибочно побеждает.

ОБХОД: на исходных реальных refs OBJECT без синтетических тегов `python3 -B fixtures/workshop_project/arch_ci_review_223/context_freeze.py` с указанной единственной заменой дал **rc 0**:
```
CONTEXT numeric-highest-frozen rc=1 expected=1 SOURCE=frozen/contracts/000/10
CONTEXT lexical-version-comparison -> numeric-highest-frozen rc=0 expected=0 RED
CONTEXT lexical-version-max -> numeric-highest-frozen rc=0 expected=0 RED
CONTEXT numeric-version-equivalent -> numeric-highest-frozen rc=1 expected=1
CONTEXT KLETKI 8 STABY 7 EKVIVALENTY 3 ZHIVYH 0
```
На отдельном достижимом мире /99 и /100, только после возврата этих реальных тегов, прямая `python3 -B fixtures/workshop_project/arch_ci_review_223/context.py`:
```
честный rc=1
ИСТОЧНИК frozen/contracts/002/100 7ff8e8f242a5e9a377f36ea200bea9885bfb389a contracts/002-approval-mode-steward.md
ДЕКЛАРАЦИИ 76
RuntimeError: CONTRACT_OVERLAPS_INCOMPLETE
мутант rc=0
ИСТОЧНИК frozen/contracts/002/99 d79b1d213dc70e15f55ea34386a5c2ca0abbb76f contracts/002-approval-mode-steward.md
ДЕКЛАРАЦИИ 75
```
Точная постановка мира в клоне: сохранить исходные байты `contracts/002-approval-mode-steward.md`; создать три последовательных обычных коммита под identity adversary с `GIT_AUTHOR_DATE='@946684800 +0000' GIT_COMMITTER_DATE='@946684800 +0000'`, причём для /10 и /100 добавить указанную ЗОНА-строку, для /99 использовать исходный текст; после каждого создать `git -c user.name=adversary -c user.email=adversary@dev-harness.local tag -a frozen/contracts/002/<версия> -m synthetic` с той же `GIT_COMMITTER_DATE`. Для батареи эти три тега временно удалить, предварительно сохранив их object ID, и восстановить `git update-ref` перед предметным вызовом. Каждый эксперимент применяет одну подмену и возвращает исходный `context.py`.

НАБЛЮДЕНИЕ: 9/10 ловит простой строковый порядок, но не исчерпывает порядок допустимых версий. Зелёная батарея подтверждена на реально заменённой существующей операции; наблюдаемый ошибочный отказ/допуск предъявлен той же реализации на допустимом реальном Git-входе. Закрывающее свойство — различение многозначных версий с разными настоящими зонами и независимым ожидаемым ref, без требования доказать произвольные программы. Вопрос после FAIL (нового вызова нет): как обеспечить числовой максимум для поддерживаемых многозначных версий и предъявить достаточное адресное доказательство, сохранив согласованную арбитражем границу?

### Воспроизведение прежнего обхода и соседние проверки

Во всех строках батарея — `python3 -B fixtures/workshop_project/arch_ci_review_223/context_freeze.py`, каждая подмена отдельно; CLI — `python3 -B fixtures/workshop_project/arch_ci_review_223/context.py`. Сырые rc принадлежат именно соответствующей команде, не внутренней диагностике.

| Атака / контроль | Результат |
| --- | --- |
| 867aaad71, `int(v) > tags[n][0]` → `v > str(tags[n][0])` | батарея rc 0, 7/5/2/0: прежний обход воспроизведён |
| тот же мутант на 0f452dcf7 | батарея rc 1 `CONTEXT numeric-highest-frozen RED rc=0`: предметный отказ клетки, не rc 2 |
| реальный мир 002/7 и annotated 002/10 с другой зоной | честный CLI rc 1, источник 002/10, 76 и CONTRACT_OVERLAPS_INCOMPLETE; лексический CLI rc 0, источник 002/7, 75 |
| `v.zfill(2) > str(tags[n][0]).zfill(2)` вместо числового сравнения | батарея rc 2 `NOT_IMPLEMENTED: CONTEXT223: CONTEXT_VERSION_MUTATION_ANCHOR`, не предметная поимка; на реальном мире 002/99 и 002/100 CLI rc 0, источник 002/99, 75 против честного rc 1, источник 002/100, 76. Сам по себе rc 2 не объявляется зелёным обходом |
| `int(v[-2:])` вместо сохранения `int(v)` | батарея rc 0 и ложный CLI rc 0 на мире /99, /100; блок выше |

Позитивный контроль OBJECT на неизменённом полном наборе refs: прямая CLI rc 0 `ДЕКЛАРАЦИИ 75`; CLI `--live` rc 1 `ДЕКЛАРАЦИИ 76`, `CONTRACT_OVERLAPS_INCOMPLETE`. Честная батарея rc 0, `CONTEXT KLETKI 8 STABY 7 EKVIVALENTY 3 ZHIVYH 0`. Она действительно исполнила три мира по 75, missing-snapshot rc 2, own-highest-frozen, highest-own-version-anchor (ошибочный результат rc 1), equal-date-annotated rc 1 и later-date-annotated rc 0, числовой эквивалент rc 1, оба именованных лексических стаба rc 0. При later-date сама батарея предъявляет --live с ожидаемым rc 1 и --write с ожидаемым rc 0 и проверяет записанное пересечение; их успешное прохождение следует из полного rc 0, отдельный stdout для --write программа не печатает.

Независимые внешние подмены helper в отдельном клоне, по одной, та же батарея:
```
>=: rc=1; CONTEXT equal-date-annotated rc=0 expected=1; CONTEXT equal-date-annotated RED rc=0
высшая собственная версия вместо якоря 223/1: rc=1; CONTEXT own-highest-frozen RED rc=1
```
Оба — предметные расхождения названных клеток, не отказы среды.

Прямой `context.py --write` в отдельном клоне: rc 0, `ДЕКЛАРАЦИИ 76`; строка пересечения 231 до записи отсутствовала, после присутствовала; исходные байты контракта восстановлены. Это отдельный живой контроль, не запись в основной checkout.

Честный CI-ключ в отдельном нетронутом клоне с TMPDIR вне клона:
```
bash scripts/run_ci_lane.sh check:arch-ci-review-223-family-selftest
rc=0
REPO KLETKI 51 KRASNYH 0
MODEL KLETKI 51 KRASNYH 0
ZHIVYH 0 SVJAZI 55
CONTEXT KLETKI 8 STABY 7 EKVIVALENTY 3 ZHIVYH 0
KLETKI 51 STABY 15 EKVIVALENTY 4 SVJAZI 55
SINTAKSIS 20 SHELLCHECK 2
замер: check:arch-ci-review-223-family-selftest 317
```
Предкоммитная дверь `bash scripts/pre_judge.sh verdict --repo <своя-копия> --file <абсолютный-вердикт>`: rc 0, `VERDICT_BRANCH=wip/223/adversary`. После коммита повторяется по заданию; результат передаётся оркестратору отдельно.
