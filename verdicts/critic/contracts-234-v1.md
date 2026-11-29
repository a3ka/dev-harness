FAIL
OBJECT=fca81edd15db6958ed00316f3cbf05222fe6dd8a
СУД: repo=dev-harness; предмет=234; фаза=контракт; роль=critic; вызов=1/2 (полный); модель-план=openai-codex/gpt-6.1-terra; сессия=Crit234; SHA=fca81edd15db6958ed00316f3cbf05222fe6dd8a; предыдущий=нет; исключение=нет

## Блокирующие находки

БЛОКИРУЕТ contracts/234-vynos-zashityh-znachenij.md:22,29,70 — К-08/К-09, табло: батарея не различает зашитый признак back и источник конфигурации.
ОБХОД: в reference-накладке существующая операция `tokens('back', txt)` заменена на прежнюю `txt.count('Complior-back')` (исходный механизм возврата литерала: build.py:150 и исходный orch-tablo); все 34 клетки возвращают OK. Допустимый вход — объявленные `projects.back.tokens=['Service-Q']` и журнал предмета с текстом `Service-Q` (те же конфигурационный профиль и станционный журнал, которые судит dashboard-tokens, но для другого объявленного потока). При отдельном предъявлении этого входа честная модель выводит `бэкенд: ведёт сессия проекта …`, мутант — `харнесс: в работе предметов — 1`; классификация меняется на неверную. Существующая клетка наблюдает только mob. Источник входа — явно объявленный контрактом поток back; источник ошибки — замена реально существующей в модели операции чтения настроенного признака на прежнее зашитое сравнение. Свойство закрытия: изменение данных каждого заявленного потока должно различаться на эффекте соответствующего потока, а возврат прежнего литерала краснеть; адресную привязку задаёт код батареи, не проза.

БЛОКИРУЕТ contracts/234-vynos-zashityh-znachenij.md:31-32,40,42,63,97-102 — К-04, миграция активных вызывающих клеток не имеет исполнителя и зоны.
ОБЯЗАТЕЛЬСТВО: мигрировать активные тесты со старого ORCH_MARK и выбор базы state, сохранить их полные проверки, выполнить это до freeze; зоны должны покрывать файлы работы.
СОСТОЯНИЕ: обязательные входы находятся в `fixtures/workshop_project/proektnaja_raskladka_161/`, `fixtures/fix_090_orch_peak_home/`, `fixtures/ops_server/orch_loop_997/`, `fixtures/ops_server/red_cikl_perezapuska_085.sh`, а также `fixtures/dver_bugfiks_080/` и `fixtures/ops_granica/`; они за пределами всех ЗОНА 234. Например, 090/red_ctx_deep_no_home.sh:90 и 997/probe.py:203 действительно передают ORCH_MARK, 080/red_dver_bugfiks_080.sh:766 тоже. Зона architect охватывает только собственную семью 234, а implementer её не охватывает вовсе.
НАБЛЮДЕНИЕ: полномочное слово о v+1 не назначает писателя этих файлов и не делает эти пути зоной текущего предмета; исполнитель должен выйти за границу либо остановиться, а обязательная полная миграция и регресс остаются без маршрута. Закрывающее свойство: явные полномочные исполнители, границы и пересечения для всех реально меняемых вызывающих файлов либо отдельные предметы с действительным порядком доставки до интеграции, без снятия старых проверок.

БЛОКИРУЕТ contracts/234-vynos-zashityh-znachenij.md:7,18,26 — К-02, отсутствует предъявленный первоисточник полноты аудита.
ОБЯЗАТЕЛЬСТВО: предмет утверждает полный `audit-station.md` источником замкнутого перечня и требует сверить пять утверждённых пунктов с ним.
СОСТОЯНИЕ: `git ls-tree -r --name-only 349d358c8 -- '*audit*'` выводит пусто, как и поиск audit-station в дереве предъявленного OBJECT; самого текста аудита в кандидатном артефакте нет. `inventory.py` содержит вручную заданный словарь строк, а `audit.json` — повторную локализацию этих строк в коде, не полный текст исходного аудита и не доказательство его полноты.
НАБЛЮДЕНИЕ: без доступного первоисточника нельзя проверить, что все утверждённые значения пяти пунктов выбраны и что исключения относятся именно к неутверждённому остатку; успешное совпадение 92 заранее выбранных литералов не измеряет пропущенные строки аудита. Закрывающее свойство: доступный неизменяемый источник аудита и проверяемая карта пяти утверждённых пунктов и обоснованного остатка к этому источнику. Это отсутствие обязательного доказательства, не утверждение, что пропуск уже найден.

