# СДАЧА 262 v2 — исправление Adv262b (§246)

OBJECT: ef9542ef5090a5e10f61b89c2cb8bffe7412178f, восстановлен предоставленным 0006-262-obj3.patch поверх HEAD 783bc3b6527fb5e25b6d6180b9525c537ca1743e. Основание: Adv262b, К-09, /tmp/dev-harness-verify/arch259t/verdict-Adv262b.md. Frozen 262/2 не меняется. Production только восстановлен патчем задания; исправление production остаётся implementer. Коммитов и push нет.

## Существующее и доказательство

Семья уже строит World с отдельными Git-репозиториями установки/проекта, настоящими resolver 996, detector и GC, свидетелями их argv. Использованы прежние setup/expected/execute и reference-накладка на исторический BASE f4a59a861e8f0d40666475d27531f053fc967cae. Обещание: буквальный разрешённый HANDOFF доступен независимо от внешних настроек pathspec, включая станционный маршрут; отсутствие файла остаётся отказом. Наблюдение: точные rc/stdout/stderr, маркер/след, argv зависимостей и fingerprints. Ожидания фиксируются в памяти до субъекта. Frozen-обязательства И1–И10, в частности И4/И7/И9, не ослабляются.

Каталог: **CELLS 140, STABS 46**. Прежние 130 клеток/43 стаба сохранены; добавлены 10 клеток и 3 стаба. Каталог независимо сверяется AST-чтением литеральных списков verify.py и именами результатов; context.json несёт те же счётчики.

ENV_CASES в handoff_v2.py задаёт новые входы. После clean_env и всех fixture-коммитов, detector snapshots и исходных fingerprints World применяет external_env к окружению субъекта. По умолчанию clean_env по-прежнему удаляет GIT_*. Настройки действительно наследуются процессом bash CLI; Git и resolver не заменены двойниками.

- profile-env-glob / profile-env-icase: мир profile-main, соответственно GIT_GLOB_PATHSPECS=1 / GIT_ICASE_PATHSPECS=1; rc0, точный маркерный stdout, пустой stderr, обычные argv detector/GC.
- station-env-glob / station-env-icase: мир station-unset с теми же переменными; те же станционные успех и делегирование.
- profile-env-literal / profile-env-noglob и station-env-literal / station-env-noglob: честные соседи GIT_LITERAL_PATHSPECS=1 / GIT_NOGLOB_PATHSPECS=1; rc0 и маркер на неисправленном production также обязательны.
- profile-env-icase-missing: разрешённый .harness/HANDOFF.md отсутствует на main; rc2, ровно NOT_IMPLEMENTED: handoff: нет refs/heads/main:.harness/HANDOFF.md и LF, без маркера/изменения следа.
- station-env-icase-missing: мир station-no-handoff; rc2, ровно NOT_IMPLEMENTED: нет HANDOFF.md и LF, без маркера/изменения следа.

Reference изолирует четыре pathspec-переменные внутри subshell каждого literal-чтения, включая обе command substitution log. Это только модель: production-способ исправления не предписан. Предыдущие literal-пути, отрицательные истории и pathspec-стабы продолжают исполняться.

## Двери

Команды ниже действительно выполнены: nice -n 10 python3 -B fixtures/workshop_project/restart_project_262/verify.py --probes, общий rc0. Полные stdout/stderr/rc и SHA256 production/контракта/кода семьи находятся в evidence.json/evidence.txt, revision=adversary-pathspec-env-fix-2; object в записи — HEAD копии, subject_sha256 идентифицирует восстановленный production. Исторические записи evidence сохранены и за новые прогоны не выдаются. TMPDIR внутри копии, shellcheck закреплён на 0.11.0. Полный --stabs запущен один раз.

- Baseline · bash fixtures/workshop_project/restart_project_262/red_restart_project_262.sh --repo . --case profile-main · 0 · 0
- Model · bash fixtures/workshop_project/restart_project_262/red_restart_project_262.sh --model · 0 · 0
- Stabs · bash fixtures/workshop_project/restart_project_262/red_restart_project_262.sh --stabs · 0 · 0
- Repo-env-before-fix · bash fixtures/workshop_project/restart_project_262/red_restart_project_262.sh --repo . · 1 · 1
- Catalog · bash fixtures/workshop_project/restart_project_262/red_restart_project_262.sh --catalog · 0 · 0
- Syntax · bash fixtures/workshop_project/restart_project_262/red_restart_project_262.sh --sintaksis · 0 · 0
- Context · bash fixtures/workshop_project/restart_project_262/check_context.sh · 0 · 0
- Compat-repo · bash fixtures/workshop_project/restart_project_262/red_restart_project_262.sh --repo . --compat · 0 · 0

Model: CELLS 140 FAILURES 0. Stabs: CELLS 140 FAILURES 0; STABS 46 ZHIVYH 0. Catalog: CELLS 140 STABS 46. Syntax: SYNTAX. Context: FROZEN_SOURCES 169 INTERSECTIONS 436. --repo: CELLS 140 FAILURES 4; ровно profile-env-glob, profile-env-icase, station-env-glob, station-env-icase красны. В каждой фактический rc2 вместо rc0, маркер отсутствует; станционные клетки предъявляют регресс того же класса. Остальные клетки, включая все прежние, четыре положительных env-соседа и обе отсутствующие HANDOFF-пары, зелены.

