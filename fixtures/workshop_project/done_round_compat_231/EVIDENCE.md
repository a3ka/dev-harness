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
