# 231 — согласование листа после done 247

Кандидат: 64bcc45b349f4fa2f50dad651f154c0ca4fb0386, база 7498c3e5ae44008e331c659dc99f6818ef83dc53. Изменены только сдаточные тексты; контракт, production, клетки, стабы, их связи и карта К-01…К-17 не менялись.

## Среда и команды

Рабочая копия: `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/t6b4bf36c0/m`; ветка `wip/231/architect-k`.

Каждая дверь запускалась отдельно, последовательно, через `/usr/bin/time -f 'MEASURE elapsed=%e rc=%x' env TMPDIR=/tmp/dev-harness-verify/arch231k/t PYTHONDONTWRITEBYTECODE=1 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck SDACHA_TIMEOUT_SEK=1200 SDACHA_BUDZHET_SEK=2400 timeout 1300 <команда>`.

В таблице B = `bash fixtures/workshop_project/done_round_compat_231/red_done_round_compat_231.sh`. «До» — заявленный в исходном листе rc, не исторический повторный прогон; «факт» — измеренный rc текущего кандидата; «после» — заявленный/фактический столбцы исправленного листа.

| Дверь | Команда | До | Факт | После | Секунды |
| --- | --- | --- | --- | --- | --- |
| ProductionBefore → Production | B --repo . | 1/1 | 0 | 0/0 | 440.83 |
| ExceptionBefore → Exception247 | B --repo . --exception247-only | 1/1 | 0 | 0/0 | 36.29 |
| Model | B --model | 0/0 | 0 | 0/0 | 380.83 |
| Stabs | B --stabs | 0/0 | 0 | 0/0 | 758.69 |
| Catalog | B --catalog | 0/0 | 0 | 0/0 | 0.15 |
| Sintaksis | B --sintaksis | 0/0 | 0 | 0/0 | 5.74 |
| Regression224 | B --regression224 | 0/0 | 0 | 0/0 | 369.28 |
| Schema | bash scripts/validate_std.sh json config/done_forms.schema.json config/done_forms.json | 0/0 | 0 | 0/0 | 0.14 |
| Consumer | bash scripts/check_spec_ready.sh . contracts/231-sovmestimost-doski-224.md | 0/0 | 0 | 0/0 | 2.20 |
| Дельта К-08 | B --stabs --exception247-only | 0/0 | 0 | 0/0 | 68.47 |
| Дельта К-09 | B --model --exception247-only | 0/0 | 0 | 0/0 | 42.24 |

Предметный вывод Production и Model: `KLETKI 130 KRASNYH 0`. В обоих production-прогонах `EXCEPTION247 hit-review GREEN RAW_RC 0` и `EXCEPTION247 explicit-marker-review GREEN RAW_RC 0`; numbered-marker-review, numbered-phase-marker-review и legacy-phase-mismatch-review остаются GREEN с RAW_RC 1. Stabs: `STABY 33 SVJAZI 86 ZHIVYH 0`, `EXCEPTION247_ZHIVYH 0`; все четыре STAB_BIND предъявления RED. Catalog: `KLETKI 130 STABY 33 SVJAZI 86`, отдельный EXCEPTION247 census — 17 клеток, 3 стаба, 4 связи. Sintaksis: `SINTAKSIS 35 SHELLCHECK 2`. Regression224: `KLETKI 100 KRASNYH 0`, `REGRESSION224_RAW_RC 0`. Других красных дверей листа не обнаружено.

## Проверки исправленного листа

Та же среда, последовательно после исправления SDACHA.md:

| Команда | rc | Секунды | Наблюдение |
| --- | --- | --- | --- |
| bash scripts/check_sdacha.sh . contracts/231-sovmestimost-doski-224.md | 1 | 0.00 | `использование: check_sdacha.sh <корень> <контракт> --run` |
| bash scripts/check_spec_ready.sh . contracts/231-sovmestimost-doski-224.md | 0 | 2.18 | `OK` |
| bash scripts/check_sdacha.sh . contracts/231-sovmestimost-doski-224.md --run | 0 | 2185.84 | `СДАЧА: лист зелёный (двери=9 карта=17/17 дельта=2)` |

Полный прогон обёрнут `timeout 2500`; внутренние швы — 1200 секунд на команду, 2400 секунд на лист. Таймаутов не было. Его rc удостоверяет форму листа и выполнение дверей/дельты; предметный вывод выше взят из отдельных прогонов, а не приписан подавляющему его сдатчику.

