БЛОК-СРЕДЫ
OBJECT=c489aaaeef9846d30c15d0a2b18b3c2c59bacf78

СУД: repo=dev-harness; предмет=235; фаза=реализация v2 (frozen/contracts/235/2, production Б: Implementer235u b6d1f2732 + лист сдачи Architect235zz dbc55381c + шаг CI); роль=adversary; вызов=1 (полный; четвёртый START на OBJECT); модель-план=openai-codex/gpt-6.1-terra; сессия=Adv235e; модель-факт=openai-codex/gpt-6.1-terra, сверка по трассе — оркестратор; SHA=c489aaaeef9846d30c15d0a2b18b3c2c59bacf78; предыдущий=verdicts/adversary/contracts-235-impl-v1.md (FAIL, другой OBJECT 98f00e3f7); исключение=РАЗРЕШИЛ-ВЛАДЕЛЕЦ 2026-12-03 13:53Z, один дополнительный запуск, interruptionRetries=3.

## Среда и исход

СРЕДА-КОМАНДА: env TMPDIR=/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/t052d16721/m/.adv235e-scratch/tmp bash fixtures/workshop_project/zakryt_spawn_235/red_zakryt_spawn_235.sh --sintaksis
СРЕДА-RC: 2

Выполнено в disposable SSH-клоне на OBJECT; вывод: `NOT_IMPLEMENTED: NOT_IMPLEMENTED: setup rc=2: VALIDATOR_MISSING: shellcheck`. Однократный полный лист с бюджетами `SDACHA_TIMEOUT_SEK=1800 SDACHA_BUDZHET_SEK=3600`, TMPDIR внутри копии и командой `bash scripts/check_sdacha.sh <клон> contracts/235-zakryt-spawn.md --run` завершился rc 1 за 2780.51 с: `ОТКАЗ: строка 25: фактический rc=2 ≠ заявленного 0: bash fixtures/workshop_project/zakryt_spawn_235/red_zakryt_spawn_235.sh --sintaksis`. Лист скрывает вывод вложенной команды; приведённая СРЕДА-КОМАНДА исполнена отдельно для точной диагностики.

Важно: это ошибка конфигурации моего запуска, а не утверждение об отсутствии бинарного файла на машине. Лист указывает `VALIDATE_STD_SHELLCHECK=/tmp/dev-harness-verify/sc/shellcheck-v0.11.0/shellcheck` и `VALIDATE_STD_PYTHON=/usr/bin/python3`; я не передал их при единственном разрешённом вызове листа. Путь shellcheck существует; отдельный `env TMPDIR=<свой-tmp> VALIDATE_STD_SHELLCHECK=/tmp/dev-harness-verify/sc/shellcheck-v0.11.0/shellcheck VALIDATE_STD_PYTHON=/usr/bin/python3 bash fixtures/workshop_project/zakryt_spawn_235/red_zakryt_spawn_235.sh --sintaksis` дал rc 0 с пустым выводом. Это не повтор полного листа и не доказывает его итог. Задание допускает лишь один вызов листа: завершить обязательную сдачу в этой рамке не удалось. Не объявляю accept или нарушение production; оркестратору требуется решение о разрешённом повторе с указанным окружением.

## Область и происхождение

`git switch -C wip/235/adversary OBJECT`, `git rev-parse HEAD`, `bash scripts/pre_judge.sh setup --repo <своя-копия> --object OBJECT --subject 235 --role adversary` — rc 0; SSH clone, fetch и detached checkout OBJECT — rc 0. `git diff --stat 41110a945 OBJECT` — 182 файла, +20596/−620. Замороженный тег 235/2 в клоне отсутствует; предусмотренный заданием fallback `9153833f5:contracts/235-zakryt-spawn.md` и OBJECT имеют общий blob `a5fa3d52558138f0e85992c5ce3d3b4512781fd7`. Совместимость 140/211 названа в контракте; сравнение соседних probe показывает сохранение исторического оракула моделей и перевод полного диагноза, с новыми адресными контролями. Лист сохраняет собственный ДО: 235 rc 1/26 красных и 140 rc 1/18 красных; ПОСЛЕ 0/0.

Скрипт `/tmp/dev-harness-verify/reg235b/run.sh` печатает HEAD и получает коды шести регрессов через `PIPESTATUS[0]`; HEAD автономного мира прочитан как OBJECT. Переданные оркестратором rc и хвосты — его свидетельство, не мой повтор. Независимый `bash fixtures/parsing_hygiene_battery/run_battery.sh zamok_predmeta` с TMPDIR в своей копии: rc 0, 17.65 с, `итог 4/4 классов закрыто`. `gh pr view 1618 --repo a3ka/dev-harness --json headRefOid,statusCheckRollup` rc 0: OBJECT совпадает, видимые проверки SUCCESS, vorota SKIPPED.

## Исполнение и различимость

W = `bash fixtures/workshop_project/zakryt_spawn_235/red_zakryt_spawn_235.sh`. `W --catalog` rc 0: `CELLS=366 MUTANTS=70 LINKS=70`. Парные `W --repo . --cell check-project-closed` и `check-project-open`: rc 0, `KRASNYE=0`, 2.12 с вместе. Те же пары `--model`: rc 0, `KRASNYE=0`, 2.58 с. `W --repo . --cell net-takoj-kletki` rc 2, `NOT_IMPLEMENTED: empty sample`.

