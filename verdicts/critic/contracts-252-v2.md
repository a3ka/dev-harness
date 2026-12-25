accept
OBJECT=ab05cf4bc2d92c711480df6556969b8763a9974b
СУД: repo=dev-harness; предмет=252; фаза=контракт v2; роль=critic; вызов=2; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; сессия=Crit252b; SHA=ab05cf4bc2d92c711480df6556969b8763a9974b; предыдущий=49c431f5d

Повтор по §246 ограничен доказанным К-07 и последствиями адресной дельты; новый полный поиск не проводился. `contracts/252-architecture-actors.md:76-78`, `fixtures/workshop_project/architecture_actors_252/SDACHA-v2.md:25,35,53-55`: прежнее противоречие закрыто. Красный адресный production-прогон ограничен состоянием до реализации; после реализации та же клетка и полный прогон должны быть зелёными. Модельный адресный прогон и честный сосед зелёные; после implementer production ещё не проверялся.

Построчный diff 735b2d584de044d259086c1b557dc70c19d32b32 → OBJECT: кроме синхронной правки черновика и канонического контракта, меняются только пояснение и карта К-07 в SDACHA и добавляется её машинная дельта. Удалений проверок транспорта, файловых отказов, live-cli, ПЕРЕСЕЧЕНИЕ или НЕ ЗАЩИЩАЕТ нет. Строка полномочия в сообщениях обоих изменяющих канонический контракт коммитов совпадает дословно. `git rev-parse frozen/contracts/252/1` → `f7656c2508585716926bc74643da46354d4f0faa`; diff по пути frozen пуст, ref не изменялся этим судом.

## Адресные воспроизведения

```
$ TMPDIR="$PWD/tmp/j" nice -n 10 bash fixtures/workshop_project/architecture_actors_252/red_report_252.sh --model --case report-no-stdout
CELL report-no-stdout OK rc=0 {"stdout": "СЛИТО: a3ka/CompliorOS-architecture PR 42 head 2636c42e58aed7981be72acf2470bc71001cc07c\n", "stderr": "", "transport": true, "file_lifecycle": true}
CELLS 1 STABS 0 FAILURES 0 CLI_BACKEND pinned-protocol-snapshot
rc=0
$ TMPDIR="$PWD/tmp/j" nice -n 10 bash fixtures/workshop_project/architecture_actors_252/red_report_252.sh --repo . --case report-no-stdout
CELL report-no-stdout RED rc=2 {"stdout": "", "stderr": "DOOR_INFRA_ERROR: npm run check: вывод не разобран как JSON\n", "transport": false, "file_lifecycle": false}
CELLS 1 STABS 0 FAILURES 1 CLI_BACKEND pinned-protocol-snapshot
rc=1
$ TMPDIR="$PWD/tmp/j" nice -n 10 bash fixtures/workshop_project/architecture_actors_252/red_report_252.sh --model --case report-banner
CELL report-banner OK rc=0 {"stdout": "СЛИТО: a3ka/CompliorOS-architecture PR 42 head 33bd62a53dfa3eec9330318f5b1d2e5b2a193e90\n", "stderr": "", "transport": true, "file_lifecycle": true}
CELLS 1 STABS 0 FAILURES 0 CLI_BACKEND pinned-protocol-snapshot
rc=0
```

Двери на OBJECT, последовательно с TMPDIR в копии: `SDACHA_BUDZHET_SEK=3000 SDACHA_TIMEOUT_SEK=1500 bash scripts/check_sdacha.sh . contracts/252-architecture-actors.md --run` rc0, `СДАЧА: лист зелёный (двери=17 карта=17/17 дельта=1)`; `bash scripts/check_precision_gate.sh . contracts/252-architecture-actors.md` rc0 `OK`; `bash scripts/check_provodka.sh --grammar . contracts/252-architecture-actors.md` rc0, вывод пуст; `bash fixtures/workshop_project/architecture_actors_252/red_report_252.sh --stabs` rc0: 26 клеток OK, 10 стабов `NAMED_RED True HONEST_NEIGHBOR True`, `ЖИВЫХ 0`, `CELLS 26 STABS 10 FAILURES 0 CLI_BACKEND pinned-protocol-snapshot`.

## Карта классов

Незатронутые классы без изменений с вызова 1: ссылка на вызов 1 машинно не раскрывается, поскольку коммит 49c431f5d не является предком OBJECT; ниже явно приведены его статусы и входы, не заявляя нового полного исследования.

К-01: чисто — сдаточный лист rc0, дельта=1.
К-02: чисто — вход вызова 1: задание R-1390/R-1404, contracts/252:11–20 и 505–511.
К-03: чисто — вход вызова 1: diff frozen 252/1, И1–И5 и ссылка на L2 260.
К-04: чисто — вход вызова 1: contracts/252:84–90, именованные зоны и исполнитель.
К-05: чисто — вход вызова 1: contracts/252:71–81, перечислены команды.
К-06: чисто — вход вызова 1: отсутствие зависимостей live-копии, rc2 NOT_IMPLEMENTED.
К-07: чисто — contracts/252:76-77, адресные исходы и сосед выше.
К-08: чисто — --stabs rc0, ЖИВЫХ 0.
К-09: чисто — вход вызова 1: каталог 26 клеток и --stabs.
К-10: чисто — вход вызова 1: report_probe.py:58-110, transport и file_lifecycle.
К-11: чисто — вход вызова 1: report_probe.py:43-110 и SDACHA-v2.md.
К-12: чисто — вход вызова 1: report_model.py, штатные JSON/Git.
К-13: н/п — вход вызова 1: новых секретов предмет не вводит.
К-14: чисто — честный сосед report-banner rc0.
К-15: чисто — --stabs rc0, CELLS 26 STABS 10 FAILURES 0.
К-16: чисто — вход вызова 1: contracts/252:5, 499–511, граница trust/digest и ловцы.
К-17: н/п — вход вызова 1: contracts/252:6, продуктовые операции 188 не меняются.

Модельный след `bash scripts/models_actual.sh --tsv --bind --session Crit252b`, rc0, полный вывод:
```
critic	openai-codex/gpt-6.1-terra	allowed	Crit252b	ab05cf4bc2d92c711480df6556969b8763a9974b
critic	openai-codex/gpt-6.1-terra	allowed	Crit252b	ab05cf4bc2d92c711480df6556969b8763a9974b
```
