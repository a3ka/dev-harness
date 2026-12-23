# СДАЧА 270 — номерной текст при постороннем каталоге

Шов: настоящий scripts/gitw_teg_130.sh hold/publish, вызывающий штатный scripts/gitw. В каждом входе собственные work/.git и origin.git, без refs установки/сети. Модель извлекает scripts из immutable BASE и меняет только селектор раскладки; --repo использует настоящий кандидат без подмены. Ожидания rc/полных каналов/refs/index/рабочих файлов фиксируются в памяти ДО publish. Git читает факты, а не вычисляет ожидаемое решение о раскладке. Cases — литеральные решения из четырёх инвариантов контракта; LINKS — единственное место привязки обманок.

## Двери

- Model · bash fixtures/workshop_project/gitw_teg_sibling_dir_270/red_gitw_teg_sibling_dir_270.sh --model · 0 · 0
- Stabs · bash fixtures/workshop_project/gitw_teg_sibling_dir_270/red_gitw_teg_sibling_dir_270.sh --stabs · 0 · 0
- Repo-before-exact · bash fixtures/workshop_project/gitw_teg_sibling_dir_270/red_gitw_teg_sibling_dir_270.sh --repo . --before-implementation · 0 · 0
- Catalog · bash fixtures/workshop_project/gitw_teg_sibling_dir_270/red_gitw_teg_sibling_dir_270.sh --catalog · 0 · 0
- Syntax · bash fixtures/workshop_project/gitw_teg_sibling_dir_270/red_gitw_teg_sibling_dir_270.sh --sintaksis · 0 · 0
- Context · bash fixtures/workshop_project/gitw_teg_sibling_dir_270/check_context.sh · 0 · 0
- Future-refs · bash fixtures/workshop_project/gitw_teg_sibling_dir_270/check_context.sh --future-refs · 0 · 0
- Spec · bash scripts/check_spec_ready.sh . contracts/270-gitw-teg-130-sibling-dir.md · 0 · 0
- Grammar · bash scripts/check_provodka.sh --grammar . contracts/270-gitw-teg-130-sibling-dir.md · 0 · 0
- Threat · bash scripts/check_threat_model.sh . contracts/270-gitw-teg-130-sibling-dir.md · 0 · 0
- Precision · bash scripts/check_precision_gate.sh . contracts/270-gitw-teg-130-sibling-dir.md · 0 · 0
- Prerequisites · bash scripts/check_predposylki.sh . contracts/270-gitw-teg-130-sibling-dir.md · 0 · 0
- Ceilings · bash scripts/check_ceilings.sh . · 0 · 0

## Карта классов

- К-01 · чисто · вход: verify.py сохраняет сырые каналы/rc батареи, хотфикса и всех дверей; pre_critic запускает orchestrator · - · -
- К-02 · чисто · вход: R-0843/m5799 и настоящий diff 6c88ecc0c, §Существующее и четыре инварианта · - · -
- К-03 · чисто · вход: pinned census235 и context.json фиксируют 130 с исходными ЗОНА-строками; станционный draft выбирается до фильтрации · - · -
- К-04 · чисто · вход: generated intersections.txt и ЗОНА; production/CI/реестры/старые семьи не меняются architect · - · -
- К-05 · чисто · вход: §Приёмочный критерий, явные ДО/ПОСЛЕ; before-строка меняется на обычный --repo rc0 implementer после реализации · - · -
- К-06 · чисто · вход: missing BASE/subject/anchor/tool, timeout и пустой каталог дают NOT_IMPLEMENTED rc2; fault Git обозначен отдельным отрицательным входом · - · -
- К-07 · чисто · вход: --model и disposable хотфикс применяют один public hold/publish с настоящим Git и штатным gitw, без двойника двери · - · -
- К-08 · чисто · вход: stabs.py LINKS, отдельные CONTROL/NAMED_RED/HONEST_NEIGHBOR для каждого dir; мутации касаются реально исполняемой операции · - · -
- К-09 · чисто · вход: station/project/both/empty, подкаталог/номер/расширение/вложенный путь, draft/count/blob/verdict/поздний verdict/ошибка ls-tree/main · - · -
- К-10 · чисто · вход: worlds.evaluate сравнивает целые stdout/stderr/rc, все refs обеих сторон, index и рабочие файлы; publish отказ сохраняет hold · - · -
- К-11 · чисто · вход: expected и before-словарь в памяти, не перечитываются после субъекта; immutable BASE и pinned commit:path · - · -
- К-12 · чисто · вход: настоящие git init/tag/push/rev-parse/for-each-ref, census235, ast.parse, validate_std.sh bash; собственный parser формата не введён · - · -
- К-13 · чисто · вход: полное сравнение выходов с whitelist, без поиска подстрок успеха; реальные credentials отсутствуют · - · -
- К-14 · чисто · вход: station-layout/project-layout, кириллический basename и другая версия/номер/dir; честный сосед каждой мутации остаётся зелёным · - · -
- К-15 · чисто · вход: verify.py независимо literal_eval считает CASES/VARIANTS, сравнивает множество исполненных имён и точный BEFORE_RED · - · -
- К-16 · чисто · вход: рисковая дверь публикации, доверенный origin/PATH отделён от продуктового содержимого, §Модель угроз · - · -
- К-17 · н/п · вход: станционный гард без новых продуктовых operations/writers/isolationKeys · - · -

