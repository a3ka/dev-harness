# Сдача 177 — проектный источник check_zones

Кандидат: ветка wip/177/v1/architect, база 51c1c391861e40c05653ea29f2043ef62fdffe0b.
Production не менялся; честное после — reference, не уже установленное ядро 12.
TMPDIR задания /tmp/dev-harness-verify; собственные миры батареи — tmp/zony177 внутри копии.
Pinned shellcheck: /home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck.

## Двери

- Модель · bash fixtures/workshop_project/zony_proektnyj_reestr_177/red_zony_proektnyj_reestr_177.sh --model · 0 · 0
- Стабы · bash fixtures/workshop_project/zony_proektnyj_reestr_177/red_zony_proektnyj_reestr_177.sh --stabs · 0 · 0
- Каталог · bash fixtures/workshop_project/zony_proektnyj_reestr_177/red_zony_proektnyj_reestr_177.sh --catalog · 0 · 0
- Синтаксис · bash fixtures/workshop_project/zony_proektnyj_reestr_177/red_zony_proektnyj_reestr_177.sh --sintaksis · 0 · 0
- Красное-до · bash fixtures/workshop_project/zony_proektnyj_reestr_177/red_zony_proektnyj_reestr_177.sh --repo . · 1 · 1
- Спецификация · bash scripts/check_spec_ready.sh . contracts/177-zones-proektnyj-reestr.md · 0 · 0
- Проводка-грамматика · bash scripts/check_provodka.sh --grammar . contracts/177-zones-proektnyj-reestr.md · 0 · 0
- Потребители · bash scripts/check_consumers.sh . contracts/177-zones-proektnyj-reestr.md · 0 · 0
- Precision · bash scripts/check_precision_gate.sh . contracts/177-zones-proektnyj-reestr.md · 0 · 0
- Census · fixtures/workshop_project/zony_proektnyj_reestr_177/reference.py --context-missing · 0 · 0
- Pre-critic · bash scripts/pre_critic.sh --repo . contracts/177-zones-proektnyj-reestr.md · 0 · 0

## Карта классов

- К-01 · чисто · вход: двери выше, отдельные check_sdacha --run и pre_critic; CI подключает orchestrator после реализации · - · -
- К-02 · чисто · вход: R-0330/m3131, план Сѡ1, §Существующее/предмет/живая приёмка контракта; sourceCanon станции не объявлен · - · -
- К-03 · чисто · вход: canonical zones_load плюс живые высшие frozen-блобы в reference.py --context; 228/2 существует вопреки исходной ссылке только на 228/1, оба текста не правятся · - · -
- К-04 · чисто · вход: ЗОНА architect охватывает только новый контракт и семью; production/CI чужими исполнителями · - · -
- К-05 · чисто · вход: каждый критерий имеет rc-команду; живой этап до ядра 12 не выдан за выполненный · - · -
- К-06 · чисто · вход: run переводит timeout/exec 126,127/сигнал/синтаксис в NOT_IMPLEMENTED rc 2; Git setup не засчитывается как красная клетка · - · -
- К-07 · чисто · вход: --model и --stabs запускают настоящий check_zones, API Bash и настоящий Git; профиль соответствует существующему profile_resolver · - · -
- К-08 · чисто · вход: MUTATIONS build.py адресует project-only/station-only, привязку/регистр, полный разбор, дубликат источников, ложное разрешение, путь/актор, CLI opt-in · - · -
- К-09 · чисто · вход: listed/unlisted, два источника/конфликты, absent/empty/invalid, чужая/отсутствующая историческая область, две двери зон; грамматика TSV остаётся предметом 228 · - · -
- К-10 · чисто · вход: CLI судит rc и точные самостоятельные FAIL-пары; зелёный rc с FAIL запрещён; API stdout пуст; HEAD/реестры проверяются против памяти до вызова · - · -
- К-11 · чисто · вход: ожидаемые rc/пары/байты сняты в память до субъекта; historical.json имеет immutable Git hash и отдельный SHA256 в source.json · - · -
- К-12 · чисто · вход: TSV-парсер 228 не дублируется; JSON читает jq; Git-объекты строит Git; bash -n/shellcheck/Python AST — штатные инструменты; зоны через zones_load · - · -
- К-13 · н/п · секреты не вводятся и не передаются; в миры попадают только fixture-профили/данные · - · -
- К-14 · чисто · вход: зелёные пары api-listed/api-local/api-mint/api-duplicate/api-local-conflict/api-station-conflict/station-cli и точное нестандартное JSON-имя api-repo-newline-exact против соответствующих запрещённых соседей · - · -
- К-15 · чисто · вход: --catalog проверяет source.json по живому списку cells/MUTATIONS и размерам historical.json; capture-history печатает 7 SHA/58 строк/15 объектов; census --context перечисляет 206 frozen и 68 межавторских пересечений · - · -
- К-16 · чисто · вход: рисковый класс — права авторов; доверенные Git/установка/uid и неаутентифицированность repoId прямо ограничены, ловцы названы · - · -
- К-17 · н/п · станционный предмет без продуктовой модели 188, без новых операций продукта · - · -

## Дельта

Первое предъявление нового предмета, предыдущего FAIL critic нет.

## Наблюдаемое красное и честное после

До реализации, W --repo .:

```
KLETKI=31 KRASNYE=11
rc=1
```

Именованные красные: cli-listed, cli-unlisted, cli-readiness-denied,
cli-readiness-allowed, cli-invalid, api-listed, api-invalid, api-mint,
historical-seven, api-local-conflict, api-repo-newline-exact. Остальные клетки зелены.
CLI до исправления не применяет семь станционных строк; api-invalid получает
«нет разрешения» вместо ошибки второго источника. readiness-негатив до исправления
красен множеством лишних FAIL, а не своим закономерным отказом; честная модель
оставляет ровно одну требуемую пару. repoId сравнивается каноническими JSON-строками,
чтобы command substitution не обрезал значимый LF внутри значения; честное такое
имя остаётся допустимым, чужое соседнее не амнистируется.

Честный контроль внутри W --stabs:

```
KLETKI=31 KRASNYE=0
STABS=12 ZHIVYH=0
rc=0
```

Все связи предъявлены отдельно после честного контроля. --catalog:

```
KLETKI=31 STABS=12 BINDINGS=12
rc=0
```

Не проверены и не объявляются выполненными: production после implementer,
регресс соседних батарей после cutover, живой Complior-agent/ядро 11↔кандидат,
отдельная owner-строка readiness, подключение CI и done/тег ядра 12.

## Процессное наблюдение

Ручной перенос census пропустил соседние номера 099/100 для ci.yml: precision
назвал их последовательно. Закрыто до суда сверкой всего множества через
reference.py --context-missing и адресными строками. Для общего журнала А-NN
требуется запись orchestrator в main; в этой wip-ветке журнал не меняется.

## Итог последовательных дверей

Финальный check_sdacha --run после изменения исторического контроля, rc 0:

```
СДАЧА: лист зелёный (двери=11 карта=17/17 дельта=0)
```

Отдельный SDACHA_OKRUG=1 pre_critic --repo . перед финальной сдачей, rc 0:

```
КРИТИК: дверь зелёная
```

Полные stdout/stderr настоящих CLI остаются в сообщениях RESULT_RC/RESULT_DIAG
при красном. Сводка не подменяет живую приёмку агента, которая ещё не выполнена.
