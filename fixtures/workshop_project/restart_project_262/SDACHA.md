# СДАЧА 262 v2 — исправление Adv262c (§246)

OBJECT: 4d74c2d19f2abf10131665868db9616f93d6a45c, восстановлен предоставленным 0009-262-obj5.patch поверх HEAD 783bc3b6527fb5e25b6d6180b9525c537ca1743e. Основание: Adv262c, К-09, /tmp/dev-harness-verify/arch259t/verdict-Adv262c.md. Frozen 262/2 не меняется. Production только восстановлен патчем задания; его исправляет implementer. Коммитов и push нет.

## Существующее и доказательство

Семья уже строит World с раздельными Git установки/проекта, настоящими resolver 996, detector и GC, свидетелями argv, снимками refs/пользовательских файлов, маркером и следом. Использованы прежние setup/expected/execute и reference-накладка на исторический BASE f4a59a861e8f0d40666475d27531f053fc967cae.

Обещание: станционный результат, включая отказ при конфликтном Git-окружении, сохраняется по И4/И10; профильный HANDOFF остаётся буквальным по И7/И9. Наблюдение: точные rc/stdout/stderr, маркер/след, делегирование, fingerprints обеих сторон. Ожидания и снимки находятся в памяти до субъекта. Frozen-обязательства И1–И10 не изменены.

Каталог: **CELLS 148, STABS 49**. Прежние 140 клеток и 46 стабов сохранены; добавлены 8 клеток и 3 стаба. Независимая AST-сверка verify.py сравнила литеральные списки с именами результатов; context.json несёт те же счётчики.

## Входы и эталон

ENV_CASES задаёт окружение после fixture-коммитов, detector snapshots и исходных fingerprints. clean_env по-прежнему удаляет внешние GIT_* при подготовке мира; значения наследует именно процесс субъекта, Git не заменяется двойником.

| Клетки | Основа | Окружение | Литеральный исход |
| --- | --- | --- | --- |
| station-env-icase-literal; station-explicit-env-icase-literal | station-unset; station-explicit-profile | GIT_ICASE_PATHSPECS=1, GIT_LITERAL_PATHSPECS=1 | rc2, пустой stdout, ровно NOT_IMPLEMENTED: нет HANDOFF.md и LF |
| station-env-glob-noglob; station-explicit-env-glob-noglob | те же | GIT_GLOB_PATHSPECS=1, GIT_NOGLOB_PATHSPECS=1 | тот же отказ |
| station-env-all; station-explicit-env-all | те же | все четыре GIT_*_PATHSPECS=1 | тот же отказ |
| station-env-literal-noglob; station-explicit-env-literal-noglob | те же | GIT_LITERAL_PATHSPECS=1, GIT_NOGLOB_PATHSPECS=1 | rc0, ровно ПЕРЕЗАПУСК: маркер поставлен и LF, пустой stderr |

Отказные клетки требуют отсутствия маркера и делегирования, неизменности следа, refs и файлов установки/проекта. Положительные соседи требуют маркера, свежего следа и прежних argv detector/GC. Прежние станционные одиночные GLOB/ICASE/NOGLOB/LITERAL также остаются положительными соседями.

verify.py --only station-base вызывает probe.suite(probe.original(), ...) на всех station-env-* и station-explicit-env-* мирах: CELLS 13 FAILURES 0. Поэтому ожидания новых сочетаний подтверждены исполняемым историческим BASE, не вычислены из production. Та же проверка выполнена внутри финального --probes.

Reference сохраняет обычный Git для станционных log, а профильные literal-чтения изолирует от pathspec-переменных. Это только тестовая модель, не предписание способа production. Прежние адресные дефекты literal/tree-only также сохранены.

## Двери

Команда финального последовательного прогона: nice -n 10 python3 -B fixtures/workshop_project/restart_project_262/verify.py --probes, общий rc0. TMPDIR внутри копии; shellcheck закреплён на 0.11.0. Полный --stabs выполнен один раз. Полные stdout/stderr/rc и SHA256 находятся в evidence.json/evidence.txt, revision=adversary-station-env-fix-3. Исторические записи сохранены и за новые прогоны не выдаются; object обозначает HEAD копии, subject_sha256 идентифицирует восстановленный production.

- Station-base · python3 -B fixtures/workshop_project/restart_project_262/verify.py --only station-base · 0 · 0
- Model · bash fixtures/workshop_project/restart_project_262/red_restart_project_262.sh --model · 0 · 0
- Stabs · bash fixtures/workshop_project/restart_project_262/red_restart_project_262.sh --stabs · 0 · 0
- Repo-before-fix · bash fixtures/workshop_project/restart_project_262/red_restart_project_262.sh --repo . · 1 · 1
- Catalog · bash fixtures/workshop_project/restart_project_262/red_restart_project_262.sh --catalog · 0 · 0
- Syntax · bash fixtures/workshop_project/restart_project_262/red_restart_project_262.sh --sintaksis · 0 · 0
- Context · bash fixtures/workshop_project/restart_project_262/check_context.sh · 0 · 0
- Compat-repo · bash fixtures/workshop_project/restart_project_262/red_restart_project_262.sh --repo . --compat · 0 · 0

Model: CELLS 148 FAILURES 0. Stabs: CELLS 148 FAILURES 0; STABS 49 ZHIVYH 0. Catalog: CELLS 148 STABS 49. Syntax: SYNTAX. Context: FROZEN_SOURCES 169 INTERSECTIONS 436.

