# СДАЧА 236 — В+Б+Д, Г только для накопленного

Основание: 6a7479b6d918ac2fb58efba20168ba3c0814e482 и переданный выбор m3101 п.2. Production, реестр CI, чужие frozen и семья 223 не изменяются. Исполняемый контроль разворачивает scripts/.githooks из Git-объекта source.json:base, затем применяет модель только в одноразовой копии. Поэтому после реализации новый production не становится источником старого эталона и его якорей.

B = bash fixtures/workshop_project/okna_istorii_236/red_okna_istorii_236.sh. Режим сдачи — red-before по прецеденту 231, а не зелёный токен вместо отсутствующей реализации. Таблица дверей декларирует ожидаемые rc; check_sdacha --run сравнивает их с настоящими rc. До вызова листа задаются VALIDATE_STD_SHELLCHECK=/tmp/dev-harness-verify/sc/shellcheck-v0.11.0/shellcheck, VALIDATE_STD_PYTHON=/usr/bin/python3, SDACHA_TIMEOUT_SEK=1200, SDACHA_BUDZHET_SEK=3000.

## Измерения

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
- Red-before · bash fixtures/workshop_project/okna_istorii_236/red_okna_istorii_236.sh --repo . · 1 · 1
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
- К-07 · чисто · вход: model 50/0; check_charter обоих режимов вызывает общий delivery_import из lib_zones, отключение шва различимо настоящим CLI · - · -
- К-08 · чисто · вход: MUTATIONS/integration.LINKS и CONTROLS в probe.py, каждая связь проверена по отдельности, живых мутаций 0 · - · -
- К-09 · чисто · вход: owner/GitHub и обычный ленд; чужой номер/версия; боковая работа; edit-revert; ветка/tag; live/ours/reversed/stale merge; full/incr/oracle · - · -
- К-10 · чисто · вход: точные множества SHA, NUL-терминатор, stdout/stderr и rc; ref/полный commit SHA/author/committer сняты до hook, каждое значение матчится отдельно с границами токена; HEAD/refs неизменны · - · -
- К-11 · чисто · вход: ожидаемые SHA и снимки сняты в память до вызова; MODEL_BASE читается до кандидата; ни один кандидат не пишет источник ожиданий · - · -
- К-12 · чисто · вход: разбор разрешений настоящим razreshil, граф/дерево настоящим Git, форматы bash/Python штатными parser/shellcheck, done существующим suite 224 · - · -
- К-13 · н/п · новых credentials, сети API и проверки секретов нет; ls-remote работает с настоящим локальным bare-origin тестового мира · - · -
- К-14 · чисто · вход: CONTROLS выполняется на каждом мутанте; empty-window, owner/GitHub, поздний main, copied-sanctions merge и declared-overlap зелены · - · -
- К-15 · чисто · вход: --catalog: 50/20/44; context: 131/129; независимый AST-счёт и прочитанные ЗОНА-строки, не суммы из прозы · - · -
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

## Остаток и рефлексия

Открыта именно реализация после critic/freeze, CI-проводка orchestrator и отдельный ремонт 223; не скрытая недоделка production этой авторской пачки. Реальные owner-перечни ремонта Г этой сдачей не выдаются.

Кандидат наблюдения для main-журнала, без номера и записи в wip: модель, строящаяся патчами поверх живого кандидата, после реализации теряет собственные якоря. Цена предотвращённого дефекта здесь — фиксация единственного source.json:base и разворачивание оригинальных scripts/.githooks из Git перед моделью; класс — конструкция контроля. Эта фиксация не замораживает live-ловца нового предмета. Запись в общий NABLIUDENIA_ARCHITECT.md возможна только из main; файл вне зоны не правился.

Рефлексия исправления для main-журнала (без номера, журнал вне зоны): при сверке нескольких значений диагностики одно значение может уже присутствовать внутри другого (роль implementer в ref). Цена здесь — один локальный прогон стаба; класс — конструкция оракула; закрыто полным токеном и адресным identity-no-author, а не добавлением нового обещания в контракт.
