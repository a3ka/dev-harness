# Сдача 234 — дельта контракта v2: миграция установочных миров

База исправления и исходных замеров: `b0a43bdf2963be9ec945cf6890e8778b509df310`, контракт v2 — `7e9e583a55f1da24761608f301c58f202658dce0`. Предмет листа — разрешённая дельта v2 относительно `frozen/contracts/234/1^{commit}` и устранение блока К-01/К-15 из `origin/wip/234/critic:verdicts/critic/contracts-234-v2.md` (OBJECT — база исправления). Контракт и production этой пачкой не меняются. Машинные ряды задают ожидаемые rc для check_sdacha --run; наблюдённые исходные результаты приведены отдельно ниже. Фактические rc и секунды формальных дверей сдаёт доклад после исполнения на дереве коммита.

Исторический лист сохранён без изменения байтов: [SDACHA-impl-v4.md](SDACHA-impl-v4.md). Его замеры не выдаются за новые. Ссылка СДАЧА контракта по-прежнему указывает на этот новый SDACHA.md. Поиск SDACHA в семье фикстур и контракте до переноса обнаружил только строку СДАЧА контракта; исполняемых читателей прежнего листа по этому пути не найдено.

## Двери

- спецификация · bash scripts/check_spec_ready.sh . contracts/234-vynos-zashityh-znachenij.md · 0 · 0
- грамматика-проводки · bash scripts/check_provodka.sh --grammar . contracts/234-vynos-zashityh-znachenij.md · 0 · 0
- пре-критик · bash scripts/pre_critic.sh --repo . contracts/234-vynos-zashityh-znachenij.md · 0 · 0

Дверь check_sdacha исполняется с VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck. При исполнении рядов сама дверь выставляет SDACHA_OKRUG=1: pre_critic пропускает только обратный вызов check_sdacha, остальные ноги сохраняются. Обычный done-гейт проводки не подменяется режимом --grammar и не объявляется зелёным.

## Карта классов

