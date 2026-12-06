# Контракт 243 — Ш-5a: `ci.requiredChecks`, политика итогов CI из профиля

ПРОДУКТ: станция
КЛАСС ЗАДАЧИ: кодовый (контракт + красные тесты одной пачкой; production не правит architect)
КЛАСС РИСКА: рисковый — меняется политика допуска к суду/слиянию; неизвестный класс трактуется как рисковый, не как доказанная неприменимость безопасности.
АРХИТЕКТУРА: не применимо — конфигурация станции, без продуктовой операции модели 188.
СДАЧА: fixtures/workshop_project/ci_required_checks_243/SDACHA.md
КОНТЕКСТ: fixtures/workshop_project/ci_required_checks_243/source.json — закреплённые commit/blob/sha256 высших frozen-соседей, полный исторический census legkij и wip.

## Боль и рамка

R-0114, план Fable Ш-5: `/home/harness/consultant/archive-local-1117/fable-audit-out2-1121/PLAN-DELTA.md:140–155`, пункты 1–2: объект «событие → имя проверки», умолчание «все не пропущенные проверки успешны» без требования legkij. Сегодня check_ci_gate.sh:231–233,248–250 требует литерал legkij при любом skipped. У моба два итоговых задания, одно всегда пропущено: зелёный итог не может пройти дверь. Живой запрос к мобильному GitHub не является приёмкой: боль воспроизводит независимый стенд с success/skipped.

Номер выдан станцией, затравка R-0647 присутствует на базе 93a6a3d47584daa0562fba04724525761d4e14e2. Только ключ ci.requiredChecks, его валидация/merged и потребитель check_ci_gate; миграция данных станции и её тестовых входов — в том же носителе. Другие ходы Ш-5, make_task, мобильный репозиторий и правка frozen-текстов вне предмета.

## Существующее

- 054/055/057/059/184/996: один scripts/profile_resolver.sh, SCHEMA_LEVELS, fd-first, именованные P-отказы, merged с origin, предупреждение М-0 на неизвестное имя. 226 даёт repo-only лист, запрещённый в project defaults. Используется тот же resolver, не второй парсер профиля в двери. Ошибка resolver не равна отсутствию ключа; profile_get без полного resolver недостаточен.
- 087/2 И-3/И-6: настоящий ci_klass.sh dokaz, проверяемые артефакты и хеш дерева; API-база определяется корнем, не cwd вызывающего. 071/3 И8 и чек 5 не меняются. Режим --check-row 098, его происхождение/запись кандидата не меняются.
- 122: проектный workflow/generator — смежная отдельная дверь; этот номер не удаляет её (пункт 4 Ш-5 — следующий предмет). 227: report_zashivki.sh уже измеряет остаток без отказа на ненулевом остатке, а не новый lint.
- Пункт 6 Ш-5 УЖЕ реализован в check_ci_gate.sh (оба режима) и gitw_preflight_071.sh: GITHUB_TOKEN иначе GH_TOKEN. Эти строки и предполёт не требуется переписывать. ci_klass.sh И-3 отдельно обещает только GITHUB_TOKEN; добавление ему GH_TOKEN не входит в этот номер и не выдаётся за исполненное.
- Подставной curl на настоящем PATH — существующий шов fixtures/check_ci_gate/_repo.sh и fixtures/ci_b_087/_toy.sh. Новая семья не заменяет Git, resolver или ci_klass двойниками. Модель меняет только одноразовую installation закреплённой базы, production не трогается.
- Поиск contracts/, registry/plan.tsv, scripts/, fixtures/ и wip не выявил второй реализации requiredChecks: на базе ключ — затравка 243. Открытые PR, просмотренные через gh pr list -R a3ka/dev-harness: 1674 (234), 1588 (140), 1583 (118), 1582 (122/233), 1557 (233), 1528 (168); не конкурирующие реализации ключа. Полные исходные совпадения legkij — source.json, не усечённый терминальный preview.

Обещание: смена event/name в валидном профиле причинно меняет выбранный обязательный итог. Наблюдение — настоящий CLI, rc, раздельные трубы, журнал API-запросов и неизменность HEAD/refs/индекса/файлов. Доказательство зависимости — mobile push/pr, смена имени и источник события API при противоречащем env. Статика нужна только для отсутствия станционного литерала; поведение не выводится из grep.