## Воспроизведение

python3 -B fixtures/workshop_project/gitw_teg_sibling_dir_270/verify.py battery; затем hotfix; затем forms; затем final. Команды последовательны через nice -n 10. export TMPDIR=$PWD/tmp/j PYTHONDONTWRITEBYTECODE=1 SDACHA_BUDZHET_SEK=2400 SDACHA_TIMEOUT_SEK=900 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck. Context генерируется context.py --write только при создании/согласованном обновлении снимка. Новые frozen-теги не дописываются в исторический oracle.

Hotfix-доказательство — отдельный disposable clone с копией батареи: git show 6c88ecc0c -- scripts/gitw_teg_130.sh из read-only stable передаётся в git apply только внутри него; в доставке production не меняется. Старый ключ 130 проверяется там же штатно и с --repo . --seed 7. Перед done before-строка этого листа заменяется production --repo rc0; историческое доказательство остаётся в evidence.json, не превращается в вечный зелёный допуск старой ошибки.

## Рефлексия процесса для main-журнала

Без номера А и без изменения общего журнала в wip: доставка агента имела detached HEAD при уже существовавшей назначенной ветке. Попытка создать её вернула branch already exists; после чтения show-ref выбрана существующая ветка без изменения базы. Цена — один отказ git switch -c; класс инструмента — неоднозначный startup-контекст. Закрыто явной сверкой ветки перед работой. Нумерацию общего журнала выдаёт main, не эта копия.

## Фактическая сдача

Каталог --catalog: CELLS 44 STABS 7. Независимый AST-census verify.py: model CELLS 44 RED 0 MATCH True; production-before CELLS 44 RED 8 MATCH True; production-after CELLS 44 RED 0 MATCH True. Model rc0, stabs rc0 ZHIVYH 0: у всех предъявлений CONTROL/NAMED_RED/HONEST_NEIGHBOR True. Syntax/catalog/context rc0. До правки красны только четыре sibling-класса на contracts и plans; остальные входы зелёные.

В disposable clone git apply принятого 6c88ecc0c rc0; B --repo . rc0, сырой итог `CELLS 44 FAILURES 0`. Обе команды прежней 130 rc0, каждая исполнила 83 клетки без расхождений. Для --seed 7 сырой итог: `ИТОГ 130 (продукт): клеток 83, сошлось 83, расхождений 0 (seed 7, NNN 244, v 1)`. Полные stdout/stderr/rc сохранены в evidence.json, а не только эти итоги.

Все заявленные формы rc0: check_spec_ready, check_provodka --grammar, check_threat_model, check_precision_gate, check_predposylki, check_ceilings, check_context. Census: FROZEN_SOURCES 158 INTERSECTIONS 378 PINNED_TAGS 463. Future-refs rc0 `FUTURE_REFS_UNCHANGED PINNED_SOURCE_CONTROL_RED`. Check_sdacha --run rc0: `СДАЧА: лист зелёный (двери=13 карта=17/17 дельта=0)`. Pre_critic/публикация/полная CI-проводка не исполнялись; они остаются orchestrator. Production/старые семьи/реестры этой пачкой не менялись.
