# Контракт 265 — внешний архитектурный суд: реестр моделей установки

ПРОДУКТ: станция
КЛАСС ЗАДАЧИ: смешанный — контракт и красная батарея; production после freeze пишет implementer.
КЛАСС РИСКА: рисковый — авторизация слияния в защищённый архитектурный репозиторий.
АРХИТЕКТУРА: н/п — адресный ремонт станционного адаптера, не операция продукта.
КОНТЕКСТ: R-0843, консультант m5619: Critic288M/Critic292M на back2 для архитектурных PR 288/292 получили REGISTRY_MISSING → CRITIC_TRACE_REJECTED на настоящем accept. В stable исправлено owner-коммитом 11f3ed320; 0dc364e7c — бэкпорт 260, не предмет 265. BASE=48760092f91179e7c6f4a754a5baafc170444986. HANDOFF старее дерева; источник порядка — kontrol. Номер выдан id/CONTRACT/265, registry/contracts.tsv уже несёт 265.
СДАЧА: fixtures/workshop_project/arh_root_265/SDACHA.md

## Предмет

Один дефект: во внешней фазе scripts/architecture_object.py явный --root a.repo выбирает реестр из копии судьи, а в проектном режиме это продукт без config/agent_models.json. Установка харнесса должна оставаться источником назначений независимо от cwd и наличия реестра продукта. Наблюдавшиеся рабочие входы — архитектурные PR 288/292; время простоя не измерено.

## Существующее

- frozen/contracts/260/2 И2 уже требует внешний OBJECT, штатный setup/verdict и настоящие models_actual --bind/check_sud_model без ослабления привязки. Production scripts/architecture_object.py:142–143 передаёт --root a.repo; внешние формы scripts/pre_judge.sh запускают этот адаптер из установки. Frozen 260 владеет этим файлом как implementer. Меняется только источник реестра; акт L2, protected snapshot, CI, actors, замок и RELEASE не меняются.
- scripts/check_sud_model.sh:228 по умолчанию использует SELF_DIR/..; scripts/roles.ts — единственный резолвер. scripts/judge_gate.sh вызывает check_sud_model без --root. Не нужны копирование реестра в продукт, второй resolver, fallback или новый формат трассы. Обычная станционная копия имеет тот же реестр, поэтому наблюдаемое поведение сохраняется.
- 186 требует независимый critic на head и модель из назначений; 188 проводит архитектурные обязанности ролями. 140 держит предметный замок/преддверие, 229 — setup и политику судов. Эти контракты, scripts/check_sud_model.sh, scripts/models_actual.sh, scripts/roles.ts и роли не меняются.
- Семья architecture_door_260 уже несёт настоящие модели/ветви, но её judge_probe складывает реестр в a.repo, маскируя проектный дефект. Семья 265 использует настоящие публичные pre_judge/model двери из pinned BASE в отдельной установке и отдельные Git-копии судьи/внешнего объекта; старые семьи не редактируются.
- Census 235 переиспользуется как механизм ЗОНА/пересечений, как в dver_181_m1_263. context.json фиксирует refs→commit и исходные SHA-256/строки; поздние собственные/чужие frozen refs не переопределяют этот исторический оракул. Проверка обязательств — настоящий git show закреплённых commit:path, не состояние будущего main.
- Поиск выполнен в contracts, registry/plan.tsv, scripts, fixtures и локальных wip refs: отдельного ремонта 265 до этой пачки нет, 260/186/188/140/229 уже решают смежные слои. gh pr list в доставленной isolated-копии вернул «no git remotes found»; живой census PR недоступен, это не утверждение об отсутствии удалённого PR. Ловец сверки перед раздачей — orchestrator.

Обещание: честный проектный accept достигает EXTERNAL_VERDICT_READY при прежней охране. Наблюдение — полный rc/stdout/stderr публичной architecture-verdict, сохранность Git refs/index/config/файлов судьи и архитектуры; источник вычисления — реальное отсутствие реестра в проекте и настоящий resolver установки. Статика отдельно доказывает отсутствие --root и неизменность прочих executable ветвей. Затронуто frozen 260/2 И2: устраняется ложный отказ, смысл защиты сохраняется; остальные frozen-обязательства неизменны.