Запрошенный отдельный режим формы без `--run` на этой базе не реализован: scripts/check_sdacha.sh:48–51 требует ровно три аргумента и `--run`. Это несовпадение задания с существующим CLI, не дефект клеток 231 и не причина править production вне зоны. Оркестратору сообщено; rc 0 этой команде не приписывается.

## Историческая граница

`git log -12 --format='%H %s' -- <абсолютный путь scripts/done_contract.sh>` на заданной базе показывает реализацию 247: `2a83a2a4e4f083d78a1bae4b14397d28993ccfee`. `git show -s --format='%H %P %s' 2a83a2a4e4f083d78a1bae4b14397d28993ccfee` устанавливает её непосредственного родителя: `105f3fa40088166b1ab4250da87d9e6736bc0a37`.

До этой реализации лист описывал красные hit-review и explicit-marker-review. Исторический прогон в этой сдаче **не воспроизводился**: отдельный historical checkout не создавался; повторно измеренный исторический rc 1 не заявляется. Текущая зелень обеих дверей подтверждена отдельно и полным check_sdacha --run.

## Наблюдение процесса

Выявлено несоответствие требуемого формы-only вызова фактическому CLI check_sdacha; оно сообщено оркестратору и зафиксировано выше. Общий журнал А-NN в wip не изменялся: его ведение в main и изменение интерфейса production вне выданной зоны. Новых дефектов конструкции батареи в этом адресном исправлении не выявлено.

## Подготовленная ветка формы pin (вариант А, 2026-12-29)

Это подготовка варианта, не предъявление, не заморозка и не разрешение слияния.
Реальные записи исключений Complior-back не добавлены. Production, схема,
reserved, frozen-контракты и реестр не изменены.

В конец verdicts добавлена форма `-impl-pin([1-9][0-9]*)\.md$`:
legacy, version_group=1, number_group=0, default_version=1. Она не пересекается
с предшествующими правилами. Имя pin36 задаёт ключ 36000000000 и declared=36;
числовой вызов=1 разрешается только адресной записью numeric-conflict 255.

`pin_cases.py` расширяет существующую батарею, не создавая вторую дверь.
Конструктор берёт профильный Git-мир 201/224, а установщик опубликованного
синтетического реестра, наблюдатель CLI/труб/HEAD/аннотированного тега и
канонические записи переиспользует из 247/255. Старый reference 231 предшествует
255, поэтому новые зарегистрированные миры в model/stabs используют проверяемый
по source.json эталон 255; прежние клетки и эталон 231 не меняются.

`pin_source.json` содержит первые строки, OBJECT и полные СУД-строки десяти
реальных носителей, прочитанных только `git show origin/main:<путь>` из
Complior-back. Мир заменяет каждый различный исходный OBJECT своим настоящим
коммитом; одинаковые исходные OBJECT остаются одинаковыми. Носители создаются
независимыми дочерними коммитами общей базы, затем сливаются. Все ожидания
диагноза, HEAD и тега снимаются до CLI.

Положительная пара проверяет исходную полярность мира 302 и выбор pin36 при
FAIL прежних impl-6/impl-2. Отказная пара оставляет impl-6/impl-2 accept, меняя
только pin36 на FAIL. Адресность проверяется отдельно по каждой роли и каждому
из blob/carrier/role/call, а также без записи. Соседние неконформные имена
сохраняют прежний MISSING среди нескольких носителей; reserved не расширен.
Мутации и их адресные связи живут исключительно в MUTATIONS кода.

Команды: прежний B --repo/--model/--stabs теперь также запускает новые клетки;
B --catalog включает их census; B --sintaksis компилирует новый модуль.
Дополнительный `--pin-only` ограничивает эти три режима новым срезом.

До правки конфига B --repo <копия> --pin-only вернул rc 1:
`PIN_KLETKI 27 KRASNYH 20`; оба accept-входа получили RAW_RC 1 и
`VERDICT_ROUND_MISSING: review: .harness/verdicts/review/contracts-302-impl-pin36.md`.
Первая попытка была rc 2 `NOT_IMPLEMENTED: UNKNOWN_LINK` из-за отсутствовавшего
переключения каталога при проверке хешей 255; этот дефект загрузки исправлен,
и rc 2 не засчитан краснотой предмета.

