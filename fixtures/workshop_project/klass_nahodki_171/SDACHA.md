# СДАЧА 171 v3 — лист сдачи после production (R-0528)

База v3: `17cb73b2aecacac6798483c826c4e02d139c99de`; production 171 уже в main (`e93036db7`). Дельта R-0528: три недостающих ПЕРЕСЕЧЕНИЕ implementer (124, 071, 180) и актуализация этого листа после реализации. Инварианты, rc-команды контракта, production, клетки и стабы не меняются. Дверь `--repo .` теперь требует rc 0 после production; прежнее красное ниже — исторический замер, не повторяемое ожидание на текущем main.

Историческая пачка Reviewer171b: красные клетки Б-1/Б-2/О-1/О-2 на OBJECT `815cda9ff6e5c73386b70eb36da57f8c2f9de6a7`. Тогда frozen-контракт и production не менялись. Обещание прежнее: класс committed FAIL, а не HEAD-версии пути; невалидное содержимое пропускается целиком с адресным предупреждением; сбой инструмента не пропускается.

Существующее: `probe.py` строит настоящие Git/START/profile/state-миры и проверяет публичный helper CLI, три двери и табло; `build.py` материализует pinned-двери и адресные мутации; `reference.py` использует штатную грамматику. Прежние 57 клеток и их ожидания сохранены. Новые миры вынесены в `committed.py`, потребитель — прежний `cell()`.

Оракул: rc/диагноз — литералы; SHA/path предупреждения и снимки HEAD/ledger фиксируются до субъекта. Reference теперь берёт грамматику 232, реестр, его читателя и штатные валидаторы с фиксированного OBJECT; старые двери остаются на прежнем BASE `aaf59bc7b64e9016a60bee0dc04877386c5dca72`. Текст читается по committed blob, разрешается `karta_tekst_bloha`, затем судится `karta_proverit --content`. Удаляющий коммит не предъявляется как blob. Нет второго парсера карты и зависимости от будущих refs установки.

Счёт до → после: клетки 57 → 70; стабы 27 → 30; связи 45 → 58. Независимая AST-мера: CASES=43, HISTORICAL_CASES=14, COMMITTED_CASES=13, словарь MUTATIONS=30, связи словаря плюс extend=58.

Хотфикс ODIN-KLASS-UTF8 (слово владельца 2026-12-09, `harness/ODIN-KLASS-UTF8`): blob вердикта, не декодируемый как UTF-8 (Complior-back 09.12: публикация через `tee | head` обрезала вердикты на 8192 байте посреди кириллицы), — историческая карта вне грамматики по правилу 171/7: пропуск целиком с `ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED` и reason `blob не UTF-8: …`, а не `KARTA_UNAVAILABLE` rc 2. Клетка `historical-non-utf8` (на harness-stable/13 красная: `RESULT_RC 2!=0 … KARTA_REGISTRY_INVALID`), стабы `non-utf8-warning-stdout`, `non-utf8-counts`. Счёт: клетки 70 → 71; стабы 30 → 32; связи 58 → 60; HISTORICAL_CASES=15.

Исторические замеры до production, сохранённые из листа Reviewer171b на OBJECT `815cda9ff6e5c73386b70eb36da57f8c2f9de6a7` (не результаты v3):

| Команда W | rc | Наблюдение | Секунды |
| --- | --- | --- | --- |
| --repo . | 1 | KLETKI=70 ZELENYE=62 KRASNYE=8; прежние 57 зелёные | 55.81 |
| --model | 0 | KLETKI=70 ZELENYE=70 KRASNYE=0 | 49.74 |
| --stabs | 0 | честный контроль 70/70; STABS=30 BINDINGS=58 ZHIVYH=0 | 91.35 |
| --catalog | 0 | CELLS=70 STABS=30 BINDINGS=58 | не замерялось |
| --sintaksis | 0 | SYNTAX rc=0 | не замерялось |

