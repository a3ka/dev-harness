# СДАЧА 236 — В+Б+Д, Г только для накопленного

Основание: 6a7479b6d918ac2fb58efba20168ba3c0814e482 и переданный выбор m3101 п.2. Production, реестр CI, чужие frozen и семья 223 не изменяются. Исполняемый контроль разворачивает scripts/.githooks из Git-объекта source.json:base, затем применяет модель только в одноразовой копии. Поэтому после реализации новый production не становится источником старого эталона и его якорей.

B = bash fixtures/workshop_project/okna_istorii_236/red_okna_istorii_236.sh. Текущий режим сдачи — после реализации Impl236v (afce2e829): --repo . ожидает rc 0; red-before сохранён ниже только как историческое измерение на названной базе. Таблица дверей декларирует ожидаемые rc; check_sdacha --run сравнивает их с настоящими rc. До вызова листа задаются VALIDATE_STD_SHELLCHECK=/tmp/dev-harness-verify/sc/shellcheck-v0.11.0/shellcheck, VALIDATE_STD_PYTHON=/usr/bin/python3, SDACHA_TIMEOUT_SEK=1200, SDACHA_BUDZHET_SEK=3000.

## Измерения исходной авторской пачки (исторические)

B --repo .: rc 1, КЛЕТКИ 50 КРАСНЫХ 30, 18.09 с. Отсутствие delivery_window/delivery_import явно отмечено ПРЕДМЕТ_НЕ_РЕАЛИЗОВАН и не засчитывается адресным мутантом. Production не менялся; две новые клетки зависимости шва ожидают отказ, не выдают его за реализованный импорт.

B --stabs: rc 0, честный контроль 50/0, МУТАЦИИ 20 ЖИВЫХ 0, 45.80 с. Каталог и независимый AST-счёт: 50 клеток, 20 мутаций, 44 адресные связи; все прежние 13 мутаций/22 связи сохранены. Новые диагностические мутации отдельно удаляют ref, полный SHA (оставляя 12 символов), author, committer либо все значения; каждая красит split, split-tag и stale-tracking. disabled-import красит import/owner-path, оба charter/owner-path и zones full/incr; bypass-charter-import красит charter/seam-fast и charter/seam-oracle. Контроли на тех же носителях зелёные. Честная эквивалентная диагностика с обратным порядком полей также даёт 3/0.

B --regression: rc 0, существующая батарея 224, 100 клеток, 0 красных, 199.26 с. Настоящие done-связи и их оракул не изменены.

context.py и context.py --live: rc 0; источники 131, декларации 129. source.json хранит все прочитанные frozen ЗОНА-строки семи production-путей, включая совпадающих авторов; декларации также несут необходимые чужие CI/семейные зоны. Удалённая строка собственного контракта не восстанавливается из stdout субъекта.

Syntax, Catalog, Precision, Spec, Provodka, Source(done): rc 0. Source(done) без sourceCanon является штатным пропуском, не содержательной зелёной сверкой источников. Ранний отказ обычной проводки из-за отсутствующей границы раздела устранён отдельным заголовком «Предпосылки»; guard-каналы не изменены. Полярность и ожидания предметных клеток от этой правки не менялись.

Первый check_sdacha: rc 1 только на строке Precritic; непосредственный scoped pre_critic: rc 1, predposylki-otsutstvuyut. Причина — поле 122 требует отдельного маркера и непустого тела, а не однострочного абзаца. Раздел предпосылок переписан целиком по грамматике check_predposylki; предмет, зоны и ожидания батареи не менялись.

Следующий scoped pre_critic прошёл предпосылки (settings=3), но отказал потолками: при замене черновика был пропущен обязательный раздел «Незаполненные требования:». Раздел с телом «нет» восстановлен; речь о полноте спецификации, не о выполненной production-реализации.