На production OBJECT: CELLS 148 FAILURES 6. Красны ровно station-env-icase-literal, station-env-glob-noglob, station-env-all, station-explicit-env-icase-literal, station-explicit-env-glob-noglob, station-explicit-env-all. Во всех фактический rc0 вместо rc2, поставлен маркер, изменён след и выполнено делегирование. Остальные клетки зелены, включая обе новые LITERAL+NOGLOB и прежние 140.

До правок семьи восстановленный OBJECT отдельно прошёл --repo . --case profile-main (CELLS 1 FAILURES 0) и полный --repo . (CELLS 140 FAILURES 0), rc0. Неудачный первоначальный вызов verify.py --only baseline вернул argparse rc2: такого имени не было; после него baseline проверен прямыми командами, как указано выше.

Compat-repo: четыре прежние батареи имеют BEFORE_RC 0, AFTER_RC 0, BYTE_EQUAL True; station-explicit-profile, station-explicit-invalid-profile и station-explicit-profile-alias имеют BYTE_EQUAL True, CONTROL True, CANDIDATE True.

## Дельта

- К-09 · канон/инструмент · python3 -B fixtures/workshop_project/restart_project_262/verify.py --only station-base · 0 · 0

Сужение И4/И10 или исключение конфликтного окружения не допускается. Станционные конфликтные исходы закреплены буквальными ожиданиями и исполнены на BASE; соседняя область — другое конфликтное сочетание, все четыре настройки, явный корень установки и разрешённый LITERAL+NOGLOB — предъявлена раздельными клетками.

Кодовые LINKS, не текст контракта, связывают новые мутации с различающими входами:

| Стаб | Различающий вход | Честный сосед | Наблюдение |
| --- | --- | --- | --- |
| station-env-isolate-all | station-env-icase-literal | station-env-literal-noglob | изоляция также станционных log даёт rc0/маркер вместо отказа |
| station-env-isolate-pair | station-env-icase-literal | station-env-glob-noglob | частичная изоляция снимает первую пару и обходит только её отказ; вторая пара честно отказывает |
| station-env-profile-unisolated | profile-env-glob | station-env-icase-literal | станция сохраняет отказ, но профиль теряет изоляцию и даёт точный rc2 handoff вместо rc0 |

У всех NAMED_RED True, CONTROL True, HONEST_NEIGHBOR True. named_red сравнивает точную тройку rc/stdout/stderr, не произвольный ненулевой результат. Мутации меняют маршрутизацию Git-окружения, не оракул или verdict. Предыдущие 46 стабов также пойманы.

## Карта классов

- К-01 · чисто · вход: раздел Двери, raw evidence новой revision · - · -
- К-02 · чисто · вход: Adv262c, frozen 262/2 неизменён, production только восстановлен · - · -
- К-03 · чисто · вход: станция unset и явный корень установки с профилем; отказные входы И4/И10 · - · -
- К-04 · чисто · вход: ремонт только в семье restart_project_262; закреплённый census сохранён · - · -
- К-05 · чисто · вход: --repo rc1, ровно шесть новых отказных клеток красны · - · -
- К-06 · чисто · вход: настоящий Git и probe.original(); BASE CELLS 13 FAILURES 0 · - · -
- К-07 · чисто · вход: --model CELLS 148 FAILURES 0 · - · -
- К-08 · чисто · вход: --stabs STABS 49 ZHIVYH 0 · - · -
- К-09 · чисто · вход: обе конфликтующие пары, все четыре переменные, одиночные и LITERAL+NOGLOB · - · -
- К-10 · чисто · вход: точные исходы, маркер/след, отсутствие делегирования и fingerprints на отказе · - · -
- К-11 · чисто · вход: World.expected и исходные снимки до субъекта, окружение после подготовки · - · -
- К-12 · чисто · вход: настоящий Git/resolver, ast.parse, validate_std.sh; новый parser не введён · - · -
- К-13 · н/п · вход: синтетические данные, новый канал секретов не введён · - · -
- К-14 · чисто · вход: оба новых разрешённых соседа, прежние одиночные; у новых стабов HONEST_NEIGHBOR True · - · -
- К-15 · чисто · вход: --catalog 148/49, AST-сверка verify.py и context.json · - · -
- К-16 · чисто · вход: рисковый lifecycle; frozen-границы и разрешённый риск не меняются · - · -
- К-17 · н/п · вход: станционный Bash CLI, не продуктовая операция 188 · - · -

## Остатки и передача

Новых профильных клеток с конфликтными сочетаниями нет: этой пачкой не фиксируется дополнительное обещание их исхода. Прежние profile-env-* и буквальные пути проверены полностью. Исправление production, повтор --repo на исправлении и общие done/form-гейты остаются Main/implementer; здесь они не заявлены выполненными. Роли, CI и контракт не правились этой пачкой.

Наблюдение процесса для main-журнала (без номера А, общий журнал в wip не правится): изоляция внешнего окружения в эталонной модели может инвертировать обещанный исторический отказ, оставаясь зелёной на одиночных настройках. Цена: Adv262c после зелёных 140/46; источник — verdict Adv262c К-09; класс конструкции — потеря отказной совместимости. Закрыто отдельными конфликтными станционными входами, исполняемым BASE-контролем и адресными стабами полной/частичной изоляции. Фактический pwd отличается от WORKTREE доставки; сбор дельты должен использовать pwd доклада.
