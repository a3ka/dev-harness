# СДАЧА 270 — селектор и fail-closed чтений дерева

Шов: настоящий scripts/gitw_teg_130.sh hold/publish и штатный scripts/gitw. В каждом входе собственные work/.git и origin.git, без refs установки/сети. Reference извлекает scripts из immutable BASE, ремонтирует селектор и явно наблюдает статус дочернего ls-tree через wait; production вне disposable clone не меняется. Оракул НЕ reference: cases.py задаёт литеральные решения, worlds.py фиксирует полные каналы/rc/refs/index/рабочие файлы до publish. LINKS — единственная привязка обманок к входам.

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

- К-01 · чисто · вход: verify.py all сохраняет сырые каналы/rc из чистых клонов после коммита; pre_critic запускает orchestrator · - · -
- К-02 · чисто · вход: R-0843, 6c88ecc0c и блок Crit270a; предмет включает селектор плюс fail-closed, не один хотфикс · - · -
- К-03 · чисто · вход: pinned census235/context.json и 130 с исходными зонами; draft выбирается до фильтрации · - · -
- К-04 · чисто · вход: intersections.txt и прежние ЗОНА; production/CI/реестры/старые семьи architect не меняет · - · -
- К-05 · чисто · вход: §Приёмочный критерий, явные ДО/ПОСЛЕ; before-строка меняется на обычный --repo rc0 implementer после реализации · - · -
- К-06 · чисто · вход: missing BASE/subject/anchor/tool, timeout и пустой каталог дают NOT_IMPLEMENTED rc2; отказ subject ls-tree — отдельный конформный вход · - · -
- К-07 · чисто · вход: model, настоящий selector-only и selector-plus-reference через public hold/publish и настоящий Git · - · -
- К-08 · чисто · вход: stabs.py LINKS, отдельные CONTROL/NAMED_RED/HONEST_NEIGHBOR для каждого dir; обе требуемые операции чтения мутируются раздельно · - · -
- К-09 · чисто · вход: station/project/both/empty, sibling/draft/count/blob/verdict/main; first-only в обоих мирах, second-only, all-fail · - · -
- К-10 · чисто · вход: worlds.evaluate сравнивает целые stdout/stderr/rc, все refs обеих сторон, index/рабочие файлы; отказ сохраняет hold · - · -
- К-11 · чисто · вход: expected и BEFORE_RED/FAULT_RED в памяти; immutable BASE и pinned commit:path · - · -
- К-12 · чисто · вход: настоящие git init/tag/push/rev-parse/for-each-ref, census235, ast.parse, validate_std.sh bash · - · -
- К-13 · чисто · вход: полное сравнение выходов с whitelist, без поиска подстрок успеха; credentials отсутствуют · - · -
- К-14 · чисто · вход: честные station/project/both и станционный FAIL без fault; кириллический basename и другая версия/номер/dir · - · -
- К-15 · чисто · вход: verify.py independently literal_eval считает CASES/VARIANTS, сверяет множество исполненных имён и точные красные множества · - · -
- К-16 · чисто · вход: И3 запрещает публикацию на любом требуемом ls-tree-fault; доверенность PATH не обещается · - · -
- К-17 · н/п · вход: станционный гард без новых продуктовых operations/writers/isolationKeys · - · -

## Дельта

- К-07 · клетка · bash fixtures/workshop_project/gitw_teg_sibling_dir_270/red_gitw_teg_sibling_dir_270.sh --model · 0 · 0
- К-08 · клетка · bash fixtures/workshop_project/gitw_teg_sibling_dir_270/red_gitw_teg_sibling_dir_270.sh --stabs · 0 · 0
- К-16 · клетка · bash fixtures/workshop_project/gitw_teg_sibling_dir_270/red_gitw_teg_sibling_dir_270.sh --model --case ls-tree-station-first-fail/both-layouts · 0 · 0

## Доказательство дельты по классу

Основание — FAIL Crit270a OBJECT 48a1dc115, доставленный файлом /tmp/dev-harness-verify/arch270/crit270a-verdict.md; в копии он не является закоммиченным вердиктом. Снятие и граница не подходят: И3 сохраняется по решению задания. Канон Git не может гарантировать обработку статуса его вызывающим Bash-кодом. Поэтому клетка на public seam, а не новый parser/guard батареи.

Адресная мутация критика — swallow-first-read на both-layouts со станционным FAIL и проектным accept; соседняя — first-fail/project-only, отличаемая hotfix-selector-only. Честные эквивалентные записи — те же раскладки без fault, в частности station-fail-no-fallback с прежним verdict-отказом. Второй новый предикат reference проверяется swallow-second-read на ls-tree-project-fail, честный сосед project-layout. Диагноз сверяется целой строкой в полном stderr. Прежняя ls-tree-error сохранена как all-fail: теперь ожидает предметный диагноз И3, поэтому входит в FAULT_RED вместе с адресными новыми клетками. Остальные старые стабы сохранены.

## Воспроизведение

После коммита: python3 -B fixtures/workshop_project/gitw_teg_sibling_dir_270/verify.py all. Этот runner создаёт git clone --local --no-hardlinks и последовательно выполняет battery/hotfix/forms/final через nice -n 10 с TMPDIR=$PWD/tmp/j. SDACHA_BUDZHET_SEK=2400 SDACHA_TIMEOUT_SEK=900; pinned shellcheck из prerequisites. Сырые stdout/stderr/rc и cwd каждой двери — evidence.json. Отдельная мера AST сверяет непустой полный census и точные красные множества, а не повторяет CELLS.

Hotfix-доказательство — отдельный clean clone: настоящий git show 6c88ecc0c из read-only stable передаётся git apply внутри клона. Selector-only обязан дать rc1/FAULT_RED. Затем reference.repair_reads меняет только этот disposable guard: B --repo . обязан дать rc0; обе ноги 130 выполняются там же. Before-дверь не объявляет production main зелёным и перед done заменяется на --repo rc0. Снимок census не переопределяется будущими refs.

## Рефлексия процесса для main-журнала

Без номера А и без правки общего журнала в wip: доставка detached HEAD при уже существующей назначенной ветке вновь дала отказ git switch -c. Выбор существующей ветки и fast-forward на отдельный base-коммит сохранили доставленный OBJECT. Цена — один отказ переключения; класс — неоднозначный startup-контекст, прежнее наблюдение не устранено. Main может внести запись только своим main-коммитом.