Исправительный кандидат: check_sdacha --run rc 0 (11 дверей, 17/17 классов, 4 дельты), 204.63 с; отдельный pre_critic rc 0, 209.51 с. Catalog/Syntax/Model и остальные двери листа дали заявленные rc; pinned shellcheck и Python заданы как выше. Первый запуск исправительного листа отказал rc 1 на грамматике команды python3 -B; дельта использует исполняемый путь critic_attacks.py без неподдерживаемого префикса. Все тяжёлые команды исполнялись в tmp/verify236-c (git clone --no-hardlinks, отдельная .git), TMPDIR=../verify236-env вне клона; одноразовые каталоги удаляются после сдачи.

## Двери

- Syntax · bash fixtures/workshop_project/okna_istorii_236/red_okna_istorii_236.sh --sintaksis · 0 · 0
- Catalog · bash fixtures/workshop_project/okna_istorii_236/red_okna_istorii_236.sh --catalog · 0 · 0
- Model · bash fixtures/workshop_project/okna_istorii_236/red_okna_istorii_236.sh --model · 0 · 0
- Mutations · bash fixtures/workshop_project/okna_istorii_236/red_okna_istorii_236.sh --stabs · 0 · 0
- Posle-Adv236 · bash fixtures/workshop_project/okna_istorii_236/red_okna_istorii_236.sh --repo . · 0 · 0
- Context · fixtures/workshop_project/okna_istorii_236/context.py · 0 · 0
- Precision · bash scripts/check_precision_gate.sh . contracts/236-okna-istorii.md · 0 · 0
- Spec · bash scripts/check_spec_ready.sh . contracts/236-okna-istorii.md · 0 · 0
- Provodka · bash scripts/check_provodka.sh . contracts/236-okna-istorii.md · 0 · 0
- Source · bash scripts/check_project_sources.sh --repo . --contract contracts/236-okna-istorii.md --stage done · 0 · 0
- Precritic · bash scripts/pre_critic.sh --repo . contracts/236-okna-istorii.md · 0 · 0

## Карта классов

- К-01 · чисто · вход: исполняемые двери этого листа, grammar 038, штатные precision/spec/source и pinned shellcheck · - · -
- К-02 · чисто · вход: m3101 п.2, Н-470, полностью прочитанный черновик 6a7479b6d, выбранная комбинация в контракте · - · -
- К-03 · чисто · вход: 062/195 — долг поставки; 016/021/207 — ranges и СПАСЕНО сохранены; 167 не расширен; 201/224/231 и публикация 210 сохранены · - · -
- К-04 · чисто · вход: точные ЗОНА-строки, source.json tagObject/blob/zoneLines, CI только orchestrator; запись только contracts/236 и семье · - · -
- К-05 · чисто · вход: --repo/--model/--stabs/--catalog/--sintaksis/--regression, context, двери формы — все критерии имеют команду и rc · - · -
- К-06 · чисто · вход: suite отказывает rc 2 на сбое среды/якоря; отдельные заранее сконструированные missing-basis клетки проверяют свой DELIVERY_BASIS_INVALID · - · -
- К-07 · чисто · вход: model 60/0; check_charter обоих режимов вызывает общий delivery_import из lib_zones; cache/charter-a-b-a судит один процесс и разные ROOT · - · -
- К-08 · чисто · вход: MUTATIONS/integration.LINKS и CONTROLS в probe.py, каждая связь проверена по отдельности, живых мутаций 0 · - · -
- К-09 · чисто · вход: owner/GitHub и обычный ленд; чужой номер/версия; боковая работа; edit-revert; ветка/tag; live/ours/reversed/stale merge; full/incr/oracle · - · -
- К-10 · чисто · вход: точные множества SHA, NUL-терминатор, stdout/stderr и rc; ref/полный commit SHA/author/committer сняты до hook, каждое значение матчится отдельно с границами токена; HEAD/refs неизменны · - · -
- К-11 · чисто · вход: ожидаемые SHA и снимки сняты в память до вызова; MODEL_BASE читается до кандидата; ни один кандидат не пишет источник ожиданий · - · -
- К-12 · чисто · вход: разбор разрешений настоящим razreshil, граф/дерево настоящим Git, форматы bash/Python штатными parser/shellcheck, done существующим suite 224 · - · -
- К-13 · н/п · новых credentials, сети API и проверки секретов нет; ls-remote работает с настоящим локальным bare-origin тестового мира · - · -
- К-14 · чисто · вход: CONTROLS выполняется на каждом мутанте; empty-window, owner/GitHub, поздний main, copied-sanctions merge и declared-overlap зелены · - · -
- К-15 · чисто · вход: --catalog: 60/25/49 (runtime и независимый AST); context: 131/129; исторические измерения выше помечены отдельно · - · -
- К-16 · чисто · вход: рисковый класс, ограниченный owner-импорт, Г только накопленное, отдельные cognitive-only остатки каждого механизма · - · -
- К-17 · н/п · продуктовая модель 188 и её операции/writers/scope_id не объявлены; изменяется процесс станции · - · -