- К-01 · чисто · вход: scripts/check_sdacha.sh, четыре адресных ряда Дельты и пять исходных замеров ниже; отсутствие свидетельств из FAIL исправлено в листе, парсер не ослаблен; формальная дверь не доказывает смысл замеров · - · -
- К-02 · чисто · вход: zadanie-234-arch-v2d-ready.md и git diff frozen/contracts/234/1^{commit} b0a43bdf2963be9ec945cf6890e8778b509df310 -- contracts/234-vynos-zashityh-znachenij.md; совместимость, правило регресса, граница зоны и пересечения разобраны отдельно · - · -
- К-03 · чисто · вход: раздел Совместимость и строка Граница новых путей миров 140/172/185; разрешено копирование установочных данных, не изменение CASES, ожиданий, проверок или приёмки F 140; полномочные v+1 и прежние предпосылки не отменяются · - · -
- К-04 · чисто · вход: строки ЗОНА implementer и ПЕРЕСЕЧЕНИЕ implementer для process_ekrany_140.py, red_predverie_172.py, probe.py; текущая исправительная пачка меняет только SDACHA.md в зоне architect, архив не меняется · - · -
- К-05 · чисто · вход: пункт Правило регресса содержит исполняемые команды 140/172/185 с ожидаемым rc, а пункт Правило формы сохраняет check_sdacha, pre_critic и check_provodka --grammar; допуск миграции не подменяет исполнение регресса · - · -
- К-06 · чисто · вход: исходный production-прогон process_ekrany_140.py на OBJECT b0a43bdf2963be9ec945cf6890e8778b509df310 дал rc 2 NOT_IMPLEMENTED: UNSAFE_SESSION_ROOT: physical parent outside world; ниже это отказ среды, не красная и не зелёная клетка · - · -
- К-07 · чисто · вход: в Правиле регресса явно указан общий кандидат после implementer-миграции; новые источники копируются из этого кандидата в установку реальных миров, не заменяются двойником двери · - · -
- К-08 · н/п · клетки и связи стабов в этой дельте не меняются; проза контракта не становится реестром привязок · - · -
- К-09 · н/п · новых видов конформного ввода, необязательных полей и ветвей батареи эта дельта не вводит; набор CASES явно сохраняется · - · -
- К-10 · чисто · вход: Правило регресса сохраняет полные батареи и дополняет их production-командой process_ekrany_140.py, red_predverie_172.sh и обоими режимами red_pre_judge_leak_185.sh; проверка наличия файла не заменяет их результат · - · -
- К-11 · н/п · расположение оракулов и снятие ожиданий не меняются; копирование входной конфигурации не разрешает получать ожидания из вывода субъекта · - · -
- К-12 · чисто · вход: грамматика листа берётся непосредственно из scripts/check_sdacha.sh (razbit и прямой argv), новые самописные валидаторы и shell-обёртки не добавлены · - · -
- К-13 · н/п · новые секретные входы и протоколы вывода не вводятся; лист не читает живые конфигурации или журналы станции · - · -
- К-14 · н/п · новый или изменённый запрещающий предикат отсутствует; production и проверяющий код этой пачкой не меняются · - · -
- К-15 · чисто · вход: четыре участка git diff frozen/contracts/234/1^{commit} b0a43bdf2963be9ec945cf6890e8778b509df310 -- contracts/234-vynos-zashityh-znachenij.md представлены четырьмя рядами; пять исходных команд исполнены до правки листа, rc и секунды сняты runner через date +%s, сырой вывод приведён ниже · - · -
- К-16 · чисто · вход: эта doc-пачка обычная; рисковый класс самого контракта 234 и его Модель угроз не переименованы и не сужены, разрешена только миграция входов миров · - · -
- К-17 · н/п · контракт сохраняет АРХИТЕКТУРА: н/п — станция не объявляет продуктовую модель 188; новых writers и isolationKeys нет · - · -

## Дельта

(1) `contracts/234-vynos-zashityh-znachenij.md:34–38`, раздел «Совместимость и предпосылка владельца». Было: требование полномочного v+1 140 и сохранение остальных конъюнктов без явного допуска миграции миров 140/172/185. Стало: к прежней формулировке добавлено копирование установочных источников 234 без изменения клеток, ожиданий, проверок и CASES; приёмка F 140 и обязательства 172/185 неизменны. Контекст высших frozen по сверке критика — 140/7, 172/2, 185/1; историческая ссылка 140/6 в самой строке сохранена. Исходные замеры ниже закрывают отсутствие свидетельств в FAIL, а команда ряда проверяет только форму объявления, не эффективность ещё не выполненной миграции.

- К-01 · канон/инструмент · bash scripts/check_spec_ready.sh . contracts/234-vynos-zashityh-znachenij.md · 0 · 0

(2) `contracts/234-vynos-zashityh-znachenij.md:74`, п.5 «Правило регресса». Было: из этой тройки батарей указан только `red_odin_agent_140.sh`. Стало: его команда дополнена `&& timeout 180 python3 fixtures/workshop_project/odin_agent_140/process_ekrany_140.py --repo . --evidence tmp/r0191-ci`; добавлены `bash fixtures/dver_pered_kritikom/predverie_172/red_predverie_172.sh` и `bash fixtures/workshop_project/pre_judge_leak_185/red_pre_judge_leak_185.sh --repo && bash fixtures/workshop_project/pre_judge_leak_185/red_pre_judge_leak_185.sh --stabs`. Прежние регрессы сохраняются. Ожидаемый rc 0 относится к общему кандидату после implementer-миграции; ниже измерено только исходное состояние до неё. Ряд проверяет форму критерия, не подменяет поведенческий регресс.

- К-05 · канон/инструмент · bash scripts/check_spec_ready.sh . contracts/234-vynos-zashityh-znachenij.md · 0 · 0

