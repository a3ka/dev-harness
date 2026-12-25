# Контракт 275 — doc_contract: frozen-спека проекта и номера без ведущего нуля

ПРОДУКТ: станция
КЛАСС ЗАДАЧИ: кодовый — контракт и красная батарея; production после freeze пишет implementer.
КЛАСС РИСКА: обычный — основание AGENTS.md §5: исправляется выбор пути doc-приёмки, не права/роли БД, авторизация, безопасность, деньги, ПД/health/согласия или юридически значимые действия. Полномочия freeze/publish не меняются.
АРХИТЕКТУРА: н/п — локальная поправка существующей библиотеки, новых продуктовых операций и writers нет.
КОНТЕКСТ: R-1414, письмо консультанта m6092, Unaided-mob 185; проектная doc-приёмка не находит frozen-спеку. Номер присутствует в registry/contracts.tsv; BASE=cdb1b59b824f679b350dd4f005d5db810bfd12a4. HANDOFF старее дерева, строку плана доставляет orchestrator до freeze, эта пачка её не меняет.
СДАЧА: fixtures/workshop_project/doc_frozen_layout_275/SDACHA.md

ПРЕДПОСЫЛКИ:
- setting Git, Bash, Python 3 и Node с непосредственным запуском существующих .ts (как у 027); локально доступная объектная база BASE и frozen-снимка context.json.
- setting pinned shellcheck 0.11.0 из ops/server/validators.tsv; disposable Git-миры внутри tmp/doc275, без сети, новых secrets, variables, environments и permissions.

## Существующее

- scripts/doc_contract.ts:462–488 — существующий синхронный экспорт loadFrozenSpec(root, contractPath). Он извлекает номер через ^contracts/(0+digits)-, перечисляет frozen/contracts/<номер>/<версия> в переданном root, выбирает численный максимум и читает точный commit:contractPath. Регулярное выражение исключает одновременно .harness/contracts/ и номера без ведущего нуля. Живые refs несут frozen/contracts/185/1, а legacy — frozen/contracts/027/3; номер в имени тега сохраняет написание файла.
- scripts/check_document.sh — exec-обёртка соседнего check_document.ts; --root и --contract уже передаются без изменения. check_document.ts:111 вызывает loadFrozenSpec, null переводит в rc2 NOT_IMPLEMENTED: нет frozen-спеки для <путь>. Нового CLI/процесса для исправления не требуется. grep потребителей показал: render_document.ts НЕ вызывает loadFrozenSpec, а читает рабочую спеку через parseSpecFromMarkdown (:63–67); расширять renderer под этим номером нельзя.
- Общий проектный резолвер уже существует: project_paths_resolve в scripts/next_id.sh, scripts/project_workflow.sh — тонкая CLI-обёртка. make_task.sh и freeze_contract.sh получают workflowPaths.contracts через этот единый Bash API. В doc_contract.ts и соседних TS-модулях нет импортируемого in-process TS API этого резолвера; вызов потребовал бы нового процесса и зависимости от профиля. Второй резолвер не создаётся; здесь поддерживаются две конкретные раскладки, не произвольный workflowPaths.
- Frozen 027/3 владеет scripts/doc_contract.ts и сохраняет схему/калибровку/ID/source/probe, read-only check, максимум frozen-версии и rc0/1/2. Frozen 048/1, 052/2, 053/1 и 162/3 — документные потребители, не владельцы этого TS-файла. Их commit:path, sha256 и исходные зоны сохранены в context.json; строки пересечений ниже получены настоящим git show, не чтением изменяемого контракта как исторической истины. 052 называл модуль универсальным, но его пример не покрывал префикс проекта и трёхзначный номер без нуля; эта характеристика исправляется поведением, тексты frozen не переписываются.
- fixtures/check_check_contract_ready/_doc027.py:toy — действующий настоящий Git-мир и грамматика doc-пакета, переиспользованные в конструкции новой семьи. Семья 274 даёт способ immutable BASE + локальная модель + адресные обманки; census235 — существующий источник грамматики ЗОНА и пересечений. Новая семья не заменяет старую приёмку 027.
- Поиск выполнен в contracts/, registry/plan.tsv, scripts/, fixtures/ и локальных wip-ссылках; gh pr list -R a3ka/dev-harness --state all --search doc_contract --json number,title,headRefName,state дал []. Готового решения на BASE не найдено. sourceCanon в профиле станции и его слое не объявлен.

Обещание: доступный frozen-критерий по переданному полному пути в корне проекта или станции загружается независимо от ведущего нуля в номере. Наблюдение: реальный check_document.sh --check, полный rc/stdout/stderr, структурный результат экспортированного loadFrozenSpec (spec/version/commit), неизменность файлов и Git-мира. Тип доказательства — поведение; статический census доказывает только зоны/происхождение, не doc-приёмку. Frozen 027 сохраняется вне локального селектора; порядок freeze, реестр, scope-base и полномочия публикации не меняются.

