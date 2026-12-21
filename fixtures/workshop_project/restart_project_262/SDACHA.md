# СДАЧА 262 v2 — исправление Adv262a (§246)

OBJECT: 4e15bac8e2b38bcbb52a887147076fa99aa68faf. Основание: Adv262a, блок Git pathspec-магии, вердикт /tmp/dev-harness-verify/arch259t/verdict-Adv262a.md. Контракт frozen 262/2 и production не изменены; это ремонт проверки прежних И7/И9, не новое обязательство.

## Существующее и доказательство

Семья уже строит World с отдельными Git-репозиториями установки/проекта, настоящими resolver 996, detector и GC, свидетелями их argv. Использованы те же setup/expected/execute и reference-накладка на исторический BASE f4a59a861e8f0d40666475d27531f053fc967cae. Обещание: наличие regular blob и обе истории HANDOFF относятся именно к буквальному пути resolver на явно объявленном ref. Наблюдение: точные rc/stdout/stderr, маркер/след, argv зависимостей и fingerprints; ожидания фиксируются в памяти до субъекта. Грамматику и выбор файла судят настоящие resolver/Git, не собственный parser. Frozen-обязательства И1–И10 не ослабляются.

Каталог: **CELLS 130, STABS 43**. Прежние 89 клеток/40 стабов сохранены. Добавлены 41 клетка и 3 стаба; каталог, независимая AST-сверка verify.py и catalog в context.json согласованы.

PATHSPEC_STATES в handoff_v2.py — единый источник входных значений: :(top), :(glob)x, :!x, :^x, *, ?x, [ab], :state, :/state, a:b и честный safe-state. У каждого из десяти специальных имён есть четыре отдельных мира: fresh, author, old, missing; у safe-state — fresh. Ветка main объявлена явно, identity architect; baseline detector снимается после всех fixture-коммитов до субъекта.

В fresh literal HANDOFF свежий/свой, но более поздний файл-двойник свежий/чужой. В author/old literal HANDOFF соответственно чужой/старый, но более поздний двойник свежий/свой: магия не вправе подменить ни автора, ни дату. В missing literal blob отсутствует, при этом свежий чужой двойник существует. Ожидания — соответственно rc0 и маркер/след; rc1 с точной прежней причиной; rc2 с точным literal-путём, без маркера/изменения следа. a:b и safe-state остаются честными соседями; отсутствие literal-файла не принимается по чужому blob.

Reference использует git --literal-pathspecs для ls-tree и обеих git log; production-способ исправления не предписан. Клетки вызывают CLI и проверяют эффект, поэтому допускают и другие корректные способы literal-доступа.

## Двери

Команды ниже действительно выполнены на указанном OBJECT; полные stdout/stderr/rc, SHA256 production/контракта/кода семьи — evidence.json/evidence.txt, revision=adversary-pathspec-fix-1. nice -n 10, Python -B, TMPDIR внутри копии, shellcheck закреплён на 0.11.0. Полный --stabs запущен один раз.

- Model · bash fixtures/workshop_project/restart_project_262/red_restart_project_262.sh --model · 0 · 0
- Stabs · bash fixtures/workshop_project/restart_project_262/red_restart_project_262.sh --stabs · 0 · 0
- Repo-pathspec-before-fix · bash fixtures/workshop_project/restart_project_262/red_restart_project_262.sh --repo . · 1 · 1
- Catalog · bash fixtures/workshop_project/restart_project_262/red_restart_project_262.sh --catalog · 0 · 0
- Syntax · bash fixtures/workshop_project/restart_project_262/red_restart_project_262.sh --sintaksis · 0 · 0
- Context · bash fixtures/workshop_project/restart_project_262/check_context.sh · 0 · 0

Model: CELLS 130 FAILURES 0. Stabs: CELLS 130 FAILURES 0; STABS 43 ZHIVYH 0, все NAMED_RED/CONTROL/HONEST_NEIGHBOR True. Catalog: CELLS 130 STABS 43. Syntax: SYNTAX. Context: FROZEN_SOURCES 169 INTERSECTIONS 436. --repo на неисправленном production: CELLS 130 FAILURES 27; все прежние клетки зелены. Красные — ровно profile-literal-{top,glob,exclude,exclude-caret,star,question,bracket,colon,colon-slash}-{fresh,author,old}. Все missing, embedded-colon и safe-state зелены. Имена и сырые результаты каждого случая сохранены в evidence.

Особенно важно: на star/question/bracket/colon/colon-slash author/old production ошибочно даёт rc0 с маркером вместо требуемого rc1; это тот же дефект буквального пути, а не только ложный отказ :(top). Неподходящий rc2 не засчитывается вместо ожидаемого rc0/rc1.

