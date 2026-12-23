# СДАЧА 259 v3 — адресные К-01/К-08

Швы: обе настоящие публичные done CLI; committed Git-миры и внешний API transport прежней семьи. Production OBJECT 59620b22f применён отдельным base-коммитом; собственная дельта только fixtures. Frozen 259/3, production, registry и CI не меняются. Ожидания rc/whitelist, снимки файлов/index/refs/H фиксируются в памяти до субъекта. Historical по-прежнему проверяет неизменённую 271 из immutable history.pack, а не живой продукт.

## Двери

- Model · fixtures/workshop_project/fast_done_reviewer_259/ci_context_v3/verify.py --model · 0 · 0
- Stabs · fixtures/workshop_project/fast_done_reviewer_259/ci_context_v3/verify.py --stabs · 0 · 0
- Repo-before-exact · fixtures/workshop_project/fast_done_reviewer_259/ci_context_v3/verify.py --repo . --before-implementation · 0 · 0
- Catalog · fixtures/workshop_project/fast_done_reviewer_259/ci_context_v3/verify.py --catalog · 0 · 0
- Syntax · fixtures/workshop_project/fast_done_reviewer_259/ci_context_v3/verify.py --sintaksis · 0 · 0
- Forward · bash fixtures/workshop_project/fast_done_reviewer_259/check_context.sh --forward · 0 · 0

## Выбор защиты и граница доказательства

И7 требует совпадения ВСЕХ исполненных байтов и закреплённых зависимостей. И11 допускает конечный канон реального ci.yml, И12 доказывает первичный checkout того же run/job. Настоящий канонический префикс исполняет `npm ci --no-audit --no-fund`, то есть код кандидата до lane. Совпадение committed runner-а не доказывает совпадение исполненного runner-а.

Минимальная fixture-only модель запрещает lifecycle-имена корневого package.json на H: preinstall/install/postinstall/preprepare/prepare/postprepare и пространство prepublish*. Это закрывает воспроизведённую корневую атаку; tests-only test/lint/build, отсутствие scripts и lock без hasInstallScript остаются допустимыми. Невыполняемый вложенный package.json вне workspaces не является корневым install-вводом и сохраняет допуск. У каждого реально вызываемого npm ci hook есть собственный вход: npm действительно подменяет runner, затем настоящий lane CLI печатает `runner replaced before execution`, после чего настоящая done-дверь обязана отказать rc1 FAST_TRACK_TEST_CI CONTEXT_NOT_QUALIFIED без тега. Байты подмены и rc lane проверяются до субъекта; фикстура не подделывает исполнение npm.

Это НЕ полная production-only защита И7. Lock-зависимости с install-скриптами, workspaces, их транзитивный код и изменение окружения префиксом остаются несертифицированной поверхностью. Новый hasInstallScript относительно закреплённого lock можно запретить, но само отсутствие нового флага не квалифицирует код существующих зависимостей; эталона lock в каноне нет. Проверка рабочего runner-а в done также не доказывает прошлое исполнение. Digest, напечатанный тем же job после install, может быть подделан тем же кодом или сопровождаться временной подменой с восстановлением; лог не независимая аттестация. Полный запрет неизвестного префиксного кода production-only делает этот канон недостижимым, а не доказывает его безопасность.

Структурный вывод: канон v3 противоречит И7; нужен v4 по слову владельца либо правка ci.yml продукта --ignore-scripts с повторной квалификацией префикса. Здесь не изменяется разрешённый frozen-риск и не утверждается, что минимальный root-hook guard закрывает зависимости.

## Различимость К-08

В постоянном полном API-снимке run-фильтр избыточен относительно проверки пары (run_id, job_id): снятие только run-фильтра не может дать ложный допуск, пока job-фильтр сохранён. Поэтому отдельная публичная клетка проверяет иной наблюдаемый эффект: исключённый foreign run имеет недоказанный checkout; первый API-read квалификации успешен, повторный read недоступен. Честная дверь не читает исключённый run повторно и допускает доказанный run; мутант без run-фильтра ложно отказывает rc1 FAST_TRACK_TEST_CI. Честный сосед делает оба чтения доступными. Это сценарий изменяющейся доступности настоящей API-границы, не подмена внутреннего proven.

Отдельный split-job мир содержит доказанный checkout без target и одноимённый успешный недоказанный job с target: снятие job-фильтра ложно допускает. Split-run-job переносит target в недоказанный foreign run и различает снятие обоих фильтров. Контроль/адресное расхождение/честный сосед проверяются на обеих CLI; LINKS существует только в cases.py. Статический split-run не выдаётся за различение избыточного run-фильтра.

## Доказательства

