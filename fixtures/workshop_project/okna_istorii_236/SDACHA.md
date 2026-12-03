# СДАЧА 236 — В+Б+Д, Г только для накопленного

Основание: 6a7479b6d918ac2fb58efba20168ba3c0814e482 и переданный выбор m3101 п.2. Production, реестр CI, чужие frozen и семья 223 не изменяются. Исполняемый контроль разворачивает scripts/.githooks из Git-объекта source.json:base, затем применяет модель только в одноразовой копии. Поэтому после реализации новый production не становится источником старого эталона и его якорей.

B = bash fixtures/workshop_project/okna_istorii_236/red_okna_istorii_236.sh. Текущая сдача Architect236j — ПОСЛЕ ремонта К-06: production a9b04a6873ad72481c464126ce9503d97aac5d43, --repo . даёт rc 0 (70 клеток, 0 красных). Измерения Architect236i и прежних пачек ниже исторические; текущий результат приведён в разделе Architect236j. До вызова листа задаются VALIDATE_STD_SHELLCHECK=/tmp/dev-harness-verify/sc/shellcheck-v0.11.0/shellcheck, VALIDATE_STD_PYTHON=/usr/bin/python3, SDACHA_TIMEOUT_SEK=1200, SDACHA_BUDZHET_SEK=3000.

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
- К-07 · чисто · вход: model 70/0; check_charter обоих режимов вызывает общий delivery_import из lib_zones; cache/charter-a-b-a судит один процесс и разные ROOT; commit-cold-a/b — честные контроли каждого нового стаба · - · -
- К-08 · чисто · вход: MUTATIONS/integration.LINKS и CONTROLS в probe.py, каждая связь проверена по отдельности, живых мутаций 0 · - · -
- К-09 · чисто · вход: owner/GitHub и обычный ленд; чужой номер/версия; боковая работа; edit-revert; ветка/tag; live/ours/reversed/stale merge; full/incr/oracle · - · -
- К-10 · чисто · вход: точные множества SHA, NUL-терминатор, stdout/stderr и rc; ref/полный commit SHA/author/committer сняты до hook, каждое значение матчится отдельно с границами токена; HEAD/refs неизменны · - · -
- К-11 · чисто · вход: ожидаемые SHA и снимки сняты в память до вызова; MODEL_BASE читается до кандидата; ни один кандидат не пишет источник ожиданий · - · -
- К-12 · чисто · вход: разбор разрешений настоящим razreshil, граф/дерево настоящим Git, форматы bash/Python штатными parser/shellcheck, done существующим suite 224 · - · -
- К-13 · н/п · новых credentials, сети API и проверки секретов нет; ls-remote работает с настоящим локальным bare-origin тестового мира · - · -
- К-14 · чисто · вход: CONTROLS выполняется на каждом мутанте; empty-window, owner/GitHub, поздний main, copied-sanctions merge и declared-overlap зелены · - · -
- К-15 · чисто · вход: --catalog: 70/30/59 (runtime и независимый AST); context: прежнее измерение 131/129; исторические измерения выше помечены отдельно · - · -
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

## Историческое: после реализации Impl236v — измерение Architect236h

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

## Историческое: Architect236i — К-06, ДО ремонта разрешимости ROOT+C

Основание — verdicts/arbitration/contracts-236-b1.md, разделы «Решение (а)», пять пунктов узкой проверки и «Решение (б)»; первичные вердикты Adv236/Adv236f прочитаны из wip/236/adversary-v1 и wip/236/adversary-d. База ветки wip/236/n5/architect удостоверена до переключения: fc0c9bff828ce82b37082bb3c82f674e7879c3ff. Production, frozen-контракт и чужие семьи этой пачкой не меняются.

### Существующее и граница доказательства

integration.execute_cache уже проверяет MAIN/rc в одном процессе, но все его A/B/U/T разделяют разрешимый DAG. Эти клетки, повтор A, many-pairs и их предел ls-remote сохранены. Новые клетки идут через настоящие delivery_import/delivery_commits_resolve из scripts/lib_zones.sh; модель остаётся независимым контролем из source.json:base с reference.commit_cache_shell, а не исправлением production.

Обещание — изоляция разрешимости полного C по ROOT у читателя и обоих писателей, с сохранением батча и rc Б1/Б5. Наблюдение — точные rc/stdout/stderr каждого шага и журнал настоящих Git-вызовов. Frozen-обязательства Б1/Б5 и Н-126 не меняются. Git удостоверяет C=HEAD A, MA/MB и матрицу наличия C/HEAD B до source субъекта; B создаётся git init, не клоном A. Ожидания и снимки HEAD/refs остаются в памяти Python. Каждый case запускает новый bash; внутри case кеш не очищается.