## Frontier и выбор

1. Выбран repo-only объект ci.requiredChecks: имена итогов принадлежат конкретному workflow репозитория. Project-defaults не выбираются: чужой inherited workflow/name способен молча включить неверную политику. Повторяется 226; свойство уровня проверяется до слияния даже при наличии repo-переопределения.
2. Событие берётся из GitHub workflow-run по проверяемому sha и ci.workflow, а не GITHUB_EVENT_NAME вызывающего процесса. Выбран максимальный id подходящего run независимо от его conclusion; первый/первый зелёный дают старый ответ при перезапуске. Явный третий CLI-аргумент отвергнут: потребители существующей двухаргументной двери не должны выдумывать источник события.
3. Неактивный итог — имя, ЯВНО названное другим событием карты и отличное от активного. Его skipped допустим при успешном активном итоге. Любой иной skipped при объявленной политике требует прежнее dokaz. Это позволяет мобильные альтернативные итоги и сохраняет legkij/legkij + доказательство станции без второго ключа, repoId-списка или сравнения с литералом legkij. Вариант «все skipped зелёные» отвергнут: убирает доказательство станции; вариант «все skipped требуют dokaz» оставляет боль моба.

## Инварианты

И1. Необязательный repo-only ci.requiredChecks — непустой JSON-объект. Замкнутый алфавит событий: push, pull_request, workflow_dispatch, schedule, merge_group. Значение каждого — строка имени проверки по полному ASCII-шаблону `[A-Za-z0-9][A-Za-z0-9_.:/() ,+-]*`; точный конец, без trim/casefold, NUL/CR/LF и иных байтов. null/массив/пустой объект, неизвестное событие, пустое/нестроковое имя — rc1 с CI_REQUIRED_CHECKS_VALUE и ci.requiredChecks. Известный лист в defaults.ci — rc1 CI_REQUIRED_CHECKS_LAYER независимо от его значения/репо-слоя. Грамматика живёт в существующем resolver; scan_levels знает сам лист. Неизвестное соседнее имя ci.* сохраняет М-0: предупреждение по точному пути, rc0, в merged не попадает.

И2. При успешном resolver в merged ci.value.requiredChecks побайтно эквивалентен объявленному JSON-объекту, ci.origin=repo; ci.workflow сохранён. Лист отсутствует — в merged его нет. Gate при существующем harness.project.json вызывает полный resolver до принятия CI, проксирует отказ именованно (CI_REQUIRED_CHECKS_PROFILE); при отсутствии файла использует умолчание И5. Ошибка JSON/слоя не превращается в «ключа нет». HARNESS_PROJECT_LAYER_ROOT — прежний binding, fallback корня как у check_sdacha.sh. Ни чужая инструкция профиля, ни имя проверки не исполняются.

И3. При объявленном ключе gate получает workflow_runs для sha из API actions/runs с head_sha; выбирает максимальный целочисленный id среди точных head_sha==sha и path==эффективный ci.workflow. Event выбранного run должен присутствовать в карте, иначе rc1 CI_REQUIRED_CHECKS_EVENT. Ошибка/отсутствие/неполнота ответа — именованный отказ, не выбор другого события. GITHUB_EVENT_NAME вызывающего не источник. Допустимо получить все страницы либо отказать на неполной странице; принять усечённый ответ как полный нельзя. Без ключа дополнительный event-запрос не нужен.

И4. Check-runs проверяемого sha — непустой полный список; total_count — целое (не bool), равно числу полученных элементов. Записи завершены; conclusion вне {success,skipped}, включая failure/cancelled/neutral/null/pending, — отказ. Обязательное имя активного события должно присутствовать и все совпавшие записи иметь success. Сравнение литеральное: ровно имя либо имя + литеральное ` (` как начало matrix-display (сохранённый формат 087). Произвольный префикс/подстрока не совпадает. Отсутствующий/пропущенный активный итог — rc1 CI_REQUIRED_CHECKS_REQUIRED с его именем. Успех другой проверки не заменяет требуемую, в том числе при отсутствии skipped.

