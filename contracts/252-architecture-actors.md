# Контракт 252 — дверь L1: закоммиченный critic и независимые акторы

ПРОДУКТ: станция
КЛАСС ЗАДАЧИ: кодовый — architect сдаёт контракт, модель и красную батарею; production после freeze реализует implementer.
КЛАСС РИСКА: рисковый — полномочия допуска слияния, авторизация/безопасность защищённого архитектурного репозитория.
АРХИТЕКТУРА: н/п — станционная дверь допуска, не изменение продуктовых операций 188.
СДАЧА: fixtures/workshop_project/architecture_actors_252/SDACHA.md
КОНТЕКСТ: задание task-252-architect.md и уточнение оркестратора 10.12; PR #32 a3ka/CompliorOS-architecture не проходит шаги 2–3 двери 186 при единственном GitHub-аккаунте a3ka. Это недостижимый допуск честной работы, не основание сливать вручную. BASE=1304c788278bb0efbb53eec3a9cfaaef6b9fdcbf — текущий origin/main из дерева; числа HANDOFF не актуальны. Порядок задаёт kontrol.

## Существующее

- scripts/merge_architecture_pr.sh уже проверяет COMPLIOR, назначение critic, все страницы check-runs, происхождение architecture run, чистый checkout точного head, baseline PASS, L2/L3 и match-head. Повторять эту дверь с другим именем не надо. Модель build.py меняет только её вход и шаги 2–3 в закреплённом BASE; старые части выполняются тем же кодом.
- frozen/contracts/186/3, contracts/186-hranitel-arhitektury.md §Предмет и последовательность, пункт 4 (строка 77 замороженного блоба — маркер FROZEN186_DOOR_LINE печатает red_actors_252_context.py), и §Дельта v+1 уже требуют независимого суда, строгой полной строки модели и head-пина. Копии точных commit/blob/sha256 источников — source.json/context.json этой семьи; они читаются из Git, не рабочего дерева архитектуры.
- scripts/models_actual.sh --tsv --bind --session ID даёт реальное свидетельство роли, модели, allowed|denied, session и object; session — basename JSONL без расширения. scripts/check_sud_model.sh --verdict critic --trace TSV --object HEAD --session ID уже связывает суд с ролью/сессией/объектом; scripts/roles.ts — резолвер назначений. 104 задаёт привязку, 166 разрешает совпадение МОДЕЛЕЙ разных акторов. Ни 104, ни 166 не требуют разных аккаунтов GitHub. Батарея зовёт оба настоящих инструмента на синтетических JSONL, не их двойники.
- verdicts/critic/ материализует результаты судов в харнессе; первая строка accept, OBJECT=sha40 и СУД-строка уже приняты. Включение вердикта в судимый архитектурный PR с OBJECT=его конечный head невозможно: новый коммит меняет этот head. Поэтому внешний носитель вердикта — dev-harness, а объект — внешний архитектурный репозиторий. Это проектное решение, не исключение для одного PR.
- architecture_steward_186/{door_probe.py,door_control.py,red_architecture_186.sh} — существующий fake-gh/Git-мир. Новая семья сохраняет тот же шов CLI, настоящий Git и baseline-адаптер npm; сеть не используется. Поиск scripts/, roles/, fixtures/ выявил одного production-потребителя CLI в roles/orchestrator.md и старый door_probe.py. Их миграция и производный .omp/agents/orchestrator.md перечислены в implementer-зоне; исторические замороженные тексты не редактируются.

## Frozen-совместимость и требуемое решение

Требуется слово владельца на адресную замену frozen 186 И-х (шаги 2–3 двери). В 186 нет нумерованных И1…; точный адрес — frozen/contracts/186/3:contracts/186-hranitel-arhitektury.md, §Предмет и последовательность, пункт 4, предложения «identity автора PR не равна сливающему» и «получает с GitHub … accept … автором вердикта, отличным от автора PR», плюс их транспортная конкретизация в шагах 2–3 scripts/merge_architecture_pr.sh:14–32 из BASE. Это ДВА заменяемых обязательства:

1. Неравенство GitHub identity автора PR/оператора заменяется попарным неравенством session-id автора ветки, critic и сливающего orchestrator по реальной трассе. Роль автора — architect либо architecture-steward. Одинаковая модель и один GitHub-аккаунт разрешены; самосуд и авторское слияние — нет.
2. GitHub review APPROVED заменяется закоммиченным critic accept в dev-harness на точный head архитектурного PR, прочитанным из разрешённого коммита харнесса, с реальным check_sud_model. GitHub review, файл рабочего дерева и коммит в самом архитектурном PR не являются альтернативными источниками допуска. ARCH_CRITIC_LOGINS удаляется как устаревший интерфейс, не сохраняется шимом.

Строгое литеральное сравнение полной назначенной модели 186 сохраняется ДО check_sud_model: более широкая bare-эквивалентность 173 и разрешённый fallback 104 не расширяют допуск двери. CRITIC_MODEL_UNRESOLVED остаётся rc1, не fallback. Все прочие обязательства 186, в том числе checkout/CI/baseline/L2/L3, роли хранителя, post-merge pin 4а и правила GitHub-репозитория, НЕ заменяются. Открытый запрос: forks/252-frozen186-actors.md, ОТВЕЧЕНО: нет; freeze без слова владельца запрещён.

## Интерфейс и грамматика

Канонический вызов (флаги по одному, в указанном порядке; старый двухаргументный API удаляется):

```text
bash scripts/merge_architecture_pr.sh PROJECT PR --evidence-ref SHA40 --verdict PATH --author-session AUTHOR --critic-session CRITIC --merger-session MERGER
```

PROJECT — существующий корень checkout архитектуры; PR — положительное десятичное число. SHA40 — `[0-9a-f]{40}`, не символический ref и не abbreviated SHA. PATH — ровно `verdicts/critic/architecture-<PR>-<headRefOid>.md`; закрытый алфавит имени `[a-z0-9./-]`, никакого произвольного пути, `..`, абсолютного пути или symlink. Каждый session-id — непустой `[A-Za-z0-9._-]+`; сравнение строк только буквальное. Повтор/пропуск/лишний флаг и неконформный аргумент — EVIDENCE_ARGUMENT_INVALID, rc1, без merge. Репозиторий архитектуры задаётся прежним ARCH_REPO/default; REPOSITORY вердикта должен совпадать буквально, не по похожему имени.

Коммит --evidence-ref обязан существовать и быть предком И HEAD харнесса самой двери, И его refs/remotes/origin/main. Канонический корень харнесса — realpath файла двери, не cwd и не каталог симлинка. За доверенный origin/main отвечает уже разрешённая установка станции; дверь не fetch-ит неизвестный origin и не читает альтернативный checkout. Читается только regular blob режима 100644 через `git show SHA40:PATH`; коммит, где файл есть, но не в дереве разрешённого SHA40, не засчитывается. Грязный файл харнесса не замещает blob; он не обязан совпадать с blob. Грязь архитектурного checkout, напротив, остаётся запретом 186.

Каноническая шапка LF/UTF8, позиции первых строк фиксированы; после СУД — пустая строка и произвольная пояснительная часть без повторных строк OBJECT=/REPOSITORY=/PR=/AUTHOR_SESSION=/СУД:

```text
accept
OBJECT=<headRefOid>
REPOSITORY=a3ka/CompliorOS-architecture
PR=<PR>
AUTHOR_SESSION=<AUTHOR>
СУД: repo=a3ka/CompliorOS-architecture; предмет=COMPLIOR-<NNN>; фаза=L1; роль=critic; вызов=<round>/<limit>; модель-план=<MODEL>; предыдущий=нет; исключение=нет; сессия=<CRITIC>; модель-факт=<MODEL>; SHA=<headRefOid>

```

СУД содержит ровно эти имена, каждое один раз; порядок полей свободен, после `;` допускаются SPACE/TAB. Разделитель `;` и LF не входят в значения. Пробелы внутри/вокруг ЗНАЧЕНИЯ модели не нормализуются. MODEL — полная строка назначения critic из реестра двери; алфавит `[A-Za-z0-9._/@:-]+`, непробельный. SHA, repo, предмет и session совпадают с объектом/PR/трассой буквально. round/limit — положительные десятичные числа; предыдущий — `нет` либо `verdicts/critic/[A-Za-z0-9._-]+.md`; исключение — `нет` либо `SANKCIJA-[A-Za-z0-9._-]+`. Это транспорт уже учтённого суда, а не новый механизм санкции/счёта кругов. FAIL, ESCALATE и любой иной первый токен не accept.