## Слова владельца и зависимые пути

До заморозки/перехода необходимы полномочные v+1 с `РАЗРЕШИЛ-ВЛАДЕЛЕЦ:` для `contracts/140-odin-agent-na-predmet.md` (policy/models/caps) и `contracts/016-izoljacija-agenta.md` (явное восстановление утраченного worktree при сохранённой ветке); для нормативного ORCH_MARK — адресный переход `contracts/090-fix-orch-peak-home-install-safe-dir.md` (090/1, строки 82,125). Контракт 234 также требует полномочного перехода и миграции входов 085/090/997; необходимость правки именно frozen-текстов 085/997 не подтверждена только фактом правки их фикстур: решение по каждому тексту принимается по фактической дельте. Связанные файлы и перепины 074/085/090 нельзя молча изменить вне полномочных зон.

## Предел суда и независимость

OBJECT — HEAD ветки `wip/234/critic`, автор commit — architect; иных закоммиченных вердиктов 234 в доступной истории нет. На доступном HEAD записи HANDOFF о вызове 234 нет. Назначение critic в config — apex-sol → @gpt-terra, fallback ручной. Фактическая модель и независимость по трейсу, включая отсутствие судейства собственной работы, проверяются оркестратором до материализации; не утверждаю, что такая сверка уже выполнена. Имеется только задание о первом вызове, а не независимо подтверждённый журнал всего счёта. `sourceCanon` не объявлен; архитектура 188 не заявлена. Это решение относится только к OBJECT.

## Проверки и сырой вывод

`VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck`. Команда сдаточного листа выполнена первой по существу:

```
$ bash scripts/check_sdacha.sh . contracts/234-vynos-zashityh-znachenij.md --run
СДАЧА: лист зелёный (двери=9 карта=17/17 дельта=0)
rc=0
$ bash scripts/check_precision_gate.sh . contracts/234-vynos-zashityh-znachenij.md && bash scripts/check_provodka.sh --grammar . contracts/234-vynos-zashityh-znachenij.md
OK
rc=0
$ python3 -B fixtures/workshop_project/vynos_znachenij_234/check.py
FORMAT 0 CATALOG 0 CELLS 34 STABS 14 LINKS 17
rc=0
$ python3 -B fixtures/workshop_project/vynos_znachenij_234/inventory.py
AUDIT 92 FOUND 92 DRIFT []
CELLS 34 STABS 14 LINKS 17 INTERSECTIONS 146
rc=0
```

Inventory перезаписывает свои производные файлы; `git diff --stat -- fixtures/workshop_project/vynos_znachenij_234/` пуст. Это сравнение источников не заменяет отсутствующий audit-station.md. `--catalog` и форма входят в запущенный сдаточный лист. Отдельный pre_critic с лимитом 120 секунд прерван средой после первых шести `ok` (таймаут, не красный продукт); полный pre_critic отдельно запущен с достаточным лимитом.

