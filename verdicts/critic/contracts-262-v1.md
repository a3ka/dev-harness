accept
OBJECT=032d96524b29248ae02aba4176f869bf8f519461
СУД: repo=dev-harness; предмет=262; фаза=контракт v1; роль=critic; вызов=1/2; модель-план=openai-codex/gpt-6.1-terra; сессия=Crit262c; модель-факт=openai-codex/gpt-6.1-terra; SHA=032d96524b29248ae02aba4176f869bf8f519461; предыдущий=нет; исключение=нет.

## Карта классов
К-01: чисто — bash scripts/check_sdacha.sh . contracts/262-dver-perezapuska-proektov.md --run, rc 0.
К-02: чисто — вход: R-1195, Н-456 и task-262-architect.md; Н-222 и выпуск установки названы отдельно.
К-03: чисто — вход: frozen 072/1, 080/4, 088/1 и 234/2; пробел проверки 234 — остаток ниже.
К-04: чисто — вход: зоны контракта, context.json; check_context rc 0 (54 источника, 79 пересечений).
К-05: чисто — вход: §Приёмочный критерий, SDACHA.md.
К-06: чисто — вход: обработка исключений probe.py и именованный отказ инструмента syntax без shellcheck.
К-07: чисто — вход: --model rc 0 CELLS 50 FAILURES 0, действительные Git/detector/GC в мирах.
К-08: чисто — вход: --stabs rc 0 STABS 16 ZHIVYH 0; ограничение старого маркерного шва ниже.
К-09: чисто — вход: CELLS и SELECTOR probe.py; корень/identity/сессия и заявленные границы.
К-10: чисто — вход: World.execute: rc, stdout/stderr, marker/trace, argv и fingerprints.
К-11: чисто — вход: World.expected и отпечатки до исполнения.
К-12: чисто — вход: реальные Git, detector, GC; форматные проверки и census.
К-13: н/п — новый секретный вывод не вводится.
К-14: чисто — вход: соседние случаи alias/trailing-slash и HONEST_NEIGHBOR в --stabs.
К-15: чисто — вход: --catalog CELLS 50 STABS 16; --model и --stabs совпали.
К-16: чисто — вход: рисковый GC, модель угроз и указанные caller-границы.
К-17: н/п — станционный Bash CLI; продуктовая модель 188 не объявлена.

## Остаток — architect, ловец reviewer
СОВЕТ contracts/262-dver-perezapuska-proektov.md:20,58 — `--compat` перечисляет 072, 080, 088 и scoped antiplacebo, но не маркерную батарею 234; поэтому утверждение о сравнении каждой старой батареи не подтверждено этим прогоном. Это замечание к батарее при честном production/модели, а не обнаруженный production-дефект: `config/judges-policy.json` station.testFinding=residual. CI 234 остаётся отдельным потребителем (`registry/ci-steps.tsv:374`); адресно добавить регресс 234 и проверку fallback без ORCH_RESTART_MARKER.

Своя мутация в одноразовом клоне: существующее `MARKER="${ORCH_RESTART_MARKER:-/tmp/dev-harness-verify/orch-restart}"` заменено на `MARKER="${ORCH_RESTART_MARKER:-${ORCH_MARK:-/tmp/dev-harness-verify/orch-restart}}"`. Команда `python3 -B .critic262-scratch/critic_marker_probe.py`: rc 0; сырой итог `CELLS 50 FAILURES 0`; `--repo …/tmp/critic-marker --compat`: rc 0, все четыре строки `BEFORE_RC 0 AFTER_RC 0 BYTE_EQUAL True`. При unset ORCH_RESTART_MARKER и заданном ORCH_MARK независимое вычисление строки: `BASE=/tmp/dev-harness-verify/orch-restart`, `MUTANT=/tmp/obsolete-marker`. Источник входа — действующий старый операционный ORCH_MARK 234; источник механизма — замена существующего присваивания MARKER; frozen 234/2 прямо запрещает alias/fallback. Действительная reference-накладка этого fallback не содержит. Мутация иллюстрирует остаток, не выдаётся за работающий production.

