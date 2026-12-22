# Контракт 259 v3 — FAST-DONE: квалификация реального CI-контекста Complior-back (черновик)

ПРОДУКТ: станция
КЛАСС ЗАДАЧИ: смешанный — контракт и красный канон; production после freeze пишет implementer.
КЛАСС РИСКА: рисковый — безопасность двери закрытия и независимость суда.
АРХИТЕКТУРА: н/п — станционная дверь, не продуктовая операция.
СДАЧА: fixtures/workshop_project/fast_done_reviewer_259/ci_context_v3/SDACHA.md
КОНТЕКСТ: R-1254/V-0728: предмет v3 — квалификация реального CI-контекста Complior-back для FAST done с обязательной e2e на настоящем ci.yml и карточке 271. V3 сохраняет обязательства frozen/contracts/259/2 (R-1079/R-1136/R-1180), включая reviewer-носитель и канон целого runner. Меняется только квалификация контекста И7–И9 по И11–И12 ниже: checkout доказывается логом того же job/run и предковостью базы, не run.pull_requests. Вторая карточка из 275–287 — отдельное условие выпуска /42 по R-1254, не клетка приёмки v3; держатель — consultant.

## Существующее

- scripts/lib_fast_track.py:680–810 required_test/execution_witness происходят из 258 (4db35cd14a): прямой двухэлементный argv, success всего run. Complior-back@184a9a413e15cf7305ae7eb88d0716de184972f0:tests/tools/run_backend_ci.py, blob 1bf4caad1270e003594e6f59c27feb283e390e28, прочитан через git show без исполнения: LANES содержит literal node-тест 271 среди PY/NPM/npm(...)/f-string соседей; потребители используют sorted/set/enumerate, Run.lane передаёт argv в Run.sh и учитывает ненулевой rc. Это измерение, НЕ самостоятельная квалификация. Workflow вызывает python3 runner --lane postgres --out evidence/ci/postgres с динамическим job if. registry/ci-steps.tsv продукта отсутствует; второй каталог CI-команд не вводится.
- reviewer_accept :987–1030 происходит из 259 (45f8855850, OBJECT 7c33a5c948). Directory — ровно workflowPaths.verdicts (здесь verdicts, в fixture .harness/verdicts), а .review/ роли reviewer лежит в КОРНЕ репозитория, не под directory. Прежние identity и хвост отказывают этому штатному пути (m5503).
- mob279: main-коммит носителя 065606f3334fc12a742da32a6bf0cd17cc72e544 author/committer orchestrator; blob 4bb16059470ddc9b822caedb40c266d47a131814 равен тому же пути на опубликованной reviewer-ветке. Последний коммит источника 5b28b804a04dff0ffd393e642d4d4ec623713674 author reviewer, committer orchestrator; OBJECT=1ac7b33553a0263ac7e7e94d8d7b54d26dca4ff6 > H=69b2f5beab6a6043eb7bd2a72bfdfb2b2febe8d2 с verdict-only дельтой. Одного O=H недостаточно.
- Публичные CLI, scope, check_ci_gate, профиль, config/done_forms.json, Git plumbing и materialization/check_sud_model переиспользуются. Семьи 258/259 уже имеют собственные Git-миры, curl-transport, model/stabs/catalog, числовой selector, снимки в памяти и full-path guard. Ручной catalog_unchanged не доказывал alias/globals; его заменяет полное сравнение с конечной доверенной базой.
- Источник НОВОЙ доверенной базы — committed scripts/qualified_runners_259/ установки harness: manifest.json и полные исходники/закреплённые зависимости. Implementer создаёт её после freeze в явно расширенной зоне ниже; обновления проходят независимых reviewer/adversary обычным изменением доверенного инструмента. До чтения кандидата фиксируется commit I установки, все regular blobs базы читаются только на I, не из H/main/рабочего дерева продукта; никакого самоподписания кандидатом. Manifest version=1, runners — конечный список записей canonicalRemote/profile/path/source/dependencies/provenance; profile=harness.project.json, source — ASCII basename [A-Za-z0-9_.-]+ без . и ..; dependencies — список path/source с той же грамматикой source, path — относительный POSIX по И7. Ключ repo/profile/path сравнивается литерально; source и зависимости несут исходные байты, не только digest. Никаких wildcard, нормализации, регистрации по CI или доверия «не изменён относительно B».
- Первый кандидат production-эталона — указанный Complior-back blob. Его точная копия pins/complior-back-184a9a.py в семье — исторический вход регресса, НЕ разрешение регистрации. Ловцы reviewer/adversary до выпуска проверяют весь путь выбора lane → argv → запуск → rc и разрешаемые зависимости; непроверенный изменяемый импорт исключает регистрацию. Отдельный синтетический пин-набор trusted.py/pins/synthetic.py служит только тестовой установке с собственной .git; в production-набор не входит.
- Два прежних живых препятствия остаются: mob279 СУД без обязательного вызов=; check_ci_gate.sh:298–300 отказывает красному f0-gates на H. Дельта не обещает закрытие всех старых PR, включая Unaided 147/149/150/152/153: их достижимость после реализации проверяет orchestrator.
- Измерение consultant/d271-report.md: production /41 и main отказывают 271 в required_test:1593 (`active=[]`); отдельно ложны qualified_previous_environment, qualified_effective_context, qualified_environment и context_actions. Синтетическая lane-real-pinned проверяет другой workflow, не реальный ci.yml. V3 использует существующие публичные CLI, curl-transport и собственный Git-мир семьи; её прежние клетки и ожидания не меняются.
- Исторические входы v3: ci_context_v3/saved/271/ содержит неизменные committed workflow/карточку/профиль/runner, полные API run/jobs/checks/PR и job-153894206372.log; history.pack хранит замкнутые Git-объекты H, main-носителя 7757d2e7 и опубликованных reviewer/reviewer2. Sources@sha256 и точные refs закреплены в context.json/refs.json; обычная батарея не читает продуктовый checkout, сеть и живые refs. Сохранённая 275 остаётся отрицательным исходным исследованием. Карточки 275, 276, 277, 278, 280, 283, 284, 287 и 291 не проходят разбор `ТЕСТ:`: TEST_ARGV_NOT_TWO, required_test:1497–1498 — после пути стоит пояснение/«целые lanes … зелёные». Для альтернатив 276/277/278/280/283/284/287 исходные карточки на настоящих merged implementation PR heads и причины сохранены в saved/271/candidate-*.md/candidates.json; 275 сохранена отдельно, 291 измерена consultant/d271-report.md. Это дефект класса 291 вне v3: парсер ТЕСТ не расширяется. context.py --capture — отдельная read-only операция автора, не приёмка.
- Обещание v3: квалифицированный контекст не заменяет runner/blob/lane, API исполнения, check_ci_gate, scope или reviewer. Наблюдение — обе публичные двери, rc/whitelist, отсутствие побочных записей при отказе и аннотированный done-тег на H при допуске. Обязательная историческая приёмка v3 — неизменённая карточка 271; синтетическая проекция настоящего workflow не выдаётся за done исторической карточки.

