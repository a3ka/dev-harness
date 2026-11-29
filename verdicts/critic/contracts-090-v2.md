FAIL
OBJECT=e273cd7997d412d0bc247a9eaa81937e08a83491
СУД: repo=dev-harness; предмет=090; фаза=v2; роль=critic; вызов=1/2; модель-план=openai-codex/gpt-6.1-terra; сессия=Crit090v2; SHA=e273cd7997d412d0bc247a9eaa81937e08a83491; предыдущий=нет для v2; исключение=нет

## Область и результат

Судится только дельта текста 090 относительно frozen/contracts/090/1 (commit 6a4bb8cacdaed7d4c4ec50141928d96c765708fe), не повторный суд прежнего предмета. Текст дельты предметно согласуется с 234, но две действующие обязательные двери отказывают. Это не недоступность среды: обе назвали отсутствие обязательных полей в тексте. Машинный отказ нельзя заменить accept. Фактическая модель и независимость ещё подлежат сверке оркестратором до материализации.

## Блоки

1. БЛОКИРУЕТ contracts/090-fix-orch-peak-home-install-safe-dir.md:154 — отсутствуют ПРЕДПОСЫЛКИ для заявленного CI-пути.
ОБЯЗАТЕЛЬСТВО: норма 122, реализованная scripts/check_predposylki.sh и freeze_contract.sh, требует поле ПРЕДПОСЫЛКИ при упоминании .github/workflows/; обязательная pre_critic должна пропускать предмет.
СОСТОЯНИЕ: в закоммиченном v2 объявлена зона .github/workflows/ci.yml, поля ПРЕДПОСЫЛКИ нет.
НАБЛЮДЕНИЕ: указанная ниже pre_critic возвращает rc 1, predposylki-otsutstvuyut; freeze проверяет ту же дверь. Закрывающее свойство: полномочный текст объявляет реальные предпосылки по грамматике 122, дверь их принимает.
КЛАСС: К-01.

2. БЛОКИРУЕТ contracts/090-fix-orch-peak-home-install-safe-dir.md:3 — отсутствует обязательный сдаточный лист изменённого v+1.
ОБЯЗАТЕЛЬСТВО: норма 193 и scripts/check_sdacha.sh требуют СДАЧА для текста, отличающегося от frozen; обязательные доказательства формы не заменяются назначением будущей миграции другому исполнителю.
СОСТОЯНИЕ: 090 v2 отличается от frozen/1 и не содержит строки СДАЧА; 234 назначает implementer миграцию клеток после freeze, но не отменяет дверь 193 для данного v+1.
НАБЛЮДЕНИЕ: check_sdacha --run возвращает rc 1 с именованным отказом ниже. Закрывающее свойство: достоверный сдаточный лист и ссылка на него проходят действующую дверь, без преждевременной миграции чужих клеток или сужения 234.
КЛАСС: К-01.

## Карта классов

К-01: блок — обязательные двери предпосылок и сдачи возвращают rc 1.
К-02: чисто — вход: пункт 5 и раздел совместимости 234, accept Crit234b на fdc41792f; вход: дельта frozen/1..OBJECT и R-0281 в коммитах.
К-03: чисто — вход: git diff frozen/1..OBJECT; П1–П3, приёмка и регрессионная граница не изменены.
К-04: чисто — вход: diff строк ЗОНА/ПРОВОДКА пуст; 234 назначает миграцию implementer и включает пути клеток.
К-05: чисто по дельте — вход: критерии приёмки frozen не менялись, новый текст не исключает их команд.
К-06: н/п — новый исполняемый механизм не вводится.
К-07: н/п — реализация и миграция отложены по 234, модель в данном doc-v+1 не вводится.
К-08: н/п — новый код и новая батарея не являются предметом дельты.
К-09: н/п — конформный новый формат входа не вводится.
К-10: н/п — новый оракул не вводится этой дельтой.
К-11: н/п — новый свидетель не вводится.
К-12: н/п — новый парсер или оракул формата не вводится.
К-13: н/п — секреты не предмет дельты.
К-14: н/п — запрещающий предикат новой батареи не вводится.
К-15: чисто — вход: две старые ссылки ORCH_MARK в frozen заменены на ORCH_RESTART_MARKER, других вхождений ORCH_MARK в тексте OBJECT нет.
К-16: н/п — класс риска и граница угроз frozen не изменены дельтой.
К-17: н/п — продуктовая модель 188 не заявлена для этого doc-v+1.

## Сверка и сырой вывод