И5. Нет ключа (включая репозиторий без профиля) — все НЕпропущенные проверки должны быть success, таких проверок минимум одна. Не требуется legkij, не вызывается доказательство тяжёлого для skipped. Пустой/весь skipped ответ — отказ, а не вакуумная зелень. Есть ключ — skipped явно неактивных итогов из И3 не требует reuse-доказательства; при любом другом skipped нужен настоящий `ci_klass.sh dokaz sha` из корня: прежние rc0→зелень, rc1→отказ «тяжёл…», rc2→отказ «CI не ответил». Грамматика и доверие артефакту 087 И-3 неизменны. Карта станции в harness.project.json: {"push":"legkij","pull_request":"legkij"}.

И6. Прежние шаги разрешения sha, достижимости origin/main, извлечения GitHub repo, раздельные трубы и GITHUB_TOKEN иначе GH_TOKEN сохранены; имя sha из аргумента, не HEAD cwd. --check-row 098 не меняется. Никакого исполняемого литерала legkij в check_ci_gate.sh (включая диагностику); имя живёт в профильных данных, комментарии истории допустимы. Отчёт 227 остаётся read-only. Проверяющий не пишет в репозиторий субъекта; scratch, журналы подставного API живут снаружи его дерева.

## Совместимость

Все строки ПЕРЕСЕЧЕНИЕ ниже относятся только к И1–И6: перенос источника данных; неизменные обязательства сохраняются. Полный снимок каждого высшего frozen-контракта удостоверен commit/blob/sha256 в source.json, не живыми тегами следующего запуска.

087/2 И-6 (frozen commit 7c35e8b9ac2e9fb772d05a54fb07cbf06d6fd632): для внешних проектов БЕЗ ключа его требование legkij и dokaz при skipped ОСОЗНАННО заменяется И5 по слову владельца R-0114 (Ш-5 пункты 1–2). Для объявленной карты альтернативные итоги различаются событием по И3–И5. Для станции карта legkij/legkij сохраняет proof при любом skipped. Не меняются 087 И-1…И-5, И-7…И-10, формат артефакта, 071/3 И8, 098 writer и 122. Уточнение дерева: при проектировании высший доступный тег 087 — /2; упомянутый заданием /3 в этой копии отсутствует, как установленный факт он не заявляется.

ТРЕБУЕТСЯ-РЕШЕНИЕ-ВЛАДЕЛЬЦА: буквальное «станция: на всех прежних входах rc/вывод равны» несовместимо с обязательным активным итогом: старый all-success без legkij давал rc0, И4 обязан дать rc1. Рекомендация — признать это усиление на входах с отсутствующим итогом; сохранить прежний байтовый канон на полных станционных входах с итогом, reuse, отсутствии/API-отказе доказательства. Контракт и батарея завершены по рекомендуемому варианту, но это не самовольная строка РАЗРЕШИЛ и не разрешение заморозить неразрешённую смену смысла. Отдельно требуется согласовать правило неактивных итогов из Frontier при круге критика, без добавления второго ключа.

Потребители И-6 и миграция входов:
- scripts/check_ci_gate.sh — единственный исполняемый читатель буквального имени в вердикте. Его callers получают политику ROOT; профили внешних проектов, желающих сохранить старое обязательство, явно объявляют requiredChecks. Внешние репозитории здесь не правятся; риск отсутствующей миграции ловят critic/reviewer по выбранному проектному профилю.
- fixtures/ci_b_087/red_ci_b_087.sh Б1, его _toy.sh и world-строитель _orakul.py — станционные входы должны ЯВНО получить карту станции и валидный профиль/слой; fake API дополняется event/head_sha/path/id и status, не меняет прежние rc/ожидания. Model/check_ci_gate.sh 087 — историческая самостоятельная модель, не мигрируется и не считается production. Полярность старых Б1 сохраняется. _orakul.py меняется только в построителе мира, не судящие предикаты/хеш.
- fixtures/check_ci_gate/_repo.sh — legacy входы без профиля остаются умолчанием; положительный ответ дополняется status=completed (фактическая схема API), прежние негативные причины и case-файлы не меняются.
- fixtures/ci_gen_083/, ci_weights_114/, scripts/ci_vesa.sh, check_ci_weights.sh, measure_ci_weights.sh, run_ci_lane.sh, verify_ci_parity.sh — legkij обозначает вид строки/джобу/лог workflow 087, не fallback gate; не меняются.
- Прочие файлы полного census source.json.legkij_consumers (в том числе contracts/, check_charter/check_zones, snapshots/stabs 136/158/200/207/210/211/235 и ops_server) используют имя в истории, данных, workflow/parity либо диагностике, не читают requiredChecks и не полагаются на default gate. Каждый путь перечислен в source.json; исторические frozen-тексты и закреплённые snapshots не переписываются.