## Исправление Crit236

ПРЕДЫДУЩИЙ ВЕРДИКТ: verdicts/critic/contracts-236-v1.md

Оба обхода воспроизведены ДО правки командой python3 -B fixtures/workshop_project/okna_istorii_236/critic_attacks.py --baseline (rc 0): identity-only принята старой батареей 48/0; отключение delivery_import принято пятью charter-клетками 5/0. Скрипт извлекает исходную семью именно из 7e75eb709, а не реконструирует её дефекты.

ПОСЛЕ та же команда без --baseline: rc 0 означает точное совпадение ожидаемых красных, не зелёный результат атакованной модели. identity-only → push/split, push/split-tag, push/stale-tracking красные (сырой rc hook 1); отключённый импорт → charter/owner-path и charter/owner-path-oracle красные (сырой rc CLI 1). Отрицательные owner-new-local/owner-offmain остаются зелёными по Н-39: отказ при отключённом импорте на них честен.

Б-1 закрыт клеткой: стандартного валидатора произвольной диагностики CLI нет; снятие/граница ослабили бы В1. Оракул — значения настоящего Git до субъекта, не маркер и не повторное чтение диска. Полное самостоятельное значение author обязательно: суффикс implementer внутри ref его не заменяет. Мутации отсутствующего поля и укороченного SHA красны; честная эквивалентная перестановка полей зелена.

Б-2 закрыт каноническим общим швом модели и клетками зависимости: прямой вызов эталона заменён delivery_import. Клетка зависимости необходима для свидетельства происхождения результата, которого один положительный rc не даёт; статический маркер не используется. Мутация прямого обхода красит оба режима; обычный полномочный импорт на том же мутанте остаётся зелёным. Смысл обязательств и риск не сужены.

Во время исправления локальный первый прогон модели обнаружил неверное имя переменной ref (нужно lref), первый прогон новых стабов — совпадение author с суффиксом ref при подстрочной сверке. Оба дефекта исправлены до сдачи; итоговые измерения выше относятся к исправленному кандидату.

## Дельта

- К-06 · клетка · fixtures/workshop_project/okna_istorii_236/critic_attacks.py · 0 · 0
- К-07 · канон/инструмент · fixtures/workshop_project/okna_istorii_236/critic_attacks.py · 0 · 0
- К-08 · клетка · bash fixtures/workshop_project/okna_istorii_236/red_okna_istorii_236.sh --stabs · 0 · 0
- К-10 · клетка · bash fixtures/workshop_project/okna_istorii_236/red_okna_istorii_236.sh --stabs · 0 · 0

## Заявка CI для orchestrator

Чужие шаги не меняются. Полный замер и запись registry/ci-zamery.tsv выполняет orchestrator после реализации, когда --repo обязан дать rc 0. Запрашиваемый вес 132 — резерв вдвое больше округлённых вверх отдельных измерений --repo (27) и --stabs (39), не выданный за фактическую длительность CI. Регресс 224 уже отдельный существующий CI-потребитель; в новый шаг повторно не включается. Bootstrap pinned shellcheck взят из шага 231; trap убирает свой scratch также при отказе.

