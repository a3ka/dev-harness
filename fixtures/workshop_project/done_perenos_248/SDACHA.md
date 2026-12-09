# СДАЧА 248 — адресный перенос объекта adversary → reviewer

Новый предмет; предыдущего вердикта нет. Production scripts/config/registry в этой пачке не меняются. Фактические полные stdout/stderr/rc: evidence-core.txt и evidence-sdacha.txt, записаны verify.py в чистом окружении с внешним временным HOME/TMPDIR под /tmp/dev-harness-verify, pinned shellcheck, SDACHA_TIMEOUT_SEK=1200 и SDACHA_BUDZHET_SEK=4800.

Финальный `verify.py sdacha` → rc 0: `СДАЧА: лист зелёный (двери=9 карта=17/17 дельта=0)`. Пройдены все команды секции «Двери», включая исправленную grammar, Syntax/Hygiene041 и production с ожидаемым rc 1. Предварительный core дал model rc0 (CELLS 43 FAILURES 0), stabs rc0 (STABS 17 LINKS 20 ZHIVYH 0), census rc0 (FROZEN 223 SOURCES 135 INTERSECTIONS 335 MISSING 0 EXTRA 0), production rc1 (ровно hit,crlf,equivalent-json,long-owner,future-installation-tags), consumer rc0. Его последний grammar rc1 исправлен явным заголовком конца ПРОВОДКА; сырой первоначальный отказ сохранён, финальная grammar повторена внутри зелёного листа. Наследственные предупреждения BASE SC2034/SC2295/SC1010 отмечены только в reference, как в 247; PROFILE_NAME/импорт 041 имеют точечные shellcheck-аннотации для внешней библиотеки.

BASE модели и все sha256 носителей — source.json; build.py содержит единственный каталог адресных мутаций и связей, stabs.tsv — его побайтная проекция. Носители рендерятся в память и пишутся только в одноразовую installation с собственной .git; копий production-скрипта в семействе нет. Дельта к BASE не является инструкцией откатить более свежий production.

Выбор формата: JSON Schema/validate_std (189), не новый TSV-парсер. Поля stable/17 мигрируют один-к-одному, migration.json держит реальную запись 244/R-0840; source реестра — опубликованный origin/main установки. owner-overrides 228/177 проверен и непригоден без расширения его закрытых ключей/scope/source. Локальные HEAD/дерево установки и HEAD проекта источником разрешения не являются. Данные и схема читаются из одного предварительно разрешённого commit.

Честный контроль: буквальная тройка blob/from/to, сообщение решения владельца на stderr и annotated done на исходном HEAD. Отказы сравниваются всей строкой и фактическим отсутствием тега. Н-39: каждый стаб предъявлен на своей наблюдаемой ветви и на отдельном честном same-object соседе. Пустая выборка/сбой инструмента rc2 не считаются поимкой. CRLF, перестановка JSON-ключей/пробелы/escape, R с более чем четырьмя цифрами — честные разрешённые эквиваленты, не подделки.

Census: context.json фиксирует высшие frozen в момент авторства; context.py проверяет commit/blob/sha256 и обе стороны пересечения своих зон с чужими без зависимости от будущих тегов. Незамороженный 247 — отдельный закреплённый draft-снимок, общий файл реализуется строго последовательно 247→248. Смена frozen-смысла same-OBJECT 201/224 требует решения orchestrator до freeze, а не молчаливой подгонки продукта. Новый реестр и канон создаёт implementer; CI — orchestrator.

## Двери