ТРЕБУЕТСЯ-РЕШЕНИЕ-ВЛАДЕЛЬЦА: требование убывания report_zashivki от удаления legkij не выражено действующим config/zashivki.json (его pattern считает Complior и .harness/, но не legkij). Рекомендация — сохранить frozen-словарь 227; предъявить оба сырых отчёта без ложного обещания их убывания, а предметное убывание мерить независимыми исполняемыми токенами gate до/после. Расширение словаря 227 либо удаление других зашивок — отдельное слово/предмет, не скрытая правка 243.

## Проверяемый шов и демаркация

Публичные bash scripts/check_ci_gate.sh ROOT SHA и bash scripts/profile_resolver.sh --repo ROOT. Реальный Git DAG с собственным .git и bare origin; URL GitHub только для штатного разбора repo, сеть всегда перехватывает curl в PATH. API-журнал не содержит токенов: только URL и булев признак синтетического заголовка. Ответы — JSON GitHub check_runs/workflow_runs/artifacts; значения событий/имён по И1, на неконформном вводе требуется именованный отказ. Валидный контрпример: расхождение на конформном входе, устойчивое к замене repoId, SHA, имени итога, пути/cwd и порядка данных в пределах И1–И6. Нельзя требовать отказа за значение, разрешённое грамматикой.

Ожидания rc, содержимое профиля, эталон старого CLI и Git/файловый эффект снимаются в память ДО субъекта. Закреплённая installation BASE=93a6a3d47584daa0562fba04724525761d4e14e2, извлечённая git archive, не зависит от живых refs/origin установки. Будущая собственная версия и чужой frozen-тег в собственном Git-мире не меняют вердикт; честные соседи остаются проверены. Отсутствующий снимок, runtime, timeout, неуникальный якорь модели/мутации или пустой каталог — rc2 NOT_IMPLEMENTED, не предметная краснота и не пойманный стаб. Н-39: связи живут исключительно в model.LINKS; контракт замораживает инварианты/команды, а не состав клеток и текстовых якорей.

## Приёмочный критерий

B — bash fixtures/workshop_project/ci_required_checks_243/red_ci_required_checks_243.sh. TMPDIR каждого прогона — <копия>/tmp/j.

Дано прежнее production; когда B --repo .; тогда rc1 с адресным RED мобильного success/skipped и default, не ошибка построителя. Дано честная модель на реальном CLI; когда B --model; тогда rc0, FAILURES 0. Дано стаб-пак; когда B --stabs; тогда rc0, FAILURES 0; каждый адресно различим и имеет честного зелёного соседа.

- `bash fixtures/workshop_project/ci_required_checks_243/red_ci_required_checks_243.sh --repo .` → красная: RED

Дано реализованный носитель; когда B --repo .; тогда rc0: обе ветви событий мобильного стенда зелены, их негативные пары — отказ с именем активного итога, станционные proof/no-proof/API и полный прогон сохраняют прежние rc/трубы; битый/неполный API, неконформный профиль и неприменимое событие отказаны. Когда B --catalog либо B --sintaksis; тогда rc0, каталог непуст и уникален, Python compile и штатный validate_std bash не находят нарушения.

Правила формы: fixtures/workshop_project/ci_required_checks_243/context.py; bash scripts/check_ceilings.sh .; bash scripts/check_spec_ready.sh . contracts/243-sh5a-ci-required-checks.md; bash scripts/check_provodka.sh . contracts/243-sh5a-ci-required-checks.md; bash scripts/check_precision_gate.sh . contracts/243-sh5a-ci-required-checks.md; bash scripts/check_sdacha.sh . contracts/243-sh5a-ci-required-checks.md --run — каждый rc0. pre_critic запускает только orchestrator.