## Frontier

1. Выбрано минимальное расширение селектора существующего loadFrozenSpec: точный начальный префикс contracts/ либо .harness/contracts/, затем цифровой номер без преобразования в число для имени тега. Снимает обе измеренные причины отказа, не добавляет процесс, профильную зависимость или второй резолвер.
2. Использовать общий project_paths_resolve для произвольного workflowPaths.contracts — отвергнуто здесь: API только Bash, in-process TS-входа нет; новый процесс и расширение области не нужны для боли .harness/contracts/185. Будущий произвольный профиль — отдельный предмет.
3. Изменить порядок freeze/REPLACE или добавлять --scope-base станционной двери — отвергнуто: --scope-base принадлежит проектному tests/ci/http-map-185.cjs, станционная дверь этого флага не реализует, loadFrozenSpec реестр не читает. Это не причина станционного дефекта и не зона 275.

## Предмет и инварианты

И1. Для относительного пути contracts/<номер>-<имя>.md либо .harness/contracts/<номер>-<имя>.md loadFrozenSpec извлекает цифровое написание номера без требования начального нуля и без удаления имеющихся нулей. Канонические трёхзначные номера, включая 100–999, и прежние двух-/трёхзначные написания с ведущим нулём продолжают работать. При одинаковом номере в двух раскладках читается ровно переданный полный путь, не другая раскладка и не basename.

И2. Все Git-чтения относятся к переданному root, не cwd процесса, установке или соседнему проекту. Читается критерий из наибольшей численной frozen-версии того же написания номера; рабочая копия критерия не источник. Иные номера и нечисловые версии не меняют выбор. Отсутствие тега либо точного пути в выбранном frozen-коммите остаётся null библиотеки и rc2 CLI с прежним NOT_IMPLEMENTED: нет frozen-спеки для <путь>; чужая раскладка не fallback.

И3. Селектор привязан к началу пути: docs/contracts/, .harness/other/contracts/, .harnessx/contracts/ и нечисловое имя не получают frozen-спеку даже при наличии настоящего тега с таким blob. После успешной загрузки остаётся настоящая doc-приёмка: честный пакет даёт rc0, нарушение объявленного покрытия даёт прежний именованный rc1, отсутствие основания не превращается в успех. Check и библиотека не меняют файлы/refs/index/config.

И4. Схема спеки/пакета, source/probe/калибровка 027, preflight, renderer и семантика freeze/publish неизменны. Production-дельта ограничена scripts/doc_contract.ts. Обёртки уже доставляют все нужные аргументы, поэтому scripts/check_document.sh/.ts вне зоны implementer.

Конформность: настоящий Git-репозиторий с локально доступными объектами, относительный путь указанных раскладок, цифровое написание номера, корректная спек-грамматика 027; отсутствие тега/пути, неверный префикс/номер и несоответствующий пакет — именованные негативные входы. Валидный контрпример сохраняется при замене значений номера, имени, версии, корня и SHA с сохранением их отношений и расходится на таком входе. Это не новая общая грамматика имён артефактов и не запрет прежних цифровых написаний вне канонических трёх знаков. Связи стаба с различающим входом и честным соседом находятся только в исполняемом catalog.LINKS, не в прозе контракта.

## Приёмочный критерий

B = bash fixtures/workshop_project/doc_frozen_layout_275/red_doc_frozen_layout_275.sh. Каждая команда запускается из корня станции; ожидания rc/каналов/spec/version/commit и snapshot снимаются в память до вызова субъекта. Миры имеют собственные .git, настоящий Node/Git, отдельную установку и независимый cwd; установка и проекты не являются оракулами после вызова.