```tsv
step	check:okna-istorii-236-family-selftest	132	bash fixtures/workshop_project/okna_istorii_236/red_okna_istorii_236.sh --catalog && SC=$(mktemp -d) && trap 'rm -rf "$SC"' EXIT && curl -fsSL https://github.com/koalaman/shellcheck/releases/download/v0.11.0/shellcheck-v0.11.0.linux.x86_64.tar.gz | tar -xz -C "$SC" && VALIDATE_STD_SHELLCHECK="$SC/shellcheck-v0.11.0/shellcheck" VALIDATE_STD_PYTHON="$(command -v python3)" bash fixtures/workshop_project/okna_istorii_236/red_okna_istorii_236.sh --sintaksis && bash fixtures/workshop_project/okna_istorii_236/red_okna_istorii_236.sh --repo . && bash fixtures/workshop_project/okna_istorii_236/red_okna_istorii_236.sh --model && bash fixtures/workshop_project/okna_istorii_236/red_okna_istorii_236.sh --stabs && fixtures/workshop_project/okna_istorii_236/context.py
```

## Остаток и рефлексия исходной авторской пачки (исторические)

Открыта именно реализация после critic/freeze, CI-проводка orchestrator и отдельный ремонт 223; не скрытая недоделка production этой авторской пачки. Реальные owner-перечни ремонта Г этой сдачей не выдаются.

Кандидат наблюдения для main-журнала, без номера и записи в wip: модель, строящаяся патчами поверх живого кандидата, после реализации теряет собственные якоря. Цена предотвращённого дефекта здесь — фиксация единственного source.json:base и разворачивание оригинальных scripts/.githooks из Git перед моделью; класс — конструкция контроля. Эта фиксация не замораживает live-ловца нового предмета. Запись в общий NABLIUDENIA_ARCHITECT.md возможна только из main; файл вне зоны не правился.

Рефлексия исправления для main-журнала (без номера, журнал вне зоны): при сверке нескольких значений диагностики одно значение может уже присутствовать внутри другого (роль implementer в ref). Цена здесь — один локальный прогон стаба; класс — конструкция оракула; закрыто полным токеном и адресным identity-no-author, а не добавлением нового обещания в контракт.

## Исправление батареи после Adv236, К-01/К-02

Кандидат production: 7048b4732ebf2e057377e3a3f9c1a09d43404013; production и frozen-контракт не изменяются этой пачкой. Добавлены отдельные cache-клетки одного shell-процесса: A с owner-поставкой, B с тем же доступным DAG, но живым main до поставки, U без origin, T с тем же MAIN, что A, но другим ROOT. Tracking-ref всех корней намеренно одинаков: он не источник полномочия.

Ожидания rc, числа обращений и HEAD/refs фиксируются в памяти до субъекта. Обёртка shell-функции git только пишет факт ls-remote в журнал и без изменения аргументов вызывает command git; все миры, origin и вычисления Git настоящие. У repeat/many-pairs ожидается один ls-remote, у A/T — по одному для каждого ROOT даже при равных SHA. На A→B→A повторный ls-remote при возвращении к A разрешён: батарея допускает и keyed single-slot, и многокорневой кеш. Razreshil проверяется тем же способом, не отдельным CLI-процессом на каждый ROOT.

Историческое красное ДО реализации, на production 7048b4732: --repo rc 1, КЛЕТКИ 60 КРАСНЫХ 7; все прежние клетки зелёные. Поимённо красны cache/k01-a-b, cache/k02-success-unavailable-success, cache/k02-failure-success, cache/reverse-b-a, cache/return-a-b-a, cache/same-main-two-roots, cache/charter-a-b-a. Зелёные соседи — cache/repeat-a-a, cache/many-pairs, cache/charter-repeat. Прежняя строка Red-do-Adv236 с ожиданием 1 · 1 относилась только к этому дереву, не к текущему кандидату.