После реализации: прежние scoped семьи 087 Б1, verify_antiplacebo --scope check_ci_gate, parsing_hygiene profile_resolver и штатные 071 контроли — rc0 без ослабления ожидаемых негативных причин. Результат отчёта bash scripts/report_zashivki.sh ДО/ПОСЛЕ записывается сырым JSON; независимая токенизация bash/Python исполняемой части gate даёт число литералов legkij ДО>0, ПОСЛЕ=0. Architect предъявляет ПОСЛЕ только на честной disposable-модели, не выдаёт её за реализованный production.

CI-step check:ci-required-checks-243-family-selftest после реализации вызывает B --repo ., B --stabs, B --catalog, B --sintaksis и context.py; каждый rc0. Строка step, замер, gen_ci_steps --write/--check — orchestrator. Никаких CI-ярлыков, отключений проверок и преждевременного добавления красного production в CI.

## Зоны и проводка

ЗОНА architect: contracts/243-sh5a-ci-required-checks.md fixtures/workshop_project/ci_required_checks_243/
ЗОНА implementer: scripts/check_ci_gate.sh scripts/profile_resolver.sh harness.project.json fixtures/ci_b_087/_toy.sh fixtures/ci_b_087/_orakul.py fixtures/check_ci_gate/_repo.sh
ЗОНА orchestrator: registry/ci-steps.tsv registry/ci-zamery.tsv .github/workflows/ci.yml
ЗОНА critic: verdicts/critic/
ЗОНА adversary: verdicts/adversary/
ЗОНА reviewer: verdicts/review/

ПРОВОДКА:
- guard=scripts/check_ci_gate.sh
ПРОВОДКА-ЭНФОРСМЕНТ: перенос источника политики существующей CI-двери, не новая поведенческая норма роли. Реальные callers двери неизменны; selftest подключается orchestrator тем же PR после реализации.

## Предпосылки

ПРЕДПОСЫЛКИ:
- setting Git, bash, Python3 с tarfile extraction filter, jq, curl и pinned shellcheck из ops/server/validators.tsv доступны в Linux CI.
- setting GitHub Actions и чтение checks/actions публичного repo либо GITHUB_TOKEN/GH_TOKEN с contents:read, checks:read, actions:read; новых secrets, variables, environments и branch-protection настроек нет.
- setting Профиль станции и валидный project layer мигрируют вместе с gate; внешние профили меняет владелец своего проекта до обновления установки, если им нужна прежняя политика.

## Модель угроз

Представление — JSON, стандартные jq/JSON parsers, байт данных не используется как разделитель; терминатор — точный конец JSON/имени. Структурные поля: события/имена И1, workflow-path прежней грамматики resolver, sha=40hex Git, id=целое, status/conclusion — допустимые GitHub значения; malformed/неполнота дают отказ. Untrusted имя сравнивается с untrusted API-именем литерально, не regex/glob из данных.

ЗАЩИЩАЕТ:
- От станционного fallback в чужом проекте, неверного активного итога, неприменимого/старого/чужого события, потерянного или пропущенного required check.
- От принятия неизвестного/неполного API за зелёное и превращения битого/неправильно размещённого известного ключа в умолчание.
- От потери доказательства reuse станции и от выполнения данных профиля как shell-кода.

НЕ ЗАЩИЩАЕТ:
- Подмена доверенного API, curl/git/runtime или workflow участником с правом записи: граница прежнего 087; ловцы — изоляция, GitHub permissions, reviewer.
- Криптографическое происхождение общих check-runs и глобальный аудит всех Actions-перезапусков — прежняя граница g087; writer098 сохраняет свою отдельную проверку происхождения, ловец reviewer.
- Остальные ходы Ш-5 (preDone arch, удаление скриптов, ci.workflow-warning, pack.maxBytes, мобильный UI/kit) — следующие контракты по очереди orchestrator, не скрытое расширение 243.

## Пересечения

