# Контракт 268 v2 — судья FAST на слитой голове PR

Черновик v2 по арбитражу Arbiter268a (§1, §3); сохраняет обязательства frozen/contracts/268/1, кроме адресного критерия сохранения 258 и его границы ниже. Слово владельца на изменение frozen-критерия не получено; до него v2 не принимается и не замораживается.

ПРОДУКТ: станция
КЛАСС ЗАДАЧИ: смешанный — контракт и красная батарея; production после freeze пишет implementer.
КЛАСС РИСКА: рисковый — безопасность: граница допуска судьи и protectedPaths быстрого маршрута.
АРХИТЕКТУРА: н/п — станционная Git-дверь, новых продуктовых операций нет.
КОНТЕКСТ: R-1263 через консультанта m5739; измеренный отказ Unaided-mob PR #23/#35, письмо 1450-status-fast-sudja-slitaya-golova. BASE=aa2b55de0b44a1a1ada7154f39543c4a5c081b89. HANDOFF старее дерева; номер выдан id/CONTRACT/268 и registry/contracts.tsv. В доставленном дереве DRAFT-носителя не было; этот файл создан в назначенной копии.
СДАЧА: fixtures/workshop_project/fast_sudja_slitaya_268/SDACHA.md

ПРЕДПОСЫЛКИ:
- setting Полная Git-история origin/main и объектов PR, Python 3, Bash, Git с merge --no-ff, pinned shellcheck из ops/server/validators.tsv; прежняя среда 258/259/264.
- setting Существующие Actions/permissions/CI остаются; новых secrets, variables, environments и сетевых API не требуется. Origin/main репозитория двери доверен оператором; автор PR его не контролирует.

## Предмет

Восстановить область допуска только судьи FAST в --sudit после настоящего merge PR в опубликованный origin/main, не меняя общий scope(B,H) и рабочие входы. Из истории доверенного origin/main однозначно восстановить M и B=M^1; проверить ОБЕ области B..H и B..M, чтобы protected-изменение самого merge не стало обходом. Неопределённая топология закрывает быстрый маршрут, не угадывает базу.

## Существующее

- scripts/zamok_predmeta.sh:1498/1519 задаёт klass=rabochij/sudja из вида item, не из текста карточки. :1594–1606 выбирает последний рабочий/его ветку, fallback HEAD. :1607 дословно `_ft_base="$(git -C "$REPO" rev-parse --verify --end-of-options 'origin/main^{commit}' 2>/dev/null || true)"`; :1610–1611 вызывает subject-admit. Это tip репозитория двери REPO, не tip рабочего клона. scope():1121–1122 требует B≤H и выдаёт NOT_DETERMINED: refs.base; на M после merge условие ложно.
- 258/2 уже владеет scope, committed карточкой/профилем, make_task/spawn_agent и карточной ногой замка. Его lifecycle-миры держат origin/main перед H и не предъявляют слитую голову. Общий scope, включая пустую дельту, регистр, NUL Git-имена, symlink/gitlink, union политик двух commits и BUILTIN, переиспользуется без изменения.
- 259/2 задаёт done/reviewer и публичный Python CLI; 264/1 проверяет sync-main/canonical merge у done, authoritative base.sha из GitHub уже имеет B≤H. Это иной шов: не чинит --sudit и не даёт разрешения менять fast_done. Миры 264 показывают настоящий merge и evil merge; новый каталог переиспользует этот подход, не API-double вместо Git.
- scripts/gc_agent_branches.sh удаляет слитые ветки; HEAD рабочего после GC может быть M, не H. Не молчаливое признание HEAD PR-головой: новая нога требует равенство выбранного H и OBJECT судьи; удалённая ветка при сохранённом HEAD=H допустима по тем же правилам, HEAD=M при OBJECT=H отказан.
- Поиск выполнен в contracts/, registry/plan.tsv, scripts/, fixtures/ и локальных wip refs. Другого предмета ремонта этой двери не найдено; 258/259/264 решают смежные слои. gh pr list --state all --search '268 FAST' вернул `no git remotes found`: удалённый census недоступен, отсутствие PR не утверждается; перед раздачей сверяет orchestrator. Копия имела detached HEAD; выбрана уже существовавшая назначенная wip/268/Architect268a без изменения базы.
- context.py переиспользует census235, закрепляет commit:path, sha256 и исходные ЗОНА-строки. Наивысшие доступные frozen-владельцы 258/2, 259/2 и 264/1 прочитаны живым git show; точные их зоны и остальные пересечения генерируются ниже. Будущие теги не становятся историческим оракулом.

