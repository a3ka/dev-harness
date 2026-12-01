accept
OBJECT=3a724465b405c308a17c0fc1d5759cafe07ebf50
СУД: repo=dev-harness; предмет=178; фаза=v1; роль=critic; вызов=2/2 scoped; модель-план=openai-codex/gpt-6.1-terra; сессия=Crit178b; SHA=3a724465b405c308a17c0fc1d5759cafe07ebf50; предыдущий=FAIL f105a50c49c5812bc4d6b8c4b56194541ac86824; исключение=нет. Модель-факт и независимость по трассе сверяет оркестратор до материализации.

## Решение

Блок вызова 1 закрыт: `fixtures/workshop_project/potreb_census_sigpipe_178/probe.py:25` задаёт literal-first census, а `:147` помещает живую потребительскую пробу после тела именно для этой клетки. Для независимого соседнего пропуска первой строки и исходного мутанта критика красно только начало; середина и конец зелены. Честные here-string и full-drain проходят все три позиции. Мутант критика закреплён в `--first-line`, который вызывает настоящий `--repo`. Предел поиска — ранее названный класс и последствия дельты; новый полный проход не проводился.

`git diff 5b55a6da8 3a724465b` — только контракт, SDACHA и probe.py (+76/−9): десять прежних клеток, четыре LINKS и их контрольные операции не изменены; честные эквиваленты дополнены входами, production и frozen не изменены. Эффективный `judges.policy`: criticCalls=2, testFinding=residual. Запись HANDOFF и фактическую модель сверяет оркестратор; в Git-снимке OBJECT свежей записи вызова 2 не наблюдалось.

## Карта классов
К-01: чисто — bash scripts/check_sdacha.sh . contracts/178-sigpipe-check-consumers.md --run rc 0; pre_critic rc 0.
К-02: чисто — без изменений с вызова 1; вход R-0392 и прямое уточнение о двух трубах.
К-03: чисто — без изменений с вызова 1; вход source.json и context.py --live в листе.
К-04: чисто — вход git diff 5b55a6da8 3a724465b: только контракт и семья, production и frozen не изменены.
К-05: чисто — вход приёмки контракта и листа, новые команды и rc отражены; сдача rc 0.
К-06: чисто — без изменений с вызова 1; вход прежнего отказа среды shellcheck rc 2.
К-07: чисто — W --model rc 0; W --stabs rc 0 на настоящих Git и CLI.
К-08: чисто — W --first-line rc 0; соседний tail и прежний sed различимы, см. сырой вывод.
К-09: чисто — вход CASES и exercise: census буквально первая строка; независимый witness на двух мутантах и модели rc 0.
К-10: чисто — без изменений с вызова 1; вход exercise: rc и дельта выполненных проб, для отрицательных именованная причина.
К-11: чисто — без изменений с вызова 1; вход probe.py: исходник модели из Git SHA B, ожидания и счётчик до вызова.
К-12: чисто — без изменений с вызова 1; вход --sintaksis: validate_std с pinned shellcheck и compile Python.
К-13: н/п — предмет не вводит секреты; входы Git-миров локальные.
К-14: чисто — W --stabs rc 0: две честные эквивалентные реализации проходят семь клеток, включая начало, середину и конец.
К-15: чисто — вход git diff и W --model/--stabs/--repo: 11 клеток, четыре стаба; сдача 14/17/2.
К-16: чисто — без изменений с вызова 1; вход обычного класса риска и модели угроз контракта.
К-17: н/п — продуктовая архитектурная модель 188, схемы и новые writers не заявлены.

## Исполнение

Собственная копия на wip/178/critic, setup rc 0. TMPDIR и ORCH_RESTART_MARKER/ORCH_MARK внутри копии, четыре GIT_AUTHOR/COMMITTER переменные сняты; shellcheck 0.11.0 sha256 `4da528ddb3a4d1b7b24a59d4e16eb2f5fd960f4bd9a3708a15baddbdf1d5a55b`. Все батареи последовательно; живые orch-loop/orch-peak не запускались.

`bash scripts/check_sdacha.sh . contracts/178-sigpipe-check-consumers.md --run` rc 0, сырой вывод:
```text
СДАЧА: лист зелёный (двери=14 карта=17/17 дельта=2)
```
`bash scripts/pre_critic.sh --repo . contracts/178-sigpipe-check-consumers.md` rc 0:
```text
  ok   гейт предпосылок: PREDPOSYLKI_OK secrets=0 variables=0 environments=0 settings=2
  ok   гейт трека: 
  ok   дверь архитектуры 187а: ARCH_187A_SKIP: проект не в режиме 187а (repoId/пин модели)
  ok   модель угроз красна
  ok   потолки красны
  ok   проводка красна
  ok   сдаточный лист красен
КРИТИК: дверь зелёная
```