- Catalog · bash fixtures/workshop_project/done_perenos_248/red_done_perenos_248.sh --catalog · 0 · 0
- Model · bash fixtures/workshop_project/done_perenos_248/red_done_perenos_248.sh --model · 0 · 0
- Stabs · bash fixtures/workshop_project/done_perenos_248/red_done_perenos_248.sh --stabs · 0 · 0
- ProductionBefore · bash fixtures/workshop_project/done_perenos_248/red_done_perenos_248.sh --repo . · 1 · 1
- Syntax · bash fixtures/workshop_project/done_perenos_248/red_done_perenos_248.sh --sintaksis · 0 · 0
- Hygiene041 · bash fixtures/workshop_project/done_perenos_248/hygiene.sh · 0 · 0
- Context · fixtures/workshop_project/done_perenos_248/context.py · 0 · 0
- Consumer · bash scripts/check_spec_ready.sh . contracts/248-done-perenos-obekta-sudej.md · 0 · 0
- Grammar · bash scripts/check_provodka.sh --grammar . contracts/248-done-perenos-obekta-sudej.md · 0 · 0

## Карта классов

- К-01 · чисто · вход: исполняемые двери формы выше; чистое окружение, самостоятельный источник установки · - · -
- К-02 · чисто · вход: m4543/R-0843, часть 2 stable/17, запись R-0840 дословно в migration.json; production не правился · - · -
- К-03 · чисто · вход: Существующее; стандартный JSON Schema, существующие 201/224/247 миры; отказ от расширения owner-overrides обоснован · - · -
- К-04 · чисто · вход: context.py, симметричный immutable census, DONE_OWNER implementer; пересечение 247 и порядок названы · - · -
- К-05 · чисто · вход: полный CLI, фактические rc/полные трубы/annotated tag/HEAD, положительная и отрицательная сторона каждого обещания · - · -
- К-06 · чисто · вход: ошибки построителя/неуникального якоря/недоступного Git-объекта/timeout — rc2 NOT_IMPLEMENTED; не поимка · - · -
- К-07 · чисто · вход: independent .git/bare origin, HEAD/дерево проекта и установки против origin/main; future-installation-tags · - · -
- К-08 · чисто · вход: --stabs; каждый link отдельно, полный CONTROL, NAMED_RED/HONEST_NEIGHBOR · - · -
- К-09 · чисто · вход: blob/from/to, направление/роль/предмет, accept/OBJECT, источник и весь файл включая позднюю порчу · - · -
- К-10 · чисто · вход: точная строка сообщения R, отрицательная диагностика целиком, stdout пустой и отсутствие тега на отказе · - · -
- К-11 · чисто · вход: ожидания и ключи в памяти до субъекта; immutable BASE/носители/context, будущие refs не оракул · - · -
- К-12 · чисто · вход: стандартный JSON Schema/validate_std; bash -n/shellcheck и compile Python; 041 shared lib self-application в Hygiene041 · - · -
- К-13 · н/п · вход: секретов/credentials/внешнего API в синтетическом Git-мире нет · - · -
- К-14 · чисто · вход: prefix/substring/case/duplicates/CRLF; честные эквиваленты JSON и длинный R остаются зелёными · - · -
- К-15 · чисто · вход: --catalog считает клетки/мутации/связи из кода; context.py считает источники/пересечения; ручных чисел батареи в контракте нет · - · -
- К-16 · чисто · вход: рисковый класс безопасности допуска; подлинность слова владельца cognitive-only с reviewer/консультантом · - · -
- К-17 · н/п · вход: станционная дверь, продуктовая модель 188 не объявлена · - · -

## Остатки и рефлексия процесса

Содержательный остаток — подлинность владельческого решения не удостоверяется грамматикой R-NNNN. Ловцы: штатный review записи и консультант. Публикация migration.json в production и живой done 244 — после freeze, не результаты этой пачки.

Наблюдение для main-журнала без самовольной нумерации/правки общего файла в wip: маршруты установки расходятся по ref — config форм берётся из HEAD, исключения из origin/main. Локальная copy без remote URL всё ещё содержит origin/main refs, но gh без --repo сообщает «no git remotes found»; scoped поиск PR выполнен с явным --repo a3ka/dev-harness. Цена: один отвергнутый информационный вызов. Класс: инструмент/контекст изолированной копии. Закрыто явным адресом PR, общий механизм не менялся. HANDOFF main-числа устарели относительно BASE; дерево принято истиной.