Обёртка git передаёт аргументы настоящему command git неизменными. Она считает cat-file --batch-check и Git-вызовы из стека delivery_commit_ok, с номером шага и ROOT; проверка MAIN в delivery_supplies не выдаётся за точечную проверку C. Это адресный счётчик существующих швов, не замена Git. Подготовленный ROOT не должен иметь точечных Git-вызовов даже после обращения к другому ROOT; на resolve приходится один cat-file независимо от наличия SHA.

### Новые клетки и контрольные дефекты

Во всех import используется несанкционированный путь x. В столбце rc перечислены последовательные операции; resolve отделён точкой с запятой.

| Клетка | Ожидание честного контроля | Наблюдаемое свойство |
| --- | --- | --- |
| cache/commit-cold-a | 1 | C разрешим в A; stdout/stderr пусты |
| cache/commit-cold-b | 2 | C отсутствует в B; stdout пуст, DELIVERY_BASIS_INVALID с полным C |
| cache/commit-point-a-b-a | 1,2,1 | положительный точечный прогрев не переносится в B |
| cache/commit-point-b-a-b | 2,1,2 | отрицательный точечный прогрев не переносится в A |
| cache/commit-batch-a-b-a | 0;2,1,1 | resolve A, затем B/A/A; подготовленный A без точечного Git |
| cache/commit-batch-b-a-b | 0;1,2,2 | resolve B с missing даёт 0, затем A/B/B; подготовленный B без точечного Git |
| cache/commit-repeat-a | 1,1,1 | повтор разрешимого ROOT+C — одна точечная проверка |
| cache/commit-repeat-b | 2,2,2 | повтор неразрешимого ROOT+C — одна точечная проверка |
| cache/commit-point-two-commits | 1,2,1 | один ROOT, разные полные C; ключ только ROOT недостаточен |
| cache/commit-batch-two-commits | 0;1,2,1 | файл C и отсутствующий HEAD B: один cat-file, без точечного Git |

Привязки Н-39 определены MUTATIONS/CONTROLS в probe.py. Каждый новый стаб имеет зелёные холодные контроли commit-cold-a и commit-cold-b; честная модель проходит все перечисленные клетки.

| Стаб | Дефект ключа/писателя | Собственные красные клетки |
| --- | --- | --- |
| commit-point-c-only | читатель и точечный писатель только C, batch ROOT+C | commit-point-a-b-a, commit-point-b-a-b |
| commit-batch-c-only | читатель/точечный ROOT+C, batch только C | commit-batch-a-b-a, commit-batch-b-a-b (лишний точечный Git) |
| commit-all-c-only | читатель и оба писателя только C | commit-batch-a-b-a, commit-batch-b-a-b (чужой rc) |
| commit-no-cache | чтение кеша отключено, per-pair Git | commit-repeat-a, commit-batch-a-b-a |
| commit-root-only | читатель и оба писателя только ROOT, C игнорируется | commit-point-two-commits, commit-batch-two-commits |

### Фактическое измерение ДО

Все команды выполнены последовательно в собственной изолированной копии; TMPDIR внутри .a236i-scratch, временные миры семьи — её штатный tmp/. Production на базе fc0c9bff8 не исправлялся.

| Команда | rc | Наблюдение |
| --- | --- | --- |
| B --repo . | 1 | КЛЕТКИ 70 КРАСНЫХ 4; все прежние 60 зелёные |
| B --model | 0 | КЛЕТКИ 70 КРАСНЫХ 0 |
| B --stabs | 0 | МУТАЦИИ 30 ЖИВЫХ 0; все адресные связи красны, контроли зелёные |
| B --catalog | 0 | АСТ_КЛЕТКИ 70 АСТ_МУТАЦИИ 30 АСТ_СВЯЗИ 59; runtime совпадает |
| B --sintaksis с pinned shellcheck/Python | 0 | штатные AST/bash -n/shellcheck |
| bash fixtures/check_zones/red_predel_git_vyzovov.sh | 0 | LOW=154, HIGH=154, дифференциал 0 <= 15; нарушение поймано в обоих мирах |
| bash fixtures/check_consumers/krasnye_062.sh | 0 | честных 8/8, стабов поймано 6/6, диффпроб 6/6 |

Четыре красные на production: cache/commit-point-a-b-a (1,1,1 вместо 1,2,1), cache/commit-point-b-a-b (2,2,2 вместо 2,1,2), cache/commit-batch-a-b-a (0;1,1,1 вместо 0;2,1,1), cache/commit-batch-b-a-b (0;2,2,2 вместо 0;1,2,2). Новые холодные, повторные и два входа с разными C зелёные. Положительные полномочные import/owner-path и прежние cache/k01/k02 также зелёные; безусловный отказ не принимается.