## Решение

Выбрано удалить пару '--root', a.repo из одного вызова, используя действующий default инструмента, как judge_gate.sh. Перенос/дублирование реестра в продукт оставляет ложный источник доверия; отключение gate снимает охрану. Ни то ни другое не допустимо. Production пишет implementer после freeze.

## Инварианты

И1. Вызов check_sud_model.sh во внешней фазе architecture_object.py не передаёт --root копии судьи. Назначения берутся из установки харнесса; cwd, присутствие/отсутствие product registry не выбирают политику.

И2. При честном accept на точном внешнем OBJECT, штатной судейской ветке и назначенной трассе проектная копия без config/agent_models.json даёт rc0, stdout EXTERNAL_VERDICT_READY с LF, stderr пуст; состояние обоих репозиториев не меняется.

И3. Проверка модели/сессии/OBJECT не отключается и не получает назначения из самой трассы. Неназначенная модель, чужой OBJECT или чужая session в предъявленной TSV по-прежнему дают rc1 CRITIC_TRACE_REJECTED; пустая предъявленная TSV также отказывает. Настоящий models_actual --session сам формирует session-id из выбранного basename; адресная инъекция на границе источника трассы предъявляет чужую session/пустой транспорт настоящему gate, а не утверждает их естественное порождение scanner. Native-empty JSONL даёт прежний rc2 DOOR_INFRA_ERROR до gate, не ложную предметную красноту.

И4. Станционный режим с прежними назначениями сохраняет побайтно прежние rc/stdout/stderr и эффекты для честного accept и отказов; допустимое переименование session не меняет исход. Проект не должен получать право назначать модель реестром продукта.

И5. Прочие ветви architecture_object.py и обязательства 260 не меняются: прежние проверки PR/head/file, штатная verdict-дверь, получение трассы, коды/вывод и отсутствие записей сохраняются. Нового обхода подготовки/замка/CI/акта владельца нет.

Конформность: внешние argv/профили/судейская ветка — действующая грамматика 260/229, TSV — действующая грамматика check_sud_model/models_actual. Контрпример валиден при расхождении на таком входе и инвариантности к значениям SHA/session/путей при сохранении отношений. Модель/стабы/production проходят один публичный шов; expected и снимки находятся в памяти до субъекта. Пустая выборка, неприменимый якорь, отсутствие pinned BASE/runtime → rc2 NOT_IMPLEMENTED, не поимка.

## Приёмочный критерий

B = bash fixtures/workshop_project/arh_root_265/red_arh_root_265.sh; команды из корня, nice -n 10, TMPDIR=$PWD/tmp/j и PYTHONDONTWRITEBYTECODE=1. Связи стабов с ветвями/честными соседями — только исполняемый код, не перечень frozen-контракта.