Сырой вывод новых красных:

```text
cache/k01-a-b КРАСНЫЙ СЫРОЙ_RC 0
ВЫХОД b'STEP 0 RC 0\nSTEP 1 RC 0\n' b''
cache/k02-success-unavailable-success КРАСНЫЙ СЫРОЙ_RC 0
ВЫХОД b'STEP 0 RC 0\nSTEP 1 RC 0\nSTEP 2 RC 0\n' b''
cache/k02-failure-success КРАСНЫЙ СЫРОЙ_RC 0
ВЫХОД b'STEP 0 RC 1\nSTEP 1 RC 1\n' b''
cache/reverse-b-a КРАСНЫЙ СЫРОЙ_RC 0
ВЫХОД b'STEP 0 RC 1\nSTEP 1 RC 1\n' b''
cache/return-a-b-a КРАСНЫЙ СЫРОЙ_RC 0
ВЫХОД b'STEP 0 RC 0\nSTEP 1 RC 0\nSTEP 2 RC 0\n' b''
cache/same-main-two-roots КРАСНЫЙ СЫРОЙ_RC 0
ВЫХОД b'STEP 0 RC 0\nSTEP 1 RC 0\nFETCH A 1\nFETCH T 0\n' b''
cache/charter-a-b-a КРАСНЫЙ СЫРОЙ_RC 0
ВЫХОД b'STEP 0 RC 0\nSTEP 1 RC 0\nSTEP 2 RC 0\n' b''
КЛЕТКИ 60 КРАСНЫХ 7
```

Честный контроль --model rc 0 (60/0). --stabs rc 0: МУТАЦИИ 25 ЖИВЫХ 0; перед каждым адресным предъявлением отдельно выполняется зелёный контроль мутанта. --catalog rc 0: АСТ_КЛЕТКИ 60 АСТ_МУТАЦИИ 25 АСТ_СВЯЗИ 49, runtime совпадает. --sintaksis с pinned shellcheck rc 0; context.py rc 0: ИСТОЧНИКИ 131 ДЕКЛАРАЦИИ 129.

Новые привязки LINK определены в probe.py, не в frozen-контракте. Эталон reference.cache_shell использует отдельный keyed кеш shell-состояния; независимый Python-оракул DAG не меняет своего смысла. Мутация без кеша поймана адресной счётной клеткой (FETCH A 6 вместо 1), не оставлена только общему call-budget.

Историческая передача реализации после Architect236g: привязать delivery_main_cached к ROOT для MAIN и DELIVERY_MAIN_RC, не передавать старый MAIN при смене ROOT; сохранить rc 2 неизвестного основания, вызов без подстановки и батч delivery_import_prepare. Impl236v (afce2e829) реализовал исправление; строка Posle-Adv236 теперь ожидает rc 0 по фактическому зелёному --repo, измеренному ниже.

Рефлексия для общего main-журнала (без номера, журнал вне зоны): кеш, проверенный только одиночными CLI-процессами, не наблюдается как состояние общего библиотечного процесса. Класс — конструкция батареи; цена — пропуск кеша без ROOT до adversary; закрыто последовательностями нескольких настоящих корней в одном shell и отдельным счётчиком честного повторного обращения. Нового обязательства в контракт не добавлено.

## Сдача Architect236g и регресс на 7048b4732

check_sdacha --run с указанными выше pinned tools и бюджетами: rc 0, «СДАЧА: лист зелёный (двери=11 карта=17/17 дельта=4)», 370.49 с. Путь контракта передаётся по штатной грамматике двери относительно ROOT; абсолютный аргумент контракта дверь конкатенирует с ROOT и возвращает NOT_IMPLEMENTED rc 2 (первый запуск, не результат предмета).

Регресс выполнен последовательно в отдельном сетевом клоне ssh://git@github.com/a3ka/dev-harness.git с detached HEAD 7048b4732ebf2e057377e3a3f9c1a09d43404013; рабочий production не редактировался. Клон находился внутри собственного tmp изолированной копии (не вне разрешённого дерева), после прогона удалён. Результаты команд:

