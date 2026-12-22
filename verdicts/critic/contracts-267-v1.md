FAIL
OBJECT=4b3674576a870b890fede3d078a29d1f8e661d1f
СУД: repo=dev-harness; предмет=267; фаза=контракт v1; роль=critic; вызов=2; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; сессия=Crit267b; SHA=4b3674576a870b890fede3d078a29d1f8e661d1f; предыдущий=Crit267a (вызов 1, не материализован)

## Блок

БЛОКИРУЕТ contracts/267-incr-okno-merge-base.md:45, :57; fixtures/workshop_project/incr_merge_base_267/reference.py:59-63 — обязательная честная модель отвергает допустимую запись положительного лимита.
ПРОИСХОЖДЕНИЕ: дельта
КЛАСС: К-14
ОБЯЗАТЕЛЬСТВО: CI_LEGKIJ_TIMEOUT_SECONDS — положительное целое; быстрый честный ключ зелён, неверное значение даёт CONFIG. Честная модель обязательна как свидетель исполнимости `--model`; двусторонность нового предиката подлежит проверке на повторе.
СОСТОЯНИЕ: документированный runtime-шов задан строкой `01` (положительное целое 1), легкий ключ немедленно выполняет `printf executed`. Источник механизма — новый CONFIG-предикат обязательной модели `^[1-9][0-9]*$`, не искусственно добавленная мутантом ветвь. Контроль — тот же мир и строка `1`.
НАБЛЮДЕНИЕ: команда `nice -n 10 python3 -B positive267.py` в одноразовом клоне (скрипт ниже) rc0:
```
LIMIT '1' RC 0 STDOUT 'executedзамер: check:nonce 0\n' STDERR '+ printf executed\n'
LIMIT '01' RC 1 STDOUT '' STDERR '+ printf executed\nlane: LEGKIJ_TIMEOUT_CONFIG check:nonce\n'
```
Настоящий GNU `timeout 01s true` rc0. Существующий модельный фильтр отказывает до исполнения допустимому значению. Это нарушение самой обязательной модели относительно контракта, а не только отсутствие клетки при честном production: новая реализация production ещё не предъявлена. `judges.policy.testFinding=residual` не превращает нарушение обязательной модели в замечание только к тесту.
Закрывающее свойство: честная модель и проверка принимают семантически положительные десятичные записи, в том числе `01`, с действующим лимитом, и по-прежнему отвергают ноль, отрицательное и нечисло; либо соответствующее сужение входной грамматики проводится полномочной ролью, не молча кодом модели.

## Дельта прежних пяти блоков

Сдаточный лист `nice -n 10 bash scripts/check_sdacha.sh . contracts/267-incr-okno-merge-base.md --run` при `TMPDIR=$PWD/tmp/j`, `PYTHONDONTWRITEBYTECODE=1` и валидаторе shellcheck 0.11.0: rc0, `СДАЧА: лист зелёный (двери=13 карта=17/17 дельта=5)`. Он последовательно исполняет перечисленные в SDACHA двери, включая model, stabs, context/future-refs, design и форму. `--stabs` отдельно rc0: `STABS 19 ZHIVYH 0`. `--repo .` отдельно: rc1, `CELLS 41 FAILURES 15`, как BEFORE_RED; это ожидаемая краснота ещё не реализованного production, не дополнительный блок.

В одноразовом клоне с отдельным `.git`: `nice -n 10 python3 -B attack267.py`, rc0. Вывод причин с реально вызванных клеток:
```
early-before-certificate {'ahead-violation': ['CACHE', 'VERDICT', 'WINDOW'], 'ahead-clean': ['WINDOW']}
unsafe-check_zones {'check_zones-violation': ['VERDICT', 'WINDOW', 'CACHE'], 'check_zones-clean': ['WINDOW']}
unsafe-check_ids {'check_ids-violation': ['VERDICT', 'WINDOW', 'CACHE'], 'check_ids-clean': ['WINDOW']}
unsafe-check_protected {'check_protected-violation': ['VERDICT', 'WINDOW', 'CACHE'], 'check_protected-clean': ['WINDOW']}
M1-no-config-validation {'timeout-config-zero': ['CONFIG'], 'timeout-config-canonical': []}
M2-no-kill-after {'timeout-kill': ['TIMEOUT'], 'timeout': []}
S3-whole-check-certificate {'foreign-legal-prefix': ['WINDOW'], 'foreign-clean': []}
M3-exact {'foreign-clean': ['WINDOW'], 'foreign-legal-prefix': ['WINDOW']}
```
Скрипт загружает `reference.mutant(name)` и `probe.suite` из OBJECT; M3-exact заменяет единственный `if [ "$cert_rc" -ne 0 ] || [ -n "$cert_commits" ]; then` модели на `if true; then`, как в прежней атаке. Таким образом прежние механизмы П-1/П-2, П-3, M1/M2, S3 и M3 предъявлены на новом OBJECT адресными реальными мирами и соседями; это не утверждение, что дословные прежние временные скрипты запускались неизменёнными. Для unsafe чистый сосед тоже красен по WINDOW: новая граница требует полного прохода и на чистом входе; честный контроль — `--model` в сдаточном листе. По старым пяти классам повторного нарушения не выявлено. Реальная S≤B-боковая заморозка проверяется модельной клеткой d9 и сохранением прежнего `--is-ancestor since base`; предъявленных данных недостаточно для утверждения дополнительного дефекта.

