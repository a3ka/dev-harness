# Сдача 168 — v+1 (iv), календарное извещение без ack

База: 1c04489bc6b12b16a295eb31257949efe43e18d1, ветка wip/168/v8/architect.
Основание: прямое слово R-0381 через консультанта m3263. Текст варианта —
V2-PREDLOZHENIE-iv.md; НЕ ЗАЩИЩАЕТ перенесён дословно. Будущая T+1 исключается:
предложение §2 прямо ограничивает окно сверху датой T («после T не выводятся»).
Это не отказ по порче журнала и не ограничение gate записи.

Production остаётся 0db1952df: эта пачка меняет только контракт и семью 168.
Модель — Python-переходы, не эталон production и не публичное зелёное решение.
Режим --repo вызывает настоящие make_task/land_agent/land_project/done_contract.
Для brief копируются неизменённые scripts станции и отдельные входные реестры;
общий журнал main и текущие часы не являются календарными входами.

Команды выполняются последовательно из абсолютного корня копии. Окружение:
`env -u GIT_AUTHOR_NAME -u GIT_AUTHOR_EMAIL -u GIT_COMMITTER_NAME -u GIT_COMMITTER_EMAIL`,
TMPDIR=<корень копии>/.git/tmp168 (каталог создан внутри копии),
PYTHONDONTWRITEBYTECODE=1,
VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck.
Check_sdacha наследует окружение и выставляет SDACHA_OKRUG=1 против рекурсии.
Дверь запускает прямой argv, без shell expansion: `"$PWD"` оставался
литеральным аргументом (включая кавычки), не корнем копии. Поэтому 095
вызывался с несуществующим субъектом и возвращал rc 1, не таймаут.
Без аргумента 095 сам определяет абсолютный корень от своего пути;
состав батареи и проверяемый production не меняются.
Таблица — ожидаемые rc до/после архитектурной пачки, не после реализации:
production обязан остаться красным. Итог живого исполнения дверей — stdout
check_sdacha --run и доклад на коммите сдачи.

## Двери

- Красное production до cutover · bash fixtures/workshop_project/izveshchenie_168/red_izveshchenie_168.sh --repo . · 1 · 1
- Модель · bash fixtures/workshop_project/izveshchenie_168/red_izveshchenie_168.sh --model · 0 · 0
- Стабы · bash fixtures/workshop_project/izveshchenie_168/red_izveshchenie_168.sh --stabs · 0 · 0
- Независимый счёт · fixtures/workshop_project/izveshchenie_168/census.py · 0 · 0
- Сосед 095 · bash fixtures/_krasnye_095.sh · 0 · 0
- Сосед 161 · bash fixtures/workshop_project/proektnaja_raskladka_161/red_proektnaja_raskladka_161.sh --repo . · 0 · 0
- Сосед 166 · bash fixtures/workshop_project/model_choice_166/red_model_choice_166.sh --repo . · 0 · 0
- Спецификация · bash scripts/check_spec_ready.sh . contracts/168-izveshchenie-proektov-o-mekhanizmakh.md · 0 · 0
- Проводка-грамматика · bash scripts/check_provodka.sh --grammar . contracts/168-izveshchenie-proektov-o-mekhanizmakh.md · 0 · 0
- Потребители · bash scripts/check_consumers.sh . contracts/168-izveshchenie-proektov-o-mekhanizmakh.md · 0 · 0
- Precision · bash scripts/check_precision_gate.sh . contracts/168-izveshchenie-proektov-o-mekhanizmakh.md · 0 · 0
- Pre-critic · bash scripts/pre_critic.sh --repo . contracts/168-izveshchenie-proektov-o-mekhanizmakh.md · 0 · 0

## Карта классов

- К-01 · чисто · вход: последовательный check_sdacha --run и отдельный SDACHA_OKRUG=1 pre_critic; полной CI-проводки до done эта пачка не объявляет · - · -
- К-02 · чисто · вход: R-0381, полный V2-PREDLOZHENIE-iv.md; окно [T−29,T], отсутствие ack, журнал/индекс и gate записи сохранены · - · -
- К-03 · чисто · вход: дельта к frozen/contracts/168/1 ниже; регресс 095/161/166 не меняется · - · -
- К-04 · чисто · вход: контракт 168 и fixtures/workshop_project/izveshchenie_168/; production/scripts/registry не меняются · - · -
- К-05 · чисто · вход: --repo красный до реализации, --model зелёная отдельно; initial index, CI и done не объявлены выполненными · - · -
- К-06 · чисто · вход: --repo сравнивает NOT_IMPLEMENTED на unused с требуемым rc 0; ошибку среды не засчитывает за различимость · - · -
- К-07 · чисто · вход: реальные Bash/Git/публичные двери в автономных мирах; дата — единственный заменённый внешний инструмент brief, GNU date сохраняет календарный расчёт/форматирование · - · -
- К-08 · чисто · вход: --stabs; имена/различающие ветви задаются только кодом generators; удалены (iii) ack-предикаты и ставшие честными all_old/ack_zero_default/registered_ack_default · - · -
- К-09 · чисто · вход: раздельные календарные границы и legacy-входы, registered usage, состояния индекса каждого station writer и Б-1 на обеих формах ветки · - · -
- К-10 · чисто · вход: полные NOTICE между точными заголовками; rc, именованная причина и пустой stdout при отказе; project snapshots/refs до и после вызова · - · -
- К-11 · чисто · вход: tuple ожиданий/ledger до субъекта; конформность календарных входов не зависит от live UTC и station main · - · -
- К-12 · чисто · вход: TSV разбирает production; календарь считает datetime модели и GNU date публичного окружения, оракул — отдельный литеральный пример через границу года · - · -
- К-13 · н/п · вход: секретов нет; только синтетические проектные профили и Git-миры · - · -
- К-14 · чисто · вход: зелёные пары header-only, unused land, unregistered без usage, local fallback; registered игнорирует локальный usage, legacy-файл не меняет полный вывод того же проекта · - · -
- К-15 · чисто · вход: AST census без импорта против отдельных подсчётов stdout --model/--stabs; значения ниже · - · -
- К-16 · чисто · вход: обычный класс; четыре пункта НЕ ЗАЩИЩАЕТ дословны, потери явно приняты R-0381 · - · -
- К-17 · н/п · вход: станционный предмет, новых операций продуктовой модели 188 нет · - · -