Обещание: при сохранённых scope/CI/форме один fast H закрывается с доказанным прямым тестом либо literal-тестом квалифицированного целого runner, успешным нужным job/шагом и reviewer-носителем по И2–И5. Наблюдение — rc/whitelist, Git-эффекты и аннотированный тег на H. Статика связывает committed команды только после совпадения всех байтов с каноном; исполнение доказывает API. Квалификация потребителя — отдельное доверенное основание с независимым судом и реальным тестом провала.

## Инварианты

И1. Адресно заменяются frozen 258 И10б в части прямого run и success всего Actions run и frozen 259/1 И2/И4/И5 в части источника/OBJECT/identity после merge. Однократно фиксируемый H=HEAD=head.sha слитого authoritative PR, canonical repo/main, B≤H≤origin/main, scope(B,H), неизменный check_ci_gate и check-runs на H, committed карточка/класс, изменённый regular тест и аннотированный done-тег сохраняются. Полный путь done_contract.sh побайтно неизменен.

И2. Прежний источник — regular blob 100644/100755 в workflowPaths.verdicts/review на H, с равным regular рабочим файлом. Если своего носителя на H нет, для уже влитого PR допускается regular blob того же предмета на однократно закреплённом M=refs/remotes/origin/main. Detail PR подтверждает merged=true и merge_commit_sha=G; требуются H≤G≤M и последнее изменение выбранного файла на M строго после G. Рабочий checkout остаётся H; отсутствующий там post-merge файл не требуется материализовать и untracked файл его не заменяет. Имена/числовые координаты/конфликты/поздний FAIL выбираются прежним config/done_forms.json на выбранном источнике; fallback не скрывает найденный на H невалидный/отрицательный вердикт.

И3. Первая физическая строка — ровно ASCII accept; LF/CRLF эквивалентны. BOM, CR внутри строки, пробелы, проза, accept на следующей строке и accept-with… не допускаются. Ровно одна самостоятельная строка OBJECT=<40 lowercase hex>; дубли, включая невалидное второе значение, отказаны. Единственная самостоятельная СУД содержит по одному непустому роль=reviewer, фаза=, вызов= и модель-факт=. Прежние N, N/M, SANKCIJA N, порядок полей/пояснения сохраняются; отсутствие/повтор поля — rc1 FAST_TRACK_REVIEW. Отдельная историческая форма mob279 без вызов= этим черновиком не легализуется.