Требование красноты каждого нового соседнего имени на BASE несовместимо с
сохранением его прежнего поведения: review-соседи уже до правки дают тот же
точный MISSING. Это измерено, а не объявлено новой краснотой. Adversary-соседи
на BASE красны по диагнозу, поскольку раньше отказывает неизвестный review
pin36. После правила все соседи зелёные со своим точным отказом.

Первый зелёный repo-прогон: `PIN_KLETKI 27 KRASNYH 0`, rc 0.
Затем добавлена положительная пара selected (прежний последний FAIL, pin36
accept). Честный контроль расширенной матрицы дал RAW_RC 0 на обоих selected;
мутант ng1 — RAW_RC 1 на selected и ложный RAW_RC 0 на обоих pin36 FAIL.
Полный сырой вывод окончательных прогонов сохраняется в `pin-evidence-*.json`;
список зависимых семей — `pin-regression-inventory.json`. Прогоны идут по одному
с nice=10 и TMPDIR внутри копии. Их коды являются результатами команд, не
разрешением предъявления.

Окончательный семейный прогон: `RESULTS 28 NONZERO 0`, rc 0.
Для каждой семьи 231/255/247/224/232 исполнены --repo, --model, --stabs,
--catalog, --sintaksis; дополнительно 231 --regression224, context.py и
validate_std json. Все команды rc 0, полный вывод в `pin-evidence-core.json`.
Срез pin: 29 клеток, KRASNYH 0 в repo/model; PIN_STABY 7 ZHIVYH 0;
прежний срез 231: KLETKI 130 KRASNYH 0. Context: ДЕКЛАРАЦИИ 95, rc 0.
Общий журнал А-NN не изменён: он допускает записи только в main, а эта пачка
ограничена конфигом и семьёй 231. Процессное наблюдение для оркестратора:
требование «все новые соседние клетки красны на BASE» конфликтует с
одновременным требованием сохранить их прежний отказ; сырой контроль выше.

### Широкий регресс и граница сдачи

По всем отслеживаемым fixtures, содержащим `done_forms.json`, построен перечень
семей с red_*.sh: `DEPENDENT_FAMILIES 27`. Он включает и упоминания в
исторических source/context-файлах, а не только исполняемых загрузчиках.
Для семей вне основного прогона последовательно исполнены red-команды на
текущем кандидате. Полный вывод: `pin-evidence-dependents.json`.

Первый обход: `RESULTS 29 NONZERO 5`, rc 1. Два отказа оказались ошибками
CLI самого драйвера (не дефектами предмета): token требует --root, а preflight
принимает позиционный путь скрипта. После исправления вызовов:
`RESULTS 3 NONZERO 0`, rc 0 (`pin-evidence-freeze-cli.json`), включая прямой
прогон fail_closed_992.py, который упоминает конфиг.

Оставшиеся три незелёные семьи не правились:

| Команда red-семьи с --repo <копия> | rc | Сырой итог / причина |
| --- | --- | --- |
| fast_object_transfer_274 | 1 | `CELLS 76 FAILURES 22`; наблюдаемые отказы `done: FAST_TRACK_REVIEW tail` / `FAST_TRACK_REVIEW tail` вместо разрешённого переноса |
| fast_track_258 | 1 | `CELLS 246 FAILURES 3`; `CELL norms RED NORMS_MISSING SUBJECT_RC 1`, `CELL route-five-steps RED NORM_MISSING SUBJECT_RC 1`, `CELL reviewer-real-test RED NORM_MISSING SUBJECT_RC 1` |
| pin_pr_271 | 1 | `CELLS 50 FAILURES 50`; `RED numeric-big-integer ["MISSING_PRODUCTION"] {"subject": "scripts/prepare_pin_pr_271.sh"}` и та же причина остальных клеток |

Все остальные команды широкого обхода rc 0; подробные argv/rc/stdout/stderr
сохранены без подмены причин. Эти три семьи не прогонялись на отдельной BASE:
унаследованность или причинная связь с pin-правкой здесь не объявляется.
Полный регресс **не зелёный**. Оркестратору сообщены сырые отказы.
Предъявление, слияние, реальная запись реестра и изменение чужих фикстур
не производились.
