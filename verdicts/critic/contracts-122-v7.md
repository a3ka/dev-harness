accept
OBJECT=49c4871b2cfe73b163b22e7d6ef401af448c30f0
СУД: repo=dev-harness; предмет=122; фаза=v7; роль=critic; вызов=2/2 (исправительный); модель-план=openai-codex/gpt-6.1-terra; сессия=Crit122v7b; SHA=49c4871b2cfe73b163b22e7d6ef401af448c30f0; предыдущий=FAIL 6b7a8e82a; исключение=нет. Фактическую модель и независимость сверяет оркестратор по трейсу.; переиздание карты классов по грамматике lib_karta_sdachi, без нового пересуда, SANKCIJA m3052; сессия=Crit122v7c

## Область и вывод

Проверены два открытых класса FAIL и связанный регресс дельты 5d40340a9; вне дельты полный суд не повторялся. У исходного блока digest теперь есть три известных до исполнения непустых набора байтов и четыре адресных стаба. При согласованном источнике входных байтов и ожидании честная модель проходит, подмена digest — нет. Приоритет ошибки измерения rc2 над предметным rc1 сохранён в обоих порядках; проверен и исходный экспорт функции python3. Сужения обязательств не обнаружено.

Важная граница прежнего эксперимента: буквальное повторение monkey-patch world, добавляющего print в уже сформированную команду, но не обновляющего источник ожидаемых fixture-байтов OUTPUTS, по-прежнему даёт красный честный контроль и зелёный мутант. Это неконсистентная подмена самой фикстуры после задания оракула, а не предъявленная в батарее честная фикстура: на корректном соседнем входе с изменением OUTPUTS (один источник и для генерируемой команды, и для независимого до вызова ожидания) честный контроль зелён, переставленные digest красны. Это наблюдение не скрывается и не объявляется проверкой произвольной вручную изменённой фикстуры.

## Атаки и измерения

Прежний вызов 1: источник `/tmp/dev-harness-verify/s2-crit122-v7.md`, sha256 `00d0660749e597f1b679a4854e9aa224a240cd86c6afc17576641672959399e3`. Его сырой вывод: `MUTANT fixed-output-digests TOTAL=53 GREEN=53 RED=0`; соседний print давал `NONEMPTY control subject_rc=0 probe_ok=False errors=['execution-evidence', 'execution-evidence']` и `NONEMPTY fixed-output-digests subject_rc=0 probe_ok=True errors=[]`. Исходная экспортированная `python3(){ return 2; }` давала `aggregate_rc=1`.

На OBJECT вызов `python3 -B fixtures/workshop_project/ci_proekta_122/witness_probe.py --model --case output-both` и затем с `--mutant fixed-output-digests`:
```
WITNESS122 output-both subject_rc=0 GREEN 
WITNESS122 TOTAL=1 GREEN=1 RED=0
honest_rc=0
WITNESS122 output-both subject_rc=0 RED execution-evidence:backend:1,execution-evidence:runtime-r0:1
WITNESS122 OUTPUT 'CIPREFLIGHT_WITNESS_OK\n'
WITNESS122 TOTAL=1 GREEN=0 RED=1
mutant_rc=1
```
Буквальный повтор прежней вставки `print("actual-output")` через `world` на `honest`, без изменения OUTPUTS, rc0 тестового процесса:
```
NONEMPTY control subject_rc=0 probe_ok=False errors=['execution-evidence:backend:1', 'execution-evidence:runtime-r0:1'] output='CIPREFLIGHT_WITNESS_OK\n'
NONEMPTY fixed-output-digests subject_rc=0 probe_ok=True errors=[] output='CIPREFLIGHT_WITNESS_OK\n'
```
Соседний конформный контроль: через импорт probe заменить `OUTPUTS['output-both']` на `{'backend': (b'adjacent-output\n', b'adjacent-error\n'), 'runtime-r0': (b'other-output\n', b'other-error\n')}`, вызвать `observe(TREE,'output-both',model=True)` и с `mutant='swapped-output-digests'`. Сырой вывод:
```
CONTROL (True, 0, [], 'CIPREFLIGHT_WITNESS_OK\n')
MUTANT (False, 0, ['execution-evidence:backend:1', 'execution-evidence:runtime-r0:1'], 'CIPREFLIGHT_WITNESS_OK\n')
adjacent_rc=0
```
Экспортированная python3-функция подставляет для roots/witness независимо (1,2), (2,1), а для aggregate 0, остальные вызовы передаёт настоящему python3; запуск публичного `--stabs`:
```
roots1_witness2_rc=2
roots2_witness1_rc=2
```
Прежняя инъекция `python3(){ return 2; }; export -f python3; bash .../red_ci_proekta_122.sh --stabs`:
```
aggregate_rc=2
```

## Регресс и двери

`B=fixtures/workshop_project/ci_proekta_122`; `TMPDIR=/tmp/dev-harness-verify`; `VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck`.