acceptance.py запускает команды последовательно через nice -n 10, TMPDIR=$PWD/tmp/j, PYTHONDONTWRITEBYTECODE=1, закреплённый shellcheck и SDACHA_BUDZHET_SEK=2400/SDACHA_TIMEOUT_SEK=900. Сырые stdout/stderr/rc — evidence/; evidence.json содержит только текущие выполненные команды. Recorder — не зелёный барьер. Каталог генерируется verify.py --catalog; BEFORE_RED задаёт точное адресное множество до реализации, --before-implementation проверяет всё множество и историческую ногу. Обычный --repo . обязан вернуть rc1 до исправления root-hook класса. К-08 на OBJECT уже честен; его клетки зелены и различают мутации модели. После реализации before-строка заменяется обычной Repo-after, без ослабления ожидаемых rc клеток.

## Карта классов

- К-01 · чисто · вход: Model/Stabs/Repo-before-exact и raw evidence.json; структурный остаток назван, не объявлен закрытым · - · -
- К-02 · чисто · вход: delta-задание по К-01/К-08 adversary; 271 обязательна, вторая карточка остаётся условием выпуска consultant · - · -
- К-03 · чисто · вход: frozen 259/3 не редактируется; минимальная модель не ослабляет И7 · - · -
- К-04 · чисто · вход: собственная дельта только fixtures/workshop_project/fast_done_reviewer_259/ · - · -
- К-05 · чисто · вход: Repo-before-exact сравнивает полное множество BEFORE_RED, а не любой ненулевой rc · - · -
- К-06 · чисто · вход: NOT_IMPLEMENTED rc2 при ошибке npm/фикстуры; whitelist предметных причин rc1 · - · -
- К-07 · чисто · вход: реальные npm ci/lane, shell/lib CLI, собственная .git и immutable historical pack · - · -
- К-08 · чисто · вход: cases.py LINKS; NAMED_RED/HONEST_NEIGHBOR/CONTROL для обеих CLI · - · -
- К-09 · чисто · вход: отдельные root lifecycle/unused nested и run/job/both-filter миры · - · -
- К-10 · чисто · вход: файлы/index/refs и аннотированный тег на H; prefix_effect до субъекта · - · -
- К-11 · чисто · вход: literal rc/reason и before-снимки до субъекта; диск кандидата не оракул · - · -
- К-12 · чисто · вход: json.loads, YAML structural comparison, Git plumbing, ast.parse; форматный guard не вводится · - · -
- К-13 · чисто · вход: полные whitelist v1/FAST_TRACK_TEST_CI; логи npm только fixture evidence · - · -
- К-14 · чисто · вход: no-scripts/tests-only/unused nested/foreign-run-irrelevant и прежние эквивалентные YAML/ref соседи · - · -
- К-15 · чисто · вход: непустые cases/LINKS; --catalog выводит полный состав · - · -
- К-16 · чисто · вход: root-hook модель не сертифицирует зависимости/workspaces; структурная несовместимость канона с И7 явно названа · - · -
- К-17 · н/п · вход: станционная дверь, не новая операция продукта · - · -

## Рефлексия процесса

Ненумерованное наблюдение для main-журнала: требование различить каждое снятие защитного предиката ложным допуском не учитывает логически избыточные фильтры. Цена — адресный анализ пары proven run/job; закрыто отдельным поведенческим свидетельством лишней API-зависимости и явной границей статического снимка. Нумерованный А-NN только main-коммитом; общий журнал вне зоны этой ветки.

## Фактическая сдача

Чистый `git clone --local --no-hardlinks` от закоммиченного b81c4f13b, команды последовательно через acceptance.py: Model rc0, Stabs rc0 ZHIVYH 0, Catalog/Syntax rc0; 124 клетки (122 синтетические и две исторические), 13 стабов. Отдельная мера — 124 наблюдённых JSON-результата Model и Production совпадают с размером каталога. Production rc1: ровно 14 lifecycle-клеток, все остальные зелены. Repo-before-exact rc0 BEFORE_RED_EXACT True. Реальные npm/lane результаты находятся в prefix_effect каждого lifecycle-входа; честные no-scripts/tests-only/unused nested зелены до реализации.

Регресс прежней 259: rc0 CELLS 665 FAILURES 0; check_context rc0. Семья 258 Model/Stabs/Catalog rc0; 264 Production rc0. check_sdacha --run rc0: двери=6 карта=17/17 дельта=0. Все сырые каналы и времена текущего прогона сохранены в evidence/, список реально исполненных команд — evidence.json/report.json. Production не исправлен этой architect-пачкой; структурный К-01 остаётся блокирующим, а не превращается в зелёную приёмку.