Обещание: безопасная слитая H допускает судью, защищённая/неопределённая область — нет. Наблюдение: полные байты stdout/stderr и rc subject-admit/scope, настоящий --sudit и START только принятого судьи, неизменность объектов/refs/index/файлов репозиториев и учёта при отказе. Происхождение B доказывает Git доверенного REPO, не произвольный --base и не совпадение имён. Затронута только карточная нога судьи 258 И9(в); scope И2, рабочий И9(а/б), done 259/264 сохраняются.

## Frontier и граница

1. Оставить tip origin/main: сохраняет именно измеренный отказ refs.base после merge; не решение.
2. Взять merge-base либо B из ветки/карточки автора: устраняет симптом, но автор может сузить область, а evil merge вообще вне H. Отвергнуто.
3. Выбран восстановленный первый родитель однозначного merge на опубликованной main-линии плюс две прежние проверки scope(B,H), scope(B,M). Это минимальная новая нога без изменения общего scope и без сети. Синхронизация main до слияния, при которой M^1 не предок H, остаётся явным отказом по направлению владельца, не автоматически расширяется в новый алгоритм.

T — один раз закреплённый refs/remotes/origin/main из REPO двери. H — один раз выбранная по прежним правилам голова рабочего; OBJECT судьи обязателен и равен H. Только для T≠H и T≤H применяется прежний scope(T,H). Для H≤T, включая H=T (ff), ищутся merge-коммиты в `git rev-list --ancestry-path H..T --min-parents=2`, у которых H≤любой не-первый родитель; допустимый M имеет ровно два родителя и лежит в `git rev-list --first-parent T`. Любой подходящий octopus отказывает; любой кандидат вне first-parent отказывает; затем требуется ровно один кандидат (не ближайший/первый по порядку выдачи). После этого M^1≤H обязателен. Несколько более поздних merge с H в ancestry второго родителя — неоднозначность и отказ; алгоритм не обещает распознать исходный PR по одному сходству SHA.

Шов: subject-admit получает дополнительно `--klass sudja --main-repo R --object O` ТОЛЬКО из --sudit с фактическим klass=sudja. Без --klass/при rabochij прежняя семантика. --main-repo — REPO двери, НЕ worktree/ветка из учёта. Все топологические факты, карточка/политики и scope новой merged-ноги читаются из объектов доверенного R; worker origin/main, --base, текст SCOPE, ветка/учёт не заменяют T/B. Несовпадение O/H отказывает до выбора области. В новой ноге --base не авторитет. Неизвестный klass даёт fail-closed rc2 input; не выбирает судью.

Закрытый алфавит новых мест — прежнее символическое refs.base с различимым хвостом `:judge-` и одним из `head`, `unreachable`, `octopus`, `mainline`, `no-merge`, `ambiguous`, `base`. Полная строка `NOT_DETERMINED: refs.base:judge-<место>`, rc2. Порядок: O≠H; обычная несмерженная ветвь; H недостижим; octopus; off-mainline; нет M; несколько M; B не предок H; проверки scope. Это сохраняет закрытый namespace И2 258, не расширяет whitelist публичного scope и не сваливает разные причины в неразличимое refs.base. --sudit по прежнему отображает любой отказ карточного допуска в rc1 FAST_TRACK_CARD и не пишет START.

## Инварианты