```
$ bash fixtures/workshop_project/vynos_znachenij_234/red_vynos_znachenij_234.sh --repo .
RED screen-model
RED screen-family
RED screen-remote
RED screen-ssh
RED screen-scp
OK screen-foreign
OK screen-oldmodel
RED screen-missing
RED screen-badblob
OK screen-ordinary
RED dashboard-tokens
RED dashboard-repos
RED dashboard-project-session
RED dashboard-plan
RED dashboard-default-file
RED groups-caps
RED groups-harness
RED groups-mob
RED groups-back
RED groups-bad
RED groups-duplicate
RED groups-limit-low
OK groups-limit-high
RED state-default
RED state-xdg
RED state-override
RED state-recover
RED state-live
RED state-missing-manifest
RED state-inside
OK marker-restart
RED marker-loop
RED marker-peak
RED profile-schema
KLETKI 34 KRASNYH 29
rc=1
$ bash fixtures/workshop_project/vynos_znachenij_234/red_vynos_znachenij_234.sh --model
OK screen-model
OK screen-family
OK screen-remote
OK screen-ssh
OK screen-scp
OK screen-foreign
OK screen-oldmodel
OK screen-missing
OK screen-badblob
OK screen-ordinary
OK dashboard-tokens
OK dashboard-repos
OK dashboard-project-session
OK dashboard-plan
OK dashboard-default-file
OK groups-caps
OK groups-harness
OK groups-mob
OK groups-back
OK groups-bad
OK groups-duplicate
OK groups-limit-low
OK groups-limit-high
OK state-default
OK state-xdg
OK state-override
OK state-recover
OK state-live
OK state-missing-manifest
OK state-inside
OK marker-restart
OK marker-loop
OK marker-peak
OK profile-schema
KLETKI 34 KRASNYH 0
rc=0
$ bash fixtures/workshop_project/vynos_znachenij_234/red_vynos_znachenij_234.sh --stabs
OK screen-model
OK screen-family
OK screen-remote
OK screen-ssh
OK screen-scp
OK screen-foreign
OK screen-oldmodel
OK screen-missing
OK screen-badblob
OK screen-ordinary
OK dashboard-tokens
OK dashboard-repos
OK dashboard-project-session
OK dashboard-plan
OK dashboard-default-file
OK groups-caps
OK groups-harness
OK groups-mob
OK groups-back
OK groups-bad
OK groups-duplicate
OK groups-limit-low
OK groups-limit-high
OK state-default
OK state-xdg
OK state-override
OK state-recover
OK state-live
OK state-missing-manifest
OK state-inside
OK marker-restart
OK marker-loop
OK marker-peak
OK profile-schema
RED profile-schema
LINK unregistered-profile profile-schema RED
RED screen-model
LINK fixed-screen-model screen-model RED
RED screen-family
LINK fixed-screen-model screen-family RED
RED screen-remote
LINK fixed-screen-remote screen-remote RED
RED screen-remote
LINK fixed-screen-path screen-remote RED
RED screen-remote
LINK fixed-screen-blob screen-remote RED
RED groups-caps
LINK fixed-cap groups-caps RED
RED groups-limit-low
LINK fixed-cap groups-limit-low RED
RED groups-mob
LINK fixed-project groups-mob RED
RED groups-duplicate
LINK duplicate-groups groups-duplicate RED
RED dashboard-tokens
LINK fixed-dashboard-tokens dashboard-tokens RED
RED dashboard-repos
LINK fixed-dashboard-pr dashboard-repos RED
RED state-default
LINK tmp-state state-default RED
RED state-override
LINK tmp-state state-override RED
RED state-recover
LINK no-recovery state-recover RED
RED marker-loop
LINK legacy-loop marker-loop RED
RED marker-peak
LINK legacy-peak marker-peak RED
STABY 14 SVJAZI 17 ZHIVYH 0
rc=0
```

Собственная мутация только в одноразовых установках под `tmp/`, исходники контракта/проб не менялись. Команда `python3 -B tmp/critic234_attack.py` создаёт все 34 независимых мира через `probe.execute(..., model=True, mutation=(TABLO, "tokens('back', txt)", "txt.count('Complior-back')"))`. Полный сырой вывод:

```
OK screen-model
OK screen-family
OK screen-remote
OK screen-ssh
OK screen-scp
OK screen-foreign
OK screen-oldmodel
OK screen-missing
OK screen-badblob
OK screen-ordinary
OK dashboard-tokens
OK dashboard-repos
OK dashboard-project-session
OK dashboard-plan
OK dashboard-default-file
OK groups-caps
OK groups-harness
OK groups-mob
OK groups-back
OK groups-bad
OK groups-duplicate
OK groups-limit-low
OK groups-limit-high
OK state-default
OK state-xdg
OK state-override
OK state-recover
OK state-live
OK state-missing-manifest
OK state-inside
OK marker-restart
OK marker-loop
OK marker-peak
OK profile-schema
MUTATION back configured tokens -> legacy literal; KLETKI 34 KRASNYH 0
rc=0
```