Первый локальный прогон счётчика захватил также удостоверение MAIN и дал лишние красные при верных rc. Исправлена область наблюдения — стек delivery_commit_ok, не порог и не ожидание батча; итоговая таблица относится к исправленной батарее. Смена формата/ключа production для получения этих измерений не делалась.

### Передача implementer и остаток

Implementer меняет только DELIVERY_COMMIT_OK в scripts/lib_zones.sh: единый ключ ROOT+полный C у чтения, точечной записи успеха/отказа и обеих записей delivery_commits_resolve; комментарии обновляются. Один cat-file на список, использование подготовленного результата без per-pair Git, MAIN-кеш, публичные rc, полномочия поставки и остальные кеши сохраняются. После реализации — отдельное измерение и обновление листа; результат ПОСЛЕ нового ремонта здесь не заявлен.

НЕ ЗАЩИЩАЕТ: текущая батарея 236 не различает удаление проверки принадлежности DELIVERY_MAIN_ROOT в прямом вызове delivery_main_sha для чужого ROOT; production на OBJECT сохраняет эту проверку. Ловец — reviewer при изменении этого шва; остаток покрытия передаётся architect в существующий учёт семьи.

Рефлексия Architect236i для main-журнала (без номера, журнал вне зоны): одинаковые Git-аргументы проверки MAIN и C при MAIN=C делают общий rev-parse-счётчик ложным красным. Цена — один локальный прогон до контроля; класс — конструкция измерения; закрыто адресной областью наблюдения существующего шва и зелёным независимым контролем, без роста обязательств. Запись А-NNN из wip не делается.

check_sdacha с обязательным штатным флагом --run, pinned tools и бюджетами выше: rc 1, «ОТКАЗ: строка 31: фактический rc=1 ≠ заявленного 0: bash fixtures/workshop_project/okna_istorii_236/red_okna_istorii_236.sh --repo .». Разбор формы и карты выполнен до этой двери; причиной остаётся именно незавершённый production-ремонт, а не скрытое изменение ожидаемого rc. Последующие двери этим прогоном не проверялись.

## Architect236j — ПОСЛЕ ремонта К-06 и якоря К-07

База ветки wip/236/n7/architect до переключения: a9b04a6873ad72481c464126ce9503d97aac5d43 (Impl236x, ключ ROOT|полный C у читателя и обоих писателей). Изменены только critic_attacks.py и этот лист; production, frozen-контракт, CI и чужие семьи не правились.

### К-07: причина и исправление

Прямой прогон python3 -B fixtures/workshop_project/okna_istorii_236/critic_attacks.py до правки дал rc 1, RuntimeError: ANCHOR_CRITIC_IMPORT после ожидаемых трёх красных identity. Якорь искал точный однострочный текст обёртки без delivery_commit_ok, хотя install_model уже устанавливает обёртку с проверкой разрешимости.

Выбран ремонт атаки, не install_model: последнее определение именованной Bash-функции delivery_import отключает тот же публичный шов независимо от форматирования и внутренних проверок обёртки; оракул точных множеств красных сохранён.

Теперь перед каждой атакой выполняется честный контроль на том же носителе и той же выборке. Прямой прогон без --baseline дал rc 0: identity-контроль 70/0, мутация 70/3 (только push/split, push/split-tag, push/stale-tracking); charter-контроль 7/0, мутация 7/2 (только charter/owner-path, charter/owner-path-oracle). Все отрицательные charter-входы и обе seam-клетки остались зелёными. Прогон --baseline также rc 0: контроль и мутация identity 48/0, контроль и мутация charter 5/0; прежний обход действительно принимается исторической батареей.

### К-06: красное до → зелёное после

Источник первичного «до»: Adv236f, wip/236/adversary-d:verdicts/adversary/contracts-236-impl-v2.md, коммит 6ef7bca201ad8b17e345a0b357d302c6d4cc76b8, OBJECT fc0c9bff828ce82b37082bb3c82f674e7879c3ff. Тогда прежняя батарея была ложно зелёной 60/0; ниже отделены его прямые предъявления от добавленных Architect236i клеток. «После» получено настоящими cache/commit-point-* и cache/commit-batch-* в новом процессе на каждый case.