И1. Только судейский item klass=sudja --sudit использует новую ногу. Слитая безопасная голова при однозначном M, B≤H, безопасных B..H/B..M и валидной карточке даёт subject-admit rc0 stdout `FAST\n`, stderr пуст; --sudit rc0 и START с OBJECT=H. Рабочий на этой же H сохраняет subject-admit rc2 refs.base и --sudit rc1 FAST_TRACK_CARD.

И2. Неудостоверенные refs/OBJECT/топология не открывают FAST. Полное сравнение O=H литерально после разрешения commits. T, M и B фиксируются из доверенного R, без fetch/изменения refs. Отсутствие M при ff, недостижимая старая H при rebase, octopus, off-mainline, неоднозначность, B≰H имеют собственные причины Frontier. Fallback HEAD не подменяет OBJECT. Именам ветвей/SHA/содержимому карточного SCOPE нельзя сдвигать базу.

И3. Сначала прежняя карточная проверка/область B..H, затем scope(B,M); обе должны быть определённо безопасны. Проверяются политики B/H и B/M соответственно плюс BUILTIN: merge не может добавить/удалить защиту или скрыть защищённое изменение. Защищённый путь — прежний rc1 PROTECTED_PATH с JSON-именем; незашищённый symlink/gitlink — прежний rc2 JSON-путь. Регистр и пустая дельта имеют прежнюю семантику.

И4. Публичный check_fast_track_scope.sh, subject-admit без новой судейской опции, make_task, spawn_agent и fast_done не используют восстановление M. Их rc/байты/эффекты остаются прежними; поправка scope для всех потребителей запрещена. Обычная несмерженная H сохраняет прежний исход. Никаких новых ролей, разрешений или обхода frozen полного маршрута.

И5. Read-only допуск не пишет репозитории; отказ замка не добавляет START и не меняет прежние строки учёта. Наружу только прежний whitelist/новые символические причины: без Git stderr, абсолютных приватных путей и токенов. Карточка/PR не авторитет происхождения.

И6. Батарея создаёт собственные .git и публикует управляемый origin/main настоящими refs после git merge --no-ff. Ожидания rc/stdout/stderr и снимки до субъекта фиксируются в памяти; результат не пересчитывается по диску субъекта. Собственная более поздняя версия frozen и чужой тег не меняют исход. Отсутствует pinned BASE/якорь/рантайм/непустая выборка — только rc2 NOT_IMPLEMENTED. Связи обманок и входов — в исполняемой LINKS, не в прозе контракта.

Конформность: настоящий полный Git DAG, refs commits, профиль и карточка грамматики 258; отказная топология тоже конформный отрицательный вход. Валидный контрпример = расхождение на таком входе и инвариантность к SHA/именам ветвей при сохранении отношений и документированной грамматики. Подделка доверенного origin/main оператором вне модели угроз; поддельный origin/main клона автора внутри и не меняет T.

## Приёмочный критерий

B = bash fixtures/workshop_project/fast_sudja_slitaya_268/red_fast_sudja_slitaya_268.sh; команды по одной, nice -n 10, TMPDIR=$PWD/tmp/j, PYTHONDONTWRITEBYTECODE=1.