- Дано честный проектный accept без product registry; когда `bash fixtures/workshop_project/arh_root_265/red_arh_root_265.sh --repo . --case project-accept`; ДО rc1 RED project-accept, SUBJECT rc1 CRITIC_TRACE_REJECTED; ПОСЛЕ rc0 GREEN project-accept, SUBJECT rc0 EXTERNAL_VERDICT_READY.
- `bash fixtures/workshop_project/arh_root_265/red_arh_root_265.sh --repo . --case project-accept` → красная: RED project-accept
- Дано весь каталог; когда B --repo .; ДО rc1, красное множество ровно BEFORE_RED в cases.py; ПОСЛЕ rc0 FAILURES 0. Когда B --repo . --before-implementation; ДО rc0 только при полном равенстве множеств. Before — историческое свидетельство, не done-проводка.
- Дано честная накладка на pinned adapter; когда B --model; тогда rc0 FAILURES 0. Дано удалённые/подменённые существующие операции; когда B --stabs; тогда rc0 ZHIVYH 0, каждое CONTROL/NAMED_RED/HONEST_NEIGHBOR True. Непредусмотренный сбой не поимка.
- Дано станционная копия, чужие модель/session/OBJECT, пустая TSV и native-empty, ошибочные PR/head; когда B --model и после реализации B --repo .; тогда каждый вход имеет свой ожидаемый полный исход и неизменное состояние; честные эквивалентные session остаются зелёными. Статические клетки не заменяют поведенческий проектный accept.
- Правило: B --catalog; B --sintaksis; bash fixtures/workshop_project/arh_root_265/check_context.sh; bash scripts/check_spec_ready.sh . contracts/265-arh-model-registry-root.md; bash scripts/check_provodka.sh --grammar . contracts/265-arh-model-registry-root.md; bash scripts/check_threat_model.sh . contracts/265-arh-model-registry-root.md; bash scripts/check_precision_gate.sh . contracts/265-arh-model-registry-root.md — каждая rc0.
- Правило сдачи: bash scripts/check_sdacha.sh . contracts/265-arh-model-registry-root.md --run → rc0; сырые каналы/rc — evidence.json. pre_critic запускает orchestrator. До CI полный check_provodka штатно красен по неподключённому guard; до done обязателен rc0 полного гейта.
- Дано реализованный носитель; когда CI check:arh-root-265-family-selftest запускает B --repo ., --model, --stabs, --catalog, --sintaksis и check_context.sh; тогда каждая rc0. Orchestrator вносит только собственный step/замер, генерирует CI; gen_ci_steps.sh --check rc0. Полные существующие architecture_door_260/red_architecture_260.sh --repo . и architecture_actors_252/red_actors_252.sh --repo . сохраняют rc0; проверяет implementer/orchestrator после реализации без изменения старых семей.

## Модель угроз

ЗАЩИЩАЕТ:
- От ложного проектного REGISTRY_MISSING на настоящем accept: источник модели — установка, проект без реестра проходит настоящие инструменты.
- От отключения привязки и назначения модели самой трассой: настоящие checker/resolver и раздельные отрицательные предъявления с честными соседями.
- От скрытого изменения иных ветвей/вывода/репозиториев: AST-сохранение и полный rc/stdout/stderr со снимками состояния до субъекта.

НЕ ЗАЩИЩАЕТ:
- От скомпрометированной установки, same-uid/PATH/Git/Node или подложного журнала сессий: доверенная среда и изоляция; ловец reviewer/оператор станции.
- От содержательно ложного accept/ошибок архитектурной модели или owner-акта: независимые critic/reviewer и неизменные двери 186/260.
- От новых семантик scanner/models_actual и произвольной подмены транспорта: native-empty остаётся rc2, контролируемая инъекция лишь доказывает сохранность gate; ловец действующие батареи трасс и reviewer.

## Проводка и зоны

ПРОВОДКА:
- guard=fixtures/workshop_project/arh_root_265/red_arh_root_265.sh

ПРОВОДКА-ЭНФОРСМЕНТ: адресный ремонт источника политики в существующем адаптере; новых поведенческих норм ролей нет. До CI guard не подключён, это черновик, не разрешение done.

## Зоны

ЗОНА architect: contracts/265-arh-model-registry-root.md fixtures/workshop_project/arh_root_265/
ЗОНА implementer: scripts/architecture_object.py
ЗОНА orchestrator: registry/ci-steps.tsv registry/ci-zamery.tsv .github/workflows/ci.yml
ЗОНА critic: verdicts/critic/
ЗОНА adversary: verdicts/adversary/
ЗОНА reviewer: verdicts/review/

Порядок: architect → critic → freeze → implementer → orchestrator CI → adversary → reviewer → main/done → consultant stable. Production, прежние семьи, реестр, роли и общие журналы не входят в авторскую пачку. Сверка актуального frozen 260/2 и иных зон — census ниже, только предмет 265.