Роли/флаги/поля TSV не переизобретаются: только models_actual --tsv --bind --session, пять TAB-полей, session буквально выбранный. У critic каждая строка allowed, модель равна полной назначенной модели, object=headRefOid, затем настоящий check_sud_model --verdict critic --trace … --object HEAD --session CRITIC --root HARNESS. У автора/мержера — allowed и соответствующая роль, object — штатный SHA40 либо `-`: их исходное задание не обязано знать будущий head (иначе возникла бы ещё одна самоссылка); к head привязан именно СУД critic. Отсутствие сессии, адаптера, рантайма или неразбор TSV — rc2 DOOR_INFRA_ERROR, не разрешение и не поимка стаба.

AUTHOR_SESSION в разрешённом critic-блобе — аттестация того, какая рабочая сессия подготовила ветку. Выбор session-id оператора и подлинность трасс — доверенный станционный контекст, не GitHub-login и не произвольное утверждение автора архитектурного PR. Дверь сверяет доказательство ролей/независимости, а не криптографически доказывает личность процесса или происхождение каждой записи файла; это граница угроз, не обещание, выводимое из наличия OBJECT.

## Инварианты

И1. При одном GitHub-аккаунте, закоммиченном разрешённом accept на head, полном СУД/подтверждённой трассе и трёх различных session-id честный L1 проходит. Critic/author/merger с одинаковыми моделями также проходит (166). Чужой OBJECT → VERDICT_OBJECT_MISMATCH; FAIL/ESCALATE → NO_CRITIC_ACCEPT_ON_HEAD; одинаковые session-id → ACTORS_NOT_INDEPENDENT; подмена PR/repo/author → VERDICT_BINDING_MISMATCH; неконформная шапка/поля → CRITIC_VERDICT_INVALID. Каждый отказ rc1 без merge.

И2. Только blob из разрешённого evidence-ref: отсутствующий/не в том дереве файл → NO_COMMITTED_CRITIC_VERDICT; недостижимый evidence-ref → EVIDENCE_REF_NOT_AUTHORIZED. Незакоммиченный accept не чинит committed FAIL; незакоммиченный FAIL не отменяет committed accept. Вердикт в архитектурном PR не нужен и не читается. Полномочный коммит не обязан быть tip: предок HEAD и origin/main с более поздним своим коммитом/чужим frozen остаётся допустимым.

И3. Модель-факт/план равны полному назначению critic байтово. Подмена → CRITIC_MODEL_MISMATCH; отсутствие назначения → прежний CRITIC_MODEL_UNRESOLVED. Неверный object/role/model/allowed в trace → ACTOR_TRACE_MISMATCH; отказ реального model gate → CRITIC_TRACE_REJECTED. Назначения берутся из реестра двери и существующего резолвера, без списка фамилий/семейств или env-override. Контроль перестановки реестра не меняет код.

И4. Шаги 1,4–7 старой двери исполняются без ослабления: один COMPLIOR, все страницы completed+success, architecture/github-actions, checkout ровно head и чист, npm check baseline PASS, L2/L3 не сливаются, один `gh pr merge … --merge --match-head-commit head`. Ошибка до merge оставляет HEAD/refs/индекс/файлы архитектуры и доказательств неизменными. Никакого fallback на ручной merge, legacy GitHub-review или старую двухаргументную дверь.

И5. Батарея строит собственные Git-репозитории, управляемый origin/main и синтетические JSONL. Ожидаемые rc, причины, SHA, before-fingerprint живут в памяти проверяющего до субъекта. Честная модель проходит тот же CLI, каждый стаб различается своим входом по коду build.LINKS; инфраструктурный rc2 не засчитывается как поимка. --model не подменяет production. Пин BASE отсутствует → rc2 NOT_IMPLEMENTED. Постоянная батарея не зависит от будущих live tags/origin установки.