- Дано безопасная слитая H и единственный M; когда `bash fixtures/workshop_project/fast_sudja_slitaya_268/red_fast_sudja_slitaya_268.sh --repo . --case merged-safe`; ДО rc1 RED merged-safe с SUBJECT rc2 `NOT_DETERMINED: refs.base`; ПОСЛЕ rc0, SUBJECT rc0 FAST. Парный protected/evil вход — rc1 PROTECTED_PATH субъекта и зелёная проверка отказа.
- `bash fixtures/workshop_project/fast_sudja_slitaya_268/red_fast_sudja_slitaya_268.sh --repo . --case merged-safe` → красная: RED merged-safe
- Дано ff/rebase/octopus/неоднозначность/off-mainline/B≰H/недостижимость; когда B --model, после реализации B --repo .; тогда проверка rc0 при каждой собственной rc2/полной строке из Frontier. Честный сосед — настоящий --no-ff с B≤H и SUBJECT rc0 FAST.
- Дано правка protectedPaths/защищённого пути в H либо только M, symlink/gitlink, регистр и пустой diff; когда B --model, после реализации B --repo .; тогда проверка rc0 при прежних rc1/rc2/rc0 И3 соответственно. Честная безопасная запись/путь остаётся rc0.
- Дано подменённый SCOPE/author-base/origin клона/выбранный H≠OBJECT либо GC-fallback; когда B --model, после реализации B --repo .; тогда нет сужения области, собственный отказ И2/И3. Парная неизменённая безопасная история даёт FAST.
- Дано рабочий на слитой H и обычная несмерженная H; когда B --model, B --repo .; тогда прежние rc/полные байты. Публичный scope с T≰H отказан как до, с B≤H безопасен и с B=H пустая дельта безопасна.
- Дано настоящая дверь --sudit; когда B --model, после реализации B --repo .; тогда безопасный слитый и несмерженный судьи получают START с тем же OBJECT; защищённый/evil/worker/GC/подменённый origin кандидата — rc1 FAST_TRACK_CARD без нового START. Никакой подмены production на модель в --repo.
- Правило: B --model → rc0 FAILURES 0; B --stabs → rc0 ZHIVYH 0 с честным контролем и соседом каждого предъявления; B --catalog и B --sintaksis → каждая rc0. B --repo . ДО rc1 с перечислением красных; B --repo . --before-implementation ДО rc0 только при полном равенстве BEFORE_RED; ПОСЛЕ B --repo . rc0. Историческая before-дверь не done-проводка.
- Правило формы: bash fixtures/workshop_project/fast_sudja_slitaya_268/check_context.sh; bash scripts/check_spec_ready.sh . contracts/268-fast-sudja-slitaya-golova.md; bash scripts/check_provodka.sh --grammar . contracts/268-fast-sudja-slitaya-golova.md; bash scripts/check_threat_model.sh . contracts/268-fast-sudja-slitaya-golova.md; bash scripts/check_precision_gate.sh . contracts/268-fast-sudja-slitaya-golova.md; bash scripts/check_sdacha.sh . contracts/268-fast-sudja-slitaya-golova.md --run — каждая rc0, сырые rc в evidence.json. pre_critic запускает orchestrator.
- Правило сохранения после реализации: на полном baseline `1e2277ee318d5387294a7db1fd7adb6bcab96615` и конечном OBJECT в одинаковой среде `TMPDIR=$PWD/tmp/j`, `PYTHONDONTWRITEBYTECODE=1`, pinned `VALIDATE_STD_SHELLCHECK` полный `nice -n 10 bash fixtures/workshop_project/fast_track_258/red_fast_track_258.sh --repo .` БЕЗ `--case` даёт на каждом SHA rc1, ровно записи `CELL norms RED NORMS_MISSING SUBJECT_RC 1`, `CELL route-five-steps RED NORM_MISSING SUBJECT_RC 1`, `CELL reviewer-real-test RED NORM_MISSING SUBJECT_RC 1` и итог `CELLS 246 FAILURES 3`; остальные 243 клетки зелёные. Сравниваются идентификаторы, причины, SUBJECT_RC и полнота каталога без дубликатов, пропусков и дополнительных отказов, не только число 3. Неизменность исходников семьи 258, зависимых оракулов и нормативных входов подтверждается diff против baseline; новое изменение этих поверхностей требует адресного объяснения и суда. Ошибка среды, пустая выборка, rc2 и четвёртая красная клетка исключением не покрыты. Штатная CI-рецептура `check:fast-track-258-family-selftest`: `bash fixtures/workshop_project/fast_track_258/red_fast_track_258.sh --model`, `--stabs`, `--catalog`, `--sintaksis` и `python3 -B fixtures/workshop_project/fast_track_258/context.py` дают rc0; `bash scripts/check_fast_track_scope.sh --repo . --base HEAD --head HEAD` даёт сырой rc2, который штатная проверка `[ $? -eq 2 ]` переводит в успех рецепта. Неизменённые семьи 259/264 --repo . по их штатным CLI дают rc0/FAILURES 0, прежние --model/--stabs не ослабляются. Полный check_provodka до done и gen_ci_steps.sh --check/verify_ci_parity.sh после подключения — rc0. CI-шаг check:fast-sudja-slitaya-268-family-selftest запускает B --repo ., --model, --stabs, --catalog, --sintaksis и check_context.sh; orchestrator коммитит только свой step/замер, не чужие строки.