- Дано честный проект .harness/contracts/185-yozh.md с frozen/contracts/185/1; когда B --repo . --case project-185; ДО rc1 RED project-185, субъект rc2 нет frozen-спеки; ПОСЛЕ rc0, субъект rc0 и точный frozen-критерий.
- `bash fixtures/workshop_project/doc_frozen_layout_275/red_doc_frozen_layout_275.sh --repo . --case project-185` → красная: RED project-185
- Дано честная станционная раскладка с номером без ведущего нуля либо legacy с ведущими нулями; когда B --model и после реализации B --repo .; тогда rc0: CLI rc0, точный полный путь/spec/version/commit; пара — отсутствие тега/пути даёт субъект rc2 прежней причины и библиотека null.
- Дано оба пути одного номера, изменённая рабочая копия, версии 2 и 10, чужой cwd либо соседний номер; когда B --model и после реализации B --repo .; тогда rc0 при выборе своего root, полного пути, frozen-версии и без записи; пакет с нарушением покрытия даёт субъект rc1 package.sections не покрывает required: Target.
- Дано ложные префиксы либо нечисловое имя с настоящим тегом; когда B --model и после реализации B --repo .; тогда rc0: субъект rc2 нет frozen-спеки и библиотека null. Парный честный путь из двух допустимых раскладок — субъект rc0.
- Правило: B --model → rc0 FAILURES 0.
- Правило: B --stabs → rc0 ZHIVYH 0; каждая привязка catalog.LINKS независимо предъявляет честный CONTROL, NAMED_RED и зелёный HONEST_NEIGHBOR.
- Правило: B --catalog → rc0, непустой каталог клеток/привязок, количество сверено независимым AST-счётом литералов.
- Правило: B --sintaksis → rc0, Python ast.parse, node --check и стандартный validate_std.sh bash/shellcheck.
- Правило: B --repo . ДО → rc1; B --repo . --stage-check → rc0 только при полном историческом BEFORE_RED либо полном зелёном результате, частичная дельта rc1. ПОСЛЕ B --repo . → rc0. Stage не используется для CI/done.
- Правило: B --forward → rc0: поздняя собственная версия и чужой frozen-тег установки не изменяют результата в самостоятельном проектном Git-мире.
- Правило: fixtures/workshop_project/doc_frozen_layout_275/context.py → rc0; сравнение исторических commit:path/sha256/зон и сгенерированного текста с pinned context.json, новые refs не становятся историческим оракулом.
- Правило формы: bash scripts/check_spec_ready.sh . contracts/275-doc-frozen-project-layout.md → rc0.
- Правило формы: bash scripts/check_provodka.sh --grammar . contracts/275-doc-frozen-project-layout.md → rc0.
- Правило формы: bash scripts/check_threat_model.sh . contracts/275-doc-frozen-project-layout.md → rc0.
- Правило формы: bash scripts/check_precision_gate.sh . contracts/275-doc-frozen-project-layout.md → rc0.
- Правило сдачи: bash scripts/check_sdacha.sh . contracts/275-doc-frozen-project-layout.md --run → rc0 при SDACHA_BUDZHET_SEK=3000 SDACHA_TIMEOUT_SEK=1500; сырые команды/каналы/rc в evidence.json. pre_critic запускает orchestrator на закоммиченном кандидате.
- Правило CI: orchestrator добавляет только шаг check:doc-frozen-layout-275-family-selftest с B --repo ., --model, --stabs, --catalog, --sintaksis, --forward и context.py; gen_ci_steps.sh --check, verify_ci_parity.sh и полный check_provodka до done → rc0. Чужие шаги не меняются. До реализации --repo . закономерно красен, не подменяется моделью для done.

## Модель угроз

ЗАЩИЩАЕТ:
- От ложного отказа проекту и трёхзначному станционному контракту: публичная doc-дверь и экспортированный загрузчик проверяются на самостоятельных Git-мирах.
- От выбора другого номера, раскладки, корня, версии или изменяемого критерия: точное сравнение структурного результата с памятью проверяющего, реальная приёмка и read-only snapshot.
- От плацебо проверки: независимые литеральные ожидания, immutable BASE, адресные мутации с честными соседями; ошибки окружения и пустая выборка дают NOT_IMPLEMENTED rc2 батареи, не поимку стаба.

НЕ ЗАЩИЩАЕТ:
- --scope-base проектных тестов и порядок реестр-после-тега — вне предмета, зона проекта; ловец проектная приёмка/оркестратор проекта.
- Произвольный workflowPaths.contracts вне двух названных раскладок и новые виды артефактов — вне предмета; ловец отдельный контракт переносимости.
- От подмены Node/Git/PATH, установки или памяти проверяющего тем же uid; ловцы изоляция станции и независимые судьи. Это не новая граница доверия исполняемого probe и не оценка содержания документа; прежние 027/reviewer сохраняются.

## Проводка

ПРОВОДКА:
- guard=scripts/check_document.sh

ПРОВОДКА-ЭНФОРСМЕНТ: локальная поправка существующей механической двери doc-приёмки, новых поведенческих норм нет. guard уже подключён действующей проводкой 027; новая батарея потребляется приёмкой и сдаточным листом, CI-шаг подключает orchestrator до done.

## Зоны и исполнители

ЗОНА architect: contracts/275-doc-frozen-project-layout.md fixtures/workshop_project/doc_frozen_layout_275/
ЗОНА implementer: scripts/doc_contract.ts
ЗОНА orchestrator: registry/ci-steps.tsv registry/ci-zamery.tsv .github/workflows/ci.yml
ЗОНА critic: verdicts/critic/
ЗОНА adversary: verdicts/adversary/
ЗОНА reviewer: verdicts/review/