Конформный контрпример: отдельные Git-миры, документированная шапка/СУД, JSONL модели, штатные PR/check-runs и базовый npm-отчёт. Валидность = инвариантность к значениям SHA/session/model при сохранении отношений И расхождение на таком входе. Мутации только удаляют/заменяют существующие операции модели; частный запрет неизвестного значения не расширяет предмет.

## Приёмочный критерий

B = bash fixtures/workshop_project/architecture_actors_252/red_actors_252.sh. Все команды СОЛО последовательно в env -i PATH станции, HOME=<cwd>/tmp/h, TMPDIR=<cwd>/tmp/t, LANG=C.UTF-8, VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck. Каталог клеток/привязки — исполняемый probe.py/build.LINKS, не frozen-перечень примеров.

- Дано честный контроль; когда B --model; тогда rc0 FAILURES 0, положительные миры действительно создают двухродительский merge принятого head; каждый отказ имеет собственную причину без merge. Поддерживаются steward/architect, одинаковые модели разных акторов, renamed sessions, detached, перестановка реестра и более поздние коммиты/заморозка харнесса.
- Дано тот же полный контроль и адресные мутации; когда B --stabs; тогда rc0 FAILURES 0, каждое NAMED_RED true и HONEST_NEIGHBOR true; неуспех инструмента не считается красным предъявлением.
- Дано production до реализации; когда B --legacy; тогда rc0 EXPECTED_REFUSAL с субъектным AUTHOR_IS_MERGER rc1 на одном аккаунте, не повтор живого PR. Когда B --repo .; тогда rc1 RED: старый CLI не принимает evidence-параметры, это честная интерфейсная краснота, не ложная реализация. После implementer та же B --repo . → rc0 FAILURES 0, --legacy остаётся только историческим воспроизведением BASE.
- `bash fixtures/workshop_project/architecture_actors_252/red_actors_252.sh --repo . --case one-account` → красная: RED
- Правило: B --catalog; B --sintaksis; fixtures/workshop_project/architecture_actors_252/red_actors_252_context.py; bash scripts/check_threat_model.sh . contracts/252-architecture-actors.md — каждый rc0, непустые источники/пересечения, MISSING 0 EXTRA 0, shellcheck/bash -n/ast без pycache. Контекст закрепляет источники по BASE, новые live refs не меняют результат.
- Правило формы: bash scripts/check_spec_ready.sh . contracts/252-architecture-actors.md; bash scripts/check_provodka.sh --grammar . contracts/252-architecture-actors.md; bash scripts/check_sdacha.sh . contracts/252-architecture-actors.md --run — каждый rc0. Сухой полный check_provodka до done исполняется и честно фиксирует отсутствие будущей CI-проводки. pre_critic запускает orchestrator на закоммиченном кандидате.
- Правило регресса: до реализации bash fixtures/workshop_project/architecture_steward_186/red_architecture_186.sh --repo . → rc0; после миграции старого probe тем же implementer — та же команда rc0, но проверки GitHub-identity/review переведены на новые акторы/committed evidence. Все остальные door-клетки (включая строгие модели/симлинк реестра/неразрешимые алиасы/checkout) сохраняют исходное различение; роли/pin вообще не меняются. Точная историческая матрица/пин её источника сохранены в source.json, замена не означает удаление отрицательных ветвей.
- Правило подключения: orchestrator добавляет check:architecture-actors-252-family-selftest, B --repo ., --model, --stabs, --catalog, --sintaksis и red_actors_252_context.py, фактический замер; gen_ci_steps.sh --write/--check и полный check_provodka → rc0 до done. До реализации красная production в CI не подключается. Реальный merge не делается батареей; после реализации первая штатная дверь на внешнем архитектурном PR требует уже доступных ролей/трасс/прав станции.

## Зоны и исполнение

ЗОНА architect: contracts/252-architecture-actors.md fixtures/workshop_project/architecture_actors_252/ forks/252-frozen186-actors.md
ЗОНА implementer: scripts/merge_architecture_pr.sh fixtures/workshop_project/architecture_steward_186/door_probe.py roles/orchestrator.md .omp/agents/orchestrator.md
ЗОНА orchestrator: registry/ci-steps.tsv registry/ci-zamery.tsv .github/workflows/ci.yml
ЗОНА critic: verdicts/critic/
ЗОНА adversary: verdicts/adversary/
ЗОНА reviewer: verdicts/review/