<!-- BEGIN FROZEN CENSUS -->
ПЕРЕСЕЧЕНИЕ architect: contracts/265-arh-model-registry-root.md — 993 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/arh_root_265/ — 054 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/arh_root_265/ — 055 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/arh_root_265/ — 105 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/architecture_object.py — 260 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 002 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 003 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 004 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 005 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 006 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 007 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 008 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 011 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 015 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 016 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 020 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 021 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 027 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 036 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 038 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 039 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 040 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 043 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 045 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 057 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 058 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 059 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 060 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 062 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 063 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 070 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 071 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 072 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 078 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 083 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 084 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 087 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 090 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 092 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 093 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 094 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 095 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 099 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 100 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 109 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 110 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 112 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 114 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 140 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 141 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 142 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 145 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 146 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 147 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 148 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 149 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 153 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 154 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 157 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 158 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 159 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 163 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 166 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 167 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 168 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 169 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 170 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 171 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 172 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 173 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 174 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 175 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 177 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 178 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 181 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 182 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 184 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 185 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 186 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 187 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 188 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 189 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 190 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 191 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 192 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 193 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 195 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 196 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 197 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 198 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 199 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 200 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 201 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 203 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 204 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 205 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 206 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 207 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 208 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 209 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 210 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 211 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 212 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 217 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 218 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 219 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 221 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 222 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 223 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 224 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 226 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 227 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 228 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 229 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 231 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 232 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 233 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 234 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 235 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 236 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 238 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 239 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 241 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 242 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 243 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 244 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 245 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 246 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 247 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 248 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 249 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 250 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 251 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 252 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 254 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 255 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 256 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 257 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 258 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 259 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 260 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 261 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 263 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 264 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 994 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 995 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 996 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 997 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 998 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 083 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 084 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 087 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 090 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 092 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 093 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 094 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 095 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 103 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 110 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 112 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 113 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 114 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 140 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 141 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 142 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 143 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 145 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 146 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 147 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 148 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 149 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 153 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 154 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 157 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 158 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 159 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 163 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 166 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 167 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 168 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 169 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 170 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 171 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 172 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 173 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 174 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 175 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 177 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 178 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 181 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 182 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 184 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 185 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 186 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 187 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 188 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 189 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 190 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 191 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 192 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 193 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 195 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 196 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 197 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 198 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 199 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 200 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 201 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 203 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 204 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 205 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 206 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 207 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 208 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 209 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 210 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 211 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 212 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 217 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 218 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 219 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 221 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 222 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 223 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 224 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 226 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 227 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 228 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 229 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 231 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 232 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 233 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 234 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 235 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 236 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 238 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 239 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 241 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 242 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 243 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 244 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 245 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 246 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 247 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 248 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 249 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 250 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 251 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 252 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 254 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 255 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 256 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 257 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 258 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 259 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 260 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 261 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 263 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 264 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 994 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 995 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 996 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 997 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 998 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 114 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 140 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 141 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 142 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 143 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 145 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 146 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 147 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 148 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 149 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 153 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 154 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 157 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 158 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 159 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 163 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 166 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 167 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 168 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 169 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 170 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 171 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 172 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 173 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 174 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 175 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 177 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 178 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 181 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 182 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 184 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 185 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 186 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 187 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 188 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 189 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 190 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 191 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 192 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 193 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 195 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 196 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 197 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 198 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 199 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 200 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 201 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 203 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 204 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 205 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 206 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 207 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 208 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 209 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 210 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 211 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 212 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 217 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 218 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 219 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 221 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 222 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 223 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 224 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 226 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 227 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 228 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 229 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 231 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 232 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 233 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 234 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 235 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 236 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 238 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 239 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 241 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 242 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 243 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 244 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 245 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 246 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 247 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 248 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 249 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 250 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 251 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 252 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 254 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 255 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 256 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 257 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 258 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 259 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 260 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 261 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 263 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 264 только предмет 265; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 995 только предмет 265; остальные обязательства сохранены
<!-- END FROZEN CENSUS -->

ПРЕДПОСЫЛКИ:
- setting bash/python3/git/node/jq, validators shellcheck 0.11.0 и pinned BASE доступны в среде станции; новых CI secrets/variables/environments/settings не требуется. Живой PR/source не нужен автономной батарее; реальный rollout выполняет orchestrator.

## Незаполненные требования:
нет