## Дельта

- К-08 · клетка · bash fixtures/workshop_project/izveshchenie_168/red_izveshchenie_168.sh --stabs · 0 · 0
- К-14 · клетка · bash fixtures/workshop_project/izveshchenie_168/red_izveshchenie_168.sh --model · 0 · 0

Rev168 Б-1/Б-2 остаются входными дефектами production; новый critic не вызывался.
Последний исторический critic 168 v1 — accept, не новая карта фазы v+1.

## Дельта к frozen/contracts/168/1

Команда: `git diff frozen/contracts/168/1 -- contracts/168-izveshchenie-proektov-o-mekhanizmakh.md`.
§1: зарегистрированный used только из станционного индекса; local usage не
читается/не сверяется. Header-only — явный ноль, absent/zero-byte/malformed —
rc 2 NOT_IMPLEMENTED. Незарегистрированный проект без usage — пустой used;
с валидным usage — собственный набор, с повреждённым — NOTICE_USAGE_INVALID.
Ack не читается/не создаётся/не обновляется. Начальный индекс заполняет станция
после отдельной сверки; продуктовых файлов подтверждения/новых зон не требуется.
§2: вместо id>ack — пересечение с used и даты [T−29,T], порядок журнала;
T−30 и T+1 исключаются, повторный brief в ту же дату не меняет набор.
§3: индексный used, прежний Git-диапазон и проверки записи всех писателей
сохранены; unused не требует определения номера контракта, окно не ограничивает
land/done. НЕ ЗАЩИЩАЕТ называет потерю старых непрочитанных записей, отсутствие
подтверждения и повторы/неверные часы. Удалён прежний текст раздачи ack в продукты.
Consumers: настоящая проба check_spec_ready собственного контракта + census
пар scripts/consumers.d, а не новый проверяющий двойник и не ослабление двери.

## Календарный вход и граница доказательства

Seed 161/166/167 остаётся историческим. Для index/regression brief T=2026-11-30.
Календарные клетки отдельно фиксируют T=2027-01-10: T−29=2026-12-12,
T−30=2026-12-11, T+1=2027-01-11. Литеральный оракул не вычисляется через model.
В combined-входе порядок дат не хронологический, есть посторонний механизм.
Clock wrapper задаёт один момент UTC, local TZ=Pacific/Honolulu; настоящий
GNU date форматирует/считает, каждый мир проверяет date -u +%F до субъекта.
Производство получает обычный PATH, не новый production test-hook.
Legacy arbitrary/cursor сравниваются с отсутствием файла в ТОМ ЖЕ проекте,
по полным rc/stdout/stderr; каждый успешный brief повторяется. Снимки проекта
проверяются до внесения harness-изменений и после каждого вызова.
В календарных мирах отслеживаемый .gitignore исключает legacy ack до git add:
файл не становится tracked, его удаление не меняет HEALTH. Полный вывод
по-прежнему сравнивается с/без ack при неизменных остальных входах.

Новые календарные входы на production красны из-за обязательного старого ack
либо пустого вывода с legacy-курсором. Уже существующий отказ invalid usage
остаётся зелёным честным контролем, не выдаётся за новую красную дату.
Модель и модельные мутации не доказывают происхождение вычисления production;
публичная зелёная календарная приёмка остаётся задачей implementer.

## Независимый счёт

Команда `python3 fixtures/workshop_project/izveshchenie_168/census.py` разбирает
AST без импорта модели/генераторов (rc 0):

```
AST_CENSUS BASE_CELLS=9 B1_CELLS=10 INDEX_CELLS=13 CALENDAR_CELLS=11 MODEL_CELLS=43 STAB_BINDINGS=41 UNIQUE_STABS=30
```

Вторая мера — stdout отдельных живых --model/--stabs, не повтор AST:
`--model | wc -l` с pipefail → 43 (rc 0); для --stabs Python-подсчёт строк
`STAB … caught:` и множества второго слова → OBSERVED_BINDINGS=41,
UNIQUE_STABS=30; сам прогон печатает SVJAZI 41, ZHIVYH 0, rc 0.
Это модельные сценарии, не число всех asserts публичного --repo.

## Не проверено и рефлексия

Не выполнены: реализация (iv), новый critic/freeze 168/2, live-продукты,
первоначальная станционная сверка/заполнение индекса, CI и done; батарея 103
намеренно не запускается. Check_charter проверяется отдельно на своём HEAD.
Процесс: термин «отказ по ack» не соответствует production land_project,
который проверяет запись изменения. Переименование не должно удалить gate.
Общий журнал А-NN разрешён только коммитом main и вне зоны этой ветки;
новая запись здесь не создаётся. Ошибка собственной меры census (Expr/Yield)
исправлена до сдачи; первый отказ не объявлен зелёным результатом.