(3) `contracts/234-vynos-zashityh-znachenij.md:95–99`, раздел «Зоны», строка `ЗОНА implementer` и новая строка «Граница новых путей миров 140/172/185». Было: три файла сборки этих миров не входили в зону исполнителя, отдельной границы копирования не было. Стало: зона включает `fixtures/workshop_project/odin_agent_140/process_ekrany_140.py`, `fixtures/dver_pered_kritikom/predverie_172/red_predverie_172.py`, `fixtures/workshop_project/pre_judge_leak_185/probe.py`; разрешено ТОЛЬКО копирование источников собранного кандидата в установку. Для 140 нужны `harness.project.json` и `config/subject-groups.json`, для 172/185 — `config/subject-groups.json`. Клетки, ожидания, проверки и CASES менять запрещено. Ряд судит грамматику границы, содержательную сохранность проверяет reviewer.

- К-03 · граница · bash scripts/check_provodka.sh --grammar . contracts/234-vynos-zashityh-znachenij.md · 0 · 0

(4) `contracts/234-vynos-zashityh-znachenij.md:128–130`, три строки `ПЕРЕСЕЧЕНИЕ implementer`. Было: пересечения этих трёх файлов с 140/172/185 отсутствовали. Стало: отдельно объявлены `process_ekrany_140.py — 140`, `red_predverie_172.py — 172` и `probe.py — 185`, только для миграции production-мира источниками 234 в указанной границе; приёмка F и обязательства батарей сохраняются. Это отдельный участок diff, не повтор строки зоны. Ряд проверяет форму; адресный перечень сверяется с неизменным diff базы.

- К-15 · канон/инструмент · bash scripts/check_spec_ready.sh . contracts/234-vynos-zashityh-znachenij.md · 0 · 0

## Исходные замеры до миграции

Все команды этого раздела исполнены ДО правки листа на OBJECT `b0a43bdf2963be9ec945cf6890e8778b509df310`: исходное tracked-дерево чистое, production-миграция 234 не слита. cwd: `/home/harness/.local/state/dev-harness-sessions/32bcfd57/zones/dev/.omp/profiles/dev/wt/t327a3660b/m`. Сырой stdout/stderr и тайминги сохранены на время работы в `.a234d-scratch/`; скратч удаляется перед сдачей, ниже остаются дословные выдержки. Секунды — разность двух `date +%s`, rc взят из PIPESTATUS исполняемой команды, не tee.

### 140 — основная батарея

OBJECT `b0a43bdf2963be9ec945cf6890e8778b509df310`. Команда: `bash fixtures/workshop_project/odin_agent_140/red_odin_agent_140.sh`. Наблюдено rc 0, 73 секунды.

```text
CASE w20-limit-harness-tri-ok ok
CASE w21-limit-back-tri-ok ok
CASE w22-limit-back-chetyre ok
CASE r10-sh2-bez-literalov ok
KLETKI 245 KRASNYH 0
MEASURE baseline-140 rc=0 seconds=73 start=1796217475 end=1796217548
```

Для миграции: зелёная основная батарея не опровергает дельту — отдельный production-мир F проверяется следующей командой; он не доказан этим rc 0.

### 140 — production-процесс F

OBJECT `b0a43bdf2963be9ec945cf6890e8778b509df310`. Дословная команда находится в строке COMMAND ниже. Наблюдено rc 2, 1 секунда: ОТКАЗ СРЕДЫ, не красное и не зелёное. Субъект вывел только одну диагностическую строку; приведён полный трёхстрочный протокол runner без выдуманных дополнительных строк субъекта.