W = `bash fixtures/workshop_project/klass_nahodki_171/red_klass_nahodki_171.sh`. Shellcheck — штатный pinned `/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck`. TMPDIR — внутри своей копии; батареи запускаются по одной.

## Двери

- Model · bash fixtures/workshop_project/klass_nahodki_171/red_klass_nahodki_171.sh --model · 0 · 0
- Stabs · bash fixtures/workshop_project/klass_nahodki_171/red_klass_nahodki_171.sh --stabs · 0 · 0
- Catalog · bash fixtures/workshop_project/klass_nahodki_171/red_klass_nahodki_171.sh --catalog · 0 · 0
- Sintaksis · bash fixtures/workshop_project/klass_nahodki_171/red_klass_nahodki_171.sh --sintaksis · 0 · 0
- Repo-after-production · bash fixtures/workshop_project/klass_nahodki_171/red_klass_nahodki_171.sh --repo . · 0 · 0
- Frozen-overlaps · fixtures/workshop_project/klass_nahodki_171/context.py · 0 · 0
- Spec-ready · bash scripts/check_spec_ready.sh . contracts/171-odin-klass-povtor-klassa-nahodki.md · 0 · 0
- Provodka-grammar · bash scripts/check_provodka.sh --grammar . contracts/171-odin-klass-povtor-klassa-nahodki.md · 0 · 0
- Precision · bash scripts/check_precision_gate.sh . contracts/171-odin-klass-povtor-klassa-nahodki.md · 0 · 0
- Consumers · bash scripts/check_consumers.sh . contracts/171-odin-klass-povtor-klassa-nahodki.md · 0 · 0
- Predposylki · bash scripts/check_predposylki.sh . contracts/171-odin-klass-povtor-klassa-nahodki.md · 0 · 0
- Pre-critic · bash scripts/pre_critic.sh --repo . contracts/171-odin-klass-povtor-klassa-nahodki.md · 0 · 0

## Карта классов

- К-01 · чисто · вход: все прежние двери сохранены; --repo . требует rc 0 после production; прежние результаты и отказ О-3 ниже помечены историческими · - · -
- К-02 · чисто · вход: И1/И4/И7 frozen 171/2, Б-1/Б-2/О-1/О-2; v3 меняет только заголовок, контекст и три разрешённых пересечения · - · -
- К-03 · чисто · вход: штатная lib_karta_sdachi.sh с реестром 232 и validate_std, фиксированный GRAMMAR_BASE; второго парсера нет · - · -
- К-04 · чисто · вход: дельта только contracts/171-odin-klass-povtor-klassa-nahodki.md и этого листа в зоне architect; production, реестры и роли не правятся · - · -
- К-05 · чисто · вход: восемь адресных красных на историческом OBJECT сохранены как замер; текущая дверь --repo . требует зелёного production; полный rollout и восемь команд на живых ledger — orchestrator · - · -
- К-06 · чисто · вход: karta-tool-error ожидает rc 2 при exit 23 настоящего Bash; karta-stderr-error ожидает rc 2 при rc 1 грамматики со stderr; crash не поимка · - · -
- К-07 · чисто · вход: честный --model и контроль --stabs 70/70; ветки, remote archive ref и удаление — настоящий Git в собственном мире · - · -
- К-08 · чисто · вход: MUTATIONS привязаны к ветвям production по коду; новые 13 связей пойманы своими RESULT_RC/RESULT_DIAG; прежние 45 связей сохранены · - · -
- К-09 · чисто · вход: FAIL на стороне/обеих сторонах/архиве/удалённый/переписанный/тяжёлый HEAD, accept вне HEAD, невалидный blob, два независимых отказа инструмента · - · -
- К-10 · чисто · вход: полные rc/stdout/stderr семантических миров; в отказах инструмента rc 2, пустой stdout и именованный префикс без KARTA_SKIPPED; HEAD/ledger неизменны · - · -
- К-11 · чисто · вход: литералы rc/причины и адрес committed-карты в памяти до субъекта; его диск не оракул · - · -
- К-12 · чисто · вход: штатная грамматика/реестр/JSON Schema, канонический JSON предупреждения, AST/bash -n/pinned shellcheck · - · -
- К-13 · н/п · секреты не предмет, credentials не добавляются · - · -
- К-14 · чисто · вход: side/archive/deleted accept остаются rc 0; invalid-side/invalid-overwritten — только адресное предупреждение; прежние честные пары не меняются · - · -
- К-15 · чисто · вход: каталог 70/30/58 совпал с независимой AST-мерой; секунды взяты из /usr/bin/time · - · -
- К-16 · чисто · вход: обычный процессный риск; обязательство и разрешённые риски frozen-контракта не меняются · - · -
- К-17 · н/п · продуктовой архитектурной модели нет; прежние публичные швы не меняются · - · -