```text
bash fixtures/check_zones/red_predel_git_vyzovov.sh -> rc 0
toy LOW:  K=12 M=60 L=5 -> 133 коммитов judged, git-вызовов=154 (нарушение поймано)
toy HIGH: K=12 M=60 L=35 -> 493 коммитов judged, git-вызовов=154 (нарушение поймано)
дифференциал: C_high(154) - C_low(154) = 0 - граница S = 15 (Δ на окно = 30, Δ>=2S держится: 30>=30)
ПРЕДЕЛ ДЕРЖИТСЯ: LOW=154<=452 (грубо) И дифференциал 0<=15 (решающе)

bash fixtures/check_consumers/krasnye_062.sh -> rc 0
062: честных клеток 8, зелёных 8, красных: нет
062: стабов 6, поймано 6, ускользнуло: нет
062: диффпроб стабов без ручки 6, зелёных 6, провал: нет
итог 062: rc=0

bash fixtures/workshop_project/arch_door_profile_key_226/red_arch_door_profile_key_226.sh --repo <клон> -> rc 0
KLETKI 954 KRASNYH 0 SVJAZI 0 ZHIVYH 0

bash fixtures/workshop_project/svezhest_verdikta_done_224/red_svezhest_verdikta_done_224.sh --repo <клон> -> rc 0
KLETKI 100 KRASNYH 0

bash scripts/verify_antiplacebo.sh <клон> --scope check_zones -> rc 0
барьеров: 1 · фикстур: 42 · предъявлено красным повторным прогоном: 42

bash scripts/verify_antiplacebo.sh <клон> --scope check_charter -> rc 0
барьеров: 1 · фикстур: 13 · предъявлено красным повторным прогоном: 13
```

## После реализации Impl236v — измерение Architect236h

База кандидата: 7048b4732 + 8d76cc24b + afce2e829. Одноразовый сетевой клон ssh://git@github.com/a3ka/dev-harness.git с отдельной .git; оба коммита перенесены Git bundle без локального clone/fetch и без переподписывания. Все двери запускались последовательно; pinned shellcheck/Python и бюджеты — как в начале листа. Production, клетки, мутации и frozen-контракт этой правкой листа не изменены.

```text
bash fixtures/workshop_project/okna_istorii_236/red_okna_istorii_236.sh --repo . -> rc 0
cache/charter-repeat ЗЕЛЁНЫЙ СЫРОЙ_RC 0
КЛЕТКИ 60 КРАСНЫХ 0
real 13.99

bash fixtures/workshop_project/okna_istorii_236/red_okna_istorii_236.sh --model -> rc 0
cache/charter-repeat ЗЕЛЁНЫЙ СЫРОЙ_RC 0
КЛЕТКИ 60 КРАСНЫХ 0
real 18.82

bash fixtures/workshop_project/okna_istorii_236/red_okna_istorii_236.sh --stabs -> rc 0
LINK bypass-charter-import charter/seam-fast charter/seam-oracle
МУТАЦИИ 25 ЖИВЫХ 0
real 40.49

bash fixtures/workshop_project/okna_istorii_236/red_okna_istorii_236.sh --catalog -> rc 0
АСТ_КЛЕТКИ 60 АСТ_МУТАЦИИ 25 АСТ_СВЯЗИ 49
КЛЕТКИ 60 МУТАЦИИ 25 СВЯЗИ 49
real 0.04

bash fixtures/workshop_project/okna_istorii_236/red_okna_istorii_236.sh --sintaksis -> rc 0
real 0.05
```

Рефлексия Architect236h для main-журнала (без номера, журнал вне зоны): исполняемая строка red-before после реализации становится ложным ожиданием листа. Закрыто разделением исторического замера с точной базой и текущей двери Posle-Adv236; нового обязательства и новой клетки нет.