`bash $B/red_ci_proekta_122.sh --model` — rc0, сырой итог:
```
ИТОГ 122 (model): клеток 74, зелёных 74, красных 0
ROOTS122 TOTAL=43 GREEN=43 RED=0
WITNESS122 TOTAL=56 GREEN=56 RED=0
```
`bash $B/red_ci_proekta_122.sh --repo .` — rc1, сырой итог:
```
ИТОГ 122 (red): клеток 74, зелёных 74, красных 0
ROOTS122 TOTAL=43 GREEN=43 RED=0
WITNESS122 OUTPUT 'preflight ОТКАЗ: неизвестный ключ: --witness-plan\n'
WITNESS122 TOTAL=56 GREEN=1 RED=55
```
`bash $B/red_ci_proekta_122.sh --stabs` — rc0:
```
ROOTS122 STABS=36 CAUGHT=36
WITNESS122 STAB fixed-output-digests case=output-both caught=True errors=['execution-evidence:backend:1', 'execution-evidence:runtime-r0:1']
WITNESS122 STAB empty-stdout-digest case=output-stdout caught=True errors=['execution-evidence:backend:1', 'execution-evidence:runtime-r0:1']
WITNESS122 STAB empty-stderr-digest case=output-stderr caught=True errors=['execution-evidence:backend:1', 'execution-evidence:runtime-r0:1']
WITNESS122 STAB swapped-output-digests case=output-both caught=True errors=['execution-evidence:backend:1', 'execution-evidence:runtime-r0:1']
WITNESS122 STABS=19 CAUGHT=19
AGGREGATE122 STABS=1 CAUGHT=1
```
`python3 -B $B/aggregate_probe.py` — rc0, весь сырой вывод:
```
AGGREGATE122 --stabs roots=0 witness=0 rc=0 want=0 GREEN
AGGREGATE122 --stabs roots=0 witness=1 rc=1 want=1 GREEN
AGGREGATE122 --stabs roots=0 witness=2 rc=2 want=2 GREEN
AGGREGATE122 --stabs roots=1 witness=0 rc=1 want=1 GREEN
AGGREGATE122 --stabs roots=1 witness=1 rc=1 want=1 GREEN
AGGREGATE122 --stabs roots=1 witness=2 rc=2 want=2 GREEN
AGGREGATE122 --stabs roots=2 witness=0 rc=2 want=2 GREEN
AGGREGATE122 --stabs roots=2 witness=1 rc=2 want=2 GREEN
AGGREGATE122 --stabs roots=2 witness=2 rc=2 want=2 GREEN
AGGREGATE122 --model roots=1 witness=2 rc=2 want=2 GREEN
AGGREGATE122 --model roots=2 witness=1 rc=2 want=2 GREEN
```
`--catalog` и `--sintaksis`, оба rc0:
```
ROOTS122 CASES=43 STABS=36
WITNESS122 CASES=56 STABS=19
AGGREGATE122 CASES=11 STABS=1
SINTAKSIS122 PYTHON=5
```
`bash scripts/check_sdacha.sh . contracts/122-ci-proekta.md --run` — rc0, сырой вывод:
```
СДАЧА: лист зелёный (двери=13 карта=17/17 дельта=9)
```
В листе пройдена дверь pre_critic. `bash scripts/pre_judge.sh verdict --repo <своя-копия> --file <абсолютный-вердикт>` — rc0 `VERDICT_BRANCH=wip/122/critic`.

Настоящие продукт, Docker/PostgreSQL, GHA required/checkout и публикация не исполнялись; фактические модель и независимость устанавливает оркестратор.

## Карта классов

К-01: чисто — check_sdacha --run rc0, 13 дверей.
К-02: без изменений с вызова 1 — вход: дельта-лист sdacha_122.md.
К-03: без изменений с вызова 1 — вне дельты v7
К-04: без изменений с вызова 1 — вне дельты v7
К-05: без изменений с вызова 1 — вне дельты v7
К-06: чисто — собственная подстановка rc1/rc2 в обеих последовательностях и исходная rc2-инъекция выше.
К-07: чисто — честный output-both и соседний новый набор байтов выше.
К-08: чисто — fixed-output-digests даёт RED на output-both; соседняя swapped-output-digests тоже RED.
К-09: без изменений с вызова 1 — дельта входов вывода проверена выше.
К-10: чисто — ожидаемые stdout/stderr bytes задаются до исполнения и проверяются по job/index, непустые потоки различены.
К-11: без изменений с вызова 1 — вход: независимые ожидания OUTPUTS, вычисленные до subprocess.
К-12: без изменений с вызова 1 — вне дельты v7
К-13: без изменений с вызова 1 — вне дельты v7
К-14: чисто — честные непустые, различные потоки и соседний конформный набор принимаются выше.
К-15: чисто — каталог rc0: ROOTS 43/36, WITNESS 56/19, AGGREGATE 11/1.
К-16: без изменений с вызова 1 — вне дельты v7
К-17: н/п — архитектурный продуктовый бриф 188 отсутствует, см. вызов 1.