Независимо выполненный `W --stabs` отработал 1851.16 с: напечатал честные `CELLS=366 KRASNYE=0` и отдельные `LINK ... rc=1` до `profile-only-unknown-hook-architect-batch-dangling-row`; итоговая строка и код завершения в полученном результате отсутствуют, поэтому полный проход и `ZHIVYH=0` не утверждаю. Однократный лист дошёл до строки `--sintaksis` после своих строк `--repo`, `--model`, `--stabs` и `--catalog`; он сообщает расхождение только на синтаксисе, но подавляет их вывод.

В disposable-копиях core предъявлены контрольные дефекты, каждый отдельно к `W --repo <копия> --cell <клетка>` с честной парой. Возврат 127, всегда открыто, постоянный закрытый ответ, отсутствующий инструмент, отказ без вывода: честный rc 0, дефект rc 1 и `KRASNYE=1`, 0.10–1.13 с. Второе поле вместо первого, константа 118 вместо номера, игнорирование существующего пустого стандартного листа: честный 0, дефект 1 и `KRASNYE=1`, 0.11–0.14 с.

Недоступный лист заменён на отсутствие: висячая ссылка, каталог, внешний путь, нечитаемый лист — отдельно честный 0, дефект 1 и `KRASNYE=1`, 1.04–1.77 с. На ссылке-родителе этот же дефект зелёный, потому что последующая независимая проверка по-прежнему отказывает; это не предъявление нарушения И2. Удаление именно проверки ссылки-родителя: честный 0, дефект 1/KRASNYE=1, 1.30/1.37 с, наблюдён `PREDMET_ZAKRYT` вместо ожидаемого `REESTR_ZAKRYTIJ_NEDOSTUPEN`.

Для отключения допуска make, prepare, arbiter, pin и уже существующего pin адресные клетки дали честный 0, дефект 1/KRASNYE=1; для pin фактически появились `WORKTREE`, `BRANCH` и `SIDE_EFFECT_BEFORE_DENIAL`, для arbiter — `PROPUST: gated items нет`. Для make и prepare поздняя независимая проверка также отказывает; цвет получен по полному диагнозу, не заявляю материализацию эффекта. Для spawn пропуск `_closed_gate_check` предъявлен на достижимом `unknown-spawn-architect-dangling-row`: честный rc 0 за 4.69 с; дефект rc 1 за 3.94 с, выведены WORKTREE/BRANCH и SIDE_EFFECT_BEFORE_DENIAL.

Часть якорей reference при отдельном предъявлении к production неприменима: диагностический скрипт rc 1, `NOT_IMPLEMENTED: reference anchor multiplicity`. Они не посчитаны пойманными: по Н-39 якоря принадлежат архитектору и reference, не обязательны для production.

Реальный Git disposable-мира: добавление локальных `frozen/contracts/235/999` и `frozen/contracts/997/999` не изменило побайтно результат общей двери для закрытого номера; до и после rc 1, stdout пуст, полный stderr совпадает. Контроль rc 0, 3.01 с. Это контроль одной двери, не всех сценариев ссылок.

## Блоки, советы и остатки

Блоков production не предъявляю. Совет: перед полным листом явно установить переменные валидатора, названные листом; средовой отказ не превращать в доказательство нарушения контракта.

Остатки границы контракта: доверенная установка, изменение owner-строки тем же uid и внешний запуск без штатного launcher — ловцы изоляция/origin/CI и операторская установка; гонка изменения реестра после допуска — owner-процедура и live-суд независимого adversary; иные механизмы замка и факт загрузки ядра — прежние семьи и живая приёмка. Их не объявляю закрытыми синтетическими клетками. Установка тега и четыре живые сессии обязательны для done, здесь не доказаны. Контракт не приписывает этим строкам номера К-NN; отдельное live-предъявление среды не проводилось.

## Карта классов

К-01: н/п — лист остановился из-за неуказанного пути shellcheck, см. СРЕДА-КОМАНДА.
К-02: чисто — вход: OBJECT, frozen blob и свидетельство оркестратора перечислены выше; sourceCanon не объявлен.
К-03: чисто — вход: сравнены изменения 140/211 и оговорка совместимости.
К-04: чисто — вход: diff 182 файла и названное контрактом пересечение 140/211.
К-05: чисто — вход: команды приёмки и отдельная live-приёмка названы контрактом.
К-06: чисто — W --repo . --cell net-takoj-kletki rc 2.
К-07: н/п — полный лист не завершён в допущенном заданием единственном вызове.
К-08: н/п — полный финальный результат независимого --stabs не наблюдался.
К-09: н/п — полное покрытие всех ветвей не установлено до средового отказа.
К-10: чисто — вход: независимый pin и достижимый spawn дали SIDE_EFFECT_BEFORE_DENIAL, полный отказ проверен честной парой.
К-11: чисто — вход: before-снимки и ожидаемые причины формируются в памяти probe до вызова двери.
К-12: чисто — W --sintaksis с явно заданным pinned shellcheck rc 0.
К-13: н/п — станционный предмет не обрабатывает секретные входы.
К-14: чисто — W --repo . --cell check-project-open rc 0 и контроль пустого стандартного листа rc 0.
К-15: чисто — W --catalog rc 0, CELLS=366 MUTANTS=70 LINKS=70.
К-16: чисто — вход: авторизация запуска, граница доверенной установки и ловцы описаны выше.
К-17: н/п — контракт не объявляет продуктовую архитектуру 188 или sourceCanon.