Порядок: architect → critic → независимое подтверждение класса форка/слово владельца и план → freeze → implementer → CI orchestrator → adversary → reviewer → land/done. Если gate требует слово до critic, orchestrator сначала получает его. Авторская пачка production не меняет. check_sud_model/models_actual/roles.ts используются существующие, в зону правок не входят. Implementer мигрирует только указанный CLI-потребитель роли/его производную и transport/world старого door_probe (не ослабляя матрицу), удаляет старый login allowlist и GitHub-review маршрут; дополнительных библиотек не требуется. Документация интерфейса — шапка двери и адресная строка роли; новые общие нормы ролей не вводятся.

<!-- BEGIN FROZEN CENSUS -->
ПЕРЕСЕЧЕНИЕ architect: contracts/252-architecture-actors.md — 993 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/architecture_actors_252/ — 054 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/architecture_actors_252/ — 055 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/architecture_actors_252/ — 105 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ architect: forks/252-frozen186-actors.md — 029 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 002 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 003 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 005 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 010 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 011 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 037 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 050 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 061 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 068 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 069 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 124 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 166 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 167 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 169 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 171 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 172 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 186 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 188 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 192 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 199 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 215 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 222 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 229 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 237 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 244 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 998 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: fixtures/workshop_project/architecture_steward_186/door_probe.py — 054 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: fixtures/workshop_project/architecture_steward_186/door_probe.py — 055 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: fixtures/workshop_project/architecture_steward_186/door_probe.py — 105 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: fixtures/workshop_project/architecture_steward_186/door_probe.py — 186 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 005 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 008 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 010 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 011 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 012 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 015 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 026 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 027 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 028 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 029 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 031 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 037 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 038 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 050 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 061 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 068 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 069 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 072 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 074 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 094 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 095 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 099 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 100 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 104 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 124 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 166 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 167 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 169 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 171 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 172 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 182 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 186 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 188 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 192 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 199 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 215 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 222 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 229 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 237 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 244 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 246 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 998 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/merge_architecture_pr.sh — 186 адресная замена только шагов 2–3 двери 186 по слову владельца; остальные ограничения сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 002 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 003 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 004 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 005 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 006 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 007 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 008 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 011 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 015 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 016 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 020 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 021 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 027 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 036 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 038 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 039 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 040 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 043 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 045 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 057 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 058 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 059 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 060 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 062 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 063 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 070 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 071 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 072 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 078 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 083 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 084 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 087 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 090 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 092 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 093 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 094 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 095 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 099 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 100 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 109 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 110 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 112 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 114 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 140 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 141 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 142 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 145 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 146 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 147 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 148 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 149 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 153 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 154 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 157 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 158 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 159 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 163 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 166 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 167 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 168 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 169 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 170 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 171 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 172 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 173 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 174 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 175 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 177 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 178 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 181 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 182 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 184 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 185 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 186 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 187 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 188 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 189 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 190 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 191 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 192 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 193 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 195 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 196 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 197 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 198 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 199 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 200 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 201 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 203 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 204 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 205 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 206 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 207 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 208 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 209 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 210 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 211 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 212 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 217 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 218 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 219 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 221 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 222 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 223 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 224 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 226 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 227 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 228 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 229 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 231 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 232 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 233 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 234 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 235 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 236 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 238 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 239 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 241 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 242 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 243 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 244 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 245 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 246 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 248 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 249 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 250 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 994 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 995 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 996 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 997 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 998 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 083 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 084 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 087 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 090 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 092 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 093 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 094 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 095 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 103 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 110 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 112 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 113 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 114 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 140 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 141 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 142 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 143 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 145 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 146 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 147 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 148 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 149 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 153 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 154 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 157 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 158 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 159 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 163 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 166 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 167 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 168 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 169 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 170 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 171 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 172 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 173 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 174 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 175 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 177 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 178 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 181 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 182 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 184 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 185 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 186 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 187 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 188 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 189 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 190 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 191 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 192 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 193 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 195 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 196 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 197 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 198 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 199 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 200 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 201 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 203 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 204 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 205 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 206 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 207 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 208 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 209 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 210 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 211 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 212 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 217 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 218 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 219 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 221 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 222 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 223 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 224 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 226 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 227 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 228 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 229 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 231 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 232 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 233 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 234 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 235 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 236 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 238 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 239 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 241 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 242 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 243 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 244 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 245 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 246 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 248 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 249 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 250 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 994 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 995 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 996 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 997 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 998 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 114 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 140 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 141 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 142 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 143 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 145 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 146 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 147 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 148 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 149 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 153 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 154 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 157 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 158 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 159 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 163 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 166 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 167 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 168 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 169 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 170 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 171 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 172 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 173 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 174 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 175 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 177 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 178 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 181 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 182 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 184 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 185 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 186 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 187 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 188 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 189 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 190 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 191 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 192 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 193 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 195 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 196 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 197 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 198 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 199 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 200 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 201 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 203 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 204 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 205 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 206 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 207 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 208 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 209 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 210 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 211 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 212 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 217 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 218 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 219 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 221 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 222 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 223 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 224 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 226 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 227 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 228 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 229 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 231 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 232 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 233 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 234 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 235 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 236 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 238 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 239 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 241 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 242 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 243 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 244 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 245 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 246 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 248 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 249 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 250 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 995 только дверь L1 252 и миграция её вызова; чужие строки и обязательства сохраняются
<!-- END FROZEN CENSUS -->