## Дельта

Историческая дельта Reviewer171b: блоки относятся к production, поэтому та пачка закрывала слепоту батареи, не объявляла исправление продукта. Прежний critic-вердикт и frozen-текст не переоцениваются. В v3 клетки, связи и их ожидания сохранены; меняется лишь ожидаемый rc двери --repo . после реализации.

| Блок | Способ | Доказательство по классу |
| --- | --- | --- |
| Б-1 / О-1 | клетка + канон/инструмент | blob-side-fail, blob-both-side-fail, blob-archive-fail, blob-deleted-fail, blob-overwritten-fail: committed FAIL разных subjectId даёт rc 1 К-06 независимо от HEAD. Reference — штатная грамматика 232 с реестром. |
| Б-2 | клетка | blob-heavy-head: committed FAIL без ссылок, поздний accept по тому же пути с семью ссылками; нужен rc 1 К-06, не rc 0/2. Ровно семантический репро причины таймаута; ограничение замера времени ниже. |
| О-2 (iii-c) | клетка | karta-tool-error: настоящий Bash при запуске дочернего karta171 получает startup-ошибку exit 23; helper обязан вернуть rc 2. Мутация continue красна RESULT_RC. |
| О-2 (iii-d) | клетка | karta-stderr-error: настоящий parser возвращает rc 1 по невалидному содержимому, настоящий Bash дополнительно пишет stderr; это rc 2, а не пропуск. Мутация удаления not p.stderr красна RESULT_RC. |

Н-39: стабы к ветвям привязывает architect по коду, НЕ проза контракта; контракт несёт инварианты + rc-команды. В build.py указаны ветви OBJECT: :149–151 (HEAD вместо blob), :206–207 (accept не FAIL), :221 (stderr различает сбой), :230–231 (сбой не continue). `blob-uses-head` предъявлен каждому из восьми новых семантических красных отдельно; `accept-is-fail` — каждому из трёх новых accept-контролей; два tool-стаба — только своим error-клеткам. У каждой связи честный контроль зелёный. Новых предикатов формата нет.

## Демаркация и ограничения

Конформность: настоящий Git, committed-судья, START того же предмета/holder/role/OBJECT, профильный путь; archive ref полностью управляется миром. Невалидное содержимое — штатный вход политики И7, а не новая грамматика. SHA/subject/имя ветки не служат обходом. Ветка обеих сторон не зависит от того, какой из FAIL лежит на HEAD.

BASH_ENV — документированный вход запуска настоящего Bash, не двойник karta_proverit/Git/PATH и не правка субъекта. Файл startup действует только при `$0 = karta171`: в одной клетке exit 23 со stderr, в другой только stderr при реальном отказе грамматики. Разделены сбой инструмента и отказ по содержимому. Таймаут не имитируется и 60 секунд не ожидаются.