## Дельта

- К-09 · канон/инструмент · bash fixtures/workshop_project/restart_project_262/red_restart_project_262.sh --model · 0 · 0

Снятие или сужение И7/И9 недопустимо; граница на :(top) скрыла бы конформный вход. Выбран штатный literal-режим Git в reference, а не самописная нормализация пути. Красные поведенческие клетки нужны потому, что само присутствие Git не доказывает выбор его literal-режима.

Кодовые LINKS, не текст контракта, связывают три мутации с различающими входами. pathspec-magic снимает literal со всех трёх чтений; наблюдение: rc2 с точным :(top)/HANDOFF.md. literal-tree-only сохраняет literal только в ls-tree; наблюдение: rc0/маркер при чужом literal HANDOFF. literal-top-only включает literal лишь для :(top); наблюдение: rc1 чужого автора вместо rc0 на *. У каждого есть честный сосед, у top-only — именно :(top), чтобы специальный случай действительно работал. Новый named_red требует не только расхождение, но точную тройку rc/stdout/stderr; все три положительных контроля и честных соседа зелены. Более широкий класс, включая соседние имена и обе отрицательные истории, предъявлен полным --model/--repo.

## Карта классов

- К-01 · чисто · вход: раздел Двери; scoped-команды исполнены, raw evidence с отдельной revision; прежние записи evidence сохранены · - · -
- К-02 · чисто · вход: Adv262a и И7/И9 frozen 262/2; контракт/production не редактировались · - · -
- К-03 · чисто · вход: буквальный путь остаётся разрешённым resolver; специального исключения :(top) нет, станционный маршрут не менялся · - · -
- К-04 · чисто · вход: изменения только restart_project_262; закреплённые census/intersections не расширены · - · -
- К-05 · чисто · вход: --repo rc1, 27 новых красных; прежние 89 зелены; после production-исправления требуется --repo rc0 · - · -
- К-06 · чисто · вход: инструменты и BASE проверяет существующий runner; сбой инструмента не считается NAMED_RED · - · -
- К-07 · чисто · вход: --model CELLS 130 FAILURES 0 на настоящей двери BASE с test-only накладкой · - · -
- К-08 · чисто · вход: --stabs STABS 43 ZHIVYH 0; новые мутации меняют только Git pathspec-режим чтений · - · -
- К-09 · чисто · вход: PATHSPEC_STATES и fresh/author/old/missing; resolver/Git реальны, --repo даёт адресные расхождения · - · -
- К-10 · чисто · вход: точные rc/строки, маркер/след, argv, fingerprints до/после; эффекты наследуются от World.execute · - · -
- К-11 · чисто · вход: World.expected до вызова; даты и авторы literal/двойника заданы независимыми fixture-коммитами · - · -
- К-12 · чисто · вход: настоящий resolver/Git, ast.parse, validate_std.sh; форматный parser не добавлен · - · -
- К-13 · н/п · вход: синтетические данные, новый канал секретов не вводится · - · -
- К-14 · чисто · вход: safe-state, a:b и честный :(top) для top-only; у всех новых стабов HONEST_NEIGHBOR True · - · -
- К-15 · чисто · вход: --catalog 130/43, verify.py независимо literal_eval каталогов и сверяет имена результатов; context.json несёт те же счётчики · - · -
- К-16 · чисто · вход: рисковый lifecycle; ремонт проверки буквального пути не меняет разрешённый риск/frozen-границы · - · -
- К-17 · н/п · вход: станционный Bash CLI, не продуктовая операция 188 · - · -

## Остатки и передача

Production исправляет implementer; контракт/роли/CI не тронуты. Повтор --repo после исправления и общие done/compat-гейты — Main, не заявлены выполненными этой пачкой. Исторические compat/form-результаты предыдущей сдачи остаются в evidence с прежними revision; за новые прогоны не выдаются. Принадлежность caller-сессии, гонки, bind mount и прочие прежние frozen-остатки не расширялись и не закрывались. Коммитов и push нет.

Наблюдение процесса для main-журнала (без номера А, общий журнал в wip не правится): задание называет WORKTREE доставки, отличный от изолированного runtime cwd. Изменения разрешены только внутри runtime-копии, поэтому доклад обязан нести фактический pwd; иначе сбор дельты по одному WORKTREE потеряет работу. Цена — риск потери дельты следующей пачки, класс — неоднозначный адрес доставки; закрывается сбором из фактического pwd и согласованием путей при spawn.