`git diff 'frozen/contracts/090/1^{commit}' HEAD -- contracts/090-fix-orch-peak-home-install-safe-dir.md` rc 0: добавлена строка КОНТЕКСТ, две замены ORCH_MARK и пояснение об исключительном имени, прежнем default и миграции без потери проверок. Критерии, ЗОНА и ПРОВОДКА не изменены. Других замен и вхождений ORCH_MARKER_* в дельте нет. В frozen 090 нет строки КЛАСС РИСКА, дельта её не меняет.

`git grep -n ORCH_MARK HEAD -- contracts/090-fix-orch-peak-home-install-safe-dir.md`:
```
ORCH_MARK rc=1
```
`git grep -n ORCH_RESTART_MARKER HEAD -- contracts/090-fix-orch-peak-home-install-safe-dir.md`:
```
HEAD:contracts/090-fix-orch-peak-home-install-safe-dir.md:84:(`ORCH_REPO`/`ORCH_STATE`/`ORCH_RESTART_MARKER`/`ORCH_LOG`/… — все переопределяемы). По 234 единственное ENV-имя маркера — `ORCH_RESTART_MARKER`, прежний default пути сохранён; входы клеток и производный оракул мигрируют на это имя без alias/fallback и без снятия проверок П1–П3 и регрессионной границы. Клетка,
HEAD:contracts/090-fix-orch-peak-home-install-safe-dir.md:127:`ORCH_STATE`, `ORCH_RESTART_MARKER`, `ORCH_LOG`, `ORCH_REPORT`, …) — `UHOME` единственное исключение
ORCH_RESTART_MARKER rc=0
```
`git diff --check 'frozen/contracts/090/1^{commit}' HEAD -- contracts/090-fix-orch-peak-home-install-safe-dir.md`: нет вывода, rc 0.

234 п.5 задаёт ORCH_RESTART_MARKER и сохранение default, без alias/fallback; совместимость явно относит миграцию 090 к implementer после freeze и ленда 231/228. Текущий production ещё не мигрирован: orch-peak:44 — `MARK="${ORCH_MARK:-/tmp/dev-harness-verify/orch-restart}"`, orch_restart.sh:56 — `MARKER="${ORCH_RESTART_MARKER:-/tmp/dev-harness-verify/orch-restart}"`; это ожидаемая будущая работа 234, не самостоятельный блок. Принятый вердикт прочитан из локальной refs/heads/wip/234/critic: contracts-234-v2.md, OBJECT fdc41792f703478b684508bd5fa9a4087620e3fa. Файл в /tmp отсутствует; origin wip/234/critic отсутствует (fetch rc 128), локальная ветка доступна.

`git log 'frozen/contracts/090/1^{commit}'..HEAD --format='%H%n%B' -- contracts/090-fix-orch-peak-home-install-safe-dir.md`, rc 0: в c7e10dce и e273cd799 присутствует `РАЗРЕШИЛ-ВЛАДЕЛЕЦ: contracts/090-fix-orch-peak-home-install-safe-dir.md — v+N: имя ORCH_MARK → ORCH_RESTART_MARKER и миграция входов/оракула по контракту 234 (R-0231) — слово владельца 2026-11-29`; c7e10dce также ссылается на R-0281. Видимость строки зафиксирована, полномочия её автора дополнительно не устанавливались.

```
$ TMPDIR=/tmp/dev-harness-verify bash scripts/pre_critic.sh --repo . contracts/090-fix-orch-peak-home-install-safe-dir.md
ОТКАЗ: гейт предпосылок 122 красен (rc=1): predposylki ОТКАЗ: predposylki-otsutstvuyut
rc=1
$ bash scripts/check_sdacha.sh . contracts/090-fix-orch-peak-home-install-safe-dir.md --run
ОТКАЗ: строка СДАЧА: обязательна (текст отличается от frozen/contracts/090/1 — v+1 после внедрения 193)
rc=1
$ bash scripts/check_sdacha.sh . contracts/090-fix-orch-peak-home-install-safe-dir.md
использование: check_sdacha.sh <корень> <контракт> --run
rc=1
```

`git fetch origin wip/090/orchestrator-v2 --tags` вернул rc 1 из-за множества `would clobber existing tag`; FETCH_HEAD тем не менее равен предъявленному OBJECT, локальный frozen/090/1 разрешён в указанный commit. Запись о сборе не подтверждает равенства локального тега удалённому. Остальные теги не перезаписывались.

## Не проверено

Production-регрессы и атаки/стабы 234 не запускались: они относятся к отдельному кодовому контракту и его реализации; неизменённый frozen 090 заново не судился. Авторство строки владельца и фактическая модель должны сверяться оркестратором. Проверка precision не требуется: дельта не добавляет ЗОНА или семейство case-файлов.
