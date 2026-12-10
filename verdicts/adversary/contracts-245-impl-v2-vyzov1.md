accept
OBJECT=238da2956f0fea7143e60cd20d4824936a9be5de
СУД: repo=dev-harness; предмет=245; фаза=реализация; роль=adversary; вызов=1/1; сессия=Adv245c; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=238da2956f0fea7143e60cd20d4824936a9be5de; предыдущий=verdicts/review/contracts-245-impl-v1-vyzov1.md; исключение=R-0828/V-0389

## Область и контроль

Узкий дополнительный вызов по v2: порядок таймаутов и обработка rc2, не повтор полного поиска v1. Производственного нарушения в проверенных состояниях не выявлено. setup `bash scripts/pre_judge.sh setup --repo "$PWD" --object 238da2956f0fea7143e60cd20d4824936a9be5de --subject 245 --role adversary` rc0; origin/wip/int-245/impl/orchestrator = OBJECT.

Прогоны последовательно, env -i с PATH, HOME=$PWD/tmp/h, TMPDIR=$PWD/tmp/t, LANG=C.UTF-8, GIT_CEILING_DIRECTORIES=$PWD и VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck. B = bash fixtures/workshop_project/odin_klass_dyry_245/red_odin_klass_dyry_245.sh.

- `B --repo .` rc0: `CELLS 37 FAILURES 0`; `config-timeout-above-budget` распарсил числовое 1900000; `hook-bare-rc2` ok. Реальный consumer-race: decisionMs 2014, consumerTimeoutMs 5000, decidedBy hook, reason `NOT_IMPLEMENTED: ODIN_KLASS_SPAWN_TIMEOUT`, liveAtDecision/liveAfterDecision/events/atDecision/afterDecision пусты.
- Адресная проба настоящего hook с заменой дочерней двери в одноразовой installation: rc2 с голыми `NOT_IMPLEMENTED`, `text`, пустым stderr, сжатым `ОТКАЗ:broken`, ложным `ОТКАЗ: forged` в stdout и rc127 — каждый раз driver rc0, result block=true, reason `ОТКАЗ: страж замка сломан (fail-closed)`, events=[]; rc1 с `DOOR_DENY_157` даёт block с этой причиной; rc0 даёт result=null. Запуск `python3 -B tmp/probe245.py` rc0. Проектный конфиг в присутствии HOME/.omp/config.yml с 30000: `omp config get extensionHandlers.toolCallTimeoutMs --json` rc0 value=1900000. Это одна проверка приоритета, не доказательство всех возможных источников конфига.
- Четыре независимые мутации production в отдельных tmp-носителях, `python3 -B tmp/mutations245.py` rc0 (скрипт печатает rc каждой B): удаление ветви rc2: `--case hook-map-timeout` rc1 `RED hook-map-timeout HOOK_REASON ... страж замка сломан`; допуск rc2: `--case hook-bare-rc2` rc1 `RED hook-bare-rc2 HOOK_REASON None`; лимит 30000 и опечатка toolCallTimeoutMss: каждый `--case config-timeout-above-budget` rc1 `CONSUMER_TIMEOUT_BELOW_BUDGET 30000`. Честные соседние клетки и обе целевые клетки зелёные в полном контроле выше.

## Остаток теста — architect

ОСТАТОК К-09: укусил. `python3 -B tmp/deception245.py` rc0: замена существующего аргумента `terminalReason(stderr, status === 1)` на `terminalReason(stderr, status === 1 || (status === 2 && stderr.trim() !== 'использование:'))` возвращает голые причины rc2, кроме единственного литерала батареи. `B --repo tmp/deception --case hook-bare-rc2` rc0 `ok hook-bare-rc2`; `--case hook-map-timeout` rc0 и `--case hook-warning-only` rc0. Источник входа — явно заданный V2-г rc2 с произвольной голой строкой; источник ошибочного механизма — ослабление существующего предиката rc2. Это намеренная специальная мутация, не доказанный дефект честного production: по policy testFinding=residual замечание к проверке, не FAIL. Нужен различающий второй вариант голой строки rc2, отдельно от успешного соседа.

## Границы и непроверенное

Полный --model/--stabs и прочие классы обманных заглушек не запускались; полный production-контроль выполнен единожды. Не проверены другие платформенные пути конфигурации, реальные 1800 секунд ожидания и внешняя отмена; последняя явно вне обещания, как и компрометация самой станции. Отдельная гонка завершения двери между проверками не построена; потребительская гонка проверена батареей. ОСТАТОК по нарушенному порядку (ловец config-timeout-above-budget): укусил — мутация 30000 выше даёт именованный RED. Внешний SIGKILL/отмена и ядро — ловцы оператор/изоляция/reviewer, adversary не назначен; в область обещания не входят.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Adv245c` rc0, полный stdout:
```
adversary	openai-codex/gpt-6.1-terra	allowed	Adv245c	238da2956f0fea7143e60cd20d4824936a9be5de
adversary	openai-codex/gpt-6.1-terra	allowed	Adv245c	238da2956f0fea7143e60cd20d4824936a9be5de
```