## Модель угроз

ЗАЩИЩАЕТ:
- От сужения PR-области подконтрольной веткой/карточкой/remote автора: B/M/T только из зафиксированной истории доверенного REPO; OBJECT не подменяется fallback HEAD.
- От обхода защищённых путей в merge-коммите: независимо проверяются B..H и B..M со всеми committed политиками и BUILTIN, не только tree H.
- От открытия рабочего или неопределённого DAG под видом судьи: явный класс события, закрытый отказ неоднозначности и прежние рабочие двери, реальный --sudit с проверкой эффекта.

НЕ ЗАЩИЩАЕТ:
- От компрометации доверенного REPO/refs/remotes/origin/main, Git/PATH/same-uid или установки: прежняя граница 258; ловец оператор и независимый reviewer.
- От определения исходного PR среди нескольких подходящих merges и доказательства истории main до доверенного T: отказ, не эвристика; ловец обычный полный маршрут и оператор.
- От допуска после ff/rebase, несинхронизированного main перед merge и уничтоженных объектов: именованный отказ; ловец обычный маршрут/оператор. Новые API/восстановление объектов вне предмета.
- От ложного смысла integration/e2e карточки и корректности продукта: прежние CI/reviewer 258/259; ловец reviewer и действующие проверки CI.
- Предмет 268 не устраняет унаследованную нормативную рассинхронизацию ролей после 259, проявляющуюся тремя отказами 258 (norms, route-five-steps, reviewer-real-test); отсутствие нового регресса проверяется полным сравнением с закреплённым baseline, ловцы — adversary/reviewer на кандидате и действующие CI-проверки своих областей. Снятие самой рассинхронизации — отдельная полномочная миграция норм.

## Проводка

ПРОВОДКА:
- guard=scripts/lib_fast_track.py
- guard=scripts/zamok_predmeta.sh

ПРОВОДКА-ЭНФОРСМЕНТ: новая механическая ветвь существующей карточной двери только судьи; поведенческие нормы ролей 258/259 не меняются, role-канал не нужен. Приёмка потребляет батарею до CI; orchestrator подключает шаг до done.

## Зоны и пересечения

ЗОНА architect: contracts/268-fast-sudja-slitaya-golova.md fixtures/workshop_project/fast_sudja_slitaya_268/
ЗОНА implementer: scripts/lib_fast_track.py scripts/zamok_predmeta.sh
ЗОНА orchestrator: registry/ci-steps.tsv registry/ci-zamery.tsv .github/workflows/ci.yml
ЗОНА critic: verdicts/critic/
ЗОНА adversary: verdicts/adversary/
ЗОНА reviewer: verdicts/review/

Architect не меняет production/старые семьи/общий журнал. Implementer после freeze меняет только новую ногу; 258/259/264 frozen-тексты не правятся. Механизм пересечения — явные ПЕРЕСЕЧЕНИЕ ниже и суд 043/235. Изменение frozen-документов либо расширение их смысла сверх И9(в) требует отдельного прямого слова владельца; направления R-1263 не выдаются за отсутствующую разрешающую строку. Перед реализацией orchestrator удостоверяет необходимое слово/маршрут пересечений 258/259/264; без него production не стартует.

