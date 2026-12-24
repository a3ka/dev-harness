# Контракт 273 — FAST-TRACK: канон И11 v4, npm ci --ignore-scripts

ПРОДУКТ: станция
ПРЕДМЕТ: исключить исполнение npm install-кода кандидата до квалифицированного lane-шага, заменив префикс канона И11 на npm ci --ignore-scripts --no-audit --no-fund.
ИСПОЛНИТЕЛИ: architect — контракт/приёмка; implementer — production-канон; orchestrator — проводка/суды; проект Complior-back — внешняя готовность.
КЛАСС ЗАДАЧИ: смешанный — контракт и красная приёмка; production только implementer после freeze.
КЛАСС РИСКА: рисковый — безопасность двери закрытия, юридически значимый ложный done.
АРХИТЕКТУРА: н/п — станционная квалификация CI, не новая операция продукта.
СДАЧА: fixtures/workshop_project/fast_ignore_scripts_273/SDACHA.md
КОНТЕКСТ: R-1291, вариант Б; R-1254/R-1267. Измеренный источник — verdicts/adversary/contracts-259-impl-ctx-v4.md, OBJECT 0a47a8764c8c2a30d2e1c9fb0e6fa3566b2b2e54: настоящий npm, root binding.gyp плюс .npmrc script-shell при отсутствии lifecycle-ключей заменяют runner, обе двери дают rc0/v1 и annotated done-тег. Цена — ложное закрытие без lane-теста. Н-запись для state-коммита оркестратора приведена в SDACHA, номер выдаёт оркестратор; ручной номер не придуман.

## Существующее

