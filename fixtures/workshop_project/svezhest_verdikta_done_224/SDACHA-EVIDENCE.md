# Исправление листа сдачи 224 после реализации 247

Кандидат прогонов: 90db940e966b019bd40aa1174e852c84d0b8581e; его база — 7498c3e5ae44008e331c659dc99f6818ef83dc53. Контракт, production, клетки, стабы, их счёт и карта К-01…К-17 не изменялись. Исправлены только устаревшие ProductionBefore/ExceptionBefore, описание текущей среды и сдаточные пояснения.

## Команды и среда

W = `bash fixtures/workshop_project/svezhest_verdikta_done_224/red_svezhest_verdikta_done_224.sh`.

Все команды запускались последовательно из корня копии. Для каждой отдельной двери использованы `/usr/bin/time -f '<дверь> rc=%x seconds=%e' timeout 1300 env` и переменные:

```text
TMPDIR=/tmp/dev-harness-verify/arch224k/t
PYTHONDONTWRITEBYTECODE=1
VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck
SDACHA_TIMEOUT_SEK=1200
SDACHA_BUDZHET_SEK=2400
```

## Отдельные прогоны

Столбцы rc до/после — декларации листа, а не новые прогоны старого production. Фактический rc измерен на указанном кандидате.

| Дверь | Команда | Заявлено до | Факт | Заявлено после | Секунды |
| --- | --- | --- | --- | --- | --- |
| ProductionBefore → Production | W --repo . | 1 | 0 | 0 | 335.23 |
| ExceptionBefore → Exception247 | W --repo . --exception247-only | 1 | 0 | 0 | 76.08 |
| Model | W --model | 0 | 0 | 0 | 271.24 |
| Stabs | W --stabs | 0 | 0 | 0 | 550.89 |
| Catalog | W --catalog | 0 | 0 | 0 | 0.09 |
| Sintaksis | W --sintaksis | 0 | 0 | 0 | 2.14 |
| Compatibility | W --compatibility | 0 | 0 | 0 | 29.59 |
| IndependentMutants | W --independent-mutants | 0 | 0 | 0 | 67.75 |
| Consumer | bash scripts/check_spec_ready.sh . contracts/224-svezhest-verdikta-done.md | 0 | 0 | 0 | 2.17 |
| Дельта К-08 | W --stabs --exception247-only | 0 | 0 | 0 | 51.34 |
| Дельта К-09 | W --model --exception247-only | 0 | 0 | 0 | 39.35 |

Наблюдаемые итоговые строки:

```text
Production: KLETKI 100 KRASNYH 0
Model: KLETKI 100 KRASNYH 0
Stabs: STABY 23 SVJAZI 62 ZHIVYH 0
Catalog: KLETKI 100 STABY 23 SVJAZI 62
Catalog: EXCEPTION247_SNAPSHOT e85b8e4ad87f7e3fba0978fd9d47555604a60522 KLETKI 17 STABY 3 SVJAZI 4
Sintaksis: SINTAKSIS 26 SHELLCHECK 2
Compatibility: world201.live (0, '')
IndependentMutants: INDEPENDENT_MUTANTS 4 ZHIVYH 0
Consumer: OK
Дельта К-08: EXCEPTION247_ZHIVYH 0
```

Production и Exception247: hit-review/explicit-marker-review GREEN RAW_RC 0; numbered-marker-review/numbered-phase-marker-review и legacy-phase-mismatch-review GREEN RAW_RC 1. В К-08 исходная модель numbered-allowed отдельно красна на каждой numbered-клетке (RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0); честный контроль зелён. Других красных дверей нет.

## Проверки исправленного листа

| Команда | Фактический rc | Секунды | Наблюдение |
| --- | --- | --- | --- |
| bash scripts/check_sdacha.sh . contracts/224-svezhest-verdikta-done.md | 1 | 0.01 | использование: check_sdacha.sh <корень> <контракт> --run |
| bash scripts/check_spec_ready.sh . contracts/224-svezhest-verdikta-done.md | 0 | 2.58 | OK |
| bash scripts/check_sdacha.sh . contracts/224-svezhest-verdikta-done.md --run | 0 | 1540.68 | СДАЧА: лист зелёный (двери=9 карта=17/17 дельта=2) |

Для полного --run внешний timeout — 2450 секунд; внутренние швы — 1200/2400. Таймаут не достигнут. Полный прогон прошёл и форму, и все команды листа.

Требуемый заданием отдельный зелёный прогон без --run невозможен на этой базе: scripts/check_sdacha.sh:48–51 требует ровно три аргумента, третий — --run. Это отдельное рассогласование задания с CLI, не дефект клеток 224; код двери не менялся, отказ не скрыт. Проверка не перезапускалась с целью случайной зелени.

## История до реализации 247

`git log -12 --format='%H %s' -- scripts/done_contract.sh` показал implementer-коммит 247 2a83a2a4e4f083d78a1bae4b14397d28993ccfee и предыдущее изменение двери 8f3bc774436f8198155d99a470c4659f2cc4a1cd. `git rev-parse 2a83a2a4e4f083d78a1bae4b14397d28993ccfee^` дал 105f3fa40088166b1ab4250da87d9e6736bc0a37 — снимок непосредственно до реализации 247.

Историческая краснота на этом снимке в данном вызове не воспроизводилась. Прежнее описание hit-review/explicit-marker-review с RAW_RC 1 сохранено только как историческая запись листа; оно не является измерением этого вызова. Отдельная временная копия исторического дерева не создавалась: текущая сессия ограничена своей копией, а исторический прогон задан как необязательный.

## Процесс

Дельта заданием ограничена сдаточными текстами; полный штатный --run подтвердил исправление без ослабления клеток. Рассогласование CLI без --run передано orchestrator. Общий журнал А-NN не изменялся в wip; новых норм или требований к продукту не добавлено. Push не выполнялся.