```text
COMMAND: timeout 180 python3 fixtures/workshop_project/odin_agent_140/process_ekrany_140.py --repo . --evidence /home/harness/.local/state/dev-harness-sessions/32bcfd57/zones/dev/.omp/profiles/dev/wt/t327a3660b/m/.a234d-scratch/evidence-140
NOT_IMPLEMENTED: UNSAFE_SESSION_ROOT: physical parent outside world: /home/harness/.local/state/dev-harness-sessions/32bcfd57/zamok -> /home/harness/.local/state/dev-harness-sessions/32bcfd57/zamok
MEASURE baseline-140-process rc=2 seconds=1 start=1796217558 end=1796217559
```

Для миграции: исход F не измерен как красный или зелёный, проверка безопасного корня не обходилась; по коду сборки установки `process_ekrany_140.py:250–255` источники `harness.project.json` и `config/subject-groups.json` не копируются, но эффект их отсутствия этим прогоном не наблюдён.

### 172 — преддверие

OBJECT `b0a43bdf2963be9ec945cf6890e8778b509df310`. Команда: `bash fixtures/dver_pered_kritikom/predverie_172/red_predverie_172.sh`. Наблюдено rc 1, 6 секунд.

```text
published KRASNO (rc=1)
prepare_no_state ok (rc=1)
missing_origin ok (rc=1)
published ok (rc=0)
STAB prefer_local caught on leak_reject with local fake
STAB ignore_leak_rc caught on leak_reject with local fake
MEASURE baseline-172 rc=1 seconds=6 start=1796217568 end=1796217574
```

Для миграции: красна production-клетка `published`, контроль модели `published` зелён; подробный stderr этой клетки батарея не печатает (`red_predverie_172.py:235–238`), поэтому `GROUP_CONFIG_INVALID` здесь не выдаётся за наблюдённый диагноз. По коду `setup:37–43` установленный замок копируется без `config/subject-groups.json`; [INFERENCE] это согласуется с необходимостью миграции установки, но сам прогон доказывает только показанный отказ `published` rc 1.

### 185 — production --repo

OBJECT `b0a43bdf2963be9ec945cf6890e8778b509df310`. Команда: `bash fixtures/workshop_project/pre_judge_leak_185/red_pre_judge_leak_185.sh --repo`. Наблюдено rc 1, 2 секунды.

```text
185 clean KRASNO rc=1 stdout='' stderr='ОТКАЗ: OBJECT_NE_KANONICHEN\nresolver предмета отверг носитель: ОТКАЗ: GROUP_CONFIG_INVALID\n'
185 dirty ZELENO rc=1 stdout='' stderr='ОТКАЗ: основной чекаут загрязнён: tracked.txt\nОТКАЗ: CHECK_NO_LEAK_KRASEN\nscripts/check_no_leak.sh --check /tmp/pre-judge-185-s_v6j9hc/project вернул rc=1\n'
185 local_fake ZELENO rc=1 stdout='' stderr='ОТКАЗ: основной чекаут загрязнён: tracked.txt, scripts/check_no_leak.sh\nОТКАЗ: CHECK_NO_LEAK_KRASEN\nscripts/check_no_leak.sh --check /tmp/pre-judge-185-53_jjnzh/project вернул rc=1\n'
185 missing_harness ZELENO rc=2 stdout='' stderr='NOT_IMPLEMENTED: нет детектора утечки харнесса: scripts/check_no_leak.sh\n'
185 missing_harness_local_fake ZELENO rc=2 stdout='' stderr='NOT_IMPLEMENTED: нет детектора утечки харнесса: scripts/check_no_leak.sh\n'
MEASURE baseline-185-repo rc=1 seconds=2 start=1796217578 end=1796217580
```

Для миграции: честная `clean` достигает другого отказа `OBJECT_NE_KANONICHEN`/`GROUP_CONFIG_INVALID`; сборка установки в `probe.py:48–53` не копирует `config/subject-groups.json`, поэтому этот результат не доказывает дефект leak-detector и требует миграции мира, а не ослабления ожидаемого rc.

### 185 — --stabs