ПРОВОДКА:
- guard=scripts/merge_architecture_pr.sh
ПРОВОДКА-ЭНФОРСМЕНТ: enforcement уже существующей независимости суда/мержера; красная батарея fixtures/workshop_project/architecture_actors_252/red_actors_252.sh, роли не получают нового общего обязательства. Обновление роли — миграция синтаксиса существующего вызова 186, не самостоятельная норма.

## Модель угроз

ЗАЩИЩАЕТ:
- От подмены verdict рабочим файлом, другой веткой или объектом: blob адресуется полным коммитом харнесса, авторизованным его HEAD и origin/main; PR/head/repo/session сверяются независимо, отрицательные ветви наблюдают отсутствие эффекта.
- От самосуда и авторского слияния при одном GitHub-аккаунте: три session-id различны, роли доказаны настоящим адаптером трасс, critic привязан к точному объекту и назначению реальным model gate; одинаковые модели разных акторов остаются допустимыми.
- От ослабления старых L1-ограничений: отдельные входы CI/pagination/checkout/baseline/L2/L3/title и наблюдаемый merge argv с точным head сохраняют обязательства двери 186, не заменяя их текстовым якорем.
НЕ ЗАЩИЩАЕТ:
- От компрометации доверенной станции: оператор, способный переписать protected origin/main, реестр, скрипты или JSONL, подделывает само основание. Подлинность трасс, фактический автор ветки по committed аттестации critic и принадлежность вызова выбранному merger-session — доверенная граница существующего лаунчера/материализации, не криптографическое свойство этого CLI; ловец reviewer и станционный аудит START.
- От семантически ошибочного critic accept и реальных настроек GitHub: независимый суд/проектный checker и ruleset/MIGRATION.md остаются внешними ловцами. Fake-gh/npm доказывают последовательность и наблюдаемые ограничения, не права аккаунта и не корректность архитектурной модели продукта.
- От всех возможных программных нормализаторов или враждебного рантайма: конечные свидетельства не доказывают универсальную эквивалентность произвольного кода, буквальное сравнение обязано сохраняться; ловцы critic/adversary/reviewer. Отказ сети/рантайма остаётся rc2 без merge.

ПРЕДПОСЫЛКИ:
- setting Требуются git/bash/python3/node/jq/npm/gh, доступ станции к a3ka/CompliorOS-architecture и dev-harness с доверенным origin/main; новое evidence предварительно приземляется в харнесс независимым critic. Разрешённый коммит уже доставлен установке двери, три сессии доступны models_actual. Новых CI secrets/variables/environments нет. Слово владельца на замену двух обязательств frozen186 и подтверждение класса 029 ещё не получены; без них freeze и реальный merge не заявляются.

## Незаполненные требования:
- Слово владельца/подтверждение форка, freeze, production/миграция вызовов, CI-проводка и суды реализации — названные последующие исполнители, не результат авторской пачки. Иных проектных решений исполнителю не оставлено.
