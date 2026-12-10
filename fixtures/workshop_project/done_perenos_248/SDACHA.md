# СДАЧА 248 — адресный перенос объекта adversary → reviewer

Исправительная пачка по слову владельца R-0849 (m4563). Production scripts/config/registry в этой пачке не меняются. Полные stdout/stderr/rc последовательных команд сохраняет verify.py в evidence-core.txt и evidence-sdacha.txt. Чистое окружение: PATH, LANG=C.UTF-8, pinned shellcheck, отдельные HOME/TMPDIR под `<cwd>/tmp/`, SDACHA_TIMEOUT_SEK=1800 и SDACHA_BUDZHET_SEK=2700 — штатный интерфейс 193 И3.

Двери и ожидаемые rc — ниже. Честная модель, адресные стабы, immutable census, production после ленда с ожидаемым rc 0, consumer и grammar проверяются последовательно в core, затем полный лист в sdacha. Наследственные предупреждения BASE SC2034/SC2295/SC1010 отмечены только в reference; PROFILE_NAME/импорт 041 имеют точечные shellcheck-аннотации для внешней библиотеки.

Исторический core исправления (до ленда реализации): model rc 0 (CELLS 43 FAILURES 0), stabs rc 0 (STABS 17 LINKS 20 ZHIVYH 0), census rc 0 (FROZEN 223 SOURCES 135 INTERSECTIONS 331 MISSING 0 EXTRA 0), production rc 1 с RED_CELLS ровно hit,crlf,equivalent-json,long-owner,future-installation-tags. Catalog, syntax/self-application, check_spec_ready и check_provodka --grammar — rc 0. Сырые трубы — evidence-core.txt.

BASE модели и все sha256 носителей — source.json; build.py содержит единственный каталог адресных мутаций и связей, stabs.tsv — его побайтная проекция. Носители рендерятся в память и пишутся только в одноразовую installation с собственной .git; копий production-скрипта в семействе нет. Дельта к BASE не является инструкцией откатить более свежий production.

Выбор формата: JSON Schema/validate_std (189), не новый TSV-парсер. Поля stable/17 мигрируют один-к-одному, migration.json держит реальную запись 244/R-0840; source реестра — опубликованный origin/main установки. owner-overrides 228/177 проверен и непригоден без расширения его закрытых ключей/scope/source. Локальные HEAD/дерево установки и HEAD проекта источником разрешения не являются. Данные и схема читаются из одного предварительно разрешённого commit.

Честный контроль: буквальная тройка blob/from/to, сообщение решения владельца на stderr и annotated done на исходном HEAD. Отказы сравниваются всей строкой и фактическим отсутствием тега. Н-39: каждый стаб предъявлен на своей наблюдаемой ветви и на отдельном честном same-object соседе. Пустая выборка/сбой инструмента rc2 не считаются поимкой. CRLF, перестановка JSON-ключей/пробелы/escape, R с более чем четырьмя цифрами — честные разрешённые эквиваленты, не подделки.

Census: context.json фиксирует высшие frozen в момент авторства; context.py проверяет commit/blob/sha256 и обе стороны пересечения своих зон с чужими без зависимости от будущих тегов. Все источники — закреплённые frozen-снимки, незалендившихся draft-источников нет. Адресная замена same-OBJECT 201/224 разрешена дословным R-0849 в контракте, все прочие обязательства сохранены. Новый реестр и канон создаёт implementer; CI — orchestrator.

## Двери

- Catalog · bash fixtures/workshop_project/done_perenos_248/red_done_perenos_248.sh --catalog · 0 · 0
- Model · bash fixtures/workshop_project/done_perenos_248/red_done_perenos_248.sh --model · 0 · 0
- Stabs · bash fixtures/workshop_project/done_perenos_248/red_done_perenos_248.sh --stabs · 0 · 0
- ProductionAfter · bash fixtures/workshop_project/done_perenos_248/red_done_perenos_248.sh --repo . · 0 · 0
- Syntax · bash fixtures/workshop_project/done_perenos_248/red_done_perenos_248.sh --sintaksis · 0 · 0
- Hygiene041 · bash fixtures/workshop_project/done_perenos_248/hygiene.sh · 0 · 0
- Context · fixtures/workshop_project/done_perenos_248/context.py · 0 · 0
- Consumer · bash scripts/check_spec_ready.sh . contracts/248-done-perenos-obekta-sudej.md · 0 · 0
- Grammar · bash scripts/check_provodka.sh --grammar . contracts/248-done-perenos-obekta-sudej.md · 0 · 0

## Карта классов

- К-01 · чисто · вход: исполняемые двери формы выше; чистое окружение, самостоятельный источник установки · - · -
- К-02 · чисто · вход: m4563/R-0849 дословно в контракте, часть 2 stable/17, запись R-0840 дословно в migration.json; production не правился · - · -
- К-03 · чисто · вход: Существующее; стандартный JSON Schema, существующие 201/224 миры и собственная методика build/probe; отказ от расширения owner-overrides обоснован · - · -
- К-04 · чисто · вход: context.py, симметричный immutable frozen-only census, DONE_OWNER implementer; draft-зависимостей нет · - · -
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

Наблюдение для main-журнала без самовольной нумерации/правки общего файла в wip: фактический изолированный cwd был detached на BASE без контракта, несмотря на переданный WORKTREE другой копии и заявление tip fe5c303db. Локальный ref wip/248/architect уже содержал нужный tip, а git worktree list показал единственную текущую копию: ветка выбрана в разрешённом cwd, внешняя копия не менялась. Цена: локализация несовпадения и доклад блокера. Класс: раздача/изоляция. Закрыто выбором существующего ref в разрешённой копии; внешние пути для записи не использованы.