Compat-repo: четыре прежние батареи имеют BEFORE_RC 0, AFTER_RC 0, BYTE_EQUAL True; station-explicit-profile, station-explicit-invalid-profile и station-explicit-profile-alias имеют BYTE_EQUAL True, CONTROL True, CANDIDATE True. Это scoped-проверка прежней совместимости; внешний env предъявляется отдельно новыми клетками, а не скрывается compat-зеленью.

## Дельта

- К-09 · канон/инструмент · bash fixtures/workshop_project/restart_project_262/red_restart_project_262.sh --model · 0 · 0

Снятие И4/И7/И9 или граница, исключающая внешнее Git-окружение, недопустимы. Использован штатный literal-режим Git с локальной изоляцией его настроек, не собственная нормализация пути. Новые поведенческие клетки необходимы: clean_env прежде маскировал конформное окружение вызывающего.

Кодовые LINKS, не текст контракта, связывают мутации с различающими входами:

| Стаб | Различающий вход | Честный сосед | Наблюдение дефекта |
| --- | --- | --- | --- |
| literal-env-unisolated | profile-env-glob | profile-env-literal | literal без изоляции: rc2 с точным profile-handoff отказом |
| literal-env-glob-only | profile-env-icase | profile-env-glob | GLOB изолирован, ICASE остаётся: тот же точный rc2 |
| literal-env-tree-only | station-env-icase | station-env-literal | изоляция только ls-tree теряется для log в command substitution: rc2 с точным станционным отказом |

У всех трёх NAMED_RED True, CONTROL True, HONEST_NEIGHBOR True. named_red сравнивает точную тройку rc/stdout/stderr, а не произвольный ненулевой результат. Мутации меняют только применённую изоляцию Git, не verdict, identity, маркер или оракул. Новые отрицательные ожидания имеют честные missing-контроли; широкая соседняя область — обе конфликтующие переменные в проектном и станционном мире — предъявлена полным --model/--repo.

## Карта классов

- К-01 · чисто · вход: раздел Двери; scoped-команды исполнены, raw evidence с отдельной revision · - · -
- К-02 · чисто · вход: Adv262b, И4/И7/И9 frozen 262/2; контракт не менялся, production восстановлен предоставленным патчем · - · -
- К-03 · чисто · вход: GIT_*_PATHSPECS — внешнее окружение CLI; станционные входы остаются в области И4 · - · -
- К-04 · чисто · вход: правки ремонта только в restart_project_262; закреплённый census не расширен · - · -
- К-05 · чисто · вход: --repo rc1, ровно четыре новые красные, в том числе две станционные; после исправления нужен --repo rc0 · - · -
- К-06 · чисто · вход: настоящий Git и BASE; сбой инструмента не считается NAMED_RED · - · -
- К-07 · чисто · вход: --model CELLS 140 FAILURES 0 на настоящей двери BASE с test-only накладкой · - · -
- К-08 · чисто · вход: --stabs STABS 46 ZHIVYH 0; адресные мутации изоляции окружения · - · -
- К-09 · чисто · вход: ENV_CASES, наследуемое окружение, проектный и станционный успех/отказ; --repo даёт точные расхождения · - · -
- К-10 · чисто · вход: точные rc/строки, маркер/след, argv, fingerprints до/после — прежний World.execute · - · -
- К-11 · чисто · вход: World.expected до вызова; env применяется после fixture-коммитов и snapshots · - · -
- К-12 · чисто · вход: настоящий resolver/Git, ast.parse, validate_std.sh; собственный форматный parser не добавлен · - · -
- К-13 · н/п · вход: синтетические данные, новый канал секретов не вводится · - · -
- К-14 · чисто · вход: literal/noglob, missing-пары и адресные честные соседи; у каждого нового стаба HONEST_NEIGHBOR True · - · -
- К-15 · чисто · вход: --catalog 140/46; независимая AST-сверка verify.py; те же счётчики context.json · - · -
- К-16 · чисто · вход: рисковый lifecycle; ремонт проверки окружения не меняет разрешённый риск/frozen-границы · - · -
- К-17 · н/п · вход: станционный Bash CLI, не продуктовая операция 188 · - · -

## Остатки и передача

Production исправляет implementer; роли/CI не правились этой пачкой. Повтор --repo после исправления и общие done/form-гейты — Main, не заявлены выполненными здесь. Прежние frozen-остатки не расширены и не закрывались.

Наблюдение процесса для main-журнала (без номера А, общий журнал в wip не правится): санитизация окружения fixture полезна для детерминизма, но без явного post-clean_env шва скрывает заявленную совместимость CLI с окружением вызывающего. Цена уже измерена Adv262b — новый production-дефект после зелёных 130/43; класс конструкции — слепая область среды; закрыто ENV_CASES и применением external_env после подготовки мира. Фактический pwd отличается от WORKTREE доставки; сбор дельты должен использовать pwd доклада.