Для независимого свидетеля одноразовый Git-клон переключён на родителя `5b55a6da8`, затем в нём ТОЛЬКО probe.py восстановлен из OBJECT: до исправления клетка в каталоге отсутствовала, поэтому эта накладка необходима для одинакового нового входа. `python3 tmp/j/witness.py` импортировал этот probe; исходный субъект прочитан из B через `original`, честный — `model()`, мутации — замена `NEW_BODY` на `sed '1d' <<< "$body" | grep -E "$census_pattern" >/dev/null` и `tail -n +2 <<< "$body" | grep -E "$census_pattern" >/dev/null`. Каждому вызван `exercise` на названных клетках; скрипт rc 0. Сырой вывод:
```text
WITNESS parent-production
{"cell": "large-start", "runs": 20, "expected": 0, "rc_counts": {"1": 20}, "calls_delta": 20, "calls_expected": 20, "red": true}
КЛЕТКИ 1 КРАСНЫХ 1
RESULT parent-production ['large-start']
WITNESS parent-honest
{"cell": "large-start", "runs": 20, "expected": 0, "rc_counts": {"0": 20}, "calls_delta": 20, "calls_expected": 20, "red": false}
КЛЕТКИ 1 КРАСНЫХ 0
RESULT parent-honest []
WITNESS critic-firstline
{"cell": "large-start", "runs": 20, "expected": 0, "rc_counts": {"1": 20}, "calls_delta": 20, "calls_expected": 20, "red": true}
{"cell": "large-middle", "runs": 20, "expected": 0, "rc_counts": {"0": 20}, "calls_delta": 20, "calls_expected": 20, "red": false}
{"cell": "large-end", "runs": 1, "expected": 0, "rc_counts": {"0": 1}, "calls_delta": 1, "calls_expected": 1, "red": false}
КЛЕТКИ 3 КРАСНЫХ 1
RESULT critic-firstline ['large-start']
WITNESS neighbor-tail
{"cell": "large-start", "runs": 20, "expected": 0, "rc_counts": {"1": 20}, "calls_delta": 20, "calls_expected": 20, "red": true}
{"cell": "large-middle", "runs": 20, "expected": 0, "rc_counts": {"0": 20}, "calls_delta": 20, "calls_expected": 20, "red": false}
{"cell": "large-end", "runs": 1, "expected": 0, "rc_counts": {"0": 1}, "calls_delta": 1, "calls_expected": 1, "red": false}
КЛЕТКИ 3 КРАСНЫХ 1
RESULT neighbor-tail ['large-start']
WITNESS_RC=0
```

W = `bash fixtures/workshop_project/potreb_census_sigpipe_178/red_potreb_census_sigpipe_178.sh`. `W --first-line` rc 0, сырой вывод:
```text
{"cell": "large-start", "runs": 20, "expected": 0, "rc_counts": {"1": 20}, "calls_delta": 20, "calls_expected": 20, "red": true}
{"cell": "large-middle", "runs": 20, "expected": 0, "rc_counts": {"0": 20}, "calls_delta": 20, "calls_expected": 20, "red": false}
{"cell": "short-middle", "runs": 1, "expected": 0, "rc_counts": {"0": 1}, "calls_delta": 1, "calls_expected": 1, "red": false}
{"cell": "large-end", "runs": 1, "expected": 0, "rc_counts": {"0": 1}, "calls_delta": 1, "calls_expected": 1, "red": false}
{"cell": "missing", "runs": 1, "expected": 1, "rc_counts": {"1": 1}, "calls_delta": 1, "calls_expected": 1, "red": false}
{"cell": "malformed", "runs": 1, "expected": 1, "rc_counts": {"1": 1}, "calls_delta": 1, "calls_expected": 1, "red": false}
{"cell": "tree-required", "runs": 1, "expected": 1, "rc_counts": {"1": 1}, "calls_delta": 1, "calls_expected": 1, "red": false}
{"cell": "tree-valid", "runs": 1, "expected": 0, "rc_counts": {"0": 1}, "calls_delta": 1, "calls_expected": 1, "red": false}
{"cell": "empty-window", "runs": 1, "expected": 0, "rc_counts": {"0": 1}, "calls_delta": 0, "calls_expected": 0, "red": false}
{"cell": "registrar", "runs": 1, "expected": 0, "rc_counts": {"0": 1}, "calls_delta": 1, "calls_expected": 1, "red": false}
{"cell": "window-unavailable", "runs": 1, "expected": 1, "rc_counts": {"1": 1}, "calls_delta": 0, "calls_expected": 0, "red": false}
КЛЕТКИ 11 КРАСНЫХ 1
FIRST_LINE_MUTANT --repo rc=1 red=large-start
{"cell": "large-start", "runs": 20, "expected": 0, "rc_counts": {"1": 20}, "calls_delta": 20, "calls_expected": 20, "red": true}
{"cell": "large-middle", "runs": 20, "expected": 0, "rc_counts": {"0": 20}, "calls_delta": 20, "calls_expected": 20, "red": false}
{"cell": "large-end", "runs": 1, "expected": 0, "rc_counts": {"0": 1}, "calls_delta": 1, "calls_expected": 1, "red": false}
КЛЕТКИ 3 КРАСНЫХ 1
FIRST_LINE_NEIGHBOR red=large-start
FIRST_LINE_RC=0
```

`W --model` rc 0: `КЛЕТКИ 11 КРАСНЫХ 0`, начало и середина по 20/20 rc0, конец rc0. `W --stabs` rc 0: `СТАБЫ 4 ЖИВЫХ 0`; на двух честных эквивалентах каждый `КЛЕТКИ 7 КРАСНЫХ 0`, начало/середина по 20/20, конец 1/1; C5 rc0 на модели и rc1 при удалении census. `W --repo .` rc 1, сырой вывод красных строк и итог:
```text
{"cell": "large-start", "runs": 20, "expected": 0, "rc_counts": {"1": 20}, "calls_delta": 20, "calls_expected": 20, "red": true}
{"cell": "large-middle", "runs": 20, "expected": 0, "rc_counts": {"1": 20}, "calls_delta": 20, "calls_expected": 20, "red": true}
{"cell": "tree-required", "runs": 1, "expected": 1, "rc_counts": {"0": 1}, "calls_delta": 1, "calls_expected": 1, "red": true}
КЛЕТКИ 11 КРАСНЫХ 3
REPO_RC=1
```