| Предъявление | Красное до на fc0c9bff8 | Зелёное после на a9b04a687 | Ожидание |
| --- | --- | --- | --- |
| Adv236f: B-first; A; B-after-A | 2;1;1 | 2;1;2 | B без C не наследует положительный кеш A |
| Adv236f: B; A-after-B; A-clean | 2;2;1 | 2;1;1 | A с C не наследует отрицательный кеш B |
| cache/commit-point-a-b-a | 1,1,1 | 1,2,1 | каждый ROOT судится отдельно |
| cache/commit-point-b-a-b | 2,2,2 | 2,1,2 | каждый ROOT судится отдельно |
| cache/commit-batch-a-b-a | 0;1,1,1 | 0;2,1,1 | batch A не прогревает B; подготовленный A без точечного Git |
| cache/commit-batch-b-a-b | 0;2,2,2 | 0;1,2,2 | batch B не отравляет A; подготовленный B без точечного Git |
| Полная батарея с клетками Architect236i | rc 1, 70/4 | rc 0, 70/0 | все прежние и новые клетки зелёные |

Тройки прямых предъявлений в столбце «после» подтверждены последовательностями B→A→B / A→B→A и холодными контролями; буквальный старый скрипт с ручной очисткой кеша не запускался. Н-39 остаётся в MUTATIONS/CONTROLS кода; адресные стаб-связи и значения ожиданий не менялись.

### Фактические команды после

Команды выполнялись последовательно в собственной изолированной копии. TMPDIR=.a236j-scratch/env (абсолютный путь в окружении). Для antiplacebo создан отдельный git clone --no-hardlinks собственной базы в .a236j-scratch/clone с отдельной .git; TMPDIR остаётся вне этого проверяемого клона, но внутри разрешённой копии. Сетевые push/fetch/pull не выполнялись.

| Команда | rc | Наблюдение | Секунды |
| --- | --- | --- | --- |
| B --repo . | 0 | КЛЕТКИ 70 КРАСНЫХ 0 | 17.78 |
| B --model | 0 | КЛЕТКИ 70 КРАСНЫХ 0 | 25.87 |
| B --stabs | 0 | МУТАЦИИ 30 ЖИВЫХ 0; честный контроль 70/0, каждый мутант проверен своими клетками и контролями | 58.33 |
| B --catalog | 0 | АСТ и runtime: 70 клеток, 30 мутаций, 59 связей | 0.08 |
| B --sintaksis | 0 | AST, bash -n, pinned shellcheck | 0.08 |
| B --regression | 0 | 224: KLETKI 100 KRASNYH 0 | 200.65 |
| bash fixtures/check_zones/red_predel_git_vyzovov.sh | 0 | LOW=154, HIGH=154, дифференциал 0 <= 15; нарушения пойманы | 350.41 |
| bash fixtures/check_consumers/krasnye_062.sh | 0 | честных 8/8, стабов 6/6, диффпроб 6/6 | 2.92 |
| bash fixtures/workshop_project/arch_door_profile_key_226/red_arch_door_profile_key_226.sh --repo . | 0 | KLETKI 954 KRASNYH 0 SVJAZI 0 ZHIVYH 0 | 105.82 |
| bash scripts/check_verdict_karta.sh . verdicts/critic/contracts-236-v1.md | 0 | КАРТА: 17/17 зелёный | 13.32 |
| bash scripts/verify_antiplacebo.sh . --scope check_zones (в клоне) | 0 | фикстур 42, повторно красных 42 | 72.66 |
| bash scripts/verify_antiplacebo.sh . --scope check_charter (в клоне) | 0 | фикстур 13, повторно красных 13 | 18.05 |
| bash scripts/verify_antiplacebo.sh . --scope check_consumers (в клоне) | 0 | фикстур 1, повторно красных 1 | 6.76 |

Рефлексия Architect236j для main-журнала (без номера, журнал вне зоны): атака публичного шва, привязанная к точному тексту вспомогательной обёртки, превращает честное усиление модели в отказ среды. Цена — красная строка К-07 сдачи; закрыто именованным переопределением Bash и честным контролем перед каждой атакой, без ослабления ожидаемых красных и без правки production.

Итоговый bash scripts/check_sdacha.sh . contracts/236-okna-istorii.md --run с указанными pinned tools, TMPDIR и бюджетами: rc 0, «СДАЧА: лист зелёный (двери=11 карта=17/17 дельта=4)», real 400.28 с. Проверены все двери и обе строки critic_attacks.py дельты; отказ ANCHOR_CRITIC_IMPORT устранён без изменения ожидаемых rc. Строгая карта сохранила все 17 строк, остаток арбитра о delivery_main_sha выше сохранён дословно. Одноразовый клон, журналы и скрипты измерений убраны из .a236j-scratch после переноса результатов в лист.
