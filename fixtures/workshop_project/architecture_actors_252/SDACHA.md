# СДАЧА 252 — L1 при одном GitHub-аккаунте

Шов — публичный CLI scripts/merge_architecture_pr.sh, не приватные функции. Собственный Git-мир архитектуры и собственная установка харнесса; origin/main управляемый и без сети. Синтетические JSONL подаются настоящим models_actual и check_sud_model; фейковые только gh/npm (API сети и baseline-адаптер). Вердикт в Git харнесса судит внешний SHA, не свой собственный коммит. Пин BASE/context/source не зависит от будущих тэгов установки. Реальный PR не сливается.

Исправительный круг после adversary 252 вызов 1: production a21f46bef намеренно красен на новых предъявлениях повторной СУД, неконформного blob и недоступного gh/порядка проверки аргументов. Модель усилена в той же зоне; production/frozen не изменены. Временное ожидание --repo rc1 действует до исправления implementer-ом.

## Двери

- Model · bash fixtures/workshop_project/architecture_actors_252/red_actors_252.sh --model · 0 · 0
- Stabs · bash fixtures/workshop_project/architecture_actors_252/red_actors_252.sh --stabs · 0 · 0
- Repo-after-implementation · bash fixtures/workshop_project/architecture_actors_252/red_actors_252.sh --repo . · 0 · 0
- Legacy · bash fixtures/workshop_project/architecture_actors_252/red_actors_252.sh --legacy · 0 · 0
- Catalog · bash fixtures/workshop_project/architecture_actors_252/red_actors_252.sh --catalog · 0 · 0
- Syntax · bash fixtures/workshop_project/architecture_actors_252/red_actors_252.sh --sintaksis · 0 · 0
- Census · fixtures/workshop_project/architecture_actors_252/red_actors_252_context.py · 0 · 0
- Threat · bash scripts/check_threat_model.sh . contracts/252-architecture-actors.md · 0 · 0
- Hygiene · bash fixtures/parsing_hygiene_battery/run_battery.sh ../../workshop_project/architecture_actors_252/parsing_profile · 0 · 0
- Spec · bash scripts/check_spec_ready.sh . contracts/252-architecture-actors.md · 0 · 0
- Provodka-dry · bash scripts/check_provodka.sh . contracts/252-architecture-actors.md · 0 · 0
- Provodka-grammar · bash scripts/check_provodka.sh --grammar . contracts/252-architecture-actors.md · 0 · 0

## Карта классов

- К-01 · чисто · вход: verify.py — чистый env -i, последовательные двери, синтаксис и форма; raw evidence содержит реальный rc, полный done-гейт не выдан за CI-проводку · - · -
- К-02 · чисто · вход: task-252-architect.md и уточнение интерфейса — внешний committed verdict, акторы по session-id, точный OBJECT; contract §Интерфейс и source.json · - · -
- К-03 · чисто · вход: fork 252-frozen186-actors, ОТВЕЧЕНО нет; заменяются только identity/review шаги frozen186, остальные поля и последовательность сохранены · - · -
- К-04 · чисто · вход: red_actors_252_context.py захватывает highest frozen commit/blob/sha256 и генерирует пересечения; миграция старого door_probe/роли/производной в explicit implementer-зоне · - · -
- К-05 · чисто · вход: rc-команды контракта, список дверей этого листа, исполняемый verify.py со строгими ожиданиями · - · -
- К-06 · чисто · вход: отсутствие трассы — субъектный DOOR_INFRA_ERROR rc2; GIT_WORLD/SYNTAX/PINNED недоступность — батарея NOT_IMPLEMENTED rc2, не поимка; старый usage распознаётся как интерфейсный RED · - · -
- К-07 · чисто · вход: полный --model с настоящими Git/адаптером/model gate и реальным toy-merge, тот же шов в --repo; нет копии check_sud_model · - · -
- К-08 · чисто · вход: build.LINKS — адресные мутации с предметным эффектом rc0 либо точной ошибочной причиной ACTOR_TRACE_MISMATCH у self-judge (rc1 без stderr); NAMED_RED/HONEST_NEIGHBOR и ЖИВЫХ 0. Traceback/произвольный rc1/rc2 не считаются поимкой. Остаток legacy186 вне зоны: door_probe.py:857–863,898–902,1096–1098 — сломанные стабы и принятие синтаксической ошибки как caught · - · -
- К-09 · чисто · вход: regular blob против симлинка 120000/исполняемого 100755 (оба с каноническими байтами verdict), режим проверяется двумя адресными стабами; UTF-8/СУД/аргументы с честными соседями · - · -
- К-10 · чисто · вход: негативы требуют точную самостоятельную строку причины и ноль merge-вызовов; before-fingerprint refs/HEAD/index/files; позитивы — merge argv и второй родитель · - · -
- К-11 · чисто · вход: ожидания rc/reason/head/installation fingerprint сняты до субъекта в память; исполняемый субъект не перечитывается как оракул исхода · - · -
- К-12 · чисто · вход: Git plumbing для commit/blob/ancestry; реальный 104/166 validator/adapter; каноническая шапка и закрытые имена СУД вместо substring-поиска; bash -n/shellcheck/ast · - · -
- К-13 · н/п · вход: сеть/секреты батарее не нужны, GitHub/npm — синтетические данные, вывод субъектов не получает живых токенов · - · -
- К-14 · чисто · вход: три различных actor-а на одной модели остаются зелёными; каждый build.LINKS честный сосед исполняется на мутанте, reordered СУД/TAB, committed accept при worktree FAIL и authorised ancestor проходят · - · -
- К-15 · чисто · вход: --catalog считает CELLS/STABS и проверяет концы LINK; source.json хранит тот же каталог, red_actors_252_context.py сравнивает его и symmetric missing/extra · - · -
- К-16 · чисто · вход: рисковая дверь допуска слияния, trusted station/trace boundary явно названа; свойства происхождения процесса/каждой записи не выведены из модели · - · -
- К-17 · н/п · вход: продуктовые операции/writers/isolationKeys не меняются, предмет станции; sourceCanon не объявлен · - · -

