# СДАЧА 259 v3 — адресный Б-1 Rev259v3

Швы: обе настоящие публичные done CLI; committed Git-миры и внешний API transport прежней семьи. Production OBJECT3 0a47a8764 применён отдельным base-коммитом; собственная дельта только fixtures. Frozen 259/3, production, registry и CI не меняются. Ожидания rc/whitelist, снимки файлов/index/refs/H фиксируются в памяти до субъекта. Historical по-прежнему проверяет неизменённую 271 из immutable history.pack, а не живой продукт.

## Двери

- Model · fixtures/workshop_project/fast_done_reviewer_259/ci_context_v3/verify.py --model · 0 · 0
- Stabs · fixtures/workshop_project/fast_done_reviewer_259/ci_context_v3/verify.py --stabs · 0 · 0
- Repo-before-exact · fixtures/workshop_project/fast_done_reviewer_259/ci_context_v3/verify.py --repo . --before-implementation · 0 · 0
- Catalog · fixtures/workshop_project/fast_done_reviewer_259/ci_context_v3/verify.py --catalog · 0 · 0
- Syntax · fixtures/workshop_project/fast_done_reviewer_259/ci_context_v3/verify.py --sintaksis · 0 · 0
- Forward · bash fixtures/workshop_project/fast_done_reviewer_259/check_context.sh --forward · 0 · 0

## Выбор защиты и граница доказательства

Б-1 Rev259v3: до lane канонический `npm ci --no-audit --no-fund` вызывает корневые Arborist reify-хуки predependencies/dependencies/postdependencies, если изменяется node_modules. Поэтому каждый lifecycle-мир, включая честных соседей, содержит script-free зависимость `dep: file:dep` и согласованный lock. Это не исполнение install-кода зависимости: код подмены находится только в scripts корневого package.json.

Fixture-only модель исключает preinstall/install/postinstall/preprepare/prepare/postprepare/predependencies/dependencies/postdependencies и пространство prepublish*. Каждый вызываемый npm хук имеет свой вход на shell и lib: настоящий npm подменяет runner, настоящий lane печатает `runner replaced before execution`, затем done обязан отказать rc1 FAST_TRACK_TEST_CI CONTEXT_NOT_QUALIFIED; refs неизменны, тег не создан. Байты подмены и rc lane проверяются до субъекта. No-scripts/tests-only/unused nested сохраняют rc0 v1 и аннотированный тег на H.

Адресный стаб lifecycle-dependencies-skip удаляет только три reify-имени из модели. Его NAMED_RED требует каждую из шести клеток, а не первое расхождение; CONTROL и честный tests-only сосед проверяются на обеих CLI. Набор BEFORE_RED теперь относится к OBJECT3: только эти шесть клеток; прежние четырнадцать root-hook клеток уже защищены production-базой.

НЕ ЗАЩИЩАЕТ: install-код зависимостей/workspaces, binding.gyp и .npmrc script-shell — принятый владельцем остаток R-1291, ловец v4. Защита корневых lifecycle-хуков остаётся обязательной. Норму/frozen и production эта пачка не меняет.


## Различимость К-08

В постоянном полном API-снимке run-фильтр избыточен относительно проверки пары (run_id, job_id): снятие только run-фильтра не может дать ложный допуск, пока job-фильтр сохранён. Поэтому отдельная публичная клетка проверяет иной наблюдаемый эффект: исключённый foreign run имеет недоказанный checkout; первый API-read квалификации успешен, повторный read недоступен. Честная дверь не читает исключённый run повторно и допускает доказанный run; мутант без run-фильтра ложно отказывает rc1 FAST_TRACK_TEST_CI. Честный сосед делает оба чтения доступными. Это сценарий изменяющейся доступности настоящей API-границы, не подмена внутреннего proven.

Отдельный split-job мир содержит доказанный checkout без target и одноимённый успешный недоказанный job с target: снятие job-фильтра ложно допускает. Split-run-job переносит target в недоказанный foreign run и различает снятие обоих фильтров. Контроль/адресное расхождение/честный сосед проверяются на обеих CLI; LINKS существует только в cases.py. Статический split-run не выдаётся за различение избыточного run-фильтра.

## Доказательства

acceptance.py сохраняет сырые stdout/stderr/rc последовательно через nice -n 10. Только реально выполненные команды текущей пачки перечисляются в evidence.json/report.json; старые неперезапущенные артефакты не выдаются за текущий прогон. Каталог генерируется verify.py --catalog; BEFORE_RED задаёт точное адресное множество до реализации, --before-implementation проверяет всё множество и историческую ногу. Обычный --repo . на OBJECT3 обязан вернуть rc1 ровно по шести новым клеткам. Эталонная production-правка и обратная мутация проверяются только в tmp/clean и не входят в доставку.