Отдельная проба `python3 -B tmp/critic234_back.py` использует тот же dashboard-мир, подменяя лишь текст журнала на конфигурированный признак back; ниже полный stdout (скрипт диагностический, его rc=0 не означает прохождение проверяемого свойства):

```
CASE reference
OBSERVED: 'ТАБЛО 17:19 UTC (окно 360 мин)\n  РАБОТАЕТ 741 [до заморозки]: Arch741 (0 мин)\nПОТОКИ:\n  бэкенд: ведёт сессия проекта Complior-back — станция его предметы НЕ исполняет\n  СТОИТ ПОТОК харнесс: ни один предмет не в работе — больше 360 мин; возьми следующую задачу потока\n  СТОИТ ПОТОК mob: ни один предмет не в работе — больше 360 мин; возьми следующую задачу потока\nитог: стоит без хода — 2  → сделай следующий шаг по каждой строке СТОИТ до wait\n'
RED dashboard-tokens
RESULT {'dashboard-tokens': False}
CASE legacy-back-token
OBSERVED: 'ТАБЛО 17:19 UTC (окно 360 мин)\n  РАБОТАЕТ 741 [до заморозки]: Arch741 (0 мин)\nПОТОКИ:\n  бэкенд: ведёт сессия проекта Complior-back — станция его предметы НЕ исполняет\n  харнесс: в работе предметов — 1\n  СТОИТ ПОТОК mob: ни один предмет не в работе — больше 360 мин; возьми следующую задачу потока\nитог: стоит без хода — 1  → сделай следующий шаг по каждой строке СТОИТ до wait\n'
RED dashboard-tokens
RESULT {'dashboard-tokens': False}
rc=0
```

Примечание: даже reference не дала ожидаемую диагностическим скриптом строку `бэкенд: в работе предметов — 1`, поскольку существующая развилка табло выводит строку ведущей сессии back. Дифференциал самодостаточно показывает ошибочную классификацию `Service-Q` в харнесс; он не доказывает корректность полного reference-вывода.

## Карта классов

К-01: чисто — `check_sdacha --run` rc 0, precision и grammar rc 0.
К-02: блок — отсутствует предъявленный первоисточник audit-station.md; git ls-tree 349d358c8, inventory.py.
К-03: чисто — `git show` frozen 016/4, 140/6, 085/2, 090/1, 997/1; обязательные v+1 и переход не выдаются за полученные.
К-04: блок — миграция вызывающих входов вне ЗОНА, строки 31–32,40,42,63,97–102.
К-05: чисто — вход контракта 234:68–75, rc-команды и различение этапов.
К-06: чисто — вход probe.py:24–28,266–273,299–301: аварии подготовки и исключения дают rc 2.
К-07: чисто — `--model` rc 0; `--repo .` rc 1 на 29 клетках, 5 зелёных названы в сыром выводе.
К-08: блок — мутация существующего back-потребителя выдерживает все 34 клетки.
К-09: блок — объявленный поток back с изменённым tokens не различается батареей, собственный дифференциальный вход выше.
К-10: чисто — вход probe.py:88–104,122–123,150–162,236–246: stdout/Git/файловые эффекты, а не только маркер наличия.
К-11: чисто — вход probe.py:40–62,131–163: ожидаемые policy, MANIFEST и tip фиксируются до вызова соответствующего субъекта.
К-12: чисто — `check.py` rc 0, использует jsonschema, bash -n, node --check и shellcheck.
К-13: н/п — новые секретные входы и публикация секретов предметом не объявлены.
К-14: чисто — вход probe.py:75–85,111–123,128–164: обычный запрос и парные отрицательные состояния; `--model` rc 0.
К-15: чисто — `inventory.py` rc 0: 92/92, 34/14/17/146; `check.py` rc 0: 34/14/17. Это не доказательство полноты отсутствующего первоисточника К-02.
К-16: чисто — вход contracts/234:4,77–91: рисковый класс, доверенная установка, названные остатки.
К-17: н/п — станция, продуктовая модель 188 и sourceCanon не объявлены (contracts/234:6–7).