<!-- BEGIN FROZEN CENSUS -->
ПЕРЕСЕЧЕНИЕ architect: contracts/268-fast-sudja-slitaya-golova.md — 993 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_sudja_slitaya_268/ — 054 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_sudja_slitaya_268/ — 055 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_sudja_slitaya_268/ — 105 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/lib_fast_track.py — 258 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/lib_fast_track.py — 259 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/lib_fast_track.py — 264 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 140 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 154 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 167 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 171 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 180 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 199 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 208 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 211 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 229 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 233 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 234 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 235 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 239 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 246 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 258 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 260 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 002 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 003 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 004 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 005 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 006 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 007 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 008 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 011 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 015 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 016 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 020 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 021 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 027 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 036 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 038 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 039 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 040 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 043 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 045 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 057 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 058 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 059 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 060 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 062 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 063 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 070 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 071 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 072 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 078 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 083 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 084 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 087 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 090 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 092 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 093 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 094 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 095 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 099 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 100 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 109 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 110 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 112 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 114 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 140 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 141 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 142 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 145 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 146 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 147 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 148 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 149 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 153 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 154 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 157 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 158 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 159 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 163 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 166 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 167 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 168 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 169 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 170 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 171 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 172 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 173 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 174 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 175 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 177 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 178 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 181 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 182 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 184 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 185 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 186 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 187 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 188 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 189 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 190 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 191 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 192 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 193 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 195 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 196 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 197 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 198 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 199 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 200 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 201 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 203 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 204 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 205 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 206 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 207 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 208 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 209 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 210 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 211 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 212 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 217 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 218 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 219 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 221 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 222 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 223 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 224 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 226 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 227 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 228 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 229 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 231 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 232 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 233 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 234 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 235 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 236 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 238 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 239 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 241 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 242 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 243 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 244 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 245 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 246 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 247 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 248 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 249 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 250 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 251 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 252 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 254 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 255 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 256 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 257 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 258 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 259 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 260 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 261 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 262 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 263 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 264 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 265 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 266 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 267 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 994 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 995 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 996 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 997 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 998 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 083 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 084 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 087 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 090 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 092 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 093 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 094 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 095 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 103 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 110 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 112 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 113 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 114 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 140 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 141 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 142 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 143 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 145 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 146 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 147 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 148 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 149 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 153 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 154 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 157 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 158 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 159 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 163 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 166 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 167 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 168 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 169 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 170 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 171 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 172 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 173 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 174 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 175 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 177 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 178 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 181 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 182 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 184 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 185 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 186 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 187 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 188 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 189 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 190 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 191 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 192 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 193 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 195 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 196 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 197 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 198 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 199 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 200 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 201 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 203 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 204 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 205 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 206 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 207 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 208 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 209 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 210 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 211 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 212 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 217 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 218 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 219 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 221 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 222 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 223 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 224 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 226 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 227 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 228 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 229 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 231 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 232 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 233 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 234 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 235 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 236 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 238 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 239 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 241 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 242 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 243 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 244 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 245 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 246 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 247 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 248 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 249 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 250 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 251 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 252 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 254 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 255 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 256 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 257 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 258 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 259 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 260 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 261 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 262 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 263 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 264 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 265 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 266 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 267 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 994 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 995 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 996 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 997 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 998 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 114 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 140 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 141 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 142 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 143 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 145 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 146 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 147 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 148 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 149 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 153 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 154 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 157 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 158 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 159 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 163 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 166 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 167 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 168 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 169 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 170 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 171 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 172 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 173 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 174 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 175 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 177 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 178 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 181 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 182 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 184 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 185 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 186 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 187 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 188 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 189 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 190 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 191 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 192 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 193 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 195 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 196 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 197 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 198 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 199 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 200 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 201 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 203 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 204 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 205 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 206 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 207 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 208 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 209 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 210 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 211 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 212 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 217 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 218 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 219 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 221 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 222 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 223 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 224 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 226 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 227 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 228 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 229 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 231 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 232 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 233 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 234 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 235 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 236 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 238 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 239 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 241 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 242 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 243 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 244 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 245 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 246 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 247 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 248 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 249 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 250 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 251 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 252 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 254 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 255 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 256 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 257 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 258 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 259 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 260 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 261 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 262 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 263 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 264 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 265 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 266 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 267 только предмет 268; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 995 только предмет 268; остальные обязательства сохранены
<!-- END FROZEN CENSUS -->

## Незаполненные требования:
нет
