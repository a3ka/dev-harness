accept
OBJECT=be4a29e1e4586a2e9b42b8985d5c8d12b8586e0d
КЛАСС=рисковый

Суд на wip/262/adversary; OBJECT создан implementer, не adversary. sourceCanon не объявлен. Эффективная политика `config/judges-policy.json`: testFinding=residual. Исследование — в одноразовом клоне `adv262-scratch` из собственной копии, с отдельным .git и реальными зависимостями; не запускался настоящий рестарт.

## Границы и позитивный контроль

`git diff --name-only c61dcac23 be4a29e1e4586a2e9b42b8985d5c8d12b8586e0d` rc=0: `.omp/agents/orchestrator.md`, `roles/orchestrator.md`, `scripts/orch_restart.sh`; все в frozen implementer-ЗОНА, fixtures и contracts не изменены.

```
$ nice -n 10 bash fixtures/workshop_project/restart_project_262/red_restart_project_262.sh --repo .
rc=0
CELLS 50 FAILURES 0
$ nice -n 10 bash fixtures/workshop_project/restart_project_262/red_restart_project_262.sh --model
rc=0
CELLS 50 FAILURES 0
$ nice -n 10 bash fixtures/workshop_project/restart_project_262/red_restart_project_262.sh --stabs
rc=0
STABS 16 ZHIVYH 0
$ nice -n 10 bash fixtures/workshop_project/restart_project_262/red_restart_project_262.sh --repo . --compat
rc=0
```

Сырой итог совместимости для 072, 080, 088 и scoped antiplacebo соответственно: для каждого `BEFORE_RC 0 AFTER_RC 0 BYTE_EQUAL True`. Исторические stderr 072 содержат ожидаемые сообщения об обнаруженных стабах, а не отказ батареи. Дополнительно `python3 -B path_probe_262.py` rc=0: путь `project "quoted"`, реальная дверь `rc: 0`, `stdout: ПЕРЕЗАПУСК: маркер поставлен\n`, `stderr: ''`, зависимости получили этот же путь.

## Свои мутации

Команда `python3 -B adversary_mutations.py` в клоне генерировала каждую отдельную копию скрипта и запускала для неё `nice -n 10 bash fixtures/workshop_project/restart_project_262/red_restart_project_262.sh --repo <мутант>`; сырой свод:

```
MUTANT refusal-127 RC 1
CELLS 50 FAILURES 41
MUTANT constant-head RC 1
CELLS 50 FAILURES 4
MUTANT missing-tool RC 1
CELLS 50 FAILURES 25
MUTANT empty-worktrees RC 1
CELLS 50 FAILURES 2
MUTANT wrong-origin RC 1
CELLS 50 FAILURES 4
MUTANT neutralize-dirty RC 1
CELLS 50 FAILURES 2
MUTANT skip-porcelain-tracked RC 1
CELLS 50 FAILURES 2
```

Соответственно заменялись HEAD sanity на `false` (код 1, не 127), сравнение HEAD на `true`, путь detector на отсутствующий, список worktree на пустой `printf`, origin/main на HEAD, porcelain-предикат на `true`, и status на `--untracked-files=no`. Например `neutralize-dirty` дал RED только для project-dirty и station-dirty; честный project-green оставался зелёным. Пустой список обнаружен на обоих garbage-dirty. Отсутствие инструмента не принято за содержательный успех: `RED project-green`, ошибка `ОТКАЗ: детектор красен: bash: /nonexistent/check_no_leak.sh: No such file or directory`.

## ОСТАТОК К-08/К-09 — ловец architect, проверка честности reviewer

Живой мутант: существующий `g status --porcelain` заменён на `g status --porcelain --ignore-submodules=all`, остальная реализация без изменений. Команда батареи в клоне:

```
$ nice -n 10 bash fixtures/workshop_project/restart_project_262/red_restart_project_262.sh --repo tmp/mutant-submodule
rc=0
CELLS 50 FAILURES 0
```

Поддерживаемое состояние: локально созданный Git-подмодуль с изменённым отслеживаемым файлом; git сообщает ` M component`. `python3 -B submodule_probe_262.py` rc=0, сырое наблюдение:

```
project porcelain= ' M component\n'
honest rc= 1 stdout= '' stderr= 'ОТКАЗ: porcelain непуст\n' marker= False
mutant rc= 1 stdout= '' stderr= 'ОТКАЗ: детектор красен: ОТКАЗ: основной чекаут загрязнён: component/tracked\n' marker= False
```

Мутант нарушает порядок/именованную причину И3, но батарея остаётся зелёной; detector здесь всё же не дал поставить маркер. Это дефект покрытия, а не доказанный дефект честного OBJECT. При testFinding=residual направить architect; не блок реализации.

## СОВЕТ — прежняя зависимость porcelain от Git-конфигурации

`python3 -B env_status_probe_262.py` rc=0: при неотслеживаемом `dirty262` и `GIT_CONFIG_COUNT=1`, `GIT_CONFIG_KEY_0=status.showUntrackedFiles`, `GIT_CONFIG_VALUE_0=no` кандидат вернул `rc=0 stdout='ПЕРЕЗАПУСК: маркер поставлен\n' stderr='' marker=True`. Контроль `python3 -B env_baseline_probe_262.py` rc=0: историческая станционная дверь на том же типе состояния и конфигурации тоже вернула `rc=0 stdout='ПЕРЕЗАПУСК: маркер поставлен\n' stderr='' marker=True`. Это ранее существующая семантика команды Git, а не установленный регресс предмета 262; не подменять ей требование побайтовой совместимости. При эксплуатации учитывать, что значение конфигурации меняет видимость неотслеживаемых файлов.

Остатков НЕ ЗАЩИЩАЕТ с ловцом adversary в frozen-контракте не объявлено. Проверка не утверждает безопасность при неверных caller-сессии/маркере, непиннованном старте, зависшем более 120 с субагенте, гонках FS/Git, нестандартном HANDOFF или отсутствии релиза.