## Карта классов

- К-01 · чисто · вход: Model/Stabs/Repo-before-exact и raw evidence.json; production-правка только в одноразовом клоне · - · -
- К-02 · чисто · вход: delta-задание Б-1 Rev259v3; frozen 259/3 не меняется · - · -
- К-03 · чисто · вход: прежние root-hook клетки и историческая 271 не ослабляются · - · -
- К-04 · чисто · вход: собственная дельта только fixtures/workshop_project/fast_done_reviewer_259/ · - · -
- К-05 · чисто · вход: Repo-before-exact сравнивает полное множество BEFORE_RED, а не любой ненулевой rc · - · -
- К-06 · чисто · вход: NOT_IMPLEMENTED rc2 при ошибке npm/фикстуры; whitelist предметных причин rc1 · - · -
- К-07 · чисто · вход: реальные npm ci/lane, shell/lib CLI, собственная .git и immutable historical pack · - · -
- К-08 · чисто · вход: cases.py LINKS; NAMED_RED/HONEST_NEIGHBOR/CONTROL для обеих CLI, шесть адресных клеток нового стаба · - · -
- К-09 · чисто · вход: отдельные root lifecycle/unused nested и run/job/both-filter миры · - · -
- К-10 · чисто · вход: файлы/index/refs и аннотированный тег на H; prefix_effect до субъекта · - · -
- К-11 · чисто · вход: literal rc/reason и before-снимки до субъекта; диск кандидата не оракул · - · -
- К-12 · чисто · вход: json.loads, YAML structural comparison, Git plumbing, ast.parse; форматный guard не вводится · - · -
- К-13 · чисто · вход: полные whitelist v1/FAST_TRACK_TEST_CI; логи npm только fixture evidence · - · -
- К-14 · чисто · вход: no-scripts/tests-only/unused nested/foreign-run-irrelevant и прежние эквивалентные YAML/ref соседи · - · -
- К-15 · чисто · вход: непустые cases/LINKS; --catalog выводит полный состав · - · -
- К-16 · чисто · вход: root-hook модель не сертифицирует принятый остаток R-1291; корневые reify-хуки вне остатка · - · -
- К-17 · н/п · вход: станционная дверь, не новая операция продукта · - · -

## Рефлексия процесса

Ненумерованное наблюдение для main-журнала: acceptance.py --only сохраняет неперезапущенные записи старого results.json. Для адресной повторной сдачи нужно явно отделять текущие команды от архива, иначе старый rc выглядит новым измерением. Здесь текущая выборка записана отдельно в evidence.json/report.json; нумерованная А-NN только main-коммитом, общий журнал вне зоны этой ветки.


## Фактическая сдача Б-1

Чистый клон tmp/clean от 5b54c8896 (код клеток, до metadata-amend). Каталог: 128 синтетических + 2 исторические = 130 клеток, 14 стабов; ранее 124/13. Независимый подсчёт наблюдённых JSON-строк и уникальных cell совпал с каталогом во всех пяти полных прогонах.

- OBJECT3: V --repo . → rc1 FAILURES 6, ровно новые reify-клетки; остальные 124 GREEN. V --repo . --before-implementation → rc0 BEFORE_RED_EXACT True.
- V --model → rc0 FAILURES 0, 130 GREEN. V --stabs → rc0 ZHIVYH 0; независимо посчитаны 14 различных STAB, у каждого CONTROL/NAMED_RED/HONEST_NEIGHBOR True.
- Reference только в tmp/clean/scripts/lib_fast_track.py: добавлены три имени в CONTEXT_LIFECYCLE_HOOKS; V --repo . → rc0 FAILURES 0, 130 GREEN. После удаления ровно трёх имён → rc1 FAILURES 6, те же шесть RED и 124 GREEN. Честные no-scripts/tests-only/unused nested зелены при обоих состояниях. Обе двери используют общую lib; done_contract.sh не менялся.
- V --catalog/--sintaksis и ci_context_v3/context.py → каждый rc0; контекст PINNED_CONTEXTS 2 SOURCES 31. Родительский check_context.sh → rc0 FROZEN 449 INTERSECTIONS 387 CELLS 665 STABS 344. В исторических context.json нет каталога lifecycle-клеток, снимки не менялись.
- B --repo . → rc0 CELLS 665 FAILURES 0; независимый подсчёт дал 665 различных GREEN. B не агрегирует V, поэтому шесть новых RED находятся только в V, а не в B.

Сырые stdout/stderr и rc — evidence/; текущие команды и независимый счёт — evidence.json/report.json. Production-правка и обратная мутация в доставку не входят; implementer должен добавить predependencies/dependencies/postdependencies в production-набор и его пояснение. Прочие семейства, forward и check_sdacha/pre_critic этой адресной пачкой не запускались.

