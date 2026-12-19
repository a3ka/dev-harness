FAIL
OBJECT=874cb2ceb08a6059d7510d84de40dbaf691539ef
СУД: repo=dev-harness; предмет=260; фаза=реализация v2; роль=adversary; вызов=1; сессия=Adversary260v2; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=874cb2ceb08a6059d7510d84de40dbaf691539ef; предыдущий=нет

## БЛОК — повреждённая схема допускает merge либо выдаёт не тот класс отказа

ОБЯЗАТЕЛЬСТВО: задание 260 v2 требует при недоступной, битой или пустой схеме rc 2 `DOOR_INFRA_ERROR`, а не допуск или предметный отказ; И1 требует проверить всю грамматику owner-акта и отказывать неконформной записи; И4 — при невозможности проверки не разрешать merge.

СОСТОЯНИЕ: в одноразовом fixture-мире подменяется только файл установки `config/architecture_l2.schema.json`; production `scripts/architecture_l2.py` не меняется. Защищённый источник и остальные проверяемые условия образуют обычный `l2-owner` либо имеющуюся клетку `l2-invalid-record`. Пустой объект JSON Schema синтаксически валиден, но не содержит грамматики акта. `load_schema()` в scripts/architecture_l2.py принимает любой JSON, а `Draft202012Validator` не проверяет наличие обязательной схемы и её метасхему; ошибки типа далее перехватываются как ошибка записи владельца.

НАБЛЮДЕНИЕ: вызывались реальные production-файлы через `probe.cell(files, case)`, где `files` прочитаны из OBJECT, после чего заменено только значение `files['config/architecture_l2.schema.json']`; временные файлы и Git-миры — в собственной копии. Сырой вывод (`TMPDIR=<scratch> python3 -B <scratch>/focus.py`):

```text
SCHEMA '{}' CASE l2-owner OK True rc 0 stdout 'СЛИТО: a3ka/CompliorOS-architecture PR 42 head aafa142c39306ffe52abd271b26bdbce74ef1003\n' stderr ''
SCHEMA '{}' CASE l2-invalid-record OK False rc 0 stdout 'СЛИТО: a3ka/CompliorOS-architecture PR 42 head 87b03fe3506c52d3e2907f5f551e12646f3b2176\n' stderr ''
SCHEMA '{"type":123}' CASE l2-owner OK False rc 1 stdout 'L2_OWNER_APPROVAL_INVALID\n' stderr ''
SCHEMA '' CASE l2-owner OK False rc 2 stdout '' stderr 'DOOR_INFRA_ERROR: схема акта недоступна: Expecting value: line 1 column 1 (char 0)\n'
```

Это не просто непойманный тестом искусственный отказ: честный production применён к повреждённой установке, которую явно включает заданный сценарий, и выдаёт разрешение на невалидную запись либо ошибочно обвиняет акт. Закрывающее свойство: отсутствие содержательной единственной грамматики и ошибочная грамматика распознаются как инфраструктурный отказ до проверки акта; при них merge невозможен. Пустой файл отдельно отработал корректно.

## Мутации production

Все независимы, изменения выполнялись по одному в отдельном `git clone --no-hardlinks` OBJECT, по завершении каждой файл восстанавливался; `B = bash fixtures/workshop_project/architecture_door_260/red_architecture_260.sh`, команда `B --repo .` из клона, TMPDIR внутри своей копии. По rc 2 от субъекта красная клетка не считается корректной поимкой, согласно И6. Ниже буквальные изменения и наблюдавшийся вывод ключевой клетки и итога:

| Мутация (замена в файле) | Сырой результат |
|---|---|
| `architecture_l2.py`: `for ref in (sha, protected):` → `for ref in (sha,):` | `FAILURES 0`, `RC 0`; ни одна клетка не покраснела. |
| `architecture_l2.py`: чтение source с `protected` → с `sha` | `CELL l2-owner RED rc=1 {"stdout": "L2_OWNER_APPROVAL_REQUIRED\n", "stderr": ""}`; `FAILURES 16`, `RC 1`. Это прежде всего неверный отказ честного соседа, не доказательство распознавания обхода. |
| `architecture_l2.py`: проверка delta → `if False:` | `CELL l2-stale-delta RED rc=0`, stdout `СЛИТО: a3ka/CompliorOS-architecture PR 42 head c002d68aa443f5b5cd989d523afa8e0bc79b9a2e\n`; `FAILURES 1`, `RC 1`. |
| `architecture_l2.py`: финальный `check(approved_path, ...)` → `check(snapshot, ...)` | `FAILURES 0`, `RC 0`; ни одна клетка не покраснела. |
| `architecture_l2.py`: `deny('L3_OWNER_APPROVAL_REQUIRED')` → `pass` | `CELL l2-classified-l3 RED rc=1 {"stdout": "BASELINE_LEVEL_MISMATCH\n", "stderr": ""}`; `FAILURES 1`, `RC 1`. Это неверная причина отказа; реальный допуск L3 этой мутацией не показан. |
| `architecture_l2.py`: корень SCHEMA от `__file__` → `Path.cwd()` | `CELL l2-owner RED rc=2`, stderr `DOOR_INFRA_ERROR: схема акта недоступна: [Errno 2] No such file or directory: '<scratch>/architecture-260-rsok1zzr/architecture/config/architecture_l2.schema.json'`; `FAILURES 16`, `RC 1`. Краснота только от отсутствия файла, не различающая защита против подмены. |
| `merge_architecture_pr.sh`: `return pages` → `return pages[:1]` | `CELL l2-page-two-red RED rc=0`, stdout `СЛИТО: a3ka/CompliorOS-architecture PR 42 head 858ece52d71ab491c366cbcb5c95b4bee6f8136d\n`; `FAILURES 1`, `RC 1`. |
| `merge_architecture_pr.sh`: проверка трёх session → `if False:` | `CELL critic-is-author RED rc=1 {"stdout": "ACTOR_TRACE_MISMATCH\n", "stderr": ""}`; `CELL merger-is-critic RED rc=1 {"stdout": "ACTOR_TRACE_MISMATCH\n", "stderr": ""}`; `FAILURES 2`, `RC 1`. Точная причина отличает мутацию; merge не показан. |
| `config/architecture_l2.schema.json` → `{}` | `CELL l2-invalid-record RED rc=0`, stdout `СЛИТО: a3ka/CompliorOS-architecture PR 42 head a97545f08d6cfe473d576d7ae8e465dcb24e882d\n`; `FAILURES 1`, `RC 1`. Отдельное доказательство production-дефекта приведено выше. |