Новая семантика дельты объясняет дополнительную проверку К-14: автор ввёл новый запрещающий CONFIG-предикат и честные положительные лимиты; именно его эквивалентная десятичная запись проверена выше. Счёт, зоны и прочие неизменённые поверхности повторно не исследовались без привязки к дельте.

## Карта классов

К-01: чисто — сдаточный лист rc0, 13 дверей, 17/17, дельта 5.
К-02: чисто — дельта Frontier, R-1224 и --design в сдаточном листе rc0; оценка границы ниже.
К-03: чисто — входы ahead/d9 и старые d7/d8, oracle и модельная дверь rc0.
К-04: н/п — зоны не изменены дельтой; предыдущее решение не материализовано.
К-05: чисто — вход: строки приёмки дельты, команды model/repo/design.
К-06: н/п — отказ среды не изменён дельтой.
К-07: чисто — input foreign-legal-prefix и S3-whole-check-certificate; --design в листе rc0.
К-08: чисто — unsafe, M1 и M2, вывод выше; стабы rc0.
К-09: чисто — ahead-violation/ahead-clean и invalid timeout, вывод выше.
К-10: чисто — M3-exact и S3-whole-check-certificate, WINDOW выше.
К-11: н/п — независимый oracle не изменён дельтой.
К-12: чисто — канонический GNU timeout `timeout 01s true` rc0.
К-13: н/п — секретные входы не предмет.
К-14: блок — допустимая запись `01` отвергнута обязательной честной моделью.
К-15: чисто — --repo rc1, CELLS 41 FAILURES 15; сдаточный лист rc0.
К-16: чисто — input §Модель угроз и Frontier: PR-ускорение не заявлено, новый сертификат только charter.
К-17: н/п — не операция продукта 188.

## Граница и остаток

PR-charter при PR_ACTIVE обходит кеш; контракт честно не обещает PR-ускорение и выносит решение по отдельному PR/zones-предмету владельцу. Это не доказательство улучшения исходной PR-боли. Новый 120-секундный предел не обоснован холодным живым замером; ловец указан — первый живой прогон/orchestrator. Старые s7 и батареи 083/113 назначены architect после freeze и включены в приёмку; относительно задания этот порядок — не отдельный блок.

## След модели

`bash scripts/models_actual.sh --tsv --bind --session Crit267b`, rc0:
```
critic	openai-codex/gpt-6.1-terra	allowed	Crit267b	4b3674576a870b890fede3d078a29d1f8e661d1f
critic	openai-codex/gpt-6.1-terra	allowed	Crit267b	4b3674576a870b890fede3d078a29d1f8e661d1f
```

## Воспроизведение нового честного соседа

Создать одноразовый `git clone --local --no-hardlinks` внутри копии судьи; следующий файл `positive267.py` запускается из его корня. Он не меняет production и применяет ровно обязательную `reference.honest()`:

```python
import os, subprocess, sys, tempfile
from pathlib import Path
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root/'fixtures/workshop_project/incr_merge_base_267'))
import reference
scratch=root/'tmp/j'
scratch.mkdir(parents=True,exist_ok=True)
with tempfile.TemporaryDirectory(dir=scratch) as d:
    world=Path(d)
    (world/'registry').mkdir()
    (world/'registry/ci-steps.tsv').write_text('legkij\tcheck:nonce\t0\tprintf executed\n')
    runner=world/'run_ci_lane.sh'
    runner.write_text(reference.honest()['scripts/run_ci_lane.sh'])
    for value in ('1','01'):
        env=dict(os.environ,CI_LEGKIJ_TIMEOUT_SECONDS=value)
        p=subprocess.run(['bash',str(runner),'check:nonce'],cwd=world,env=env,text=True,capture_output=True)
        print('LIMIT',repr(value),'RC',p.returncode,'STDOUT',repr(p.stdout),'STDERR',repr(p.stderr))
```