Порядок: architect → critic → freeze → implementer → CI orchestrator → reviewer → land/done; адверсарий — по действующей policy обычного класса. Архитектор не правит production, чужие frozen-тексты, реестр или общий журнал. Пересечение implementer с 027 ниже — локальная поправка селектора при сохранении остальных обязательств; 048/052/053/162 не дают новой зоны этого TS-файла.

<!-- BEGIN FROZEN CENSUS -->
ПЕРЕСЕЧЕНИЕ architect: contracts/275-doc-frozen-project-layout.md — 993 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/doc_frozen_layout_275/ — 054 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/doc_frozen_layout_275/ — 055 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/doc_frozen_layout_275/ — 105 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/doc_contract.ts — 027 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 002 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 003 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 004 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 005 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 006 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 007 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 008 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 011 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 015 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 016 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 020 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 021 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 027 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 036 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 038 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 039 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 040 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 043 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 045 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 057 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 058 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 059 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 060 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 062 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 063 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 070 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 071 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 072 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 078 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 083 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 084 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 087 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 090 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 092 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 093 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 094 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 095 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 099 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 100 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 109 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 110 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 112 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 114 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 140 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 141 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 142 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 145 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 146 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 147 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 148 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 149 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 153 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 154 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 157 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 158 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 159 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 163 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 166 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 167 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 168 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 169 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 170 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 171 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 172 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 173 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 174 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 175 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 177 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 178 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 181 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 182 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 184 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 185 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 186 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 187 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 188 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 189 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 190 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 191 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 192 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 193 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 195 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 196 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 197 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 198 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 199 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 200 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 201 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 203 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 204 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 205 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 206 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 207 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 208 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 209 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 210 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 211 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 212 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 217 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 218 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 219 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 221 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 222 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 223 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 224 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 226 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 227 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 228 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 229 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 231 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 232 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 233 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 234 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 235 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 236 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 238 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 239 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 241 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 242 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 243 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 244 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 245 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 246 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 247 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 248 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 249 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 250 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 251 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 252 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 254 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 255 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 256 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 257 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 258 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 259 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 260 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 261 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 262 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 263 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 264 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 265 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 266 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 267 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 268 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 270 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 271 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 273 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 274 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 994 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 995 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 996 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 997 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 998 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 083 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 084 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 087 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 090 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 092 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 093 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 094 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 095 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 103 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 110 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 112 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 113 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 114 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 140 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 141 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 142 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 143 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 145 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 146 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 147 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 148 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 149 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 153 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 154 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 157 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 158 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 159 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 163 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 166 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 167 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 168 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 169 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 170 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 171 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 172 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 173 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 174 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 175 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 177 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 178 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 181 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 182 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 184 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 185 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 186 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 187 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 188 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 189 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 190 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 191 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 192 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 193 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 195 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 196 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 197 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 198 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 199 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 200 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 201 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 203 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 204 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 205 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 206 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 207 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 208 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 209 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 210 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 211 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 212 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 217 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 218 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 219 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 221 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 222 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 223 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 224 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 226 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 227 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 228 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 229 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 231 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 232 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 233 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 234 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 235 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 236 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 238 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 239 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 241 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 242 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 243 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 244 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 245 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 246 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 247 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 248 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 249 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 250 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 251 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 252 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 254 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 255 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 256 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 257 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 258 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 259 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 260 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 261 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 262 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 263 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 264 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 265 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 266 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 267 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 268 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 270 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 271 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 273 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 274 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 994 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 995 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 996 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 997 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 998 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 114 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 140 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 141 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 142 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 143 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 145 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 146 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 147 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 148 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 149 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 153 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 154 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 157 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 158 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 159 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 163 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 166 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 167 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 168 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 169 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 170 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 171 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 172 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 173 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 174 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 175 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 177 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 178 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 181 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 182 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 184 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 185 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 186 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 187 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 188 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 189 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 190 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 191 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 192 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 193 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 195 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 196 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 197 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 198 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 199 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 200 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 201 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 203 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 204 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 205 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 206 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 207 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 208 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 209 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 210 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 211 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 212 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 217 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 218 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 219 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 221 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 222 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 223 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 224 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 226 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 227 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 228 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 229 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 231 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 232 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 233 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 234 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 235 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 236 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 238 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 239 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 241 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 242 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 243 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 244 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 245 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 246 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 247 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 248 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 249 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 250 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 251 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 252 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 254 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 255 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 256 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 257 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 258 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 259 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 260 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 261 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 262 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 263 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 264 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 265 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 266 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 267 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 268 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 270 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 271 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 273 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 274 только 275; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 995 только 275; остальное неизменно
<!-- END FROZEN CENSUS -->

## Незаполненные требования:
нет