ПЕРЕСЕЧЕНИЕ architect: contracts/243-sh5a-ci-required-checks.md — 993 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/ci_required_checks_243/ — 054 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/ci_required_checks_243/ — 055 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/ci_required_checks_243/ — 105 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: fixtures/ci_b_087/_orakul.py — 087 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: fixtures/ci_b_087/_orakul.py — 219 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: fixtures/ci_b_087/_toy.sh — 087 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: harness.project.json — 095 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: harness.project.json — 097 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: harness.project.json — 162 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: harness.project.json — 229 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: harness.project.json — 234 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: harness.project.json — 996 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_ci_gate.sh — 087 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_ci_gate.sh — 094 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_ci_gate.sh — 098 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_ci_gate.sh — 992 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: scripts/profile_resolver.sh — 054 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: scripts/profile_resolver.sh — 055 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: scripts/profile_resolver.sh — 057 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: scripts/profile_resolver.sh — 059 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: scripts/profile_resolver.sh — 094 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: scripts/profile_resolver.sh — 095 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: scripts/profile_resolver.sh — 097 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: scripts/profile_resolver.sh — 112 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: scripts/profile_resolver.sh — 171 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: scripts/profile_resolver.sh — 184 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: scripts/profile_resolver.sh — 226 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: scripts/profile_resolver.sh — 229 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: scripts/profile_resolver.sh — 234 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: scripts/profile_resolver.sh — 992 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ implementer: scripts/profile_resolver.sh — 996 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 002 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 003 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 004 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 005 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 006 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 007 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 008 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 011 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 015 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 016 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 020 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 021 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 027 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 036 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 038 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 039 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 040 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 043 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 045 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 057 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 058 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 059 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 060 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 062 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 063 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 070 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 071 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 072 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 078 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 083 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 084 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 087 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 090 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 092 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 093 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 094 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 095 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 099 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 100 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 109 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 110 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 112 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 114 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 140 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 141 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 142 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 145 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 146 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 147 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 148 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 149 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 153 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 154 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 157 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 158 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 159 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 163 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 166 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 167 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 168 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 169 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 170 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 171 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 172 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 173 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 174 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 175 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 177 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 178 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 181 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 182 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 184 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 185 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 186 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 187 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 188 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 189 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 190 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 191 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 192 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 193 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 195 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 196 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 197 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 198 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 199 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 200 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 201 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 203 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 204 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 205 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 206 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 207 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 208 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 209 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 210 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 211 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 212 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 217 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 218 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 219 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 221 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 222 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 223 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 224 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 226 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 227 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 228 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 229 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 231 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 232 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 233 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 234 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 235 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 236 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 238 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 239 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 241 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 994 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 995 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 996 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 997 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 998 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 083 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 084 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 087 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 090 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 092 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 093 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 094 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 095 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 103 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 110 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 112 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 113 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 114 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 140 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 141 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 142 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 143 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 145 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 146 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 147 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 148 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 149 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 153 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 154 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 157 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 158 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 159 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 163 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 166 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 167 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 168 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 169 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 170 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 171 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 172 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 173 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 174 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 175 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 177 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 178 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 181 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 182 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 184 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 185 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 186 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 187 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 188 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 189 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 190 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 191 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 192 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 193 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 195 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 196 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 197 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 198 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 199 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 200 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 201 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 203 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 204 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 205 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 206 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 207 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 208 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 209 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 210 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 211 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 212 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 217 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 218 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 219 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 221 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 222 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 223 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 224 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 226 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 227 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 228 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 229 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 231 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 232 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 233 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 234 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 235 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 236 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 238 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 239 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 241 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 994 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 995 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 996 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 997 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 998 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 114 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 140 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 141 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 142 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 143 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 145 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 146 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 147 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 148 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 149 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 153 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 154 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 157 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 158 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 159 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 163 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 166 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 167 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 168 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 169 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 170 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 171 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 172 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 173 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 174 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 175 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 177 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 178 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 181 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 182 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 184 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 185 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 186 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 187 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 188 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 189 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 190 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 191 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 192 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 193 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 195 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 196 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 197 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 198 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 199 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 200 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 201 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 203 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 204 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 205 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 206 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 207 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 208 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 209 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 210 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 211 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 212 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 217 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 218 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 219 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 221 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 222 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 223 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 224 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 226 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 227 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 228 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 229 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 231 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 232 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 233 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 234 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 235 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 236 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 238 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 239 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 241 ci243 (§Совместимость)
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 995 ci243 (§Совместимость)

## Незаполненные требования:
нет