- frozen/contracts/259/3 И11: finite YAML-канон scripts/qualified_runners_259/contexts/complior-back-ci.yml; contexts/manifest.json связывает job/lane и источник. scripts/lib_fast_track.py закрепляет I до H, сравнивает workflow/job/упорядоченный префикс структурно стандартным YAML; доверенный runner, checkout, CI witness и reviewer независимы от совпадения контекста.
- Обе публичные done-двери уже используют scripts/lib_fast_track.py; scripts/check_fast_track_scope.sh — только scope-dispatch, npm-префикса в нём нет. Второго механизма установки и двух production-реализаций не вводим. Корневой context_lifecycle_safe уже запрещает predependencies/dependencies/postdependencies, остальные npm lifecycle и prepublish*: защита остаётся defense-in-depth, её не расширяем перечнем файлов.
- 258 задаёт scope/PR/check_ci_gate/карточку и прежний полный путь; 259 добавляет independent committed accept и канон целого runner. 264 меняет только sync-main tail после accept, не установку. registry/plan.tsv содержит 258/259/264; 273 выдан id/CONTRACT/273 заданием. Локальные wip/259/* и verdicts подтверждают цепочку; живой PR не источник постоянной приёмки, сеть не нужна.
- Семья fast_done_reviewer_259 уже несёт real Git-миры, transport GitHub, snapshot до done, annotated-tag observer и finite fixture-only trust installation. 273 их переиспользует; реальный npm и реально исполняемый квалифицированный синтетический consumer не подменены двойниками. Синтетический source не регистрируется в production. Никакой продуктовый backend не исполняется.
- Историческая модель закреплена catalog.BASE; отсутствие объекта — rc2 NOT_IMPLEMENTED. Честные/нечестные локальные пакеты строятся без registry: regular tar dependency, linked workspace, binding.gyp/script-shell; API target-step conclusion следует реальному npm/lane результату. Ожидания rc/выход/refs/файлов в памяти до субъекта, не на диске кандидата.

Обещание: совпавший новый канон не исполняет install-код, а done продолжает зависеть от настоящего lane/CI/accept. Наблюдение: отсутствие install-маркера и изменения runner; факт запуска/rc настоящего теста; обе done CLI, полный whitelist вывода, refs/файлы и annotated tag на H. Затронут frozen 259/3 И11, а не scope/checkout/reviewer/full-path. Статика доказывает наличие канонической команды; реальное исполнение npm доказывает подавление install-кода; API остаётся отдельным свидетельством CI.

## Frontier и решение

1. Дописывать binding.gyp/.npmrc/dependency/workspace в blacklist: отвергнуто по доказанному обходу перечня root lifecycle; следующий механизм npm снова расширит поверхность.
2. sandbox установки/повторная квалификация всех транзитивных install-скриптов: иной большой предмет без нужды для установки зависимостей этого lane; не выдаётся за сделанный.
3. Выбрано владельцем R-1291 Б: явный CLI --ignore-scripts в доверенном каноне и продуктовой команде. CLI флаг сильнее npm_config_ignore_scripts=false; честная такая среда остаётся зелёной. Нужда продукта в build/install hooks требует отдельного доверенного шага/канона и суда, не скрытого снятия флага.

## Инварианты

И1. Единственная каноническая root-команда установки контекста — ровно `npm ci --ignore-scripts --no-audit --no-fund`. Полный файл канона, а не только проекция postgres, равен структурному историческому снимку catalog.BASE с заменой всех root-команд на этот текст; лишняя root-команда запрещена. Независимые адреса job/шага и ожидаемый текст заданы canon.ROOT_STEPS и catalog.COMMAND до субъекта: harness-fixtures — безымянная root install перед check_harness_fixtures.py; arch — безымянная root install перед pip validation requirements; backend/postgres/checks — безымянная root install перед соответствующим lane; runtime-r0 — Install root PG driver. Прежние --prefix-команды, включая .architecture, неизменны. Кандидат не расширяет канон: отсутствие флага, флаг после --, npm install и подавление rc не эквивалентны. YAML-комментарии/эквивалентная сериализация не меняют структурное равенство. Все binding-поля каждой записи contexts/manifest.json и runner pin сохраняются по независимому снимку; provenance-проза может обновиться.

И2. При успешной установке install-код корня, implicit binding.gyp, script-shell, dependency и workspace не исполняется, даже при npm_config_ignore_scripts=false. Не появляется install-маркер, байты исполняемого runner не меняются. Корневой lifecycle guard 259/3 остаётся, поэтому наличие такого hook по-прежнему даёт CONTEXT_NOT_QUALIFIED; успешный npm сам по себе не даёт fast done.

И3. Реальный lane после установки исполняет свой тест и сохраняет ненулевой rc. Ошибка npm не превращается в успех и не запускает lane. Доказанный провал target-step — rc1 FAST_TRACK_TEST_CI, без done-тега; совпавший контекст и success npm его не замещают. Подменённый runner вне канона также не квалифицирован.

И4. До всех фактов обе публичные двери read-only; при допуске rc0/v1 и ровно один annotated done/contracts/NNN/1 на фиксированном H, при отказе rc1 прежний FAST_TRACK_TEST_CI с допустимым CONTEXT_NOT_QUALIFIED, неизвестный инструмент/факт rc2 NOT_DETERMINED. Scope, frozen 258/259 reviewer, check_ci_gate, checkout/И12 и полный done-путь не ослабляются. Fixture/tool failure — rc2 NOT_IMPLEMENTED, а не поимка стаба.

Конформность: Git-миры/карточка/профиль/API по 258/259, документированные npm package/lock/workspace/script-shell и committed YAML. Неопределённость/неконформность квалификации — прежний закрытый отказ. Валидный контрпример инвариантен к значениям SHA/имён при сохранении отношений и документированной грамматики; батарея не обещает полноту по всем версиям npm или компрометации инструмента.

## Пересечение с 259/3 и миграция

ПЕРЕСЕЧЕНИЕ implementer: scripts/qualified_runners_259/contexts/complior-back-ci.yml — 259 только 273, И11 root npm-префикс; остальные поля и runner bytes неизменны.
ПЕРЕСЕЧЕНИЕ implementer: scripts/lib_fast_track.py — 259 только 273, комментарий канона v4; context_lifecycle_safe и прежние проверки сохраняются.
Миграция architect: новый regression.py переиспользует неизменённые v3 builders/observers; файлы 259 не редактируются.

Legacy имена 259: lifecycle-no-scripts, lifecycle-tests-only, lifecycle-nested-unused продолжают допуск; lifecycle-preinstall-hook-runner, lifecycle-install-hook-runner, lifecycle-postinstall-hook-runner, lifecycle-prepublish-hook-runner, lifecycle-preprepare-hook-runner, lifecycle-prepare-hook-runner, lifecycle-postprepare-hook-runner, lifecycle-predependencies-hook-runner, lifecycle-dependencies-hook-runner, lifecycle-postdependencies-hook-runner сохраняют отказ root guard, но не требуют исполнения payload. Production-проекция всех прежних структурных/checkout/witness-клеток строится с новым каноном; исторические --model/--stabs и saved/** остаются v3. Историческая 271 со старым install-префиксом больше не положительный production-вход: новая проверка требует отказ CONTEXT_NOT_QUALIFIED без тега; исторический v3 reference по-прежнему даёт допуск. CI не выкидывает структурные/checkout/witness-негативы при замене канона. Это явная замена 259/3, не молчаливый регресс и не обещание done старого ci.yml.

## Приёмочный критерий

B = `bash fixtures/workshop_project/fast_ignore_scripts_273/red_fast_ignore_scripts_273.sh`; команды из корня с новым TMPDIR под pwd/tmp, PYTHONDONTWRITEBYTECODE=1, тяжёлые последовательно nice -n 10. Числа и привязки — catalog.py/--catalog, не frozen-перечень клеток.

- Дано честный v4 reference на закреплённом снимке; когда B --model; тогда rc0, FAILURES 0. Дано адресные мутации и честные соседи; когда B --stabs; тогда rc0 ZHIVYH 0, каждое CONTROL/NAMED_RED/HONEST_NEIGHBOR True. Нулевая выборка не зелена.
- Дано production до реализации на catalog.BASE; когда B --repo .; тогда rc1, CELLS 60 FAILURES 42: точное BEFORE_RED из catalog.py при зелёном дополнении; B --repo . --before-implementation даёт rc0 только при полном совпадении. После реализации B --repo . даёт rc0 FAILURES 0. Before не заменяет done-приёмку.
- Дано полный канон либо неполное обновление любого root-шага, добавленная root-команда, неверное положение флага или npm install; когда B --repo .; тогда полный канон зелён, каждое нарушение даёт rc1 CANON_ROOT_COMMAND либо CANON_COMPLETE на обеих дверях; YAML-эквивалентный полный канон зелён. B --regression-v3 также отказывает неполному канону до миграционной проекции. Binding-поля исходного manifest проверяются до fixture-only замены runner source; несовпадение даёт rc1 CANON_MANIFEST_BINDINGS.
- Дано чистый корень/эквивалентный YAML и успешный настоящий lane; когда обе CLI; тогда rc0/v1 и annotated tag на H. Дано npm-атакующие файлы/пакеты; когда канонический prefix и падающий реальный тест; тогда install-код не исполнен, lane провален и обе CLI дают rc1 FAST_TRACK_TEST_CI без тега. Наличие root-hook, неизвестный runner и неканонические команды дают свой закрытый отказ.
- Правило: B --catalog; B --sintaksis; B --forward; python3 -B fixtures/workshop_project/fast_ignore_scripts_273/context.py; bash scripts/check_spec_ready.sh . contracts/273-fast-ignore-scripts-v4.md; bash scripts/check_provodka.sh --grammar . contracts/273-fast-ignore-scripts-v4.md; bash scripts/check_threat_model.sh . contracts/273-fast-ignore-scripts-v4.md — каждый rc0.
- Дано миграция прежней production-проекции v3; когда B --regression-v3; тогда rc0: структурные/checkout/witness-клетки сохраняют смысл, legacy 271 отказана именно старым контекстом, reference 259 остаётся зелёным. Старые saved/**, frozen модели и B258 не переписываются.
- Дано лист сдачи; когда bash scripts/check_sdacha.sh . contracts/273-fast-ignore-scripts-v4.md --run; тогда rc0. Полные pre_critic и done source/проводку на закоммиченном OBJECT выполняет orchestrator.
- Дано CI; когда check:fast-ignore-scripts-273-family-selftest запускает B --model, --stabs, --repo ., --catalog, --sintaksis, --forward, --regression-v3 и context.py; тогда каждый rc0, gen_ci_steps.sh --check rc0. Production-нога до реализации в карантине, до done возвращена; старая v3 --repo заменена только эквивалентной мигрированной ногой. Чужие CI-строки не меняются.

## Модель угроз

ЗАЩИЩАЕТ:
- От подмены lane-runner install-кодом кандидата до целевого шага: CLI --ignore-scripts и реальное наблюдение npm/runner/test на обоих публичных швах.
- От принятия старой/неправильно расположенной команды или npm install за новый канон и от подавленного отказа: конечный структурный канон плюс реальные rc установки и lane.
- От ложного done по одному успешному npm либо по обходу одной двери: общий guard, прежние независимые CI/checkout/runner/reviewer и парные публичные CLI.

НЕ ЗАЩИЩАЕТ:
- От скомпрометированного npm/Node/Python/Git/PATH/GitHub, доверенных actions/self-hosted runner и same-uid TOCTOU: прежняя TCB; ловцы reviewer/adversary/владелец и инфраструктурный аудит.
- От кода зависимостей, явно импортируемого настоящим lane после установки, и вредоносного изменённого приложения: предмет-сверка reviewer и реальный продуктовый CI, не запрет всех вычислений продукта.
- От необходимости легитимного install/build-hook продукта: это новый независимо квалифицируемый контекст, не снятие флага здесь; ловец сессия Complior-back.
- От отсутствия продуктовой правки ci.yml или живого CI: внешняя готовность отдельно проверяется командой ниже, NOT_RUN не становится зелёной станционной приёмкой.
- От произвольной семантической переписи production lib_fast_track.py, не проявляющейся на предъявленных публичных швах: остаток конечной поведенческой батареи, ловцы adversary/reviewer; production-комментарий не исполняемый oracle. От подмены provenance-прозы manifest: поле не binding, ловец reviewer сверяет происхождение.
- От изменения внешнего зоне 273 реестра scripts/qualified_runners_259/manifest.json и байтов production runner pins: fixture-only trust подставляет синтетический реестр, не доказывает его production-содержимое; прежние frozen-обязательства сохраняются, ловцы — production-приёмка 259 и предмет/зона-сверка reviewer.

## Зоны и исполнение

ЗОНА architect: contracts/273-fast-ignore-scripts-v4.md fixtures/workshop_project/fast_ignore_scripts_273/
ЗОНА implementer: scripts/lib_fast_track.py scripts/qualified_runners_259/contexts/complior-back-ci.yml scripts/qualified_runners_259/contexts/manifest.json
ЗОНА orchestrator: registry/ci-steps.tsv registry/ci-zamery.tsv .github/workflows/ci.yml
ЗОНА critic: verdicts/critic/
ЗОНА adversary: verdicts/adversary/
ЗОНА reviewer: verdicts/review/

Порядок: architect → critic → freeze → implementer → adversary → reviewer → main/done. 264 не меняется. Продуктовый репозиторий не зона станции; старые historical/model/stabs сохраняются, только production-входы мигрируют. Frontier выбран R-1291 Б; новая строка слова владельца автором не фабрикуется.

<!-- BEGIN FROZEN CENSUS -->
ПЕРЕСЕЧЕНИЕ architect: contracts/273-fast-ignore-scripts-v4.md — 993 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_ignore_scripts_273/ — 054 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_ignore_scripts_273/ — 055 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_ignore_scripts_273/ — 105 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/lib_fast_track.py — 258 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/lib_fast_track.py — 259 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/lib_fast_track.py — 264 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/lib_fast_track.py — 268 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/qualified_runners_259/contexts/complior-back-ci.yml — 259 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/qualified_runners_259/contexts/manifest.json — 259 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 002 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 003 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 004 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 005 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 006 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 007 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 008 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 011 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 015 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 016 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 020 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 021 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 027 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 036 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 038 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 039 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 040 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 043 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 045 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 057 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 058 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 059 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 060 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 062 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 063 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 070 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 071 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 072 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 078 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 083 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 084 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 087 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 090 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 092 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 093 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 094 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 095 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 099 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 100 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 109 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 110 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 112 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 114 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 140 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 141 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 142 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 145 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 146 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 147 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 148 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 149 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 153 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 154 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 157 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 158 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 159 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 163 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 166 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 167 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 168 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 169 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 170 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 171 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 172 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 173 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 174 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 175 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 177 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 178 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 181 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 182 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 184 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 185 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 186 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 187 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 188 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 189 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 190 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 191 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 192 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 193 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 195 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 196 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 197 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 198 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 199 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 200 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 201 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 203 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 204 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 205 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 206 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 207 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 208 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 209 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 210 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 211 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 212 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 217 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 218 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 219 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 221 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 222 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 223 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 224 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 226 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 227 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 228 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 229 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 231 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 232 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 233 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 234 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 235 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 236 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 238 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 239 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 241 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 242 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 243 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 244 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 245 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 246 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 247 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 248 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 249 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 250 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 251 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 252 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 254 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 255 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 256 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 257 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 258 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 259 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 260 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 261 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 262 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 263 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 264 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 265 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 266 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 267 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 268 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 270 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 271 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 994 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 995 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 996 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 997 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 998 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 083 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 084 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 087 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 090 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 092 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 093 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 094 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 095 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 103 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 110 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 112 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 113 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 114 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 140 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 141 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 142 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 143 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 145 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 146 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 147 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 148 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 149 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 153 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 154 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 157 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 158 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 159 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 163 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 166 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 167 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 168 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 169 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 170 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 171 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 172 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 173 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 174 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 175 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 177 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 178 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 181 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 182 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 184 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 185 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 186 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 187 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 188 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 189 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 190 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 191 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 192 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 193 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 195 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 196 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 197 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 198 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 199 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 200 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 201 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 203 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 204 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 205 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 206 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 207 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 208 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 209 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 210 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 211 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 212 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 217 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 218 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 219 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 221 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 222 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 223 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 224 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 226 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 227 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 228 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 229 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 231 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 232 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 233 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 234 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 235 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 236 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 238 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 239 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 241 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 242 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 243 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 244 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 245 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 246 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 247 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 248 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 249 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 250 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 251 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 252 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 254 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 255 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 256 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 257 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 258 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 259 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 260 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 261 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 262 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 263 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 264 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 265 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 266 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 267 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 268 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 270 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 271 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 994 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 995 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 996 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 997 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 998 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 114 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 140 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 141 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 142 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 143 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 145 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 146 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 147 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 148 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 149 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 153 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 154 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 157 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 158 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 159 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 163 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 166 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 167 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 168 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 169 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 170 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 171 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 172 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 173 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 174 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 175 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 177 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 178 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 181 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 182 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 184 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 185 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 186 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 187 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 188 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 189 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 190 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 191 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 192 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 193 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 195 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 196 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 197 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 198 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 199 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 200 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 201 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 203 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 204 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 205 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 206 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 207 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 208 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 209 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 210 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 211 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 212 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 217 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 218 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 219 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 221 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 222 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 223 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 224 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 226 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 227 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 228 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 229 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 231 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 232 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 233 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 234 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 235 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 236 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 238 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 239 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 241 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 242 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 243 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 244 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 245 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 246 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 247 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 248 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 249 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 250 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 251 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 252 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 254 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 255 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 256 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 257 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 258 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 259 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 260 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 261 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 262 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 263 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 264 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 265 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 266 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 267 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 268 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 270 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 271 только 273; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 995 только 273; остальное неизменно
<!-- END FROZEN CENSUS -->

## Проводка

ПРОВОДКА:
- guard=scripts/lib_fast_track.py

ПРОВОДКА-ЭНФОРСМЕНТ: чистая замена доверенного install-префикса существующего guard, новой нормы роли нет. Обе done-двери уже вызывают guard; orchestrator добавляет только свою CI-батарею и её замер.

## Предпосылки

ПРЕДПОСЫЛКИ:
- setting CI: прежние Git/bash/python3/Node/npm/PyYAML и GitHub read PR/CI. Батарея не использует registry, секреты и продуктовую сеть; новые secrets/variables/environments не требуются.
- setting Внешняя готовность Complior-back: committed .github/workflows/ci.yml его postgres job содержит root run npm ci --ignore-scripts --no-audit --no-fund. Проверка на предоставленной копии файла: B --project-workflow /абсолютный/путь/.github/workflows/ci.yml → rc0 и ready=true; старый файл → rc1 ready=false. Приёмка станции не пишет в продукт. Статус до предъявления — NOT_RUN; commit/blob файла и живой product CI фиксирует сессия Complior-back. Само совпадение файла не доказывает успешный продуктовый CI.

## Незаполненные требования:
нет