И4. Для носителя на H требуется O≤H; для post-merge — H≤O≤S, где S — закреплённый опубликованный reviewer-tip по И5. Итоговые дельты O..H либо H..O и O..S содержат только workflowPaths.verdicts/** с границей `/` И root .review-заметки по И5. Оба конца rename/delete проверяются в соответствующих деревьях. Код/карточка/тест/похожий префикс запрещены; определённое нарушение → rc1 FAST_TRACK_REVIEW. Отсутствующий commit/ошибка Git → rc2 NOT_DETERMINED; единственный неконформный OBJECT → rc1 FAST_TRACK_REVIEW, не rc2. Судится конечная дельта, не история полного отката.

И5. На H последний автор выбранного файла — ровно reviewer. Для post-merge main-author/committer не источник identity: raw blob на M равен regular blob ТОГО ЖЕ ПУТИ на S=origin/wip/<NNN>/reviewer* своего предмета. Имена reviewer либо reviewer с непустым ASCII десятичным суффиксом разрешены, reviewer-x/другая роль/чужой NNN — нет. Достаточен один подходящий S, не первый ref. Последний автор файла на S — ровно reviewer; старое совпадение в истории не засчитывается. Публикация подтверждается GitHub git/ref/heads/<ветка> canonical repo: ref, type=commit и sha равны remote-tracking ref; отсутствующая/неопубликованная ветка/расхождение → отказ, нечитаемая публикация → rc2. В КАЖДОМ коммите reviewer из B..H разрешены только workflowPaths.verdicts/** И `.review/<YYYY-MM-DD>-<NN>.md` в корне репозитория: полное ASCII имя `^\.review/[0-9]{4}-[0-9]{2}-[0-9]{2}-[0-9]{2,}\.md$`, прямо в .review/, regular blob 100644/100755 в соответствующем дереве, не symlink/gitlink. Те же пути допустимы в хвостах И4, независимо от автора; удаление проверяет прежний тип. Иной путь в reviewer-коммите → rc1 FAST_TRACK_REVIEW identity, в хвосте → rc1 FAST_TRACK_REVIEW tail. Ранний scope-отказ новым symlink/gitlink сохраняется. .review/ НЕ новый носитель accept, не меняет выбор вердикта; не-reviewer заметка не создаёт identity. Код/конфиг/тесты reviewer по-прежнему запрещены. Сравнения литеральные; подлинность identity/смысл суда остаются за check_sud_model/materialization, reviewer и владельцем.

И6. GitHub reviews остаются только прежним отрицательным сигналом: последнее решающее состояние каждого login по уникальному целочисленному id; COMMENTED/PENDING не меняет состояние, DISMISSED снимает прежнее; актуальный CHANGES_REQUESTED запрещает тег. Пустой/транспортно недоступный endpoint не заменяет и не запрещает независимый committed accept. Невалидный/неполный ответ, дубликат id — rc2 NOT_DETERMINED. Иные API/CI-отказы не ослабляются.

И7. ТЕСТ integration|e2e и changed regular blob обязательны. Прямой активный одиночный run с тем же shlex argv сохраняется. Lane-вызов — только `python3 tests/tools/run_backend_ci.py --lane X [--out P]`: X непустой ASCII [A-Za-z0-9_-]+; P относительный POSIX без пустых/`.`/`..` сегментов, glob, shell-операторов/control. Источник runner — regular blob 100644/100755 на фиксированном H по согласованному пути профиля. Его ВСЕ байты и закреплённые зависимости должны совпасть с заранее квалифицированным для repo/profile/path эталоном на I (§Существующее). Неизвестная/изменённая версия, даже честный комментарий/чтение, → rc1 FAST_TRACK_TEST_CI без тега; ошибка чтения Git/эталона → rc2 NOT_DETERMINED. Dirty working file не источник, кандидат не объявляет себя эталоном. Только ПОСЛЕ совпадения AST извлекает данные, не доказывает чистоту и не исполняет/импортирует runner: ровно одна top-level Assign с единственной Name LANES и Dict, уникальные строковые ключи. Для X нужен List/Tuple строк-троек; свидетельствует только List/Tuple длины три с literal static|runtime, непустым literal string title и literal List строк argv. Иные динамические записи квалифицированного runner допустимы, но не свидетельствуют и не прячут нужный literal-тест. Для node удаляются только самостоятельный --test и --test-concurrency=<положительное десятичное N>; весь остаток argv карточки/записи равен, не prefix/substring. Не та lane/нет literal-тройки → rc1 FAST_TRACK_TEST_CI. Квалификация включает сохранность каталога, путь каждого argv до запуска, обработку ненулевого rc и замкнутые зависимости; непроверенная изменяемая зависимость не остаток и не основание регистрации.

И8. Workflow — committed ci.workflow на H, trigger push|pull_request. Job if может быть динамическим: его истинность не угадывается, а подтверждается исполнением по И9; literal false/«false»/«${{ false }}» исключены. Step if отсутствует либо true/«${{ true }}»; shell bash/sh, effective working-directory отсутствует либо «.» с прежним наследованием defaults. На нужном job и шаге continue-on-error отсутствует либо явно boolean false; true, выражение, строка и любое другое значение не свидетельство успеха. Shell-обёртки/многострочные run/echo/комментарии не подменяют совпадение. Статика сама по себе исполнение не доказывает.

И9. Положительное свидетельство на H: полный Actions run заданных path/name/event с head_sha=H и status=completed → нужный job на H с status=completed/conclusion=success → связанный check-run нужного имени/id на H success → найденный нужный шаг completed/success, без подавления провала continue-on-error по И8. Success всего run не требуется: посторонний красный job не делает это свидетельство отрицательным, но независимый check_ci_gate остаётся обязательным. Другой head, cancelled/pending/skipped job, missing/hidden/skipped/cancelled шаг, чужие job/workflow/check и неполный ответ не разрешают done. Определённый отказ тестовой ноги — rc1 FAST_TRACK_TEST_CI.

И10. Публичные CLI/rc0 v1/аннотированный тег на H остаются прежними. До всех фактов записей в репозиторий нет; снаружи только whitelist без stderr Git/curl/секретов/приватных путей. Исторический полный путь и классификатор не меняются; старые 165 клеток и стабы сохраняют смысл. Конформный контрпример инвариантен к значениям имён/SHA при сохранении отношений и документированной грамматики; нулевая выборка/ошибка инструмента не зелёная проверка.

И11. Дополнительно к прежнему малому языку контекста допускается конечный канон Complior-back в committed `scripts/qualified_runners_259/contexts/` установки I. Manifest связывает canonicalRemote, profile, workflow path, job=postgres, lane=postgres и source с provenance исходного committed workflow; source — regular файл с прежней безопасной грамматикой относительного пути. Кандидат не расширяет канон. До чтения H закрепляется I; сравниваются разобранные стандартным YAML-инструментом структуры: все поля workflow кроме jobs, все поля выбранного job кроме steps и упорядоченные шаги от начала до целевого включительно. Неизвестный ключ/значение env/action/services/runs-on, лишний/недостающий шаг в этом префиксе — rc1 FAST_TRACK_TEST_CI CONTEXT_NOT_QUALIFIED; непрочитанный канон — rc2 NOT_DETERMINED. Потеря данных YAML (дубли, aliases/merge, явные tags) по прежнему гарду отказана. Кавычки, отступы и комментарии без смены разобранной структуры эквивалентны. Посторонние jobs и шаги после цели сохраняют прежнюю границу, не становятся исполненным префиксом.

И12. В этом каноне первичный checkout продукта связан с тем же H. Явный полный SHA H либо прежнее выражение `${{ github.event.pull_request.head.sha || github.sha }}` допустимы; имя ветки не свидетельство H. Неявный checkout сохраняет прежний push-only допуск только при event=push и head_sha=H. Для pull_request без ref требуется event=pull_request и head_sha=H, лог по GET /repos/{canonical}/actions/jobs/{id}/logs с redirect тем же авторизованным transport и только у выбранного job/run/run_attempt из И9. Первая секция закреплённого checkout-action должна относиться к canonical продукту и соответствовать первому checkout-шагу API; следующая секция Run завершает её. Второй checkout архитектуры и чужой job/run не источник. Внутри первой секции строго одна упорядоченная тройка полных строк fetch +M40:refs/remotes/pull/N/merge, checkout refs/remotes/pull/N/merge, HEAD is now at M8–40 Merge H40 into B40 с закреплёнными опциями git. SHA — lowercase hex; N — положительное ASCII decimal число PR authoritative карточки; fetch/checkout N равны, HEAD M — префикс fetch M, H40 равен H. Иная/лишняя/повторная сигнальная строка, обрыв/пустота → rc1 FAST_TRACK_TEST_CI CHECKOUT_MERGE_REF_LOG_FORMAT; недоступный лог, включая HTTP 404/410, → rc1 FAST_TRACK_TEST_CI CHECKOUT_MERGE_REF_LOG_UNAVAILABLE, поскольку положительного свидетельства нет. B и H достижимы как commit, git merge-base --is-ancestor B H → rc0; недостижимость/чужая связь → CHECKOUT_MERGE_REF_UNPROVEN, достижимая непредковая B → CHECKOUT_MERGE_REF_BASE_NOT_ANCESTOR (каждый rc1 FAST_TRACK_TEST_CI). Данные pull_requests и текущая PR-detail base не подменяют B лога; свидетельства разных job/run не склеиваются. Остальные требования И9 сохраняются.


## Приёмочный критерий

B = `bash fixtures/workshop_project/fast_done_reviewer_259/red_fast_done_reviewer_259.sh`. Перед каждой тяжёлой командой новый системный TMPDIR из mktemp, PYTHONDONTWRITEBYTECODE=1; shellcheck задан VALIDATE_STD_SHELLCHECK. Ожидания в cases.py/stabs.py, полный каталог и числа генерируются, не замораживаются перечнем примеров.

- Дано честный эталон; когда B --model; тогда rc0 FAILURES 0. Дано адресные мутации и честные соседи; когда B --stabs; тогда rc0 ZHIVYH 0, каждое NAMED_RED True HONEST_NEIGHBOR True CONTROL True.
- Дано production /37 до реализации v2; когда B --repo .; тогда rc1 с точным новым красным множеством cases.BEFORE_CELLS, все старые клетки зелены. Когда `python3 -B fixtures/workshop_project/fast_done_reviewer_259/verify.py --b4 --before-implementation`; тогда rc0 только при полном совпадении множеств. После реализации та же команда с --after-implementation и B --repo . → rc0, все клетки зелены; фаза не угадывается по выводу.
- Дано свой слитый PR/H, зелёный CI/scope/test, committed независимый accept с verdict-only хвостом и reviews=[]; когда обе публичные CLI; тогда rc0 v1 и ровно один аннотированный done/contracts/NNN/1 на H. Дано APPROVED без своего committed accept, поздний FAIL/чужая роль/NNN, неподтверждённый OBJECT/кодовый хвост, грязный/untracked носитель или автор кода; когда те же CLI; тогда отказ без тега по И2–И7.
- Правило: B --catalog; B --sintaksis; B --installation; `python3 -B fixtures/workshop_project/fast_done_reviewer_259/context.py`; `bash fixtures/workshop_project/fast_done_reviewer_259/hygiene.sh`; `bash scripts/check_spec_ready.sh . contracts/259-fast-done-reviewer-verdikt.md`; `bash scripts/check_provodka.sh --grammar . contracts/259-fast-done-reviewer-verdikt.md` — каждый rc0.
- Правило сохранения: `bash fixtures/workshop_project/fast_track_258/red_fast_track_258.sh --model` и `--stabs` → rc0 с конвертированной ревью-ногой; B --repo . --case full-path-unchanged → rc0 (побайтный guard), обычный/рисковый не получают fast-допуска; остальные ноги прежних семей не переписываются.
- Правило бюджета листа: `python3 -B fixtures/workshop_project/fast_done_reviewer_259/verify.py --partitions` и `--partition-regression` → rc0; разбиение сохраняет полные множества клеток и адресных мутаций обеих семей без потери/дубля. `SDACHA_BUDZHET_SEK=2400 SDACHA_TIMEOUT_SEK=600 bash scripts/check_sdacha.sh . contracts/259-fast-done-reviewer-verdikt.md --run` → rc0 через существующий ENV-шов 193 И3/R-0102; дверь и станционные умолчания 300/900 не меняются.
- Дано CI-проводка orchestrator; когда step check:fast-done-reviewer-259-family-selftest запускает B --repo ., --model, --stabs, --catalog, --sintaksis, --installation и context.py; тогда каждый rc0, gen_ci_steps.sh --check rc0. До реализации --repo . карантинится, до done карантин снимается. Полный check_provodka/check_sdacha/pre_critic на закоммиченном кандидате выполняет orchestrator, после уставных замен и проводки.
- Правило канона: `python3 -B fixtures/workshop_project/fast_done_reviewer_259/qualification_checks.py` → rc0 (настоящий безопасный тест записал argv/факт запуска, test exit 7 даёт consumer rc1; исторический blob проверен без исполнения продукта). Та же команда с --delta → rc0: обе CLI, каждое новое предъявление красит свой стаб и сохраняет честного соседа; expected rc/reason/refs/files взяты в память до субъекта. Неизвестный runner, self-qualified кандидат, нечитаемый эталон/неподтверждённая зависимость и невалидные .review-пути дают свои отказы без тега/записей; квалифицированный сосед, dirty working runner при прежнем blob и штатная .review/заметка допускаются.
- V = `python3 -B fixtures/workshop_project/fast_done_reviewer_259/ci_context_v3/verify.py`. Дано собственные миры на настоящем committed ci.yml и сохранённая историческая 271; когда V --model и V --stabs; тогда rc0, FAILURES 0 и ZHIVYH 0. Когда V --repo . до реализации; тогда rc1 с перечислением новых красных; прежняя B --repo . не меняет ожиданий. После реализации V --repo . → rc0. Синтетический контроль с пояснением после пути ТЕСТ сохраняет отказ FAST_TRACK_TEST_CI (TEST_ARGV_NOT_TWO), квалифицированный сосед без пояснения — rc0/v1.
- Дано сохранённая неизменённая карточка 271, настоящий committed ci.yml, run 49930960421/job 153894206372/step 12 success и первичный checkout M=d5c78f01, B=2cadeab2 ≤ H=184a9a41; когда V --historical; тогда обе реальные done CLI дают rc0/v1 и аннотированный тег на точном H. Полные V --model/--repo включают эту клетку; карточки 275–287 не добавляют приёмочного требования или rc2 NOT_IMPLEMENTED.
- Правило v3: V --catalog; V --sintaksis; `python3 -B fixtures/workshop_project/fast_done_reviewer_259/ci_context_v3/context.py` → rc0. Прежняя B --repo ., check_context.sh и check_context.sh --forward сохраняются с rc0. CI-шаг orchestrator дополнительно вызывает V --model, --stabs, --catalog, --sintaksis, --repo . и offline context.py; до реализации production-нога карантинится, до done возвращается. `bash scripts/check_sdacha.sh . contracts/259-fast-done-reviewer-verdikt.md --run` → rc0.

## Модель угроз

ЗАЩИЩАЕТ:
- От done по одному GitHub APPROVED, старому/чужому/грязному accept или неотсмотренному итоговому коду: committed blob, числовой круг, OBJECT/ancestry/verdict-only diff и identity до тега.
- От потери отрицательного review-сигнала, fail-open при нечитаемом локальном факте и утечки stderr: закрытый исход rc1/rc2 и whitelist, отдельные негативы CLI.
- От обхода scope/CI/тестовой ноги/PR или изменения полного пути: прежние ноги и побайтный guard.
- От ложного lane-свидетельства произвольного Python, alias/globals/conditional/изменённого потребителя: членство полного committed исходника/зависимостей в доверенном каноне до AST-извлечения, отдельное подтверждение нужного job/шага. .review/ не легализует код reviewer и не заменяет accept.
- От допуска неизвестного реального CI-контекста по одному совпавшему runner или зелёному job: конечный структурный канон из установки I и отдельная привязка checkout к выбранному исполненному run по И11–И12.

НЕ ЗАЩИЩАЕТ:
- От подделки Git author/PATH/Git/GitHub, скомпрометированного reviewer и same-uid TOCTOU: доверенная среда и прежняя check_sud_model/materialization; ловец владелец/архитектурный обзор.
- От бессодержательного accept, ошибочного protectedPaths или пустого теста: предмет-сверка reviewer и реальный продуктовый CI, не synthetic транспорт.
- От изменений с полным откатом между O и H при совпадающем конечном дереве: И4 судит итоговую дельту; аудит истории reviewer/владельцем.
- От криптографического построения committed самоссылочного OBJECT=H и отсутствия релиза harness-stable: первый не предъявляется фикстурным обманом; релиз проводит consultant.
- Допуск произвольного семантически эквивалентного Python-runner и автоматическое сопровождение его новых версий; lane-свидетельство определено только для закреплённого квалифицированного канона. Неизвестная версия закрыто отказывается, а не считается безопасной. Квалификацию/обновление канона проверяют reviewer и adversary, целостность сравнения и извлечения — CI. Ошибка квалифицированного потребителя, нарушающая И7, исправляется по 246, не принимается риском.
- Отсутствие неизвестных ошибок доверенного канонического потребителя и закреплённой среды за пределами предъявленных проверок. Ловцы — reviewer/adversary при квалификации и CI на реальном вызове/провале теста. Изменяемый кандидатом импорт или непроверенная зависимость НЕ этот остаток и запрещает регистрацию.
- От компрометации доверенного self-hosted runner, закреплённых actions, PostgreSQL-образа и внешнего архитектурного верификатора: это доверенная среда, которую при квалификации независимо судят reviewer/adversary; совпадение YAML само по себе её честность не доказывает.

- От неконформного ТЕСТ карточек 275, 276, 277, 278, 280, 283, 284, 287 и 291: это отдельный 291-класс; прежний TEST_ARGV_NOT_TWO сохраняется. Ловец выпуска /42 — consultant: отдельно предъявляет минимум одну 275–287 на копии stable по R-1254, не через приёмку v3.
ОСТАТОК: произвольный эквивалентный Python и новые версии вне канона; К-14; reviewer/adversary при обновлении канона и CI сравнения.
ОСТАТОК: неизвестные ошибки квалифицированного потребителя/закреплённой среды за пределами предъявленного; К-16; reviewer/adversary квалификацией и CI реального провала; доказанный дефект исправляется по 246.

## Зоны и исполнение

ЗОНА architect: contracts/259-fast-done-reviewer-verdikt.md fixtures/workshop_project/fast_done_reviewer_259/ fixtures/workshop_project/fast_track_258/probe.py fixtures/workshop_project/fast_track_258/model.py fixtures/workshop_project/fast_track_258/test_requirement.py fixtures/workshop_project/fast_track_258/reviewer_259.py fixtures/workshop_project/fast_track_258/source.json fixtures/workshop_project/fast_track_258/SDACHA.md
ЗОНА implementer: scripts/lib_fast_track.py scripts/qualified_runners_259/
ЗОНА orchestrator: registry/ci-steps.tsv registry/ci-zamery.tsv .github/workflows/ci.yml
ЗОНА critic: verdicts/critic/
ЗОНА adversary: verdicts/adversary/
ЗОНА reviewer: verdicts/review/

Порядок: architect → critic → слово владельца v+1/пересечения → freeze → implementer → adversary → reviewer → main/done → consultant harness-stable. Продуктовые репозитории и чужие frozen/fixtures не редактируются; исходные 258-клетки остаются регрессом. Два дополнительных живых блокера §Существующее требуют решения оркестратора/владельца до обещания закрытия всех шести старых PR.
Историческая зона миграции 258 сохраняется без переноса: v3 меняет только contracts/259-fast-done-reviewer-verdikt.md и fast_done_reviewer_259/; прежние клетки/файлы fast_track_258 и ожидания v2 не редактируются. Production allowlist находится внутри уже разрешённой implementer-зоны scripts/qualified_runners_259/; новой production-зоны нет.

<!-- BEGIN FROZEN CENSUS -->
ПЕРЕСЕЧЕНИЕ architect: contracts/259-fast-done-reviewer-verdikt.md — 259 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: contracts/259-fast-done-reviewer-verdikt.md — 993 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_done_reviewer_259/ — 054 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_done_reviewer_259/ — 055 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_done_reviewer_259/ — 105 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_done_reviewer_259/ — 259 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/SDACHA.md — 054 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/SDACHA.md — 055 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/SDACHA.md — 105 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/SDACHA.md — 258 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/SDACHA.md — 259 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/model.py — 054 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/model.py — 055 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/model.py — 105 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/model.py — 258 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/model.py — 259 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/probe.py — 054 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/probe.py — 055 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/probe.py — 105 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/probe.py — 258 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/probe.py — 259 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/reviewer_259.py — 054 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/reviewer_259.py — 055 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/reviewer_259.py — 105 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/reviewer_259.py — 258 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/reviewer_259.py — 259 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/source.json — 054 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/source.json — 055 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/source.json — 105 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/source.json — 258 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/source.json — 259 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/test_requirement.py — 054 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/test_requirement.py — 055 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/test_requirement.py — 105 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/test_requirement.py — 258 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/test_requirement.py — 259 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/lib_fast_track.py — 258 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/lib_fast_track.py — 259 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 002 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 003 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 004 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 005 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 006 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 007 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 008 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 011 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 015 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 016 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 020 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 021 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 027 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 036 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 038 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 039 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 040 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 043 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 045 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 057 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 058 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 059 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 060 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 062 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 063 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 070 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 071 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 072 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 078 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 083 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 084 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 087 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 090 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 092 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 093 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 094 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 095 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 099 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 100 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 109 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 110 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 112 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 114 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 140 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 141 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 142 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 145 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 146 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 147 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 148 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 149 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 153 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 154 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 157 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 158 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 159 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 163 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 166 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 167 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 168 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 169 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 170 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 171 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 172 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 173 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 174 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 175 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 177 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 178 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 181 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 182 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 184 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 185 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 186 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 187 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 188 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 189 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 190 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 191 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 192 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 193 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 195 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 196 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 197 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 198 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 199 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 200 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 201 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 203 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 204 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 205 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 206 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 207 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 208 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 209 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 210 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 211 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 212 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 217 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 218 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 219 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 221 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 222 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 223 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 224 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 226 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 227 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 228 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 229 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 231 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 232 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 233 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 234 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 235 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 236 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 238 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 239 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 241 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 242 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 243 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 244 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 245 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 246 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 247 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 248 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 249 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 250 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 251 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 252 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 254 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 255 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 256 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 257 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 258 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 259 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 260 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 994 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 995 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 996 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 997 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 998 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 083 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 084 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 087 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 090 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 092 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 093 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 094 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 095 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 103 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 110 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 112 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 113 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 114 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 140 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 141 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 142 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 143 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 145 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 146 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 147 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 148 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 149 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 153 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 154 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 157 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 158 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 159 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 163 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 166 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 167 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 168 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 169 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 170 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 171 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 172 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 173 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 174 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 175 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 177 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 178 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 181 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 182 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 184 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 185 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 186 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 187 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 188 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 189 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 190 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 191 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 192 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 193 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 195 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 196 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 197 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 198 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 199 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 200 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 201 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 203 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 204 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 205 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 206 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 207 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 208 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 209 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 210 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 211 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 212 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 217 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 218 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 219 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 221 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 222 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 223 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 224 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 226 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 227 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 228 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 229 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 231 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 232 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 233 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 234 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 235 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 236 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 238 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 239 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 241 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 242 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 243 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 244 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 245 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 246 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 247 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 248 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 249 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 250 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 251 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 252 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 254 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 255 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 256 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 257 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 258 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 259 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 260 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 994 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 995 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 996 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 997 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 998 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 114 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 140 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 141 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 142 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 143 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 145 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 146 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 147 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 148 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 149 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 153 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 154 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 157 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 158 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 159 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 163 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 166 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 167 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 168 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 169 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 170 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 171 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 172 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 173 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 174 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 175 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 177 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 178 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 181 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 182 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 184 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 185 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 186 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 187 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 188 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 189 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 190 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 191 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 192 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 193 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 195 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 196 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 197 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 198 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 199 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 200 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 201 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 203 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 204 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 205 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 206 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 207 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 208 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 209 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 210 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 211 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 212 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 217 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 218 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 219 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 221 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 222 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 223 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 224 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 226 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 227 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 228 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 229 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 231 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 232 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 233 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 234 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 235 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 236 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 238 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 239 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 241 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 242 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 243 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 244 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 245 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 246 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 247 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 248 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 249 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 250 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 251 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 252 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 254 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 255 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 256 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 257 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 258 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 259 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 260 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 995 только 259; остальное неизменно
<!-- END FROZEN CENSUS -->

## Проводка

ПРОВОДКА:
- guard=scripts/lib_fast_track.py
- role=roles/orchestrator.md «FAST-TRACK R-1012: явный класс быстрый закрывается по scope, CI и независимому reviewer одного PR/HEAD; полный путь обычный/рисковый сохраняется.»
- role=roles/reviewer.md «FAST-TRACK R-1012: при занижении класса отказываю FAIL: КЛАСС-ЗАНИЖЕН; accept даю на точный HEAD того же PR после реального integration/E2E.»

ПРОВОДКА-ЭНФОРСМЕНТ: изменяемая проверка scripts/lib_fast_track.py вызывается неизменной публичной обвязкой scripts/done_contract.sh; orchestrator подключает прямой guard-канал в registry/ci-steps.tsv своим шагом check:fast-done-reviewer-259-family-selftest до done. Ловцы: check_provodka.sh на done (наличие и подключение), B --repo . и reviewer (предмет проверки); нормы поведения остаются role-каналами. Полный done_contract.sh не меняется.

## Запрос строки плана

Owner-каналу: строка 259 «fast_done: committed независимый reviewer accept на HEAD вместо второго GitHub APPROVED», основание R-1060 п.1; зависимость done 257 соблюдена; выпуск harness-stable после done 259. registry/plan.tsv здесь не меняется.

### Уставные запросы

AGENTS.md §5 и таблица пяти шагов не требуют изменения. Две устаревшие фразы ролей требуют owner-замены, готовый текст генерирует context.py из adapter.migrated_norm и исторического norms.json 258:

<!-- BEGIN ROLE REQUESTS -->
### roles/orchestrator.md §Порядок судей и класс риска

Заменить весь блок FAST-TRACK R-1012 на первый абзац следующего канона; R-1018/таблица остаются прежними:

FAST-TRACK R-1012: явный класс быстрый закрывается по scope, CI и независимому reviewer одного PR/HEAD; полный путь обычный/рисковый сохраняется. Класс берётся из самостоятельной декларации committed карточки, не прозы; обязательные рисковые области перечислены в AGENTS.md §5. Карточка 15–30 строк содержит ЦЕЛЬ, КОД, ТЕСТ integration|e2e и SCOPE. Для быстрого предмета make_task строит манифест с путём и sha committed карточки вместо frozen-контракта, spawn_agent строит по нему пин-worktree, zamok_predmeta учитывает предмет и сохраняет штатные лимиты, --sudit и --osvobodit. check_fast_track_scope.sh --repo R --base B --head H сверяет protectedPaths; rc1 запрещает быстрый, rc2 NOT_DETERMINED останавливает закрытие с названным местом. После зелёного CI и закоммиченного независимого reviewer accept, связанного с HEAD по контракту 259, merge/done допускается только установленным FAST-TRACK из harness-stable; отдельный PR вердикта не нужен. При отсутствии явного быстрого класса действует прежний порядок, отсутствие legacy-записи означает рисковый.

FAST-TRACK R-1018: маршрут КЛАСС РИСКА: быстрый выполняется строго по следующей таблице из пяти шагов.

| Шаг | Маршрут «быстрый» |
| --- | --- |
| 1 | короткая карточка оркестратора без architect/critic/freeze |
| 2 | implementer: код + тест |
| 3 | быстрый CI |
| 4 | 1 reviewer в тот же PR |
| 5 | merge + done_contract.sh |

### roles/reviewer.md §Предмет-сверка

Заменить весь блок FAST-TRACK R-1012 на первый абзац следующего канона; R-1018/таблица остаются прежними:

FAST-TRACK R-1012: при занижении класса отказываю FAIL: КЛАСС-ЗАНИЖЕН; accept даю на точный HEAD того же PR после реального integration/E2E. Проверяю не только protectedPaths, но смысл изменений против обязательного рискового перечня AGENTS.md §5; пересечение защищённых путей или рисковая семантика исключают быстрый класс независимо от карточки. Закоммиченный вердикт reviewer с первой строкой accept закрывает быстрый маршрут; OBJECT и происхождение reviewer-носителя связаны с HEAD по контракту 259. APPROVED на GitHub сам по себе done не открывает. Уставные правки без действующего РАЗРЕШИЛ-ВЛАДЕЛЕЦ не принимаю; CI, аудит и тег done не отменяются.

FAST-TRACK R-1018: в PR обязателен добавленный/изменённый тест, исполняемый CI; проверяю, что он реально исполняет сценарий карточки, а не является пустышкой; при отсутствии теста или пустышке отказываю FAIL: FAST_TRACK_TEST. До done требуется положительное свидетельство исполнения соответствующего CI-шага на точном HEAD этого PR; текст workflow и успешный check-run другого workflow/job его не заменяют.
<!-- END ROLE REQUESTS -->

ПРЕДПОСЫЛКИ:
- setting CI: прежние bash/git/python3/jq/curl/PyYAML/jsonschema/pinned shellcheck и GitHub read PR/CI; новый секрет/второй GitHub-логин не требуется. Владелец CI-проводки — orchestrator.
- setting Материализация reviewer прежним маршрутом с check_sud_model; для post-merge варианта (А) опубликованная reviewer-ветка сохраняется, тот же blob переносится в main. CI исполняется на неизменном H.
- setting Уставные две фразы проводит owner-канал по R-1060 п.1 до итогового done; consultant выпускает harness-stable для продуктов.
- setting Канон runner поставляется в scripts/qualified_runners_259/ установки, фиксируется на I до кандидата; его источники и зависимости квалифицируют reviewer/adversary до регистрации, implementer не регистрирует неизвестный код автоматически. Синтетические pins семьи — только test installation, не production доверие. Нет читаемой базы → rc2, нет подходящей квалифицированной версии → rc1 FAST_TRACK_TEST_CI.
- setting Выпуск /42 по R-1254: consultant отдельно предъявляет done на копии stable по настоящему Complior-back ci.yml для 271 и минимум одной 275–287. Вторую карточку не включает приёмка v3; текущий TEST_ARGV_NOT_TWO — внешний 291-класс, parser ТЕСТ и карточки в v3 не меняются.

## Незаполненные требования:
- В предмете v3 нет. Условие выпуска /42 по второй карточке 275–287 остаётся у consultant (§Предпосылки), отдельно от приёмки v3 и check_sdacha.