## Воспроизведение

`python3 -B fixtures/workshop_project/architecture_actors_252/verify.py` последовательно запускает двери и check_sdacha --run в чистом env -i с PATH станции, HOME=<cwd>/tmp/h, TMPDIR=<cwd>/tmp/t, LANG=C.UTF-8 и pinned shellcheck. Raw rc/stdout/stderr — evidence.json/evidence.txt. `--regression` отдельно запускает неизменённый полный architecture_steward_186 --repo . и сохраняет evidence-regression.json/txt. Это команды воспроизведения; фактические результаты — в артефактах и финальном докладе, не выводятся из таблицы ожиданий.

Перенос старого door_probe после freeze обязан сохранить все независимые отрицательные механизмы 186 (в том числе строгие model field/registry/symlink/checkout). Заменяемая семантика: author_merger больше не означает один GitHub-login, а одинаковый actor; review transport/state/body/commit_id получает committed verdict/СУД/OBJECT. Позитивы с отдельными GitHub-login не заменяют one-account контроль. Прочие probe.py/pin_probe.py роли/пина остаются неизменными. Ни замена transport, ни арность нового CLI не разрешают удалить старые сценарии без переноса их исходного различения.

## Усиление по adversary 252

Проверяемые классы: повторная зарезервированная строка СУД: с пробелом/без/после пустой строки; невалидный UTF-8 d0 0a, NUL и начальный BOM; отсутствие gh; аргументы ref/path/session/flag/PR вне грамматики при отказавшем и отсутствующем gh. Для неконформных аргументов журнал внешних вызовов обязан быть пустым. Все отказы требуют точную причину, правильный rc, отсутствие merge/traceback и неизменность Git-миров. Честные соседние narrative-prose/narrative-unicode сохраняют обычную прозу, кириллицу, replacement character и внутренний BOM; one-account сохраняет regular 100644.

Каталог генерируется из probe.CELLS/build.LINKS командой `red_actors_252_context.py --refresh-catalog`: обновляется только source.json, исторический context/frozen/контракт не захватываются повторно. Счёт и фактические красные production — evidence.json/evidence.txt.

Каталог усиленного кандидата: CELLS 70, STABS 14 (из --catalog/--stabs); source.json содержит тот же каталог. Краснота production до исправления: FAILURES 14; режимы 120000/100755 уже отвергаются production, но теперь удаление этой проверки различимо.

К-08 вне зоны: в architecture_steward_186/door_probe.py:863 нужен отступ тела if, :900–901 — `if` и завершающее `:`; :1098 нельзя засчитывать любой rc1 за caught. Следует разобрать мутанта ast.parse до исполнения и потребовать предметный эффект со своим честным соседом. Файл не изменён.

## Наблюдение процесса

Кандидат в общий main-журнал без А-номера: задание первоначально требовало вердикт «закоммичен/на ветке head», что при OBJECT=конечный head того же PR задавало SHA-самоссылку. Предыдущий architect остановился на верном замечании; повтор получил явное решение об отдельном коммите харнесса. Цена — прерванная попытка и повторный вызов. Класс конструкции — смешение носителя свидетельства с объектом суда; закрыто разделением двух Git-миров и тестом worktree/unreachable evidence. Общий NABLIUDENIA_ARCHITECT.md в wip не меняется по правилу журнала; запись на main — за ведущей сессией.

Кандидат в main-журнал этого круга без А-номера: legacy186 принимал IndentationError за поимку стаба (door_probe.py:1098). Класс конструкции — смешение отказа инструмента с наблюдаемым дефектом. Закрыто в 252 требованием предметного эффекта rc0 либо адресной именованной дельты rc1 без stderr плюс честный сосед; ремонт legacy186 остаётся за исполнителем его зоны. Общий журнал в wip не менялся.