ОСТАТОК: 260; К-08; architect — нет различающей клетки на удаление проверки ancestry protected main и на финальный baseline из candidate вместо owner-snapshot. Источники: предъявленный контрактом сценарий несовпадающей базы и обязанность использовать именно опубликованный snapshot; механизм — удаление реально имеющихся операций, см. таблицу. При действующем `config/judges-policy.json` `testFinding=residual` это замечание к проверке при честном production, не самостоятельный FAIL. Нужны отличающиеся миры с честным соседом; для последнего нельзя доказывать различие лишь различием пути, когда байты снимков совпадают.

ОСТАТОК: 260; К-06; architect — мутация cwd-схемы краснит по инфраструктуре, а не различает подложную схему, см. таблицу; не считать это обнаруженным обходом.

## Позитивные контроли, регресс и границы

Все тяжёлые батареи выполнялись последовательно при load1 4.95–8.01 и диске 80%; TMPDIR внутри своей копии, `PYTHONDONTWRITEBYTECODE=1`, задан shellcheck 0.11.0. Сырые итоговые строки:

```text
B --repo .                  FAILURES 0                         rc 0
B --model                   FAILURES 0                         rc 0
B --stabs                   все 15 NAMED_RED True HONEST_NEIGHBOR True; FAILURES 0  rc 0
B --catalog                 CELLS 43 STABS 15                  rc 0
B --sintaksis               SYNTAX 0                           rc 0
python3 -B fixtures/workshop_project/architecture_door_260/context.py
FROZEN 236 SOURCES 148 INTERSECTIONS 378 MISSING 0 EXTRA 0
AST_CELLS 43 AST_STABS 15                                     rc 0
bash scripts/check_sdacha.sh . contracts/260-dver-arhitektury-l2-vneshnij-objekt.md --run
СДАЧА: лист зелёный (двери=9 карта=17/17 дельта=0)            rc 0
bash fixtures/workshop_project/architecture_steward_186/red_architecture_186.sh --repo .  rc 0
bash fixtures/workshop_project/architecture_actors_252/red_actors_252.sh --repo .
CELLS 70 STABS 0 FAILURES 0                                   rc 0
```

Среди позитивных выводов `B --repo .`: `CELL l2-owner OK rc=0`, `CELL l2-page-two-red OK rc=1` с `CI_NOT_GREEN_ON_HEAD`, `CELL external-prepare OK rc=0` и `CELL external-verdict OK rc=0`. Схема побайтно совпадает с фикстурой (`cmp` rc 0), старой копии в scripts нет. `git diff --name-only 8a9825b63 OBJECT` содержит только 9 разрешённых зоной файлов; `bash scripts/gen_ci_steps.sh --check` и `bash scripts/verify_ci_parity.sh` rc 0, последний: `расхождений: 0`. Реестр шага содержит все шесть требуемых команд.

Модельный след: `bash scripts/models_actual.sh --tsv --bind --session Adversary260v2` rc 0 дважды вывел `adversary\topenai-codex/gpt-6.1-terra\tallowed\tAdversary260v2\t874cb2ceb08a6059d7510d84de40dbaf691539ef`; назначение adversary → advisor → та же модель.

НЕ ПРОВЕРЕНО: живой GitHub, ruleset и публикация акта; реальный полный spawn → START/RELEASE с внешним OBJECT; внешние репозитории и стенды; полный verify_antiplacebo; все варианты грамматики и все возможные граничные rc первого checker. Текущие synthetic-клетки external-prepare/verdict не доказывают живой START/RELEASE. В `НЕ ЗАЩИЩАЕТ` контракта нет строк с ловцом adversary; подмены Git/PATH/gh/checker находятся за границей TCB и не объявляются проверенным свойством. Мутации схемы выше — проверка явно заданного отказа при повреждении установки, а не утверждение о возможности атакующего модифицировать TCB.