OBJECT `b0a43bdf2963be9ec945cf6890e8778b509df310`. Команда: `bash fixtures/workshop_project/pre_judge_leak_185/red_pre_judge_leak_185.sh --stabs`. Наблюдено rc 0, 4 секунды.

```text
185 mutant_no_call KRASNO rc=1 stdout='' stderr='ОТКАЗ: OBJECT_NE_KANONICHEN\nresolver предмета отверг носитель: ОТКАЗ: GROUP_CONFIG_INVALID\n'
185 STAB no_call caught
185 mutant_ignore_rc KRASNO rc=1 stdout='' stderr='ОТКАЗ: OBJECT_NE_KANONICHEN\nresolver предмета отверг носитель: ОТКАЗ: GROUP_CONFIG_INVALID\n'
185 STAB ignore_rc caught
185 control_missing_as_green ZELENO rc=2 stdout='' stderr='NOT_IMPLEMENTED: нет детектора утечки харнесса: scripts/check_no_leak.sh\n'
185 mutant_missing_as_green KRASNO rc=0 stdout='OBJECT=e994ef2abbd7c3286d826820d29c95365b748368\nSOSTOJANIE=/tmp/pre-judge-185-tgc84ifc/state\n' stderr=''
185 STAB fallback_to_local caught
MEASURE baseline-185-stabs rc=0 seconds=4 start=1796217585 end=1796217589
```

Для миграции: общий rc 0 не опровергает дельту — часть мутантов достигает другого отказа `GROUP_CONFIG_INVALID`, а не целевого эффекта детектора; после копирования источника нужны прежние клетки и проверка настоящего различения.

По сравнению с замерами критика исходные rc и названные клетки совпали: 140 rc 0; F rc 2 `UNSAFE_SESSION_ROOT`; 172 rc 1 `published`; 185 --repo rc 1 `clean` с `OBJECT_NE_KANONICHEN`/`GROUP_CONFIG_INVALID`; 185 --stabs rc 0 с тем же побочным отказом части мутантов. Отличаются временные пути, evidence и OBJECT временного мира 185; секунды здесь свои, критик их не сообщил. Мигрированный кандидат не предъявлен.

## Граница сдачи

Не проверяются этой пачкой: production-миграция миров 140/172/185 и регресс после неё, успешный production-процесс F (его исходный запуск отказал по среде), model/stabs всей семьи 234, общий CI, полномочные v+1 смежных предметов, freeze/done, платный critic и живое состояние станции. Исходные пять команд выше действительно исполнены и не исключаются этой границей. Здесь нет нового вердикта критика и нет основания приписывать старой реализации новые зелёные результаты.

Остаток сохранности проверок, ловец reviewer: запрет изменения клеток, ожиданий, проверок и CASES требует содержательного сравнения трёх diff с базой, а не команды, которая сама различает нарушение. Критик удалил вход `dirty` только из списка --repo пробы 185, и --stabs остался rc 0; это свидетельство критика, не повторённая этой пачкой мутация. Reviewer отдельно проверяет сохранность входов и настоящую поимку старых мутантов, а не побочный отказ `GROUP_CONFIG_INVALID`. Обязательство не ослаблено, контракт и фикстуры не исправляются.

Остаток переноса исторического листа, ловец reviewer: по свидетельству критика `git diff -M --stat` для `SDACHA.md → SDACHA-impl-v4.md` rename не показывает, а выводит два изменённых пути. Blob архива `a57c5c897ff114692f3894c99fe962b960a06dd2` совпадает с заданным; несовпадение эвристики rename не доказывает потерю байтов. В этой исправительной пачке архив не меняется.

Наблюдение процесса для main, без записи общего А-журнала в wip: исторический scoped-лист реализации оказался активной целью СДАЧА нового контракта и заблокировал формальную дверь до разбора предмета. Причина закрывается отделением побайтного архива от машинного листа текущей дельты; грамматика берётся из действующей двери, а не из свободной формы прежнего отчёта.