## Проверенное
Изолированный клон с отдельным .git, HEAD=OBJECT. `--model`: rc 0 `CELLS 50 FAILURES 0`; `--stabs`: rc 0 `STABS 16 ZHIVYH 0`; `--repo .`: rc 1 `CELLS 50 FAILURES 33`. Адресное `--repo . --case project-install-ahead`: rc 1, сырой вывод `RED project-install-ahead {"cell": "project-install-ahead", "ok": false, "errors": ["RESULT", "MARKER", "DELEGATION_ROOT"], "rc": 1, "stdout": "", "stderr": "ОТКАЗ: HEAD расходится с origin/main\n", "calls": []}` и `CELLS 1 FAILURES 1`.

`--catalog`: `CELLS 50 STABS 16`; `--sintaksis` с pinned shellcheck: rc 0 `SYNTAX` (без указанного shellcheck среда вернула `VALIDATOR_MISSING: shellcheck`). `check_context.sh`: rc 0 `SOURCE_SHA256 e1a362ebd4fbb56e95c05a184fb7238851fc9033c7c0bcc45a613d8ba02ce547`, `FROZEN_SOURCES 54 INTERSECTIONS 79`. Команды spec/precision/threat/ceilings/grammar дали `OK`, `OK`, `модель угроз: секция валидна (ЗАЩИЩАЕТ 4 буллет(ов), НЕ ЗАЩИЩАЕТ 5 буллет(ов))`, `потолки в порядке`, без вывода grammar соответственно; общий rc 0. `--model --compat`: rc 0, четыре `BYTE_EQUAL True` (072/080/088/antiplacebo), без фильтрации stdout/stderr; 234 отдельно в остатке.

`SDACHA_BUDZHET_SEK=7200 SDACHA_TIMEOUT_SEK=4200 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck bash scripts/check_sdacha.sh . contracts/262-dver-perezapuska-proektov.md --run`: rc 0, сырой stdout `СДАЧА: лист зелёный (двери=14 карта=17/17 дельта=0)`, stderr пуст. Запуск после повторной проверки load1=19.94 (<24); предыдущая проверка после 300 секунд — 27.41.

Своя атака на project HEAD: `python3 -B .critic262-scratch/critic_head_probe.py`, rc 0. Замена `[ "$h" = "$o" ]` на `[ -n "${ORCH_REPO_ROOT:-}" ] || [ "$h" = "$o" ]` устраняет проверку проекта. Сырой итог для исходной модели: `honest-project-ahead {"cell": "project-ahead", "ok": true, "errors": [], "rc": 1, "stdout": "", "stderr": "ОТКАЗ: HEAD расходится с origin/main\n", "calls": []}`. Мутант: `mutant-project-ahead {"cell": "project-ahead", "ok": false, "errors": ["RESULT", "MARKER", "TRACE_ON_DENIAL"], "rc": 0, "stdout": "ПЕРЕЗАПУСК: маркер поставлен\n", "stderr": ""}`; честный и мутированный соседи project-green были `ok: true`, rc 0.

Своя атака на будущие теги: `python3 -B .critic262-scratch/critic_tags_probe.py` rc 0; собственный 262/999 и чужой 991/999 — аннотированные теги на отдельный будущий commit в двух настоящих Git-репозиториях, исходный HEAD/origin/main не менялись. Сырой итог: `EXPECTED (0, 'ПЕРЕЗАПУСК: маркер поставлен\n', '') BEFORE (0, 'ПЕРЕЗАПУСК: маркер поставлен\n', '', True) AFTER (0, 'ПЕРЕЗАПУСК: маркер поставлен\n', '', True) SAME True`. У данной двери нет snapshot-порога creatordate, поэтому сосед равной даты неприменим. Н-222, согласованность переданных caller швов и установка harness-stable остаются вне обещаний, без утверждения о выполненном рестарте.