В lib_karta_sdachi.sh нет штатного управления временем обхода ссылок; KARTA_TIMEOUT production — константа. Поэтому blob-heavy-head детерминированно различает саму подмену содержимого и требует rc 1, но не заявляет отдельного доказательства независимости wall-time от размера HEAD-истории. Реальное повторение восьми live-ledger команд и устранение Б-2 — implementer/orchestrator после правки. Ложная зелень от увеличения timeout не разрешается: шесть FAIL-клеток требуют именно rc 1 К-06.

Исторический О-3: Reviewer171b измерил context.py rc 1, MISSING=1, `implementer .omp/agents/orchestrator.md 124` (дрейф frozen 124/2 и 171/2). Строка Frozen-overlaps по-прежнему требует 0; порог не ослаблен. Полный check_sdacha --run той пачки выполнен один раз в SSH-клоне внутри копии, detached OBJECT `815cda9ff6e5c73386b70eb36da57f8c2f9de6a7`, с обновлённой семьёй и полным реестром: rc 1 за 59.88 с, `ОТКАЗ: строка 30: фактический rc=1 ≠ заявленного 0: fixtures/workshop_project/klass_nahodki_171/context.py`. Швы SDACHA_TIMEOUT_SEK=1800, SDACHA_BUDZHET_SEK=3600, TMPDIR внутри своей копии. Остальные двери формы после неё тогда не выполнялись. Теперь R-0528 разрешает ровно три пересечения; исторический отказ не подменяет результат текущей двери.

Исторические красные клетки для implementer: учитывать класс именно committed blob независимо от его присутствия/версии на HEAD, сохраняя разрешение штатным реестром 232, адресный пропуск только действительно невалидного содержимого и rc 2 для отказов инструмента. Красные на OBJECT `815cda9ff6e5c73386b70eb36da57f8c2f9de6a7`: blob-side-fail, blob-both-side-fail, blob-archive-fail, blob-deleted-fail, blob-overwritten-fail, blob-heavy-head, blob-invalid-side, blob-invalid-overwritten.

## Наблюдение процесса

Исправительный круг выявил зависимость материализации reference от полного замыкания штатного читателя реестра: одной библиотеки 232 недостаточно, нужны karta_registry, JSON/schema, validate_std и пины валидатора. Первый локальный --model вернул rc 2 KARTA_UNAVAILABLE; причина устранена добавлением pinned-зависимостей, не обходом схемы. Общий NABLIUDENIA_ARCHITECT.md из wip не правится; А-номер здесь не резервируется. Для следующей пачки: смена версии штатного оракула требует переноса его исполняемых зависимостей, а не только файла API.

Наблюдение процесса v3: ожидаемое красное до реализации не переносится на сдачу после production. Старый rc 1 и восемь красных сохраняются с историческим OBJECT; та же дверь на текущем дереве требует rc 0 без изменения клеток/стабов. Общий А-журнал в main из этой wip не правится.

## Единственный полный прогон v3

Architect171w, база `17cb73b2aecacac6798483c826c4e02d139c99de` с этой дельтой: `bash scripts/check_sdacha.sh <корень-копии> contracts/171-odin-klass-povtor-klassa-nahodki.md --run` с pinned shellcheck из строки среды выше и TMPDIR внутри копии → rc 0, 276.50 с (/usr/bin/time). Итог: `СДАЧА: лист зелёный (двери=12 карта=17/17 дельта=0)`. Все двери выполнены этим прогоном с заявленными rc; отдельные результаты/времена вложенных команд не снимались. После прогона добавлена только эта запись результатов.

Отдельный `check_consumers.sh` до/после патча дал rc 0/0 (22.68/22.80 с): ожидаемого красного этой двери до правки не было. До патча собственный `context.py` дал rc 1, `FROZEN_ZONE_ROWS=2565 OVERLAPS=176 MISSING=3`: implementer `.omp/agents/orchestrator.md` — 124, `scripts/pre_judge.sh` — 071, `scripts/zamok_predmeta.sh` — 180. После патча Frozen-overlaps выполнен полным листом с ожидаемым rc 0. Живой rollout, CI/done, публикация и чужие батареи отдельно не проверялись.
